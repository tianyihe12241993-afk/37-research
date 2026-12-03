"""Dataset helpers (no network, no real dataset). Run: python3 -m unittest discover -s skilldata/tests -t ."""
import io
import os
import stat
import tempfile
import unittest
import zipfile

from skilldata import datasets, itemize, registry


DS = {"id": "SX", "license": "MIT", "use_policy": "internal-eval-only"}


class TestItemize(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.old = os.environ.get("SKILLDATA_STORE")
        os.environ["SKILLDATA_STORE"] = self.tmp.name
        self.root = os.path.join(self.tmp.name, "quarantine", "SX")
        os.makedirs(os.path.join(self.root, "files"))
        self.con = registry.connect(os.path.join(self.tmp.name, "r.db"))

    def tearDown(self):
        self.con.close()
        datasets.make_writable(self.tmp.name)
        if self.old is None:
            os.environ.pop("SKILLDATA_STORE", None)
        else:
            os.environ["SKILLDATA_STORE"] = self.old
        self.tmp.cleanup()

    def test_map_label(self):
        self.assertEqual(itemize.map_label("Malicious"), "malicious")
        self.assertEqual(itemize.map_label("benign"), "benign_by_dataset")
        self.assertEqual(itemize.map_label("suspicious"), "other")
        self.assertEqual(itemize.map_label(None), "other")

    def test_materialize_and_add(self):
        c = itemize.Ctx(DS, self.root, {"fetched_utc": "2026-12-03T00:00:00Z"}, self.con)
        d = c.materialize("row/1", [("SKILL.md", "hello"), ("../evil.md", "x"), ("bin.dat", b"\x00\x01\x02")])
        self.assertTrue(os.path.isfile(os.path.join(d, "SKILL.md")))
        self.assertFalse(os.path.exists(os.path.join(self.root, "items", "evil.md")))
        self.assertFalse(os.path.exists(os.path.join(d, "bin.dat")))  # binaries never written
        c.add(d, "row1", "malicious", family="exfil")
        empty = c.materialize("row/2", [])
        c.add(empty, "row2", "benign")  # nothing to register
        st = c.stats()
        self.assertEqual((st["items"], st["no_text_rows"]), (1, 1))
        r = self.con.execute("select tier,label,label_source,use_policy,family,source_ref,store_path from skills").fetchone()
        self.assertEqual(tuple(r), ("M", "malicious", "dataset:SX:malicious", "internal-eval-only", "exfil",
                                    "SX:row1", "quarantine/SX/items/row/1"))

    def test_archive_text_only(self):
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w") as z:
            z.writestr("a/SKILL.md", "text")
            z.writestr("a/payload.bin", b"\x7fELF\x00\x00")
            z.writestr("../up.md", "x")
        tmp = os.path.join(self.tmp.name, "dl.zip")
        with open(tmp, "wb") as f:
            f.write(buf.getvalue())
        res = []
        datasets.handle_binary_download(tmp, "data/x.zip", os.path.join(self.root, "files"), {}, res, "h", 1)
        dest = os.path.join(self.root, "files", "data", "x.zip.d")
        self.assertTrue(os.path.isfile(os.path.join(dest, "a", "SKILL.md")))
        self.assertFalse(os.path.exists(os.path.join(dest, "a", "payload.bin")))
        self.assertEqual((res[0]["kind"], res[0]["text_members"], res[0]["binary_members"]),
                         ("archive-extracted-not-kept", 1, 1))
        self.assertGreaterEqual(res[0]["skipped_members"], 1)

    def test_readonly(self):
        p = os.path.join(self.root, "files", "run.sh")
        with open(p, "w") as f:
            f.write("x")
        os.chmod(p, 0o755)
        os.symlink("/etc/passwd", os.path.join(self.root, "files", "link"))
        self.assertEqual(datasets.make_readonly(self.root), 1)
        chk = datasets.check_readonly(self.root)
        self.assertEqual(chk, {"dirs_not_0555": 0, "files_not_0444": 0, "exec_bits": 0, "symlinks": 0})
        self.assertEqual(stat.S_IMODE(os.stat(p).st_mode), 0o444)


class TestCatalog(unittest.TestCase):
    def test_catalog_fields(self):
        cat = datasets.load_catalog()
        ids = [d["id"] for d in cat]
        self.assertEqual(len(ids), len(set(ids)))
        for d in cat:
            for k in ("id", "name", "urls", "license", "use_policy", "quarantine", "fetch"):
                self.assertIn(k, d, d.get("id"))
            self.assertIn(d["use_policy"], registry.POLICIES)
            self.assertIn(d["fetch"]["method"], datasets.FETCHERS)


if __name__ == "__main__":
    unittest.main()
