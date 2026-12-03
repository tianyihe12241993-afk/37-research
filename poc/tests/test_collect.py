"""collect: folders (nested skills, symlinks, withheld files, text/binary) and zip limits."""

import io
import os
import tempfile
import unittest
import zipfile

from helpers import SKILL_MD
from winnow_scanner import collect
from winnow_scanner.errors import IntakeError


def write(root, rel, data):
    path = os.path.join(root, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as fh:
        fh.write(data if isinstance(data, bytes) else data.encode("utf-8"))
    return path


def zip_bytes(entries, compression=zipfile.ZIP_DEFLATED):
    """entries: list of (name, data) or (ZipInfo, data)."""
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", compression=compression) as zf:
        for name, data in entries:
            zf.writestr(name, data)
    return buf.getvalue()


def load_all(refs):
    return {r.rel_dir: r.load() for r in refs}


class Folder(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = self.tmp.name

    def tearDown(self):
        self.tmp.cleanup()

    def test_nested_skills_are_separate(self):
        write(self.root, "outer/SKILL.md", SKILL_MD)
        write(self.root, "outer/a.txt", "a")
        write(self.root, "outer/inner/SKILL.md", SKILL_MD)
        write(self.root, "outer/inner/b.txt", "b")
        write(self.root, "outer/sub/c.txt", "c")
        write(self.root, "loose.txt", "not in a skill")
        refs, _ = collect.find_skills(self.root)
        got = load_all(refs)
        self.assertEqual(sorted(got), ["outer", "outer/inner"])
        self.assertEqual([f.path for f in got["outer"].files], ["SKILL.md", "a.txt", "sub/c.txt"])
        self.assertEqual([f.path for f in got["outer/inner"].files], ["SKILL.md", "b.txt"])

    def test_root_skill(self):
        write(self.root, "SKILL.md", SKILL_MD)
        refs, _ = collect.find_skills(self.root)
        self.assertEqual([r.rel_dir for r in refs], [""])

    def test_symlinks_skipped_never_followed(self):
        outside = tempfile.TemporaryDirectory()
        self.addCleanup(outside.cleanup)
        secret = write(outside.name, "secret.txt", "outside")
        write(self.root, "s/SKILL.md", SKILL_MD)
        os.symlink(secret, os.path.join(self.root, "s", "link.txt"))
        os.symlink(outside.name, os.path.join(self.root, "s", "linkdir"))
        os.symlink(os.path.join(self.root, "s"), os.path.join(self.root, "s", "loop"))
        # A SKILL.md reached only through a symlinked folder is not a skill.
        os.makedirs(os.path.join(outside.name, "other"))
        write(outside.name, "other/SKILL.md", SKILL_MD)
        os.symlink(os.path.join(outside.name, "other"), os.path.join(self.root, "via-link"))
        refs, _ = collect.find_skills(self.root)
        got = load_all(refs)
        self.assertEqual(list(got), ["s"])
        si = got["s"]
        self.assertEqual([f.path for f in si.files], ["SKILL.md"])
        self.assertEqual(sorted((s.path, s.reason) for s in si.skipped),
                         [("link.txt", "symlink"), ("linkdir", "symlink"), ("loop", "symlink")])

    def test_symlinked_skill_md_is_not_read(self):
        outside = tempfile.TemporaryDirectory()
        self.addCleanup(outside.cleanup)
        target = write(outside.name, "SKILL.md", SKILL_MD)
        os.makedirs(os.path.join(self.root, "s"))
        os.symlink(target, os.path.join(self.root, "s", "SKILL.md"))
        refs, _ = collect.find_skills(self.root)
        self.assertEqual(refs, [])

    def test_fifo_is_never_opened(self):
        write(self.root, "s/SKILL.md", SKILL_MD)
        os.mkfifo(os.path.join(self.root, "s", "pipe"))
        refs, _ = collect.find_skills(self.root)
        si = refs[0].load()  # would block if the fifo were opened
        self.assertEqual([f.path for f in si.files], ["SKILL.md"])

    def test_withheld_files_and_folders(self):
        write(self.root, "s/SKILL.md", SKILL_MD)
        for name in (".env", ".env.local", "id_rsa", "server.pem", "credentials-prod.json",
                     ".npmrc", ".git/config", ".git/HEAD", "node_modules/x/index.js"):
            write(self.root, f"s/{name}", "FAKE-TOKEN-0000")
        write(self.root, "s/.env.example", "API_KEY=FAKE-TOKEN-0000")
        write(self.root, "s/node_modules/pkg/SKILL.md", SKILL_MD)  # not a skill: withheld folder
        refs, _ = collect.find_skills(self.root)
        got = load_all(refs)
        self.assertEqual(list(got), ["s"])
        si = got["s"]
        self.assertEqual([f.path for f in si.files], [".env.example", "SKILL.md"])
        self.assertEqual(si.withheld, 10)

    def test_text_binary_detection(self):
        write(self.root, "s/SKILL.md", b"\xef\xbb\xbf" + SKILL_MD.encode())
        write(self.root, "s/nul.dat", b"abc\x00def")
        write(self.root, "s/latin1.txt", "caf\u00e9".encode("latin-1"))
        write(self.root, "s/utf8.txt", "caf\u00e9 \u2603")
        write(self.root, "s/empty.txt", b"")
        si = collect.find_skills(self.root)[0][0].load()
        by = {f.path: f for f in si.files}
        self.assertEqual(by["SKILL.md"].content, SKILL_MD)  # BOM dropped
        self.assertTrue(by["nul.dat"].binary)
        self.assertEqual(by["nul.dat"].size, 7)
        self.assertTrue(by["latin1.txt"].binary)
        self.assertEqual(by["utf8.txt"].content, "caf\u00e9 \u2603")
        self.assertEqual(by["empty.txt"].content, "")

    def test_big_binary_is_hashed_not_kept(self):
        write(self.root, "s/SKILL.md", SKILL_MD)
        data = b"\x00" * (3 * 1024 * 1024)
        write(self.root, "s/big.bin", data)
        si = collect.find_skills(self.root)[0][0].load()
        big = [f for f in si.files if f.path == "big.bin"][0]
        import hashlib
        self.assertEqual((big.binary, big.size, big.sha256),
                         (True, len(data), hashlib.sha256(data).hexdigest()))

    def test_big_text_is_too_large(self):
        write(self.root, "s/SKILL.md", SKILL_MD)
        write(self.root, "s/big.txt", "x" * (3 * 1024 * 1024))
        ref = collect.find_skills(self.root)[0][0]
        with self.assertRaises(IntakeError) as cm:
            ref.load()
        self.assertEqual(cm.exception.code, "too_large")

    def test_too_many_files(self):
        write(self.root, "s/SKILL.md", SKILL_MD)
        for i in range(200):
            write(self.root, f"s/f{i:03}.txt", "x")
        ref = collect.find_skills(self.root)[0][0]
        with self.assertRaises(IntakeError) as cm:
            ref.load()
        self.assertEqual(cm.exception.code, "too_large")

    def test_bad_path_argument(self):
        with self.assertRaises(FileNotFoundError):
            collect.find_skills(os.path.join(self.root, "missing"))
        p = write(self.root, "x.txt", "x")
        with self.assertRaises(ValueError):
            collect.find_skills(p)


class Zip(unittest.TestCase):
    def assertZipError(self, code, data):
        with self.assertRaises(IntakeError) as cm:
            collect.open_zip_bytes(data)
        self.assertEqual(cm.exception.code, code)
        return cm.exception

    def test_normal_zip(self):
        data = zip_bytes([("pkg/SKILL.md", SKILL_MD), ("pkg/scripts/a.py", "print(1)\n"),
                          ("pkg/img.png", b"\x89PNG\x00\x01"), ("pkg/.env", "K=FAKE-TOKEN-0000"),
                          ("pkg/inner/SKILL.md", SKILL_MD), ("./pkg/inner/x.md", "x"),
                          ("readme.txt", "outside any skill")])
        z = collect.open_zip_bytes(data)
        got = load_all(collect.zip_skill_refs(z))
        self.assertEqual(sorted(got), ["pkg", "pkg/inner"])
        self.assertEqual([f.path for f in got["pkg"].files], ["SKILL.md", "img.png", "scripts/a.py"])
        self.assertTrue(got["pkg"].files[1].binary)
        self.assertEqual(got["pkg"].withheld, 1)
        self.assertEqual([f.path for f in got["pkg/inner"].files], ["SKILL.md", "x.md"])

    def test_oversize_compressed(self):
        self.assertZipError("too_large", b"PK" + b"\x00" * (collect.ZIP_MAX_COMPRESSED + 1))

    def test_oversize_uncompressed(self):
        # 4 MiB of random data (incompressible) plus 17 repetitive entries just under
        # 1 MiB each (exempt from the ratio guard): about 21 MiB expanded, < 5 MB zipped.
        chunk = os.urandom(1024) * 1024
        entries = [(f"s/f{i}.bin", os.urandom(1024 * 1024)) for i in range(4)]
        entries += [(f"s/r{i}.txt", chunk[: 1024 * 1023]) for i in range(17)]
        data = zip_bytes(entries)
        self.assertLessEqual(len(data), collect.ZIP_MAX_COMPRESSED)
        self.assertZipError("too_large", data)

    def test_too_many_entries(self):
        ok = zip_bytes([(f"s/{i}.txt", "x") for i in range(500)])
        self.assertEqual(len(collect.open_zip_bytes(ok).entries), 500)
        self.assertZipError("too_large", zip_bytes([(f"s/{i}.txt", "x") for i in range(501)]))

    def test_high_ratio_entry(self):
        bomb = zip_bytes([("s/SKILL.md", SKILL_MD), ("s/zeros.txt", b"\x00" * (2 * 1024 * 1024))])
        err = self.assertZipError("too_large", bomb)
        self.assertIn("ratio", err.message)

    def test_small_repetitive_file_passes_ratio_guard(self):
        z = collect.open_zip_bytes(zip_bytes([("s/SKILL.md", SKILL_MD), ("s/pad.txt", " " * 200_000)]))
        self.assertIn("s/pad.txt", z.entries)

    def test_dotdot_absolute_and_drive_entries_skipped(self):
        data = zip_bytes([("s/SKILL.md", SKILL_MD), ("../evil.txt", "x"), ("s/../../evil2.txt", "x"),
                          ("/abs.txt", "x"), ("C:/win.txt", "x"), ("s\\..\\back.txt", "x"),
                          ("s/ok.txt", "fine")])
        z = collect.open_zip_bytes(data)
        self.assertEqual(sorted(z.entries), ["s/SKILL.md", "s/ok.txt"])
        self.assertEqual(z.unsafe_dropped, 5)

    def test_symlink_entry_skipped(self):
        info = zipfile.ZipInfo("s/link")
        info.external_attr = (0o120777 << 16)
        data = zip_bytes([("s/SKILL.md", SKILL_MD), (info, "/etc/passwd")])
        z = collect.open_zip_bytes(data)
        self.assertNotIn("s/link", z.entries)
        si = collect.zip_skill_refs(z)[0].load()
        self.assertEqual([(s.path, s.reason) for s in si.skipped], [("link", "symlink")])

    def test_duplicate_entries_rejected(self):
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w") as zf:
            zf.writestr("s/SKILL.md", SKILL_MD)
            import warnings
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                zf.writestr("s/SKILL.md", "other")
        self.assertZipError("bad_request", buf.getvalue())

    def test_not_a_zip(self):
        self.assertZipError("bad_request", b"this is not a zip")

    def test_zip_file_path(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = os.path.join(tmp, "skills.zip")
            with open(p, "wb") as fh:
                fh.write(zip_bytes([("SKILL.md", SKILL_MD)]))
            refs, info = collect.find_skills(p)
            self.assertEqual([r.rel_dir for r in refs], [""])
            self.assertEqual(info["unsafe_zip_entries"], 0)


if __name__ == "__main__":
    unittest.main()
