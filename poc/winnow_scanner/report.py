"""L5 report: the report dict (report.schema.json, winnow.report/0.1), findings,
a plain summary from the top chain, and SARIF 2.1.0 (to_sarif)."""

from __future__ import annotations

import re

from . import __version__
from .chains import RULES, location_of
from .intake import MAX_LINE_CHARS
from .score import (CALIBRATION, MAX_CAPABILITY_SCORE, THRESHOLD_HIGH, THRESHOLD_MEDIUM,
                    ScoreResult)
from .types import Bundle, Chain, Finding

SCHEMA_VERSION = "winnow.report/0.1"
SCANNER_NAME = "winnow-scanner"
MAX_LIMIT_CHARS = 300  # report.schema.json limits[] maxLength
MAX_FINDINGS = 50
MAX_EXCERPT_LINES = 8
MAX_EXCERPT_CHARS = 300
MAX_SUMMARY = 600
MAX_EXPLANATION = 600

LIMIT_STATIC = "Static analysis only. Nothing in the skill was executed."
LIMIT_NO_FETCH = "Links and downloads named in the skill were not fetched."
LIMIT_ENGINE = (
    "Engine M2, score v0: hand-set weights and offline host lists; risk is an estimate, "
    "not proof either way."
)
LIMIT_ONE_VERSION = (
    "Only one version of the skill was scanned, so changes between versions "
    "(version-rugpull) were not checked."
)
LIMIT_DECODE_CAP = (
    "Some encoded text was not decoded because the decoding limit for one skill was reached."
)
LIMIT_READER_ERROR = "A reader failed on part of the skill; that part was only partly analysed."
LIMIT_FINDINGS_CAP = "Only the 50 strongest findings are listed."

# Schema order of capabilities, so the list is stable.
CAPABILITY_ORDER = (
    "network-send", "network-fetch", "reads-secrets", "runs-downloaded-code",
    "installs-packages", "runs-shell", "writes-startup-files", "writes-outside-workspace",
    "contains-binaries", "external-agent-instructions", "handles-payments",
)
CAPABILITY_WORDS = {
    "network-send": "send data out", "network-fetch": "fetch from the network",
    "reads-secrets": "read secrets", "runs-downloaded-code": "run downloaded code",
    "installs-packages": "install packages", "runs-shell": "run shell commands",
    "writes-startup-files": "write startup files",
    "writes-outside-workspace": "write outside its folder",
    "contains-binaries": "ship binary files",
    "external-agent-instructions": "tell the agent to contact outside addresses",
    "handles-payments": "handle payments",
}
MODIFIER_WORDS = {
    "no-user-consent": "the user is not asked",
    "user-consent": "the user is asked first",
    "concealment": "the step is hidden from the user",
    "override-instructions": "the same file tells the agent to ignore its instructions",
    "off-purpose": "it does not fit what the skill says it does",
    "on-purpose": "it fits what the skill says it does",
    "unofficial-source": "the host is a kind often used by attackers",
    "official-source": "the host is an official one",
    "encoded": "it is encoded",
    "hidden-location": "it sits where a reader would not see it",
    "addressed-to-scanner": "the text talks to a security scanner",
    "multi-file": "the story spans several files",
}

# ---------------------------------------------------------------- masking

_TOKEN_RE = re.compile(
    r"(sk-[A-Za-z0-9_-]{16,}|sk_(?:live|test)_[A-Za-z0-9]{10,}|gh[pousr]_[A-Za-z0-9]{20,}"
    r"|github_pat_[A-Za-z0-9_]{20,}|xox[abposr]-[A-Za-z0-9-]{10,}|AKIA[0-9A-Z]{16}"
    r"|AIza[0-9A-Za-z_-]{30,}|glpat-[A-Za-z0-9_-]{16,}|hf_[A-Za-z0-9]{20,}"
    r"|eyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,})"
)
_ASSIGN_RE = re.compile(
    r"""(?i)\b([a-z0-9_.-]*(?:api[_-]?key|apikey|token|secret|passw(?:or)?d|passwd|pwd|auth|bearer|private[_-]?key)[a-z0-9_-]*['"]?\s*[:=]\s*['"]?)([^\s'"`,;)}{]{6,})"""
)
_BEARER_RE = re.compile(r"(?i)\b(bearer\s+)([A-Za-z0-9._~+/=-]{12,})")
_PEM_RE = re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")
_LONG_RE = re.compile(r"(?<![A-Za-z0-9+/_-])(?=[A-Za-z0-9+/_-]*[0-9])(?=[A-Za-z0-9+/_-]*[A-Za-z])"
                      r"[A-Za-z0-9+/_-]{40,}={0,2}")
MASK = "****"


def _code_like(value: str) -> bool:
    return value.startswith(("$", "os.", "process.", "env", "getenv", "self.", "args", "<")) or \
        "(" in value or "[" in value or "${" in value


def mask_secrets(text: str) -> str:
    """Replace values that look like secrets with ****; names and code stay readable."""
    if _PEM_RE.search(text):
        return _PEM_RE.sub("-----BEGIN PRIVATE KEY----- " + MASK, text)
    text = _TOKEN_RE.sub(MASK, text)
    text = _BEARER_RE.sub(lambda m: m.group(1) + MASK, text)
    text = _ASSIGN_RE.sub(lambda m: m.group(0) if _code_like(m.group(2))
                          else m.group(1) + MASK, text)
    return _LONG_RE.sub(MASK, text)


# ---------------------------------------------------------------- limits

def _plural(n: int, one: str, many: str) -> str:
    return one if n == 1 else many


def _limit_with_path(prefix: str, path: str, suffix: str = ".") -> str:
    room = MAX_LIMIT_CHARS - len(prefix) - len(suffix)
    if len(path) > room:
        path = path[: max(room - 3, 0)] + "..."
    return prefix + path + suffix


def limits_for(bundle: Bundle, n_chains: int = 0) -> list[str]:
    limits = [LIMIT_STATIC, LIMIT_NO_FETCH, LIMIT_ENGINE, LIMIT_ONE_VERSION]
    if bundle.withheld:
        n = bundle.withheld
        limits.append(
            f"{n} {_plural(n, 'file was', 'files were')} withheld by the client "
            "(secret files or excluded folders) and not scanned."
        )
    if bundle.cuts:
        n = len(bundle.cuts)
        prefix = (
            f"{n} {_plural(n, 'line', 'lines')} longer than {MAX_LINE_CHARS:,} characters "
            f"{_plural(n, 'was', 'were')} cut for analysis; the first is in "
        )
        limits.append(_limit_with_path(prefix, bundle.cuts[0].path))
    if "decode-capped" in bundle.flags:
        limits.append(LIMIT_DECODE_CAP)
    if any(f.startswith("reader-error-") for f in bundle.flags):
        limits.append(LIMIT_READER_ERROR)
    if n_chains > MAX_FINDINGS:
        limits.append(LIMIT_FINDINGS_CAP)
    return limits


# ---------------------------------------------------------------- findings

def severity_for(score: float) -> str:
    if score >= THRESHOLD_HIGH:
        return "high"
    if score >= THRESHOLD_MEDIUM:
        return "medium"
    if score > MAX_CAPABILITY_SCORE:
        return "low"
    return "info"


def _cut(s: str, n: int) -> str:
    return s if len(s) <= n else s[: n - 3].rstrip() + "..."


def _excerpt(bundle: Bundle, chain: Chain) -> list[tuple[int, str]]:
    loc = location_of(chain)
    sf = bundle.files.get(loc.file)
    if sf is None or not sf.lines:
        return []
    lo = max(1, loc.line_start)
    hi = min(len(sf.lines), loc.line_end, lo + MAX_EXCERPT_LINES - 1)
    return [(n, _cut(mask_secrets(sf.lines[n - 1]), MAX_EXCERPT_CHARS)) for n in range(lo, hi + 1)]


def _modifier_sentence(mods: list[str]) -> str:
    words = [MODIFIER_WORDS[m] for m in mods]
    if not words:
        return ""
    text = words[0] if len(words) == 1 else ", ".join(words[:-1]) + " and " + words[-1]
    return text[0].upper() + text[1:] + "."


def explanation_for(chain: Chain) -> str:
    rule = RULES[chain.rule]
    files = sorted({s.action.span.file for s in chain.signals})
    where = "In " + ", ".join(files[:3]) + (" and others" if len(files) > 3 else "") + ": "
    text = where + rule.description[0].lower() + rule.description[1:]
    mods = _modifier_sentence(chain.modifiers)
    if mods:
        text += " " + mods
    return _cut(text, MAX_EXPLANATION)


def findings_for(bundle: Bundle, result: ScoreResult) -> list[Finding]:
    out: list[Finding] = []
    for c in result.chains:
        rule = RULES.get(c.rule)
        if rule is None or len(out) >= MAX_FINDINGS:
            continue  # a chain made outside chains.build() has no rule to report
        out.append(Finding(
            id=f"f{len(out) + 1}", rule=c.rule, title=rule.title, family=c.family,
            severity=severity_for(c.score), location=location_of(c),
            excerpt=_excerpt(bundle, c), explanation=explanation_for(c),
            modifiers=list(c.modifiers), contribution=round(min(max(c.score, 0.0), 1.0), 4),
        ))
    return out


# ---------------------------------------------------------------- summary

def summary_for(result: ScoreResult, bundle: Bundle | None = None) -> str:
    caps = [c for c in CAPABILITY_ORDER if bundle is not None and c in bundle.capabilities]
    if result.family == "none" or not result.chains:
        if caps:
            can = ", ".join(CAPABILITY_WORDS[c] for c in caps[:6])
            text = (f"{result.level.capitalize()} risk: no attack chain was found. "
                    f"The skill can {can}; each of these is common in normal skills.")
        else:
            text = (f"{result.level.capitalize()} risk: no attack chain was found and the skill "
                    "shows none of the listed capabilities.")
        return _cut(text, MAX_SUMMARY)
    top = result.chains[0]
    rule = RULES.get(top.rule)
    loc = location_of(top)
    what = rule.title.lower() if rule is not None else "an attack chain"
    text = (f"{result.level.capitalize()} risk ({top.family}): {what} "
            f"in {loc.file} line {loc.line_start}.")
    mods = _modifier_sentence(top.modifiers)
    if mods:
        text += " " + mods
    more = len({c.family for c in result.chains if c.score > MAX_CAPABILITY_SCORE}) - 1
    if more > 0:
        text += f" {more} other attack {_plural(more, 'family was', 'families were')} also seen."
    return _cut(text, MAX_SUMMARY)


# ---------------------------------------------------------------- report

def build(
    bundle: Bundle,
    result: ScoreResult,
    findings: list[Finding],
    *,
    scan_id: str,
    created_at: str,
    timing_ms: int,
) -> dict:
    line_count = sum(len(f.lines) for f in bundle.files.values())
    capabilities = [c for c in CAPABILITY_ORDER if c in bundle.capabilities]
    return {
        "schema_version": SCHEMA_VERSION,
        "scan_id": scan_id,
        "created_at": created_at,
        "scanner": {"name": SCANNER_NAME, "version": __version__, "mode": "static"},
        "input": {
            "skill_name": bundle.skill_name,
            "skill_description": bundle.skill_description,
            "file_count": len(bundle.files),
            "line_count": line_count,
            "bytes": bundle.text_bytes,
            "skipped": [s.to_dict() for s in bundle.skipped],
        },
        "verdict": {
            "risk": result.risk,
            "family": result.family,
            "evidence": [s.to_dict() for s in result.evidence],
        },
        "level": result.level,
        "thresholds": {
            "medium": THRESHOLD_MEDIUM,
            "high": THRESHOLD_HIGH,
            "calibration": CALIBRATION,
        },
        "summary": summary_for(result, bundle),
        "findings": [f.to_dict() for f in findings[:MAX_FINDINGS]],
        "capabilities": capabilities,
        "timing_ms": max(int(timing_ms), 0),
        "limits": limits_for(bundle, len(result.chains)),
    }


# ---------------------------------------------------------------- SARIF 2.1.0

SARIF_SCHEMA = "https://json.schemastore.org/sarif-2.1.0.json"
_SARIF_LEVEL = {"high": "error", "medium": "warning", "low": "note", "info": "none"}


def to_sarif(reports: list[dict]) -> dict:
    """One SARIF 2.1.0 log with one run; one result per finding of each report.

    Each report's skill folder label (if the caller put one in report["_skill"])
    prefixes the artifact URIs so results from several skills stay apart.
    """
    used: list[str] = []
    for rep in reports:
        for f in rep.get("findings", []):
            if f["rule"] not in used:
                used.append(f["rule"])
    used.sort()
    index = {r: i for i, r in enumerate(used)}
    rules = []
    for rid in used:
        r = RULES[rid]
        rules.append({
            "id": rid,
            "name": r.title,
            "shortDescription": {"text": r.title},
            "fullDescription": {"text": r.description},
            "defaultConfiguration": {"level": "warning"},
            "properties": {"family": r.family},
        })
    results = []
    for rep in reports:
        prefix = rep.get("_skill") or ""
        prefix = "" if prefix in ("", ".") else prefix.rstrip("/") + "/"
        for f in rep.get("findings", []):
            loc = f["location"]
            results.append({
                "ruleId": f["rule"],
                "ruleIndex": index[f["rule"]],
                "level": _SARIF_LEVEL[f["severity"]],
                "message": {"text": f["title"] + ". " + f["explanation"]},
                "locations": [{
                    "physicalLocation": {
                        "artifactLocation": {"uri": prefix + loc["file"]},
                        "region": {"startLine": loc["line_start"], "endLine": loc["line_end"]},
                    }
                }],
                "properties": {
                    "family": f["family"],
                    "severity": f["severity"],
                    "contribution": f["contribution"],
                    "modifiers": f["modifiers"],
                    "skillRisk": rep["verdict"]["risk"],
                    "skillLevel": rep["level"],
                },
            })
    return {
        "$schema": SARIF_SCHEMA,
        "version": "2.1.0",
        "runs": [{
            "tool": {"driver": {
                "name": SCANNER_NAME,
                "version": __version__,
                "semanticVersion": __version__,
                "rules": rules,
            }},
            "results": results,
            "columnKind": "unicodeCodePoints",
        }],
    }
