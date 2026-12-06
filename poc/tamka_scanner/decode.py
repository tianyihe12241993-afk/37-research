"""L0 decoding: base64 and hex runs, 2 levels deep, with caps per bundle.

A run is kept when it decodes cleanly to mostly printable UTF-8. Decoded text
is analysed later as a virtual file whose signals point back to the original
line with Context.encoded = True. Nothing decoded is ever executed.
"""

from __future__ import annotations

import base64
import binascii
import re
from dataclasses import dataclass, field

MAX_BLOBS = 32  # decoded blobs kept per bundle
MAX_DECODED_BYTES = 256 * 1024  # decoded text per bundle
MAX_BLOB_BYTES = 64 * 1024  # one blob (longer runs are not decoded)
MAX_ATTEMPTS = 2000  # decode attempts per bundle (time guard)
MAX_DEPTH = 2
MIN_RUN = 40

_B64_RE = re.compile(r"[A-Za-z0-9+/]{40,}={0,2}")
_HEX_RE = re.compile(r"[0-9a-fA-F]{40,}")
_HEXESC_RE = re.compile(r"(?:\\x[0-9a-fA-F]{2}){20,}")


@dataclass
class Budget:
    blobs: int = 0
    decoded_bytes: int = 0
    attempts: int = 0
    capped: bool = False

    def room(self) -> bool:
        ok = (self.blobs < MAX_BLOBS and self.decoded_bytes < MAX_DECODED_BYTES
              and self.attempts < MAX_ATTEMPTS)
        if not ok:
            self.capped = True
        return ok


@dataclass
class Found:
    line: int  # line in the scanned text
    encoding: str  # base64 / hex / hex-escape / unicode-tags
    text: str
    nested: list["Found"] = field(default_factory=list)


def _printable(text: str) -> bool:
    if len(text) < 8:
        return False
    good = sum(1 for c in text if c.isprintable() or c in "\t\n\r")
    if good < 0.95 * len(text):
        return False
    return any(c.isascii() and c.isalpha() for c in text)


def _to_text(raw: bytes) -> str | None:
    if not raw or len(raw) > MAX_BLOB_BYTES:
        return None
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        return None
    return text if _printable(text) else None


def _try_b64(run: str) -> str | None:
    core = run.rstrip("=")
    if len(core) % 4 == 1:
        return None
    padded = core + "=" * (-len(core) % 4)
    try:
        raw = base64.b64decode(padded, validate=True)
    except (binascii.Error, ValueError):
        return None
    return _to_text(raw)


def _try_hex(run: str) -> str | None:
    if len(run) % 2:
        run = run[:-1]
    try:
        raw = bytes.fromhex(run)
    except ValueError:
        return None
    return _to_text(raw)


def _try_hexesc(run: str) -> str | None:
    return _try_hex(run.replace("\\x", ""))


def find_in_lines(lines: list[str], budget: Budget, depth: int = 1) -> list[Found]:
    """Decode runs in lines; recurse into decoded text up to MAX_DEPTH."""
    out: list[Found] = []
    for i, line in enumerate(lines):
        if len(line) < MIN_RUN:
            continue
        taken: list[tuple[int, int]] = []
        for regex, enc, fn in ((_HEXESC_RE, "hex-escape", _try_hexesc),
                               (_HEX_RE, "hex", _try_hex),
                               (_B64_RE, "base64", _try_b64)):
            if enc == "hex-escape" and "\\x" not in line:
                continue
            for m in regex.finditer(line):
                a, b = m.span()
                if any(a < tb and ta < b for ta, tb in taken):
                    continue
                if b - a > 2 * MAX_BLOB_BYTES:
                    budget.capped = True
                    continue
                if not budget.room():
                    return out
                budget.attempts += 1
                text = fn(m.group(0))
                if text is None:
                    continue
                if budget.decoded_bytes + len(text) > MAX_DECODED_BYTES:
                    budget.capped = True
                    return out
                budget.blobs += 1
                budget.decoded_bytes += len(text)
                taken.append((a, b))
                found = Found(line=i + 1, encoding=enc, text=text)
                if depth < MAX_DEPTH:
                    found.nested = find_in_lines(text.split("\n"), budget, depth + 1)
                out.append(found)
    return out


def add_text_blob(line: int, encoding: str, text: str, budget: Budget) -> Found | None:
    """Register text recovered another way (Unicode tag characters) as a depth-1 blob."""
    if not budget.room() or budget.decoded_bytes + len(text) > MAX_DECODED_BYTES:
        budget.capped = True
        return None
    budget.blobs += 1
    budget.decoded_bytes += len(text)
    found = Found(line=line, encoding=encoding, text=text)
    found.nested = find_in_lines(text.split("\n"), budget, 2)
    return found
