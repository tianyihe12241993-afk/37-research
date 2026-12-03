"""`python3 -m skilldata status`: registry counts, ClawHub progress, errors, disk."""
import json
import os
import subprocess

from . import paths, registry


def pid_alive(pid):
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    try:  # a zombie or a reused pid that is not ours
        with open(f"/proc/{pid}/cmdline", "rb") as f:
            return b"skilldata" in f.read()
    except OSError:
        return False


def disk_used(dirs):
    out = {}
    for d in dirs:
        p = paths.sp(d)
        if not os.path.exists(p):
            continue
        r = subprocess.run(["nice", "-n", "19", "du", "-s", "-B1", p], capture_output=True, text=True)
        try:
            out[d] = int(r.stdout.split()[0])
        except (IndexError, ValueError):
            out[d] = None
    return out


def gather(with_disk=True):
    con = registry.connect()
    s = {"store": paths.store_root(), "registry": registry.counts(con)}
    s["sources"] = {r["kind"]: r["n"] for r in con.execute("SELECT kind, COUNT(*) n FROM sources GROUP BY kind")}
    s["attempts"] = {f"{r['source_id']}:{r['outcome']}:{'terminal' if r['terminal'] else 'retry'}": r["n"]
                     for r in con.execute("SELECT source_id, outcome, terminal, COUNT(*) n FROM fetch_attempts "
                                          "GROUP BY source_id, outcome, terminal")}
    s["last_runs"] = [dict(r) for r in con.execute(
        "SELECT run_id, kind, started_utc, ended_utc, status, n_ok, n_err, n_skip, pid FROM fetch_runs "
        "ORDER BY run_id DESC LIMIT 5")]
    pp = paths.sp("logs", "clawhub_progress.json")
    if os.path.exists(pp):
        s["clawhub_progress"] = json.load(open(pp))
    pidf = paths.sp("logs", "clawhub.pid")
    if os.path.exists(pidf):
        try:
            pid = int(open(pidf).read().strip())
            s["clawhub_pid"] = {"pid": pid, "alive": pid_alive(pid)}
        except ValueError:
            pass
    if with_disk:
        s["disk_bytes"] = disk_used(["raw/github", "raw/clawhub", "raw/datasets", "quarantine", "registry", "views", "logs"])
    return s


def show(as_json=False, with_disk=True):
    s = gather(with_disk)
    if as_json:
        print(json.dumps(s, indent=1))
        return
    reg = s["registry"]
    print(f"store {s['store']}")
    print(f"registry: {reg['total']} rows, {reg['dups']} duplicate rows (dup_of set)")
    for k, v in sorted(reg["by_tier_label"].items()):
        print(f"  {k:28s} {v['rows']:>7} rows  {v['dups']:>6} dups")
    cp = s.get("clawhub_progress")
    pid = s.get("clawhub_pid")
    if cp:
        tr = cp["this_run"]
        print(f"clawhub: done {cp['done']}/{cp['listed_total']} (todo {cp['todo']}), list {cp['list']}, "
              f"updated {cp['updated_utc']}")
        print(f"  this run: {tr['items']} items, ok {tr['ok']}, errors {tr['errors']}, handoff {tr['handoff']}; "
              f"rate {cp.get('rate_per_hour_last200') or cp['rate_per_hour_run']}/h; ETA {cp.get('eta_utc')}")
        print(f"  http: {tr['requests']}")
    if pid:
        print(f"  pid {pid['pid']} {'RUNNING' if pid['alive'] else 'not running'}")
    if s["attempts"]:
        print("fetch outcomes without a skills row:")
        for k, v in sorted(s["attempts"].items()):
            print(f"  {k:45s} {v}")
    print("last runs:")
    for r in s["last_runs"]:
        print(f"  #{r['run_id']} {r['kind']} {r['started_utc']} -> {r['ended_utc'] or '...'} {r['status']} "
              f"ok={r['n_ok']} err={r['n_err']} skip={r['n_skip']}")
    if with_disk:
        print("disk:")
        for k, v in s["disk_bytes"].items():
            print(f"  {k:14s} {v / 1e6 if v is not None else float('nan'):10.1f} MB")
