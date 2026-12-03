"""Safe extraction of untrusted archives (zip, tar). Text files only.

Rules: no symlinks/hardlinks/devices, no absolute paths, no '..', no backslashes or
drive letters, size and count limits, binaries recorded (path, size, sha256, kind)
and never written, written files are 0644 (never an exec bit), opened with
O_EXCL|O_NOFOLLOW and checked to stay inside dest. Nothing is executed.
"""
import hashlib
import io
import os
import re
import stat
import tarfile
import zipfile

from .uid import classify

MAX_FILE = 2 * 1024 * 1024          # text file cap; larger members are hashed, not saved
MAX_TOTAL = 512 * 1024 * 1024       # uncompressed bytes read per archive
MAX_COUNT = 50_000                  # members per archive
FILE_MODE = 0o644
DIR_MODE = 0o755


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


def _norm(name, strip_prefix):
    while name.startswith("./"):
        name = name[2:]
    if strip_prefix and name.startswith(strip_prefix):
        name = name[len(strip_prefix):]
    return name


def new_result():
    return {"text_files": [], "binary_files": [], "skipped": [], "sha_mismatch": 0, "total_bytes": 0,
            "encrypted": 0}


def write_text(dest_dir, name, data, res, mode=FILE_MODE):
    """Write one text member under dest_dir. Returns True if written."""
    real_dest = os.path.realpath(dest_dir)
    out = os.path.join(dest_dir, *name.split("/"))
    try:
        os.makedirs(os.path.dirname(out), mode=DIR_MODE, exist_ok=True)
    except OSError as e:
        res["skipped"].append({"path": name, "reason": f"mkdir failed: {e.__class__.__name__}"})
        return False
    rp = os.path.realpath(os.path.dirname(out))
    if not (rp == real_dest or rp.startswith(real_dest + os.sep)):
        res["skipped"].append({"path": name, "reason": "escapes dest"})
        return False
    try:
        fd = os.open(out, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, mode)
    except OSError as e:
        res["skipped"].append({"path": name, "reason": f"open failed: {e.__class__.__name__}"})
        return False
    with os.fdopen(fd, "wb") as f:
        f.write(data)
    os.chmod(out, mode, follow_symlinks=False)
    return True


def _take(name, data, dest_dir, res, expected, write):
    sha = hashlib.sha256(data).hexdigest()
    res["total_bytes"] += len(data)
    if expected and expected.get(name) and expected[name] != sha:
        res["sha_mismatch"] += 1
    kind, why = classify(data)
    if kind == "binary":
        res["binary_files"].append({"path": name, "size": len(data), "sha256": sha, "kind": why})
        return
    if write and dest_dir is not None:
        if write_text(dest_dir, name, data, res):
            res["text_files"].append({"path": name, "size": len(data), "sha256": sha})
    else:
        res["text_files"].append({"path": name, "size": len(data), "sha256": sha})


def _hash_stream(fh):
    h = hashlib.sha256()
    n = 0
    while True:
        b = fh.read(1 << 20)
        if not b:
            break
        h.update(b)
        n += len(b)
    return h.hexdigest(), n


def extract_zip(src, dest_dir, expected=None, pwd=None, strip_prefix="", max_file=MAX_FILE,
                max_total=MAX_TOTAL, max_count=MAX_COUNT, write=True, member_filter=None):
    """src: bytes or a path. Returns the result dict (see new_result)."""
    res = new_result()
    zf = zipfile.ZipFile(io.BytesIO(src) if isinstance(src, (bytes, bytearray)) else src)
    infos = zf.infolist()
    if len(infos) > max_count:
        res["skipped"].append({"path": "*", "reason": f"member count {len(infos)} > {max_count}"})
        return res
    parents = set()
    for zi in infos:
        parts = zi.filename.rstrip("/").split("/")
        for i in range(1, len(parts)):
            parents.add("/".join(parts[:i]))
    read_total = 0
    for zi in infos:
        raw = zi.filename
        if zi.is_dir() or ((zi.external_attr >> 16) & 0o170000) == 0o040000:
            continue
        if raw.rstrip("/") in parents:  # directory entry stored without a trailing slash
            if zi.file_size != 0:
                res["skipped"].append({"path": raw[:300], "reason": "file/dir name conflict"})
            continue
        name = _norm(raw, strip_prefix)
        if member_filter is not None and not member_filter(name):
            continue
        why = bad_path(name)
        if why:
            res["skipped"].append({"path": raw[:300], "reason": why})
            continue
        ftype = stat.S_IFMT((zi.external_attr >> 16) & 0xFFFF)
        if ftype not in (0, stat.S_IFREG):
            res["skipped"].append({"path": name, "reason": f"non-regular mode {oct(ftype)}"})
            continue
        if read_total + zi.file_size > max_total:
            res["skipped"].append({"path": name, "reason": "archive read budget exceeded"})
            continue
        encrypted = bool(zi.flag_bits & 0x1)
        try:
            with zf.open(zi, pwd=pwd if encrypted else None) as fh:
                if zi.file_size > max_file:
                    sha, n = _hash_stream(fh)
                    read_total += n
                    res["total_bytes"] += n
                    res["binary_files"].append({"path": name, "size": n, "sha256": sha, "kind": "too-large"})
                    continue
                data = fh.read(max_file + 1)
        except (RuntimeError, NotImplementedError, zipfile.BadZipFile, OSError, EOFError) as e:
            if encrypted:
                res["encrypted"] += 1
            res["skipped"].append({"path": name, "reason": f"read failed: {e.__class__.__name__}"})
            continue
        read_total += len(data)
        if len(data) > max_file:
            res["skipped"].append({"path": name, "reason": "actual size > cap"})
            continue
        _take(name, data, dest_dir, res, expected, write)
    return res


def extract_tar(path_or_bytes, dest_dir, strip_prefix="", max_file=MAX_FILE, max_total=MAX_TOTAL,
                max_count=MAX_COUNT, write=True, member_filter=None):
    res = new_result()
    if isinstance(path_or_bytes, (bytes, bytearray)):
        tf = tarfile.open(fileobj=io.BytesIO(path_or_bytes), mode="r:*")
    else:
        tf = tarfile.open(path_or_bytes, mode="r:*")
    read_total, count = 0, 0
    with tf:
        for ti in tf:
            count += 1
            if count > max_count:
                res["skipped"].append({"path": "*", "reason": f"member count > {max_count}"})
                break
            if ti.isdir():
                continue
            name = _norm(ti.name, strip_prefix)
            if member_filter is not None and not member_filter(name):
                continue
            if not ti.isreg():
                res["skipped"].append({"path": name[:300], "reason": "non-regular member"})
                continue
            why = bad_path(name)
            if why:
                res["skipped"].append({"path": name[:300], "reason": why})
                continue
            if read_total + ti.size > max_total:
                res["skipped"].append({"path": name, "reason": "archive read budget exceeded"})
                continue
            fh = tf.extractfile(ti)
            if fh is None:
                continue
            if ti.size > max_file:
                sha, n = _hash_stream(fh)
                read_total += n
                res["total_bytes"] += n
                res["binary_files"].append({"path": name, "size": n, "sha256": sha, "kind": "too-large"})
                continue
            data = fh.read(max_file + 1)
            read_total += len(data)
            _take(name, data, dest_dir, res, None, write)
    return res
