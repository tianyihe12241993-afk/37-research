"""Run free static scanners over the corpus skills, offline (proxy blackholed, clean env, no keys).
Usage: python3 -I run_scans.py <tool> [nproc]. Raw reports -> out/scans/<tool>/<i>.json, index -> out/scans/<tool>.jsonl"""
import json, os, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
T = "/home/dev/work/jm-subnet-research/tools"
tool = sys.argv[1]; npar = int(sys.argv[2]) if len(sys.argv) > 2 else 8
skills = [json.loads(l) for l in open(T + "/skills_all.jsonl")]
skills = [s for s in skills if s["in_corpus"]]
od = f"{T}/out/scans/{tool}"; os.makedirs(od, exist_ok=True)
BH = "http://127.0.0.1:9"
ENV = {"HOME": T + "/home_scan", "PATH": "/usr/bin:/bin", "LANG": "C.UTF-8", "HTTPS_PROXY": BH, "HTTP_PROXY": BH,
       "https_proxy": BH, "http_proxy": BH, "ALL_PROXY": BH, "NO_PROXY": "", "SKILLSPECTOR_OSV_TIMEOUT": "0"}
def cmd(d, out):
    if tool == "skillspector": return [T + "/venv_skillspector/bin/skillspector", "scan", d, "--no-llm", "--format", "json", "--output", out], None
    if tool == "cisco": return [T + "/venv_cisco/bin/skill-scanner", "scan", d, "--use-behavioral", "--format", "json", "--output", out], None
    if tool == "skillshield": return [T + "/venv_skillshield/bin/skillshield", "scan", d, "--format", "json"], out
    if tool == "skillfrisk": return [T + "/venv_skillfrisk/bin/skillfrisk", "scan", d, "--json"], out
    if tool == "skillguardcli": return [T + "/venv_skillguardcli/bin/skillguard", "scan", d, "--format", "json"], out
    raise SystemExit("unknown tool")
def one(i):
    s = skills[i]; out = f"{od}/{i}.json"
    if os.path.exists(out) and os.path.getsize(out) > 0:
        return None
    c, stdout_to = cmd(s["dir"], out); t0 = time.time()
    try:
        p = subprocess.run(c, env=ENV, cwd=T + "/home_scan", capture_output=True, timeout=600)
        rc = p.returncode; err = p.stderr[-800:].decode("utf8", "replace")
        if stdout_to: open(stdout_to, "wb").write(p.stdout)
    except subprocess.TimeoutExpired:
        rc = "timeout"; err = ""
    return {"i": i, "repo": s["repo"], "rel": s["rel"], "dir": s["dir"], "rc": rc, "secs": round(time.time() - t0, 2), "stderr_tail": err if rc not in (0, 1, 2) else err[-200:]}
with ThreadPoolExecutor(npar) as ex, open(f"{T}/out/scans/{tool}.jsonl", "a") as idx:
    for r in ex.map(one, range(len(skills))):
        if r: idx.write(json.dumps(r) + "\n"); idx.flush()
print("done", tool)
