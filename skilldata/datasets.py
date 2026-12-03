"""Public datasets (catalog/datasets.json) -> store/quarantine/<id>/ or store/raw/datasets/<id>/ -> registry.

Per dataset folder:
  FETCH.json      what was fetched: urls, commit, time, every source file (path, size, sha256, kind)
  files/...       text files as in the source (archives extracted text-only into <archive>.d/)
  kept/...        encrypted archives kept exactly as fetched (Datadog only)
  items/<id>/...  one folder per item for row-based datasets (SKILL.md and bundle files)
Fetch = python urllib or git only. Nothing fetched is executed, imported or followed.
Quarantine folders end read-only: dirs 0555, files 0444, no exec bits.
"""
import fnmatch
import hashlib
import json
import os
import shutil
import stat
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

from . import paths, registry, safearchive, uid
from .polite import UA, Client, RateLimiter

CATALOG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "catalog", "datasets.json")
# a python that already has pyarrow (no installs); used only to turn parquet into jsonl
PYARROW_PYTHONS = ["/home/dev/yugos/yugos/.venv/bin/python", "/home/dev/yugos/var/venv-extras/bin/python",
                   "/home/dev/gradients/text/.venv/bin/python"]
LFS_HEAD = b"version https://git-lfs.github.com/spec/v1"
MAX_DOWNLOAD = 2 * 1024 * 1024 * 1024
ARCHIVE_EXT = (".zip", ".tar", ".tar.gz", ".tgz", ".tar.xz", ".txz", ".tar.bz2")


def load_catalog():
    with open(CATALOG, encoding="utf-8") as f:
        return json.load(f)["datasets"]


def ds_root(d):
    return paths.sp("quarantine" if d.get("quarantine") else os.path.join("raw", "datasets"), d["id"])


def log(m):
    print(f"{paths.now()} {m}", flush=True)


# ------------------------------------------------------------------ fetch helpers

def _git(args, cwd=None, timeout=7200):
    env = dict(os.environ, GIT_LFS_SKIP_SMUDGE="1", GIT_TERMINAL_PROMPT="0")
    r = subprocess.run(["nice", "-n", "19", "git", "-c", "core.hooksPath=/dev/null", "-c", "core.symlinks=false",
                        "-c", "filter.lfs.smudge=", "-c", "filter.lfs.process=", "-c", "filter.lfs.required=false"]
                       + args, cwd=cwd, env=env, capture_output=True, timeout=timeout)
    if r.returncode != 0:
        raise RuntimeError(f"git {' '.join(args[:2])} failed: {r.stderr.decode('utf-8', 'replace')[-400:]}")
    return r.stdout


def git_url(f):
    return (f"https://huggingface.co/datasets/{f['repo']}" if f["host"] == "hf" else f"https://github.com/{f['repo']}.git")


def resolve_url(f, commit, path):
    if f["host"] == "hf":
        return f"https://huggingface.co/datasets/{f['repo']}/resolve/{commit}/{urllib.parse.quote(path)}"
    return f"https://media.githubusercontent.com/media/{f['repo']}/{commit}/{urllib.parse.quote(path)}"


def download(url, dest, limiter, max_bytes=MAX_DOWNLOAD, tries=5):
    """Stream url to dest. Returns (sha256, size). Polite: shared limiter, backoff on 429/5xx."""
    delay = 5.0
    for attempt in range(tries):
        limiter.wait()
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        try:
            with urllib.request.urlopen(req, timeout=120) as r, open(dest, "wb") as out:
                h, n = hashlib.sha256(), 0
                while True:
                    b = r.read(1 << 20)
                    if not b:
                        break
                    n += len(b)
                    if n > max_bytes:
                        raise RuntimeError(f"download larger than {max_bytes}")
                    h.update(b)
                    out.write(b)
            os.chmod(dest, 0o644)
            return h.hexdigest(), n
        except urllib.error.HTTPError as e:
            if e.code == 429 or e.code >= 500:
                ra = (e.headers or {}).get("Retry-After")
                w = max(float(ra), delay) if ra and ra.isdigit() else delay
                log(f"  http {e.code}, retry in {w:.0f}s")
                time.sleep(min(w, 300))
                delay *= 2
                continue
            raise RuntimeError(f"http {e.code} for {url}")
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            log(f"  net error {e.__class__.__name__}, retry in {delay:.0f}s")
            time.sleep(delay)
            delay *= 2
    raise RuntimeError(f"gave up on {url}")


def _match(path, patterns):
    return any(fnmatch.fnmatch(path, p) or fnmatch.fnmatch(os.path.basename(path), p) for p in patterns)


class CatFile:
    """git cat-file --batch reader (one long-lived process)."""

    def __init__(self, repo_dir):
        self.p = subprocess.Popen(["git", "cat-file", "--batch"], cwd=repo_dir, stdin=subprocess.PIPE,
                                  stdout=subprocess.PIPE)

    def read(self, sha):
        self.p.stdin.write(sha.encode() + b"\n")
        self.p.stdin.flush()
        head = self.p.stdout.readline().split()
        if len(head) < 3 or head[1] == b"missing":
            return None
        size = int(head[2])
        data = self.p.stdout.read(size)
        self.p.stdout.read(1)
        return data

    def close(self):
        self.p.stdin.close()
        self.p.wait()


def handle_binary_download(tmp, rel, files_dir, fetch, res_files, sha, size):
    """A downloaded non-text file: extract archives text-only, convert parquet, else hash only."""
    low = rel.lower()
    if low.endswith(ARCHIVE_EXT):
        dest = os.path.join(files_dir, rel + ".d")
        os.makedirs(dest, exist_ok=True)
        if low.endswith(".zip"):
            r = safearchive.extract_zip(tmp, dest, pwd=fetch.get("zip_password", "").encode() or None)
        else:
            r = safearchive.extract_tar(tmp, dest)
        res_files.append({"path": rel, "size": size, "sha256": sha, "kind": "archive-extracted-not-kept",
                          "text_members": len(r["text_files"]), "binary_members": len(r["binary_files"]),
                          "skipped_members": len(r["skipped"]), "binaries": r["binary_files"],
                          "skipped": r["skipped"][:200]})
    elif low.endswith(".parquet"):
        out = os.path.join(files_dir, rel + ".jsonl")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        n = parquet_to_jsonl(tmp, out)
        res_files.append({"path": rel, "size": size, "sha256": sha, "kind": "parquet-converted-not-kept",
                          "rows": n, "converted_to": rel + ".jsonl"})
    else:
        res_files.append({"path": rel, "size": size, "sha256": sha, "kind": "binary-not-kept"})


def parquet_to_jsonl(src, out):
    code = ("import json,sys\nimport pyarrow.parquet as pq\nt=pq.read_table(sys.argv[1])\nn=0\n"
            "with open(sys.argv[2],'w',encoding='utf-8') as f:\n"
            "    for b in t.to_batches(2000):\n"
            "        for r in b.to_pylist():\n"
            "            f.write(json.dumps(r,ensure_ascii=False,default=str)+'\\n'); n+=1\n"
            "print(n)\n")
    for py in PYARROW_PYTHONS:
        if os.path.exists(py):
            r = subprocess.run(["nice", "-n", "19", py, "-I", "-c", code, src, out], capture_output=True, text=True,
                               cwd="/", timeout=3600)
            if r.returncode == 0:
                os.chmod(out, 0o644)
                return int(r.stdout.strip() or 0)
            raise RuntimeError(f"parquet conversion failed: {r.stderr[-300:]}")
    raise RuntimeError("no python with pyarrow found")


def fetch_git(d, root, limiter):
    f = d["fetch"]
    files_dir, staging = os.path.join(root, "files"), os.path.join(root, ".staging")
    shutil.rmtree(staging, ignore_errors=True)
    os.makedirs(staging)
    gdir = os.path.join(staging, "git")
    limiter.wait()
    _git(["clone", "--depth", "1", "--no-checkout", "--no-recurse-submodules", git_url(f), gdir], timeout=7200)
    commit = _git(["rev-parse", "HEAD"], cwd=gdir).decode().strip()
    tree = _git(["ls-tree", "-r", "-l", "-z", "HEAD"], cwd=gdir).split(b"\0")
    cat = CatFile(gdir)
    res_files, lfs_todo = [], []
    n_text = 0
    try:
        for ent in tree:
            if not ent:
                continue
            meta, path = ent.split(b"\t", 1)
            mode, typ, sha, size = meta.split()
            rel = path.decode("utf-8", "replace")
            if typ != b"blob" or mode in (b"120000", b"160000"):
                res_files.append({"path": rel, "kind": "symlink-or-submodule-skipped"})
                continue
            why = safearchive.bad_path(rel)
            if why:
                res_files.append({"path": rel[:300], "kind": f"bad-path-{why}"})
                continue
            data = cat.read(sha.decode())
            if data is None:
                res_files.append({"path": rel, "kind": "missing-blob"})
                continue
            if data.startswith(LFS_HEAD) and len(data) < 1024:
                info = dict(line.split(" ", 1) for line in data.decode().splitlines() if " " in line)
                lfs = {"path": rel, "oid": info.get("oid", ""), "size": int(info.get("size", 0) or 0)}
                if _match(rel, f.get("lfs", [])):
                    lfs_todo.append(lfs)
                else:
                    res_files.append({**lfs, "kind": "lfs-not-fetched"})
                continue
            h = hashlib.sha256(data).hexdigest()
            kind, why = uid.classify(data)
            if kind == "binary":
                res_files.append({"path": rel, "size": len(data), "sha256": h, "kind": f"binary-not-kept:{why}"})
                continue
            tmpres = safearchive.new_result()
            if safearchive.write_text(files_dir, rel, data, tmpres):
                res_files.append({"path": rel, "size": len(data), "sha256": h, "kind": "text"})
                n_text += 1
            else:
                res_files.append({"path": rel, "kind": "write-skipped", "why": tmpres["skipped"][:1]})
    finally:
        cat.close()
    log(f"  {d['id']}: git {commit[:12]} text={n_text} lfs_to_fetch={len(lfs_todo)}")
    for lf in lfs_todo:
        tmp = os.path.join(staging, "dl.tmp")
        sha, size = download(resolve_url(f, commit, lf["path"]), tmp, limiter)
        kind, _ = uid.hash_classify_file(tmp)[2], None
        if kind == "text" and not lf["path"].lower().endswith(ARCHIVE_EXT + (".parquet",)):
            dest = os.path.join(files_dir, *lf["path"].split("/"))
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            if os.path.lexists(dest):
                os.remove(dest)
            shutil.move(tmp, dest)
            os.chmod(dest, 0o644)
            res_files.append({"path": lf["path"], "size": size, "sha256": sha, "kind": "text(lfs)"})
        else:
            handle_binary_download(tmp, lf["path"], files_dir, f, res_files, sha, size)
            if os.path.exists(tmp):
                os.remove(tmp)
        log(f"  {d['id']}: lfs {lf['path']} {size / 1e6:.1f} MB")
    shutil.rmtree(staging, ignore_errors=True)
    return {"commit": commit, "files": res_files}


def fetch_git_sparse(d, root, limiter):
    """Blob-less sparse clone of one path (Datadog). Encrypted zips are kept as fetched in kept/."""
    f = d["fetch"]
    staging = os.path.join(root, ".staging")
    shutil.rmtree(staging, ignore_errors=True)
    os.makedirs(staging)
    gdir = os.path.join(staging, "git")
    limiter.wait()
    _git(["clone", "--depth", "1", "--filter=blob:none", "--no-checkout", "--sparse", git_url(f), gdir])
    _git(["sparse-checkout", "set", "--no-cone", f"/{f['path']}/"], cwd=gdir)
    _git(["checkout"], cwd=gdir)
    commit = _git(["rev-parse", "HEAD"], cwd=gdir).decode().strip()
    src = os.path.join(gdir, *f["path"].split("/"))
    kept, files_dir = os.path.join(root, "kept"), os.path.join(root, "files")
    res_files = []
    for dp, dns, fns in os.walk(src, followlinks=False):
        for fn in sorted(fns):
            full = os.path.join(dp, fn)
            rel = os.path.relpath(full, src).replace(os.sep, "/")
            if os.path.islink(full):
                res_files.append({"path": rel, "kind": "symlink-skipped"})
                continue
            sha, size, kind = uid.hash_classify_file(full)
            if kind == "text":
                dest = os.path.join(files_dir, *rel.split("/"))
                os.makedirs(os.path.dirname(dest), exist_ok=True)
                shutil.copyfile(full, dest, follow_symlinks=False)
                os.chmod(dest, 0o644)
                res_files.append({"path": rel, "size": size, "sha256": sha, "kind": "text"})
            elif fn.lower().endswith(".zip") and f.get("keep_encrypted"):
                dest = os.path.join(kept, *rel.split("/"))
                os.makedirs(os.path.dirname(dest), exist_ok=True)
                shutil.copyfile(full, dest, follow_symlinks=False)
                os.chmod(dest, 0o444)
                ex = os.path.join(files_dir, rel + ".d")
                os.makedirs(ex, exist_ok=True)
                try:
                    r = safearchive.extract_zip(full, ex, pwd=f.get("zip_password", "").encode())
                    res_files.append({"path": rel, "size": size, "sha256": sha, "kind": "encrypted-zip-kept",
                                      "text_members": len(r["text_files"]), "binary_members": len(r["binary_files"]),
                                      "encrypted_unreadable": r["encrypted"], "binaries": r["binary_files"],
                                      "skipped": r["skipped"][:50]})
                except Exception as e:
                    res_files.append({"path": rel, "size": size, "sha256": sha, "kind": "encrypted-zip-kept",
                                      "extract_error": e.__class__.__name__})
            else:
                res_files.append({"path": rel, "size": size, "sha256": sha, "kind": "binary-not-kept"})
    shutil.rmtree(staging, ignore_errors=True)
    return {"commit": commit, "files": res_files}


def fetch_zenodo(d, root, limiter):
    f = d["fetch"]
    client = Client("https://zenodo.org", limiter=limiter)
    st, j = client.get_json(f"/api/records/{f['record']}")
    if st != 200:
        raise RuntimeError(f"zenodo record status {st}")
    staging, files_dir = os.path.join(root, ".staging"), os.path.join(root, "files")
    os.makedirs(staging, exist_ok=True)
    res_files = []
    for fo in j.get("files", []):
        url = (fo.get("links") or {}).get("self") or f"https://zenodo.org/records/{f['record']}/files/{fo['key']}"
        tmp = os.path.join(staging, "dl.tmp")
        sha, size = download(url, tmp, limiter)
        want = (fo.get("checksum") or "").split(":", 1)
        if want[0] == "md5":
            h = hashlib.md5()
            with open(tmp, "rb") as fh:
                for b in iter(lambda: fh.read(1 << 20), b""):
                    h.update(b)
            if h.hexdigest() != want[1]:
                raise RuntimeError(f"md5 mismatch for {fo['key']}")
        handle_binary_download(tmp, fo["key"], files_dir, f, res_files, sha, size)
        os.remove(tmp)
        log(f"  {d['id']}: zenodo {fo['key']} {size / 1e6:.1f} MB")
    shutil.rmtree(staging, ignore_errors=True)
    return {"record": f["record"], "record_updated": j.get("updated"), "files": res_files}


FETCHERS = {"git": fetch_git, "git-sparse": fetch_git_sparse, "zenodo": fetch_zenodo}


# ------------------------------------------------------------------ permissions

def make_writable(root):
    if not os.path.isdir(root):
        return
    for dp, dns, fns in os.walk(root, followlinks=False):
        os.chmod(dp, 0o755)
    for dp, dns, fns in os.walk(root, followlinks=False):
        for fn in fns:
            p = os.path.join(dp, fn)
            if not os.path.islink(p):
                os.chmod(p, 0o644)


def make_readonly(root):
    """dirs 0555, files 0444, no exec bits, symlinks removed (none are ever written)."""
    bad = 0
    for dp, dns, fns in os.walk(root, topdown=False, followlinks=False):
        for fn in fns:
            p = os.path.join(dp, fn)
            if os.path.islink(p):
                os.remove(p)
                bad += 1
                continue
            os.chmod(p, 0o444)
        for dn in dns:
            p = os.path.join(dp, dn)
            if os.path.islink(p):
                os.remove(p)
                bad += 1
        os.chmod(dp, 0o555)
    return bad


def check_readonly(root):
    out = {"dirs_not_0555": 0, "files_not_0444": 0, "exec_bits": 0, "symlinks": 0}
    for dp, dns, fns in os.walk(root, followlinks=False):
        if stat.S_IMODE(os.lstat(dp).st_mode) != 0o555:
            out["dirs_not_0555"] += 1
        for fn in fns:
            m = os.lstat(os.path.join(dp, fn)).st_mode
            if stat.S_ISLNK(m):
                out["symlinks"] += 1
            elif stat.S_IMODE(m) != 0o444:
                out["files_not_0444"] += 1
            if not stat.S_ISLNK(m) and m & 0o111:
                out["exec_bits"] += 1
    return out


# ------------------------------------------------------------------ collect

def collect(only=None, min_interval=1.0, con=None, refetch=False):
    from . import itemize
    con = con or registry.connect()
    limiter = RateLimiter(min_interval, 0.3)
    results = {}
    for d in load_catalog():
        if only and d["id"] not in only:
            continue
        root = ds_root(d)
        fetch_p = os.path.join(root, "FETCH.json")
        sid = f"dataset:{d['id']}"
        run = registry.start_run(con, "dataset", sid, json.dumps({"id": d["id"]}))
        try:
            make_writable(root)
            if refetch or not os.path.exists(fetch_p):
                if os.path.exists(root):
                    shutil.rmtree(root)  # only our own earlier partial fetch of this dataset
                os.makedirs(root)
                log(f"{d['id']} {d['name']}: fetching ({d['fetch']['method']})")
                info = FETCHERS[d["fetch"]["method"]](d, root, limiter)
                info.update(id=d["id"], name=d["name"], urls=d["urls"], fetched_utc=paths.now(),
                            license=d["license"], use_policy=d["use_policy"])
                with open(fetch_p, "w", encoding="utf-8") as fh:
                    json.dump(info, fh, ensure_ascii=False, indent=0)
            info = json.load(open(fetch_p, encoding="utf-8"))
            registry.upsert_source(con, sid, kind="dataset", url=d["urls"][0], tier="M", license=d["license"],
                                   use_policy=d["use_policy"], fetched_utc=info.get("fetched_utc"),
                                   store_path=paths.rel(root),
                                   notes={"name": d["name"], "urls": d["urls"], "commit": info.get("commit"),
                                          "record": info.get("record"), "items_rule": d.get("items"),
                                          "use_policy_note": d.get("use_policy_note")})
            stats = itemize.run(d, root, info, con)
            results[d["id"]] = stats
            registry.end_run(con, run, "done", n_ok=stats.get("items", 0), notes=stats)
            log(f"{d['id']}: {stats}")
        except Exception as e:
            registry.end_run(con, run, f"failed: {e.__class__.__name__}: {str(e)[:200]}")
            results[d["id"]] = {"error": f"{e.__class__.__name__}: {str(e)[:300]}"}
            log(f"{d['id']}: FAILED {e!r}")
        finally:
            if d.get("quarantine") and os.path.isdir(root):
                make_readonly(root)
    registry.recompute_dups(con)
    return results


if __name__ == "__main__":
    sys.exit("use: python3 -m skilldata collect datasets")
