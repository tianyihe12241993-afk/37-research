# winnow-scanner (M0: engine skeleton)

Static scanner for agent skills (a folder with a `SKILL.md`). It reads skill
files as text only: it never executes, imports or installs anything from a
skill and never fetches links named in it.

**M0 status:** the engine is a skeleton. Intake (L0) and structure (L1) work;
signals (L2) and chains (L3) are stubs, so every report has risk 0.0, level
`low`, and a summary and `limits` line saying that no detection rules are
active yet. Such a report says nothing about safety.

Output contract: `../design/poc/report.schema.json` (`winnow.report/0.1`).
Request rules: `../design/poc/API_CONTRACT.md` v0.2.

## Layout

| Module | Layer | Job |
|---|---|---|
| `intake.py` | L0 | validate the file list (count, size, path rules, binaries, long lines), `bundle_sha256` |
| `structure.py` | L1 | file kinds; `SKILL.md` frontmatter (64 KB cap, no YAML anchors/aliases) |
| `signals.py` | L2 | stub, returns `[]` |
| `chains.py` | L3 | stub, returns `[]` |
| `score.py` | L4 | chains -> risk, family, level (placeholder thresholds 0.40 / 0.80) |
| `report.py` | L5 | report dict |
| `engine.py` | - | `scan(files, *, scan_id, created_at, withheld=0, skipped=())` -> report; pure, no I/O |
| `collect.py` | - | folder / zip -> per-skill file lists (local runner, later the CLI) |

Dependencies: Python 3.11+ (tested on 3.12 and 3.14), PyYAML. Tests also use
`jsonschema` when it is installed (schema checks are skipped otherwise).

## Tests

```
cd poc
nice python3 -m unittest discover -s tests
```

## Local runner

```
nice python3 -m winnow_scanner scan PATH [--json-lines]
```

PATH is a folder or a `.zip`. Every folder holding a `SKILL.md` is one skill
(nested skills are separate). `--json-lines` prints one report per line;
without it, one short text line per skill. A skill rejected by intake prints
`{"skill": "<dir>", "error": {"code": ..., "message": ...}}` and the run goes
on. A summary (skills, reports, intake errors by code, crashes, timings) goes
to stderr. Files the CLI contract withholds by default (`.env`, keys,
`.git/`, `node_modules/`, ...) are not read and are counted as withheld.
Symlinks are never followed; zips are read in memory with limits (5 MB
compressed, 20 MB uncompressed, 500 entries, compression-ratio guard).

## Examples

`examples/<id>/files/` holds five inert, made-up skills (hosts under
`.invalid`, fake secrets) and `examples/<id>/expected.json` the verdict a
finished engine should give. The M0 engine detects nothing; tests only check
that the expected evidence lines exist.
