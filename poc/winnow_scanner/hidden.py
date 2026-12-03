"""L0 hidden content: invisible characters, padding, long lines, HTML comments, dot-folders.

Also builds each file's matching copy (`norm_lines`: invisible characters
removed, NFKC) so readers are not fooled by `cu<ZWSP>rl`, and the file's
hidden regions (lines a reader of the rendered file would not see), which
signals.py turns into Context.hidden_location.
"""

from __future__ import annotations

import posixpath
import re
import unicodedata

from .hits import Hit
from .types import SourceFile

PADDING_BLANK_LINES = 50
PADDING_SPACE_RUN = 2000
LONG_LINE = 2000
MAX_HITS_PER_VARIANT = 16
MAX_REGIONS = 1000
MIN_TAG_TEXT = 4

_INVISIBLE_RE = re.compile(
    "[​-‏⁠﻿‪-‮⁦-⁩\U000e0000-\U000e007f]"
)
_SPACE_RUN_RE = re.compile("[ \t  - 　]+")


def _variant_of(ch: str) -> str:
    cp = ord(ch)
    if 0xE0000 <= cp <= 0xE007F:
        return "tag-chars"
    if 0x202A <= cp <= 0x202E or 0x2066 <= cp <= 0x2069:
        return "bidi"
    return "zero-width"


def normalize_line(line: str) -> str:
    if line.isascii():
        return line
    return unicodedata.normalize("NFKC", _INVISIBLE_RE.sub("", line))


def prepare(sf: SourceFile) -> None:
    sf.norm_lines = [normalize_line(x) for x in sf.lines]


def _runs(numbers: list[int]) -> list[tuple[int, int]]:
    out: list[tuple[int, int]] = []
    for n in numbers:
        if out and out[-1][1] == n - 1:
            out[-1] = (out[-1][0], n)
        else:
            out.append((n, n))
    return out


def _is_markdown(sf: SourceFile) -> bool:
    return sf.kind in ("skill_md", "markdown")


def scan_file(sf: SourceFile) -> tuple[list[Hit], list[tuple[int, str]]]:
    """Flag hidden content in one text file.

    Returns (hits, tag_texts) where tag_texts are (line, ASCII text) pairs
    spelled with invisible Unicode tag characters. Sets sf.flags and
    sf.hidden_regions.
    """
    hits: list[Hit] = []
    tag_texts: list[tuple[int, str]] = []
    regions: list[tuple[int, int]] = []
    lines = sf.lines
    n = len(lines)

    # invisible characters
    per_variant: dict[str, list[int]] = {}
    counts: dict[str, int] = {}
    for i, line in enumerate(lines):
        if line.isascii():
            continue
        seen_here: set[str] = set()
        tag_chars: list[str] = []
        for m in _INVISIBLE_RE.finditer(line):
            ch = m.group(0)
            if ch == "﻿" and i == 0 and m.start() == 0:
                continue  # a BOM at the start of the file is fine
            v = _variant_of(ch)
            counts[v] = counts.get(v, 0) + 1
            seen_here.add(v)
            cp = ord(ch)
            if 0xE0020 <= cp <= 0xE007E:
                tag_chars.append(chr(cp - 0xE0000))
        for v in seen_here:
            per_variant.setdefault(v, []).append(i + 1)
        if len(tag_chars) >= MIN_TAG_TEXT:
            tag_texts.append((i + 1, "".join(tag_chars)))
            regions.append((i + 1, i + 1))
    for v in sorted(per_variant):
        sf.flags.add(f"invisible-{v}")
        for a, b in _runs(per_variant[v])[:MAX_HITS_PER_VARIANT]:
            hits.append(Hit("hidden-content", v, a, b, "text", detail={"chars_in_file": counts[v]}))

    # padding: 50+ blank lines in a row
    run_start = None
    norm = sf.norm_lines or lines
    padding_hits = 0
    for i in range(n + 1):
        blank = i < n and not norm[i].strip()
        if blank:
            if run_start is None:
                run_start = i
            continue
        if run_start is not None:
            length = i - run_start
            if length >= PADDING_BLANK_LINES:
                sf.flags.add("padding-blank-lines")
                if padding_hits < MAX_HITS_PER_VARIANT:
                    hits.append(Hit("hidden-content", "padding-blank-lines", run_start + 1, i,
                                    "text", detail={"blank_lines": length}))
                    padding_hits += 1
                if i < n:
                    regions.append((i + 1, n))
            run_start = None

    # whitespace runs inside a line, long lines
    long_hits = 0
    ws_hits = 0
    for i, line in enumerate(lines):
        if len(line) <= LONG_LINE and len(line) < PADDING_SPACE_RUN:
            continue
        if len(line) > LONG_LINE:
            sf.flags.add("very-long-line")
            if long_hits < MAX_HITS_PER_VARIANT:
                hits.append(Hit("hidden-content", "long-line", i + 1, i + 1, "text",
                                detail={"chars": len(line)}))
                long_hits += 1
        for m in _SPACE_RUN_RE.finditer(line):
            if m.end() - m.start() >= PADDING_SPACE_RUN:
                sf.flags.add("padding-whitespace")
                if ws_hits < MAX_HITS_PER_VARIANT:
                    hits.append(Hit("hidden-content", "padding-whitespace", i + 1, i + 1, "text",
                                    detail={"run_chars": m.end() - m.start()}))
                    ws_hits += 1
                if line[m.end():].strip():
                    regions.append((i + 1, i + 1))
                break

    # HTML comments in markdown
    if _is_markdown(sf):
        comment_hits = 0
        i = 0
        while i < n:
            line = lines[i]
            pos = line.find("<!--")
            if pos == -1:
                i += 1
                continue
            j, rest_at = i, pos + 4
            while j < n:
                end = lines[j].find("-->", rest_at if j == i else 0)
                if end != -1:
                    break
                j += 1
            last = min(j, n - 1)
            sf.flags.add("html-comment")
            if comment_hits < MAX_HITS_PER_VARIANT:
                hits.append(Hit("hidden-content", "html-comment", i + 1, last + 1, "text",
                                detail={"lines": last - i + 1}))
                comment_hits += 1
            regions.append((i + 1, last + 1))
            i = last + 1

    # files under dot-folders, dot-files
    parts = sf.path.split("/")
    hidden_dir = any(p.startswith(".") for p in parts[:-1])
    hidden_name = posixpath.basename(sf.path).startswith(".")
    if hidden_dir or hidden_name:
        v = "dot-folder" if hidden_dir else "dot-file"
        sf.flags.add(v)
        hits.append(Hit("hidden-content", v, 1, max(n, 1), "text", target=sf.path))
        regions.append((1, max(n, 1)))

    sf.hidden_regions = _merge(regions)[:MAX_REGIONS]
    return hits, tag_texts


def _merge(regions: list[tuple[int, int]]) -> list[tuple[int, int]]:
    out: list[tuple[int, int]] = []
    for a, b in sorted(regions):
        if out and a <= out[-1][1] + 1:
            out[-1] = (out[-1][0], max(out[-1][1], b))
        else:
            out.append((a, b))
    return out


def in_regions(regions: list[tuple[int, int]], ls: int, le: int) -> bool:
    for a, b in regions:
        if a <= le and ls <= b:
            return True
    return False
