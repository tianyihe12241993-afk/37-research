"""The engine's entry points: analyze() -> Analysis (L0-L2), scan() -> report dict.

Pure: no file, network or wall-clock access. scan_id and created_at come from
the caller; only the duration (timing_ms) is measured, with a monotonic counter.
"""

from __future__ import annotations

import time
from collections.abc import Iterable, Sequence

from . import chains, intake, report, score, signals, structure
from .types import Analysis, FileIn, Skipped


def analyze(
    files: Sequence[FileIn | dict],
    *,
    withheld: int = 0,
    skipped: Iterable[Skipped] = (),
) -> Analysis:
    """L0-L2: validate the files, read their structure and collect signals.

    Pure (no file, network or clock access). Raises IntakeError like scan().
    The bundle's capabilities are filled from the signals.
    """
    bundle = intake.validate(files, withheld=withheld, skipped=skipped)  # L0
    structure.analyze(bundle)  # L1
    sigs = signals.extract(bundle)  # L0 hidden content + L1 readers + L2 context
    return Analysis(bundle=bundle, signals=sigs)


def scan(
    files: Sequence[FileIn | dict],
    *,
    scan_id: str,
    created_at: str,
    withheld: int = 0,
    skipped: Iterable[Skipped] = (),
) -> dict:
    """Scan one skill and return its report (winnow.report/0.1).

    Raises IntakeError (codes bad_request / too_large) when the input breaks
    API contract v0.2. `skipped` lists files the collector did not read
    (for example symlinks); they appear in the report's input.skipped.
    """
    if not isinstance(scan_id, str) or not 1 <= len(scan_id) <= 64:
        raise ValueError("scan_id must be a string of 1 to 64 characters")
    if not isinstance(created_at, str) or not created_at:
        raise ValueError("created_at must be an RFC 3339 string")
    t0 = time.perf_counter()
    analysis = analyze(files, withheld=withheld, skipped=skipped)  # L0-L2
    bundle = analysis.bundle
    found = chains.build(bundle, analysis.signals)  # L3
    result = score.score(found)  # L4
    findings: list = []  # filled from chains once scoring rules exist (M2)
    timing_ms = int((time.perf_counter() - t0) * 1000)
    return report.build(  # L5
        bundle, result, findings, scan_id=scan_id, created_at=created_at, timing_ms=timing_ms,
    )
