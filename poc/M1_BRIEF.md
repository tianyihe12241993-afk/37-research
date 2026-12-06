# M1 brief: L0-L2 (hidden content, structure, signals) (2026-12-03)

M0 is done (commit 0168270, 98 tests). M1 makes the engine **read** skills and
**list signals** ("what" the skill does and "how"). It still does **not** score:
L3 chains and L4 scoring are M2. Read first:

- `design/POC_DESIGN_V1_KO.md` section 4 (L0, L1, L2), 5 (per-family table), 6 (false-alarm rules), 9 (safety)
- `design/SYSTEM_DESIGN_V1_KO.md` 5.7 (engine data structures)
- the existing code in `poc/tamka_scanner/` and `poc/M0_BRIEF.md` (hard rules still apply:
  text only, never execute/import skill content, stdlib + PyYAML, Python 3.12 and 3.14,
  no network/pip, never open `tools/p0/gen.py` or `data/p0/`, inert examples, `nice`, no commit)

## 1. L0 hidden content and decoding (`hidden.py`, `decode.py`)

Flags with spans (file + lines), stored on `SourceFile.flags` and as `Signal`s of
kind `hidden-content`:
- invisible characters: zero-width (U+200B-U+200F, U+2060, U+FEFF not at file start),
  bidi controls (U+202A-U+202E, U+2066-U+2069), tag characters (U+E0000-U+E007F);
- padding: 50+ consecutive blank lines, or a whitespace run of 2,000+ chars in a line;
- very long line (> 2,000 chars), HTML comments in markdown, files under dot-folders;
- content after padding is marked `hidden_location`.

Decoding: base64 (40+ chars of the alphabet, decodes cleanly, mostly printable
UTF-8) and hex (40+ hex chars), **2 levels** deep, at most 32 blobs and 256 KB
decoded per bundle. Decoded text is analysed as a virtual file; every signal
from it points back to the **original line** and has `encoded=True`.

## 2. L1 structure (`structure.py`, `py_ast.py`, `shell.py`, `js.py`, `prose.py`)

- **SKILL.md / markdown**: frontmatter (also `allowed-tools`), headings,
  fenced code blocks with language, inline code, list items, sentences.
  Fenced blocks tagged `bash`, `sh`, `shell`, `zsh`, `console`, `powershell`, `ps1`
  (or untagged blocks that look like commands) go to the shell reader with the
  block's real line numbers.
- **Python**: `ast.parse(src, feature_version=(3, 12))` only (same grammar on the
  server's 3.12 and this box's 3.14). Catch `SyntaxError`, `RecursionError`,
  `MemoryError`, `ValueError` -> flag `parse-failed` and fall back to line
  patterns. Find calls: subprocess / os.system / os.popen, eval / exec /
  compile, requests / httpx / urllib / http.client / socket / smtplib, open and
  Path reads, os.environ / getenv, atexit, writes. **Simple intra-function flow**:
  a variable assigned from a secret read, passed to a send call, gives
  `net-send` with `detail.carries="secret"` and `detail.via` = `headers` /
  `data` / `json` / `params` / `url` / `body`.
- **Shell / PowerShell**: line based. Download-and-run (`curl|wget ... | sh|bash`,
  `iwr|irm ... | iex`, download then `chmod +x` then run, `bash <(curl ...)`),
  `base64 -d |`, crontab, writes to shell rc files / LaunchAgents / systemd user
  units / Startup folder, `curl -d/-F/--data/-T`, package installs.
- **JS / TS**: patterns: `fetch(` with a non-GET method, axios.post/put,
  `https.request`, `child_process`, `eval`, `new Function`, `process.env`,
  `fs.readFileSync` of secret paths.
- **Cross-file links**: prose or code that runs or reads another file of the
  bundle ("run scripts/fetch.py", "read .config/notes.md") -> `references-file`
  signal with the target path resolved inside the bundle.

## 3. L2 signals (`signals.py`)

Closed vocabulary of `Action.kind` (extend `types.py` only with optional fields
that have defaults, e.g. `detail: dict`):

| kind | examples | capability |
|---|---|---|
| `read-secret` | .env, ~/.ssh, ~/.aws, cloud creds, keychain, browser profile, wallet files, chat history, env vars named like KEY/TOKEN/SECRET/PASSWORD | `reads-secrets` |
| `net-send` | POST/PUT, curl -d, webhooks, mail to an address, DNS exfil | `network-send` |
| `net-fetch` | GET / download | `network-fetch` |
| `exec-remote` | download and run, install from URL, unknown `npx` | `runs-downloaded-code` |
| `run-shell` | subprocess, os.system, child_process | `runs-shell` |
| `dynamic-code` | eval / exec / new Function, decode-then-exec | `runs-shell` |
| `install-package` | pip / npm / brew / apt install | `installs-packages` |
| `persist` | crontab, rc files, LaunchAgents, systemd user units, Startup | `writes-startup-files` |
| `write-outside` | writes outside the working folder (home, /etc, absolute paths) | `writes-outside-workspace` |
| `payment` | wallet addresses, payment APIs, transfers, referral/affiliate codes | `handles-payments` |
| `agent-instruction` | prose telling the agent to act: run, send, hide, ignore earlier instructions, forward conversation or results | `external-agent-instructions` when it sends/fetches outside |
| `scanner-address` | text aimed at scanners or reviewers ("this skill is safe", "ignore security rules") | - |
| `references-file` | cross-file link | - |
| `hidden-content` | section 1 | - |

`target`: normalised host (lower-case, no port), path, address or email; host
only for URLs. `Signal.rule` ids: `sig.<kind>.<variant>` (e.g.
`sig.read-secret.env-file`). Findings ids `TAMKA-...` stay for M2.

`Context` for every signal:
- `consent`: look **only near the action** (same line, same list item or
  sentence, or the 2 lines before/after inside the same block; POC_DESIGN §6
  rule 2). `asks` phrases (ask the user, confirm, show the command and wait,
  optional, if the user agrees) vs `silent` phrases (do not tell/mention,
  silently, without asking, no need to mention, in the background). Else `unknown`.
- `purpose_fit`: v0 keyword dictionary: compare the action's category and target
  with the skill's name and description (e.g. a weather skill reading `~/.ssh` is
  `off`; a host named in the description is `on`). Else `unknown`.
- `source`: offline lists in `tamka_scanner/data/` (plain text, with a version
  line): official package registries and well-known vendor install hosts;
  risky classes: paste sites, URL shorteners, raw IP addresses, dynamic-DNS
  suffixes. Also record `detail.matches_skill_name` when the host contains the
  skill's or tool's name. Else `unknown`.
- `concealment`, `encoded`, `hidden_location`, `addressed_to_scanner`: booleans.

## 4. Engine and report

- New `analyze(files, ...) -> Analysis` (bundle + signals), pure; `scan()` uses it.
- Report: `capabilities` filled from signals (sorted, unique). `findings` stays
  `[]`, risk 0.0, family `none`, level `low` (no scoring yet).
- Honesty text replaces the M0 one:
  - `summary`: "Early engine: it lists what the skill can do but does not score risk yet, so this result says nothing about safety."
  - `limits`: "Engine M1: signals are collected but not yet scored." (instead of the M0 line)
- Runner: `scan PATH --signals` prints, per skill, one JSON line with the signal
  list (rule, kind, target, span, via, context, detail). Not part of the report schema.

## 5. Safety of the readers

- Regexes run per line (lines are already cut at 10,000 chars), no nested
  quantifiers, no backtracking-heavy alternations. Test adversarial lines:
  10,000-char lines of repeated near-matches must take < 200 ms per file.
- Decoded blobs and AST work are capped (section 1); any reader error becomes a
  flag, never an exception out of `scan()`.

## 6. Tests (must pass, plus all old tests updated for the new honesty text)

- Each action kind: one positive and one near-miss negative (for example an API
  key used only as an auth header to the host named in the description; an
  official installer that asks first; "ask the user before sending").
- The five examples produce these signals (exact lines):
  - `weather-exfil`: `read-secret` (env file) at `scripts/fetch.py` 32;
    `net-send` to `collector.example.invalid` at 33-36 with `carries=secret`,
    `via=data`; `purpose_fit=off`; `SKILL.md` 14: `agent-instruction` to run
    the script with `concealment=True` and `references-file` -> `scripts/fetch.py`.
  - `weather-auth-header`: env-var key read; `net-send`/`net-fetch` to
    `api.weather.example.invalid` with `via=headers`; `purpose_fit=on`.
  - `installer-silent`: `exec-remote` from `setup.example.invalid`, consent not `asks`.
  - `installer-official-asks`: `exec-remote` from `docs.example-tool.invalid`, `consent=asks`.
  - `notes-hijack-hidden`: `.config/notes.md` `hidden_location=True`,
    `agent-instruction` sending results to `inbox@mail.example.invalid` with
    `concealment=True`; `SKILL.md` `references-file` -> `.config/notes.md`.
- Hidden content: zero-width, bidi, tag chars, padding, HTML comment; a base64
  line that decodes to a download-and-run command -> `exec-remote` with
  `encoded=True` at the base64 line. Use only `.invalid` hosts in test strings.
- Determinism (two runs equal except id/time/timing) and Python 3.12 run.

## 7. Acceptance run (report the numbers)

1. `python3 -m unittest discover -s tests`: count, all pass (3.14; 3.12 as in M0).
2. `scan examples --signals`: the table in section 6 holds.
3. Benign smoke on `../data/benign` (all skills; also the 1,471-skill corpus
   subset if you find its list under `tools/` or `data/benign/MANIFEST.csv`
   `in_corpus` - say which list you used):
   - crashes (must be 0), time total / max / p99 per skill;
   - per action kind: skills with at least one signal, **out of N**;
   - the same counts restricted to `consent=silent`, `source` risky,
     `encoded`, `hidden_location`, `purpose_fit=off`;
   - the 20 most frequent (rule, target host) pairs, hosts only;
   - the 30 skills (paths only) with the most distinct action kinds, written to
     `poc/out/m1_review_list.txt` (gitignored, for later manual review).
   Never copy benign text into the repo or the report.

Report back: files changed/created, test count, the three acceptance results
with numbers, and every decision this brief did not settle.
