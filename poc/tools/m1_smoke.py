"""M1 acceptance run 3: benign smoke over ../data/benign (M1_BRIEF section 7).

Usage (from poc/):  nice python3 tools/m1_smoke.py [BENIGN_DIR] [CORPUS_JSONL]
                    nice python3 tools/m1_smoke.py VIEW.tsv   (a store/views/*.tsv list file:
                    one skill folder per row, column "path"; folders without a top-level
                    SKILL.md are counted as no_skill_md)

Prints counts only: crashes, time per skill, skills with at least one signal
per action kind (out of N), the same under context filters, the 20 most
frequent (rule, target host) pairs, for all skills and for the corpus subset
(rows with in_corpus = true in tools/skills_all.jsonl). Writes the 30 skills
with the most distinct action kinds (paths only) to out/m1_review_list.txt.
Never prints skill text.
"""

from __future__ import annotations

import json
import os
import sys
import time
import traceback
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
POC = os.path.dirname(HERE)
sys.path.insert(0, POC)

from winnow_scanner import collect, engine, signals  # noqa: E402
from winnow_scanner.errors import IntakeError  # noqa: E402

KINDS = list(signals.KINDS)
FILTERS = {
    "consent=silent": lambda s: s.context.consent == "silent",
    "source=risky": lambda s: s.context.source == "risky",
    "encoded": lambda s: s.context.encoded,
    "hidden_location": lambda s: s.context.hidden_location,
    "purpose_fit=off": lambda s: s.context.purpose_fit == "off",
}


def host_of(sig) -> str | None:
    d = sig.action.detail
    if "source_class" in d or "matches_skill_name" in d:
        t = sig.action.target or ""
        return t.rsplit("@", 1)[1] if "@" in t else t
    return None


def pct(values: list[float], p: float) -> float:
    if not values:
        return 0.0
    v = sorted(values)
    k = min(len(v) - 1, max(0, int(round(p / 100.0 * len(v) + 0.5)) - 1))
    return v[k]


def summarize(rows: dict, labels: list[str], title: str) -> dict:
    n = len(labels)
    ok = [rows[x] for x in labels if rows[x].get("kinds") is not None]
    times = [rows[x]["ms"] for x in labels]
    out = {
        "title": title, "skills": n, "analyzed": len(ok),
        "intake_errors": sum(1 for x in labels if rows[x].get("intake")),
        "crashes": sum(1 for x in labels if rows[x].get("crash")),
        "ms_total": round(sum(times)), "ms_max": round(max(times) if times else 0, 1),
        "ms_p99": round(pct(times, 99), 1), "ms_median": round(pct(times, 50), 1),
        "slowest": max(labels, key=lambda x: rows[x]["ms"]) if labels else None,
        "any_signal": sum(1 for r in ok if r["kinds"]),
        "per_kind": {k: sum(1 for r in ok if k in r["kinds"]) for k in KINDS},
        "filtered": {f: {k: sum(1 for r in ok if k in r["filtered"][f]) for k in KINDS}
                     for f in FILTERS},
        "filtered_any": {f: sum(1 for r in ok if r["filtered"][f]) for f in FILTERS},
        "capabilities": dict(Counter(c for r in ok for c in r["caps"]).most_common()),
    }
    pairs = Counter()
    for r in ok:
        pairs.update(r["pairs"])  # counted once per skill
    out["top_pairs_by_skills"] = [[rule, host, c] for (rule, host), c in pairs.most_common(20)]
    return out


def view_refs(view_tsv: str) -> tuple[list, int]:
    """SkillRefs for the folders listed in a skilldata view (label = folder path)."""
    refs, missing = [], 0
    with open(view_tsv, encoding="utf-8") as fh:
        head = fh.readline().rstrip("\n").split("\t")
        col = head.index("path")
        for line in fh:
            path = line.rstrip("\n").split("\t")[col]
            if not os.path.isfile(os.path.join(path, "SKILL.md")):
                missing += 1
                continue
            for r in collect.find_skills(path)[0]:
                if r.rel_dir == "":
                    refs.append(collect.SkillRef(rel_dir=path, load=r.load))
    return refs, missing


def main(argv: list[str]) -> int:
    benign = argv[1] if len(argv) > 1 else os.path.join(os.path.dirname(POC), "data", "benign")
    corpus_list = argv[2] if len(argv) > 2 else os.path.join(os.path.dirname(POC), "tools",
                                                             "skills_all.jsonl")
    no_skill_md = None
    if os.path.isfile(benign) and benign.endswith(".tsv"):
        refs, no_skill_md = view_refs(benign)
    else:
        refs, _ = collect.find_skills(benign)
    rows: dict[str, dict] = {}
    t_all = time.perf_counter()
    for ref in refs:
        label = ref.rel_dir or "."
        row: dict = {"ms": 0.0}
        t0 = time.perf_counter()
        try:
            si = ref.load()
            a = engine.analyze(si.files, withheld=si.withheld, skipped=si.skipped)
            row["kinds"] = sorted({s.action.kind for s in a.signals})
            row["filtered"] = {f: sorted({s.action.kind for s in a.signals if fn(s)})
                               for f, fn in FILTERS.items()}
            row["caps"] = sorted(a.bundle.capabilities)
            row["pairs"] = sorted({(s.rule, h) for s in a.signals if (h := host_of(s))})
            row["flags"] = sorted(f for f in a.bundle.flags if f.startswith(("reader-error",
                                                                            "decode-capped",
                                                                            "signals-capped")))
        except IntakeError as e:
            row["intake"] = e.code
        except Exception:
            row["crash"] = True
            print(f"CRASH {label}", file=sys.stderr)
            traceback.print_exc(file=sys.stderr)
        row["ms"] = (time.perf_counter() - t0) * 1000
        rows[label] = row
    wall = time.perf_counter() - t_all

    labels = sorted(rows)
    corpus: set[str] = set()
    if os.path.exists(corpus_list):
        with open(corpus_list, encoding="utf-8") as fh:
            for line in fh:
                d = json.loads(line)
                if d.get("in_corpus"):
                    corpus.add(f"{d['repo']}/{d['rel']}")
    corpus_labels = [x for x in labels if x in corpus]
    result = {
        "benign_dir": os.path.relpath(benign, POC),
        "corpus_list": os.path.relpath(corpus_list, POC),
        "corpus_rows": len(corpus), "corpus_found": len(corpus_labels),
        "wall_s": round(wall, 1),
        "view_no_skill_md": no_skill_md,
        "flags": dict(Counter(f for x in labels for f in rows[x].get("flags", [])).most_common()),
        "all": summarize(rows, labels, "all skills under data/benign"),
        "corpus": summarize(rows, corpus_labels, "in_corpus subset"),
    }
    ranked = sorted((x for x in labels if rows[x].get("kinds")),
                    key=lambda x: (-len(rows[x]["kinds"]), x))[:30]
    os.makedirs(os.path.join(POC, "out"), exist_ok=True)
    with open(os.path.join(POC, "out", "m1_review_list.txt"), "w", encoding="utf-8") as fh:
        fh.write("# M1: 30 benign skills with the most distinct action kinds (paths under data/benign)\n")
        for x in ranked:
            fh.write(f"{x}\t{len(rows[x]['kinds'])}\n")
    with open(os.path.join(POC, "out", "m1_smoke.json"), "w", encoding="utf-8") as fh:
        json.dump(result, fh, indent=1, ensure_ascii=True)
    print(json.dumps(result, indent=1, ensure_ascii=True))
    return 1 if result["all"]["crashes"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
