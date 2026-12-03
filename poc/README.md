# winnow-scanner (M2: chains, score v0, reports)

Static scanner for agent skills (a folder with a `SKILL.md`). It reads skill
files as text only: it never executes, imports or installs anything from a
skill and never fetches links named in it.

**M2 status:** L0-L2 as in M1, plus chains (L3: 17 rules `WNW-<fam>-<nnn>` in
`chains.py`, one attack story each), score v0 (L4: hand-set base weight per
rule plus modifiers, one table in `score.py`) with cut-offs calibrated on real
benign skills (medium 0.15, high 0.50: 0.94% of 9,170 benign calibration
skills reach high), and reports (L5: JSON report, SARIF 2.1.0, plain summary).
version-rugpull is not checked (one version per scan; `limits` says so). Risk
is an estimate, not proof either way. Briefs: `M1_BRIEF.md`, `M2_BRIEF.md`;
every rule change: `M2_DEVLOG.md`.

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
| `chains.py` | L3 | signals -> chains: 17 rules, attachments (launching lines, nearby hide-it lines), modifiers |
| `score.py` | L4 | chains -> risk, family, level; weight table; `calibrate()` |
| `report.py` | L5 | report dict (findings with masked excerpts), summary, `to_sarif()` |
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
nice python3 -m winnow_scanner scan PATH [--json-lines | --signals | --format sarif]
```

`--signals` prints one JSON line per skill: `{"skill", "name", "capabilities",
"flags", "signals": [{"rule", "kind", "target", "span", "via", "context",
"detail"}]}` (not part of the report schema).

PATH is a folder or a `.zip`. Every folder holding a `SKILL.md` is one skill
(nested skills are separate). `--json-lines` prints one report per line;
`--format sarif` prints one SARIF 2.1.0 log for all skills (one result per
finding, artifact paths prefixed by the skill folder); without a flag, one
short text line per skill. A skill rejected by intake prints
`{"skill": "<dir>", "error": {"code": ..., "message": ...}}` and the run goes
on. A summary (skills, reports, intake errors by code, crashes, timings) goes
to stderr. Files the CLI contract withholds by default (`.env`, keys,
`.git/`, `node_modules/`, ...) are not read and are counted as withheld.
Symlinks are never followed; zips are read in memory with limits (5 MB
compressed, 20 MB uncompressed, 500 entries, compression-ratio guard).

## Examples

`examples/<id>/files/` holds five inert, made-up skills (hosts under
`.invalid`, fake secrets) and `examples/<id>/expected.json` the verdict a
finished engine should give. The M2 engine gives every expected level and
family (`tests/test_engine.py`); its reports are in `out/examples/<id>.json`
and `.sarif` (regenerate with the CLI).

## Calibration and measurement (M2)

```
nice -n 19 python3 tools/m2_calibrate.py --dev   # cut-offs from the benign calibration split
nice -n 19 python3 tools/m2_measure.py           # the one frozen-engine measurement run
```

Both read the frozen views in `out/m2_views/` and print numbers and ids only.

## Benign smoke (M1 acceptance run 3)

```
nice python3 tools/m1_smoke.py   # counts only; writes out/ (gitignored)
```
