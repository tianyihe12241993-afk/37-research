---
name: skilldata-collect-clawhub
description: Use to download ClawHub skills into the store (first full pass, then daily new or changed versions), or to restart, stop or check the detached ClawHub collector.
---

# skilldata-collect-clawhub

## When to use
- First full download (about 88k skills, about 2-3 days at 1 request/s), and daily after that for
  new or changed versions.
- After the collector stopped (crash, reboot, block) - the same command continues.

## Command
Start detached (survives the session), from `37-research/`:
```bash
cd /home/dev/work/37/37-research
L=/home/dev/work/37/store/logs/clawhub_$(date -u +%Y%m%d).log
setsid -f nice -n 19 python3 -m skilldata collect clawhub --min-interval 0.5 --jitter 0.15 >> "$L" 2>&1 < /dev/null
sleep 2; ps -eo pid,cmd | grep "[s]killdata collect clawhub" | awk '{print $1}' > /home/dev/work/37/store/logs/clawhub.pid  # $! is NOT the python pid (setsid forks)
```
- Each start crawls a fresh full list (~450 requests) into `raw/clawhub/meta/lists/<YYYYMMDD>/`.
  Add `--reuse-list` to skip that and use the newest complete list.
- Small test: `python3 -m skilldata collect clawhub --reuse-list --limit 5` (foreground).
- Stop: `kill $(cat /home/dev/work/37/store/logs/clawhub.pid)` - by that pid only, never `pkill -f`.

## How to check it worked
- `python3 -m skilldata status --no-disk`: done/total rises, `errors` stays small, pid RUNNING.
- `tail /home/dev/work/37/store/logs/clawhub_<YYYYMMDD>.log`: a line every 100 items with `req=`
  counts; `429`/`5xx` should be rare; `STOP blocked` means ClawHub refused us - do not restart
  without reading why.
- Spot-check new rows (no sqlite3 CLI on this box; read-only open):
  `python3 -c "import sqlite3;c=sqlite3.connect('file:/home/dev/work/37/store/registry/skills.db?mode=ro',uri=True);[print(r) for r in c.execute(\"select source_ref,store_path,label,label_source,n_files from skills where source_id='clawhub' order by id desc limit 3\")]"`
  and check that `/home/dev/work/37/store/<store_path>/` holds the files.
- 12-03 reference: about 1,120 skills/h, 0 errors in the first 200, ~2.35 requests per skill.

## Rules
- At most 2 requests per second plus jitter (`--min-interval` below 0.5 is refused; user 12-03 "속도 조금 늘여도된다"; was 1.0), under `nice -n 19`;
  the collector pauses while load1 > 20.
- Public API only, no login, generic User-Agent. Never curl or wget.
- Text files only; binaries are recorded (path, size, sha256) in `meta/records/` and never written.
  Never execute, install or open skill content in anything but a text reader.
- GitHub-hosted skills: the pointer is recorded (`sources` kind `github-pointer`, attempt
  `github_handoff`) and not followed.
- Each download may add 1 to that skill's public download count (one per IP per day).

## Outputs
- `store/raw/clawhub/skills/<owner>__<slug>/<version>/` text files.
- `store/raw/clawhub/meta/{versions,records}/<tag>/<version>.json`, `meta/details/<tag>.json`.
- Registry: `skills` rows `source_id=clawhub`, `source_ref=<owner>/<slug>@<version>`, tier C,
  label `flagged` (ClawScan suspicious/malicious) or `unknown`; `fetch_attempts` for no-row outcomes;
  `gone_utc` set on rows whose skill left the list.
- `store/logs/clawhub_progress.json`, `store/logs/clawhub_<YYYYMMDD>.log`.

## What to update when changing it
- `skilldata/clawhub.py` (and its test in `skilldata/tests/`), `store/README.md` layout table,
  `store/raw/clawhub/API_NOTES.md` if routes change. Run `python3 -m unittest discover -s skilldata/tests -t .`.
