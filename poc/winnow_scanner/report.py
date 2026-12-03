"""L5 report: build the report dict (report.schema.json, winnow.report/0.1)."""

from __future__ import annotations

from . import __version__
from .intake import MAX_LINE_CHARS
from .score import CALIBRATION, THRESHOLD_HIGH, THRESHOLD_MEDIUM, ScoreResult
from .types import Bundle, Finding

SCHEMA_VERSION = "winnow.report/0.1"
SCANNER_NAME = "winnow-scanner"
MAX_LIMIT_CHARS = 300  # report.schema.json limits[] maxLength

SUMMARY_EARLY = (
    "Early engine: it lists what the skill can do but does not score risk yet, "
    "so this result says nothing about safety."
)
LIMIT_STATIC = "Static analysis only. Nothing in the skill was executed."
LIMIT_NO_FETCH = "Links and downloads named in the skill were not fetched."
LIMIT_ENGINE = "Engine M1: signals are collected but not yet scored."
LIMIT_DECODE_CAP = (
    "Some encoded text was not decoded because the decoding limit for one skill was reached."
)
LIMIT_READER_ERROR = "A reader failed on part of the skill; that part was only partly analysed."

# Schema order of capabilities, so the list is stable.
CAPABILITY_ORDER = (
    "network-send", "network-fetch", "reads-secrets", "runs-downloaded-code",
    "installs-packages", "runs-shell", "writes-startup-files", "writes-outside-workspace",
    "contains-binaries", "external-agent-instructions", "handles-payments",
)


def _plural(n: int, one: str, many: str) -> str:
    return one if n == 1 else many


def _limit_with_path(prefix: str, path: str, suffix: str = ".") -> str:
    room = MAX_LIMIT_CHARS - len(prefix) - len(suffix)
    if len(path) > room:
        path = path[: max(room - 3, 0)] + "..."
    return prefix + path + suffix


def limits_for(bundle: Bundle) -> list[str]:
    limits = [LIMIT_STATIC, LIMIT_NO_FETCH, LIMIT_ENGINE]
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
    return limits


def summary_for(result: ScoreResult) -> str:
    return SUMMARY_EARLY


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
        "summary": summary_for(result),
        "findings": [f.to_dict() for f in findings],
        "capabilities": capabilities,
        "timing_ms": max(int(timing_ms), 0),
        "limits": limits_for(bundle),
    }
