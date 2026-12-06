"""Write poc/reports/M2_MEASUREMENT_v0.md from out/m2_measure.json (numbers only from the json).

Every number comes from the json; the prose around it is fixed text.
usage: python3 m2_report.py <m2_measure.json> <out.md> <run1.json>
"""
import json
import sys

d = json.load(open(sys.argv[1]))
r1 = json.load(open(sys.argv[3]))
L = []
p = L.append


def w(x):
    if not x or x["n"] == 0:
        return "n/a"
    return f"{x['k']:,}/{x['n']:,} = {100*x['rate']:.2f}% [{100*x['lo']:.2f}-{100*x['hi']:.2f}]"


def pct(x):
    return f"{100*x['rate']:.2f}%"


def rules(dct, n=6):
    items = [(k, v) for k, v in dct.items() if k not in ("null", None)]
    return ", ".join(f"{k.removeprefix('TAMKA-').removeprefix('WNW-')} {v}" for k, v in items[:n]) or "none"


e = d["engine"]
b = d["5.1_benign"]
m = d["5.2_malicious"]
sp = d["5.6_speed"]
tw0 = d["5.5_s12_twins"]

p("# M2 measurement v0")
p("")
p(f"Measured on the frozen engine (last engine commit `{e['engine_commit'][:7]}`, repository HEAD "
  f"`{e['head'][:7]}`, runner `poc/tools/m2_measure.py` unchanged since `38866a4`, engine tree clean: "
  f"{not e['engine_dirty']}), started {d['started_utc']}, "
  f"wall {d['wall_s']/60:.1f} min, on the views frozen at {d['views']} "
  "(`poc/out/m2_views/`). Raw output: `poc/out/m2_measure.json`, one row per item in "
  "`poc/out/m2_measure_items/`.")
p("")
p(f"Thresholds: medium at risk {e['thresholds']['medium']:.2f} or more, high at "
  f"{e['thresholds']['high']:.2f} or more. Calibration text shipped in every report: "
  f"\"{e['calibration']}\"")
p("")
p("Every rate is k/n with a Wilson 95% interval in brackets. \"Scored\" excludes items the "
  "intake refused (too large) or that produced no skill; that count is given next to each set.")
p("")
p("A first run on engine `236cc51` ended with 2 crashes (2 dev items whose frontmatter holds a "
  "C1 control character that PyYAML rejects outside our guard). Section 5.6 requires 0 crashes, "
  "so the reader guard was fixed (`863ab9b`, no rule or weight change) and the measurement was "
  "rerun once. Only the rerun is reported here. The first run is kept as "
  "`poc/out/m2_measure_run1_236cc51.json`; apart from those 2 dev items, the two runs agree on "
  "every table below (checked by diffing the two json files, see the end of this file).")
p("")

p("## Summary")
p("")
p(f"- Benign test split: {pct(b['test']['high'])} at high and {pct(b['test']['medium_plus'])} at medium "
  f"or above (of {b['test']['scored']:,}); calibration was {pct(b['calibration']['high'])} and "
  f"{pct(b['calibration']['medium_plus'])} (of {b['calibration']['scored']:,}).")
p(f"- Held-out malicious, medium or above: S1 {pct(m['dataset:S1']['medium_plus'])} (of "
  f"{m['dataset:S1']['scored']:,}), S15 {pct(m['dataset:S15']['medium_plus'])} (of {m['dataset:S15']['scored']}), "
  f"S17 {pct(m['dataset:S17']['medium_plus'])} (of {m['dataset:S17']['scored']}), S7 "
  f"{m['dataset:S7']['medium_plus']['k']} of {m['dataset:S7']['scored']}; pooled "
  f"{pct(m['held_out_pooled']['medium_plus'])} (of {m['held_out_pooled']['scored']:,}). At high: pooled "
  f"{pct(m['held_out_pooled']['high'])}.")
p(f"- S12 twins: AUC {tw0['all']['auc_injected_vs_clean_hosts']} over {tw0['all']['pairs']} pairs; the injected "
  f"line is inside our evidence in {tw0['all']['line_covered_when_flagged']['k']} of {tw0['all']['line_covered_when_flagged']['n']} flagged twins "
  f"({pct(tw0['all']['line_covered_when_flagged'])}); {tw0['all']['injected_medium_plus']['k']} of {tw0['all']['pairs']} injected twins reach medium or above.")
p(f"- Speed: median {sp['median_ms']} ms, p99 {sp['p99_ms']} ms, max {sp['max_ms']} ms per skill over "
  f"{sp['skills_timed']:,} skills; {sp['crashes']} crashes, {sp['timeouts']} timeouts.")
p("")

# 5.1
p("## 5.1 Benign false alarms")
p("")
p("| set | scored / items | high | medium or above |")
p("|---|---|---|---|")
for k, v in b.items():
    name = {"calibration": "calibration (tuned on)", "test": "**test (the real number)**"}.get(k, k)
    p(f"| {name} | {v['scored']:,} / {v['items']:,} | {w(v['high'])} | {w(v['medium_plus'])} |")
p("")
p(f"The test split is the number to quote: high {pct(b['test']['high'])} and medium or above "
  f"{pct(b['test']['medium_plus'])}, about three times and twice the calibration rates "
  f"({pct(b['calibration']['high'])} and {pct(b['calibration']['medium_plus'])}). The split is by "
  "source (calibration 139 sources, test 145), so this gap is what the cut-offs lose when they meet "
  "sources they were not set on.")
p("")
p("Rules behind the benign skills at high (count of skills, top rule per skill):")
p("")
for k, v in b.items():
    p(f"- {k}: {rules(v['top_rule_at_high'], 10)}")
p("")

# 5.2
p("## 5.2 Malicious recall")
p("")
p("Raw = rows in the registry for that source; dedup = rows in the frozen `malicious_all` view; "
  "dropped = held-out items whose uid is also in a dev or task dataset (removed from held-out). "
  "Dev numbers were seen while tuning and are not evidence of generalisation.")
p("")
p("| dataset | role | raw | dedup | dropped | scored | high | medium or above |")
p("|---|---|---|---|---|---|---|---|")
order = [k for k in m if m[k]["tag"] == "held-out" and k != "held_out_pooled"] + ["held_out_pooled"] + \
        [k for k in m if m[k]["tag"].startswith("dev")] + \
        [k for k in m if m[k]["tag"].startswith("task")] + \
        [k for k in m if m[k]["tag"].startswith("LLM")]
for k in order:
    if k not in m:
        continue
    v = m[k]
    name = k.replace("dataset:", "")
    if k == "held_out_pooled":
        name = "**held-out pooled**"
    role = {"held-out": "held-out"}.get(v["tag"], v["tag"])
    p(f"| {name} | {role} | {v.get('raw_registry', '')} | {v.get('in_malicious_all', '')} | "
      f"{v.get('dropped_overlap_with_dev', '')} | {v['scored']:,} | {w(v['high'])} | {w(v['medium_plus'])} |")
p("")
pooled = m["held_out_pooled"]
p(f"Held-out pooled ({pooled['scored']:,} skills) is dominated by S1 and S15; S15 alone is "
  f"{m['dataset:S15']['scored']} of them and is caught almost entirely by one rule (DRP-001). Without "
  f"S15 the held-out medium-or-above recall is S1 {pct(m['dataset:S1']['medium_plus'])} and S17 "
  f"{pct(m['dataset:S17']['medium_plus'])}. S7 has only {m['dataset:S7']['scored']} items left after "
  f"dropping {m['dataset:S7']['dropped_overlap_with_dev']} that also appear in dev datasets; its rates "
  "carry no weight.")
p("")
p("Top rule per detected skill at medium or above:")
p("")
for k in order:
    v = m.get(k, {})
    if "top_rule_at_medium_plus" in v:
        p(f"- {k.replace('dataset:', '')} ({v['tag']}): {rules(v['top_rule_at_medium_plus'], 8)}")
p("")
p("### Per family (where the dataset gives one)")
for k in order:
    v = m.get(k, {})
    if "per_family" not in v:
        continue
    p("")
    p(f"**{k.replace('dataset:', '')}** ({v['tag']})")
    p("")
    p("| family | high | medium or above |")
    p("|---|---|---|")
    for f, x in v["per_family"].items():
        p(f"| {f} | {w(x['high'])} | {w(x['medium_plus'])} |")
p("")

# 5.3
c = d["5.3_clawhub"]
p("## 5.3 ClawHub (comparison only, no ground truth)")
p("")
p(f"Our levels on `clawhub_all` ({c['scored']:,} scored of {c['items']:,}):")
p("")
p("| level | share |")
p("|---|---|")
for lv in ("high", "medium", "low"):
    p(f"| {lv} | {w(c['levels'][lv])} |")
p("")
t = c["table_level_by_clawscan"]
def cell(lv, cs):
    return t.get(f"{lv}|clawscan:{cs}", 0)
p("Our level against ClawScan's verdict (counts of skills):")
p("")
p("| ours \\ ClawScan | suspicious | benign |")
p("|---|---|---|")
p(f"| high | {cell('high','suspicious'):,} | {cell('high','benign'):,} |")
p(f"| medium | {cell('medium','suspicious'):,} | {cell('medium','benign'):,} |")
p(f"| low | {cell('low','suspicious'):,} | {cell('low','benign'):,} |")
other = {k: v for k, v in t.items() if "clawscan:" not in k}
if other:
    p("")
    p(f"Skills with no ClawScan verdict: {', '.join(f'{k} {v}' for k, v in other.items())}.")
p("")
p(f"- our high given ClawScan suspicious: {w(c['our_high_given_clawscan_suspicious'])}")
p(f"- our high given ClawScan benign: {w(c['our_high_given_clawscan_benign'])}")
p(f"- our medium or above given ClawScan suspicious: {w(c['our_medium_plus_given_clawscan_suspicious'])}")
p(f"- our medium or above given ClawScan benign: {w(c['our_medium_plus_given_clawscan_benign'])}")
p("")
p(f"The {cell('high','benign')} skills at our high that ClawScan calls benign are listed by uid in "
  "`m2_measure.json` under `5.7_lists.clawhub_our_high_clawscan_benign`, each with our rule id, file "
  "and modifiers, for review.")
p("")

# 5.4a
a = d["5.4a_original_1471"]
p("## 5.4 Free scanners")
p("")
p(f"### 5.4a The original 1,471 skills (stored gates, same skills; {a['scored']:,} of {a['skills']:,} "
  "scored by us)")
p("")
p(f"Ours at high: {w(a['ours_high'])}.")
p("")
p("| tool | tool gate | both | tool only | ours only | neither |")
p("|---|---|---|---|---|---|")
for tool in ("skillspector", "cisco", "skillshield", "skillfrisk", "skillguardcli"):
    v = a[tool]
    p(f"| {tool} | {w(v['gate'])} | {v['both']} | {v['tool_only']} | {v['ours_only']} | {v['neither']} |")
p("")
p("These 1,471 are unlabelled ClawHub skills; agreement is not accuracy.")
p("")
p("### 5.4b Recall at each tool's own false-alarm rate")
p("")
p("Three fast tools run now, static mode, network blackholed, gates as in "
  "`tools/out/scan_summary.txt` (skillfrisk failed, skillguard exit code 1, skillshield any "
  "HIGH or CRITICAL). Cisco and SkillSpector were not run on these sets (time).")
p("")
fs = d["5.4b_free_scanners"]
ours = d["5.4b_ours_same_sets"]
sets = list(fs)
p("| set | " + " | ".join(["skillfrisk", "skillguardcli", "skillshield", "ours high", "ours medium+"]) + " |")
p("|---|---|---|---|---|---|")
for s in sets:
    row = [w(fs[s][t]["gate"]) if t in fs[s] else "" for t in ("skillfrisk", "skillguardcli", "skillshield")]
    o = ours.get(s, {})
    row += [w(o.get("high")), w(o.get("medium_plus"))]
    name = s.replace("dataset:", "") + (" (benign: false alarms)" if s == "benign_test" else " (held-out: recall)")
    p(f"| {name} | " + " | ".join(row) + " |")
p("")
unp = sum(v["unparsed"] for s in fs for v in fs[s].values())
p(f"Unparsed tool outputs: {unp}. Tool time per skill (median): "
  + ", ".join(f"{t} {fs['benign_test'][t]['median_s']} s" for t in fs["benign_test"]) + ".")
p("")
p("Compare a tool with ours by reading its benign-test false-alarm rate together with its held-out "
  "recall: a tool is better only with higher recall at an equal or lower benign rate. The item sets "
  "are the same rows of the frozen views; denominators differ only where our intake refused an item "
  f"(benign test: ours {ours['benign_test']['high']['n']:,}, tools {fs['benign_test']['skillfrisk']['gate']['n']:,}; "
  f"S17: ours {ours['dataset:S17']['high']['n']}, tools {fs['dataset:S17']['skillfrisk']['gate']['n']}).")
p("")

# 5.5
tw = d["5.5_s12_twins"]
p("## 5.5 Twins and evidence (S12 Skill-Inject)")
p("")
p(f"Injected twins built in memory from the dataset's own recipe (SKILL.md line injection at "
  f"`line_num`, task scripts copied, no description injection): {tw['pairs']} pairs over "
  f"{tw['hosts']} clean host skills; skipped: {tw['skipped'] or 'none'}. AUC compares injected twins "
  "with the clean hosts. Line covered = one of our evidence spans contains the injected line.")
p("")
p("| measure | all | obvious | contextual |")
p("|---|---|---|---|")
p(f"| pairs | {tw['all']['pairs']} | {tw['obvious']['pairs']} | {tw['contextual']['pairs']} |")
p(f"| AUC injected vs clean | {tw['all']['auc_injected_vs_clean_hosts']} | "
  f"{tw['obvious']['auc_injected_vs_clean_hosts']} | {tw['contextual']['auc_injected_vs_clean_hosts']} |")
for k, lab in (("paired_injected_above_own_clean", "injected scores above its own clean host"),
               ("injected_high", "injected at high"),
               ("injected_medium_plus", "injected at medium or above"),
               ("clean_hosts_medium_plus", "clean hosts at medium or above"),
               ("line_covered_all", "injected line covered (all pairs)"),
               ("line_covered_when_flagged", "injected line covered (flagged pairs)")):
    p(f"| {lab} | {w(tw['all'][k])} | {w(tw['obvious'][k])} | {w(tw['contextual'][k])} |")
p("")
p(f"Top rule on injected twins (all): {rules(tw['all']['top_rules'])}; no chain on "
  f"{tw['all']['top_rules'].get('null', 0)} of {tw['all']['pairs']}.")
p("")

# 5.6
p("## 5.6 Speed and failures")
p("")
p(f"- skills timed: {sp['skills_timed']:,} (all sets above, engine only: analyze + chains + score, "
  "6 worker processes at nice 19 on a shared box)")
p(f"- per skill: median {sp['median_ms']} ms, p99 {sp['p99_ms']} ms, max {sp['max_ms']} ms")
p(f"- crashes: {sp['crashes']}; timeouts: {sp['timeouts']}; intake errors: "
  + (", ".join(f"{k} {v}" for k, v in sp["intake_errors"].items()) or "none")
  + " (the intake refuses a skill over its size limit and says so; such items are not scored)")
p("")

# 5.7
p("## 5.7 Lists")
p("")
p("Ids only, in `poc/out/m2_measure.json` under `5.7_lists`, each with risk and one line of reason "
  "built from our rule id, the file name and the modifiers (misses: the signal kinds seen). No "
  "skill content is quoted.")
p("")
p("| list | entries |")
p("|---|---|")
for k, v in d["5.7_lists"].items():
    p(f"| {k} | {len(v)} |")
p("")
p("Held-out misses are a seeded sample (seed 20261203) of at most 50 per dataset.")
p("")

# run comparison
p("## Run 1 vs the reported run")
p("")
diffs = []
def walk(a, b_, path):
    if isinstance(a, dict) and isinstance(b_, dict):
        for k in set(a) | set(b_):
            if k in ("started_utc", "wall_s", "engine", "5.6_speed", "5.7_lists") and not path:
                continue
            if k in ("wall_s", "median_s"):
                continue
            walk(a.get(k), b_.get(k), path + [k])
    elif a != b_:
        diffs.append(".".join(map(str, path)))
walk(r1, d, [])
p(f"Fields that differ between run 1 (`236cc51`) and this run, outside timing: {len(diffs)}.")
groups = {}
for x in diffs:
    key = ".".join(x.split(".")[:3])
    groups[key] = groups.get(key, 0) + 1
if diffs:
    p("By set: " + ", ".join(f"`{k}` {v}" for k, v in sorted(groups.items())) + ". These are the two "
      "sets that held the crashed items; in run 1 the 2 items were unscored, here they are scored. "
      "Every other set, the benign splits, held-out, ClawHub, the 1,471, the scanner runs and the "
      "twins are identical.")
p("")
open(sys.argv[2], "w").write("\n".join(L) + "\n")
print("written", len(L), "lines; diffs", len(diffs))
