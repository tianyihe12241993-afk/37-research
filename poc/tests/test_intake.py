"""L0 intake: one passing and one failing case per contract v0.2 rule."""

import hashlib
import unittest

from helpers import SKILL_MD, binary_file, text_file
from winnow_scanner import intake
from winnow_scanner.errors import IntakeError
from winnow_scanner.types import FileIn


def ok(files, **kw):
    return intake.validate(files, **kw)


class IntakeRules(unittest.TestCase):
    def assertCode(self, code, files, **kw):
        with self.assertRaises(IntakeError) as cm:
            intake.validate(files, **kw)
        self.assertEqual(cm.exception.code, code)
        return cm.exception

    # files count
    def test_files_must_be_list(self):
        self.assertCode("bad_request", "SKILL.md")

    def test_one_file_passes_zero_fails(self):
        self.assertEqual(len(ok([text_file("SKILL.md", SKILL_MD)]).files), 1)
        self.assertCode("bad_request", [])

    def test_200_files_pass_201_fail(self):
        files = [text_file(f"f{i}.txt", "x") for i in range(200)]
        self.assertEqual(len(ok(files).files), 200)
        files.append(text_file("f200.txt", "x"))
        self.assertCode("too_large", files)

    # total text size
    def test_total_text_limit(self):
        limit = intake.MAX_TEXT_BYTES
        ok([text_file("a.txt", "x" * (limit - 1000)), text_file("b.txt", "y" * 1000)])
        self.assertCode("too_large", [text_file("a.txt", "x" * (limit - 1000)),
                                      text_file("b.txt", "y" * 1001)])

    def test_text_size_counts_utf8_bytes(self):
        n = intake.MAX_TEXT_BYTES // 2  # 2-byte characters
        ok([text_file("a.txt", "é" * n)])
        self.assertCode("too_large", [text_file("a.txt", "é" * n + "x")])

    # path rules
    def test_path_length(self):
        ok([text_file("a" * 300, "x")])
        self.assertCode("bad_request", [text_file("a" * 301, "x")])

    def test_relative_path_required(self):
        ok([text_file("dir/a.txt", "x")])
        self.assertCode("bad_request", [text_file("/etc/a.txt", "x")])

    def test_dotdot_segment(self):
        ok([text_file("a..b/c..", "x")])  # dots inside names are fine
        self.assertCode("bad_request", [text_file("a/../b", "x")])
        self.assertCode("bad_request", [text_file("..", "x")])

    def test_empty_and_dot_segments(self):
        self.assertCode("bad_request", [text_file("a//b", "x")])
        self.assertCode("bad_request", [text_file("./a", "x")])
        self.assertCode("bad_request", [text_file("a/", "x")])
        self.assertCode("bad_request", [text_file("", "x")])

    def test_nul_and_control_characters(self):
        ok([text_file("café ‮.md", "x")])  # non-control Unicode is allowed
        self.assertCode("bad_request", [text_file("a\x00b", "x")])
        self.assertCode("bad_request", [text_file("a\x1bb", "x")])
        self.assertCode("bad_request", [text_file("a\nb", "x")])
        self.assertCode("bad_request", [text_file("a\x85b", "x")])  # C1 control

    def test_backslash_rejected(self):
        self.assertCode("bad_request", [text_file("dir\\a.txt", "x")])

    def test_path_must_be_string(self):
        self.assertCode("bad_request", [{"path": 5, "content": "x"}])
        self.assertCode("bad_request", [{"content": "x"}])

    def test_nfc_normalisation_and_duplicates(self):
        decomposed = "café.md"
        b = ok([text_file(decomposed, "x")])
        self.assertEqual(list(b.files), ["café.md"])
        ok([text_file("a.md", "x"), text_file("A.md", "x")])  # case differs: not a duplicate
        self.assertCode("bad_request", [text_file("café.md", "x"), text_file(decomposed, "y")])
        self.assertCode("bad_request", [text_file("a.md", "x"), text_file("a.md", "y")])

    def test_message_never_echoes_input(self):
        marker = "ZZMARKERZZ"
        for files in (
            [text_file(f"{marker}/../x", "x")],
            [text_file(f"/{marker}", "x")],
            [text_file(f"{marker}\x00", "x")],
            [text_file(marker, "x"), text_file(marker, marker)],
            [{"path": marker, "content": 7}],
        ):
            err = self.assertCode("bad_request", files)
            self.assertNotIn(marker, err.message)
            self.assertNotIn(marker, str(err))

    # content
    def test_content_must_be_string(self):
        self.assertCode("bad_request", [{"path": "a.txt", "content": None}])
        self.assertCode("bad_request", [{"path": "a.txt", "content": b"x"}])

    def test_content_must_be_utf8_encodable(self):
        self.assertCode("bad_request", [text_file("a.txt", "x\ud800y")])

    # binaries
    def test_binary_entry(self):
        b = ok([text_file("SKILL.md", SKILL_MD), binary_file("bin/tool", 81234, "AB" * 32)])
        sf = b.files["bin/tool"]
        self.assertEqual(sf.kind, "binary")
        self.assertEqual(sf.lines, [])
        self.assertEqual(sf.sha256, "ab" * 32)
        self.assertIn("contains-binaries", b.capabilities)
        self.assertEqual([(s.path, s.reason, s.sha256) for s in b.skipped],
                         [("bin/tool", "binary", "ab" * 32)])

    def test_binary_needs_size(self):
        self.assertCode("bad_request", [{"path": "b", "binary": True, "sha256": "a" * 64}])
        self.assertCode("bad_request", [binary_file("b", size=-1)])
        self.assertCode("bad_request", [binary_file("b", size=True)])
        self.assertCode("bad_request", [binary_file("b", size=1.5)])
        ok([binary_file("b", size=0)])

    def test_binary_needs_sha256(self):
        self.assertCode("bad_request", [{"path": "b", "binary": True, "size": 1}])
        self.assertCode("bad_request", [binary_file("b", sha256="a" * 63)])
        self.assertCode("bad_request", [binary_file("b", sha256="g" * 64)])

    def test_binary_must_not_carry_content(self):
        self.assertCode("bad_request", [{**binary_file("b"), "content": "x"}])

    def test_binary_flag_must_be_bool(self):
        self.assertCode("bad_request", [{"path": "a", "content": "x", "binary": "yes"}])

    def test_redactions_and_withheld(self):
        b = ok([{"path": "a", "content": "x", "redactions": 2}], withheld=3)
        self.assertEqual((b.redactions, b.withheld), (2, 3))
        self.assertCode("bad_request", [{"path": "a", "content": "x", "redactions": -1}])
        self.assertCode("bad_request", [text_file("a", "x")], withheld=-1)
        self.assertCode("bad_request", [text_file("a", "x")], withheld=True)

    def test_filein_objects_accepted(self):
        b = ok([FileIn(path="SKILL.md", content=SKILL_MD)])
        self.assertIn("SKILL.md", b.files)

    def test_entry_must_be_object(self):
        self.assertCode("bad_request", ["SKILL.md"])

    # long lines
    def test_long_lines_are_cut_and_recorded(self):
        limit = intake.MAX_LINE_CHARS
        b = ok([text_file("a.txt", "x" * limit + "\n" + "y" * (limit + 1) + "\nz\n" + "w" * 50000)])
        sf = b.files["a.txt"]
        self.assertEqual(len(sf.lines), 4)
        self.assertEqual(len(sf.lines[0]), limit)
        self.assertEqual(len(sf.lines[1]), limit)
        self.assertEqual(len(sf.lines[3]), limit)
        self.assertEqual([(c.path, c.line) for c in b.cuts], [("a.txt", 2), ("a.txt", 4)])

    def test_no_cut_at_limit(self):
        b = ok([text_file("a.txt", "x" * intake.MAX_LINE_CHARS)])
        self.assertEqual(b.cuts, [])

    # line splitting
    def test_line_splitting(self):
        self.assertEqual(intake.split_lines(""), [])
        self.assertEqual(intake.split_lines("a"), ["a"])
        self.assertEqual(intake.split_lines("a\n"), ["a"])
        self.assertEqual(intake.split_lines("a\r\nb\r\n"), ["a", "b"])
        self.assertEqual(intake.split_lines("a\n\nb"), ["a", "", "b"])
        self.assertEqual(intake.split_lines("a b\x0cc"), ["a b\x0cc"])

    # bundle fingerprint
    def test_bundle_sha256(self):
        files = [text_file("b.txt", "B"), binary_file("a.bin", 3, "c" * 64), text_file("SKILL.md", "S")]
        expected = hashlib.sha256(
            b"SKILL.md\x00S\x00" + b"a.bin\x00bin:" + b"c" * 64 + b"\x00" + b"b.txt\x00B\x00"
        ).hexdigest()
        self.assertEqual(ok(files).bundle_sha256, expected)
        self.assertEqual(ok(list(reversed(files))).bundle_sha256, expected)

    def test_bundle_sha256_uses_uncut_content(self):
        long = "x" * (intake.MAX_LINE_CHARS + 5)
        b = ok([text_file("a", long)])
        self.assertEqual(b.bundle_sha256, hashlib.sha256(b"a\x00" + long.encode() + b"\x00").hexdigest())


if __name__ == "__main__":
    unittest.main()
