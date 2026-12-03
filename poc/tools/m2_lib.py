"""M2 runner helpers: scan the items of a frozen view in child processes.

Safety (M2 brief section 5): the engine only reads text. Each worker process
runs under nice 19 with an address-space limit (RLIMIT_AS) and a per-item
time limit (SIGALRM); it waits while the 1-minute load average is above 20.
Nothing here prints skill text: results are numbers, rule ids and spans.
"""

from __future__ import annotations

import csv
import os
import resource
import signal
import sys
import time
import traceback
from multiprocessing import get_context

HERE = os.path.dirname(os.path.abspath(__file__))
POC = os.path.dirname(HERE)
if POC not in sys.path:
    sys.path.insert(0, POC)

from winnow_scanner import chains, collect, engine, score  # noqa: E402
from winnow_scanner.errors import IntakeError  # noqa: E402

VIEWS = os.path.join(POC, "out", "m2_views")
ITEM_SECONDS = 120
AS_BYTES = 3 * 1024 ** 3
MAX_LOAD = 20.0


class ItemTimeout(Exception):
    pass


def _alarm(signum, frame):
    raise ItemTimeout()


def _init_worker():
    try:
        os.nice(19)
    except OSError:
        pass
    try:
        resource.setrlimit(resource.RLIMIT_AS, (AS_BYTES, AS_BYTES))
    except (ValueError, OSError):
        pass
    signal.signal(signal.SIGALRM, _alarm)


def wait_for_load() -> None:
    while os.getloadavg()[0] > MAX_LOAD:
        time.sleep(15)


def read_view(name_or_path: str) -> list[dict]:
    path = name_or_path if os.sep in name_or_path else os.path.join(VIEWS, name_or_path + ".tsv")
    with open(path, encoding="utf-8") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def skill_refs(path: str, nested: bool):
    """(rel_dir, loader) for the item: its folder skill, plus nested skills when asked.

    A folder without any SKILL.md is scanned as one skill (all its files).
    """
    refs, _ = collect.find_skills(path)
    if not nested:
        refs = [r for r in refs if r.rel_dir == ""]
    if not refs:
        return [("", lambda: collect.collect_folder_skill(path, "", set()))]
    return [(r.rel_dir, r.load) for r in refs]


def scan_skill(si) -> dict:
    a = engine.analyze(si.files, withheld=si.withheld, skipped=si.skipped)
    found = chains.build(a.bundle, a.signals)
    res = score.score(found, a.bundle.capabilities)
    top = res.chains[0] if res.chains else None
    return {
        "risk": res.risk,
        "family": res.family,
        "rule": top.rule if top is not None and res.family != "none" else None,
        "modifiers": list(top.modifiers) if top is not None and res.family != "none" else [],
        "rules": sorted({c.rule for c in res.chains}),
        "chain_scores": {c.rule: max(x.score for x in res.chains if x.rule == c.rule)
                         for c in res.chains},
        "evidence": [[s.file, s.line_start, s.line_end] for s in res.evidence],
        "caps": sorted(a.bundle.capabilities),
        "kinds": sorted({s.action.kind for s in a.signals}),
    }


def scan_item(job: tuple) -> dict:
    """job = (uid, path, nested). Returns the item's max-risk skill result."""
    uid, path, nested = job
    wait_for_load()
    t0 = time.perf_counter()
    out: dict = {"uid": uid, "skills": 0, "errors": [], "crash": False, "timeout": False}
    best: dict | None = None
    times = []
    try:
        signal.alarm(ITEM_SECONDS)
        for rel, load in skill_refs(path, nested):
            t1 = time.perf_counter()
            try:
                si = load()
                r = scan_skill(si)
                r["rel"] = rel
                out["skills"] += 1
                if best is None or r["risk"] > best["risk"]:
                    best = r
            except IntakeError as e:
                out["errors"].append(e.code)
            except MemoryError:
                out["errors"].append("memory")
            times.append((time.perf_counter() - t1) * 1000)
        signal.alarm(0)
    except ItemTimeout:
        out["timeout"] = True
    except Exception:
        signal.alarm(0)
        out["crash"] = True
        out["trace"] = traceback.format_exc(limit=3)[-600:]
    finally:
        signal.alarm(0)
    out["ms"] = round((time.perf_counter() - t0) * 1000, 2)
    out["skill_ms"] = [round(t, 2) for t in times]
    if best is not None:
        out.update(best)
    else:
        out.update({"risk": None, "family": None, "rule": None, "modifiers": [], "rules": [],
                    "chain_scores": {}, "evidence": [], "caps": [], "kinds": []})
    return out


def run_jobs(jobs: list[tuple], workers: int = 6, progress: str = "") -> list[dict]:
    ctx = get_context("fork")
    out: list[dict] = []
    t0 = time.time()
    with ctx.Pool(workers, initializer=_init_worker, maxtasksperchild=200) as pool:
        for i, r in enumerate(pool.imap_unordered(scan_item, jobs, chunksize=4), start=1):
            out.append(r)
            if progress and i % 1000 == 0:
                print(f"{progress}: {i}/{len(jobs)} {time.time() - t0:.0f}s", file=sys.stderr,
                      flush=True)
    out.sort(key=lambda r: r["uid"])
    return out
