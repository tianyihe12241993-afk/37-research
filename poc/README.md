# winnow-scanner (M1: signals, no scoring yet)

Static scanner for agent skills (a folder with a `SKILL.md`). It reads skill
files as text only: it never executes, imports or installs anything from a
skill and never fetches links named in it.

**M1 status:** intake and hidden content (L0), structure reading (L1) and
signals (L2) work: the engine lists what a skill can do (`capabilities`) and,
through `analyze()` or `scan --signals`, each action with its context. Chains
(L3) are still a stub and nothing is scored, so every report has risk 0.0,
level `low`, and a summary and `limits` line saying so. Such a report says
nothing about safety. Brief: `M1_BRIEF.md`.

Output contract: `../design/poc/report.schema.json` (`winnow.report/0.1`).
Request rules: `../design/poc/API_CONTRACT.md` v0.2.

## Layout

| Module | Layer | Job |
|---|---|---|
| `intake.py` | L0 | validate the file list (count, size, path rules, binaries, long lines), `bundle_sha256` |
| `hidden.py` | L0 | invisible characters, padding, long lines, HTML comments, dot-folders; matching copy of each line; hidden regions |
| `decode.py` | L0 | base64 / hex runs, 2 levels, 32 blobs and 256 KB decoded per skill |
| `structure.py` | L1 | file kinds; `SKILL.md` frontmatter (64 KB cap, no YAML anchors/aliases), `allowed-tools`; markdown blocks, fences, inline code, consent window |
| `py_ast.py` | L1 | Python via `ast.parse` only (never compiled or run); intra-function secret flow; line fallback on parse errors |
| `shell.py` | L1 | shell / PowerShell lines: download-and-run, installs, persistence, sends, secret reads |
| `js.py` | L1 | JS / TS line patterns |
| `prose.py` | L1 | markdown / text sentences: agent instructions, scanner-addressed text, file references, payments |
| `patterns.py` | L1 | URL / host / email / secret-path helpers; host lists in `data/` |
| `signals.py` | L2 | readers -> `Signal(Action, Context)`; closed kind vocabulary; capabilities |
| `chains.py` | L3 | stub, returns `[]` |
| `score.py` | L4 | chains -> risk, family, level (placeholder thresholds 0.40 / 0.80) |
| `report.py` | L5 | report dict |
| `engine.py` | - | `analyze(files, *, withheld=0, skipped=())` -> `Analysis` (bundle + signals); `scan(files, *, scan_id, created_at, withheld=0, skipped=())` -> report; pure, no I/O |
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
nice python3 -m winnow_scanner scan PATH [--json-lines | --signals]
```

`--signals` prints one JSON line per skill: `{"skill", "name", "capabilities",
"flags", "signals": [{"rule", "kind", "target", "span", "via", "context",
"detail"}]}` (not part of the report schema).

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
finished engine should give. The M1 engine lists their signals
(`tests/test_signals.py` checks the table in `M1_BRIEF.md` section 6) but does
not score them yet.

## Benign smoke (M1 acceptance run 3)

```
nice python3 tools/m1_smoke.py   # counts only; writes out/ (gitignored)
```
