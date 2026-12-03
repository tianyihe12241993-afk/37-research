"""Collect skills from a folder or a zip into FileIn lists.

Used by the local runner and, later, the CLI. Everything is read as bytes and
handled as text or as an opaque binary (size + sha256). Nothing is executed or
imported. Symlinks are never followed. Zips are opened in memory, with limits.

Every folder holding a `SKILL.md` is one skill; a skill's files exclude the
folders of skills nested inside it. Files the CLI contract does not send by
default (secret files, `.git/`, `node_modules/`, ...) are counted as withheld
and not read.
"""

from __future__ import annotations

import fnmatch
import hashlib
import io
import os
import posixpath
import stat
import unicodedata
import zipfile
import zlib
from codecs import getincrementaldecoder
from collections.abc import Callable
from dataclasses import dataclass, field

from .errors import IntakeError
from .intake import MAX_FILES, MAX_TEXT_BYTES, MSG_TOO_MANY_FILES, MSG_TOO_MUCH_TEXT
from .types import FileIn, Skipped

ZIP_MAX_COMPRESSED = 5 * 1024 * 1024
ZIP_MAX_UNCOMPRESSED = 20 * 1024 * 1024
ZIP_MAX_ENTRIES = 500
ZIP_MAX_RATIO = 100  # uncompressed / compressed, checked on entries of at least ...
ZIP_RATIO_MIN_SIZE = 1024 * 1024  # ... 1 MiB, so small repetitive text files pass

READ_CHUNK = 1024 * 1024
_BOM = b"\xef\xbb\xbf"

# API contract v0.2 section 4, "Not sent by default".
WITHHELD_DIRS = frozenset(
    {".git", ".ssh", ".aws", ".gnupg", "node_modules", ".venv", "venv", "__pycache__"}
)
_WITHHELD_NAMES = frozenset({".env", ".npmrc", ".pypirc", ".netrc", ".git-credentials"})
_ENV_SENT = frozenset({".env.example", ".env.sample", ".env.template"})
_WITHHELD_SUFFIXES = (".pem", ".key", ".p12", ".pfx", ".kdbx")
_WITHHELD_PREFIXES = ("id_rsa", "id_ed25519")

MSG_ZIP_TOO_BIG = "Zip archive is larger than 5 MB."
MSG_ZIP_TOO_MANY = "Zip archive has more than 500 entries."
MSG_ZIP_EXPANDS = "Zip archive expands to more than 20 MB."
MSG_ZIP_RATIO = "A zip entry has a suspicious compression ratio."
MSG_ZIP_INVALID = "Not a valid zip archive."
MSG_ZIP_DAMAGED = "Zip archive is damaged."
MSG_ZIP_DUPLICATE = "Zip archive has duplicate entries."


def is_withheld_name(name: str) -> bool:
    """True for file names the CLI contract withholds by default."""
    if name in _ENV_SENT:
        return False  # sent (masked by the CLI once masking exists; M0 sends as is)
    if name in _WITHHELD_NAMES or name.startswith(".env."):
        return True
    low = name.lower()
    if low.endswith(_WITHHELD_SUFFIXES) or name.startswith(_WITHHELD_PREFIXES):
        return True
    return fnmatch.fnmatchcase(name, "credentials*.json")


def decode_text(data: bytes) -> str | None:
    """Valid UTF-8 without NUL bytes (a leading BOM is dropped) -> str; else None."""
    if data.startswith(_BOM):
        data = data[len(_BOM):]
    if b"\x00" in data:
        return None
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError:
        return None


@dataclass
class SkillInput:
    rel_dir: str  # "" for a skill at the root of PATH
    files: list[FileIn] = field(default_factory=list)
    skipped: list[Skipped] = field(default_factory=list)
    withheld: int = 0


@dataclass
class SkillRef:
    rel_dir: str
    load: Callable[[], SkillInput]


class _Budget:
    """Same count and text limits as intake, checked while reading to bound memory."""

    def __init__(self) -> None:
        self.files = 0
        self.text_bytes = 0

    def add_file(self) -> None:
        self.files += 1
        if self.files > MAX_FILES:
            raise IntakeError("too_large", MSG_TOO_MANY_FILES)

    def add_text(self, n: int) -> None:
        self.text_bytes += n
        if self.text_bytes > MAX_TEXT_BYTES:
            raise IntakeError("too_large", MSG_TOO_MUCH_TEXT)


def _entry_from_bytes(path: str, data: bytes, budget: _Budget) -> FileIn:
    budget.add_file()
    text = decode_text(data)
    if text is None:
        return FileIn(path=path, binary=True, size=len(data), sha256=hashlib.sha256(data).hexdigest())
    budget.add_text(len(text.encode("utf-8")))
    return FileIn(path=path, content=text)


def _join(a: str, b: str) -> str:
    return f"{a}/{b}" if a else b


def _name_ok(name: str) -> bool:
    try:
        name.encode("utf-8")
        return True
    except UnicodeEncodeError:
        return False


# ---------------------------------------------------------------- folders

def _scandir_sorted(path: str) -> list[os.DirEntry]:
    try:
        with os.scandir(path) as it:
            return sorted(it, key=lambda e: e.name)
    except OSError:
        return []


def find_skill_dirs(root: str) -> list[str]:
    """Relative dirs (POSIX, "" = root) under `root` that hold a regular SKILL.md file."""
    found: list[str] = []
    stack = [""]
    while stack:
        rel = stack.pop()
        for e in _scandir_sorted(os.path.join(root, rel) if rel else root):
            if e.is_symlink():
                continue
            if e.is_dir(follow_symlinks=False):
                if e.name not in WITHHELD_DIRS:
                    stack.append(_join(rel, e.name))
            elif e.name == "SKILL.md" and e.is_file(follow_symlinks=False):
                found.append(rel)
    return sorted(found)


def _count_files(path: str) -> int:
    n = 0
    stack = [path]
    while stack:
        for e in _scandir_sorted(stack.pop()):
            if e.is_dir(follow_symlinks=False):
                stack.append(e.path)
            else:
                n += 1
    return n


def _read_regular_file(path: str, rel: str, budget: _Budget) -> FileIn | None:
    """Read one file without following symlinks. None if it is not a regular file."""
    flags = os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_NONBLOCK", 0)
    flags |= getattr(os, "O_CLOEXEC", 0)
    fd = os.open(path, flags)
    try:
        if not stat.S_ISREG(os.fstat(fd).st_mode):
            return None
        h = hashlib.sha256()
        decoder = getincrementaldecoder("utf-8")()
        kept: bytearray | None = bytearray()
        size = 0
        is_text = True
        while True:
            chunk = os.read(fd, READ_CHUNK)
            if not chunk:
                break
            h.update(chunk)
            size += len(chunk)
            if is_text:
                if b"\x00" in chunk:
                    is_text = False
                else:
                    try:
                        decoder.decode(chunk)
                    except UnicodeDecodeError:
                        is_text = False
            if kept is not None:
                kept += chunk
                if len(kept) > MAX_TEXT_BYTES + len(_BOM):
                    kept = None  # too big to be sent as text; keep hashing only
        if is_text:
            try:
                decoder.decode(b"", final=True)
            except UnicodeDecodeError:
                is_text = False
    finally:
        os.close(fd)
    if not is_text:
        budget.add_file()
        return FileIn(path=rel, binary=True, size=size, sha256=h.hexdigest())
    if kept is None:
        raise IntakeError("too_large", MSG_TOO_MUCH_TEXT)
    return _entry_from_bytes(rel, bytes(kept), budget)


def collect_folder_skill(root: str, rel_dir: str, skill_dirs: set[str]) -> SkillInput:
    """Read one skill folder. Raises IntakeError(too_large) early on count/size limits."""
    out = SkillInput(rel_dir=rel_dir)
    budget = _Budget()
    base = os.path.join(root, rel_dir) if rel_dir else root
    stack = [""]
    while stack:
        sub = stack.pop()
        for e in _scandir_sorted(os.path.join(base, sub) if sub else base):
            rel = _join(sub, e.name)
            if not _name_ok(e.name):
                out.skipped.append(Skipped(path=rel, reason="unsupported_encoding"))
                continue
            if e.is_symlink():
                out.skipped.append(Skipped(path=rel, reason="symlink"))
                continue
            if e.is_dir(follow_symlinks=False):
                if _join(rel_dir, rel) in skill_dirs:
                    continue  # a nested skill is scanned on its own
                if e.name in WITHHELD_DIRS:
                    out.withheld += _count_files(e.path)
                    continue
                stack.append(rel)
                continue
            if not e.is_file(follow_symlinks=False):
                continue  # fifo, socket, device: never opened
            if is_withheld_name(e.name):
                out.withheld += 1
                continue
            try:
                entry = _read_regular_file(e.path, rel, budget)
            except OSError:
                out.skipped.append(Skipped(path=rel, reason="unsupported_encoding"))
                continue
            if entry is not None:
                out.files.append(entry)
    out.files.sort(key=lambda f: f.path)
    return out


# ---------------------------------------------------------------- zips

def _safe_zip_name(name: str) -> str | None:
    """Normalised relative path of a zip entry, or None if it is unsafe."""
    if not name or "\\" in name or name.startswith("/"):
        return None
    if len(name) >= 2 and name[1] == ":" and name[0].isalpha():
        return None  # drive letter
    if any(unicodedata.category(c) in ("Cc", "Cs") for c in name):
        return None
    segments = [s for s in name.split("/") if s not in ("", ".")]
    if not segments or any(s == ".." for s in segments):
        return None
    return unicodedata.normalize("NFC", "/".join(segments))


@dataclass
class ZipContents:
    entries: dict[str, bytes]
    symlinks: list[str]
    unsupported: list[str]
    unsafe_dropped: int


def open_zip_bytes(data: bytes) -> ZipContents:
    """Read a zip archive held in memory, enforcing the archive limits."""
    if len(data) > ZIP_MAX_COMPRESSED:
        raise IntakeError("too_large", MSG_ZIP_TOO_BIG)
    try:
        zf = zipfile.ZipFile(io.BytesIO(data))
    except (zipfile.BadZipFile, zipfile.LargeZipFile, ValueError, OSError, EOFError):
        raise IntakeError("bad_request", MSG_ZIP_INVALID) from None
    with zf:
        infos = zf.infolist()
        if len(infos) > ZIP_MAX_ENTRIES:
            raise IntakeError("too_large", MSG_ZIP_TOO_MANY)
        if sum(i.file_size for i in infos) > ZIP_MAX_UNCOMPRESSED:
            raise IntakeError("too_large", MSG_ZIP_EXPANDS)
        for i in infos:
            if i.file_size >= ZIP_RATIO_MIN_SIZE and i.file_size > ZIP_MAX_RATIO * max(i.compress_size, 1):
                raise IntakeError("too_large", MSG_ZIP_RATIO)
        out = ZipContents(entries={}, symlinks=[], unsupported=[], unsafe_dropped=0)
        total = 0
        for i in infos:
            if i.is_dir():
                continue
            path = _safe_zip_name(i.filename)
            if path is None:
                out.unsafe_dropped += 1
                continue
            if stat.S_ISLNK(i.external_attr >> 16):
                out.symlinks.append(path)
                continue
            if i.flag_bits & 0x1:  # encrypted
                out.unsupported.append(path)
                continue
            try:
                with zf.open(i) as fh:
                    blob = fh.read(ZIP_MAX_UNCOMPRESSED - total + 1)
            except NotImplementedError:  # compression method not available
                out.unsupported.append(path)
                continue
            except (zipfile.BadZipFile, zlib.error, EOFError, OSError, RuntimeError, ValueError):
                raise IntakeError("bad_request", MSG_ZIP_DAMAGED) from None
            total += len(blob)
            if total > ZIP_MAX_UNCOMPRESSED:
                raise IntakeError("too_large", MSG_ZIP_EXPANDS)
            if path in out.entries:
                raise IntakeError("bad_request", MSG_ZIP_DUPLICATE)
            out.entries[path] = blob
    return out


def open_zip(path: str) -> ZipContents:
    if os.path.getsize(path) > ZIP_MAX_COMPRESSED:
        raise IntakeError("too_large", MSG_ZIP_TOO_BIG)
    with open(path, "rb") as fh:
        data = fh.read(ZIP_MAX_COMPRESSED + 1)
    return open_zip_bytes(data)


def _under_withheld_dir(rel: str) -> bool:
    return any(s in WITHHELD_DIRS for s in rel.split("/")[:-1])


def zip_skill_refs(z: ZipContents) -> list[SkillRef]:
    skill_dirs = sorted({
        posixpath.dirname(p) for p in z.entries
        if posixpath.basename(p) == "SKILL.md" and not _under_withheld_dir(p)
    })
    dir_set = set(skill_dirs)

    def owner(p: str) -> str | None:
        d = posixpath.dirname(p)
        while True:
            if d in dir_set:
                return d
            if d == "":
                return None
            d = posixpath.dirname(d)

    groups: dict[str, list[tuple[str, str]]] = {d: [] for d in skill_dirs}
    for kind, paths in (("file", z.entries), ("symlink", z.symlinks), ("unsupported", z.unsupported)):
        for p in paths:
            d = owner(p)
            if d is not None:
                groups[d].append((kind, p[len(d) + 1:] if d else p))

    def loader(d: str) -> Callable[[], SkillInput]:
        def load() -> SkillInput:
            out = SkillInput(rel_dir=d)
            budget = _Budget()
            for kind, rel in sorted(groups[d], key=lambda t: t[1]):
                if _under_withheld_dir(rel) or (kind == "file" and is_withheld_name(posixpath.basename(rel))):
                    out.withheld += 1
                elif kind == "symlink":
                    out.skipped.append(Skipped(path=rel, reason="symlink"))
                elif kind == "unsupported":
                    out.skipped.append(Skipped(path=rel, reason="unsupported_encoding"))
                else:
                    out.files.append(_entry_from_bytes(rel, z.entries[_join(d, rel)], budget))
            return out
        return load

    return [SkillRef(rel_dir=d, load=loader(d)) for d in skill_dirs]


def find_skills(path: str) -> tuple[list[SkillRef], dict]:
    """SkillRefs for a folder or a .zip file, plus info such as dropped unsafe zip entries.

    Raises IntakeError for archive-level problems and FileNotFoundError /
    ValueError for a PATH that is neither a folder nor a .zip file.
    """
    if os.path.isdir(path):
        dirs = find_skill_dirs(path)
        dir_set = set(dirs)
        refs = [
            SkillRef(rel_dir=d, load=(lambda d=d: collect_folder_skill(path, d, dir_set)))
            for d in dirs
        ]
        return refs, {"unsafe_zip_entries": 0}
    if os.path.isfile(path) and path.lower().endswith(".zip"):
        z = open_zip(path)
        return zip_skill_refs(z), {"unsafe_zip_entries": z.unsafe_dropped}
    if not os.path.exists(path):
        raise FileNotFoundError(path)
    raise ValueError("PATH must be a folder or a .zip file")
