"""Views = list files in store/views/ (no copies). One TSV per view:
  skill_uid  path(absolute)  source_id  source_ref  tier  label  label_source  use_policy
Rules
- rows with gone_utc set are left out;
- ClawHub: only the newest registered version of each owner/slug;
- dedup inside each view by skill_uid (first seen wins, then lowest id);
- calibration vs test is split BY SOURCE (whole repos), never by skill: sources are ordered
  by sha256(seed + source_id) and filled into calibration until it holds >= the target share
  of that tier's skills; a uid is in exactly one side (the side of its first-seen row).
- keep_split (build-views --keep-split): sources named in the previous INDEX.json split stay on
  their side; only new sources are placed, in the same hash order, to bring calibration back to
  >= the target share of each tier.
"""
import hashlib
import json
import os

from . import paths, registry

COLS = ["skill_uid", "path", "source_id", "source_ref", "tier", "label", "label_source", "use_policy"]


def _rows(con, where, args=()):
    q = f"""SELECT * FROM skills WHERE gone_utc IS NULL AND ({where}) ORDER BY first_seen_utc, id"""
    return con.execute(q, args).fetchall()


def _latest_clawhub(rows):
    best = {}
    for r in rows:
        if r["source_id"] != "clawhub":
            best[("x", r["id"])] = r
            continue
        k = r["source_ref"].rsplit("@", 1)[0]
        if k not in best or (r["first_seen_utc"] or "") >= (best[k]["first_seen_utc"] or ""):
            best[k] = r
    return sorted(best.values(), key=lambda r: (r["first_seen_utc"] or "", r["id"]))


def _dedup(rows):
    seen, out = set(), []
    for r in rows:
        if r["skill_uid"] in seen:
            continue
        seen.add(r["skill_uid"])
        out.append(r)
    return out


def write_view(name, rows, outdir):
    p = os.path.join(outdir, name + ".tsv")
    tmp = p + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write("\t".join(COLS) + "\n")
        for r in rows:
            f.write("\t".join(str(x) for x in [r["skill_uid"], paths.resolve(r["store_path"]), r["source_id"],
                                                r["source_ref"], r["tier"], r["label"], r["label_source"],
                                                r["use_policy"]]) + "\n")
    os.replace(tmp, p)
    return p


def split_by_source(rows, calib_share=0.5, seed="v1", keep=None):
    """keep: {"calibration_sources": [...], "test_sources": [...]} from a previous INDEX.json."""
    keep_c = set((keep or {}).get("calibration_sources", []))
    keep_t = set((keep or {}).get("test_sources", []))
    by_tier = {}
    for r in rows:
        by_tier.setdefault(r["tier"], []).append(r)
    calib_src, test_src = set(), set()
    for tier, rs in sorted(by_tier.items()):
        n_by_src = {}
        for r in rs:
            n_by_src[r["source_id"]] = n_by_src.get(r["source_id"], 0) + 1
        order = sorted(n_by_src, key=lambda s: hashlib.sha256((seed + s).encode()).hexdigest())
        total, acc = len(rs), 0
        for s in order:
            if s in keep_c:
                calib_src.add(s)
                acc += n_by_src[s]
            elif s in keep_t:
                test_src.add(s)
        for s in order:
            if s in keep_c or s in keep_t:
                continue
            if acc < calib_share * total:
                calib_src.add(s)
                acc += n_by_src[s]
            else:
                test_src.add(s)
    calib = [r for r in rows if r["source_id"] in calib_src]
    test = [r for r in rows if r["source_id"] in test_src]
    return calib, test, sorted(calib_src), sorted(test_src)


def build(con=None, outdir=None, seed="v1", log=print, keep_split=False):
    con = con or registry.connect()
    outdir = outdir or paths.sp("views")
    os.makedirs(outdir, exist_ok=True)
    keep = None
    if keep_split:
        with open(os.path.join(outdir, "INDEX.json"), encoding="utf-8") as f:
            prev = json.load(f)
        if prev.get("seed") != seed:
            raise ValueError(f"--keep-split needs the previous seed {prev.get('seed')!r}, got {seed!r}")
        keep = prev["split"]
    dups = registry.recompute_dups(con)
    views = {}
    views["tierA_benign"] = _dedup(_rows(con, "tier='A' AND label='benign_assumed'"))
    ab = _dedup(_rows(con, "tier IN ('A','B') AND label='benign_assumed'"))
    views["tierAB_benign"] = ab
    ch = _dedup(_latest_clawhub(_rows(con, "source_id='clawhub'")))
    views["clawhub_all"] = ch
    views["clawhub_flagged"] = [r for r in ch if r["label"] == "flagged"]
    views["malicious_all"] = _dedup(_rows(con, "tier='M' AND label='malicious'"))
    calib, test, cs, ts = split_by_source(ab, seed=seed, keep=keep)
    views["tierAB_benign_calibration"] = calib
    views["tierAB_benign_test"] = test
    index = {"built_utc": paths.now(), "seed": seed, "kept_previous_split": bool(keep),
             "registry_duplicate_rows": dups, "views": {},
             "split": {"calibration_sources": cs, "test_sources": ts}}
    for name, rows in views.items():
        write_view(name, rows, outdir)
        index["views"][name] = {"skills": len(rows), "sources": len({r["source_id"] for r in rows}),
                                "by_label": _count(rows, "label"), "by_policy": _count(rows, "use_policy")}
        log(f"{name}: {len(rows)} skills from {index['views'][name]['sources']} sources")
    with open(os.path.join(outdir, "INDEX.json"), "w", encoding="utf-8") as f:
        json.dump(index, f, indent=1)
    return index


def _count(rows, k):
    out = {}
    for r in rows:
        out[r[k]] = out.get(r[k], 0) + 1
    return out
