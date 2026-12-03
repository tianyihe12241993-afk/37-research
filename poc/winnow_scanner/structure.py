"""L1 structure: file kinds and the SKILL.md frontmatter.

Frontmatter is parsed with a yaml.SafeLoader subclass that refuses anchors and
aliases (alias bombs) and is capped at 64 KB. Any problem leaves name and
description as None and sets a flag on the bundle; it never raises.
"""

from __future__ import annotations

import posixpath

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


def parse_frontmatter(text: str) -> tuple[str | None, str | None, set[str]]:
    """Return (name, description, flags) from a SKILL.md text. Never raises."""
    flags: set[str] = set()
    block, flag = extract_frontmatter_block(text)
    if flag:
        return None, None, {flag}
    loader = StrictSafeLoader(block)
    try:
        data = loader.get_single_data()
    except _AliasRejected:
        return None, None, {"frontmatter-alias"}
    except Exception:  # YAMLError, RecursionError on deep nesting, ValueError, ...
        return None, None, {"frontmatter-invalid"}
    finally:
        loader.dispose()
    if not isinstance(data, dict):
        return None, None, {"frontmatter-invalid"}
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
    return name, description, flags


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
    name, description, flags = parse_frontmatter("\n".join(sf.lines))
    bundle.skill_name = name
    bundle.skill_description = description
    bundle.flags |= flags
    return bundle
