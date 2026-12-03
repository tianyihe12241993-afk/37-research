"""Registry = store/registry/skills.db (SQLite). Spec section 2.

skills: one row per skill version, unique on (source_id, source_ref).
sources: one row per source (repo, ClawHub, dataset, or a pointer recorded for later).
fetch_runs: one row per collection run.
fetch_attempts: per-item outcome of items that did NOT produce a skills row
  (GitHub handoff, 403/404/410, errors) so resumable collectors know what is done.
dup_of: NULL on the first-seen row of a skill_uid (ordered by first_seen_utc, id);
  on every later row with the same content it holds that skill_uid.
"""
import json
import os
import sqlite3

from . import paths

SCHEMA_VERSION = 1

DDL = """
CREATE TABLE IF NOT EXISTS meta (key TEXT PRIMARY KEY, value TEXT);
CREATE TABLE IF NOT EXISTS sources (
  source_id TEXT PRIMARY KEY, kind TEXT, url TEXT, tier TEXT, license TEXT, use_policy TEXT,
  fetched_utc TEXT, store_path TEXT, notes TEXT, updated_utc TEXT);
CREATE TABLE IF NOT EXISTS skills (
  id INTEGER PRIMARY KEY,
  skill_uid TEXT NOT NULL, source_id TEXT NOT NULL, source_ref TEXT NOT NULL, store_path TEXT,
  tier TEXT, label TEXT, label_source TEXT, family TEXT, license TEXT, use_policy TEXT,
  first_seen_utc TEXT, published_utc TEXT, n_files INTEGER, n_bytes INTEGER, n_binary INTEGER,
  dup_of TEXT, gone_utc TEXT, name TEXT, extra TEXT, updated_utc TEXT,
  UNIQUE (source_id, source_ref));
CREATE INDEX IF NOT EXISTS skills_uid ON skills (skill_uid);
CREATE INDEX IF NOT EXISTS skills_tier_label ON skills (tier, label);
CREATE INDEX IF NOT EXISTS skills_source ON skills (source_id);
CREATE TABLE IF NOT EXISTS fetch_runs (
  run_id INTEGER PRIMARY KEY, kind TEXT, source_id TEXT, started_utc TEXT, ended_utc TEXT,
  status TEXT, n_ok INTEGER DEFAULT 0, n_err INTEGER DEFAULT 0, n_skip INTEGER DEFAULT 0,
  pid INTEGER, args TEXT, notes TEXT);
CREATE TABLE IF NOT EXISTS fetch_attempts (
  source_id TEXT NOT NULL, item_ref TEXT NOT NULL, outcome TEXT, terminal INTEGER, detail TEXT,
  utc TEXT, run_id INTEGER, tries INTEGER DEFAULT 1, PRIMARY KEY (source_id, item_ref));
"""

SKILL_COLS = ["skill_uid", "source_id", "source_ref", "store_path", "tier", "label", "label_source",
              "family", "license", "use_policy", "first_seen_utc", "published_utc", "n_files", "n_bytes",
              "n_binary", "gone_utc", "name", "extra"]
TIERS = {"A", "B", "C", "M", "H"}
LABELS = {"benign_assumed", "unknown", "flagged", "malicious", "benign_by_dataset", "other"}
POLICIES = {"ok", "internal-eval-only", "no-redistribution"}


def connect(db=None):
    db = db or paths.registry_db()
    os.makedirs(os.path.dirname(db), exist_ok=True)
    con = sqlite3.connect(db, timeout=60)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA journal_mode=WAL")
    con.execute("PRAGMA busy_timeout=60000")
    con.executescript(DDL)
    cur = con.execute("SELECT value FROM meta WHERE key='schema_version'").fetchone()
    if cur is None:
        con.execute("INSERT INTO meta VALUES ('schema_version', ?)", (str(SCHEMA_VERSION),))
        con.commit()
    elif int(cur[0]) > SCHEMA_VERSION:
        raise RuntimeError(f"registry schema {cur[0]} is newer than this code ({SCHEMA_VERSION})")
    return con


def _check(row):
    if row.get("tier") not in TIERS:
        raise ValueError(f"bad tier {row.get('tier')!r}")
    if row.get("label") not in LABELS:
        raise ValueError(f"bad label {row.get('label')!r}")
    if row.get("use_policy") and row["use_policy"] not in POLICIES:
        raise ValueError(f"bad use_policy {row['use_policy']!r}")
    for k in ("skill_uid", "source_id", "source_ref"):
        if not row.get(k):
            raise ValueError(f"missing {k}")


def upsert_skill(con, row, commit=True):
    """Insert or update by (source_id, source_ref). Keeps the original first_seen_utc.
    Sets dup_of against an earlier row with the same skill_uid. Returns the row id."""
    row = dict(row)
    _check(row)
    if isinstance(row.get("extra"), (dict, list)):
        row["extra"] = json.dumps(row["extra"], ensure_ascii=False, sort_keys=True)
    row.setdefault("first_seen_utc", paths.now())
    vals = [row.get(c) for c in SKILL_COLS]
    upd = ", ".join(f"{c}=excluded.{c}" for c in SKILL_COLS if c not in ("first_seen_utc", "source_id", "source_ref"))
    con.execute(
        f"INSERT INTO skills ({', '.join(SKILL_COLS)}, updated_utc) VALUES ({', '.join('?' * len(SKILL_COLS))}, ?) "
        f"ON CONFLICT(source_id, source_ref) DO UPDATE SET {upd}, updated_utc=excluded.updated_utc",
        vals + [paths.now()])
    r = con.execute("SELECT id, skill_uid, first_seen_utc FROM skills WHERE source_id=? AND source_ref=?",
                    (row["source_id"], row["source_ref"])).fetchone()
    first = con.execute("SELECT id FROM skills WHERE skill_uid=? ORDER BY first_seen_utc, id LIMIT 1",
                        (r["skill_uid"],)).fetchone()
    con.execute("UPDATE skills SET dup_of=? WHERE id=?", (None if first["id"] == r["id"] else r["skill_uid"], r["id"]))
    if commit:
        con.commit()
    return r["id"]


def recompute_dups(con):
    """Reset dup_of for every row (first-seen row of each uid = NULL). Returns #duplicate rows."""
    con.execute("UPDATE skills SET dup_of = skill_uid")
    con.execute("""UPDATE skills SET dup_of = NULL WHERE id IN (
        SELECT id FROM (SELECT id, ROW_NUMBER() OVER (PARTITION BY skill_uid ORDER BY first_seen_utc, id) rn
                        FROM skills) WHERE rn = 1)""")
    con.commit()
    return con.execute("SELECT COUNT(*) FROM skills WHERE dup_of IS NOT NULL").fetchone()[0]


def upsert_source(con, source_id, commit=True, **kw):
    cols = ["kind", "url", "tier", "license", "use_policy", "fetched_utc", "store_path", "notes"]
    if isinstance(kw.get("notes"), (dict, list)):
        kw["notes"] = json.dumps(kw["notes"], ensure_ascii=False, sort_keys=True)
    existing = con.execute("SELECT * FROM sources WHERE source_id=?", (source_id,)).fetchone()
    if existing is None:
        con.execute(f"INSERT INTO sources (source_id, {', '.join(cols)}, updated_utc) VALUES (?, {', '.join('?' * len(cols))}, ?)",
                    [source_id] + [kw.get(c) for c in cols] + [paths.now()])
    else:
        sets = [(c, kw[c]) for c in cols if c in kw]
        if sets:
            con.execute(f"UPDATE sources SET {', '.join(c + '=?' for c, _ in sets)}, updated_utc=? WHERE source_id=?",
                        [v for _, v in sets] + [paths.now(), source_id])
    if commit:
        con.commit()


def start_run(con, kind, source_id, args=""):
    cur = con.execute("INSERT INTO fetch_runs (kind, source_id, started_utc, status, pid, args) VALUES (?,?,?,?,?,?)",
                      (kind, source_id, paths.now(), "running", os.getpid(), args))
    con.commit()
    return cur.lastrowid


def end_run(con, run_id, status, n_ok=None, n_err=None, n_skip=None, notes=None):
    sets, vals = ["ended_utc=?", "status=?"], [paths.now(), status]
    for k, v in (("n_ok", n_ok), ("n_err", n_err), ("n_skip", n_skip), ("notes", notes)):
        if v is not None:
            sets.append(f"{k}=?")
            vals.append(v if not isinstance(v, (dict, list)) else json.dumps(v))
    con.execute(f"UPDATE fetch_runs SET {', '.join(sets)} WHERE run_id=?", vals + [run_id])
    con.commit()


def bump_run(con, run_id, ok=0, err=0, skip=0, commit=False):
    con.execute("UPDATE fetch_runs SET n_ok=n_ok+?, n_err=n_err+?, n_skip=n_skip+? WHERE run_id=?",
                (ok, err, skip, run_id))
    if commit:
        con.commit()


def record_attempt(con, source_id, item_ref, outcome, terminal, detail=None, run_id=None, commit=True):
    if isinstance(detail, (dict, list)):
        detail = json.dumps(detail, ensure_ascii=False, sort_keys=True)
    con.execute("""INSERT INTO fetch_attempts (source_id, item_ref, outcome, terminal, detail, utc, run_id)
                   VALUES (?,?,?,?,?,?,?)
                   ON CONFLICT(source_id, item_ref) DO UPDATE SET outcome=excluded.outcome,
                     terminal=excluded.terminal, detail=excluded.detail, utc=excluded.utc,
                     run_id=excluded.run_id, tries=fetch_attempts.tries+1""",
                (source_id, item_ref, outcome, 1 if terminal else 0, detail, paths.now(), run_id))
    if commit:
        con.commit()


def counts(con):
    out = {"by_tier_label": {}, "dups": 0, "total": 0}
    for r in con.execute("SELECT tier, label, COUNT(*) n, SUM(dup_of IS NOT NULL) d FROM skills GROUP BY tier, label"):
        out["by_tier_label"][f"{r['tier']}/{r['label']}"] = {"rows": r["n"], "dups": r["d"]}
        out["total"] += r["n"]
        out["dups"] += r["d"]
    return out
