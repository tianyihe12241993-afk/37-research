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
python3 -m skilldata build-views            # seed v1 (keep it unless the main session changes the split)
```

## How to check it worked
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
- `malicious_all` is tier M label `malicious` only (tier H examples and `other` rows are excluded).
  Check `use_policy` before using a view outside internal measurement.

## Outputs
- `store/views/tierA_benign.tsv`, `tierAB_benign.tsv`, `clawhub_all.tsv`, `clawhub_flagged.tsv`,
  `malicious_all.tsv`, `tierAB_benign_calibration.tsv`, `tierAB_benign_test.tsv`, `INDEX.json`.

## What to update when changing it
- `skilldata/views.py` and its split test in `skilldata/tests/`; this file; `poc-smoke` if the TSV columns change.
