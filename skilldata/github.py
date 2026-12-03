"""GitHub repos -> store/raw/github/<owner>__<repo>/ (shallow clones) -> registry.

List file format (tools/clone_list.txt): "owner/repo category" per line, category
official -> tier A, community -> tier B. A skill = a folder holding a regular SKILL.md.
source_id = github:<owner>/<repo>; source_ref = <owner>/<repo>@<commit>:<skill dir>.
Clones use --depth 1, no submodules, no hooks, symlinks as plain files, no LFS smudge.
Nothing inside a clone is run.
"""
import csv
import json
import os
import subprocess

from . import paths, registry, uid

TIER = {"official": "A", "community": "B"}
MANIFEST = os.path.join(paths.REPO_ROOT, "data", "manifests", "benign_22repos_MANIFEST.csv")


def read_list(list_file):
    out = []
    for line in open(list_file, encoding="utf-8"):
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


def _git(args, cwd=None, timeout=1800):
    env = dict(os.environ, GIT_LFS_SKIP_SMUDGE="1", GIT_TERMINAL_PROMPT="0")
    return subprocess.run(["git", "-c", "core.hooksPath=/dev/null", "-c", "core.symlinks=false"] + args,
                          cwd=cwd, env=env, capture_output=True, text=True, timeout=timeout)


def clone_or_update(repo, update=False):
    d = repo_dir(repo)
    if not os.path.isdir(d):
        r = _git(["clone", "--depth", "1", "--no-recurse-submodules", f"https://github.com/{repo}.git", d])
        return "cloned" if r.returncode == 0 else f"clone failed: {r.stderr.strip()[-300:]}"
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


def license_of(m):
    lic = (m.get("license_spdx_github_api") or "").strip()
    note = (m.get("license_note") or "").strip()
    if "no license stated" in note:
        return "none stated", "no-redistribution"
    return (lic or note or "unknown"), "ok"


def register(list_file, fetch=False, update=False, con=None, log=print):
    con = con or registry.connect()
    man = manifest_rows()
    run = registry.start_run(con, "github", "github:*", json.dumps({"list": list_file, "fetch": fetch}))
    n_ok = n_err = 0
    for repo, cat in read_list(list_file):
        sid = f"github:{repo}"
        d = repo_dir(repo)
        if fetch or update:
            st = clone_or_update(repo, update=update)
            log(f"{repo}: {st}")
            if "failed" in st:
                registry.record_attempt(con, "github", repo, st[:60], False, run_id=run)
                n_err += 1
                continue
        if not os.path.isdir(d):
            log(f"{repo}: not on disk (run with --fetch to clone)")
            n_err += 1
            continue
        sha, cdate = head_info(d)
        m = man.get(os.path.basename(d), {})
        lic, pol = license_of(m)
        tier = TIER[cat]
        first_seen = paths.iso_ms(int(os.stat(os.path.join(d, ".git", "HEAD")).st_mtime * 1000))
        registry.upsert_source(con, sid, kind="github-repo", url=f"https://github.com/{repo}", tier=tier,
                               license=lic, use_policy=pol, fetched_utc=first_seen, store_path=paths.rel(d),
                               notes={"category": cat, "commit": sha, "commit_date": cdate,
                                      "license_note": m.get("license_note", "")}, commit=False)
        dirs = find_skill_dirs(d)
        dir_set = set(dirs)
        prev = {r["store_path"]: r for r in con.execute(
            "SELECT store_path, skill_uid, source_ref FROM skills WHERE source_id=?", (sid,))}
        for sd in dirs:
            full = os.path.join(d, sd) if sd else d
            nested = [x[len(sd) + 1:] if sd else x for x in dir_set if x != sd and (not sd or x.startswith(sd + "/"))]
            s = uid.scan_dir(full, skip_subdirs=nested)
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
                          "published_is": "repo HEAD commit date"},
            }, commit=False)
            n_ok += 1
        con.commit()
        log(f"{repo}: tier {tier}, {len(dirs)} skill dirs")
    dups = registry.recompute_dups(con)
    registry.end_run(con, run, "done", n_ok=n_ok, n_err=n_err, notes={"dups_total": dups})
    return n_ok, n_err
