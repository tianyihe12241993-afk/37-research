"""The local runner, run as a subprocess the way a user runs it."""

import json
import os
import subprocess
import sys
import tempfile
import unittest

import helpers
from helpers import EXAMPLES_DIR, POC_DIR, SCAN_ID, SKILL_MD


def run(*args):
    proc = subprocess.run(
        [sys.executable, "-m", "winnow_scanner", *args],
        cwd=POC_DIR, capture_output=True, text=True, timeout=120,
    )
    return proc


class Runner(unittest.TestCase):
    def test_examples_json_lines(self):
        proc = run("scan", EXAMPLES_DIR, "--json-lines")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertNotIn("Traceback", proc.stderr)
        lines = proc.stdout.splitlines()
        self.assertEqual(len(lines), 5)
        reports = [json.loads(line) for line in lines]
        self.assertEqual(sorted(r["input"]["skill_name"] for r in reports),
                         ["diagram-render", "diagram-render", "meeting-notes",
                          "weather-lookup", "weather-lookup"])
        ids = [r["scan_id"] for r in reports]
        self.assertEqual(len(set(ids)), 5)
        for r in reports:
            self.assertRegex(r["scan_id"], SCAN_ID)
            self.assertRegex(r["created_at"], helpers.RFC3339_UTC)
        if helpers.jsonschema is not None:
            v = helpers.validator()
            for r in reports:
                self.assertEqual(list(v.iter_errors(r)), [])
        self.assertIn("skills=5 reports=5", proc.stderr)

    def test_text_mode(self):
        proc = run("scan", EXAMPLES_DIR)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertEqual(len(proc.stdout.splitlines()), 5)

    def test_error_line_and_continue(self):
        with tempfile.TemporaryDirectory() as tmp:
            os.makedirs(os.path.join(tmp, "big"))
            os.makedirs(os.path.join(tmp, "good"))
            with open(os.path.join(tmp, "big", "SKILL.md"), "w") as fh:
                fh.write(SKILL_MD + "x" * (3 * 1024 * 1024))
            with open(os.path.join(tmp, "good", "SKILL.md"), "w") as fh:
                fh.write(SKILL_MD)
            proc = run("scan", tmp, "--json-lines")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        objs = [json.loads(x) for x in proc.stdout.splitlines()]
        self.assertEqual(objs[0], {"skill": "big", "error": {
            "code": "too_large", "message": "Files exceed 2 MB of text in total."}})
        self.assertEqual(objs[1]["input"]["skill_name"], "demo")
        self.assertIn('intake_errors={"too_large": 1}', proc.stderr)

    def test_usage_errors(self):
        self.assertEqual(run("scan", os.path.join(POC_DIR, "no-such-dir")).returncode, 2)
        self.assertEqual(run().returncode, 2)

    def test_bad_zip_prints_error_line(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = os.path.join(tmp, "x.zip")
            with open(p, "wb") as fh:
                fh.write(b"not a zip")
            proc = run("scan", p, "--json-lines")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertEqual(json.loads(proc.stdout), {"skill": ".", "error": {
            "code": "bad_request", "message": "Not a valid zip archive."}})


class Ulid(unittest.TestCase):
    def test_reference_value(self):
        from winnow_scanner.__main__ import new_ulid
        # Reference from the ULID spec: timestamp 1469918176385 -> 01ARYZ6S41
        self.assertEqual(new_ulid(1469918176385, bytes(10)), "01ARYZ6S41" + "0" * 16)
        self.assertEqual(new_ulid(0, b"\xff" * 10), "0000000000" + "Z" * 16)

    def test_scan_id_shape(self):
        from winnow_scanner.__main__ import new_scan_id, utc_now_rfc3339
        self.assertRegex(new_scan_id(), SCAN_ID)
        self.assertRegex(utc_now_rfc3339(), helpers.RFC3339_UTC)


if __name__ == "__main__":
    unittest.main()
