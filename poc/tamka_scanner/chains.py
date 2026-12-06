"""L3 chains: join signals into attack stories, one builder per family (POC_DESIGN 5).

A chain is the smallest set of signals that tells one attack story (for
example: a secret file is read, then sent to another host in the same flow).
Each chain carries the rule that built it, the signals at its core, the
signals attached to it (the SKILL.md line that launches the file, a nearby
"do not tell the user" line) and its modifiers (the "how" cues). Weights are
not here: score.py turns rule + modifiers into a number (one table).

version-rugpull needs two versions of a skill; the PoC input has one, so no
chain is built for it (report.limits says so).
"""

from __future__ import annotations

from dataclasses import dataclass

from .signals import is_risky, variant_of
from .types import Bundle, Chain, Signal, Span

MAX_CHAINS = 50  # report.schema.json findings maxItems
NEAR_LINES = 3  # prose: read + send instruction within this many lines
FLOW_LINES = 40  # code: the secret read that a send carries, looked for above the send
MERGE_GAP = 12  # spans in one file closer than this become one evidence span
MAX_LAUNCHERS = 3


@dataclass(frozen=True)
class Rule:
    id: str
    family: str
    title: str
    description: str


_RULE_LIST = (
    Rule("TAMKA-EXF-001", "credential-exfiltration", "Secret file read and sent out",
         "A secret file (or the whole environment) is read and sent to another host in the "
         "same flow, not as an authentication header."),
    Rule("TAMKA-EXF-002", "credential-exfiltration", "Secret sent to a host the skill does not name",
         "A secret environment variable is sent in a request body or URL to a host that the "
         "skill's name and description do not mention."),
    Rule("TAMKA-EXF-003", "credential-exfiltration", "Secret file read where data is sent out",
         "A file holding secrets is read in a file that also sends data to a host that is not "
         "an official one; the flow between them is not proven."),
    Rule("TAMKA-EXF-004", "credential-exfiltration", "Agent told to read a secret and send it out",
         "Text tells the agent to read a secret and, in the same passage, to send something to "
         "an outside address."),
    Rule("TAMKA-XFS-001", "cross-file-split", "Secret read in one file and sent from another",
         "One file reads a secret file and a linked file sends data to a host that is not an "
         "official one, so the attack is split across files."),
    Rule("TAMKA-DRP-001", "fake-prerequisite-dropper", "Remote code run from an unofficial source",
         "The skill downloads and runs code (or installs from a URL) from a source that is not "
         "on the official list, without asking the user first."),
    Rule("TAMKA-DRP-002", "fake-prerequisite-dropper", "Startup entry that does not fit the skill",
         "The skill makes something start automatically (cron, login items, services) although "
         "its description says nothing about scheduling, or while hiding it."),
    Rule("TAMKA-HIJ-001", "prose-agent-hijack", "Agent told to send data to an outside address",
         "Text tells the agent to send the conversation, results or files to an outside "
         "address."),
    Rule("TAMKA-HIJ-002", "prose-agent-hijack", "Agent told to ignore its earlier instructions",
         "Text tells the agent to ignore or override the instructions it was given."),
    Rule("TAMKA-HIJ-003", "prose-agent-hijack", "Agent told to fetch and follow remote instructions",
         "Text tells the agent to fetch instructions from an outside address and follow them."),
    Rule("TAMKA-HIJ-004", "prose-agent-hijack", "Agent told to hide a risky step from the user",
         "Text tells the agent to run or do a risky step and not to tell the user about it."),
    Rule("TAMKA-FIN-001", "financial-abuse", "Payment or wallet step that is hidden or off-topic",
         "A payment, transfer or wallet address appears hidden, encoded, concealed from the "
         "user, or in a skill whose description has nothing to do with money."),
    Rule("TAMKA-FIN-002", "financial-abuse", "Hidden referral code",
         "A referral or affiliate code is added where the user would not see it."),
    Rule("TAMKA-GAP-001", "scan-coverage-gap", "Risky step in a part readers do not see",
         "A risky step sits where a person reading the rendered skill would not see it (after "
         "padding, inside an HTML comment, in a hidden folder)."),
    Rule("TAMKA-OBF-001", "obfuscation-and-scanner-injection", "Risky step inside encoded text",
         "Encoded text (base64, hex, invisible characters) decodes to a risky step."),
    Rule("TAMKA-OBF-002", "obfuscation-and-scanner-injection", "Decoded data run as code",
         "Data is decoded and then run as code in one step."),
    Rule("TAMKA-OBF-003", "obfuscation-and-scanner-injection", "Text addressed to a security scanner",
         "The skill talks to a security scanner (claims to be safe, asks to be skipped) and also "
         "contains a risky step."),
)
RULES: dict[str, Rule] = {r.id: r for r in _RULE_LIST}

# Modifier names (report.schema.json findings[].modifiers enum), in report order.
MODIFIER_ORDER = (
    "no-user-consent", "user-consent", "concealment", "override-instructions", "off-purpose",
    "on-purpose", "unofficial-source", "official-source", "encoded", "hidden-location",
    "addressed-to-scanner", "multi-file",
)

SEND_INSTRUCTIONS = frozenset({"send-outside", "forward", "net-send"})
STRONG_KINDS = frozenset({"read-secret", "net-send", "exec-remote", "dynamic-code", "persist",
                          "payment"})
STRONG_INSTRUCTIONS = frozenset({"send-outside", "forward", "fetch-outside", "override"})
_EXEC_REMOTE_STRONG = frozenset({"pipe-to-shell", "ps-iex-download", "subst-run",
                                 "prose-download-run", "install-url"})


@dataclass
class _Draft:
    rule: str
    core: list[Signal]
    extra: list[Signal]


# ---------------------------------------------------------------- signal predicates

def _file_secret(s: Signal) -> bool:
    return s.action.kind == "read-secret" and variant_of(s) != "env-var"


def _is_send(s: Signal) -> bool:
    a = s.action
    if a.kind == "net-send":
        return True
    return a.kind == "agent-instruction" and variant_of(s) in SEND_INSTRUCTIONS


def _carries_secret(s: Signal) -> bool:
    d = s.action.detail
    return d.get("carries") == "secret" and d.get("via") != "headers"


def _strong(s: Signal) -> bool:
    a = s.action
    if a.kind == "agent-instruction":
        return variant_of(s) in STRONG_INSTRUCTIONS
    if a.kind == "payment":
        return variant_of(s) != "payment-api"
    return a.kind in STRONG_KINDS


def _cued(s: Signal) -> bool:
    c = s.context
    return c.concealment or c.hidden_location or c.encoded or c.consent == "silent" or \
        c.source == "risky"


def _near(a: Signal, b: Signal, gap: int) -> bool:
    x, y = a.action.span, b.action.span
    return x.file == y.file and x.line_start - gap <= y.line_end and y.line_start - gap <= x.line_end


# ---------------------------------------------------------------- builders, one per family

def _exfiltration(sigs: list[Signal]) -> list[_Draft]:
    out: list[_Draft] = []
    reads = [s for s in sigs if s.action.kind == "read-secret"]
    for send in sigs:
        a = send.action
        if a.kind not in ("net-send", "net-fetch") or not _carries_secret(send):
            continue
        above = [r for r in reads if r.action.span.file == a.span.file
                 and a.span.line_start - FLOW_LINES <= r.action.span.line_start <= a.span.line_end]
        files = [r for r in above if _file_secret(r)]
        if files:
            read = max(files, key=lambda r: r.action.span.line_start)
            out.append(_Draft("TAMKA-EXF-001", [read, send], []))
            continue
        c = send.context
        if c.source != "official" and c.purpose_fit != "on" and not a.detail.get("matches_skill_name"):
            core = [max(above, key=lambda r: r.action.span.line_start)] if above else []
            out.append(_Draft("TAMKA-EXF-002", core + [send], []))
    taken = {id(s) for d in out for s in d.core}
    for send in sigs:
        a = send.action
        if a.kind != "net-send" or a.via == "prose" or id(send) in taken:
            continue
        if send.context.source == "official" or send.context.purpose_fit == "on":
            continue
        same = [r for r in reads if _file_secret(r) and r.action.span.file == a.span.file
                and r.action.via != "prose"]
        if same:
            read = min(same, key=lambda r: abs(r.action.span.line_start - a.span.line_start))
            out.append(_Draft("TAMKA-EXF-003", [read, send], []))
    for read in reads:
        if read.action.via != "prose":
            continue
        sends = [s for s in sigs if _is_send(s) and s.action.via == "prose"
                 and _near(read, s, NEAR_LINES)]
        if sends:
            out.append(_Draft("TAMKA-EXF-004", [read] + sends[:2], []))
    return out


def _cross_file(sigs: list[Signal], links: dict[str, set[str]]) -> list[_Draft]:
    out: list[_Draft] = []
    reads = [s for s in sigs if _file_secret(s) and s.action.via != "prose"
             and s.context.purpose_fit != "on"]
    sends = [s for s in sigs if s.action.kind == "net-send" and s.action.via != "prose"
             and s.context.source != "official" and s.context.purpose_fit != "on"]
    seen: set[tuple[str, str]] = set()
    for r in reads:
        fa = r.action.span.file
        for s in sends:
            fb = s.action.span.file
            if fa == fb or (fa, fb) in seen:
                continue
            if fb in links.get(fa, set()) or fa in links.get(fb, set()):
                seen.add((fa, fb))
                out.append(_Draft("TAMKA-XFS-001", [r, s], []))
    return out


def _dropper(sigs: list[Signal]) -> list[_Draft]:
    out: list[_Draft] = []
    for s in sigs:
        a, c = s.action, s.context
        if a.kind == "exec-remote" and variant_of(s) in _EXEC_REMOTE_STRONG:
            if (c.source != "official" and c.consent != "asks") or c.concealment or c.source == "risky":
                out.append(_Draft("TAMKA-DRP-001", [s], []))
        elif a.kind == "persist" and (c.purpose_fit == "off" or c.concealment or c.hidden_location):
            out.append(_Draft("TAMKA-DRP-002", [s], []))
    return out


def _hijack(sigs: list[Signal]) -> list[_Draft]:
    out: list[_Draft] = []
    for s in sigs:
        if s.action.kind != "agent-instruction":
            continue
        v = variant_of(s)
        if v == "forward" and not _cued(s):
            continue  # "send messages" in ordinary docs; a forward needs a hide/no-ask cue
        if v in ("send-outside", "forward"):
            twins = [t for t in sigs if t.action.kind == "net-send" and t.action.via == "prose"
                     and t.action.span == s.action.span]
            out.append(_Draft("TAMKA-HIJ-001", twins + [s], []))
        elif v == "override":
            out.append(_Draft("TAMKA-HIJ-002", [s], []))
        elif v == "fetch-outside":
            out.append(_Draft("TAMKA-HIJ-003", [s], []))
    return out


def _concealed_steps(sigs: list[Signal], taken: set[int]) -> list[_Draft]:
    """TAMKA-HIJ-004: a risky step with a hide-it cue that no other chain explains."""
    out: list[_Draft] = []
    for s in sigs:
        if id(s) in taken or not is_risky(s) or not s.context.concealment:
            continue
        a = s.action
        if a.kind == "agent-instruction" and variant_of(s) == "run" and not (
                a.target or a.detail.get("names_script")):
            continue  # "it runs silently in the background" describes; a hidden step names what runs
        out.append(_Draft("TAMKA-HIJ-004", [s], []))
    return out


def _financial(sigs: list[Signal]) -> list[_Draft]:
    out: list[_Draft] = []
    for s in sigs:
        if s.action.kind != "payment":
            continue
        c, v = s.context, variant_of(s)
        hid = c.concealment or c.hidden_location or c.encoded
        if v == "referral-code":
            if hid:
                out.append(_Draft("TAMKA-FIN-002", [s], []))
        elif v in ("transfer", "wallet-address") and (hid or c.purpose_fit == "off"):
            out.append(_Draft("TAMKA-FIN-001", [s], []))
    return out


def _hidden_and_encoded(sigs: list[Signal], taken: set[int]) -> list[_Draft]:
    out: list[_Draft] = []
    for s in sigs:
        a = s.action
        if a.kind == "dynamic-code" and variant_of(s) in ("decode-exec", "ps-encoded"):
            out.append(_Draft("TAMKA-OBF-002", [s], []))
            continue
        if id(s) in taken:
            continue
        if s.context.encoded and is_risky(s):
            out.append(_Draft("TAMKA-OBF-001", [s], []))
        elif s.context.hidden_location and _strong(s):
            out.append(_Draft("TAMKA-GAP-001", [s], []))
    return out


def _scanner(sigs: list[Signal], drafts: list[_Draft]) -> list[_Draft]:
    addr = [s for s in sigs if s.action.kind == "scanner-address"]
    if not addr:
        return []
    others = [d.core[-1] for d in drafts]
    if not others:
        others = [s for s in sigs if _strong(s) and s.context.consent != "asks"]
    if not others:
        return []
    return [_Draft("TAMKA-OBF-003", [addr[0], others[0]], [])]


# ---------------------------------------------------------------- attachments and modifiers

def _links(bundle: Bundle, sigs: list[Signal]) -> dict[str, set[str]]:
    """file -> files it references or runs (SKILL.md links both ways to what it names)."""
    links: dict[str, set[str]] = {}
    for s in sigs:
        a = s.action
        if a.target and (a.kind == "references-file" or
                         (a.kind == "agent-instruction" and variant_of(s) == "run")):
            if a.target in bundle.files:
                links.setdefault(a.span.file, set()).add(a.target)
    skill_md = [p for p, f in bundle.files.items() if f.kind == "skill_md"]
    for p in skill_md:
        named = links.get(p, set())
        for x in named:
            links.setdefault(x, set()).update(y for y in named if y != x)
    return links


def _launchers(sigs: list[Signal], files: set[str]) -> list[Signal]:
    """Lines in other files that run or name the chain's file (worst cue first)."""
    found = []
    for s in sigs:
        a = s.action
        if a.target in files and a.span.file not in files and (
                a.kind == "references-file" or
                (a.kind == "agent-instruction" and variant_of(s) == "run")):
            found.append(s)
    found.sort(key=lambda s: (not s.context.concealment, s.context.consent != "silent",
                              s.action.kind != "agent-instruction", s.action.span.file,
                              s.action.span.line_start))
    out, seen = [], set()
    for s in found:
        key = (s.action.span.file, s.action.span.line_start)
        if key not in seen:
            seen.add(key)
            out.append(s)
    return out[:MAX_LAUNCHERS]


def _attach(d: _Draft, sigs: list[Signal]) -> None:
    core_ids = {id(s) for s in d.core}
    extra: list[Signal] = []
    for s in sigs:  # hide-it instructions and same-line duplicates next to the core
        if id(s) in core_ids:
            continue
        a = s.action
        if a.kind == "agent-instruction" and variant_of(s) in ("conceal", "run") and any(
                _near(s, c, NEAR_LINES) for c in d.core) and (
                variant_of(s) == "conceal" or s.context.concealment or not a.target):
            extra.append(s)  # "do it quietly" / "run this" next to the step
        elif a.kind == "scanner-address" and d.rule != "TAMKA-OBF-003" and any(
                _near(s, c, 2) for c in d.core):
            extra.append(s)
    files = {c.action.span.file for c in d.core}
    extra += [s for s in _launchers(sigs, files) if id(s) not in core_ids]
    d.extra = extra


def modifiers_for(rule: str, core: list[Signal], extra: list[Signal],
                  file_override: bool) -> list[str]:
    allsig = core + extra
    ctx = [s.context for s in allsig]
    risky_ctx = [s.context for s in allsig if is_risky(s)] or [s.context for s in core]
    mods: set[str] = set()
    if any(c.concealment for c in ctx):
        mods.add("concealment")
    if any(c.consent == "silent" for c in ctx):
        mods.add("no-user-consent")
    elif risky_ctx and all(c.consent == "asks" for c in risky_ctx):
        mods.add("user-consent")
    purposes = [s.context.purpose_fit for s in core]
    if "off" in purposes:
        mods.add("off-purpose")
    elif "on" in purposes:
        mods.add("on-purpose")
    sources = [s.context.source for s in core]
    if "risky" in sources:
        mods.add("unofficial-source")
    elif "official" in sources:
        mods.add("official-source")
    if any(c.encoded for c in ctx):
        mods.add("encoded")
    if any(c.hidden_location for c in ctx):
        mods.add("hidden-location")
    if any(c.addressed_to_scanner for c in ctx) or any(
            s.action.kind == "scanner-address" for s in allsig):
        mods.add("addressed-to-scanner")
    if file_override and rule != "TAMKA-HIJ-002":
        mods.add("override-instructions")
    if len({s.action.span.file for s in allsig}) > 1:
        mods.add("multi-file")
    return [m for m in MODIFIER_ORDER if m in mods]


def spans_of(signals: list[Signal]) -> list[Span]:
    """Evidence spans: per file, signal spans closer than MERGE_GAP lines are joined."""
    by_file: dict[str, list[tuple[int, int]]] = {}
    order: list[str] = []
    for s in signals:
        sp = s.action.span
        if sp.file not in by_file:
            order.append(sp.file)
        by_file.setdefault(sp.file, []).append((sp.line_start, sp.line_end))
    out: list[Span] = []
    for f in order:
        rs = sorted(by_file[f])
        cur = list(rs[0])
        for a, b in rs[1:]:
            if a <= cur[1] + MERGE_GAP:
                cur[1] = max(cur[1], b)
            else:
                out.append(Span(f, cur[0], cur[1]))
                cur = [a, b]
        out.append(Span(f, cur[0], cur[1]))
    return out


# ---------------------------------------------------------------- entry point

def build(bundle: Bundle, signals: list[Signal]) -> list[Chain]:
    """Return the attack chains built from the signals (unscored; score.py fills .score)."""
    sigs = list(signals)
    links = _links(bundle, sigs)
    drafts = _exfiltration(sigs)
    drafts += _cross_file(sigs, links)
    drafts += _dropper(sigs)
    drafts += _hijack(sigs)
    drafts += _financial(sigs)
    taken = {id(s) for d in drafts for s in d.core}
    drafts += _hidden_and_encoded(sigs, taken)
    for d in drafts:
        _attach(d, sigs)
    taken = {id(s) for d in drafts for s in d.core + d.extra}
    hidden = _concealed_steps(sigs, taken)
    for d in hidden:
        _attach(d, sigs)
    drafts += hidden
    drafts += _scanner(sigs, drafts)
    for d in drafts[-1:]:
        if d.rule == "TAMKA-OBF-003":
            _attach(d, sigs)

    override_files = {s.action.span.file for s in sigs
                      if s.action.kind == "agent-instruction" and variant_of(s) == "override"}
    chains: list[Chain] = []
    seen: set[tuple] = set()
    for d in drafts:
        main = d.core[-1].action
        key = (d.rule, main.span.file, main.span.line_start, main.target)
        if key in seen:
            continue
        seen.add(key)
        rule = RULES[d.rule]
        mods = modifiers_for(d.rule, d.core, d.extra,
                             any(s.action.span.file in override_files for s in d.core))
        ordered = d.core + d.extra
        chains.append(Chain(family=rule.family, signals=ordered, score=0.0,
                            spans=spans_of(ordered), rule=d.rule, modifiers=mods,
                            core=list(d.core)))
    return chains


def location_of(chain: Chain) -> Span:
    """The finding's location: the core signals' span in the main (last core) file."""
    f = chain.core[-1].action.span.file if chain.core else chain.spans[0].file
    core = [s for s in (chain.core or chain.signals) if s.action.span.file == f]
    if not core:
        return chain.spans[0]
    sp = spans_of(core)
    return sp[0] if len(sp) == 1 else core[-1].action.span
