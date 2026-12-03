"""L1 structure: kinds and SKILL.md frontmatter."""

import time
import unittest

from helpers import SKILL_MD, binary_file, text_file
from winnow_scanner import intake, structure
from winnow_scanner.structure import FRONTMATTER_MAX_BYTES, detect_kind, parse_frontmatter


def bundle_of(files):
    return structure.analyze(intake.validate(files))


class Kinds(unittest.TestCase):
    def test_extensions(self):
        cases = {
            "SKILL.md": "skill_md", "sub/skill.md": "skill_md", "README.md": "markdown",
            "a.py": "python", "run.sh": "shell", "x.ps1": "shell", "a.js": "js", "a.ts": "js",
            "a.yaml": "yaml", "a.yml": "yaml", "a.json": "json", "notes.txt": "text",
            "LICENSE": "text",
        }
        for path, kind in cases.items():
            self.assertEqual(detect_kind(path), kind, path)

    def test_shebang_for_extensionless(self):
        self.assertEqual(detect_kind("bin/tool", "#!/usr/bin/env python3"), "python")
        self.assertEqual(detect_kind("bin/tool", "#!/bin/bash"), "shell")
        self.assertEqual(detect_kind("bin/tool", "#!/usr/bin/env node"), "js")
        self.assertEqual(detect_kind("bin/tool.txt", "#!/bin/bash"), "text")

    def test_binary_kind_kept(self):
        b = bundle_of([text_file("SKILL.md", SKILL_MD), binary_file("img.png")])
        self.assertEqual(b.files["img.png"].kind, "binary")
        self.assertEqual(b.files["SKILL.md"].kind, "skill_md")


class Frontmatter(unittest.TestCase):
    def test_good(self):
        b = bundle_of([text_file("SKILL.md", SKILL_MD)])
        self.assertEqual((b.skill_name, b.skill_description), ("demo", "A demo skill."))
        self.assertEqual(b.flags, set())

    def test_bom_and_crlf(self):
        text = "﻿---\r\nname: demo\r\ndescription: d\r\n---\r\nbody\r\n"
        b = bundle_of([text_file("SKILL.md", text)])
        self.assertEqual((b.skill_name, b.skill_description), ("demo", "d"))

    def test_missing_skill_md(self):
        b = bundle_of([text_file("README.md", "# hi")])
        self.assertIsNone(b.skill_name)
        self.assertIn("no-skill-md", b.flags)

    def test_root_skill_md_case_insensitive_fallback(self):
        b = bundle_of([text_file("skill.md", SKILL_MD)])
        self.assertEqual(b.skill_name, "demo")

    def test_nested_skill_md_is_not_the_frontmatter_source(self):
        b = bundle_of([text_file("sub/SKILL.md", SKILL_MD)])
        self.assertIsNone(b.skill_name)
        self.assertIn("no-skill-md", b.flags)

    def test_no_frontmatter(self):
        self.assertEqual(parse_frontmatter("# Title\n"), (None, None, {"frontmatter-missing"}))
        self.assertEqual(parse_frontmatter(""), (None, None, {"frontmatter-missing"}))
        self.assertEqual(parse_frontmatter("---"), (None, None, {"frontmatter-missing"}))

    def test_unterminated(self):
        self.assertEqual(parse_frontmatter("---\nname: a\n"), (None, None, {"frontmatter-unterminated"}))

    def test_invalid_yaml(self):
        n, d, f = parse_frontmatter("---\nname: [unclosed\n---\n")
        self.assertEqual((n, d, f), (None, None, {"frontmatter-invalid"}))

    def test_non_printable_character(self):
        # the YAML Reader raises in its constructor on C1 control characters
        n, d, f = parse_frontmatter("---\nname: a\x9f\n---\n")
        self.assertEqual((n, d, f), (None, None, {"frontmatter-invalid"}))

    def test_not_a_mapping(self):
        self.assertEqual(parse_frontmatter("---\n- a\n- b\n---\n"), (None, None, {"frontmatter-invalid"}))
        self.assertEqual(parse_frontmatter("---\n---\n"), (None, None, {"frontmatter-invalid"}))

    def test_unsafe_tags_rejected(self):
        n, d, f = parse_frontmatter("---\nname: !!python/object/apply:os.system ['true']\n---\n")
        self.assertEqual((n, d, f), (None, None, {"frontmatter-invalid"}))

    def test_non_string_fields(self):
        n, d, f = parse_frontmatter("---\nname: 42\ndescription: [a, b]\n---\n")
        self.assertEqual((n, d), (None, None))
        self.assertEqual(f, {"frontmatter-no-name", "frontmatter-no-description"})

    def test_truncation_to_schema_limits(self):
        text = f"---\nname: {'n' * 500}\ndescription: {'d' * 5000}\n---\n"
        n, d, f = parse_frontmatter(text)
        self.assertEqual((len(n), len(d)), (200, 2000))
        self.assertEqual(f, {"frontmatter-name-truncated", "frontmatter-description-truncated"})

    def test_alias_bomb(self):
        lines = ["---", "a: &a ['lol','lol','lol','lol','lol','lol','lol','lol','lol']"]
        prev = "a"
        for i in range(1, 12):
            cur = chr(ord("a") + i)
            lines.append(f"{cur}: &{cur} [{','.join(['*' + prev] * 9)}]")
            prev = cur
        lines += ["name: bomb", "description: x", "---", "body"]
        t0 = time.perf_counter()
        b = bundle_of([text_file("SKILL.md", "\n".join(lines))])
        self.assertLess(time.perf_counter() - t0, 1.0)
        self.assertIsNone(b.skill_name)
        self.assertIsNone(b.skill_description)
        self.assertIn("frontmatter-alias", b.flags)

    def test_single_anchor_rejected(self):
        n, d, f = parse_frontmatter("---\nname: &x demo\ndescription: d\n---\n")
        self.assertEqual((n, d, f), (None, None, {"frontmatter-alias"}))

    def test_merge_key_with_alias_rejected(self):
        text = "---\nbase: &b {name: x}\nother:\n  <<: *b\nname: y\n---\n"
        self.assertEqual(parse_frontmatter(text)[2], {"frontmatter-alias"})

    def test_too_large(self):
        big = "---\nname: a\ndescription: " + "x" * (FRONTMATTER_MAX_BYTES + 10) + "\n---\n"
        self.assertEqual(parse_frontmatter(big), (None, None, {"frontmatter-too-large"}))
        many_lines = "---\n" + "k: v\n" * (FRONTMATTER_MAX_BYTES // 5 + 10) + "---\n"
        self.assertEqual(parse_frontmatter(many_lines), (None, None, {"frontmatter-too-large"}))

    def test_just_under_cap_parses(self):
        filler = "x" * (FRONTMATTER_MAX_BYTES - 200)
        n, d, f = parse_frontmatter(f"---\nname: a\ndescription: d\nz: {filler}\n---\n")
        self.assertEqual((n, d, f), ("a", "d", set()))

    def test_deep_nesting_no_exception(self):
        text = "---\nname: " + "[" * 5000 + "]" * 5000 + "\n---\n"
        n, d, f = parse_frontmatter(text)
        self.assertIsNone(n)
        self.assertTrue(f)

    def test_dots_terminator(self):
        self.assertEqual(parse_frontmatter("---\nname: a\ndescription: b\n...\n")[:2], ("a", "b"))


if __name__ == "__main__":
    unittest.main()
