"""Select skills and download latest-version content safely. Resumable.

usage: python3 -I fetch_content.py <data_dir> select   # writes meta/selection.json once
       python3 -I fetch_content.py <data_dir> fetch    # downloads, appends meta/done.jsonl

Downloaded bytes are hostile data: never executed, never imported. Text files are written
0644 with O_EXCL|O_NOFOLLOW; binaries are recorded (path,size,sha256) and not saved.
"""
import datetime as dt
import hashlib
import io
import json
import os
import random
import re
import shutil
import stat
import sys
import zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chttp  # noqa: E402

MAX_FILE = 2 * 1024 * 1024
MAX_ZIP = 64 * 1024 * 1024
DAY_MS = 86_400_000
BIN_MAGIC = [
    (b"\x7fELF", "elf"), (b"MZ", "pe"), (b"\xcf\xfa\xed\xfe", "macho"), (b"\xce\xfa\xed\xfe", "macho"),
    (b"\xfe\xed\xfa\xcf", "macho"), (b"\xfe\xed\xfa\xce", "macho"), (b"\xca\xfe\xba\xbe", "macho-fat"),
    (b"PK\x03\x04", "zip"), (b"PK\x05\x06", "zip"), (b"7z\xbc\xaf\x27\x1c", "7z"), (b"Rar!", "rar"),
    (b"\x1f\x8b", "gzip"), (b"BZh", "bzip2"), (b"\xfd7zXZ\x00", "xz"), (b"\x00asm", "wasm"),
    (b"dex\n", "dex"), (b"\x28\xb5\x2f\xfd", "zstd"),
]


def now():
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def safe_name(s, maxlen=100):
    s = re.sub(r"[^A-Za-z0-9._-]", "_", str(s or "_"))[:maxlen]
    return "_" if s in ("", ".", "..") else s


def load_listing(meta):
    rows = {}
    with open(os.path.join(meta, "skills.jsonl"), encoding="utf-8") as f:
        for line in f:
            it = json.loads(line)
            rows[(it.get("ownerHandle"), it.get("slug"))] = it
    return rows


def load_nonsusp(meta):
    p = os.path.join(meta, "nonsuspicious_keys.jsonl")
    keys = set()
    with open(p, encoding="utf-8") as f:
        for line in f:
            it = json.loads(line)
            keys.add((it.get("ownerHandle"), it.get("slug")))
    return keys


def cmd_select(data_dir):
    meta = os.path.join(data_dir, "meta")
    sel_p = os.path.join(meta, "selection.json")
    if os.path.exists(sel_p):
        print("selection exists; not overwriting")
        return
    rows = load_listing(meta)
    st = json.load(open(os.path.join(meta, "list_state_all.json")))
    ref_ms = int(dt.datetime.fromisoformat(st["started"]).timestamp() * 1000)
    cutoff = ref_ms - 60 * DAY_MS
    new, old = [], []
    for k, it in rows.items():
        c = it.get("createdAt")
        if c is None and it.get("latestVersion"):
            c = it["latestVersion"].get("createdAt")
        (new if (c or 0) >= cutoff else old).append((c or 0, k))
    new.sort(reverse=True)
    old_keys = sorted(k for _, k in old)
    capped = len(new) + 1000 > 5000
    new_sel = new[:4000] if capped else new
    sample = random.Random(0).sample(old_keys, min(1000, len(old_keys)))
    sel = {
        "made_at": now(), "ref_ms": ref_ms, "cutoff_ms": cutoff,
        "n_new_total": len(new), "n_old_total": len(old), "capped_new_to_4000": capped,
        "new": [list(k) for _, k in new_sel], "old_sample_seed0": [list(k) for k in sample],
    }
    json.dump(sel, open(sel_p, "w"))
    print(json.dumps({k: v for k, v in sel.items() if k not in ("new", "old_sample_seed0")}))


def classify(data):
    for m, name in BIN_MAGIC:
        if data.startswith(m):
            return "binary", name
    if b"\x00" in data:
        return "binary", "nul-bytes"
    try:
        data.decode("utf-8")
    except UnicodeDecodeError:
        return "binary", "not-utf8"
    return "text", None


def bad_path(name):
    if not name or name.startswith("/") or name.startswith("\\") or "\\" in name:
        return "abs-or-backslash"
    if re.match(r"^[A-Za-z]:", name):
        return "drive"
    parts = name.split("/")
    if any(p == ".." for p in parts):
        return "dotdot"
    if any(ord(ch) < 32 for ch in name):
        return "control-char"
    if len(name.encode()) > 400:
        return "too-long"
    return None


def extract(zbytes, dest_dir, expected):
    """Return dict of results. Writes only regular text files 0644 under dest_dir."""
    res = {"text_files": [], "binary_files": [], "skipped": [], "sha_mismatch": 0, "skill_md_sha256": None,
           "total_bytes": 0}
    zf = zipfile.ZipFile(io.BytesIO(zbytes))
    real_dest = os.path.realpath(dest_dir)
    parents = set()
    for zi in zf.infolist():
        parts = zi.filename.rstrip("/").split("/")
        for i in range(1, len(parts)):
            parents.add("/".join(parts[:i]))
    for zi in zf.infolist():
        name = zi.filename
        if zi.is_dir() or ((zi.external_attr >> 16) & 0o170000) == 0o040000:
            continue  # directory entry; dirs are created for their children
        if name.rstrip("/") in parents:  # directory entry stored without trailing slash
            if zi.file_size != 0:
                res["skipped"].append({"path": name, "reason": "file/dir name conflict"})
            continue
        mode = (zi.external_attr >> 16) & 0xFFFF
        ftype = stat.S_IFMT(mode)
        why = bad_path(name)
        if why:
            res["skipped"].append({"path": name[:300], "reason": why})
            continue
        if ftype not in (0, stat.S_IFREG):
            res["skipped"].append({"path": name, "reason": f"non-regular mode {oct(mode)}"})
            continue
        if zi.file_size > MAX_FILE:
            res["skipped"].append({"path": name, "reason": f"size {zi.file_size} > 2MB"})
            res["total_bytes"] += zi.file_size
            continue
        with zf.open(zi) as fh:
            data = fh.read(MAX_FILE + 1)
        if len(data) > MAX_FILE:
            res["skipped"].append({"path": name, "reason": "actual size > 2MB"})
            continue
        sha = hashlib.sha256(data).hexdigest()
        res["total_bytes"] += len(data)
        if name in expected and expected[name] and expected[name] != sha:
            res["sha_mismatch"] += 1
        if name.lower() == "skill.md" and (res["skill_md_sha256"] is None or name == "SKILL.md"):
            res["skill_md_sha256"] = sha
        kind, why = classify(data)
        if kind == "binary":
            res["binary_files"].append({"path": name, "size": len(data), "sha256": sha, "kind": why})
            continue
        out = os.path.join(dest_dir, *name.split("/"))
        real_parent = os.path.realpath(os.path.dirname(out))
        if not (real_parent == real_dest or real_parent.startswith(real_dest + os.sep)):
            res["skipped"].append({"path": name, "reason": "escapes dest"})
            continue
        try:
            os.makedirs(os.path.dirname(out), mode=0o755, exist_ok=True)
        except OSError as e:
            res["skipped"].append({"path": name, "reason": f"mkdir failed: {e.__class__.__name__}"})
            continue
        rp = os.path.realpath(os.path.dirname(out))
        if not (rp == real_dest or rp.startswith(real_dest + os.sep)):
            res["skipped"].append({"path": name, "reason": "escapes dest after mkdir"})
            continue
        try:
            fd = os.open(out, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o644)
        except OSError as e:
            res["skipped"].append({"path": name, "reason": f"open failed: {e.__class__.__name__}"})
            continue
        with os.fdopen(fd, "wb") as f:
            f.write(data)
        os.chmod(out, 0o644, follow_symlinks=False)
        res["text_files"].append({"path": name, "size": len(data), "sha256": sha})
    return res


def cmd_fetch(data_dir, limit=None):
    meta = os.path.join(data_dir, "meta")
    sel = json.load(open(os.path.join(meta, "selection.json")))
    rows = load_listing(meta)
    nonsusp = load_nonsusp(meta)
    done_p = os.path.join(meta, "done.jsonl")
    done = set()
    if os.path.exists(done_p):
        for line in open(done_p, encoding="utf-8"):
            r = json.loads(line)
            done.add((r["ownerHandle"], r["slug"]))
    vdir = os.path.join(meta, "versions")
    ddir = os.path.join(meta, "details")
    os.makedirs(vdir, exist_ok=True)
    os.makedirs(ddir, exist_ok=True)
    skills_root = os.path.join(data_dir, "skills")
    todo = [("new", tuple(k)) for k in sel["new"]] + [("old_sample", tuple(k)) for k in sel["old_sample_seed0"]]
    n = 0
    for group, key in todo:
        if key in done:
            continue
        if limit is not None and n >= limit:
            break
        n += 1
        owner, slug = key
        it = rows.get(key, {})
        lv = it.get("latestVersion") or {}
        version = lv.get("version")
        tag = f"{safe_name(owner)}__{safe_name(slug)}"
        rec = {"ownerHandle": owner, "slug": slug, "group": group, "version": version,
               "listed_suspicious": key not in nonsusp, "fetched_at": now()}
        expected = {}
        if version:
            st, j = chttp.get_json(f"/api/v1/skills/{slug}/versions/{version}", {"ownerHandle": owner})
            rec["version_status"] = st
            if st == 200:
                json.dump(j, open(os.path.join(vdir, tag + ".json"), "w"), ensure_ascii=False)
                v = j.get("version") or {}
                for fobj in v.get("files") or []:
                    expected[fobj.get("path")] = fobj.get("sha256")
                sec = v.get("security") or {}
                llm = (sec.get("scanners") or {}).get("llm") or {}
                sp = (sec.get("scanners") or {}).get("skillspector") or {}
                rec["security"] = {"status": sec.get("status"), "hasWarnings": sec.get("hasWarnings"),
                                   "llm_verdict": llm.get("verdict"), "llm_confidence": llm.get("confidence"),
                                   "skillspector": sp.get("normalizedStatus")}
                rec["listed_files"] = len(v.get("files") or [])
        # skill detail (carries the moderation block) when listed suspicious or the version scan is not clean
        if rec["listed_suspicious"] or (rec.get("security") or {}).get("status") != "clean":
            st, j = chttp.get_json(f"/api/v1/skills/{slug}", {"ownerHandle": owner})
            rec["detail_status"] = st
            if st == 200:
                json.dump(j, open(os.path.join(ddir, tag + ".json"), "w"), ensure_ascii=False)
                m = j.get("moderation") or {}
                rec["moderation"] = {k: m.get(k) for k in
                                     ("isSuspicious", "isMalwareBlocked", "verdict", "reasonCodes", "summary")}
        params = {"slug": slug, "ownerHandle": owner}
        if version:
            params["version"] = version
        st, h, body = chttp.get("/api/v1/download", params, max_bytes=MAX_ZIP)
        rec["download_status"] = st
        ctype = h.get("content-type", "")
        if st == 200 and "zip" in ctype:
            if len(body) > MAX_ZIP:
                rec.update(downloaded="n", reason="zip > 64MB")
            else:
                dest = os.path.join(skills_root, tag, safe_name(version or "noversion"))
                if os.path.exists(dest):
                    shutil.rmtree(dest)  # partial from an interrupted run
                os.makedirs(dest, mode=0o755)
                try:
                    r = extract(body, dest, expected)
                    rec.update(downloaded="y", reason="", zip_bytes=len(body),
                               text_files=len(r["text_files"]), binary_files=len(r["binary_files"]),
                               skipped_files=len(r["skipped"]), total_bytes=r["total_bytes"],
                               sha_mismatch=r["sha_mismatch"], skill_md_sha256=r["skill_md_sha256"],
                               binaries=r["binary_files"], skipped=r["skipped"])
                except zipfile.BadZipFile as e:
                    rec.update(downloaded="n", reason=f"bad zip: {e}")
                except Exception as e:  # never let one hostile archive stop the crawl
                    shutil.rmtree(dest, ignore_errors=True)
                    rec.update(downloaded="n", reason=f"extract error: {e.__class__.__name__}")
        elif st == 200:
            # GitHub handoff JSON (not followed) or unexpected type
            txt = body[:4000].decode("utf-8", "replace")
            try:
                hj = json.loads(txt)
                rec.update(downloaded="n", reason="github_handoff" if hj.get("sourceRef") == "public-github"
                           else "non-zip 200", handoff={k: hj.get(k) for k in ("sourceRef", "repo", "commit", "path")})
            except Exception:
                rec.update(downloaded="n", reason=f"non-zip 200 ({ctype})")
        else:
            rec.update(downloaded="n", reason=f"http {st}: {body[:200].decode('utf-8', 'replace')}")
        with open(done_p, "a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        done.add(key)
        if len(done) % 100 == 0:
            print(f"{now()} done={len(done)}/{len(todo)} req={chttp.STATS}", flush=True)
    print(f"{now()} finished pass: done={len(done)}/{len(todo)} req={chttp.STATS}", flush=True)


if __name__ == "__main__":
    d, cmd = sys.argv[1], sys.argv[2]
    if cmd == "select":
        cmd_select(d)
    elif cmd == "fetch":
        cmd_fetch(d, int(sys.argv[3]) if len(sys.argv) > 3 else None)
