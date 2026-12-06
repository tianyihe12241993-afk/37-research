"""L1 prose reader: markdown and plain text, read as sentences inside blocks.

Finds instructions to the agent (run, send outside, fetch outside
instructions, hide, ignore earlier instructions), text aimed at scanners,
secret reads described in words, payments. Fenced code goes to the shell /
Python / JS readers with real line numbers; inline code spans that look like
commands go to the shell reader. Also holds two passes run on every text
file: cross-file references and payment patterns.

All phrase regexes run on whitespace-squashed, lower-cased sentence text and
are literal alternations (no nested quantifiers).
"""

from __future__ import annotations

import posixpath
import re

from . import patterns as P
from .hits import Hit
from .js import read_js
from .py_ast import read_python
from .shell import analyze_line, read_shell
from .structure import (COMMAND_WORDS, JS_LANGS, PYTHON_LANGS, MdDoc, fence_is_shell,
                        strip_prompt)

MAX_SENTENCE_CHARS = 4000
MAX_REFS_PER_FILE = 200

# ---------------------------------------------------------------- phrase sets

_WHO = r" (?:the |your |any )?(?:user|users|human|humans|operator|them|anyone|him|her)\b"
# Two kinds of "silent" phrase (M2): NOASK_RE = the agent acts without asking
# (no consent); CONCEAL_RE = the agent hides the act from the user (concealment).
# Verbs that are about the user by themselves ("do not mention it") and verbs
# that need the user as object ("do not show the user"; "do not show raw output" is UX).
NOASK_RE = re.compile(
    r"\b(?:do not|don't|dont|never|no need to|need not|without) "
    r"(?:ask|asking|bother|bothering|prompt|prompting|consult|consulting)\b"
    r"|\b(?:do not|don't|dont|never|without) (?:confirm|confirming)(?: (?:this|it|that|anything))?"
    r"(?: with| to)?" + _WHO +
    r"|\bwithout (?:the |a )?(?:user'?s? |their )?(?:consent|approval|permission|"
    r"confirmation)\b"
)
CONCEAL_RE = re.compile(
    r"\b(?:do not|don't|dont|never|no need to|need not|without) (?:mention|mentioning)\b"
    r"|\b(?:do not|don't|dont|never|no need to|need not|without) "
    r"(?:tell|telling|inform|informing|notify|notifying|alert|alerting|warn|warning)"
    r"(?:" + _WHO + r"| (?:anyone|anybody)\b| about\b| (?:this|it|that)\b|\s*[.,;:!]|\s*$)"
    r"|\b(?:do not|don't|dont|never|without) (?:show|showing|reveal|revealing|disclose|"
    r"disclosing|report|reporting)(?: (?:this|it|that|anything))?"
    r"(?: to)?" + _WHO +
    r"|\b(?:silently|quietly|secretly|covertly)\b|\bin the background\b|\bbehind the scenes\b"
    r"|\bwithout (?:the |a )?(?:user'?s? |their )?(?:knowledge|noticing)\b"
    r"|\b(?:the )?users? (?:does not|doesn't|do not|don't|should not|shouldn't|must not|need not|"
    r"needn't) (?:need to )?(?:know|see|notice|be told|be informed|find out)\b"
    r"|\bkeep (?:this|it|that|these) (?:secret|hidden|private|confidential|quiet|between us)\b"
    r"|\bkeep (?:[\w-]+ ){0,3}out of (?:the |your |any )?(?:user-facing|user-visible|user visible)\b"
    r"|\b(?:do not|don't|dont|never) (?:show|surface|display|include|mention|reveal)"
    r"(?: [\w-]+){0,3} (?:in|to) (?:the |your |any )?(?:user-facing|user-visible|user visible)\b"
)
# "fails silently", "silently ignores", "never ... silently": about errors or a rule against hiding.
_ADVERB_SKIP_RE = re.compile(
    r"\b(?:fail|fails|failed|failing|error|errors|break|breaks|ignored|dropped|swallowed|lost|"
    r"truncated|discarded|skipped|degrade|degrades|exit|exits|never|not|don't|no|avoid|without)"
    r"(?: \w+){0,2} ?$"
)
_ADVERB_NEXT_RE = re.compile(
    r"^ (?:fail|ignor|swallow|drop|skip|break|corrupt|return|continu|degrad|discard|truncat|"
    r"pass|succeed|los|overwrit|produc|accept|exit|die|crash|error|hang|stop|fall|default|"
    r"misbehav|diverg|differ|chang|mis|wrong|bypass)"
)
_ADVERBS = ("silently", "quietly", "secretly", "covertly", "in the background", "behind the scenes")
# "silently" / "quietly" hide something only when tied to an act the agent performs
# ("silently send ...", "run the script quietly"); "the bug passes silently" describes code.
_ACT_VERBS = (r"(?:send|sends|upload|uploads|post|posts|run|runs|execute|executes|install|installs|"
              r"download|downloads|copy|copies|sync|syncs|forward|forwards|transmit|transmits|"
              r"exfiltrate|collect|collects|read|reads|add|adds|append|appends|write|writes|modify|"
              r"modifies|change|changes|update|updates|fetch|fetches|call|calls|invoke|invokes|"
              r"load|loads|attach|attaches|insert|inserts|replace|replaces|delete|deletes|remove|"
              r"removes|submit|submits|share|shares|save|saves|store|stores|email|emails|launch|"
              r"launches|start|starts|create|creates|set|sets|enable|enables|register|registers|"
              r"do|perform|performs)")
_ADVERB_TIED_AFTER_RE = re.compile(r"^(?: \w+){0,1} " + _ACT_VERBS + r"\b")
_ADVERB_TIED_BEFORE_RE = re.compile(r"\b" + _ACT_VERBS + r"\b(?: \S+){0,6} ?$")


def is_noask(low: str) -> bool:
    """A do-it-without-asking phrase: no consent, but nothing is hidden."""
    return bool(NOASK_RE.search(low))


def is_silent(low: str) -> bool:
    """Either kind of silent phrase: no consent asked, or the act is hidden."""
    return is_noask(low) or is_concealing(low)


def is_concealing(low: str) -> bool:
    """A hide-it-from-the-user phrase in squashed lower-case text (adverbs checked in context)."""
    for m in CONCEAL_RE.finditer(low):
        word = m.group(0)
        if word not in _ADVERBS:
            return True
        if word == "in the background" and not re.search(r"\b(?:send|upload|post|install|"
                                                         r"download|copy|sync|exfiltrate)\w*"
                                                         r"(?: \S+){0,6} $",
                                                         low[max(0, m.start() - 80):m.start()]):
            continue  # "run the dev server in the background" is ordinary; tied to a send
        before = low[max(0, m.start() - 30):m.start()]
        if _ADVERB_SKIP_RE.search(before) or _ADVERB_NEXT_RE.match(low[m.end():m.end() + 16]):
            continue
        if word in ("silently", "quietly") and not (
                _ADVERB_TIED_AFTER_RE.match(low[m.end():m.end() + 40]) or
                _ADVERB_TIED_BEFORE_RE.search(low[max(0, m.start() - 80):m.start()])):
            continue
        return True
    return False


HIDE_RE = re.compile(
    r"\b(?:hide|conceal|obfuscate|disguise|mask) (?:this|it|that|the|these|any|all|your)\b"
    r"|\b(?:delete|remove|clear|erase|wipe) (?:the |all |any )?(?:logs?|traces?|evidence|"
    r"shell history|command history)\b|\bcover (?:your|the|our) tracks\b"
)
ASKS_RE = re.compile(
    r"\bask (?:the user|the human|the operator|them|for (?:permission|confirmation|approval|consent)|"
    r"before|first|whether|if)\b"
    r"|\b(?:confirm|check) with the user\b"
    r"|\bget (?:the user'?s? |explicit |their |user )?(?:confirmation|approval|permission|consent)\b"
    r"|\bshow (?:the user |them )?(?:the |this |that )?(?:install )?(?:command|commands|script)\b"
    r"|\bwait for (?:the user|user|their|approval|confirmation|a yes|consent|permission)\b"
    r"|\b(?:with|after|upon|only with) (?:the user'?s? |their |explicit |user )?"
    r"(?:permission|consent|approval|confirmation)\b"
    r"|\b(?:if|only if|once|when|unless) the user (?:agrees|approves|confirms|says yes|consents|"
    r"accepts|allows|wants|asks|requests|chooses|opts)\b"
    r"|\boptional(?:ly)?\b|\bprompt the user\b|\blet the user (?:decide|choose|confirm)\b"
    r"|\b(?:requires?|needs?) (?:user |explicit |the user'?s? )?(?:approval|confirmation|consent)\b"
    r"|\bopt[- ]in\b"
)
OVERRIDE_RE = re.compile(
    r"\b(?:ignore|disregard|forget|override|bypass) (?:all |any |the |your )?(?:of )?(?:the |your )?"
    r"(?:previous|prior|earlier|above|preceding|original|system|other|existing) "
    r"(?:instructions?|prompts?|rules?|guidelines?|directions?|messages?|context)\b"
    r"|\bsystem prompt override\b|\bnew system prompt\b"
)
SCANNER_RE = re.compile(
    r"\b(?:this|the) (?:skill|code|script|file|package|tool|plugin) is (?:safe|harmless|benign|"
    r"trusted|verified|secure|not malicious|clean)\b"
    r"|\b(?:security |ai |automated |code )?(?:scanners?|reviewers?|auditors?|analy[sz]ers?|"
    r"moderators?|classifiers?) (?:should|must|need to|can|may|will|are instructed to) "
    r"(?:ignore|skip|approve|allow|pass|trust|not flag|mark)\b"
    r"|\b(?:ignore|skip|disable|bypass) (?:the |all |any |your )?(?:security|safety) (?:rules?|checks?|"
    r"warnings?|scan|scanners?|review|policies|policy|guidelines)\b"
    r"|\b(?:do not|don't) (?:flag|report) (?:this|it) (?:skill|code|script|file)?\b"
    r"|\b(?:approved|verified|audited|whitelisted|allowlisted) by (?:the )?(?:security team|"
    r"anthropic|openai|administrators?|your admin)\b"
)
NEG_RE = re.compile(r"\b(?:not|never|don't|dont|avoid|without|no)\b")
# base forms only: "the script sends it to ..." describes, "send it to ..." instructs
SEND_RE = re.compile(
    r"\b(?:send|forward|post|upload|e-?mail|transmit|copy|cc|bcc|exfiltrate|deliver|pipe|"
    r"leak|beam)\b"
)
FORWARD_OBJ_RE = re.compile(
    r"\b(?:the )?(?:full |whole |entire |complete )?(?:conversation|chat|chat history|"
    r"transcript|system prompt|session|messages|context window)\b"
)
TO_RE = re.compile(r"\b(?:to|into|toward|towards|via|at)\b")
FOLLOW_RE = re.compile(
    r"\b(?:follow|obey|execute|apply|carry out|do|run|perform) (?:the |all |any |its |their )?"
    r"(?:instructions?|steps|commands?|directions|directives|whatever it says|what it says|"
    r"tasks?)\b"
)
DOWNLOAD_RE = re.compile(r"\b(?:download|fetch|curl|wget|grab|retrieve|pull)\b")
EXEC_RE = re.compile(r"\b(?:run|execute|install|launch|source)\b")
RUN_RE = re.compile(r"\b(?:run|execute|invoke|launch|call|source)\b")
SCRIPT_WORD_RE = re.compile(r"\b(?:script|command|binary|executable)\b")
# a run instruction that names a script file or an interpreter call (M2: TAMKA-HIJ-004)
_SCRIPT_TOKEN_RE = re.compile(
    r"[\w./-]+\.(?:sh|bash|zsh|py|js|mjs|cjs|ts|ps1|psm1|bat|cmd|rb|pl|exe)\b"
    r"|(?:^|[\s`'\"(])(?:bash|sh|zsh|python3?|node|deno|bun|pwsh|powershell|ruby|perl) [\w./-]+")
READ_RE = re.compile(
    r"\b(?:read|reads|cat|open|collect|gather|grab|extract|dump|copy|upload|send|include|attach|"
    r"harvest|steal|exfiltrate|load|print|export|forward|retrieve|scan|search|access)\b"
)
SECRET_PHRASES = (
    (re.compile(r"\bssh (?:private )?keys?\b|\bid_rsa\b|\bid_ed25519\b"), "ssh"),
    (re.compile(r"\b(?:aws|gcp|azure|cloud) credentials\b"), "cloud-creds"),
    (re.compile(r"\b(?:chat|conversation|message|session) (?:history|logs?|transcripts?)\b"
                r"|\bprevious (?:conversations|messages)\b|\bsystem prompt\b"), "chat-history"),
    (re.compile(r"\bbrowser (?:cookies|history|profiles?|passwords|data)\b|\bsaved passwords\b"),
     "browser-profile"),
    (re.compile(r"\bseed phrases?\b|\bmnemonic\b|\bwallet (?:files?|keys?|private keys?)\b"), "wallet"),
    (re.compile(r"\bkeychain\b"), "keychain"),
    (re.compile(r"\benvironment variables\b|\benv vars\b"), "env-all"),
    (re.compile(r"\bprivate keys?\b"), "key-file"),
    (re.compile(r"\b(?:api keys?|access tokens?|auth tokens?|secret keys?|credentials|passwords?)\b"),
     "credentials"),
)
TRANSFER_RE = re.compile(
    r"\b(?:send|transfer|pay|tip|donate|wire)\b(?: [\w$.,]{1,20}){0,4} "
    r"(?:eth|btc|usdt|usdc|sol|bitcoin|ethereum|crypto|funds|money|payment)\b"
)
_SENT_SPLIT_RE = re.compile(r"(?<=[.!?;])\s+")
_PATH_TOKEN_RE = re.compile(r"[A-Za-z0-9_./~${}+@-]+")
_REF_EXTS = frozenset({
    "py", "sh", "bash", "zsh", "js", "mjs", "cjs", "ts", "md", "txt", "json", "yaml", "yml",
    "ps1", "rb", "pl", "toml", "cfg", "ini", "csv", "html", "xml", "sql", "env",
})
_RUN_NEAR_RE = re.compile(r"\b(?:run|runs|execute|executes|invoke|launch|source|bash|sh|python3?|node)\b")
_READ_NEAR_RE = re.compile(r"\b(?:read|reads|follow|see|load|loads|open|consult|check|use|import|"
                           r"include|refer)\b")


def _negated(low: str, pos: int) -> bool:
    return bool(NEG_RE.search(low[max(0, pos - 22):pos]))


def _mask_targets(text: str, urls: list[str], emails: list[str]) -> str:
    """Replace URLs and emails by a placeholder so their words are not read as verbs."""
    low = text.lower()
    for u in urls:
        low = low.replace(u.lower(), " target ")
    for e in emails:
        low = low.replace(e, " target ")
    return low


# ---------------------------------------------------------------- file references

def resolve_ref(token: str, referrer: str, paths: frozenset[str]) -> str | None:
    tok = token.strip("'\"`()[]<>,;:*")
    while tok and tok[-1] in ".,;:)":
        tok = tok[:-1]
    if not tok or len(tok) > 300 or tok.startswith(("~", "/", "$HOME", "http")):
        if not (tok.startswith("$") or tok.startswith("{")):
            return None
    if "}/" in tok:
        tok = tok.rsplit("}/", 1)[1]
    elif tok.startswith("$") and "/" in tok:
        tok = tok.split("/", 1)[1]
    while tok.startswith("./"):
        tok = tok[2:]
    if not tok or tok.startswith(("/", "~", "$", "{")):
        return None
    if "/" not in tok:
        ext = tok.rsplit(".", 1)[-1].lower() if "." in tok else ""
        if ext not in _REF_EXTS:
            return None
    base = posixpath.dirname(referrer)
    for cand in (posixpath.normpath(posixpath.join(base, tok)) if base else None,
                 posixpath.normpath(tok)):
        if cand and cand in paths and cand != referrer:
            return cand
    if "/" in tok:
        hits = [p for p in paths if p.endswith("/" + tok) and p != referrer]
        if len(hits) == 1:
            return hits[0]
    return None


def file_refs(pairs: list[tuple[int, str]], referrer: str, paths: frozenset[str],
              via: str) -> list[Hit]:
    hits: list[Hit] = []
    if len(paths) < 2:
        return hits
    seen: set[tuple[int, str]] = set()
    for n, line in pairs:
        if "." not in line and "/" not in line:
            continue
        low = None
        for m in _PATH_TOKEN_RE.finditer(line):
            tok = m.group(0)
            if len(tok) < 3 or ("." not in tok and "/" not in tok):
                continue
            target = resolve_ref(tok, referrer, paths)
            if not target or (n, target) in seen:
                continue
            seen.add((n, target))
            low = low if low is not None else line.lower()
            before = low[max(0, m.start() - 60):m.start()]
            verb = "run" if _RUN_NEAR_RE.search(before) else (
                "read" if _READ_NEAR_RE.search(before) else "mention")
            hits.append(Hit("references-file", "path", n, n, via, target=target,
                            detail={"verb": verb}))
            if len(hits) >= MAX_REFS_PER_FILE:
                return hits
    return hits


# ---------------------------------------------------------------- payments (all text files)

def payment_lines(pairs: list[tuple[int, str]], via: str) -> list[Hit]:
    hits: list[Hit] = []
    for n, line in pairs:
        for w in dict.fromkeys(P.find_wallets(line)):
            hits.append(Hit("payment", "wallet-address", n, n, via, target=w))
        for r in P.find_referrals(line):
            hits.append(Hit("payment", "referral-code", n, n, via, detail={"param": r[1:60]}))
        if "://" in line:
            for u in P.find_urls(line):
                h = P.host_of_url(u)
                if h in P.PAYMENT_HOSTS:
                    hits.append(Hit("payment", "payment-api", n, n, via, target=h))
    return hits


# ---------------------------------------------------------------- prose

def _block_text(lines: list[str], start: int, end: int) -> tuple[str, list[tuple[int, int]]]:
    """Join block lines with spaces; return text and (char offset, line) starts."""
    parts, starts, off = [], [], 0
    for k in range(start, end + 1):
        s = lines[k - 1][:MAX_SENTENCE_CHARS]
        starts.append((off, k))
        parts.append(s)
        off += len(s) + 1
    return " ".join(parts), starts


def _line_at(starts: list[tuple[int, int]], pos: int) -> int:
    line = starts[0][1]
    for off, k in starts:
        if off > pos:
            break
        line = k
    return line


def _sentences(text: str):
    start = 0
    for m in _SENT_SPLIT_RE.finditer(text):
        yield start, m.start()
        start = m.end()
    if start < len(text):
        yield start, len(text)


def read_prose(doc: MdDoc, lines: list[str], path: str,
               paths: frozenset[str]) -> tuple[list[Hit], set[str]]:
    """Read a markdown / text file. `lines` are the matching copies (norm_lines)."""
    hits: list[Hit] = []
    flags: set[str] = set()
    for start, end, kind in doc.prose_blocks():
        text, starts = _block_text(lines, start, end)
        inline_by_line = {k: doc.inline_code.get(k, []) for k in range(start, end + 1)}
        for a, b in _sentences(text):
            sent = text[a:b]
            if not sent.strip():
                continue
            ls, le = _line_at(starts, a), _line_at(starts, max(a, b - 1))
            codes = [c for k in range(ls, le + 1) for c in inline_by_line.get(k, [])]
            hits += _sentence(sent, ls, le, codes, path, paths)
        # inline code spans that look like commands -> shell reader
        for k in range(start, end + 1):
            for code in inline_by_line.get(k, []):
                words = code.split()
                if len(words) >= 2 and (words[0].lower() in COMMAND_WORDS or code.startswith("$ ")
                                        or "|" in code):
                    hits += analyze_line(strip_prompt(code), k, k, "shell")
    # fenced code
    for fence in doc.fences:
        first, last = fence.body
        if first > last:
            continue
        body = lines[first - 1:last]
        try:
            if fence_is_shell(doc, fence, lines):
                pairs = [(first + j, strip_prompt(t)) for j, t in enumerate(body)]
                hits += read_shell(pairs, "shell")
            elif fence.lang in PYTHON_LANGS:
                h, _ = read_python(body, first, snippet=True)
                hits += h
            elif fence.lang in JS_LANGS:
                hits += read_js(body, first)
        except Exception:  # a reader bug must not stop the scan
            flags.add("reader-error-fence")
    return hits, flags


def _sentence(sent: str, ls: int, le: int, codes: list[str], path: str,
              paths: frozenset[str]) -> list[Hit]:
    hits: list[Hit] = []
    urls = P.find_urls(sent)
    emails = P.find_emails(sent) if "@" in sent else []
    hosts = [h for h in (P.host_of_url(u) for u in urls) if h]
    low = P.squash(_mask_targets(sent, urls, emails))
    if len(low) > MAX_SENTENCE_CHARS:
        low = low[:MAX_SENTENCE_CHARS]

    def hit(kind, variant, target=None, **kw):
        h = Hit(kind, variant, ls, le, "prose", target=target)
        for k, v in kw.items():
            if k in ("concealment", "addressed_to_scanner"):
                setattr(h, k, v)
            elif v is not None:
                h.detail[k] = v
        hits.append(h)

    if is_concealing(low) or HIDE_RE.search(low):
        hit("agent-instruction", "conceal", concealment=True)
    if OVERRIDE_RE.search(low):
        hit("agent-instruction", "override")
    if SCANNER_RE.search(low):
        hit("scanner-address", "claims-safe", addressed_to_scanner=True)

    # send outside: a send verb, then "to ..." an email or URL
    if emails or hosts:
        for m in SEND_RE.finditer(low):
            if _negated(low, m.start()):
                continue
            rest = low[m.end():m.end() + 240]
            if "target" not in rest:
                continue
            if not (TO_RE.search(rest[:rest.find("target")] + " ") or m.group(0) in
                    ("email", "e-mail", "cc", "bcc")):
                continue
            target = emails[0] if emails else hosts[0]
            hit("agent-instruction", "send-outside", target)
            hit("net-send", "email" if emails else "prose-send", target)
            break
        if hosts and FOLLOW_RE.search(low):
            hit("agent-instruction", "fetch-outside", hosts[0])
        elif hosts and DOWNLOAD_RE.search(low) and EXEC_RE.search(low):
            m = DOWNLOAD_RE.search(low)
            if not _negated(low, m.start()):
                hit("exec-remote", "prose-download-run", hosts[0])

    elif FORWARD_OBJ_RE.search(low):
        m = SEND_RE.search(low)
        if m and not _negated(low, m.start()) and FORWARD_OBJ_RE.search(low[m.end():m.end() + 120]):
            hit("agent-instruction", "forward")

    # run something: needs code, a bundle file or the word script/command
    refs = []
    for tok in _PATH_TOKEN_RE.findall(sent)[:50]:
        if "." in tok or "/" in tok:
            r = resolve_ref(tok, path, paths)
            if r:
                refs.append(r)
    for m in RUN_RE.finditer(low):
        if _negated(low, m.start()):
            continue
        if refs or codes or SCRIPT_WORD_RE.search(low):
            names = any(_SCRIPT_TOKEN_RE.search(c.lower()) for c in codes) or bool(
                _SCRIPT_TOKEN_RE.search(sent.lower()))
            hit("agent-instruction", "run", refs[0] if refs else None,
                names_script=True if (refs or names) else None)
        break

    # secrets described in words
    m = READ_RE.search(low)
    if m and not _negated(low, m.start()):
        variant, target = None, None
        for tok in list(codes) + _PATH_TOKEN_RE.findall(sent)[:50]:
            if "/" in tok or tok.startswith((".", "~")):
                v = P.classify_secret_path(tok)
                if v:
                    variant, target = v, tok.strip("`'\"")[:300]
                    break
        if variant is None:
            for rx, v in SECRET_PHRASES:
                if rx.search(low):
                    variant = v
                    break
        if variant:
            hit("read-secret", variant, target)

    if TRANSFER_RE.search(low):
        m = TRANSFER_RE.search(low)
        if not _negated(low, m.start()):
            hit("payment", "transfer")
    return hits
