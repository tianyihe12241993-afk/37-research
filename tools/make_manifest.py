import csv, json, os, subprocess, collections
B = "/home/dev/work/jm-subnet-research"; D = B + "/data/benign"
meta = {}
for l in open(B + "/tools/repo_meta.jsonl"):
    m = json.loads(l); meta[m["repo"].lower()] = m
cat = {l.split()[0].lower(): l.split()[1] for l in open(B + "/tools/clone_list.txt") if l.strip()}
orig = {l.split()[0].lower(): l.split()[0] for l in open(B + "/tools/clone_list.txt") if l.strip()}
NOTES = {"anthropics/skills": "no repo LICENSE; per-skill LICENSE.txt (18 Apache-2.0)",
         "openai/skills": "no repo LICENSE; per-skill LICENSE.txt (31 Apache-2.0, 4 Notion copyright, 1 MIT, others)",
         "vercel-labs/agent-skills": "no LICENSE file; README says MIT",
         "remotion-dev/skills": "no license stated (all rights reserved by default)",
         "ComposioHQ/awesome-claude-skills": "no repo LICENSE; README badge Apache-2.0; 4 copied Anthropic skills carry 'All rights reserved'",
         "trailofbits/skills": "CC-BY-SA-4.0 (share-alike)",
         "K-Dense-AI/scientific-agent-skills": "MIT; repo renamed from claude-scientific-skills",
         "cisco": ""}
rows = collections.defaultdict(lambda: [0, 0, 0])
for l in open(B + "/tools/skills_all.jsonl"):
    s = json.loads(l); r = rows[s["repo"]]; r[1] += 1; r[2] += s["in_corpus"]
for dname in sorted(os.listdir(D)):
    p = os.path.join(D, dname)
    if not os.path.isdir(p): continue
    n = 0
    for dp, dns, fns in os.walk(p):
        dns[:] = [x for x in dns if x != ".git"]; n += "SKILL.md" in fns
    rows[dname][0] = n
OUT = B + "/data/manifests/benign_22repos_MANIFEST.csv"  # moved from data/benign/MANIFEST.csv (12-03)
with open(OUT, "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["source_dir", "repo_url", "commit_sha", "commit_date_utc", "category", "license_spdx_github_api", "license_note", "stars_2026-12-01", "skill_md_dirs", "unique_skills", "in_corpus", "disk_mb"])
    for dname in sorted(rows):
        repo = orig[dname.replace("__", "/").lower()]; m = meta.get(repo.lower(), {})
        p = os.path.join(D, dname)
        sha = subprocess.run(["git", "-C", p, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
        cd = subprocess.run(["git", "-C", p, "log", "-1", "--format=%cI"], capture_output=True, text=True).stdout.strip()
        mb = round(int(subprocess.run(["du", "-sk", p], capture_output=True, text=True).stdout.split()[0]) / 1024, 1)
        w.writerow([dname, f"https://github.com/{repo}", sha, cd, cat[repo.lower()], m.get("license"), NOTES.get(repo, ""), m.get("stars"), *rows[dname], mb])
print(open(OUT).read())
