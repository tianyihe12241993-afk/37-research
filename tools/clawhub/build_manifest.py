"""Build MANIFEST.csv and print summary stats (JSON) from the crawl outputs.

usage: python3 -I build_manifest.py <data_dir>
"""
import collections
import csv
import datetime as dt
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fetch_content import load_listing, load_nonsusp  # noqa: E402


def iso(ms):
    return dt.datetime.fromtimestamp(ms / 1000, dt.timezone.utc).isoformat(timespec="seconds") if ms else ""


def main():
    d = sys.argv[1]
    meta = os.path.join(d, "meta")
    rows = load_listing(meta)
    nonsusp = load_nonsusp(meta)
    sel = json.load(open(os.path.join(meta, "selection.json")))
    selected = {tuple(k): "new" for k in sel["new"]}
    selected.update({tuple(k): "old_sample" for k in sel["old_sample_seed0"]})
    done = {}
    p = os.path.join(meta, "done.jsonl")
    if os.path.exists(p):
        for line in open(p, encoding="utf-8"):
            r = json.loads(line)
            done[(r["ownerHandle"], r["slug"])] = r
    cols = ["owner", "slug", "version", "created_at", "updated_at", "downloads", "installs", "stars",
            "listed_suspicious", "security_status", "clawscan_llm_verdict", "skillspector_status",
            "moderation_verdict", "moderation_reason_codes", "selected_group", "downloaded", "reason",
            "text_files", "binary_files", "skipped_files", "total_bytes", "skill_md_sha256"]
    with open(os.path.join(d, "MANIFEST.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(cols)
        for k in sorted(rows, key=lambda k: -(rows[k].get("createdAt") or 0)):
            it = rows[k]
            r = done.get(k, {})
            s = it.get("stats") or {}
            sec = r.get("security") or {}
            mod = r.get("moderation") or {}
            if k in done:
                dl, reason = r.get("downloaded"), r.get("reason", "")
            elif k in selected:
                dl, reason = "n", "selected, not yet fetched"
            else:
                dl, reason = "n", "not selected"
            w.writerow([k[0], k[1], (it.get("latestVersion") or {}).get("version", ""), iso(it.get("createdAt")),
                        iso(it.get("updatedAt")), s.get("downloads", ""), s.get("installs", ""), s.get("stars", ""),
                        "y" if k not in nonsusp else "n", sec.get("status", ""), sec.get("llm_verdict", ""),
                        sec.get("skillspector", ""), mod.get("verdict", ""), ";".join(mod.get("reasonCodes") or []),
                        selected.get(k, ""), dl, reason, r.get("text_files", ""), r.get("binary_files", ""),
                        r.get("skipped_files", ""), r.get("total_bytes", ""), r.get("skill_md_sha256", "")])
    # stats
    ref = dt.datetime.fromtimestamp(sel["ref_ms"] / 1000, dt.timezone.utc)
    today = ref.date()
    per_day = collections.Counter()
    for it in rows.values():
        c = it.get("createdAt")
        if c:
            day = dt.datetime.fromtimestamp(c / 1000, dt.timezone.utc).date()
            if (today - day).days <= 60:
                per_day[day.isoformat()] += 1
    full_days = [(today - dt.timedelta(days=i)).isoformat() for i in range(1, 61)]
    vals = [per_day.get(x, 0) for x in full_days]
    dres = collections.Counter()
    for r in done.values():
        dres["y" if r.get("downloaded") == "y" else r.get("reason", "")[:60]] += 1
    out = {
        "listed_unique": len(rows),
        "listed_suspicious": sum(1 for k in rows if k not in nonsusp),
        "nonsusp_list_keys": len(nonsusp),
        "nonsusp_keys_not_in_full_list": len(nonsusp - set(rows)),
        "selected": len(selected), "n_new_total": sel["n_new_total"], "capped": sel["capped_new_to_4000"],
        "new_selected_oldest_created": min((rows[tuple(k)].get("createdAt") or 0) for k in sel["new"]) if sel["new"] else None,
        "done": len(done), "download_results": dict(dres),
        "security_status_done": dict(collections.Counter((r.get("security") or {}).get("status") for r in done.values())),
        "llm_verdict_done": dict(collections.Counter((r.get("security") or {}).get("llm_verdict") for r in done.values())),
        "security_by_listed_susp": dict(collections.Counter(
            f"{r.get('listed_suspicious')}|{(r.get('security') or {}).get('status')}" for r in done.values())),
        "moderation_verdict_done": dict(collections.Counter(
            (r.get("moderation") or {}).get("verdict") for r in done.values() if r.get("listed_suspicious"))),
        "with_binaries": sum(1 for r in done.values() if (r.get("binary_files") or 0) > 0),
        "binary_files_total": sum(r.get("binary_files") or 0 for r in done.values()),
        "binary_kinds": dict(collections.Counter(b.get("kind") for r in done.values() for b in r.get("binaries") or [])),
        "with_skipped": sum(1 for r in done.values() if (r.get("skipped_files") or 0) > 0),
        "skipped_reasons": dict(collections.Counter(re.sub(r"[0-9]+", "N", s.get("reason", ""))[:40] for r in done.values() for s in r.get("skipped") or [])),
        "sha_mismatch_skills": sum(1 for r in done.values() if (r.get("sha_mismatch") or 0) > 0),
        "no_skill_md": sum(1 for r in done.values() if r.get("downloaded") == "y" and not r.get("skill_md_sha256")),
        "per_day_last60_full_days": dict(zip(full_days, vals)),
        "today_partial": {today.isoformat(): per_day.get(today.isoformat(), 0)},
        "mean_60": sum(vals) / 60, "mean_last30": sum(vals[:30]) / 30, "mean_prev30": sum(vals[30:]) / 30,
    }
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
