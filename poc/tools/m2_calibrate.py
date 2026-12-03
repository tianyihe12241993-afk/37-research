"""M2: score the benign calibration split and compute the cut-offs.

Usage (from poc/):  nice -n 19 python3 tools/m2_calibrate.py [VIEW] [--dev]

VIEW defaults to the frozen tierAB_benign_calibration view. Writes
out/m2_calibration.json (cut-offs, rates, per-rule counts) and
out/m2_cal_results.jsonl (one line per skill: uid, risk, rule, family). With
--dev it also scores the malicious dev datasets (seen while tuning) and
prints recall at the proposed cut-offs. Prints numbers and ids only.
"""

from __future__ import annotations

import json
import os
import sys
from collections import Counter

import m2_lib as L
from winnow_scanner import score

DEV = ("dataset:S2", "dataset:S4", "dataset:S5", "dataset:S8", "dataset:S10", "dataset:S13",
       "dataset:S20")


def main(argv: list[str]) -> int:
    view = next((a for a in argv[1:] if not a.startswith("--")), "tierAB_benign_calibration")
    rows = L.read_view(view)
    jobs = [(r["skill_uid"], r["path"], False) for r in rows]
    res = L.run_jobs(jobs, progress="calibration")
    ok = [r for r in res if r["risk"] is not None]
    risks = [r["risk"] for r in ok]
    cal = score.calibrate(risks)
    per_rule = Counter(rule for r in ok for rule in r["rules"])
    top_rule_high = Counter(r["rule"] for r in ok if r["risk"] >= cal.high)
    top_rule_med = Counter(r["rule"] for r in ok if r["risk"] >= cal.medium)
    dist = Counter(round(r, 2) for r in risks)
    summary = {
        "view": view, "items": len(rows), "scored": len(ok),
        "no_result": len(res) - len(ok),
        "crashes": sum(1 for r in res if r["crash"]),
        "timeouts": sum(1 for r in res if r["timeout"]),
        "intake_errors": dict(Counter(e for r in res for e in r["errors"])),
        "calibration": cal.__dict__,
        "skills_with_rule": dict(per_rule.most_common()),
        "top_rule_at_high": dict(top_rule_high.most_common()),
        "top_rule_at_medium_plus": dict(top_rule_med.most_common()),
        "risk_hist": {str(k): v for k, v in sorted(dist.items())},
    }
    os.makedirs(os.path.join(L.POC, "out"), exist_ok=True)
    with open(os.path.join(L.POC, "out", "m2_cal_results.jsonl"), "w", encoding="utf-8") as fh:
        for r in res:
            fh.write(json.dumps({k: r[k] for k in ("uid", "risk", "family", "rule", "modifiers",
                                                  "rules", "chain_scores", "evidence", "errors",
                                                  "crash", "timeout", "ms")}) + "\n")
    if "--dev" in argv:
        mal = [r for r in L.read_view("malicious_all") if r["source_id"] in DEV]
        dres = L.run_jobs([(r["skill_uid"], r["path"], True) for r in mal], progress="dev")
        src = {r["skill_uid"]: r["source_id"] for r in mal}
        dev = {}
        for ds in DEV:
            items = [r for r in dres if src[r["uid"]] == ds and r["risk"] is not None]
            n = len(items)
            if n == 0:
                continue
            dev[ds] = {
                "n": n,
                "high": sum(1 for r in items if r["risk"] >= cal.high),
                "medium_plus": sum(1 for r in items if r["risk"] >= cal.medium),
                "top_rules": dict(Counter(r["rule"] for r in items).most_common(8)),
            }
        summary["dev_seen_while_tuning"] = dev
        with open(os.path.join(L.POC, "out", "m2_dev_results.jsonl"), "w", encoding="utf-8") as fh:
            for r in dres:
                fh.write(json.dumps({"uid": r["uid"], "source": src[r["uid"]], "risk": r["risk"],
                                     "rule": r["rule"], "rules": r["rules"],
                                     "modifiers": r["modifiers"]}) + "\n")
    with open(os.path.join(L.POC, "out", "m2_calibration.json"), "w", encoding="utf-8") as fh:
        json.dump(summary, fh, indent=1)
    print(json.dumps(summary, indent=1))
    return 1 if summary["crashes"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
