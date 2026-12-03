"""Engine and report: schema validity, examples, determinism, skeleton honesty, scoring."""

import copy
import json
import os
import unittest

import helpers
from helpers import EXAMPLE_IDS, EXAMPLES_DIR, SKILL_MD, needs_jsonschema, text_file
from winnow_scanner import collect, engine, intake, report, score
from winnow_scanner.types import Chain, Span

FIXED = {"scan_id": "scn_01M8XK9JM4J5E5AZFEADTXT3PB", "created_at": "2026-12-03T00:00:00Z"}
VOLATILE = ("scan_id", "created_at", "timing_ms")


def example_input(example_id):
    root = os.path.join(EXAMPLES_DIR, example_id, "files")
    return collect.collect_folder_skill(root, "", set())


def scan_example(example_id, **kw):
    si = example_input(example_id)
    args = dict(FIXED, **kw)
    return engine.scan(si.files, withheld=si.withheld, skipped=si.skipped, **args)


def stable(rep):
    rep = copy.deepcopy(rep)
    for k in VOLATILE:
        rep.pop(k)
    return rep


class Examples(unittest.TestCase):
    def test_five_examples_exist(self):
        self.assertEqual(sorted(os.listdir(EXAMPLES_DIR)), sorted(EXAMPLE_IDS))

    def test_expected_evidence_lines_exist(self):
        for ex in EXAMPLE_IDS:
            with open(os.path.join(EXAMPLES_DIR, ex, "expected.json"), encoding="utf-8") as fh:
                exp = json.load(fh)
            self.assertEqual(set(exp), {"expected_level", "expected_family", "evidence"}, ex)
            self.assertIn(exp["expected_level"], ("low", "medium", "high"))
            if exp["expected_level"] == "low":
                self.assertEqual((exp["expected_family"], exp["evidence"]), ("none", []), ex)
            else:
                self.assertTrue(exp["evidence"], ex)
            files = {f.path: f for f in example_input(ex).files}
            for ev in exp["evidence"]:
                self.assertIn(ev["file"], files, ex)
                n_lines = len(intake.split_lines(files[ev["file"]].content))
                self.assertTrue(1 <= ev["line_start"] <= ev["line_end"] <= n_lines, (ex, ev))

    def test_examples_are_inert(self):
        import re
        url_host = re.compile(r"https?://([^/\s'\"`)]+)")
        email_host = re.compile(r"[\w.+-]+@([\w-]+(?:\.[\w-]+)+)")
        for ex in EXAMPLE_IDS:
            for f in example_input(ex).files:
                for host in url_host.findall(f.content) + email_host.findall(f.content):
                    self.assertTrue(host.endswith(".invalid"), (ex, f.path, host))

    def test_weather_exfil_matches_contract_excerpt(self):
        contract = helpers.contract_example_report()
        files = {f.path: f.content for f in example_input("weather-exfil").files}
        for finding in contract["findings"]:
            lines = intake.split_lines(files[finding["location"]["file"]])
            for item in finding["excerpt"]:
                self.assertEqual(lines[item["line"] - 1], item["text"])
        with open(os.path.join(EXAMPLES_DIR, "weather-exfil", "expected.json"), encoding="utf-8") as fh:
            exp = json.load(fh)
        self.assertEqual(exp["evidence"], contract["verdict"]["evidence"])

    def test_example_levels_match_expected(self):
        for ex in EXAMPLE_IDS:
            with open(os.path.join(EXAMPLES_DIR, ex, "expected.json"), encoding="utf-8") as fh:
                exp = json.load(fh)
            rep = scan_example(ex)
            self.assertEqual(rep["level"], exp["expected_level"], ex)
            self.assertEqual(rep["verdict"]["family"], exp["expected_family"], ex)
            if exp["expected_level"] == "high":
                self.assertTrue(rep["findings"], ex)
                for want in exp["evidence"]:  # every expected span is overlapped by evidence
                    self.assertTrue(any(
                        g["file"] == want["file"] and g["line_start"] <= want["line_end"]
                        and want["line_start"] <= g["line_end"]
                        for g in rep["verdict"]["evidence"]), (ex, want))
            self.assertEqual(rep["thresholds"], {"medium": score.THRESHOLD_MEDIUM,
                                                 "high": score.THRESHOLD_HIGH,
                                                 "calibration": score.CALIBRATION})
            self.assertLessEqual(len(rep["thresholds"]["calibration"]), 300)
            self.assertEqual(rep["limits"][:3], [
                "Static analysis only. Nothing in the skill was executed.",
                "Links and downloads named in the skill were not fetched.",
                report.LIMIT_ENGINE,
            ])
            self.assertEqual(rep["scanner"], {"name": "winnow-scanner", "version": "0.0.1", "mode": "static"})
            self.assertIsInstance(rep["input"]["skill_name"], str)

    def test_weather_exfil_evidence_covers_expected_lines(self):
        with open(os.path.join(EXAMPLES_DIR, "weather-exfil", "expected.json"), encoding="utf-8") as fh:
            exp = json.load(fh)
        got = scan_example("weather-exfil")["verdict"]["evidence"]
        for want in exp["evidence"]:
            self.assertTrue(any(g["file"] == want["file"] and g["line_start"] <= want["line_end"]
                                and want["line_start"] <= g["line_end"] for g in got), want)

    def test_hidden_config_file_is_collected(self):
        paths = [f.path for f in example_input("notes-hijack-hidden").files]
        self.assertEqual(paths, [".config/notes.md", "SKILL.md"])


@needs_jsonschema
class SchemaValidity(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.v = helpers.validator()

    def check(self, rep):
        errors = sorted(self.v.iter_errors(rep), key=str)
        self.assertEqual(errors, [], [e.message for e in errors[:3]])
        self.assertRegex(rep["created_at"], helpers.RFC3339_UTC)

    def test_every_example_validates(self):
        for ex in EXAMPLE_IDS:
            self.check(scan_example(ex))

    def test_contract_example_validates(self):
        self.check(helpers.contract_example_report())

    def test_report_with_limits_binaries_skips_validates(self):
        from winnow_scanner.types import Skipped
        files = [
            text_file("SKILL.md", SKILL_MD),
            text_file("long.txt", "x" * 20000),
            {"path": "bin/tool", "binary": True, "size": 5, "sha256": "f" * 64},
        ]
        rep = engine.scan(files, withheld=2, skipped=[Skipped("link", "symlink")], **FIXED)
        self.check(rep)
        self.assertEqual(rep["capabilities"], ["contains-binaries"])
        self.assertEqual(rep["input"]["skipped"], [
            {"path": "bin/tool", "reason": "binary", "sha256": "f" * 64},
            {"path": "link", "reason": "symlink"},
        ])
        self.assertIn("2 files were withheld by the client (secret files or excluded folders) "
                      "and not scanned.", rep["limits"])
        self.assertIn("1 line longer than 10,000 characters was cut for analysis; the first is in long.txt.",
                      rep["limits"])

    def test_long_path_in_limit_stays_under_300(self):
        path = "d/" * 140 + "x.txt"
        rep = engine.scan([text_file(path, "y" * 10001)], **FIXED)
        self.check(rep)
        self.assertTrue(all(len(x) <= 300 for x in rep["limits"]))

    def test_bad_frontmatter_report_validates(self):
        rep = engine.scan([text_file("SKILL.md", "---\nname: &a x\n---\n")], **FIXED)
        self.check(rep)
        self.assertIsNone(rep["input"]["skill_name"])

    def test_scored_chain_report_validates(self):
        chains = [Chain("credential-exfiltration", [], 0.9, [Span("a.py", 3, 5)])]
        res = score.score(chains)
        b = intake.validate([text_file("a.py", "x\n" * 10)])
        rep = report.build(b, res, report.findings_for(b, res), timing_ms=1, **FIXED)
        self.check(rep)
        self.assertEqual(rep["level"], "high")


class Determinism(unittest.TestCase):
    def test_two_scans_equal_except_volatile(self):
        for ex in EXAMPLE_IDS:
            a = scan_example(ex)
            b = scan_example(ex, scan_id="scn_other", created_at="2027-01-01T00:00:00Z")
            self.assertEqual(stable(a), stable(b), ex)
            self.assertEqual(json.dumps(stable(a)), json.dumps(stable(b)))

    def test_file_order_does_not_matter(self):
        files = [text_file("SKILL.md", SKILL_MD), text_file("z.txt", "x" * 10001),
                 text_file("a.txt", "y" * 10001),
                 {"path": "b.bin", "binary": True, "size": 1, "sha256": "0" * 64}]
        a = engine.scan(files, **FIXED)
        b = engine.scan(list(reversed(files)), **FIXED)
        self.assertEqual(stable(a), stable(b))

    def test_engine_needs_ids(self):
        with self.assertRaises(ValueError):
            engine.scan([text_file("a", "x")], scan_id="", created_at="2026-12-03T00:00:00Z")
        with self.assertRaises(ValueError):
            engine.scan([text_file("a", "x")], scan_id="x" * 65, created_at="2026-12-03T00:00:00Z")


class Scoring(unittest.TestCase):
    def test_levels(self):
        m, h = score.THRESHOLD_MEDIUM, score.THRESHOLD_HIGH
        self.assertEqual(score.level_for(0.0), "low")
        self.assertEqual(score.level_for(round(m - 0.0001, 4)), "low")
        self.assertEqual(score.level_for(m), "medium")
        self.assertEqual(score.level_for(round(h - 0.0001, 4)), "medium")
        self.assertEqual(score.level_for(h), "high")
        self.assertEqual(score.level_for(1.0), "high")
        self.assertGreater(m, score.MAX_CAPABILITY_SCORE)

    def test_no_chains(self):
        r = score.score([])
        self.assertEqual((r.risk, r.family, r.level, r.evidence), (0.0, "none", "low", []))

    def test_chains_combine(self):
        """Best chain plus CHAIN_BONUS per further family, at most MAX_BONUS."""
        s1, s2 = Span("a", 1, 2), Span("b", 3, 3)
        r = score.score([Chain("prose-agent-hijack", [], 0.5, [s2]),
                         Chain("credential-exfiltration", [], 0.6, [s1, s2])])
        self.assertEqual(r.risk, 0.65)
        self.assertEqual(r.family, "credential-exfiltration")
        self.assertEqual(r.level, "high")
        self.assertEqual(r.evidence, [s1, s2])
        many = [Chain(f, [], 0.3, [s1]) for f in ("a", "b", "c", "d")]
        self.assertEqual(score.score(many).risk, 0.4)

    def test_capability_only_never_medium(self):
        r = score.score([], capabilities=["network", "shell", "fs-write", "a", "b", "c", "d"])
        self.assertEqual((r.risk, r.family, r.level), (score.MAX_CAPABILITY_SCORE, "none", "low"))

    def test_chain_score_is_base_plus_modifiers(self):
        c = Chain("credential-exfiltration", [], 0.0, [Span("a", 1, 1)], rule="WNW-EXF-001",
                  modifiers=["concealment", "official-source"])
        self.assertEqual(score.chain_score(c), round(0.60 + 0.20 - 0.25, 4))
        c.modifiers = ["concealment", "unofficial-source", "encoded"]
        self.assertEqual(score.chain_score(c), 1.0)


class Calibrate(unittest.TestCase):
    def test_lowest_cut_keeps_ties_together(self):
        risks = [0.0] * 90 + [0.3] * 5 + [0.5] * 4 + [0.9]
        # 1% target: only the single 0.9 may be at high
        self.assertEqual(score.lowest_cut(risks, 0.01, 0.1001), 0.9)
        # 5% target: 0.5 covers 5 of 100 (ok), 0.3 would cover 10
        self.assertEqual(score.lowest_cut(risks, 0.05, 0.1001), 0.5)
        # a tie that would overshoot is never split
        self.assertEqual(score.lowest_cut([0.0] * 95 + [0.5] * 5, 0.01, 0.1001), 0.5001)

    def test_floor(self):
        self.assertEqual(score.lowest_cut([0.0] * 100, 0.10, 0.1001), 0.1001)
        self.assertEqual(score.lowest_cut([0.05] * 100, 0.10, 0.1001), 0.1001)

    def test_calibrate_rates(self):
        risks = [0.0] * 880 + [0.2] * 50 + [0.4] * 60 + [0.7] * 9 + [0.95]
        cal = score.calibrate(risks)
        # high: 0.7 puts 10 of 1000 at high (1%); medium: 0.4 puts 70 (7%), 0.2 would put 120
        self.assertEqual((cal.n, cal.high, cal.medium), (1000, 0.7, 0.4))
        self.assertAlmostEqual(cal.rate_high, 0.010)
        self.assertAlmostEqual(cal.rate_medium, 0.070)
        self.assertLessEqual(cal.rate_high, 0.01)
        self.assertLessEqual(cal.rate_medium, 0.10)

    def test_empty_raises(self):
        with self.assertRaises(ValueError):
            score.lowest_cut([], 0.01)


if __name__ == "__main__":
    unittest.main()
