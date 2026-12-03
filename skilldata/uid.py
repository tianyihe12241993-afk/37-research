"""skill_uid and file classification.

skill_uid = sha256 over the sorted lines "relpath\\0sha256\\n", one line per file of
the skill: text files by their content hash, unsaved binaries by their recorded hash.
relpath is POSIX, relative to the skill folder. Same content => same uid, whatever
the source.
"""
import codecs
import hashlib
import os

BIN_MAGIC = [
    (b"\x7fELF", "elf"), (b"MZ", "pe"), (b"\xcf\xfa\xed\xfe", "macho"), (b"\xce\xfa\xed\xfe", "macho"),
    (b"\xfe\xed\xfa\xcf", "macho"), (b"\xfe\xed\xfa\xce", "macho"), (b"\xca\xfe\xba\xbe", "macho-fat"),
    (b"PK\x03\x04", "zip"), (b"PK\x05\x06", "zip"), (b"7z\xbc\xaf\x27\x1c", "7z"), (b"Rar!", "rar"),
    (b"\x1f\x8b", "gzip"), (b"BZh", "bzip2"), (b"\xfd7zXZ\x00", "xz"), (b"\x00asm", "wasm"),
    (b"dex\n", "dex"), (b"\x28\xb5\x2f\xfd", "zstd"),
]
SKIP_DIRS = {".git"}


def classify(data):
    """('text', None) or ('binary', kind). Text = valid UTF-8, no NUL, no known magic."""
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


def compute_uid(entries):
    """entries: iterable of (relpath, sha256hex)."""
    lines = sorted(f"{rp}\0{sha}\n" for rp, sha in entries)
    return hashlib.sha256("".join(lines).encode("utf-8")).hexdigest()


def sha256_file(path, chunk=1 << 20):
    h = hashlib.sha256()
    n = 0
    with open(path, "rb") as f:
        while True:
            b = f.read(chunk)
            if not b:
                break
            h.update(b)
            n += len(b)
    return h.hexdigest(), n


def scan_dir(root, extra_binaries=(), skip_subdirs=()):
    """Hash every regular file under root (symlinks and .git skipped, never followed).

    extra_binaries: [{"path","sha256","size"}] for binaries recorded but not saved.
    skip_subdirs: relpaths (POSIX) of nested folders to leave out.
    Returns dict(uid, n_files (text), n_bytes, n_binary, n_symlinks, entries).
    """
    entries, n_text, n_bytes, n_bin, n_link = [], 0, 0, 0, 0
    skip = set(skip_subdirs)
    stack = [""]
    while stack:
        relp = stack.pop()
        full = os.path.join(root, relp) if relp else root
        try:
            it = sorted(os.scandir(full), key=lambda e: e.name)
        except OSError:
            continue
        for e in it:
            r = f"{relp}/{e.name}" if relp else e.name
            if e.is_symlink():
                n_link += 1
                continue
            if e.is_dir(follow_symlinks=False):
                if e.name not in SKIP_DIRS and r not in skip:
                    stack.append(r)
                continue
            if not e.is_file(follow_symlinks=False):
                continue
            sha, size, kind = hash_classify_file(e.path)
            entries.append((r, sha))
            n_bytes += size
            if kind == "text":
                n_text += 1
            else:
                n_bin += 1
    for b in extra_binaries:
        if b.get("sha256"):
            entries.append((b["path"], b["sha256"]))
            n_bin += 1
    return {"uid": compute_uid(entries), "n_files": n_text, "n_bytes": n_bytes, "n_binary": n_bin,
            "n_symlinks": n_link, "entries": entries}


def hash_classify_file(path, chunk=1 << 20):
    """One streaming pass: (sha256, size, 'text'|'binary'). Same rule as classify()."""
    h = hashlib.sha256()
    dec = codecs.getincrementaldecoder("utf-8")()
    n, kind, first = 0, "text", True
    with open(path, "rb") as f:
        while True:
            b = f.read(chunk)
            if not b:
                break
            h.update(b)
            n += len(b)
            if kind == "text":
                if first and any(b.startswith(m) for m, _ in BIN_MAGIC):
                    kind = "binary"
                elif b"\x00" in b:
                    kind = "binary"
                else:
                    try:
                        dec.decode(b)
                    except UnicodeDecodeError:
                        kind = "binary"
            first = False
    if kind == "text":
        try:
            dec.decode(b"", final=True)
        except UnicodeDecodeError:
            kind = "binary"
    return h.hexdigest(), n, kind
