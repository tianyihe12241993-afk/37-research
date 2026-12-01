"""Normalize scanner reports -> per-skill verdicts + rule tallies. Usage: python3 -I analyze_scans.py"""
import json, os, collections, statistics
T = "/home/dev/work/jm-subnet-research/tools"
SEV = ["INFO", "LOW", "MEDIUM", "HIGH", "CRITICAL"]; rank = {s: i for i, s in enumerate(SEV)}
OFFICIAL = {l.split()[0].replace("/", "__") for l in open(T + "/clone_list.txt") if l.split()[1] == "official"}
def norm(s): s = (s or "").upper(); return "INFO" if s in ("SAFE", "NONE", "") else s
def parse(tool, d):
    """returns (findings[(rule, sev, file)], gate_flag(bool), extra)"""
    F = []
    if tool == "skillspector":
        for x in d.get("issues", []): F.append((x["id"] + ":" + x.get("category", ""), norm(x["severity"]), (x.get("location") or {}).get("file")))
        ra = d["risk_assessment"]; return F, ra["recommendation"] in ("DO NOT INSTALL", "DO_NOT_INSTALL"), {"rec": ra["recommendation"], "score": ra["score"], "complete": d.get("analysis_completeness", {}).get("status")}
    if tool == "cisco":
        for x in d.get("findings", []): F.append((x["rule_id"], norm(x["severity"]), x.get("file_path")))
        return F, (not d.get("is_safe", True)), {"max": d.get("max_severity")}
    if tool == "skillshield":
        for r in d.get("results", []):
            for x in r["findings"]: F.append((x["id"] + ":" + x["name"], norm(x["severity"]), r["skill"]))
        return F, any(rank[norm(f[1])] >= rank["HIGH"] for f in F), {}
    if tool == "skillfrisk":
        for x in d.get("findings", []): F.append((x["rule_id"], norm(x["severity"]), x.get("path")))
        return F, bool(d.get("failed")), {"score": d.get("risk_score")}
    if tool == "skillguardcli":
        for x in d.get("findings", []): F.append((x["ruleId"], norm(x["severity"]), x.get("file")))
        return F, d.get("exitCode") == 1, {}
GATE = {"skillspector": "recommendation == DO NOT INSTALL (score>50)", "cisco": "is_safe == false", "skillshield": "any HIGH/CRITICAL (= default --fail-on high)",
        "skillfrisk": "failed == true (high/critical; exit 2)", "skillguardcli": "exitCode 1 (any HIGH, default threshold)"}
per_skill = {}
summary = {}
for tool in ["skillspector", "cisco", "skillshield", "skillfrisk", "skillguardcli"]:
    idxp = f"{T}/out/scans/{tool}.jsonl"
    if not os.path.exists(idxp): continue
    idx = {}
    for l in open(idxp): r = json.loads(l); idx[r["i"]] = r
    n = len(idx); crashes = []; secs = []; maxsev = collections.Counter(); gate = 0; gate_off = gate_com = 0; n_off = n_com = 0
    rules_any = collections.Counter(); rules_med = collections.Counter(); extra_c = collections.Counter()
    for i, r in sorted(idx.items()):
        secs.append(r["secs"]); off = r["repo"] in OFFICIAL; n_off += off; n_com += not off
        p = f"{T}/out/scans/{tool}/{i}.json"
        try: d = json.load(open(p))
        except Exception as e:
            crashes.append((r["repo"] + "/" + r["rel"], r["rc"], r["stderr_tail"][-160:])); continue
        F, g, ex = parse(tool, d)
        if tool == "skillspector": extra_c[ex["rec"]] += 1; extra_c["coverage_" + str(ex["complete"])] += 1
        ms = max((rank[f[1]] for f in F), default=-1); maxsev[SEV[ms] if ms >= 0 else "none"] += 1
        gate += g; gate_off += g and off; gate_com += g and not off
        for rule in set(f[0] for f in F): rules_any[rule] += 1
        for rule in set(f[0] for f in F if rank[f[1]] >= rank["MEDIUM"]): rules_med[rule] += 1
        per_skill.setdefault(i, {"repo": r["repo"], "rel": r["rel"], "dir": r["dir"]})[tool] = {"gate": g, "max": SEV[ms] if ms >= 0 else "none",
            "rules_hi": sorted(set(f"{f[0]}|{f[1]}|{f[2]}" for f in F if rank[f[1]] >= rank["HIGH"]))[:12], **ex}
    ok = n - len(crashes)
    print(f"\n### {tool}  (n={n}, parsed={ok}, crashes/unparsed={len(crashes)})  gate: {GATE[tool]}")
    print(f"gate-flagged: {gate}/{ok} = {100*gate/max(1,ok):.1f}%   official {100*gate_off/max(1,n_off):.1f}% (n={n_off})  community {100*gate_com/max(1,n_com):.1f}% (n={n_com})")
    print("max finding severity per skill: " + ", ".join(f"{k} {100*maxsev[k]/max(1,ok):.1f}%" for k in ["CRITICAL", "HIGH", "MEDIUM", "LOW", "INFO", "none"]))
    if extra_c: print("extra:", dict(extra_c))
    print(f"runtime/skill (wall, incl. process start, {8 if tool in ('skillspector','cisco','skillshield') else 3} parallel): median {statistics.median(secs):.2f}s  p90 {sorted(secs)[int(.9*len(secs))]:.2f}s  max {max(secs):.1f}s")
    print("top rules (>=MEDIUM, % of skills):", "; ".join(f"{k} {100*v/ok:.1f}%" for k, v in rules_med.most_common(8)))
    if crashes: print("crashes:", crashes[:5])
    summary[tool] = {"n": n, "parsed": ok, "gate_pct": 100 * gate / max(1, ok)}
json.dump(per_skill, open(T + "/out/per_skill_verdicts.json", "w"))
# overlap
tools = [t for t in summary]
both = [s for s in per_skill.values() if all(t in s for t in tools)]
anyg = sum(1 for s in both if any(s[t]["gate"] for t in tools)); allg = sum(1 for s in both if all(s[t]["gate"] for t in tools))
print(f"\nskills with all {len(tools)} tools parsed: {len(both)}; flagged by >=1 tool's gate: {anyg} ({100*anyg/max(1,len(both)):.1f}%); by all: {allg}")
k = collections.Counter(sum(s[t]["gate"] for t in tools) for s in both); print("number of tools gating a skill:", sorted(k.items()))
