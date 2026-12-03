---
name: skilldata-collect-datasets
description: Use to fetch or re-itemize public agent-skill datasets (including real malicious ones) into store/quarantine or store/raw/datasets and register every item with its dataset label.
---

# skilldata-collect-datasets

## When to use
- A new public dataset is added to `skilldata/catalog/datasets.json`, or a dataset changed upstream.
- After editing an itemizer in `skilldata/itemize.py` (re-run re-itemizes from the fetched files
  without downloading again).

## Command
```bash
cd /home/dev/work/37/37-research
python3 -m skilldata collect datasets --list                      # catalog
nice -n 19 python3 -m skilldata collect datasets --only S5,S7     # fetch if not fetched yet, then itemize + register
```
- Already fetched (`FETCH.json` present) = itemize only. To fetch again, delete nothing by hand:
  call `datasets.collect(only=[...], refetch=True)` from Python after the main session agrees.

## How to check it worked
- Each dataset prints `{'items': N, 'by_label': {...}}`; compare with the card counts in the catalog note.
- `python3 -m skilldata status --no-disk`: `M/<label>` rows.
- 12-03 reference (items / malicious): S1 7,348/3,434, S2 5,520/2,863, S4 9,740/7,505, S5 347/124, S6 879/879,
  S7 498/32, S8 141/91, S9 0 (metadata only), S10 540/270, S11 155/155, S12 133/0, S13 4/1, S14 67,453/206,
  S15 795/597, S17 200/100, S20 204/204. Quarantine total 12 GB (S1 7.1 GB, mostly its Experiment/ results).
- Quarantine is locked again: `find /home/dev/work/37/store/quarantine -perm /111 -type f | wc -l` is 0
  and `find /home/dev/work/37/store/quarantine -type d ! -perm 555 | wc -l` is 0.

## Rules
- Malicious-containing datasets only under `store/quarantine/<id>/` (dirs 0555, files 0444, no exec bits).
  Purely benign sets go to `store/raw/datasets/<id>/`.
- Text files only. Binaries and archives: sha256/size recorded in `FETCH.json`, not kept; archives are
  extracted text-only into `files/<archive>.d/`. Encrypted archives (Datadog, password "infected")
  are kept as fetched in `kept/`; only text members are extracted.
- python urllib or git only; never curl or wget. One dataset at a time, under `nice`.
- Skip (record the reason) anything gated, behind an application or login. No pip installs: parquet
  is converted only with a python that already has pyarrow (`datasets.PYARROW_PYTHONS`).
- Never execute, import, source or follow anything inside. Never quote malicious content in notes,
  git or public places; refer to items by registry id; defang URLs (`hxxp`, `[.]`).
- `use_policy`: S1 (academic only) and S2 (CC BY-NC-SA) are `internal-eval-only`; keep that on every row.

## Outputs
- `store/quarantine/<id>/{FETCH.json,files/,items/,kept/}`.
- Registry rows `source_id=dataset:<id>`, `source_ref=<id>:<row or path>`, tier M, label
  `malicious` / `benign_by_dataset` / `other`, `label_source=dataset:<id>:<raw label>`, family when given.
- Logs: `store/logs/datasets_<YYYYMMDD>.log`.

## What to update when changing it
- `skilldata/catalog/datasets.json` (id, urls, licence, use_policy, fetch), the itemizer in
  `skilldata/itemize.py`, this file, `store/README.md` if the folder layout changes.
