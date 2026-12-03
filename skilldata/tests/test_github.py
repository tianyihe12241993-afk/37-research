"""GitHub clone + register tests on a local toy repo (no network). Needs git on PATH."""
import json
import os
import subprocess
import tempfile
import unittest

from skilldata import github, registry, uid


def _run(args, cwd):
    subprocess.run(args, cwd=cwd, check=True, capture_output=True)


class TestGithub(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        t = self.tmp.name
        self.old_env = os.environ.get("SKILLDATA_STORE")
        os.environ["SKILLDATA_STORE"] = os.path.join(t, "store")
        self.old_man, self.old_cand = github.MANIFEST, github.CANDIDATES
        github.MANIFEST = os.path.join(t, "no_manifest.csv")
        github.CANDIDATES = os.path.join(t, "candidates.csv")
        with open(github.CANDIDATES, "w") as f:
            f.write("owner,repo,license\no,r,NOASSERTION\no,s,MIT\n")
        src = self.src = os.path.join(t, "src")
        os.makedirs(os.path.join(src, "a", "s 1", "inner"))
        os.makedirs(os.path.join(src, "b"))
        with open(os.path.join(src, "a", "s 1", "SKILL.md"), "w") as f:
            f.write("---\nname: s1\n---\n")
        with open(os.path.join(src, "a", "s 1", "big*.bin"), "wb") as f:
            f.write(b"\x00" * (github.MAX_BLOB + 10))
        with open(os.path.join(src, "a", "s 1", "inner", "SKILL.md"), "w") as f:
            f.write("inner\n")
        with open(os.path.join(src, "a", "s 1", "inner", "huge.dat"), "wb") as f:
            f.write(b"\x01" * (github.MAX_BLOB + 20))
        with open(os.path.join(src, "b", "SKILL.md"), "w") as f:
            f.write("b\n")
        _run(["git", "init", "-q", "-b", "main"], src)
        _run(["git", "config", "uploadpack.allowFilter", "true"], src)
        _run(["git", "add", "-A"], src)
        _run(["git", "-c", "user.email=t@t.invalid", "-c", "user.name=t", "commit", "-qm", "i"], src)
        self.con = registry.connect(os.path.join(t, "r.db"))
        self.lst = os.path.join(t, "list.txt")
        with open(self.lst, "w") as f:
            f.write("o/r official  # comment\no/missing community\n")

    def tearDown(self):
        self.con.close()
        github.MANIFEST, github.CANDIDATES = self.old_man, self.old_cand
        if self.old_env is None:
            os.environ.pop("SKILLDATA_STORE", None)
        else:
            os.environ["SKILLDATA_STORE"] = self.old_env
        self.tmp.cleanup()

    def url_of(self, repo):
        return "file://" + (self.src if repo == "o/r" else os.path.join(self.tmp.name, "nope"))

    def test_sparse_pattern_escapes(self):
        self.assertEqual(github.sparse_pattern("a/s 1/big*.bin"), "!/a/s\\ 1/big\\*.bin")
        self.assertEqual(github.sparse_pattern("x/[y]?#!"), "!/x/\\[y]\\?\\#\\!")
        with self.assertRaises(ValueError):
            github.sparse_pattern("a\nb")

    def test_partial_clone_register_and_failure(self):
        logs = []
        ok, err = github.register(self.lst, fetch=True, con=self.con, log=logs.append, jobs=2, load_max=0,
                                  url_of=self.url_of)
        self.assertEqual((ok, err), (3, 1))
        d = github.repo_dir("o/r")
        # files over the cap are not on disk, smaller ones are; failed clone leaves nothing
        self.assertFalse(os.path.exists(os.path.join(d, "a", "s 1", "big*.bin")))
        self.assertFalse(os.path.exists(os.path.join(d, "a", "s 1", "inner", "huge.dat")))
        self.assertTrue(os.path.isfile(os.path.join(d, "b", "SKILL.md")))
        self.assertFalse(os.path.exists(github.repo_dir("o/missing")))
        sk = {s["path"] for s in github.load_skipped(d)}
        self.assertEqual(sk, {"a/s 1/big*.bin", "a/s 1/inner/huge.dat"})
        rows = {r["source_ref"].split(":", 1)[1]: r for r in self.con.execute("SELECT * FROM skills")}
        self.assertEqual(set(rows), {"a/s 1", "a/s 1/inner", "b"})
        r = rows["a/s 1"]
        self.assertEqual((r["tier"], r["label"], r["license"], r["use_policy"]),
                         ("A", "benign_assumed", "NOASSERTION", "no-redistribution"))
        self.assertEqual(json.loads(r["extra"])["over_2mb_not_fetched"], 1)  # inner's file stays with inner
        oid = [e["git_oid"] for e in github.load_skipped(d) if e["path"] == "a/s 1/big*.bin"][0]
        md_sha = uid.sha256_file(os.path.join(d, "a", "s 1", "SKILL.md"))[0]
        self.assertEqual(r["skill_uid"], uid.compute_uid([("SKILL.md", md_sha), ("big*.bin", "git:" + oid)]))
        src_sha = self.con.execute("SELECT notes FROM sources WHERE source_id='github:o/r'").fetchone()[0]
        head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=self.src, capture_output=True, text=True).stdout.strip()
        self.assertEqual(json.loads(src_sha)["commit"], head)
        att = self.con.execute("SELECT item_ref, outcome FROM fetch_attempts").fetchall()
        self.assertEqual([a["item_ref"] for a in att], ["o/missing"])
        st = subprocess.run(["git", "status", "--porcelain"], cwd=d, capture_output=True, text=True).stdout
        self.assertEqual(st, "")
        # second run: nothing changed, nothing written
        ok2, _ = github.register(self.lst, fetch=True, con=self.con, log=logs.append, jobs=1, load_max=0,
                                 url_of=self.url_of)
        self.assertEqual(ok2, 0)

    def test_licence_fallback(self):
        self.assertEqual(github.license_of({}, {"license": ""}), ("none stated", "no-redistribution"))
        self.assertEqual(github.license_of({}, {"license": "MIT"}), ("MIT", "ok"))
        self.assertEqual(github.license_of({}, None), ("unknown", "ok"))
        self.assertEqual(github.license_of({"license_spdx_github_api": "MIT"}, {"license": ""}), ("MIT", "ok"))

    def test_wait_for_load(self):
        loads, sleeps = [25.0, 25.0, 21.0, 3.0], []
        github.wait_for_load(20.0, log=lambda m: None, sleep=sleeps.append,
                             loadavg=lambda: (loads.pop(0) if len(loads) > 1 else loads[0], 0, 0))
        self.assertGreaterEqual(len(sleeps), 2)


if __name__ == "__main__":
    unittest.main()
