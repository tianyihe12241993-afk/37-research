"""Pick gate-flagged skills per tool (seeded, spread over repos) and print the HIGH+ findings with snippets for hand review."""
import json, random, sys, collections
T = "/home/dev/work/jm-subnet-research/tools"
tool, k = sys.argv[1], int(sys.argv[2])
idx = {json.loads(l)["i"]: json.loads(l) for l in open(f"{T}/out/scans/{tool}.jsonl")}
flag = []
for i, r in idx.items():
    try: d = json.load(open(f"{T}/out/scans/{tool}/{i}.json"))
    except Exception: continue
    if tool == "skillshield":
        F = [(x["id"], x["severity"], res["skill"], x.get("snippets", [])[:2]) for res in d["results"] for x in res["findings"] if x["severity"].lower() in ("high", "critical")]
    elif tool == "skillfrisk":
        F = [(x["rule_id"], x["severity"], x["path"], [x.get("snippet")], x.get("line")) for x in d["findings"] if x["severity"] in ("high", "critical")] if d.get("failed") else []
    elif tool == "skillguardcli":
        F = [(x["ruleId"], x["severity"], x["file"], x.get("line"), x["message"][:150]) for x in d["findings"] if x["severity"] == "HIGH"]
    elif tool == "cisco":
        F = [(x["rule_id"], x["severity"], x.get("file_path"), x.get("line_number"), (x.get("snippet") or x.get("description") or "")[:200]) for x in d["findings"] if x["severity"] in ("HIGH", "CRITICAL")] if not d.get("is_safe", True) else []
    elif tool == "skillspector":
        F = [(x["id"], x["severity"], (x.get("location") or {}).get("file"), (x.get("location") or {}).get("start_line"), x.get("pattern", "")[:160]) for x in d["issues"] if x["severity"] in ("HIGH", "CRITICAL")] if d["risk_assessment"]["recommendation"] in ("DO NOT INSTALL", "DO_NOT_INSTALL") else []
    if F: flag.append((i, r["repo"], r["rel"], F))
rng = random.Random(42); rng.shuffle(flag)
seen = collections.Counter(); out = []
for f in flag:  # spread: at most 2 per repo
    if seen[f[1]] < 2: out.append(f); seen[f[1]] += 1
    if len(out) == k: break
for i, repo, rel, F in out:
    print(f"\n### [{tool} #{i}] {repo}/{rel}")
    for x in F[:6]: print("   ", json.dumps(x, ensure_ascii=False)[:400])
