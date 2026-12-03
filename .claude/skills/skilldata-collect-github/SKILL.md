---
name: skilldata-collect-github
description: Use to register, clone or update GitHub skill repositories (tier A official, tier B community) in the skill-data store from a list file.
---

# skilldata-collect-github

## When to use
- After a repo list changes, or weekly to pick up new commits.
- Lists: `tools/clone_list.txt` (the original 22 repos) and `tools/sources/github_expand_v1.txt`
  (262 repos from `tools/sources/candidates.csv`, fetched 12-03: tier A/B, skill_md > 0, not archived,
  not a fork, `mirror_flags` empty, not in the 22; the header of the file states the filter).
  Tier C candidates are not fetched until the main session says so.

## Command
```bash
cd /home/dev/work/37/37-research
nice -n 19 python3 -m skilldata register github --list tools/clone_list.txt            # register what is on disk
nice -n 19 python3 -m skilldata register github --list tools/clone_list.txt --fetch    # also clone missing repos
nice -n 19 python3 -m skilldata register github --list tools/clone_list.txt --update   # git pull --depth 1 first
nice -n 19 python3 -m skilldata register github --list tools/sources/github_expand_v1.txt --fetch --jobs 2 --load-max 20
```
`--jobs` = clones at a time (1 or 2; user 12-03 allowed 2), `--load-max` = pause new clones while load1 is above it.
List format: one `owner/repo category` per line, category `official` (tier A) or `community` (tier B).

## How to check it worked
- Output ends with `github: N skill rows written/updated, 0 repo errors`.
- `python3 -m skilldata status --no-disk`: `A/benign_assumed` and `B/benign_assumed` counts.
  On 12-03 the 22 repos gave 3,502 skill folders (A 1,720, B 1,782; 59 duplicate rows).
  On 12-03 18:35-18:39Z `github_expand_v1.txt` gave 262/262 repos cloned, 15,861 skill folders
  (A 4,838, B 11,023), 1,401 of them `dup_of` rows, 14,472 uids not in the 22; 806 files over 2 MB
  in 92 repos not fetched; store/raw/github grew 1.18 GB -> 18.85 GB.
- A re-run with no repo change writes 0 rows (unchanged skills are skipped by skill_uid).

## Rules
- Clones: `--depth 1`, no submodules, hooks off, symlinks as plain files, no LFS smudge,
  at most 2 at a time, under `nice`. git only - never curl or wget.
- New clones are partial (`--filter=blob:limit=2m`): files over 2 MB are not downloaded, are kept out
  of the checkout by a sparse pattern, and are listed with their git blob id in
  `.git/skilldata_skipped.json`; the skill_uid records each as `git:<blob id>`. Clones made before
  12-03 (the 22) are full. Do not run `--update` on a partial clone without checking that a new
  large file does not trigger a lazy fetch (untested).
- A failed clone leaves no folder; it is recorded in `fetch_attempts` (source_id `github`) and the run moves on.
- Nothing in a clone is run, imported or sourced.
- A skill = a folder holding a regular `SKILL.md`; nested skill folders are left out of the parent's uid.
- Licence and use_policy come from `data/manifests/benign_22repos_MANIFEST.csv` for the 22, else from
  the `license` column of `tools/sources/candidates.csv` (empty -> `none stated`, `NOASSERTION` ->
  both `no-redistribution`; any SPDX id -> `ok`).
- Do not delete a clone without asking.

## Outputs
- `store/raw/github/<owner>__<repo>/` (also reachable as `37-research/data/benign/`).
- Registry rows `source_id=github:<owner>/<repo>`, `source_ref=<owner>/<repo>@<commit>:<dir>`,
  label `benign_assumed`, label_source `tier-A`/`tier-B`; one `sources` row per repo.

## What to update when changing it
- `skilldata/github.py` and `skilldata/tests/test_github.py`, the list file, the manifest CSV, and this file's counts.
