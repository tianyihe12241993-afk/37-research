"""L0 intake: validate the request's file list and build a Bundle.

Rules are those of API contract v0.2 (`design/poc/API_CONTRACT.md`, POST /v1/scan).
Nothing here executes, imports or interprets skill content; it is handled as text.
Error messages are fixed sentences and never echo input text.
"""

from __future__ import annotations

import hashlib
import re
import unicodedata
from collections.abc import Iterable, Mapping

from .errors import IntakeError
from .types import Bundle, FileIn, LineCut, Skipped, SourceFile

MAX_FILES = 200
MAX_TEXT_BYTES = 2 * 1024 * 1024  # "2 MB of text in total" (UTF-8 bytes of `content`)
MAX_PATH_CHARS = 300
MAX_LINE_CHARS = 10_000

MSG_TOO_MANY_FILES = "More than 200 files were sent."
MSG_TOO_MUCH_TEXT = "Files exceed 2 MB of text in total."

_SHA256_RE = re.compile(r"[0-9a-fA-F]{64}")


def _bad(message: str) -> IntakeError:
    return IntakeError("bad_request", message)


def _is_int(value) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def normalize_path(path, where: str = "path") -> str:
    """Return the NFC form of a request path, or raise IntakeError(bad_request).

    Accepted: relative, `/` separators, at most 300 characters, no leading `/`,
    no empty, `.` or `..` segment, no backslash, no NUL or control character.
    """
    if not isinstance(path, str):
        raise _bad(f"{where}: path must be a string.")
    if path == "":
        raise _bad(f"{where}: path is empty.")
    try:
        path.encode("utf-8")
    except UnicodeEncodeError:
        raise _bad(f"{where}: path is not valid UTF-8.") from None
    path = unicodedata.normalize("NFC", path)
    if len(path) > MAX_PATH_CHARS:
        raise _bad(f"{where}: path is longer than 300 characters.")
    if "\x00" in path:
        raise _bad(f"{where}: path contains a NUL character.")
    if any(unicodedata.category(c) == "Cc" for c in path):
        raise _bad(f"{where}: path contains a control character.")
    if "\\" in path:
        raise _bad(f"{where}: path must use / separators, not backslashes.")
    if path.startswith("/"):
        raise _bad(f"{where}: path must be relative (no leading /).")
    segments = path.split("/")
    if any(s == ".." for s in segments):
        raise _bad(f"{where}: path contains a .. segment.")
    if any(s in ("", ".") for s in segments):
        raise _bad(f"{where}: path contains an empty or . segment.")
    return path


def split_lines(text: str) -> list[str]:
    """Split on \\n only (so line numbers match editors), dropping a trailing \\r per line."""
    if text == "":
        return []
    parts = text.split("\n")
    if parts[-1] == "":
        parts.pop()
    return [p[:-1] if p.endswith("\r") else p for p in parts]


def _coerce(entry, where: str) -> FileIn:
    if isinstance(entry, FileIn):
        return entry
    if isinstance(entry, Mapping):
        return FileIn(
            path=entry.get("path"),
            content=entry.get("content"),
            binary=entry.get("binary", False),
            size=entry.get("size"),
            sha256=entry.get("sha256"),
            redactions=entry.get("redactions", 0),
        )
    raise _bad(f"{where}: each file must be an object.")


def bundle_sha256(entries: Iterable[tuple[str, bytes]]) -> str:
    """SYSTEM_DESIGN 5.3: sha256 over files sorted by path of path NUL payload NUL.

    `entries` holds (path, payload) where payload is the UTF-8 content or
    b"bin:" + the binary's sha256 hex.
    """
    h = hashlib.sha256()
    for path, payload in sorted(entries, key=lambda e: e[0]):
        h.update(path.encode("utf-8"))
        h.update(b"\x00")
        h.update(payload)
        h.update(b"\x00")
    return h.hexdigest()


def validate(files, *, withheld: int = 0, skipped: Iterable[Skipped] = ()) -> Bundle:
    """Check `files` against contract v0.2 and return a Bundle (kinds set later by L1).

    `withheld` is the client's `client_withheld`; `skipped` are files the
    collector itself did not read (for example symlinks), listed in the report.
    """
    if not _is_int(withheld) or withheld < 0:
        raise _bad("client_withheld must be a whole number of at least 0.")
    if not isinstance(files, (list, tuple)):
        raise _bad("files must be a list.")
    if len(files) == 0:
        raise _bad("No files were sent.")
    if len(files) > MAX_FILES:
        raise IntakeError("too_large", MSG_TOO_MANY_FILES)

    bundle = Bundle(withheld=withheld)
    hash_entries: list[tuple[str, bytes]] = []
    total_text = 0
    seen: set[str] = set()

    for i, raw in enumerate(files):
        where = f"files[{i}]"
        f = _coerce(raw, where)
        path = normalize_path(f.path, where)
        if path in seen:
            raise _bad(f"{where}: duplicate path.")
        seen.add(path)

        if not isinstance(f.binary, bool):
            raise _bad(f"{where}: binary must be true or false.")
        redactions = f.redactions if f.redactions is not None else 0
        if not _is_int(redactions) or redactions < 0:
            raise _bad(f"{where}: redactions must be a whole number of at least 0.")

        if f.binary:
            if f.content is not None:
                raise _bad(f"{where}: a binary file must not carry content.")
            if not _is_int(f.size) or f.size < 0:
                raise _bad(f"{where}: a binary file needs size, a whole number of at least 0.")
            if not isinstance(f.sha256, str) or not _SHA256_RE.fullmatch(f.sha256):
                raise _bad(f"{where}: a binary file needs sha256 as 64 hex characters.")
            digest = f.sha256.lower()
            bundle.files[path] = SourceFile(
                path=path, kind="binary", lines=[], sha256=digest, size=f.size,
                redactions=redactions,
            )
            bundle.skipped.append(Skipped(path=path, reason="binary", sha256=digest))
            bundle.capabilities.add("contains-binaries")
            hash_entries.append((path, b"bin:" + digest.encode("ascii")))
        else:
            if not isinstance(f.content, str):
                raise _bad(f"{where}: content must be a string (or set binary to true).")
            try:
                data = f.content.encode("utf-8")
            except UnicodeEncodeError:
                raise _bad(f"{where}: content is not valid UTF-8 text.") from None
            total_text += len(data)
            if total_text > MAX_TEXT_BYTES:
                raise IntakeError("too_large", MSG_TOO_MUCH_TEXT)
            lines = split_lines(f.content)
            for n, line in enumerate(lines):
                if len(line) > MAX_LINE_CHARS:
                    bundle.cuts.append(LineCut(path=path, line=n + 1, original_length=len(line)))
                    lines[n] = line[:MAX_LINE_CHARS]
            bundle.files[path] = SourceFile(
                path=path, kind="", lines=lines, sha256=hashlib.sha256(data).hexdigest(),
                size=len(data), redactions=redactions,
            )
            hash_entries.append((path, data))
        bundle.redactions += redactions

    seen_skipped = set(bundle.files)
    for s in skipped:
        # Paths the collector could not send: keep them, minus control characters.
        p = unicodedata.normalize("NFC", s.path)
        p = "".join("�" if unicodedata.category(c) in ("Cc", "Cs") else c for c in p)
        if p in seen_skipped:
            continue
        seen_skipped.add(p)
        bundle.skipped.append(Skipped(path=p, reason=s.reason, sha256=s.sha256))

    bundle.skipped.sort(key=lambda s: (s.path, s.reason))
    bundle.cuts.sort(key=lambda c: (c.path, c.line))
    bundle.text_bytes = total_text
    bundle.bundle_sha256 = bundle_sha256(hash_entries)
    return bundle
