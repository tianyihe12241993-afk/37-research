---
name: skilldata-build-views
description: Use to rebuild the purpose lists in store/views (deduplicated by content, by tier and label, and the by-source calibration/test split) after the registry changes.
---

# skilldata-build-views

## When to use
- After any collection or dataset change, before measuring the engine.

## Command
```bash
cd /home/dev/work/37/37-research
python3 -m skilldata build-views --keep-split   # seed v1; sources keep their side from the last INDEX.json
```
Without `--keep-split` every source is re-placed by hash order, so adding repos can move old ones
across sides. Use it whenever sources were added; drop it only when the main session asks for a fresh split.

## How to check it worked
- 12-03 18:40Z (`--keep-split`, after github_expand_v1): tierA_benign 6,212, tierAB_benign 17,915
  (284 sources), calibration 9,191 skills / 139 sources, test 8,724 / 145; all 22 old repos kept their side.
- Prints the size of each view; `store/views/INDEX.json` has counts per view by label and use_policy,
  and the calibration/test source lists.
- No source is on both sides: `python3 -c "import json;i=json.load(open('/home/dev/work/37/store/views/INDEX.json'))['split'];print(set(i['calibration_sources'])&set(i['test_sources']))"` prints `set()`.

## Rules
- Views are lists, never copies. Each `.tsv` row: skill_uid, absolute path, source_id, source_ref,
  tier, label, label_source, use_policy.
- Rows with `gone_utc` are left out; ClawHub keeps only the newest registered version per owner/slug;
  each view is deduplicated by skill_uid (first seen wins).
- Calibration vs test is split BY SOURCE (whole repos), per tier, by sha256(seed + source_id) order,
  calibration filled to >= 50% of the tier's skills. Never split one repo across both sides.
  With `--keep-split`, sources already in the previous split stay put and only new sources are placed
  (same hash order) until calibration is back to >= 50% per tier, if the new sources allow it.
- `malicious_all` is tier M label `malicious` only (tier H examples and `other` rows are excluded).
  Check `use_policy` before using a view outside internal measurement.

## Outputs
- `store/views/tierA_benign.tsv`, `tierAB_benign.tsv`, `clawhub_all.tsv`, `clawhub_flagged.tsv`,
  `malicious_all.tsv`, `tierAB_benign_calibration.tsv`, `tierAB_benign_test.tsv`, `INDEX.json`.

## What to update when changing it
- `skilldata/views.py` and its split test in `skilldata/tests/`; this file; `poc-smoke` if the TSV columns change.
