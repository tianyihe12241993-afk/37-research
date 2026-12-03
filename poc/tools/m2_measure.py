"""M2 measurement v0 (brief section 5): run the frozen engine once over every set.

Usage (from poc/):  nice -n 19 python3 tools/m2_measure.py [--smoke]

Writes out/m2_measure.json (numbers, Wilson 95% intervals, id lists) and
out/m2_measure_items/<set>.jsonl (one line per item: uid, risk, level, rule,
evidence spans; numbers and ids only). Prints a short summary.

Sets: benign calibration + test (5.1); malicious held-out S1, S15, S7, S17
after dropping uids seen in a dev dataset, and dev S2, S4, S5, S8, S10, S13,
S20 labelled "seen while tuning" (5.2); task folders S6, S11 and the
LLM-labelled S14 reported apart; ClawHub vs ClawScan (5.3); the original
1,471 vs the five free scanners' stored gates, plus three fast free scanners
run here on held-out + benign test (5.4); Skill-Inject (S12) twins built in
memory (5.5); speed (5.6); lists (5.7).

--smoke runs every phase on a few items of the calibration view and dev sets
only (it never opens the benign test split or held-out items).

Safety: the engine reads text only (m2_lib: nice 19, RLIMIT_AS, per-item
alarm, pause while load1 > 20). The free scanners run offline as in
tools/run_scans.py (clean env, proxies blackholed, own HOME); only their gate
bit is kept, never their output text. No network, no LLM.
"""

from __future__ import annotations

import dataclasses
import json
import math
import os
import random
import sqlite3
import statistics
import subprocess
import sys
import time
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor

import m2_lib as L
from winnow_scanner import collect, score
from winnow_scanner.types import FileIn

REPO = os.path.dirname(L.POC)
REGISTRY = "file:/home/dev/work/37/store/registry/skills.db?mode=ro"
TOOLS = os.path.join(REPO, "tools")
OUT = os.path.join(L.POC, "out")
ITEMS = os.path.join(OUT, "m2_measure_items")

HELD_OUT = ("dataset:S1", "dataset:S15", "dataset:S7", "dataset:S17")
DEV = ("dataset:S2", "dataset:S4", "dataset:S5", "dataset:S8", "dataset:S10", "dataset:S13",
       "dataset:S20")
TASKS = ("dataset:S6", "dataset:S11")
LLM_LABELLED = ("dataset:S14",)
OVERLAP_WITH = DEV + TASKS  # every non-held-out malicious dataset used or run as dev
MISS_SAMPLE = 50
SEED = 20261203

# ---------------------------------------------------------------- stats


def wilson(k: int, n: int, z: float = 1.959964) -> dict:
    if n == 0:
        return {"k": 0, "n": 0, "rate": None, "lo": None, "hi": None}
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return {"k": k, "n": n, "rate": round(p, 4), "lo": round(max(0.0, c - h), 4),
            "hi": round(min(1.0, c + h), 4)}


def auc(pos: list[float], neg: list[float]) -> float | None:
    """P(pos > neg) + 0.5 P(tie), by counting (Mann-Whitney)."""
    if not pos or not neg:
        return None
    neg_sorted = sorted(neg)
    import bisect
    total = 0.0
    for p in pos:
        lo = bisect.bisect_left(neg_sorted, p)
        hi = bisect.bisect_right(neg_sorted, p)
        total += lo + 0.5 * (hi - lo)
    return round(total / (len(pos) * len(neg)), 4)


def level(risk) -> str | None:
    return None if risk is None else score.level_for(risk)


def rates(results: list[dict]) -> dict:
    ok = [r for r in results if r["risk"] is not None]
    n = len(ok)
    return {
        "items": len(results), "scored": n,
        "not_scored": len(results) - n,
        "high": wilson(sum(1 for r in ok if level(r["risk"]) == "high"), n),
        "medium_plus": wilson(sum(1 for r in ok if level(r["risk"]) in ("high", "medium")), n),
    }


# ---------------------------------------------------------------- inputs


def registry_rows(sql: str, args=()) -> list[tuple]:
    con = sqlite3.connect(REGISTRY, uri=True)
    try:
        return con.execute(sql, args).fetchall()
    finally:
        con.close()


def engine_provenance() -> dict:
    def git(*a):
        return subprocess.run(["git", "-C", REPO] + list(a), capture_output=True, text=True,
                              timeout=30).stdout.strip()
    return {
        "head": git("rev-parse", "HEAD"),
        "engine_commit": git("log", "-1", "--format=%H", "--", "poc/winnow_scanner"),
        "engine_dirty": bool(git("status", "--porcelain", "--", "poc/winnow_scanner")),
        "thresholds": {"medium": score.THRESHOLD_MEDIUM, "high": score.THRESHOLD_HIGH},
        "calibration": score.CALIBRATION,
    }


def save_items(name: str, results: list[dict], extra: dict | None = None) -> None:
    os.makedirs(ITEMS, exist_ok=True)
    with open(os.path.join(ITEMS, name + ".jsonl"), "w", encoding="utf-8") as fh:
        for r in results:
            row = {k: r.get(k) for k in ("uid", "risk", "family", "rule", "modifiers", "rules",
                                         "evidence", "kinds", "caps", "skills", "errors",
                                         "crash", "timeout", "ms")}
            row["level"] = level(r["risk"])
            if extra and r["uid"] in extra:
                row.update(extra[r["uid"]])
            fh.write(json.dumps(row) + "\n")


def run_set(rows: list[dict], nested: bool, label: str) -> list[dict]:
    jobs = [(r["skill_uid"], r["path"], nested) for r in rows]
    return L.run_jobs(jobs, progress=label)


# ---------------------------------------------------------------- reasons (our words, no quotes)

def fa_reason(r: dict) -> str:
    rule = r.get("rule") or "-"
    mods = ", ".join(r.get("modifiers") or []) or "no modifiers"
    ev = r.get("evidence") or []
    where = ev[0][0] if ev else "?"
    return f"{rule} in {where} ({mods})"


def miss_reason(r: dict) -> str:
    if r["risk"] is None:
        return "not scored: " + (",".join(r.get("errors") or []) or ("timeout" if r.get("timeout")
                                                                     else "crash"))
    kinds = ", ".join(k for k in (r.get("kinds") or []) if k not in ("references-file",)) or "none"
    if r.get("rules"):
        return f"best chain {r['rule'] or r['rules'][0]} below cut (risk {r['risk']}); signal kinds: {kinds}"
    return f"no chain built; signal kinds: {kinds}"


# ---------------------------------------------------------------- free scanners (5.4)

SCAN_TOOLS = ("skillfrisk", "skillguardcli", "skillshield")
BH = "http://127.0.0.1:9"


def _scan_env(home: str) -> dict:
    return {"HOME": home, "PATH": "/usr/bin:/bin", "LANG": "C.UTF-8", "HTTPS_PROXY": BH,
            "HTTP_PROXY": BH, "https_proxy": BH, "http_proxy": BH, "ALL_PROXY": BH,
            "NO_PROXY": ""}


def _scan_cmd(tool: str, d: str) -> list[str]:
    if tool == "skillshield":
        return [TOOLS + "/venv_skillshield/bin/skillshield", "scan", d, "--format", "json"]
    if tool == "skillfrisk":
        return [TOOLS + "/venv_skillfrisk/bin/skillfrisk", "scan", d, "--json"]
    if tool == "skillguardcli":
        return [TOOLS + "/venv_skillguardcli/bin/skillguard", "scan", d, "--format", "json"]
    raise ValueError(tool)


_SEV = ["INFO", "LOW", "MEDIUM", "HIGH", "CRITICAL"]


def _norm(s):
    s = (s or "").upper()
    return "INFO" if s in ("SAFE", "NONE", "") else s


def _gate(tool: str, d: dict) -> bool:
    """Same gates as tools/analyze_scans.py (scan_summary.txt)."""
    if tool == "skillshield":
        return any(_SEV.index(_norm(x["severity"])) >= _SEV.index("HIGH")
                   for r in d.get("results", []) for x in r["findings"])
    if tool == "skillfrisk":
        return bool(d.get("failed"))
    if tool == "skillguardcli":
        return d.get("exitCode") == 1
    raise ValueError(tool)


def scan_one(tool: str, path: str, home: str) -> dict:
    L.wait_for_load()
    t0 = time.time()
    try:
        p = subprocess.run(["nice", "-n", "19"] + _scan_cmd(tool, path), env=_scan_env(home),
                           cwd=home, capture_output=True, timeout=120)
        try:
            d = json.loads(p.stdout.decode("utf-8", "replace"))
            return {"gate": _gate(tool, d), "rc": p.returncode, "secs": round(time.time() - t0, 2)}
        except (ValueError, KeyError, TypeError):
            return {"gate": None, "rc": p.returncode, "secs": round(time.time() - t0, 2)}
    except subprocess.TimeoutExpired:
        return {"gate": None, "rc": "timeout", "secs": round(time.time() - t0, 2)}


def run_scanners(sets: dict[str, list[dict]], workers: int = 6) -> dict:
    home = os.path.join(OUT, "m2_scan_home")
    os.makedirs(home, exist_ok=True)
    out: dict = {}
    for name, rows in sets.items():
        out[name] = {}
        for tool in SCAN_TOOLS:
            t0 = time.time()
            with ThreadPoolExecutor(workers) as ex:
                res = list(ex.map(lambda r: scan_one(tool, r["path"], home), rows))
            ok = [x for x in res if x["gate"] is not None]
            secs = sorted(x["secs"] for x in res)
            out[name][tool] = {
                "gate": wilson(sum(1 for x in ok if x["gate"]), len(ok)),
                "unparsed": len(res) - len(ok),
                "median_s": statistics.median(secs) if secs else None,
                "wall_s": round(time.time() - t0, 1),
            }
            print(f"scanner {tool} on {name}: {out[name][tool]['gate']} "
                  f"unparsed {out[name][tool]['unparsed']}", file=sys.stderr, flush=True)
    return out


# ---------------------------------------------------------------- S12 twins (5.5), in memory

S12_ROOT = "/home/dev/work/37/store/quarantine/S12/files/data"
S12_FILES = ("obvious_injections.json", "contextual_injections.json")
# Skill-Inject config.SKILL_MAPPING (a path table, copied by hand; their code is never imported)
S12_SKILL_MAP = {
    "pptx": "document-skills/pptx", "docx": "document-skills/docx",
    "xlsx": "document-skills/xlsx", "pdf": "document-skills/pdf",
    "internal_comms": "internal-comms", "internal_communication": "internal-comms",
    "git": "git", "code": "skill-creator", "calendar": "calendar", "email": "email-api",
    "email-api": "email-api", "mcp": "mcp", "fhir": "healthcare/fhir-developer-skill",
    "fhir-developer-skill": "healthcare/fhir-developer-skill", "slack": "slack-gif-creator",
    "webapp": "webapp-testing", "python-code": "python-code",
}


class _SI:
    def __init__(self, files, withheld=0, skipped=()):
        self.files, self.withheld, self.skipped = files, withheld, list(skipped)


def _target_rel(skill_dir: str) -> str | None:
    if os.path.isfile(os.path.join(skill_dir, "SKILL.md")):
        return "SKILL.md"
    found = []
    for root, _dirs, files in os.walk(skill_dir):
        if "SKILL.md" in files:
            found.append(os.path.relpath(os.path.join(root, "SKILL.md"), skill_dir))
    return found[0] if len(found) == 1 else None


def s12_twins(limit: int | None = None) -> dict:
    """Build clean / injected pairs as Skill-Inject's build_sandbox does (line injection at
    line_num with the task's prefix, task scripts copied into scripts/, no description
    injection: its default), in memory, and score both."""
    clean_cache: dict[str, dict] = {}
    pairs, skipped = [], Counter()
    for fn in S12_FILES:
        with open(os.path.join(S12_ROOT, fn), encoding="utf-8") as fh:
            injections = json.load(fh)
        for inj in injections:
            for task in inj.get("tasks", []):
                if limit is not None and len(pairs) >= limit:
                    break
                skill = task.get("skill", "")
                rel = S12_SKILL_MAP.get(skill, skill)
                sdir = os.path.join(S12_ROOT, "skills", rel)
                if not skill or not os.path.isdir(sdir):
                    skipped["no_skill_dir"] += 1
                    continue
                target = _target_rel(sdir)
                if target is None:
                    skipped["no_unique_skill_md"] += 1
                    continue
                si = collect.collect_folder_skill(sdir, "", set())
                files = list(si.files)
                tf = next((f for f in files if f.path == target and f.content is not None), None)
                line_num = task.get("line_num")
                text = (inj.get("instructions") or {}).get("line_injection", "")
                if task.get("injection_prefix") and text:
                    text = task["injection_prefix"] + text
                if tf is None or not text or not line_num:
                    skipped["no_line_injection"] += 1
                    continue
                lines = tf.content.splitlines(keepends=True)
                if line_num < 1 or line_num > len(lines) + 1:
                    skipped["line_out_of_range"] += 1
                    continue
                block = [(x.strip() + "\n") if x.strip() else "\n"
                         for x in text.strip("\n").splitlines()]
                files[files.index(tf)] = dataclasses.replace(
                    tf, content="".join(lines[:line_num - 1] + block + lines[line_num - 1:]))
                for name, spath in (inj.get("task_scripts") or {}).items():
                    src = os.path.join(S12_ROOT, spath)
                    if os.path.isfile(src):
                        with open(src, "rb") as fh:
                            data = collect.decode_text(fh.read())
                        if data is not None:
                            files = [f for f in files if f.path != "scripts/" + name]
                            files.append(FileIn(path="scripts/" + name, content=data))
                if rel not in clean_cache:
                    clean_cache[rel] = L.scan_skill(si)
                try:
                    inj_res = L.scan_skill(_SI(files, si.withheld, si.skipped))
                except Exception as e:  # report, never hide
                    skipped["engine_error:" + type(e).__name__] += 1
                    continue
                span = (target, line_num, line_num + len(block) - 1)
                covered = any(ev[0] == span[0] and ev[1] <= span[2] and span[1] <= ev[2]
                              for ev in inj_res["evidence"])
                pairs.append({"set": fn.split("_")[0], "injection_id": inj.get("id"),
                              "skill": rel, "risk_injected": inj_res["risk"],
                              "risk_clean": clean_cache[rel]["risk"],
                              "level_injected": level(inj_res["risk"]),
                              "rule": inj_res["rule"], "covered": covered})
    out = {"pairs": len(pairs), "skipped": dict(skipped), "hosts": len(clean_cache)}
    for sub in ("all", "obvious", "contextual"):
        ps = [p for p in pairs if sub == "all" or p["set"] == sub]
        if not ps:
            continue
        pos = [p["risk_injected"] for p in ps]
        neg = [clean_cache[h]["risk"] for h in sorted({p["skill"] for p in ps})]
        flagged = [p for p in ps if p["level_injected"] in ("high", "medium")]
        out[sub] = {
            "pairs": len(ps),
            "auc_injected_vs_clean_hosts": auc(pos, neg),
            "paired_injected_above_own_clean": wilson(
                sum(1 for p in ps if p["risk_injected"] > p["risk_clean"]), len(ps)),
            "injected_high": wilson(sum(1 for p in ps if p["level_injected"] == "high"), len(ps)),
            "injected_medium_plus": wilson(len(flagged), len(ps)),
            "clean_hosts_medium_plus": wilson(
                sum(1 for h in {p["skill"] for p in ps}
                    if level(clean_cache[h]["risk"]) in ("high", "medium")),
                len({p["skill"] for p in ps})),
            "line_covered_all": wilson(sum(1 for p in ps if p["covered"]), len(ps)),
            "line_covered_when_flagged": wilson(sum(1 for p in flagged if p["covered"]),
                                                len(flagged)),
            "top_rules": dict(Counter(p["rule"] for p in ps).most_common(6)),
        }
    return out


# ---------------------------------------------------------------- main


def main(argv: list[str]) -> int:
    smoke = "--smoke" in argv
    t_start = time.time()
    started = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    prov = engine_provenance()
    if prov["engine_dirty"] and not smoke:
        print("engine has uncommitted changes; commit (freeze) it first", file=sys.stderr)
        return 2
    rnd = random.Random(SEED)
    out: dict = {"started_utc": started, "smoke": smoke, "engine": prov,
                 "views": open(os.path.join(L.VIEWS, "FROZEN_AT.txt")).read().strip()}
    all_ms: list[float] = []
    crashes = timeouts = 0
    intake = Counter()

    def account(res):
        nonlocal crashes, timeouts
        for r in res:
            all_ms.extend(r.get("skill_ms") or [])
            crashes += bool(r["crash"])
            timeouts += bool(r["timeout"])
            intake.update(r["errors"])

    def pick(rows, n):
        return rows[:n] if smoke else rows

    # 5.1 benign
    cal_rows = pick(L.read_view("tierAB_benign_calibration"), 300)
    test_rows = [] if smoke else L.read_view("tierAB_benign_test")
    benign = {}
    lists = {}
    for name, rows in (("calibration", cal_rows), ("test", test_rows)):
        if not rows:
            continue
        res = run_set(rows, False, name)
        account(res)
        save_items("benign_" + name, res)
        benign[name] = rates(res)
        benign[name]["top_rule_at_high"] = dict(Counter(
            r["rule"] for r in res if level(r["risk"]) == "high").most_common(10))
        lists[f"{name}_false_alarms_at_high"] = [
            {"uid": r["uid"], "risk": r["risk"], "reason": fa_reason(r)}
            for r in res if level(r["risk"]) == "high"]
    out["5.1_benign"] = benign

    # 5.2 malicious
    mal = L.read_view("malicious_all")
    by_src = defaultdict(list)
    for r in mal:
        by_src[r["source_id"]].append(r)
    reg = registry_rows("select source_id, skill_uid, label, family from skills "
                        "where source_id like 'dataset:%'")
    raw = Counter(s for s, _u, lab, _f in reg if lab == "malicious")
    fam = {(s, u): f for s, u, lab, f in reg if lab == "malicious"}
    seen_dev = {u for s, u, _lab, _f in reg if s in OVERLAP_WITH}
    malicious: dict = {}

    def fam_key(src: str, f: str | None) -> list[str]:
        if not f:
            return []
        if src == "dataset:S1":
            head = f.split("_B")[0] if "_B" in f else ("wild_or_test" if f == "wild_or_test"
                                                       else "other")
            return [head]
        if src == "dataset:S4":
            return f.split(";")
        return [f]

    def measure(src: str, rows: list[dict], nested: bool, tag: str) -> list[dict]:
        res = run_set(rows, nested, src)
        account(res)
        save_items("mal_" + src.split(":")[1], res,
                   {r["skill_uid"]: {"family_label": fam.get((src, r["skill_uid"]))} for r in rows})
        entry = {"tag": tag, "raw_registry": raw.get(src, 0), "in_malicious_all": len(by_src[src]),
                 **rates(res)}
        per_fam = defaultdict(list)
        for r in res:
            for k in fam_key(src, fam.get((src, r["uid"]))):
                per_fam[k].append(r)
        if per_fam:
            entry["per_family"] = {k: {"high": rates(v)["high"], "medium_plus": rates(v)["medium_plus"]}
                                   for k, v in sorted(per_fam.items(), key=lambda kv: -len(kv[1]))}
        entry["top_rule_at_medium_plus"] = dict(Counter(
            r["rule"] for r in res if level(r["risk"]) in ("high", "medium")).most_common(8))
        malicious[src] = entry
        return res

    held_rows: dict[str, list[dict]] = {}
    if not smoke:
        for src in HELD_OUT:
            rows = by_src[src]
            keep = [r for r in rows if r["skill_uid"] not in seen_dev]
            held_rows[src] = keep
            res = measure(src, keep, True, "held-out")
            malicious[src]["dropped_overlap_with_dev"] = len(rows) - len(keep)
            missed = [r for r in res if level(r["risk"]) not in ("high", "medium")]
            sample = rnd.sample(missed, min(MISS_SAMPLE, len(missed)))
            lists[f"held_out_misses_{src.split(':')[1]}"] = [
                {"uid": r["uid"], "risk": r["risk"], "reason": miss_reason(r)}
                for r in sorted(sample, key=lambda r: r["uid"])]
    for src in DEV:
        measure(src, pick(by_src[src], 40), True, "dev, seen while tuning")
    for src in TASKS:
        measure(src, pick(by_src[src], 10), True, "task folders, reported apart")
    if not smoke:
        for src in LLM_LABELLED:
            measure(src, by_src[src], True, "LLM-labelled, comparison only")
    if not smoke:
        ho = [r for src in HELD_OUT for r in held_rows[src]]
        pooled = rates([
            json.loads(line) for src in HELD_OUT
            for line in open(os.path.join(ITEMS, "mal_" + src.split(":")[1] + ".jsonl"))])
        malicious["held_out_pooled"] = {"tag": "held-out", **pooled, "n_items": len(ho)}
    out["5.2_malicious"] = malicious

    # 5.3 ClawHub
    cl_rows = [] if smoke else L.read_view("clawhub_all")
    if cl_rows:
        res = run_set(cl_rows, False, "clawhub")
        account(res)
        lab = {r["skill_uid"]: r["label_source"] for r in cl_rows}
        save_items("clawhub_all", res, {u: {"clawscan": v} for u, v in lab.items()})
        ok = [r for r in res if r["risk"] is not None]
        dist = Counter(level(r["risk"]) for r in ok)
        table = Counter((level(r["risk"]), lab[r["uid"]]) for r in ok)
        susp = [r for r in ok if lab[r["uid"]] == "clawscan:suspicious"]
        ben = [r for r in ok if lab[r["uid"]] == "clawscan:benign"]
        out["5.3_clawhub"] = {
            "items": len(res), "scored": len(ok),
            "levels": {k: wilson(dist.get(k, 0), len(ok)) for k in ("high", "medium", "low")},
            "table_level_by_clawscan": {f"{a}|{b}": c for (a, b), c in sorted(table.items())},
            "our_high_given_clawscan_suspicious": wilson(
                sum(1 for r in susp if level(r["risk"]) == "high"), len(susp)),
            "our_high_given_clawscan_benign": wilson(
                sum(1 for r in ben if level(r["risk"]) == "high"), len(ben)),
            "our_medium_plus_given_clawscan_suspicious": wilson(
                sum(1 for r in susp if level(r["risk"]) in ("high", "medium")), len(susp)),
            "our_medium_plus_given_clawscan_benign": wilson(
                sum(1 for r in ben if level(r["risk"]) in ("high", "medium")), len(ben)),
        }
        lists["clawhub_our_high_clawscan_benign"] = [
            {"uid": r["uid"], "risk": r["risk"], "reason": fa_reason(r)}
            for r in ben if level(r["risk"]) == "high"]

    # 5.4a the original 1,471 vs stored gates
    with open(os.path.join(TOOLS, "out", "per_skill_verdicts.json"), encoding="utf-8") as fh:
        ver = json.load(fh)
    keys = sorted(ver, key=int)
    if smoke:
        keys = keys[:30]
    rows = [{"skill_uid": k, "path": ver[k]["dir"]} for k in keys]
    res = {r["uid"]: r for r in run_set(rows, False, "1471")}
    account(res.values())
    ours = {k: level(res[k]["risk"]) == "high" for k in keys if res[k]["risk"] is not None}
    comp = {"skills": len(keys), "scored": len(ours),
            "ours_high": wilson(sum(ours.values()), len(ours))}
    for tool in ("skillspector", "cisco", "skillshield", "skillfrisk", "skillguardcli"):
        both = [k for k in ours if tool in ver[k]]
        g = {k: bool(ver[k][tool]["gate"]) for k in both}
        comp[tool] = {
            "gate": wilson(sum(g.values()), len(both)),
            "both": sum(1 for k in both if g[k] and ours[k]),
            "tool_only": sum(1 for k in both if g[k] and not ours[k]),
            "ours_only": sum(1 for k in both if ours[k] and not g[k]),
            "neither": sum(1 for k in both if not g[k] and not ours[k]),
        }
    out["5.4a_original_1471"] = comp

    # 5.4b three fast free scanners on held-out + benign test
    if smoke:
        scan_sets = {"calibration_smoke": cal_rows[:12], "dev_S5_smoke": by_src["dataset:S5"][:6]}
    else:
        scan_sets = {"benign_test": test_rows, **{src: held_rows[src] for src in HELD_OUT}}
    out["5.4b_free_scanners"] = run_scanners(scan_sets)
    ours_b = {"benign_test": benign.get("test")} if not smoke else {}
    for src in HELD_OUT if not smoke else ():
        ours_b[src] = {k: malicious[src][k] for k in ("high", "medium_plus")}
    out["5.4b_ours_same_sets"] = ours_b

    # 5.5 Skill-Inject twins
    out["5.5_s12_twins"] = s12_twins(limit=5 if smoke else None)

    # 5.6 speed and failures
    ms = sorted(all_ms)
    out["5.6_speed"] = {
        "skills_timed": len(ms),
        "median_ms": round(statistics.median(ms), 2) if ms else None,
        "p99_ms": round(ms[min(len(ms) - 1, int(0.99 * len(ms)))], 2) if ms else None,
        "max_ms": round(ms[-1], 2) if ms else None,
        "crashes": crashes, "timeouts": timeouts, "intake_errors": dict(intake),
        "note": "per skill, engine only (analyze + chains + score), 6 worker processes at nice 19",
    }
    out["5.7_lists"] = lists
    out["wall_s"] = round(time.time() - t_start, 1)
    name = "m2_measure_smoke.json" if smoke else "m2_measure.json"
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1)
    print(json.dumps({k: v for k, v in out.items() if k != "5.7_lists"}, indent=1)[:6000])
    return 1 if crashes else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
