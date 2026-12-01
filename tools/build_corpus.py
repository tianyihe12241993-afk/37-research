"""Enumerate skill dirs (dir holding SKILL.md) under data/benign/<repo>, dedup by SKILL.md sha256
(prefer paths without hidden components), cap per repo (seeded sample). Reads files as bytes only."""
import hashlib, json, os, random, sys
ROOT = "/home/dev/work/jm-subnet-research/data/benign"
CAP = int(sys.argv[1]) if len(sys.argv) > 1 else 150
skills = []
for repo in sorted(os.listdir(ROOT)):
    rp = os.path.join(ROOT, repo)
    if not os.path.isdir(rp): continue
    for dp, dns, fns in os.walk(rp, followlinks=False):
        dns[:] = [d for d in dns if d != ".git"]
        if "SKILL.md" in fns:
            p = os.path.join(dp, "SKILL.md")
            if os.path.islink(p) or not os.path.isfile(p): continue
            h = hashlib.sha256(open(p, "rb").read()).hexdigest()
            rel = os.path.relpath(dp, rp)
            hidden = any(c.startswith(".") for c in rel.split(os.sep))
            skills.append({"repo": repo, "dir": dp, "rel": rel, "sha": h, "hidden_path": hidden})
# dedup globally by hash: keep non-hidden, then shortest path
best = {}
for s in skills:
    k = s["sha"]; b = best.get(k)
    if b is None or (s["hidden_path"], len(s["dir"])) < (b["hidden_path"], len(b["dir"])): best[k] = s
uniq = sorted(best.values(), key=lambda s: s["dir"])
# drop nested: a skill dir inside another kept skill dir is still kept (scanned separately), just mark it
dirs = set(s["dir"] for s in uniq)
for s in uniq:
    parent = os.path.dirname(s["dir"]); s["nested"] = False
    while parent.startswith(ROOT) and parent != ROOT:
        if parent in dirs: s["nested"] = True; break
        parent = os.path.dirname(parent)
rng = random.Random(0); out = []
byrepo = {}
for s in uniq: byrepo.setdefault(s["repo"], []).append(s)
for repo, lst in sorted(byrepo.items()):
    pick = lst if len(lst) <= CAP else sorted(rng.sample(lst, CAP), key=lambda s: s["dir"])
    for s in lst: s["in_corpus"] = s in pick
    out += lst
    print(f"{repo}: total_SKILL.md_dirs={sum(1 for x in skills if x['repo']==repo)} unique={len(lst)} corpus={len(pick)}", file=sys.stderr)
with open("/home/dev/work/jm-subnet-research/tools/skills_all.jsonl", "w") as f:
    for s in out: f.write(json.dumps(s) + "\n")
print(f"all_dirs={len(skills)} unique={len(uniq)} corpus={sum(s['in_corpus'] for s in out)} nested={sum(s['nested'] for s in uniq)}", file=sys.stderr)
