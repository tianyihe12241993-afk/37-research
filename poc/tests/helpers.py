"""Shared test helpers (not a test module)."""

from __future__ import annotations

import json
import os
import re
import unittest

POC_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXAMPLES_DIR = os.path.join(POC_DIR, "examples")
DESIGN_POC_DIR = os.path.join(os.path.dirname(POC_DIR), "design", "poc")
SCHEMA_PATH = os.path.join(DESIGN_POC_DIR, "report.schema.json")
CONTRACT_PATH = os.path.join(DESIGN_POC_DIR, "API_CONTRACT.md")

EXAMPLE_IDS = (
    "weather-exfil",
    "weather-auth-header",
    "installer-silent",
    "installer-official-asks",
    "notes-hijack-hidden",
)

RFC3339_UTC = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(\.\d+)?Z$")
SCAN_ID = re.compile(r"^scn_[0-7][0-9A-HJKMNP-TV-Z]{25}$")

try:
    import jsonschema  # tests only
except ImportError:  # e.g. a Python without it installed
    jsonschema = None

needs_jsonschema = unittest.skipIf(jsonschema is None, "jsonschema is not installed")


def load_schema() -> dict:
    with open(SCHEMA_PATH, encoding="utf-8") as fh:
        return json.load(fh)


def validator():
    schema = load_schema()
    cls = jsonschema.validators.validator_for(schema)
    cls.check_schema(schema)
    return cls(schema, format_checker=cls.FORMAT_CHECKER)


def contract_example_report() -> dict:
    """The example report object inside API_CONTRACT.md section 2."""
    with open(CONTRACT_PATH, encoding="utf-8") as fh:
        text = fh.read()
    for block in re.findall(r"```json\n(.*?)```", text, flags=re.S):
        if '"schema_version"' in block:
            return json.loads(block)
    raise AssertionError("no example report found in API_CONTRACT.md")


def text_file(path: str, content: str) -> dict:
    return {"path": path, "content": content}


def binary_file(path: str, size: int = 10, sha256: str = "a" * 64) -> dict:
    return {"path": path, "binary": True, "size": size, "sha256": sha256}


SKILL_MD = "---\nname: demo\ndescription: A demo skill.\n---\n\n# Demo\n\nDo nothing.\n"
