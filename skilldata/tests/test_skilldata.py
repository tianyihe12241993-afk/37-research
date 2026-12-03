"""Unit tests (no network). Run from 37-research/: python3 -m unittest discover -s skilldata/tests -t ."""
import io
import json
import os
import stat
import tempfile
import unittest
import urllib.error
import zipfile

from skilldata import clawhub, paths, polite, registry, safearchive, uid, views


class FakeResp:
    def __init__(self, status, body, headers=None):
        self.status, self._body, self.headers = status, body, headers or {}

    def read(self, n=-1):
        return self._body if n < 0 else self._body[:n]

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


def http_error(code, body=b"", headers=None):
    return urllib.error.HTTPError("http://x", code, "err", headers or {}, io.BytesIO(body))


class FakeOpener:
    """Returns/raises a scripted sequence; records requests."""

    def __init__(self, script):
        self.script, self.reqs = list(script), []

    def __call__(self, req, timeout=None):
        self.reqs.append(req)
        item = self.script.pop(0)
        if isinstance(item, Exception):
            raise item
        return item


def _w(p, b):
    with open(p, "wb") as f:
        f.write(b)


class NoLimiter:
    def wait(self):
        pass


def client(script, **kw):
    sleeps = []
    op = FakeOpener(script)
    c = polite.Client("https://example.invalid", limiter=NoLimiter(), opener=op, sleep=sleeps.append,
                      log=lambda m: None, **kw)
    return c, op, sleeps


class TestPolite(unittest.TestCase):
    def test_user_agent_generic(self):
        c, op, _ = client([FakeResp(200, b"{}")])
        c.get("/a")
        self.assertEqual(op.reqs[0].get_header("User-agent"), "research-crawler/0.1")

    def test_retry_after_on_429_then_ok(self):
        c, op, sleeps = client([http_error(429, headers={"Retry-After": "7"}), FakeResp(200, b"ok")])
        st, _, body = c.get("/a")
        self.assertEqual((st, body), (200, b"ok"))
        self.assertTrue(7 <= sleeps[0] <= 8)

    def test_backoff_grows_on_5xx_and_gives_up(self):
        c, op, sleeps = client([http_error(503)] * 4, tries=4)
        st, _, _ = c.get("/a")
        self.assertEqual(st, -1)
        self.assertEqual(len(sleeps), 4)
        self.assertTrue(sleeps[1] > sleeps[0] and sleeps[2] > sleeps[1])

    def test_html_403_blocks(self):
        c, _, _ = client([http_error(403, b"<html>captcha</html>")])
        with self.assertRaises(polite.Blocked):
            c.get("/a")

    def test_repeated_json_403_blocks(self):
        c, _, _ = client([http_error(403, b'{"e":1}')] * 3, max_consecutive_403=3)
        self.assertEqual(c.get("/a")[0], 403)
        self.assertEqual(c.get("/b")[0], 403)
        with self.assertRaises(polite.Blocked):
            c.get("/c")

    def test_403_count_resets(self):
        c, _, _ = client([http_error(403, b"{}"), FakeResp(200, b""), http_error(403, b"{}")], max_consecutive_403=2)
        c.get("/a"); c.get("/b"); self.assertEqual(c.get("/c")[0], 403)

    def test_404_returned_not_retried(self):
        c, op, _ = client([http_error(404, b"nf")])
        self.assertEqual(c.get("/a")[0], 404)
        self.assertEqual(len(op.reqs), 1)

    def test_rate_limiter_spacing(self):
        t = [0.0]
        slept = []

        def clock():
            return t[0]

        def sleep(s):
            slept.append(s)
            t[0] += s
        rl = polite.RateLimiter(1.0, 0.0, clock=clock, sleep=sleep)
        rl.wait(); rl.wait(); rl.wait()
        self.assertEqual(slept, [1.0, 1.0])


def make_zip(entries):
    """entries: list of (name, bytes, mode or None)."""
    b = io.BytesIO()
    with zipfile.ZipFile(b, "w") as z:
        for name, data, mode in entries:
            zi = zipfile.ZipInfo(name)
            if mode is not None:
                zi.external_attr = mode << 16
            z.writestr(zi, data)
    return b.getvalue()


def zipcrypto_zip(name, data, pwd):
    """Minimal stored ZIP with traditional PKWARE encryption (for tests only)."""
    import struct
    import zlib
    crc_table = [0] * 256
    for i in range(256):
        c = i
        for _ in range(8):
            c = (c >> 1) ^ 0xEDB88320 if c & 1 else c >> 1
        crc_table[i] = c
    k = [0x12345678, 0x23456789, 0x34567890]

    def upd(ch):
        k[0] = (k[0] >> 8) ^ crc_table[(k[0] ^ ch) & 0xFF]
        k[1] = ((k[1] + (k[0] & 0xFF)) * 134775813 + 1) & 0xFFFFFFFF
        k[2] = (k[2] >> 8) ^ crc_table[(k[2] ^ (k[1] >> 24)) & 0xFF]

    def enc(buf):
        out = bytearray()
        for ch in buf:
            t = (k[2] | 2) & 0xFFFF
            out.append(ch ^ (((t * (t ^ 1)) >> 8) & 0xFF))
            upd(ch)
        return bytes(out)
    for ch in pwd:
        upd(ch)
    crc = zlib.crc32(data) & 0xFFFFFFFF
    body = enc(bytes(11) + bytes([crc >> 24])) + enc(data)
    fn = name.encode()
    local = struct.pack("<4sHHHHHIIIHH", b"PK\x03\x04", 20, 1, 0, 0, 0, crc, len(body), len(data), len(fn), 0) + fn + body
    cent = struct.pack("<4sHHHHHHIIIHHHHHII", b"PK\x01\x02", 20, 20, 1, 0, 0, 0, crc, len(body), len(data),
                       len(fn), 0, 0, 0, 0, 0o100644 << 16, 0) + fn
    end = struct.pack("<4sHHHHIIH", b"PK\x05\x06", 0, 0, 1, 1, len(cent), len(local), 0)
    return local + cent + end


class TestSafeArchive(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.d = os.path.join(self.tmp.name, "out")
        os.makedirs(self.d)

    def tearDown(self):
        self.tmp.cleanup()

    def test_rejects_traversal_abs_symlink_and_keeps_text(self):
        z = make_zip([
            ("SKILL.md", b"# hi\n", 0o100755),
            ("../evil.txt", b"x", None),
            ("/abs.txt", b"x", None),
            ("a\\b.txt", b"x", None),
            ("link", b"/etc/passwd", 0o120777),
            ("bin/tool", b"\x7fELF\x02\x01", 0o100755),
            ("docs/", b"", 0o040755),
            ("docs/x.md", b"text", None),
        ])
        r = safearchive.extract_zip(z, self.d)
        written = sorted(f["path"] for f in r["text_files"])
        self.assertEqual(written, ["SKILL.md", "docs/x.md"])
        self.assertEqual([b["path"] for b in r["binary_files"]], ["bin/tool"])
        reasons = {s["path"]: s["reason"] for s in r["skipped"]}
        self.assertEqual(reasons["../evil.txt"], "dotdot")
        self.assertEqual(reasons["/abs.txt"], "abs-or-backslash")
        self.assertIn("non-regular", reasons["link"])
        self.assertFalse(os.path.exists(os.path.join(self.tmp.name, "evil.txt")))
        self.assertFalse(os.path.exists(os.path.join(self.d, "bin")))
        for root, _, files in os.walk(self.d):
            for f in files:
                m = os.stat(os.path.join(root, f)).st_mode
                self.assertFalse(m & (stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH), f)

    def test_size_and_count_limits(self):
        z = make_zip([("big.md", b"a" * 5000, None), ("s.md", b"b", None)])
        r = safearchive.extract_zip(z, self.d, max_file=1000)
        self.assertEqual([b["kind"] for b in r["binary_files"]], ["too-large"])
        self.assertEqual(len(r["binary_files"][0]["sha256"]), 64)
        r2 = safearchive.extract_zip(z, os.path.join(self.tmp.name, "o2"), max_count=1)
        self.assertEqual(r2["text_files"], [])

    def test_encrypted_zipcrypto(self):
        z = zipcrypto_zip("a.md", b"secret text", b"infected")
        r = safearchive.extract_zip(z, self.d)  # no password
        self.assertEqual(r["text_files"], [])
        self.assertEqual(r["encrypted"], 1)
        r = safearchive.extract_zip(z, os.path.join(self.tmp.name, "o3"), pwd=b"infected")
        self.assertEqual([f["path"] for f in r["text_files"]], ["a.md"])

    def test_tar(self):
        import tarfile
        b = io.BytesIO()
        with tarfile.open(fileobj=b, mode="w:gz") as t:
            for name, data in (("pkg/SKILL.md", b"hi"), ("pkg/../../x", b"y")):
                ti = tarfile.TarInfo(name)
                ti.size = len(data)
                t.addfile(ti, io.BytesIO(data))
            ti = tarfile.TarInfo("pkg/ln")
            ti.type = tarfile.SYMTYPE
            ti.linkname = "/etc"
            t.addfile(ti)
        r = safearchive.extract_tar(b.getvalue(), self.d)
        self.assertEqual([f["path"] for f in r["text_files"]], ["pkg/SKILL.md"])
        self.assertEqual(len(r["skipped"]), 2)


class TestUid(unittest.TestCase):
    def test_uid_order_independent_and_binary_records(self):
        a = uid.compute_uid([("a", "1"), ("b", "2")])
        self.assertEqual(a, uid.compute_uid([("b", "2"), ("a", "1")]))
        self.assertNotEqual(a, uid.compute_uid([("a", "2"), ("b", "1")]))
        with tempfile.TemporaryDirectory() as d:
            _w(os.path.join(d, "SKILL.md"), b"x")
            os.makedirs(os.path.join(d, ".git"))
            _w(os.path.join(d, ".git", "HEAD"), b"ignored")
            os.symlink("/etc/passwd", os.path.join(d, "ln"))
            s1 = uid.scan_dir(d)
            s2 = uid.scan_dir(d, extra_binaries=[{"path": "bin/x", "sha256": "ab" * 32, "size": 3}])
            self.assertEqual(s1["n_files"], 1)
            self.assertEqual(s1["n_symlinks"], 1)
            self.assertEqual(s2["n_binary"], 1)
            self.assertNotEqual(s1["uid"], s2["uid"])
            import hashlib
            want = hashlib.sha256(("SKILL.md\0" + hashlib.sha256(b"x").hexdigest() + "\n").encode()).hexdigest()
            self.assertEqual(s1["uid"], want)

    def test_hash_classify_split_utf8(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "f")
            _w(p, ("a" * 9 + "한").encode() * 3)
            self.assertEqual(uid.hash_classify_file(p, chunk=10)[2], "text")
            _w(p, b"abc\xff")
            self.assertEqual(uid.hash_classify_file(p)[2], "binary")


class TestRegistry(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.con = registry.connect(os.path.join(self.tmp.name, "r.db"))

    def tearDown(self):
        self.con.close()
        self.tmp.cleanup()

    def row(self, ref, u, tier="A", label="benign_assumed", src="github:o/r", seen="2026-01-01"):
        return {"skill_uid": u, "source_id": src, "source_ref": ref, "store_path": f"raw/{ref}", "tier": tier,
                "label": label, "label_source": "t", "first_seen_utc": seen}

    def test_idempotent_upsert_and_dups(self):
        registry.upsert_skill(self.con, self.row("a", "u1"))
        registry.upsert_skill(self.con, self.row("a", "u1"))
        registry.upsert_skill(self.con, self.row("b", "u1", seen="2026-02-01"))
        rows = self.con.execute("SELECT source_ref, dup_of, first_seen_utc FROM skills ORDER BY id").fetchall()
        self.assertEqual(len(rows), 2)
        self.assertEqual([r["dup_of"] for r in rows], [None, "u1"])
        # first_seen kept on update
        registry.upsert_skill(self.con, self.row("a", "u1", seen="2027-01-01"))
        self.assertEqual(self.con.execute("SELECT first_seen_utc FROM skills WHERE source_ref='a'").fetchone()[0],
                         "2026-01-01")
        self.assertEqual(registry.recompute_dups(self.con), 1)

    def test_bad_values_rejected(self):
        with self.assertRaises(ValueError):
            registry.upsert_skill(self.con, self.row("a", "u", tier="Z"))
        with self.assertRaises(ValueError):
            registry.upsert_skill(self.con, self.row("a", "u", label="evil"))

    def test_schema_version(self):
        self.assertEqual(self.con.execute("SELECT value FROM meta WHERE key='schema_version'").fetchone()[0],
                         str(registry.SCHEMA_VERSION))

    def test_attempt_tries(self):
        registry.record_attempt(self.con, "clawhub", "o/s@1", "http--1", False)
        registry.record_attempt(self.con, "clawhub", "o/s@1", "http--1", False)
        self.assertEqual(self.con.execute("SELECT tries FROM fetch_attempts").fetchone()[0], 2)

    def test_split_by_source_no_overlap(self):
        for i in range(6):
            for j in range(5):
                registry.upsert_skill(self.con, self.row(f"r{i}/{j}", f"u{i}-{j}", src=f"github:o/r{i}"))
        rows = views._dedup(views._rows(self.con, "1=1"))
        cal, test, cs, ts = views.split_by_source(rows)
        self.assertFalse(set(cs) & set(ts))
        self.assertEqual(len(cal) + len(test), 30)
        self.assertFalse({r["skill_uid"] for r in cal} & {r["skill_uid"] for r in test})
        self.assertGreaterEqual(len(cal), 15)

    def test_split_keep_previous_sides(self):
        for i in range(4):
            for j in range(5):
                registry.upsert_skill(self.con, self.row(f"r{i}/{j}", f"u{i}-{j}", src=f"github:o/r{i}"))
        rows = views._dedup(views._rows(self.con, "1=1"))
        _, _, cs0, ts0 = views.split_by_source(rows)
        for i in range(4, 12):
            for j in range(5):
                registry.upsert_skill(self.con, self.row(f"r{i}/{j}", f"u{i}-{j}", src=f"github:o/r{i}"))
        rows = views._dedup(views._rows(self.con, "1=1"))
        cal, test, cs, ts = views.split_by_source(rows, keep={"calibration_sources": cs0, "test_sources": ts0})
        self.assertTrue(set(cs0) <= set(cs) and set(ts0) <= set(ts))
        self.assertFalse(set(cs) & set(ts))
        self.assertEqual(len(cal) + len(test), 60)
        self.assertGreaterEqual(len(cal), 30)
        # no keep = same as before this option existed
        self.assertEqual(views.split_by_source(rows)[2:], views.split_by_source(rows, keep=None)[2:])


class TestClawhub(unittest.TestCase):
    def test_tag_and_label(self):
        self.assertEqual(clawhub.tag_of("bob", "x-1"), "bob__x-1")
        t = clawhub.tag_of("bob", "a/b")
        self.assertTrue(t.startswith("bob__a_b~") and len(t) == len("bob__a_b~") + 8)
        self.assertEqual(clawhub.label_of({"security": {"status": "suspicious", "llm_verdict": "suspicious"}}),
                         ("flagged", "clawscan:suspicious"))
        self.assertEqual(clawhub.label_of({"security": {"status": "clean", "llm_verdict": "benign"}}),
                         ("unknown", "clawscan:benign"))

    def test_fetch_one_zip_and_handoff(self):
        with tempfile.TemporaryDirectory() as d:
            os.environ["SKILLDATA_STORE"] = d
            try:
                z = make_zip([("SKILL.md", b"hello", None), ("x.bin", b"\x00\x01", None)])
                vj = json.dumps({"version": {"files": [{"path": "SKILL.md", "sha256": "0" * 64}],
                                             "security": {"status": "clean", "scanners": {"llm": {"verdict": "benign"}}}}}).encode()
                c, op, _ = client([FakeResp(200, vj), FakeResp(200, z, {"Content-Type": "application/zip"})])
                it = {"ownerHandle": "o", "slug": "s", "latestVersion": {"version": "1.0.0"}}
                rec = clawhub.fetch_one(c, it)
                self.assertEqual(rec["outcome"], "ok")
                self.assertEqual(rec["sha_mismatch"], 1)
                self.assertTrue(os.path.isfile(os.path.join(d, "raw/clawhub/skills/o__s/1.0.0/SKILL.md")))
                self.assertFalse(os.path.exists(os.path.join(d, "raw/clawhub/skills/o__s/1.0.0/x.bin")))
                self.assertEqual(len(op.reqs), 2)  # clean => no detail call
                hj = json.dumps({"sourceRef": "public-github", "repo": "o/r"}).encode()
                vj2 = json.dumps({"version": {"security": {"status": "suspicious"}}}).encode()
                c, op, _ = client([FakeResp(200, vj2), FakeResp(200, b"{}"),
                                   FakeResp(200, hj, {"Content-Type": "application/json"})])
                rec = clawhub.fetch_one(c, it)
                self.assertEqual(rec["outcome"], "github_handoff")
                self.assertTrue(rec["terminal"])
                self.assertEqual(len(op.reqs), 3)
            finally:
                os.environ.pop("SKILLDATA_STORE", None)


if __name__ == "__main__":
    unittest.main()
