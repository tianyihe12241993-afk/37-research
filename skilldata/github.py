"""GitHub repos -> store/raw/github/<owner>__<repo>/ (shallow clones) -> registry.

List file format (tools/clone_list.txt): "owner/repo category" per line, category
official -> tier A, community -> tier B. A skill = a folder holding a regular SKILL.md.
source_id = github:<owner>/<repo>; source_ref = <owner>/<repo>@<commit>:<skill dir>.
Clones use --depth 1, no submodules, no hooks, symlinks as plain files, no LFS smudge.
New clones are partial: blobs over 2 MB are not fetched (--filter=blob:limit), left out of the
checkout by a sparse pattern, and listed with their git blob id in .git/skilldata_skipped.json;
the skill_uid records them as "git:<blob id>". Nothing inside a clone is run.
Licence: data/manifests/benign_22repos_MANIFEST.csv first, else tools/sources/candidates.csv.
"""
import concurrent.futures
import csv
import json
import os
import shutil
import subprocess
import time

from . import paths, registry, uid

TIER = {"official": "A", "community": "B"}
MANIFEST = os.path.join(paths.REPO_ROOT, "data", "manifests", "benign_22repos_MANIFEST.csv")
CANDIDATES = os.path.join(paths.REPO_ROOT, "tools", "sources", "candidates.csv")
MAX_BLOB = 2 * 1024 * 1024
SKIPPED_FILE = "skilldata_skipped.json"  # inside .git/, so skill scans never see it
MAX_JOBS = 2


def read_list(list_file):
    out = []
    with open(list_file, encoding="utf-8") as f:
        lines = f.read().splitlines()
    for line in lines:
        line = line.split("#", 1)[0].strip()
        if not line:
            continue
        parts = line.split()
        repo, cat = parts[0], (parts[1] if len(parts) > 1 else "community")
        if cat not in TIER:
            raise ValueError(f"unknown category {cat!r} for {repo}")
        out.append((repo, cat))
    return out


def repo_dir(repo):
    return paths.sp("raw", "github", repo.replace("/", "__"))


def _git(args, cwd=None, timeout=1800, no_lazy=False, stdin=None, text=True):
    env = dict(os.environ, GIT_LFS_SKIP_SMUDGE="1", GIT_TERMINAL_PROMPT="0")
    if no_lazy:
        env["GIT_NO_LAZY_FETCH"] = "1"  # never fetch a filtered-out blob behind our back
    return subprocess.run(["git", "-c", "core.hooksPath=/dev/null", "-c", "core.symlinks=false"] + args,
                          cwd=cwd, env=env, capture_output=True, text=text, timeout=timeout, input=stdin,
                          encoding="utf-8" if text else None, errors="surrogateescape" if text else None)


def sparse_pattern(path):
    """Non-cone sparse-checkout pattern that excludes exactly this path."""
    if "\n" in path or "\r" in path:
        raise ValueError(f"path with a newline cannot be excluded: {path!r}")
    return "!/" + "".join("\\" + c if c in "\\*?[ !#" else c for c in path)


def missing_blobs(d):
    """[(path, blob id)] of tree blobs absent from a partial clone (gitlinks ignored)."""
    r = _git(["rev-list", "--objects", "--missing=print", "HEAD"], cwd=d, no_lazy=True)
    if r.returncode:
        raise RuntimeError(f"rev-list: {r.stderr.strip()[-200:]}")
    miss = {ln[1:].strip() for ln in r.stdout.splitlines() if ln.startswith("?")}
    if not miss:
        return []
    r = _git(["ls-tree", "-r", "-z", "HEAD"], cwd=d, no_lazy=True)
    if r.returncode:
        raise RuntimeError(f"ls-tree: {r.stderr.strip()[-200:]}")
    out = []
    for ent in r.stdout.split("\0"):
        if not ent:
            continue
        meta, path = ent.split("\t", 1)
        _mode, typ, oid = meta.split()
        if typ == "blob" and oid in miss:
            out.append((path, oid))
    return sorted(out)


def clone_new(repo, url=None, max_blob=MAX_BLOB):
    """Shallow partial clone; blobs over max_blob are skipped and recorded. Returns a status string."""
    d = repo_dir(repo)
    url = url or f"https://github.com/{repo}.git"
    os.makedirs(os.path.dirname(d), exist_ok=True)
    r = _git(["clone", "--depth", "1", "--no-recurse-submodules", f"--filter=blob:limit={max_blob}",
              "--no-checkout", url, d], no_lazy=True)
    if r.returncode:
        if os.path.isdir(d):
            shutil.rmtree(d)  # created by this call only (caller checked it was absent)
        return f"clone failed: {r.stderr.strip()[-300:]}"
    try:
        skipped = missing_blobs(d)
        with open(os.path.join(d, ".git", SKIPPED_FILE), "w", encoding="utf-8") as f:
            json.dump({"max_blob": max_blob, "skipped": [{"path": p, "git_oid": o} for p, o in skipped]}, f)
        if skipped:
            pats = "/*\n" + "".join(sparse_pattern(p) + "\n" for p, _ in skipped)
            r = _git(["sparse-checkout", "set", "--no-cone", "--stdin"], cwd=d, no_lazy=True, stdin=pats)
            if r.returncode:
                raise RuntimeError(f"sparse-checkout: {r.stderr.strip()[-200:]}")
        r = _git(["checkout", "-q"], cwd=d, no_lazy=True)
        if r.returncode:
            raise RuntimeError(f"checkout: {r.stderr.strip()[-200:]}")
    except (RuntimeError, ValueError, OSError, subprocess.TimeoutExpired) as e:  # ValueError covers decode errors
        shutil.rmtree(d, ignore_errors=True)
        return f"clone failed: {e}"[:360]
    return "cloned" + (f" ({len(skipped)} files over {max_blob} B not fetched)" if skipped else "")


def load_skipped(d):
    p = os.path.join(d, ".git", SKIPPED_FILE)
    if not os.path.exists(p):
        return []
    with open(p, encoding="utf-8") as f:
        return json.load(f).get("skipped", [])


def clone_or_update(repo, update=False, url=None):
    d = repo_dir(repo)
    if not os.path.isdir(d):
        return clone_new(repo, url=url)
    if update:
        r = _git(["pull", "--ff-only", "--depth", "1"], cwd=d)
        return "updated" if r.returncode == 0 else f"pull failed: {r.stderr.strip()[-300:]}"
    return "present"


def head_info(d):
    sha = _git(["rev-parse", "HEAD"], cwd=d).stdout.strip()
    date = _git(["log", "-1", "--format=%cI"], cwd=d).stdout.strip()
    return sha, date


def find_skill_dirs(root):
    """Relative POSIX dirs under root holding a regular SKILL.md (symlinks and .git skipped)."""
    found, stack = [], [""]
    while stack:
        relp = stack.pop()
        full = os.path.join(root, relp) if relp else root
        try:
            ents = sorted(os.scandir(full), key=lambda e: e.name)
        except OSError:
            continue
        for e in ents:
            if e.is_symlink():
                continue
            if e.is_dir(follow_symlinks=False):
                if e.name != ".git":
                    stack.append(f"{relp}/{e.name}" if relp else e.name)
            elif e.name == "SKILL.md" and e.is_file(follow_symlinks=False):
                found.append(relp)
    return sorted(found)


def manifest_rows():
    rows = {}
    if os.path.exists(MANIFEST):
        for r in csv.DictReader(open(MANIFEST, encoding="utf-8")):
            rows[r["source_dir"]] = r
    return rows


def candidate_rows(path=None):
    path = path or CANDIDATES
    rows = {}
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            for r in csv.DictReader(f):
                rows[f"{r['owner']}/{r['repo']}".lower()] = r
    return rows


def license_of(m, cand=None):
    """(licence, use_policy). Manifest row first; else the candidates.csv row
    (empty licence -> 'none stated'/no-redistribution; NOASSERTION -> no-redistribution)."""
    if not m and cand is not None:
        lic = (cand.get("license") or "").strip()
        if not lic:
            return "none stated", "no-redistribution"
        if lic == "NOASSERTION":
            return "NOASSERTION", "no-redistribution"
        return lic, "ok"
    lic = (m.get("license_spdx_github_api") or "").strip()
    note = (m.get("license_note") or "").strip()
    if "no license stated" in note:
        return "none stated", "no-redistribution"
    return (lic or note or "unknown"), "ok"


def wait_for_load(load_max, log=print, sleep=time.sleep, loadavg=os.getloadavg, step=30.0):
    said = False
    while load_max and loadavg()[0] > load_max:
        if not said:
            log(f"load1 {loadavg()[0]:.1f} > {load_max}: pausing clones")
            said = True
        sleep(step)


def skill_extras(skipped, sd, nested):
    """Skipped (not fetched) files under skill dir sd, minus nested skill dirs, as uid extra_binaries."""
    pre = sd + "/" if sd else ""
    out = []
    for e in skipped:
        p = e["path"]
        if not p.startswith(pre):
            continue
        r = p[len(pre):]
        if any(r.startswith(n + "/") for n in nested):
            continue
        out.append({"path": r, "sha256": "git:" + e["git_oid"]})
    return out


def register(list_file, fetch=False, update=False, con=None, log=print, jobs=1, load_max=20.0, url_of=None):
    con = con or registry.connect()
    man = manifest_rows()
    cands = candidate_rows()
    jobs = max(1, min(int(jobs), MAX_JOBS))
    run = registry.start_run(con, "github", "github:*", json.dumps({"list": list_file, "fetch": fetch, "jobs": jobs}))
    n_ok = n_err = 0
    items = read_list(list_file)

    def prep(repo):
        if not (fetch or update):
            return None
        if not os.path.isdir(repo_dir(repo)) or update:
            wait_for_load(load_max, log=log)
        return clone_or_update(repo, update=update, url=url_of(repo) if url_of else None)

    with concurrent.futures.ThreadPoolExecutor(max_workers=jobs) as ex:
        for (repo, cat), st in zip(items, ex.map(prep, [r for r, _ in items])):
            ok, err = _register_repo(con, repo, cat, st, man, cands, run, log)
            n_ok += ok
            n_err += err
    dups = registry.recompute_dups(con)
    registry.end_run(con, run, "done", n_ok=n_ok, n_err=n_err, notes={"dups_total": dups})
    return n_ok, n_err


def _register_repo(con, repo, cat, st, man, cands, run, log):
    sid = f"github:{repo}"
    d = repo_dir(repo)
    n_ok = 0
    if st is not None:
        log(f"{repo}: {st}")
        if "failed" in st:
            registry.record_attempt(con, "github", repo, st[:60], False, detail=st, run_id=run)
            return 0, 1
    if not os.path.isdir(d):
        log(f"{repo}: not on disk (run with --fetch to clone)")
        return 0, 1
    sha, cdate = head_info(d)
    m = man.get(os.path.basename(d), {})
    lic, pol = license_of(m, cands.get(repo.lower()))
    tier = TIER[cat]
    first_seen = paths.iso_ms(int(os.stat(os.path.join(d, ".git", "HEAD")).st_mtime * 1000))
    skipped = load_skipped(d)
    registry.upsert_source(con, sid, kind="github-repo", url=f"https://github.com/{repo}", tier=tier,
                           license=lic, use_policy=pol, fetched_utc=first_seen, store_path=paths.rel(d),
                           notes={"category": cat, "commit": sha, "commit_date": cdate,
                                  "license_note": m.get("license_note", "") if m else "candidates.csv",
                                  "files_over_2mb_not_fetched": len(skipped)}, commit=False)
    dir_set = set(find_skill_dirs(d))
    for e in skipped:  # a SKILL.md over the size cap still marks a skill folder
        if e["path"] == "SKILL.md" or e["path"].endswith("/SKILL.md"):
            dir_set.add(e["path"].rsplit("/", 1)[0] if "/" in e["path"] else "")
    dirs = sorted(dir_set)
    prev = {r["store_path"]: r for r in con.execute(
        "SELECT store_path, skill_uid, source_ref FROM skills WHERE source_id=?", (sid,))}
    for sd in dirs:
        full = os.path.join(d, sd) if sd else d
        nested = [x[len(sd) + 1:] if sd else x for x in dir_set if x != sd and (not sd or x.startswith(sd + "/"))]
        extra = skill_extras(skipped, sd, nested)
        s = uid.scan_dir(full, extra_binaries=extra, skip_subdirs=nested)
        sp_ = paths.rel(full)
        old = prev.get(sp_)
        if old is not None and old["skill_uid"] == s["uid"]:
            continue  # unchanged since the registered commit
        registry.upsert_skill(con, {
            "skill_uid": s["uid"], "source_id": sid, "source_ref": f"{repo}@{sha}:{sd or '.'}",
            "store_path": sp_, "tier": tier, "label": "benign_assumed", "label_source": f"tier-{tier}",
            "license": lic, "use_policy": pol, "first_seen_utc": first_seen, "published_utc": cdate or None,
            "n_files": s["n_files"], "n_bytes": s["n_bytes"], "n_binary": s["n_binary"],
            "name": os.path.basename(sd) if sd else repo.split("/")[1],
            "extra": {"commit": sha, "nested_skill_dirs": len(nested), "symlinks_skipped": s["n_symlinks"],
                      "published_is": "repo HEAD commit date", "over_2mb_not_fetched": len(extra)},
        }, commit=False)
        n_ok += 1
    con.commit()
    log(f"{repo}: tier {tier}, commit {sha[:12]}, {len(dirs)} skill dirs, licence {lic}/{pol}")
    return n_ok, 0
