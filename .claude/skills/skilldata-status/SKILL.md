---
name: skilldata-status
description: Use when you need the state of the skill-data store - registry counts by tier and label, duplicates, ClawHub collection progress (done/total, rate, ETA, pid), fetch errors, disk use.
---

# skilldata-status

## When to use
- Before and after any collection or view build.
- When asked "how far is the ClawHub download", "how many skills do we have", "is the collector running".

## Command
```bash
cd /home/dev/work/37/37-research
python3 -m skilldata status            # human summary (runs du on the store; a few seconds)
python3 -m skilldata status --no-disk  # fast
python3 -m skilldata status --json     # machine-readable
```

## How to check it worked
- First line names the store (`/home/dev/work/37/store` unless `SKILLDATA_STORE` is set).
- `clawhub: done X/Y` comes from `store/logs/clawhub_progress.json` (written every 25 items);
  `pid N RUNNING` is checked against `/proc`, not taken from the file.
- Cross-check the progress file time against `tail store/logs/clawhub_<YYYYMMDD>.log`.

## Rules
- Read-only. It never starts, stops or changes a run.
- "RUNNING" means the pid in `store/logs/clawhub.pid` is alive and is a skilldata process; it does
  not prove requests succeed - look at `errors` and the log.

## Outputs
- Printed only. Sources: `store/registry/skills.db`, `store/logs/clawhub_progress.json`, `store/logs/clawhub.pid`.

## What to update when changing it
- `skilldata/status.py`; if you add a registry table or a progress field, update this file and
  `store/README.md`.
