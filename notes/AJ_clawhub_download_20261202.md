# AJ. ClawHub download (user 12-01 "2.받으라"), done 2026-12-02 ~04:0xZ

The worker fetched the data and I checked the numbers.

- Data lives in `data/clawhub/`, which is git-ignored.
- Scripts are in `tools/clawhub/`.
- `data/clawhub/SUMMARY.md` is a copy of this note.

## What was fetched

All routes are public and need no login (details in `data/clawhub/API_NOTES.md`):

| Route | Returns |
|---|---|
| `GET /api/v1/skills?sort=createdAt&limit=200&cursor=` | the skill list (446 pages) |
| `GET /api/v1/skills/{slug}/versions/{v}?ownerHandle=` | the file list with sha256, the ClawScan verdict and the SkillSpector status |
| `GET /api/v1/skills/{slug}?ownerHandle=` | the moderation state |
| `GET /api/v1/download?slug=&ownerHandle=&version=` | the ZIP |

| | n |
|---|---|
| Skills listed (active only) | 87,942 |
| First published in the last 60 days | 7,319 |
| Selected | 5,000 (see below) |
| Downloaded | 4,895 |
| Not downloaded: GitHub-hosted (ClawHub returns a pointer; not followed) | 104 |
| Not downloaded: server error on every try | 1 |
| Refused by moderation | 0 (the list only returns active skills) |
| Text files saved | 49,481 |
| Files over 2 MB skipped | 29 |
| Disk | 696 MB in total (`skills/` 523 MB) |

The selection was capped at 5,000:
- the newest 4,000 of the 7,319, which reach back to 10-30;
- plus a random sample of 1,000 older skills (seed 0).

## Safety checks (I re-ran these myself)

- **Binaries were hashed, not saved.** 185 skills hold 3,718 binary files. Each was recorded as path, size and sha256 only. They include 10 Windows executables, 1 ELF file, 21 zip and 2 gzip.
- **Nothing executable is on disk.** A walk of `skills/` found:
  - 0 symlinks;
  - 0 files with an exec bit;
  - 0 files starting with `MZ`, `\x7fELF` or `PK`.
- **Every file matches ClawHub.** Each saved file's sha256 matched ClawHub's file list (0 mismatches, worker check).
- **Nothing was run or installed.** No skill content was executed or installed, and nobody has read it yet.
- **Download counts moved.** Each download may have added 1 to that skill's public download count, because ClawHub counts one per IP per day.

## Labels available

- **Malicious, hidden and removed skills are absent.** The list only returns active skills, so this set has no taken-down malicious skills.
- **Only per-version ClawScan works as a label.** At the skill level, all fetched skills read "not suspicious", and the `nonSuspiciousOnly` filter removes nothing.
- **ClawScan's verdict on the latest version** (I recomputed it from `MANIFEST.csv`):

| group | downloaded | suspicious | share |
|---|---|---|---|
| new (newest 4,000) | 3,900 | 1,195 | 30.6% |
| older sample | 995 | 552 | 55.5% |
| all | 4,895 | 1,748 (+105 with no verdict) | 35.7% |

## New skills per day (supply)

- Over the 60 full days up to 11-30, the mean is 120.1 per day. The median is 114.5 and the range is 16–338.
- The last 30 days averaged 123.8 per day; the 30 days before that averaged 116.5.
- This is a lower bound, because skills that were later removed or hidden are not counted.
- It confirms the low end of the earlier estimate of 119–142.

What this means for the task layers (my arithmetic, not a decision):

| per week (about 840 new skills) | per week | 1,050 needed per 경기 |
|---|---|---|
| all new skills, random-normal layer | about 840 | about 1.25 weeks |
| ClawScan-suspicious new skills, hard-negative candidates | about 260 (30.6%) | about 4 weeks |

- Conflict 7 (weekly 경기 vs hard-negative supply) is still open. The new numbers make the hard-negative gap concrete: about 4 weeks to fill one 경기 from ClawHub alone.
- The ClawScan-suspicious skills may hide real malicious skills that have not been taken down yet. Stage 0 (the human label check) applies to them.

## Fixes during the run

- **03:15Z crash at 4,117.** A ZIP stored directory entries without a trailing "/". The script wrote them as 0-byte files, and the next nested file failed.
- **The fix:**
  - Directory entries are now detected and skipped, by `is_dir()`, by the mode bit, or as a 0-byte parent name of other entries.
  - An error in one skill is now recorded, that skill's partial folder is removed, and the run continues.
  - The affected skill now extracts all 236 real files.
- **Retries.** The 5 skills that had hit temporary server errors were retried once.

## Not checked

- No public ClawHub figure was found to check the per-day counts against.
- Whether the "clean" skills are truly benign: none was hand-checked.
