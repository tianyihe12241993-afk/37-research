"""L4 score: chains -> risk (0..1), family, level, evidence spans.

The thresholds are placeholders until calibration on real benign skills (M2).
"""

from __future__ import annotations

from dataclasses import dataclass, field

from .types import Chain, Span

THRESHOLD_MEDIUM = 0.40
THRESHOLD_HIGH = 0.80
CALIBRATION = (
    "Placeholder values; real cut-offs will be set so that about 1 in 100 "
    "real benign skills reaches high."
)
MAX_EVIDENCE = 64  # report.schema.json verdict.evidence maxItems


@dataclass
class ScoreResult:
    risk: float
    family: str
    level: str
    evidence: list[Span] = field(default_factory=list)


def level_for(risk: float) -> str:
    if risk >= THRESHOLD_HIGH:
        return "high"
    if risk >= THRESHOLD_MEDIUM:
        return "medium"
    return "low"


def score(chains: list[Chain]) -> ScoreResult:
    """Combine chain scores. No chains -> risk 0.0, family none, level low."""
    if not chains:
        return ScoreResult(risk=0.0, family="none", level="low", evidence=[])
    # Noisy-or: independent chains each add to the risk; the top chain names the family.
    rest = 1.0
    for c in chains:
        rest *= 1.0 - min(max(c.score, 0.0), 1.0)
    risk = round(min(max(1.0 - rest, 0.0), 1.0), 4)
    ordered = sorted(chains, key=lambda c: (-c.score, c.family))
    evidence: list[Span] = []
    seen: set[Span] = set()
    for c in ordered:
        for s in c.spans:
            if s not in seen and len(evidence) < MAX_EVIDENCE:
                seen.add(s)
                evidence.append(s)
    return ScoreResult(risk=risk, family=ordered[0].family, level=level_for(risk), evidence=evidence)
