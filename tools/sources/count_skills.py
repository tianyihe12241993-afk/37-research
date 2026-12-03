"""Count SKILL.md paths in GitHub repos without downloading file contents.
Usage: python3 -I count_skills.py REPOLIST OUT_JSONL SURVEYDIR
REPOLIST: one owner/repo per line. Skips repos already in OUT_JSONL.
Per repo: git clone --depth 1 --filter=blob:none --no-checkout, then git ls-tree -r --name-only HEAD.
Never checks out files, never runs anything inside the clone."""
import json, os, subprocess, sys, time

repolist, outp, sdir = sys.argv[1:4]
done = set()
if os.path.exists(outp):
    for l in open(outp):
        try: done.add(json.loads(l)["repo"].lower())
        except Exception: pass
env = dict(os.environ, GIT_TERMINAL_PROMPT="0", GIT_LFS_SKIP_SMUDGE="1", GIT_ASKPASS="/bin/false")
repos = [l.strip() for l in open(repolist) if l.strip() and not l.startswith("#")]
with open(outp, "a") as out:
    for i, r in enumerate(repos):
        if r.lower() in done: continue
        d = os.path.join(sdir, r.replace("/", "__"))
        t0 = time.time(); rec = {"repo": r}
        if not os.path.isdir(os.path.join(d, ".git")) and not os.path.isfile(os.path.join(d, "HEAD")):
            try:
                p = subprocess.run(["git", "-c", "core.hooksPath=/dev/null", "clone", "-q", "--depth", "1", "--filter=blob:none",
                                    "--no-checkout", f"https://github.com/{r}.git", d], env=env, capture_output=True, text=True, timeout=300)
                if p.returncode != 0: rec["error"] = p.stderr.strip()[-200:]
            except subprocess.TimeoutExpired:
                rec["error"] = "clone timeout"
        if "error" not in rec:
            p = subprocess.run(["git", "-C", d, "ls-tree", "-r", "--name-only", "HEAD"], capture_output=True, text=True, timeout=120)
            if p.returncode != 0:
                rec["error"] = "ls-tree: " + p.stderr.strip()[-200:]
            else:
                paths = p.stdout.splitlines()
                sk = [x for x in paths if x == "SKILL.md" or x.endswith("/SKILL.md")]
                rec["tree_entries"] = len(paths)
                rec["skill_md"] = len(sk)
                rec["skill_md_ci"] = sum(1 for x in paths if x.lower() == "skill.md" or x.lower().endswith("/skill.md"))
                rec["skill_names"] = sorted({(x.rsplit("/", 2)[-2] if "/" in x else r.split("/")[1]).lower() for x in sk})
                c = subprocess.run(["git", "-C", d, "log", "-1", "--format=%H %cI"], capture_output=True, text=True)
                rec["head"] = c.stdout.strip()
        rec["secs"] = round(time.time() - t0, 1)
        out.write(json.dumps(rec) + "\n"); out.flush()
        print(i, r, rec.get("skill_md"), rec.get("error", ""), rec["secs"], flush=True)
print("done")
