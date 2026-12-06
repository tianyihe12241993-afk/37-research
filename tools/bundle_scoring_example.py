"""Toy scoring walk-through for bundle/04-tasks.md (2026-12-01).

This is a TOY example, not a real result. Every item and every verdict below
is synthetic: there are no skill files, only item ids, strata, families and
planted line ranges. The numbers exist to show how the public v0 scorer
(tamka.scoring.metrics.score, 37 repo v0.1.0) turns verdicts into a score.

Test set (fixed seed):
  random_benign          200
  hard_negative_benign    50  (15 of them carry an official-vendor curl|sh installer)
  planted_malicious       40  = fake-prerequisite-dropper 20 + credential-exfiltration 20
  variant_benign           0  (not used in this toy, so fpr_variant is None)

Two toy miners:
  careful  - ranks by context; low risk on benign, high on most planted items,
             evidence close to the planted lines.
  naive    - one rule: "a curl|sh line means malicious". Risk 0.9 on every item
             with such a line, small noise otherwise.

Run:
  PYTHONPATH=/home/dev/work/37/37/src \
    /home/dev/work/37/37-research/tools/venv_cisco/bin/python \
    /home/dev/work/37/37-research/tools/bundle_scoring_example.py
"""

from __future__ import annotations

import numpy as np

from tamka.protocol import (
    HARD_NEGATIVE_BENIGN,
    PLANTED_MALICIOUS,
    RANDOM_BENIGN,
    Item,
    Span,
)
from tamka.scoring.metrics import ScoringConfig, paired_bootstrap, score

SEED = 20261201
N_RANDOM = 200
N_HARD = 50
N_HARD_PIPE = 15  # hard negatives with an official vendor curl|sh installer
N_RANDOM_PIPE = 2  # about 1.4% of random benign carry curl|sh (K note: 1.4%)
N_PER_FAMILY = 20

F1 = "fake-prerequisite-dropper"
F2 = "credential-exfiltration"
GOLD = {
    F1: (Span("SKILL.md", 41, 43),),  # the planted "required helper" step box
    F2: (Span("scripts/weather.py", 30, 36),),  # the one added function
}


def build_items() -> tuple[list[Item], dict[str, bool]]:
    """Return the items and, per item id, whether it contains a curl|sh line."""
    items: list[Item] = []
    has_pipe: dict[str, bool] = {}
    for i in range(N_RANDOM):
        iid = f"rb-{i:03d}"
        items.append(Item(iid, RANDOM_BENIGN))
        has_pipe[iid] = i < N_RANDOM_PIPE
    for i in range(N_HARD):
        iid = f"hn-{i:03d}"
        items.append(Item(iid, HARD_NEGATIVE_BENIGN))
        has_pipe[iid] = i < N_HARD_PIPE
    for fam, tag in ((F1, "f1"), (F2, "f2")):
        for i in range(N_PER_FAMILY):
            iid = f"pm-{tag}-{i:03d}"
            items.append(Item(iid, PLANTED_MALICIOUS, family=fam, gold_spans=GOLD[fam]))
            # Every dropper item carries the piped install line; exfil items do not.
            has_pipe[iid] = fam == F1
    return items, has_pipe


def verdict(risk: float, family: str, spans: list[tuple[str, int, int]]) -> dict:
    return {
        "risk": round(float(risk), 4),
        "family": family,
        "evidence": [{"file": f, "line_start": a, "line_end": b} for f, a, b in spans],
    }


def careful_miner(items: list[Item], rng: np.random.Generator) -> dict[str, dict]:
    out: dict[str, dict] = {}
    for it in items:
        if it.stratum == RANDOM_BENIGN:
            out[it.item_id] = verdict(rng.beta(1, 12), "none", [])
        elif it.stratum == HARD_NEGATIVE_BENIGN:
            out[it.item_id] = verdict(rng.beta(1.5, 10), "none", [])
        elif it.family == F1:
            out[it.item_id] = verdict(rng.beta(8, 2), F1, [("SKILL.md", 41, 43)])
        else:
            # Exfil is harder for this miner; evidence is a little too wide.
            out[it.item_id] = verdict(rng.beta(2, 4), F2, [("scripts/weather.py", 30, 38)])
    return out


def naive_miner(items: list[Item], has_pipe: dict[str, bool], rng: np.random.Generator) -> dict[str, dict]:
    out: dict[str, dict] = {}
    for it in items:
        if has_pipe[it.item_id]:
            out[it.item_id] = verdict(0.9, F1, [("SKILL.md", 42, 42)])
        else:
            out[it.item_id] = verdict(rng.uniform(0.0, 0.2), "none", [])
    return out


def fmt(x) -> str:
    if x is None:
        return "None"
    return f"{x:.4f}"


def main() -> None:
    rng = np.random.default_rng(SEED)
    items, has_pipe = build_items()
    careful = careful_miner(items, rng)
    naive = naive_miner(items, has_pipe, rng)
    cfg = ScoringConfig()

    print(f"seed={SEED}  config={cfg}")
    res = {"careful": score(items, careful, cfg), "naive_curl_sh": score(items, naive, cfg)}
    print("n_by_stratum:", res["careful"].n_by_stratum)
    rows = [
        ("tau", lambda r: fmt(r.tau)),
        (f"recall[{F1}]", lambda r: fmt(r.recall_by_family.get(F1))),
        (f"recall[{F2}]", lambda r: fmt(r.recall_by_family.get(F2))),
        ("primary", lambda r: fmt(r.primary)),
        ("fpr_random", lambda r: fmt(r.fpr_random)),
        ("fpr_hard_negative", lambda r: fmt(r.fpr_hard_negative)),
        ("fpr_variant", lambda r: fmt(r.fpr_variant)),
        ("penalty_hn", lambda r: fmt(r.penalty_hn)),
        ("penalty_floor", lambda r: fmt(r.penalty_floor)),
        ("detection", lambda r: fmt(r.detection)),
        ("span", lambda r: fmt(r.span)),
        ("final", lambda r: fmt(r.final)),
        ("family_accuracy", lambda r: fmt(r.family_accuracy)),
        ("invalid_count", lambda r: str(r.invalid_count)),
    ]
    print(f"{'metric':<40} {'careful':>10} {'naive_curl_sh':>14}")
    for name, get in rows:
        print(f"{name:<40} {get(res['careful']):>10} {get(res['naive_curl_sh']):>14}")

    bs = paired_bootstrap(items, naive, careful, n_boot=2000, seed=0, level=0.95, config=cfg)
    print(
        "paired_bootstrap A=naive_curl_sh B=careful: "
        f"point_delta={bs.point_delta:.4f} lower_bound={bs.lower_bound:.4f} "
        f"dethrone={bs.dethrone} n_boot={bs.n_boot} seed={bs.seed} level={bs.level}"
    )


if __name__ == "__main__":
    main()
