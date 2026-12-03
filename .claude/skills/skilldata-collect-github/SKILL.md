---
name: skilldata-collect-github
description: Use to register, clone or update GitHub skill repositories (tier A official, tier B community) in the skill-data store from a list file.
---

# skilldata-collect-github

## When to use
- After a repo list changes, or weekly to pick up new commits.
- Current list: `tools/clone_list.txt` (the 22 repos). New candidates will come from
  `tools/sources/candidates.csv` later - do not fetch those until the main session says so.

## Command
```bash
cd /home/dev/work/37/37-research
nice -n 19 python3 -m skilldata register github --list tools/clone_list.txt            # register what is on disk
nice -n 19 python3 -m skilldata register github --list tools/clone_list.txt --fetch    # also clone missing repos
nice -n 19 python3 -m skilldata register github --list tools/clone_list.txt --update   # git pull --depth 1 first
```
List format: one `owner/repo category` per line, category `official` (tier A) or `community` (tier B).

## How to check it worked
- Output ends with `github: N skill rows written/updated, 0 repo errors`.
- `python3 -m skilldata status --no-disk`: `A/benign_assumed` and `B/benign_assumed` counts.
  On 12-03 the 22 repos gave 3,502 skill folders (A 1,720, B 1,782; 59 duplicate rows).
- A re-run with no repo change writes 0 rows (unchanged skills are skipped by skill_uid).

## Rules
- Clones: `--depth 1`, no submodules, hooks off, symlinks as plain files, no LFS smudge,
  one repo at a time, under `nice`. git only - never curl or wget.
- Nothing in a clone is run, imported or sourced.
- A skill = a folder holding a regular `SKILL.md`; nested skill folders are left out of the parent's uid.
- Licence and use_policy come from `data/manifests/benign_22repos_MANIFEST.csv`
  (no licence stated -> `no-redistribution`). Add new repos to that manifest too.
- Do not delete a clone without asking.

## Outputs
- `store/raw/github/<owner>__<repo>/` (also reachable as `37-research/data/benign/`).
- Registry rows `source_id=github:<owner>/<repo>`, `source_ref=<owner>/<repo>@<commit>:<dir>`,
  label `benign_assumed`, label_source `tier-A`/`tier-B`; one `sources` row per repo.

## What to update when changing it
- `skilldata/github.py`, the list file, the manifest CSV, and this file's counts.
