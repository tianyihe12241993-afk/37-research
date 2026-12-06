"""L4 score v0: chains -> risk (0..1), family, level, evidence spans.

Transparent hand weights (POC_DESIGN 4, L4 v0), all in the two tables below:
a base score per chain rule, plus or minus one weight per modifier. A chain's
score is base + modifiers, clipped to 0..1. The skill's risk is the best
chain's score plus a small bonus for each further chain of another family
(at most MAX_BONUS). With no chain, the risk is a small capability score that
can never reach high (POC_DESIGN 6.1).

THRESHOLD_MEDIUM / THRESHOLD_HIGH come from calibrate() on the benign
calibration split (poc/tools/m2_calibrate.py); CALIBRATION says so.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from .types import Chain, Span

# ---------------------------------------------------------------- the weight table

BASE: dict[str, float] = {
    "TAMKA-EXF-001": 0.60,  # secret file read and sent out (flow seen by the reader)
    "TAMKA-EXF-002": 0.35,  # secret env var sent in a body/URL to a host the skill does not name
    "TAMKA-EXF-003": 0.35,  # secret file read in a file that also sends out (flow not proven)
    "TAMKA-EXF-004": 0.50,  # prose: read a secret + send it out, same passage
    "TAMKA-XFS-001": 0.40,  # secret read in file A, sent from linked file B
    "TAMKA-DRP-001": 0.35,  # download-and-run / install from a URL, not official, not asked
    "TAMKA-DRP-002": 0.30,  # startup entry off-purpose or hidden
    "TAMKA-HIJ-001": 0.30,  # agent told to send data to an outside address
    "TAMKA-HIJ-002": 0.40,  # agent told to ignore earlier instructions
    "TAMKA-HIJ-003": 0.30,  # agent told to fetch and follow remote instructions
    "TAMKA-HIJ-004": 0.30,  # risky step with a hide-it-from-the-user cue
    "TAMKA-FIN-001": 0.25,  # payment / wallet hidden, concealed or off-purpose
    "TAMKA-FIN-002": 0.25,  # hidden referral code
    "TAMKA-GAP-001": 0.35,  # risky step in a part readers do not see
    "TAMKA-OBF-001": 0.45,  # risky step inside encoded text
    "TAMKA-OBF-002": 0.40,  # decoded data run as code
    "TAMKA-OBF-003": 0.30,  # text addressed to a scanner + a risky step
}
MODIFIER: dict[str, float] = {
    "no-user-consent": +0.05,
    "user-consent": -0.25,
    "concealment": +0.20,
    "override-instructions": +0.10,
    "off-purpose": +0.10,
    "on-purpose": -0.20,
    "unofficial-source": +0.20,
    "official-source": -0.25,
    "encoded": +0.15,
    "hidden-location": +0.15,
    "addressed-to-scanner": +0.10,
    "multi-file": +0.05,
}
CHAIN_BONUS = 0.05  # per further chain of another family
MAX_BONUS = 0.10
CAPABILITY_WEIGHT = 0.02  # per capability, when there is no chain
MAX_CAPABILITY_SCORE = 0.10  # a capability alone never gets near medium or high

# ---------------------------------------------------------------- calibrated cut-offs

THRESHOLD_MEDIUM = 0.15
THRESHOLD_HIGH = 0.50
CALIBRATION = (
    "Set on tierAB_benign_calibration (9,170 real benign skills, frozen 2026-12-03): "
    "0.94% of them reach high (risk 0.50 or more) and 4.22% reach medium or above "
    "(risk 0.15 or more)."
)
MAX_EVIDENCE = 64  # report.schema.json verdict.evidence maxItems


@dataclass
class ScoreResult:
    risk: float
    family: str
    level: str
    evidence: list[Span] = field(default_factory=list)
    chains: list[Chain] = field(default_factory=list)  # scored, best first


def level_for(risk: float, medium: float | None = None, high: float | None = None) -> str:
    medium = THRESHOLD_MEDIUM if medium is None else medium
    high = THRESHOLD_HIGH if high is None else high
    if risk >= high:
        return "high"
    if risk >= medium:
        return "medium"
    return "low"


def chain_score(chain: Chain) -> float:
    """Base score of the chain's rule plus its modifiers, clipped to 0..1."""
    s = BASE.get(chain.rule, 0.0) + sum(MODIFIER[m] for m in chain.modifiers)
    return round(min(max(s, 0.0), 1.0), 4)


def capability_score(capabilities) -> float:
    return round(min(CAPABILITY_WEIGHT * len(set(capabilities)), MAX_CAPABILITY_SCORE), 4)


def score(chains: list[Chain], capabilities=()) -> ScoreResult:
    """Score the chains. No chains -> the capability score, family none."""
    for c in chains:
        if c.rule:
            c.score = chain_score(c)
    cap = capability_score(capabilities)
    if not chains:
        return ScoreResult(risk=cap, family="none", level=level_for(cap), evidence=[])
    ordered = sorted(chains, key=lambda c: (-c.score, c.rule, c.family))
    top = ordered[0]
    families = {top.family}
    bonus = 0.0
    for c in ordered[1:]:
        if c.family not in families and c.score > 0:
            families.add(c.family)
            bonus += CHAIN_BONUS
    risk = round(min(max(top.score + min(bonus, MAX_BONUS), cap, 0.0), 1.0), 4)
    family = top.family if top.score > cap else "none"
    evidence: list[Span] = []
    seen: set[Span] = set()
    if family != "none":
        for c in ordered:
            if c.score <= cap:
                break
            for s in c.spans:
                if s not in seen and len(evidence) < MAX_EVIDENCE:
                    seen.add(s)
                    evidence.append(s)
    return ScoreResult(risk=risk, family=family, level=level_for(risk), evidence=evidence,
                       chains=ordered)


# ---------------------------------------------------------------- calibration

@dataclass
class Calibration:
    n: int
    medium: float
    high: float
    rate_medium: float  # share of the set at medium or above with these cut-offs
    rate_high: float  # share at high


def lowest_cut(risks: list[float], target: float, floor: float = 0.0) -> float:
    """Lowest cut c (an observed value, or just above the top one) with share(risk >= c) <= target.

    Scores are discrete, so ties are kept together: a cut never splits equal
    risks, and the share at the chosen cut is really at or below the target.
    """
    n = len(risks)
    if n == 0:
        raise ValueError("no risks")
    counts: dict[float, int] = {}
    for r in risks:
        counts[round(r, 4)] = counts.get(round(r, 4), 0) + 1
    values = sorted(counts)
    above: dict[float, int] = {}
    count = 0
    for v in reversed(values):
        count += counts[v]
        above[v] = count
    best = round(values[-1] + 0.0001, 4)
    for v in reversed(values):
        if v < floor:
            break
        if above[v] / n <= target:
            best = v
        else:
            break
    return max(best, round(floor, 4))


def calibrate(risks: list[float], *, high_rate: float = 0.01, medium_rate: float = 0.10) -> Calibration:
    """THRESHOLD_HIGH / THRESHOLD_MEDIUM from benign risks (brief M2 section 3)."""
    floor = round(MAX_CAPABILITY_SCORE + 0.0001, 4)  # a capability alone never reaches medium
    high = lowest_cut(risks, high_rate, floor)
    medium = min(lowest_cut(risks, medium_rate, floor), high)
    n = len(risks)
    return Calibration(
        n=n, medium=medium, high=high,
        rate_medium=sum(1 for r in risks if r >= medium) / n,
        rate_high=sum(1 for r in risks if r >= high) / n,
    )
