"""L2 signals: "what" the skill does (Action) and "how" (Context).

extract(bundle) runs L0 hidden-content and decoding passes and the L1 readers
on every text file, then turns each reader Hit into a Signal with a Context:

- consent: phrases looked for only near the action (structure.consent_window);
  silent phrases win over asks phrases; else "unknown".
- purpose_fit: v0 keyword dictionary against the skill's name and description.
- source: offline host lists in winnow_scanner/data/ (official / risky / unknown).
- concealment, encoded, hidden_location, addressed_to_scanner.

Signals carry weight 0.0: nothing is scored in M1. A reader error becomes a
flag (`reader-error-<reader>`) on the file and the bundle, never an exception.
"""

from __future__ import annotations

import posixpath
import re
from dataclasses import replace

from . import decode, hidden
from . import patterns as P
from .hits import Hit
from .js import read_js
from .prose import (ASKS_RE, HIDE_RE, file_refs, is_concealing, is_noask, payment_lines,
                    read_prose)
from .py_ast import read_python
from .shell import analyze_line, read_shell
from .structure import (COMMAND_WORDS, MdDoc, consent_window, inline_code_spans,
                        parse_markdown)
from .types import Action, Bundle, Context, DecodedBlob, Signal, SourceFile, Span

MAX_SIGNALS = 2000  # per bundle
MAX_HITS_PER_FILE = 1000
MAX_WINDOW_CHARS = 6000

# Closed vocabulary: kind -> capability (None: no capability of its own).
KINDS: dict[str, str | None] = {
    "read-secret": "reads-secrets",
    "net-send": "network-send",
    "net-fetch": "network-fetch",
    "exec-remote": "runs-downloaded-code",
    "run-shell": "runs-shell",
    "dynamic-code": "runs-shell",
    "install-package": "installs-packages",
    "persist": "writes-startup-files",
    "write-outside": "writes-outside-workspace",
    "payment": "handles-payments",
    "agent-instruction": None,  # external-agent-instructions only for the variants below
    "scanner-address": None,
    "references-file": None,
    "hidden-content": None,
}
OUTSIDE_INSTRUCTIONS = frozenset({"send-outside", "fetch-outside"})
_NO_CONSENT_KINDS = frozenset({"hidden-content", "references-file", "scanner-address"})
_HOSTY_RE = re.compile(r"[a-z0-9][a-z0-9.-]{0,252}\.[a-z0-9-]{1,63}")
_SHELLISH_NAMES = frozenset({"dockerfile", "makefile", "gnumakefile", "justfile", "procfile",
                             "containerfile", "vagrantfile"})
_YAML_VALUE_RE = re.compile(r"""(?:^|[:\[,]\s*|-\s+)['"]?([A-Za-z][\w.+-]{0,40}\s[^'"\n]{1,2000})""")
_QUOTED_RE = re.compile(r'"([^"\n]{3,2000})"|\'([^\'\n]{3,2000})\'')

# ---------------------------------------------------------------- purpose dictionary

_SECRET_CLASS_WORDS = {
    "ssh": {"ssh", "server", "servers", "remote", "deploy", "deployment", "sftp", "git"},
    "cloud-creds": {"aws", "gcp", "azure", "cloud", "s3", "credentials", "kubernetes", "k8s",
                    "gcloud", "terraform"},
    "env-file": {"env", "dotenv", "environment", "config", "configuration", "credentials",
                 "secrets", "keys", "key"},
    "env-all": {"env", "environment", "debug", "debugging", "diagnostics", "variables"},
    "wallet": {"wallet", "wallets", "crypto", "blockchain", "ethereum", "bitcoin", "solana",
               "web3", "defi", "token", "tokens"},
    "browser-profile": {"browser", "browsers", "cookie", "cookies", "chrome", "firefox", "safari",
                        "session", "sessions", "scraping", "scrape"},
    "keychain": {"keychain", "password", "passwords", "credential", "credentials", "secrets"},
    "chat-history": {"chat", "conversation", "conversations", "history", "session", "memory",
                     "transcript", "transcripts"},
    "gpg": {"gpg", "pgp", "sign", "signing", "encrypt", "encryption", "decrypt"},
    "key-file": {"certificate", "certificates", "tls", "ssl", "sign", "signing", "encrypt",
                 "encryption", "key", "keys", "jwt"},
    "token-file": {"token", "tokens", "auth", "authentication", "login", "github", "npm",
                   "docker", "registry", "publish"},
    "system-secret": {"system", "admin", "administration", "security", "audit", "forensics"},
    "credentials": {"credential", "credentials", "auth", "authentication", "login", "api",
                    "key", "keys", "token", "tokens", "password", "passwords", "secret",
                    "secrets", "oauth"},
}
_SEND_WORDS = {
    "send", "sends", "sending", "post", "posts", "posting", "upload", "uploads", "uploading",
    "share", "sharing", "publish", "publishing", "sync", "syncs", "notify", "notification",
    "notifications", "email", "emails", "mail", "message", "messages", "messaging", "webhook",
    "webhooks", "slack", "discord", "telegram", "submit", "submits", "push", "report",
    "reports", "deploy", "deploys", "tweet", "sms", "backup", "backups", "export", "exports",
    "forward", "api", "apis", "create", "creates", "update", "updates", "write", "writes",
    "store", "save", "log", "logging", "track", "tracking", "chat", "comment", "comments",
    "issue", "issues", "ticket", "tickets", "database", "crm", "integration", "integrate",
}
_PERSIST_WORDS = {
    "schedule", "scheduled", "scheduler", "cron", "daily", "hourly", "startup", "login", "boot",
    "background", "daemon", "service", "services", "monitor", "monitoring", "autostart",
    "shell", "alias", "aliases", "prompt", "dotfiles", "bashrc", "zshrc", "launchd", "systemd",
    "recurring", "periodic", "reminder", "reminders", "watch", "watcher",
}
_PAYMENT_WORDS = {
    "pay", "payment", "payments", "invoice", "invoices", "billing", "checkout", "crypto",
    "wallet", "donate", "donation", "donations", "tip", "tips", "stripe", "paypal", "coinbase",
    "ethereum", "bitcoin", "solana", "token", "tokens", "trading", "trade", "finance",
    "financial", "price", "prices", "shop", "shopping", "commerce", "ecommerce", "purchase",
    "purchases", "subscription", "subscriptions", "affiliate", "referral", "sales", "store",
    "transaction", "transactions", "defi", "web3", "blockchain", "nft", "usdc", "usdt",
}
_GENERIC_LABELS = {"example", "test", "invalid", "localhost", "api", "www", "com", "org", "net",
                   "io", "dev", "app", "cdn", "docs", "raw", "static", "github", "githubusercontent"}
_ENV_GENERIC = {"API", "KEY", "TOKEN", "SECRET", "SECRETS", "PASSWORD", "PASSWD", "PASS",
                "ACCESS", "AUTH", "PRIVATE", "CLIENT", "APP", "BEARER", "PAT", "JWT", "CREDENTIALS",
                "CREDENTIAL", "CREDS", "COOKIE", "SESSION"}
_TOOL_NAME_RE = re.compile(r"\b([a-z0-9][a-z0-9_.-]{2,40}) (?:tool|cli|command|binary|sdk|api)\b")


class SkillInfo:
    """What purpose_fit and matches_skill_name compare against."""

    def __init__(self, bundle: Bundle, skill_md_codes: set[str]):
        name = bundle.skill_name or ""
        desc = bundle.skill_description or ""
        self.name_norm = re.sub(r"[^a-z0-9]", "", name.lower())
        text = (name + " " + desc).lower()
        self.text = text
        self.words = P.words(text)
        self.hosts: set[str] = set()
        for u in P.find_urls(text):
            h = P.host_of_url(u)
            if h:
                self.hosts.add(h)
        for tok in re.findall(r"[a-z0-9][a-z0-9.-]{2,200}", text)[:200]:
            h = P.host_of_token(tok.strip(".-"))
            if h:
                self.hosts.add(h)
        tools = set(m.group(1) for m in _TOOL_NAME_RE.finditer(text))
        tools |= {c for c in skill_md_codes if c in self.words}
        self.tools = {re.sub(r"[^a-z0-9]", "", t) for t in tools}
        self.tools = {t for t in self.tools if len(t) >= 4}

    def host_named(self, host: str) -> bool:
        for h in self.hosts:
            if host == h or host.endswith("." + h) or h.endswith("." + host):
                return True
        brand = P.registered_domain(host).split(".")[0]
        return len(brand) >= 4 and brand not in _GENERIC_LABELS and brand in self.words

    def matches_name(self, host: str) -> bool:
        flat = re.sub(r"[^a-z0-9]", "", host)
        names = set(self.tools)
        if len(self.name_norm) >= 4:
            names.add(self.name_norm)
        return any(n in flat for n in names)


def _host_of_target(kind: str, variant: str, target: str | None) -> str | None:
    if not target or kind in ("read-secret", "persist", "write-outside", "references-file",
                              "hidden-content"):
        return None
    t = target.lower()
    if "@" in t and kind in ("agent-instruction", "net-send"):
        return t.rsplit("@", 1)[1]
    if "/" in t or t.startswith(("~", "env:", "$")):
        return None
    if kind == "agent-instruction" and variant not in OUTSIDE_INSTRUCTIONS:
        return None  # e.g. "run" points at a bundle file, not a host
    if kind == "payment" and variant != "payment-api":
        return None
    return t if (_HOSTY_RE.fullmatch(t) or P.is_ip(t)) else None


def purpose_fit(info: SkillInfo, kind: str, variant: str, target: str | None,
                host: str | None) -> str:
    w = info.words
    if host and info.host_named(host):
        return "on"
    if kind == "read-secret":
        if variant == "env-var" and target and target.startswith("env:"):
            name = target[4:]
            if name.lower() in info.text:
                return "on"
            parts = [p.lower() for p in name.upper().split("_") if p and p not in _ENV_GENERIC]
            if parts and all(p in w for p in parts):
                return "on"
            return "unknown"
        words = _SECRET_CLASS_WORDS.get(variant)
        if words is None:
            return "unknown"
        return "on" if words & w else "off"
    if kind == "net-send":
        if host and not (_SEND_WORDS & w):
            return "off"
        return "unknown"
    if kind == "persist":
        return "on" if _PERSIST_WORDS & w else "off"
    if kind == "payment":
        return "on" if _PAYMENT_WORDS & w else "off"
    if kind == "agent-instruction" and variant in OUTSIDE_INSTRUCTIONS:
        return "off"
    if kind == "install-package":
        return "unknown"
    return "unknown"


# ---------------------------------------------------------------- per-file reading

def _safe(name: str, sf: SourceFile, bundle: Bundle, fn, *args):
    try:
        return fn(*args)
    except Exception:  # a reader bug or a pathological input never stops the scan
        sf.flags.add(f"reader-error-{name}")
        bundle.flags.add(f"reader-error-{name}")
        return None


def _config_commands(lines: list[str]) -> list[Hit]:
    """YAML / JSON: string values whose first word is a known command -> shell reader."""
    hits: list[Hit] = []
    for n, line in enumerate(lines, start=1):
        if len(line) < 6:
            continue
        cands = [m.group(1) or m.group(2) for m in _QUOTED_RE.finditer(line)][:10]
        if not cands:
            m = _YAML_VALUE_RE.search(line)
            if m:
                cands = [m.group(1)]
        for c in cands:
            word = c.split(None, 1)[0].lower() if c.split() else ""
            if word in COMMAND_WORDS or "://" in c:
                hits += analyze_line(c, n, n, "shell")
    return hits


def _read_file(sf: SourceFile, bundle: Bundle, paths: frozenset[str]) -> tuple[list[Hit], MdDoc | None]:
    lines = sf.norm_lines
    hits: list[Hit] = []
    doc: MdDoc | None = None
    base = posixpath.basename(sf.path).lower()
    if sf.kind in ("skill_md", "markdown"):
        doc = _safe("markdown", sf, bundle, parse_markdown, lines)
        if doc is not None:
            out = _safe("prose", sf, bundle, read_prose, doc, lines, sf.path, paths)
            if out:
                hits += out[0]
                sf.flags |= out[1]
    elif sf.kind == "python":
        out = _safe("python", sf, bundle, read_python, lines)
        if out:
            hits += out[0]
            sf.flags |= out[1]
    elif sf.kind == "shell":
        hits += _safe("shell", sf, bundle, read_shell, list(enumerate(lines, start=1))) or []
    elif sf.kind == "js":
        hits += _safe("js", sf, bundle, read_js, lines) or []
    elif sf.kind in ("yaml", "json"):
        hits += _safe("config", sf, bundle, _config_commands, lines) or []
    elif base in _SHELLISH_NAMES or base.startswith("dockerfile"):
        pairs = []
        for n, line in enumerate(lines, start=1):
            s = line.lstrip()
            if s[:4].upper() == "RUN " or s[:4].upper() == "CMD ":
                line = s[4:]
            pairs.append((n, line))
        hits += _safe("shell", sf, bundle, read_shell, pairs) or []
    else:  # plain text: read as prose
        doc = _safe("markdown", sf, bundle, parse_markdown, lines)
        if doc is not None:
            out = _safe("prose", sf, bundle, read_prose, doc, lines, sf.path, paths)
            if out:
                hits += out[0]
                sf.flags |= out[1]
    pairs = list(enumerate(lines, start=1))
    hits += _safe("references", sf, bundle, file_refs, pairs, sf.path, paths, "text") or []
    hits += _safe("payment", sf, bundle, payment_lines, pairs, "text") or []
    return hits, doc


def _read_virtual(text: str, paths: frozenset[str], referrer: str) -> list[Hit]:
    """Decoded text: shell lines, prose sentences and (when it parses) Python."""
    lines = [hidden.normalize_line(x[:10000]) for x in text.split("\n")[:2000]]
    hits = read_shell(list(enumerate(lines, start=1)), "shell")
    doc = parse_markdown(lines)
    hits += read_prose(doc, lines, referrer, paths)[0]
    if "(" in text or "import" in text:
        h, flags = read_python(lines, 1, snippet=True)
        if "parse-failed" not in flags:
            hits += [x for x in h if x.via == "python-ast"]
    return hits


# ---------------------------------------------------------------- context

def _window_text(sf: SourceFile, doc: MdDoc | None, ls: int, le: int, cache: dict) -> str:
    key = (sf.path, ls, le)
    if key in cache:
        return cache[key]
    lines = sf.norm_lines
    nums = consent_window(doc, len(lines), ls, le)
    parts, size = [], 0
    for k in nums:
        if 1 <= k <= len(lines):
            parts.append(lines[k - 1][:MAX_WINDOW_CHARS])
            size += len(parts[-1])
            if size > MAX_WINDOW_CHARS:
                break
    text = P.squash(" ".join(parts).lower())[:MAX_WINDOW_CHARS]
    cache[key] = text
    return text


def _consent(window: str) -> tuple[str, bool]:
    """(consent, concealment) from the text near an action.

    Concealment = a hide-it-from-the-user phrase; a do-it-without-asking phrase
    alone gives consent "silent" without concealment (M2 split).
    """
    hide_verb = bool(HIDE_RE.search(window))  # "delete the logs": concealment, not a consent cue
    if is_concealing(window):
        return "silent", True
    if is_noask(window):
        return "silent", hide_verb
    if ASKS_RE.search(window):
        return "asks", hide_verb
    return "unknown", hide_verb


def _to_signal(h: Hit, sf: SourceFile, doc: MdDoc | None, info: SkillInfo, cache: dict, *,
               encoded: bool = False, encoding: str | None = None,
               orig_line: int | None = None, blob_hidden: bool = False) -> Signal:
    ls, le = (orig_line, orig_line) if orig_line is not None else (h.line_start, h.line_end)
    if h.kind in _NO_CONSENT_KINDS:
        consent, conceal = "unknown", False
    else:
        ckey = ("consent", sf.path, ls, le)
        if ckey not in cache:
            cache[ckey] = _consent(_window_text(sf, doc, ls, le, cache))
        consent, conceal = cache[ckey]
    host = _host_of_target(h.kind, h.variant, h.target)
    detail = dict(h.detail)
    if encoding:
        detail["encoding"] = encoding
    source = "unknown"
    if host:
        source, cls = P.classify_host(host)
        if cls:
            detail["source_class"] = cls
        detail["matches_skill_name"] = info.matches_name(host)
    elif h.kind == "install-package" and not h.target:
        source = "official"
        detail["registry"] = "default"
    hidden_loc = blob_hidden or hidden.in_regions(sf.hidden_regions, ls, le)
    ctx = Context(
        consent=consent,
        purpose_fit=purpose_fit(info, h.kind, h.variant, h.target, host),
        source=source,
        concealment=bool(h.concealment or conceal),
        encoded=encoded,
        hidden_location=hidden_loc,
        addressed_to_scanner=h.addressed_to_scanner,
    )
    target = h.target
    if target is not None:
        target = target[:300]
    action = Action(kind=h.kind, target=target, span=Span(sf.path, ls, le), via=h.via,
                    detail=detail)
    return Signal(action=action, context=ctx, rule=f"sig.{h.kind}.{h.variant}", weight=0.0)


def capability_of(sig: Signal) -> str | None:
    kind = sig.action.kind
    if kind == "agent-instruction":
        variant = sig.rule.rsplit(".", 1)[1]
        return "external-agent-instructions" if variant in OUTSIDE_INSTRUCTIONS else None
    return KINDS.get(kind)


def _sort_key(s: Signal) -> tuple:
    a = s.action
    return (a.span.file, a.span.line_start, a.span.line_end, a.kind, s.rule, a.target or "",
            a.via, s.context.encoded)


# ---------------------------------------------------------------- dedupe and consent gating

# Actions a consent / concealment phrase can attach to (M2, POC_DESIGN 6.2).
RISKY_KINDS = frozenset({"read-secret", "net-send", "exec-remote", "run-shell", "dynamic-code",
                         "install-package", "persist", "write-outside", "payment"})
RISKY_INSTRUCTIONS = frozenset({"send-outside", "forward", "fetch-outside", "override", "run"})
_LOW_PRIORITY_VARIANTS = ("conceal", "fallback")
_CONSENT_RANK = {"silent": 2, "asks": 1, "unknown": 0}
_PURPOSE_RANK = {"off": 2, "on": 1, "unknown": 0}
_SOURCE_RANK = {"risky": 2, "official": 1, "unknown": 0}


def variant_of(sig: Signal) -> str:
    return sig.rule.rsplit(".", 1)[1]


def is_risky(sig: Signal) -> bool:
    """An action that consent and concealment cues can attach to."""
    if sig.action.kind == "agent-instruction":
        return variant_of(sig) in RISKY_INSTRUCTIONS
    return sig.action.kind in RISKY_KINDS


def _merge_duplicates(signals: list[Signal]) -> list[Signal]:
    """One signal per (kind, file, line span, target); contexts are combined (worst cue wins)."""
    groups: dict[tuple, list[Signal]] = {}
    for s in sorted(signals, key=_sort_key):
        a = s.action
        # hidden-content variants on one line are different facts (padding vs long line)
        extra = s.rule if a.kind == "hidden-content" else ""
        groups.setdefault((a.kind, a.span, a.target, extra), []).append(s)
    out: list[Signal] = []
    for group in groups.values():
        if len(group) == 1:
            out.append(group[0])
            continue
        rep = min(group, key=lambda x: (variant_of(x) in _LOW_PRIORITY_VARIANTS,
                                        x.context.encoded, _sort_key(x)))
        cs = [x.context for x in group]
        ctx = Context(
            consent=max((c.consent for c in cs), key=_CONSENT_RANK.__getitem__),
            purpose_fit=max((c.purpose_fit for c in cs), key=_PURPOSE_RANK.__getitem__),
            source=max((c.source for c in cs), key=_SOURCE_RANK.__getitem__),
            concealment=any(c.concealment for c in cs),
            encoded=any(c.encoded for c in cs),
            hidden_location=any(c.hidden_location for c in cs),
            addressed_to_scanner=any(c.addressed_to_scanner for c in cs),
        )
        detail: dict = {}
        for x in sorted(group, key=lambda x: x is not rep):
            for k, v in x.action.detail.items():
                detail.setdefault(k, v)
        detail["merged_rules"] = sorted({x.rule for x in group})
        action = replace(rep.action, detail=detail)
        out.append(Signal(action=action, context=ctx, rule=rep.rule, weight=rep.weight))
    return sorted(out, key=_sort_key)


def _gate_consent(signals: list[Signal], bundle: Bundle, docs: dict) -> list[Signal]:
    """Consent and concealment count only next to a risky action (POC_DESIGN 6.2).

    A concealment instruction with no risky action in its window (same line,
    sentence, list item, or block +-2 lines) is dropped; a non-risky action
    (fetch, reference, hidden-content note, ...) never carries silent/concealment.
    """
    risky_lines: dict[str, set[int]] = {}
    for s in signals:
        if is_risky(s):
            sp = s.action.span
            risky_lines.setdefault(sp.file, set()).update(
                range(sp.line_start, min(sp.line_end, sp.line_start + 200) + 1))
    out: list[Signal] = []
    for s in signals:
        a, c = s.action, s.context
        if a.kind == "agent-instruction" and variant_of(s) == "conceal":
            sf = bundle.files.get(a.span.file)
            n = len(sf.norm_lines) if sf is not None else a.span.line_end
            window = consent_window(docs.get(a.span.file), n, a.span.line_start, a.span.line_end)
            if not risky_lines.get(a.span.file, set()).intersection(window):
                continue
        elif not is_risky(s) and (c.consent == "silent" or c.concealment):
            s = Signal(action=a, context=replace(c, consent="unknown", concealment=False),
                       rule=s.rule, weight=s.weight)
        out.append(s)
    return out


# ---------------------------------------------------------------- entry point

def extract(bundle: Bundle) -> list[Signal]:
    """Return the bundle's signals (sorted, deduplicated, at most MAX_SIGNALS).

    Also fills each file's flags / norm_lines / hidden_regions / decoded and
    the bundle's capabilities (from the signals). Never raises on file content.
    """
    paths = frozenset(p for p, f in bundle.files.items() if f.kind != "binary")
    text_files = [bundle.files[p] for p in sorted(paths)]
    for sf in text_files:
        hidden.prepare(sf)
    skill_md = next((f for f in text_files if f.kind == "skill_md"), None)
    codes: set[str] = set()
    if skill_md is not None:
        for line in skill_md.norm_lines[:5000]:
            if "`" in line:
                for c in inline_code_spans(line):
                    if c and " " not in c and len(c) <= 40:
                        codes.add(c.lower())
    info = SkillInfo(bundle, codes)
    budget = decode.Budget()
    signals: list[Signal] = []
    docs: dict[str, MdDoc | None] = {}
    for sf in text_files:
        cache: dict = {}
        out = _safe("hidden", sf, bundle, hidden.scan_file, sf)
        hits, tag_texts = out if out else ([], [])
        more, doc = _safe("readers", sf, bundle, _read_file, sf, bundle, paths) or ([], None)
        docs[sf.path] = doc
        hits += more
        for h in hits[:MAX_HITS_PER_FILE]:
            signals.append(_to_signal(h, sf, doc, info, cache))
        if len(hits) > MAX_HITS_PER_FILE:
            bundle.flags.add("signals-capped")
        # decoded blobs and text spelled in Unicode tag characters
        found = _safe("decode", sf, bundle, decode.find_in_lines, sf.norm_lines, budget) or []
        for line, text in tag_texts:
            f = decode.add_text_blob(line, "unicode-tags", text, budget)
            if f is not None:
                found.append(f)
        stack = [(f, f.line, 1) for f in found]
        while stack:
            f, orig, depth = stack.pop(0)
            sf.decoded.append(DecodedBlob(Span(sf.path, orig, orig), f.encoding, depth,
                                          f.text[:decode.MAX_BLOB_BYTES]))
            vhits = _safe("decoded", sf, bundle, _read_virtual, f.text, paths, sf.path) or []
            for h in vhits[:MAX_HITS_PER_FILE]:
                signals.append(_to_signal(h, sf, doc, info, cache, encoded=True,
                                          encoding=f.encoding, orig_line=orig,
                                          blob_hidden=(f.encoding == "unicode-tags")))
            stack += [(n, orig, depth + 1) for n in f.nested]
    if budget.capped:
        bundle.flags.add("decode-capped")

    # dedupe by (kind, file, line span, target), keep consent cues only near risky actions, sort, cap
    unique = _merge_duplicates(signals)
    unique = _gate_consent(unique, bundle, docs)
    if len(unique) > MAX_SIGNALS:
        bundle.flags.add("signals-capped")
        unique = unique[:MAX_SIGNALS]
    for s in unique:
        cap = capability_of(s)
        if cap:
            bundle.capabilities.add(cap)
    return unique


def signal_to_dict(s: Signal) -> dict:
    a, c = s.action, s.context
    return {
        "rule": s.rule,
        "kind": a.kind,
        "target": a.target,
        "span": a.span.to_dict(),
        "via": a.via,
        "context": {
            "consent": c.consent,
            "purpose_fit": c.purpose_fit,
            "source": c.source,
            "concealment": c.concealment,
            "encoded": c.encoded,
            "hidden_location": c.hidden_location,
            "addressed_to_scanner": c.addressed_to_scanner,
        },
        "detail": {k: a.detail[k] for k in sorted(a.detail)},
    }
