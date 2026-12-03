"""ClawHub (https://clawhub.ai, public API, no auth) -> store/raw/clawhub -> registry.

Layout (one layout for every version; see store/README.md):
  raw/clawhub/skills/<tag>/<version>/        text files of that version (binaries not saved)
  raw/clawhub/meta/versions/<tag>/<version>.json   version detail API response (file list, ClawScan)
  raw/clawhub/meta/records/<tag>/<version>.json    our fetch record (binaries, skipped files, security)
  raw/clawhub/meta/details/<tag>.json        skill detail (moderation block), last fetch
  raw/clawhub/meta/lists/<YYYYMMDD>/skills.jsonl   list crawl (+ state.json)
  raw/clawhub/meta/run_20261202/             first run (5,000 selection) files, kept as they were
tag = <owner>__<slug> (characters outside [A-Za-z0-9._-] -> '_'; if that changed anything,
'~<8 hex of sha1(owner/slug)>' is appended so tags never collide).

source_id = clawhub; source_ref = <owner>/<slug>@<version>. Tier C. label = flagged when
ClawScan (version security status or LLM verdict) says suspicious/malicious, else unknown.
Done-set = registry rows + terminal fetch_attempts, so re-running continues.
"""
import datetime as dt
import hashlib
import json
import os
import re
import shutil
import sys
import time
import zipfile

from . import paths, registry, safearchive, uid
from .polite import Blocked, Client, RateLimiter

BASE = "https://clawhub.ai"
SOURCE_ID = "clawhub"
MAX_ZIP = 64 * 1024 * 1024
ROOT_REL = os.path.join("raw", "clawhub")
FLAG_VERDICTS = {"suspicious", "malicious"}
TERMINAL_HTTP = {400, 401, 403, 404, 410}
MAX_TRIES = 3


def root():
    return paths.sp(ROOT_REL)


def _safe(s, maxlen=100):
    s2 = re.sub(r"[^A-Za-z0-9._-]", "_", str(s or "_"))[:maxlen]
    return "_" if s2 in ("", ".", "..") else s2


def tag_of(owner, slug):
    t = f"{_safe(owner)}__{_safe(slug)}"
    if _safe(owner) != owner or _safe(slug) != slug:
        t += "~" + hashlib.sha1(f"{owner}/{slug}".encode()).hexdigest()[:8]
    return t


def ver_dir(version):
    return _safe(version or "noversion")


def ref_of(owner, slug, version):
    return f"{owner}/{slug}@{version or 'noversion'}"


def _wjson(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False)
    os.replace(tmp, path)


def label_of(rec):
    sec = rec.get("security") or {}
    mod = rec.get("moderation") or {}
    verdicts = [v for v in (sec.get("llm_verdict"), sec.get("status"), mod.get("verdict")) if v]
    flagged = [v for v in verdicts if v in FLAG_VERDICTS]
    if flagged or mod.get("isSuspicious"):
        v = "malicious" if "malicious" in flagged else "suspicious"
        return "flagged", f"clawscan:{v}"
    if sec.get("llm_verdict"):
        return "unknown", f"clawscan:{sec['llm_verdict']}"
    return "unknown", "tier-C"


def skill_row(rec, listing):
    owner, slug, version = rec["ownerHandle"], rec["slug"], rec.get("version")
    tag = rec.get("tag") or tag_of(owner, slug)
    d = os.path.join(root(), "skills", tag, ver_dir(version))
    s = uid.scan_dir(d, extra_binaries=rec.get("binaries") or [])
    label, lsrc = label_of(rec)
    lv = (listing or {}).get("latestVersion") or {}
    st = (listing or {}).get("stats") or {}
    lic = lv.get("license") if lv.get("version") == version else None
    sec = rec.get("security") or {}
    return {
        "skill_uid": s["uid"], "source_id": SOURCE_ID, "source_ref": ref_of(owner, slug, version),
        "store_path": paths.rel(d), "tier": "C", "label": label, "label_source": lsrc,
        "license": lic or (listing or {}).get("license"), "use_policy": "ok" if lic else "no-redistribution",
        "first_seen_utc": rec.get("fetched_at") or paths.now(),
        "published_utc": paths.iso_ms(lv.get("createdAt")) if lv.get("version") == version else None,
        "n_files": s["n_files"], "n_bytes": s["n_bytes"], "n_binary": s["n_binary"], "name": slug,
        "extra": {"owner": owner, "slug": slug, "version": version, "n_versions": st.get("versions"),
                  "skill_created_utc": paths.iso_ms((listing or {}).get("createdAt")),
                  "downloads": st.get("downloads"), "installs": st.get("installs"), "stars": st.get("stars"),
                  "security_status": sec.get("status"), "llm_verdict": sec.get("llm_verdict"),
                  "llm_confidence": sec.get("llm_confidence"), "skillspector": sec.get("skillspector"),
                  "moderation_verdict": (rec.get("moderation") or {}).get("verdict"),
                  "skipped_files": rec.get("skipped_files"), "sha_mismatch": rec.get("sha_mismatch"),
                  "zip_bytes": rec.get("zip_bytes"), "group": rec.get("group")},
    }


def record_handoff(con, rec, run_id=None):
    h = rec.get("handoff") or {}
    owner, slug = rec["ownerHandle"], rec["slug"]
    repo = h.get("repo")
    registry.upsert_source(con, f"clawhub-handoff:{owner}/{slug}", kind="github-pointer",
                           url=f"https://github.com/{repo}" if repo and "/" in str(repo) else repo, tier="C",
                           fetched_utc=rec.get("fetched_at"), notes={"via": "clawhub", "version": rec.get("version"),
                                                                     **{k: h.get(k) for k in ("sourceRef", "repo", "commit", "path")}},
                           commit=False)
    registry.record_attempt(con, SOURCE_ID, ref_of(owner, slug, rec.get("version")), "github_handoff", True,
                            detail=h, run_id=run_id, commit=False)


# ---------------------------------------------------------------- legacy (first run, 12-02)

def import_legacy(con=None, log=print):
    """Re-home the 12-02 run (meta/run_20261202) into the layout and register it. Idempotent."""
    con = con or registry.connect()
    base = root()
    run_dir = os.path.join(base, "meta", "run_20261202")
    listing = {}
    for line in open(os.path.join(run_dir, "skills.jsonl"), encoding="utf-8"):
        it = json.loads(line)
        listing[(it.get("ownerHandle"), it.get("slug"))] = it
    registry.upsert_source(con, SOURCE_ID, kind="registry", url=BASE, tier="C", license="per skill",
                           use_policy="ok", store_path=ROOT_REL, notes="public API, no auth; see API_NOTES.md",
                           commit=False)
    run = registry.start_run(con, "clawhub-import-legacy", SOURCE_ID, "meta/run_20261202/done.jsonl")
    n_ok = n_other = 0
    for line in open(os.path.join(run_dir, "done.jsonl"), encoding="utf-8"):
        rec = json.loads(line)
        owner, slug, version = rec["ownerHandle"], rec["slug"], rec.get("version")
        tag = f"{_safe(owner)}__{_safe(slug)}"  # the 12-02 run used plain safe names
        rec["tag"] = tag
        old_v = os.path.join(base, "meta", "versions", tag + ".json")
        new_v = os.path.join(base, "meta", "versions", tag, ver_dir(version) + ".json")
        if os.path.isfile(old_v):
            os.makedirs(os.path.dirname(new_v), exist_ok=True)
            os.replace(old_v, new_v)
        if rec.get("downloaded") == "y":
            _wjson(os.path.join(base, "meta", "records", tag, ver_dir(version) + ".json"), rec)
            registry.upsert_skill(con, skill_row(rec, listing.get((owner, slug))), commit=False)
            n_ok += 1
        elif rec.get("reason") == "github_handoff":
            record_handoff(con, rec, run)
            n_other += 1
        else:
            registry.record_attempt(con, SOURCE_ID, ref_of(owner, slug, version), "error", False,
                                    detail=rec.get("reason", "")[:300], run_id=run, commit=False)
            n_other += 1
        if (n_ok + n_other) % 500 == 0:
            con.commit()
    con.commit()
    dups = registry.recompute_dups(con)
    registry.end_run(con, run, "done", n_ok=n_ok, n_skip=n_other, notes={"dups_total": dups})
    log(f"clawhub legacy: registered {n_ok}, other outcomes {n_other}")
    return n_ok, n_other


# ---------------------------------------------------------------- list crawl

def list_dir(date=None):
    return os.path.join(root(), "meta", "lists", date or paths.utc_date())


def latest_list(complete_only=True):
    d = os.path.join(root(), "meta", "lists")
    if not os.path.isdir(d):
        return None
    for name in sorted(os.listdir(d), reverse=True):
        st = os.path.join(d, name, "state.json")
        if os.path.exists(st) and (not complete_only or json.load(open(st)).get("done")):
            return os.path.join(d, name)
    return None


def crawl_list(client, date=None, log=print):
    d = list_dir(date)
    os.makedirs(d, exist_ok=True)
    out, state_p = os.path.join(d, "skills.jsonl"), os.path.join(d, "state.json")
    state = {"cursor": None, "pages": 0, "items": 0, "done": False, "started": paths.now()}
    if os.path.exists(state_p):
        state = json.load(open(state_p))
    while not state["done"]:
        params = {"limit": 200, "sort": "createdAt"}
        if state["cursor"]:
            params["cursor"] = state["cursor"]
        st, j = client.get_json("/api/v1/skills", params)
        if st != 200:
            raise RuntimeError(f"list crawl stopped: status {st} {str(j)[:200]}")
        t = paths.now()
        with open(out, "a", encoding="utf-8") as f:
            for it in j.get("items", []):
                it["_fetched_at"] = t
                f.write(json.dumps(it, ensure_ascii=False) + "\n")
        state["pages"] += 1
        state["items"] += len(j.get("items", []))
        state["cursor"] = j.get("nextCursor")
        if not state["cursor"]:
            state["done"], state["finished"] = True, paths.now()
        _wjson(state_p, state)
        if state["pages"] % 25 == 0 or state["done"]:
            log(f"{paths.now()} list pages={state['pages']} items={state['items']}")
    return d


def load_list(d):
    rows = {}
    for line in open(os.path.join(d, "skills.jsonl"), encoding="utf-8"):
        it = json.loads(line)
        rows[(it.get("ownerHandle"), it.get("slug"))] = it  # a later page wins
    return rows


def mark_gone(con, rows):
    keys = {f"{o}/{s}" for (o, s) in rows}
    gone = 0
    for r in con.execute("SELECT id, source_ref FROM skills WHERE source_id=? AND gone_utc IS NULL", (SOURCE_ID,)).fetchall():
        if r["source_ref"].rsplit("@", 1)[0] not in keys:
            con.execute("UPDATE skills SET gone_utc=? WHERE id=?", (paths.now(), r["id"]))
            gone += 1
    con.commit()
    return gone


# ---------------------------------------------------------------- fetch one

def fetch_one(client, it, run_id=None, group="full"):
    """Fetch the latest version of one listed skill. Returns the record dict (never raises
    for item-level problems; Blocked propagates)."""
    owner, slug = it.get("ownerHandle"), it.get("slug")
    lv = it.get("latestVersion") or {}
    version = lv.get("version")
    tag = tag_of(owner, slug)
    base = root()
    rec = {"ownerHandle": owner, "slug": slug, "version": version, "tag": tag, "group": group,
           "fetched_at": paths.now()}
    expected = {}
    if version:
        st, j = client.get_json(f"/api/v1/skills/{slug}/versions/{version}", {"ownerHandle": owner})
        rec["version_status"] = st
        if st == 200:
            _wjson(os.path.join(base, "meta", "versions", tag, ver_dir(version) + ".json"), j)
            v = j.get("version") or {}
            for fobj in v.get("files") or []:
                expected[fobj.get("path")] = fobj.get("sha256")
            sec = v.get("security") or {}
            llm = (sec.get("scanners") or {}).get("llm") or {}
            sp_ = (sec.get("scanners") or {}).get("skillspector") or {}
            rec["security"] = {"status": sec.get("status"), "hasWarnings": sec.get("hasWarnings"),
                               "llm_verdict": llm.get("verdict"), "llm_confidence": llm.get("confidence"),
                               "skillspector": sp_.get("normalizedStatus")}
            rec["listed_files"] = len(v.get("files") or [])
    if (rec.get("security") or {}).get("status") != "clean":
        st, j = client.get_json(f"/api/v1/skills/{slug}", {"ownerHandle": owner})
        rec["detail_status"] = st
        if st == 200:
            _wjson(os.path.join(base, "meta", "details", tag + ".json"), j)
            m = j.get("moderation") or {}
            rec["moderation"] = {k: m.get(k) for k in ("isSuspicious", "isMalwareBlocked", "verdict", "reasonCodes", "summary")}
    params = {"slug": slug, "ownerHandle": owner}
    if version:
        params["version"] = version
    st, h, body = client.get("/api/v1/download", params, max_bytes=MAX_ZIP)
    rec["download_status"] = st
    ctype = h.get("content-type", "")
    if st == 200 and "zip" in ctype:
        if len(body) > MAX_ZIP:
            rec.update(outcome="zip-too-large", terminal=True)
            return rec
        dest = os.path.join(base, "skills", tag, ver_dir(version))
        if os.path.exists(dest):
            shutil.rmtree(dest)  # partial from an interrupted run (we wrote it; text only)
        os.makedirs(dest, mode=0o755)
        try:
            r = safearchive.extract_zip(body, dest, expected)
            rec.update(outcome="ok", zip_bytes=len(body), text_files=len(r["text_files"]),
                       binary_files=len(r["binary_files"]), skipped_files=len(r["skipped"]),
                       total_bytes=r["total_bytes"], sha_mismatch=r["sha_mismatch"],
                       binaries=r["binary_files"], skipped=r["skipped"])
        except zipfile.BadZipFile as e:
            shutil.rmtree(dest, ignore_errors=True)
            rec.update(outcome="bad-zip", terminal=False, detail=str(e)[:200])
        except Exception as e:  # one hostile archive never stops the crawl
            shutil.rmtree(dest, ignore_errors=True)
            rec.update(outcome="extract-error", terminal=False, detail=e.__class__.__name__)
    elif st == 200:
        try:
            hj = json.loads(body[:4000].decode("utf-8", "replace"))
        except Exception:
            hj = {}
        if hj.get("sourceRef") == "public-github":
            rec.update(outcome="github_handoff", terminal=True,
                       handoff={k: hj.get(k) for k in ("sourceRef", "repo", "commit", "path", "archiveUrl")})
        else:
            rec.update(outcome="non-zip-200", terminal=True, detail=ctype[:80])
    else:
        rec.update(outcome=f"http-{st}", terminal=st in TERMINAL_HTTP,
                   detail=body[:200].decode("utf-8", "replace"))
    return rec


# ---------------------------------------------------------------- collect

def progress_path():
    return paths.sp("logs", "clawhub_progress.json")


def done_keys(con):
    keys = {r[0] for r in con.execute("SELECT source_ref FROM skills WHERE source_id=?", (SOURCE_ID,))}
    keys |= {r[0] for r in con.execute(
        "SELECT item_ref FROM fetch_attempts WHERE source_id=? AND (terminal=1 OR tries>=?)", (SOURCE_ID, MAX_TRIES))}
    return keys


def collect(min_interval=1.0, jitter=0.3, limit=None, reuse_list=False, load_max=20.0, log=None):
    log = log or (lambda m: print(m, flush=True))
    paths.ensure_layout()
    con = registry.connect()
    client = Client(BASE, limiter=RateLimiter(min_interval, jitter), log=log)
    registry.upsert_source(con, SOURCE_ID, kind="registry", url=BASE, tier="C", license="per skill",
                           use_policy="ok", store_path=ROOT_REL)
    run = registry.start_run(con, "clawhub-collect", SOURCE_ID,
                             json.dumps({"min_interval": min_interval, "limit": limit, "reuse_list": reuse_list}))
    status = "done"
    n_ok = n_err = n_skip = 0
    try:
        ld = latest_list() if reuse_list else None
        if ld is None:
            ld = crawl_list(client, log=log)
        rows = load_list(ld)
        gone = mark_gone(con, rows)
        done = done_keys(con)
        todo = [it for k, it in rows.items()
                if ref_of(k[0], k[1], (it.get("latestVersion") or {}).get("version")) not in done]
        todo.sort(key=lambda it: -(it.get("createdAt") or 0))
        total = len(rows)
        log(f"{paths.now()} list={os.path.basename(ld)} listed={total} done={total - len(todo)} todo={len(todo)} newly_gone={gone}")
        t0 = time.time()
        recent = []
        for i, it in enumerate(todo):
            if limit is not None and i >= limit:
                break
            _pause_if_loaded(load_max, log)
            rec = fetch_one(client, it, run)
            owner, slug, version = rec["ownerHandle"], rec["slug"], rec.get("version")
            ref = ref_of(owner, slug, version)
            if rec.get("outcome") == "ok":
                _wjson(os.path.join(root(), "meta", "records", rec["tag"], ver_dir(version) + ".json"), rec)
                registry.upsert_skill(con, skill_row(rec, it), commit=False)
                con.execute("DELETE FROM fetch_attempts WHERE source_id=? AND item_ref=?", (SOURCE_ID, ref))
                n_ok += 1
            elif rec.get("outcome") == "github_handoff":
                record_handoff(con, rec, run)
                n_skip += 1
            else:
                registry.record_attempt(con, SOURCE_ID, ref, rec.get("outcome"), rec.get("terminal"),
                                        detail=rec.get("detail"), run_id=run, commit=False)
                n_err += 1
            registry.bump_run(con, run, ok=int(rec.get("outcome") == "ok"),
                              err=int(rec.get("outcome") not in ("ok", "github_handoff")),
                              skip=int(rec.get("outcome") == "github_handoff"))
            con.commit()
            recent.append(time.time())
            recent = recent[-200:]
            if (i + 1) % 25 == 0:
                _write_progress(total, total - len(todo) + i + 1, len(todo) - i - 1, t0, i + 1, recent,
                                n_ok, n_err, n_skip, client.stats, ld)
            if (i + 1) % 100 == 0:
                log(f"{paths.now()} done_this_run={i + 1} ok={n_ok} err={n_err} handoff={n_skip} req={client.stats}")
        _write_progress(total, total - len(todo) + min(len(todo), limit or len(todo)),
                        max(0, len(todo) - (limit or len(todo))), t0, n_ok + n_err + n_skip, recent,
                        n_ok, n_err, n_skip, client.stats, ld, finished=True)
    except Blocked as e:
        status = f"blocked: {e}"
        log(f"{paths.now()} STOP {status}")
    except KeyboardInterrupt:
        status = "interrupted"
    except Exception as e:
        status = f"crashed: {e.__class__.__name__}: {str(e)[:200]}"
        log(f"{paths.now()} {status}")
        raise
    finally:
        dups = registry.recompute_dups(con)
        registry.end_run(con, run, status, notes={"dups_total": dups, "req": client.stats})
        log(f"{paths.now()} run end: {status} ok={n_ok} err={n_err} handoff={n_skip}")
    return status


def _write_progress(total, done, todo, t0, n_run, recent, ok, err, skip, stats, ld, finished=False):
    el = max(time.time() - t0, 1e-6)
    rate_run = n_run / el * 3600
    rate_recent = None
    if len(recent) >= 2 and recent[-1] > recent[0]:
        rate_recent = (len(recent) - 1) / (recent[-1] - recent[0]) * 3600
    r = rate_recent or rate_run
    eta = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=todo / r)).isoformat(timespec="minutes") if r and todo else None
    _wjson(progress_path(), {
        "updated_utc": paths.now(), "list": os.path.basename(ld), "listed_total": total, "done": done, "todo": todo,
        "this_run": {"items": n_run, "ok": ok, "errors": err, "handoff": skip, "requests": stats},
        "rate_per_hour_run": round(rate_run, 1), "rate_per_hour_last200": round(rate_recent, 1) if rate_recent else None,
        "eta_utc": eta, "finished": finished, "pid": os.getpid()})


def _pause_if_loaded(load_max, log):
    while True:
        try:
            l1 = os.getloadavg()[0]
        except OSError:
            return
        if l1 <= load_max:
            return
        log(f"{paths.now()} load1 {l1:.1f} > {load_max}: pausing 60 s")
        time.sleep(60)
