---
name: poc-smoke
description: Use after a change to the winnow_scanner engine to run it over one skilldata view (or a folder) and check crashes, time per skill and signal counts.
---

# poc-smoke

## When to use
- After any engine change in `poc/winnow_scanner/`, before committing.
- To compare signal rates between views (e.g. `tierAB_benign` vs `clawhub_flagged`).

## Command
```bash
cd /home/dev/work/37/37-research
python3 -m skilldata build-views                      # make sure the view is current
cd poc
nice -n 19 python3 tools/m1_smoke.py /home/dev/work/37/store/views/tierA_benign.tsv > /tmp/smoke_tierA.json
nice -n 19 python3 tools/m1_smoke.py ../data/benign    # old form: every SKILL.md folder under a directory
```
Any `store/views/*.tsv` works as the argument.

## How to check it worked
- Exit code 0 (1 = at least one crash; the crashing paths are on stderr as `CRASH <path>`).
- In the JSON: `all.skills` = view rows minus `view_no_skill_md`; `all.crashes` = 0;
  `all.ms_max` and `ms_p99` for speed; `all.per_kind` = skills with at least one signal per action kind (out of `all.analyzed`).
- 12-03 reference: tierA_benign 1,690 rows -> 1,686 analyzed, 4 intake errors, 0 crashes, ms_max 757, wall 47 s.

## Rules
- The engine reads text only; never add execution or network to a smoke run.
- Prints counts only; never paste skill text into notes. For malicious views, refer to rows by path or skill_uid.
- Do not run on `data/p0/` (validator secrets) - ever.
- Runs under `nice -n 19`; a full ClawHub view can take long, start with a smaller view.

## Outputs
- stdout JSON (also `poc/out/m1_smoke.json`), `poc/out/m1_review_list.txt` (30 paths with the most action kinds).
  `poc/out/` is git-ignored.

## What to update when changing it
- `poc/tools/m1_smoke.py`; this file's reference numbers when a re-run changes them.
