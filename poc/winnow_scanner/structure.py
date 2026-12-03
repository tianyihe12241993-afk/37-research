"""L1 structure: file kinds, the SKILL.md frontmatter and markdown layout.

Frontmatter is parsed with a yaml.SafeLoader subclass that refuses anchors and
aliases (alias bombs) and is capped at 64 KB. Any problem leaves name and
description as None and sets a flag on the bundle; it never raises.

Markdown is split into blocks (frontmatter, headings, paragraphs, list items,
fenced code) with real line numbers, so readers can send fenced shell to the
shell reader and look for consent only near an action (POC_DESIGN section 6 rule 2).
"""

from __future__ import annotations

import posixpath
import re
from dataclasses import dataclass, field

import yaml

from .types import Bundle

FRONTMATTER_MAX_BYTES = 64 * 1024
MAX_NAME_CHARS = 200  # report.schema.json input.skill_name maxLength
MAX_DESCRIPTION_CHARS = 2000  # report.schema.json input.skill_description maxLength

_EXT_KIND = {
    ".md": "markdown", ".markdown": "markdown", ".mdx": "markdown",
    ".py": "python", ".pyw": "python", ".pyi": "python",
    ".sh": "shell", ".bash": "shell", ".zsh": "shell", ".ksh": "shell", ".fish": "shell",
    ".ps1": "shell", ".psm1": "shell", ".bat": "shell", ".cmd": "shell",
    ".js": "js", ".mjs": "js", ".cjs": "js", ".jsx": "js",
    ".ts": "js", ".tsx": "js", ".mts": "js", ".cts": "js",
    ".yaml": "yaml", ".yml": "yaml",
    ".json": "json", ".jsonc": "json",
}


def detect_kind(path: str, first_line: str = "") -> str:
    name = posixpath.basename(path)
    if name.lower() == "skill.md":
        return "skill_md"
    ext = posixpath.splitext(name)[1].lower()
    if ext in _EXT_KIND:
        return _EXT_KIND[ext]
    if ext == "" and first_line.startswith("#!"):
        shebang = first_line[2:].lower()
        if "python" in shebang:
            return "python"
        if "node" in shebang or "deno" in shebang or "bun" in shebang:
            return "js"
        if any(s in shebang for s in ("sh", "bash", "zsh", "pwsh", "powershell")):
            return "shell"
    return "text"


class _AliasRejected(yaml.YAMLError):
    pass


class StrictSafeLoader(yaml.SafeLoader):
    """SafeLoader that refuses YAML anchors and aliases."""

    def compose_node(self, parent, index):
        event = self.peek_event()
        if isinstance(event, yaml.AliasEvent) or getattr(event, "anchor", None) is not None:
            raise _AliasRejected("anchors and aliases are not allowed")
        return super().compose_node(parent, index)


def extract_frontmatter_block(text: str) -> tuple[str | None, str | None]:
    """Return (block, flag). block is the YAML between the leading --- lines."""
    if text.startswith("﻿"):
        text = text[1:]
    first_nl = text.find("\n")
    if first_nl == -1 or text[:first_nl].rstrip() != "---":
        return None, "frontmatter-missing"
    rest = text[first_nl + 1:]
    offset = 0
    while True:
        nl = rest.find("\n", offset)
        line = rest[offset:] if nl == -1 else rest[offset:nl]
        if line.rstrip() in ("---", "..."):
            block = rest[:offset]
            if len(block.encode("utf-8")) > FRONTMATTER_MAX_BYTES:
                return None, "frontmatter-too-large"
            return block, None
        if nl == -1:
            return None, "frontmatter-unterminated"
        offset = nl + 1
        # characters <= UTF-8 bytes, so past this point the block is surely too large
        if offset > FRONTMATTER_MAX_BYTES:
            return None, "frontmatter-too-large"


def _load_frontmatter(text: str) -> tuple[dict | None, set[str]]:
    block, flag = extract_frontmatter_block(text)
    if flag:
        return None, {flag}
    try:
        # the Reader rejects non-printable characters inside its constructor
        loader = StrictSafeLoader(block)
    except Exception:
        return None, {"frontmatter-invalid"}
    try:
        data = loader.get_single_data()
    except _AliasRejected:
        return None, {"frontmatter-alias"}
    except Exception:  # YAMLError, RecursionError on deep nesting, ValueError, ...
        return None, {"frontmatter-invalid"}
    finally:
        loader.dispose()
    if not isinstance(data, dict):
        return None, {"frontmatter-invalid"}
    return data, set()


MAX_ALLOWED_TOOLS = 100


def allowed_tools_of(data: dict) -> list[str] | None:
    """`allowed-tools` (or `allowed_tools`) as a list of strings; None when absent."""
    raw = data.get("allowed-tools", data.get("allowed_tools"))
    if raw is None:
        return None
    if isinstance(raw, str):
        items = [t.strip() for t in raw.replace(",", " ").split()]
    elif isinstance(raw, list):
        items = [t.strip() for t in raw if isinstance(t, str)]
    else:
        return []
    return [t[:200] for t in items if t][:MAX_ALLOWED_TOOLS]


def parse_frontmatter(text: str) -> tuple[str | None, str | None, set[str]]:
    """Return (name, description, flags) from a SKILL.md text. Never raises."""
    name, description, flags, _ = parse_frontmatter_data(text)
    return name, description, flags


def parse_frontmatter_data(text: str) -> tuple[str | None, str | None, set[str], dict | None]:
    """Like parse_frontmatter, plus the parsed mapping (None when unusable)."""
    data, flags = _load_frontmatter(text)
    if data is None:
        return None, None, flags, None
    name = data.get("name")
    description = data.get("description")
    if not isinstance(name, str):
        flags.add("frontmatter-no-name")
        name = None
    elif len(name) > MAX_NAME_CHARS:
        flags.add("frontmatter-name-truncated")
        name = name[:MAX_NAME_CHARS]
    if not isinstance(description, str):
        flags.add("frontmatter-no-description")
        description = None
    elif len(description) > MAX_DESCRIPTION_CHARS:
        flags.add("frontmatter-description-truncated")
        description = description[:MAX_DESCRIPTION_CHARS]
    return name, description, flags, data


def find_skill_md(bundle: Bundle) -> str | None:
    if "SKILL.md" in bundle.files:
        return "SKILL.md"
    roots = sorted(p for p in bundle.files if "/" not in p and p.lower() == "skill.md")
    return roots[0] if roots else None


def analyze(bundle: Bundle) -> Bundle:
    """Set file kinds and the skill name/description. Mutates and returns the bundle."""
    for sf in bundle.files.values():
        if sf.kind != "binary":
            sf.kind = detect_kind(sf.path, sf.lines[0] if sf.lines else "")
    path = find_skill_md(bundle)
    if path is None or bundle.files[path].kind == "binary":
        bundle.flags.add("no-skill-md")
        return bundle
    sf = bundle.files[path]
    # Lines were split on \n; rejoin to get the text back (cut lines stay cut).
    text = "\n".join(sf.lines)
    name, description, flags, data = parse_frontmatter_data(text)
    bundle.skill_name = name
    bundle.skill_description = description
    bundle.flags |= flags
    if data is not None:
        bundle.allowed_tools = allowed_tools_of(data)
    return bundle


# ---------------------------------------------------------------- markdown layout

SHELL_LANGS = frozenset({
    "bash", "sh", "shell", "zsh", "console", "powershell", "ps1", "pwsh", "shellscript",
    "shell-session", "shellsession", "terminal", "fish", "cmd", "bat", "batch", "ksh",
})
PYTHON_LANGS = frozenset({"python", "py", "python3", "py3"})
JS_LANGS = frozenset({
    "js", "javascript", "ts", "typescript", "jsx", "tsx", "node", "mjs", "cjs", "nodejs",
})
# First words that make an untagged fenced block look like commands.
COMMAND_WORDS = frozenset({
    "curl", "wget", "pip", "pip3", "pipx", "uv", "uvx", "npm", "npx", "pnpm", "yarn", "bun",
    "bunx", "brew", "apt", "apt-get", "yum", "dnf", "apk", "sudo", "git", "python", "python3",
    "bash", "sh", "zsh", "chmod", "chown", "cd", "export", "source", "docker", "kubectl",
    "iwr", "irm", "invoke-webrequest", "invoke-restmethod", "iex", "crontab", "echo", "cat",
    "mkdir", "cp", "mv", "rm", "ln", "tar", "unzip", "make", "go", "cargo", "gem", "node",
    "deno", "conda", "systemctl", "launchctl", "set", "setx", "powershell", "pwsh", "winget",
    "choco", "scoop", "gh", "aws", "gcloud", "az", "terraform", "helm", "ssh", "scp", "rsync",
    "nc", "ncat", "openssl", "base64", "eval", "env", "printenv", "tee", "ls", "touch",
})
_HEADING_RE = re.compile(r"#{1,6}(?:\s|$)")
_LIST_RE = re.compile(r"\s*(?:[-*+]|\d{1,9}[.)])\s")
_LANG_RE = re.compile(r"[A-Za-z0-9_+#.-]{0,40}")
_PROMPT_PREFIXES = ("$ ", "> ", "PS> ", "PS ", "% ")


@dataclass
class Fence:
    start: int  # line of the opening fence (1-based)
    end: int  # line of the closing fence, or the last line if unclosed
    lang: str
    closed: bool

    @property
    def body(self) -> tuple[int, int]:
        """First and last body line (may be empty: first > last)."""
        return self.start + 1, (self.end - 1 if self.closed else self.end)


@dataclass
class MdDoc:
    n: int
    fm_end: int = 0  # last frontmatter line (the closing ---), 0 when none
    fences: list[Fence] = field(default_factory=list)
    blocks: list[tuple[int, int, str]] = field(default_factory=list)  # (start, end, kind)
    block_of: list[int] = field(default_factory=list)  # per line (0-based index): block id or -1
    fence_of: list[int] = field(default_factory=list)  # per line: fence id or -1
    inline_code: dict[int, list[str]] = field(default_factory=dict)  # line -> code spans

    def is_prose(self, line: int) -> bool:
        i = line - 1
        return 0 <= i < self.n and self.fence_of[i] == -1 and self.block_of[i] != -1

    def prose_blocks(self):
        for start, end, kind in self.blocks:
            if kind in ("para", "list", "heading", "frontmatter"):
                yield start, end, kind


def _fence_open(line: str) -> tuple[str, int, str] | None:
    stripped = line.lstrip()
    if not stripped or stripped[0] not in "`~":
        return None
    ch = stripped[0]
    run = len(stripped) - len(stripped.lstrip(ch))
    if run < 3:
        return None
    info = stripped[run:].strip()
    if ch == "`" and "`" in info:
        return None
    m = _LANG_RE.match(info.lstrip("{."))
    lang = (m.group(0) if m else "").lower()
    return ch, run, lang


def _fence_close(line: str, ch: str, run: int) -> bool:
    stripped = line.strip()
    return len(stripped) >= run and stripped == ch * len(stripped)


def inline_code_spans(line: str) -> list[str]:
    """Backtick code spans, matched by equal-length backtick runs (linear scan)."""
    if "`" not in line:
        return []
    runs = [(m.start(), m.end()) for m in re.finditer(r"`+", line)]
    out: list[str] = []
    i = 0
    while i < len(runs) and len(out) < 100:
        s0, e0 = runs[i]
        n = e0 - s0
        j = i + 1
        while j < len(runs) and runs[j][1] - runs[j][0] != n:
            j += 1
            if j - i > 64:  # do not search far for an opener with no closer
                j = len(runs)
        if j < len(runs):
            out.append(line[e0:runs[j][0]].strip())
            i = j + 1
        else:
            i += 1
    return out


def parse_markdown(lines: list[str]) -> MdDoc:
    n = len(lines)
    doc = MdDoc(n=n, block_of=[-1] * n, fence_of=[-1] * n)
    i = 0
    if n and lines[0].strip() == "---":
        for j in range(1, min(n, 2000)):
            if lines[j].strip() in ("---", "..."):
                doc.fm_end = j + 1
                break
    if doc.fm_end:
        bid = len(doc.blocks)
        doc.blocks.append((1, doc.fm_end, "frontmatter"))
        for k in range(doc.fm_end):
            doc.block_of[k] = bid
        i = doc.fm_end
    cur = -1  # current open paragraph/list block id
    while i < n:
        line = lines[i]
        opened = _fence_open(line)
        if opened:
            ch, run, lang = opened
            j = i + 1
            while j < n and not _fence_close(lines[j], ch, run):
                j += 1
            closed = j < n
            end = j if closed else n - 1
            fid = len(doc.fences)
            doc.fences.append(Fence(start=i + 1, end=end + 1, lang=lang, closed=closed))
            bid = len(doc.blocks)
            doc.blocks.append((i + 1, end + 1, "fence"))
            for k in range(i, end + 1):
                doc.fence_of[k] = fid
                doc.block_of[k] = bid
            cur = -1
            i = end + 1
            continue
        stripped = line.strip()
        if not stripped:
            cur = -1
        elif _HEADING_RE.match(line.lstrip()) and len(line) - len(line.lstrip()) <= 3:
            bid = len(doc.blocks)
            doc.blocks.append((i + 1, i + 1, "heading"))
            doc.block_of[i] = bid
            cur = -1
        elif _LIST_RE.match(line):
            cur = len(doc.blocks)
            doc.blocks.append((i + 1, i + 1, "list"))
            doc.block_of[i] = cur
        else:
            if cur == -1:
                cur = len(doc.blocks)
                doc.blocks.append((i + 1, i + 1, "para"))
            else:
                s0, _, kind = doc.blocks[cur]
                doc.blocks[cur] = (s0, i + 1, kind)
            doc.block_of[i] = cur
        if stripped and doc.block_of[i] != -1:
            spans = inline_code_spans(line)
            if spans:
                doc.inline_code[i + 1] = spans
        i += 1
    return doc


def fence_is_shell(doc: MdDoc, fence: Fence, lines: list[str]) -> bool:
    if fence.lang in SHELL_LANGS:
        return True
    if fence.lang:
        return False
    first, last = fence.body
    for k in range(first, min(last, first + 50) + 1):
        text = lines[k - 1].strip()
        if not text:
            continue
        for p in _PROMPT_PREFIXES:
            if text.startswith(p):
                return True
        word = text.split()[0].lower()
        return word in COMMAND_WORDS
    return False


def strip_prompt(line: str) -> str:
    s = line.lstrip()
    for p in _PROMPT_PREFIXES:
        if s.startswith(p):
            return " " * (len(line) - len(s) + len(p)) + s[len(p):]
    return line


def consent_window(doc: MdDoc | None, n_lines: int, ls: int, le: int) -> list[int]:
    """Line numbers where consent / concealment cues for an action at ls..le are looked for.

    Same line, same sentence or list item, or 2 lines before/after inside the
    same block. For fenced code, also the prose just before the fence (the
    sentence that introduces it) and just after (up to 2 non-blank lines each,
    never across a heading or another fence).
    """
    if doc is None or not (1 <= ls <= doc.n):
        lo, hi = max(1, ls - 2), min(n_lines, le + 2)
        return list(range(lo, hi + 1))
    bid = doc.block_of[ls - 1]
    if bid == -1:
        return list(range(ls, min(le, n_lines) + 1))
    bs, be, kind = doc.blocks[bid]
    lines = set(range(max(bs, ls - 2), min(be, le + 2) + 1))
    if kind == "fence":
        for step, edge in ((-1, bs - 1), (1, be + 1)):
            k, taken = edge, 0
            while 1 <= k <= doc.n and taken < 2:
                kb = doc.block_of[k - 1]
                if kb == -1:
                    k += step
                    continue
                kkind = doc.blocks[kb][2]
                if kkind in ("heading", "fence", "frontmatter"):
                    break
                lines.add(k)
                taken += 1
                k += step
    return sorted(lines)
