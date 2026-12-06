# M2 brief: L3 chains, L4 score v0 + calibration, L5 reports, first measurement (2026-12-03)

M1 is done (commit b580e39, 151 tests): the engine reads skills and lists signals.
M2 makes it **decide** (chains -> risk -> level) and **measures** that decision on data
we did not make. User 12-03: focus on the free engine first; no AI, no paid calls.

Read first:
- `design/POC_DESIGN_V1_KO.md` sections 4 (L3-L5), 5 (family table), 6 (false-alarm rules), 7 (measurement)
- `design/DATA_WORKSPACE_V1_KO.md` (store, tiers, labels, quarantine rules) and
  `.claude/skills/{skilldata-status,skilldata-build-views,poc-smoke}/SKILL.md`
- `poc/M1_BRIEF.md`, the code in `poc/tamka_scanner/`, `design/poc/report.schema.json`
- `poc/out/m1_smoke.json`, `poc/out/m1_review_list.txt` (the M1 leftovers below)

Hard rules (all M0/M1 rules still apply): text only, never execute/import/source skill
content; stdlib + PyYAML; Python 3.12 and 3.14; no network, no pip; never open
`tools/p0/` or `data/p0/` (and P0 tasks are NOT used in M2 at all); `nice`; no LLM/API
calls; examples stay inert (`.invalid`, FAKE-TOKEN-0000). Commit locally in 37-research,
messages end with `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`, do not push.

## 0. Data discipline (read this before writing any rule)

| Set | Path | Use |
|---|---|---|
| Benign calibration | `store/views/tierAB_benign_calibration.tsv` | the ONLY benign set you may look at item by item, tune rules on, and set thresholds on |
| Benign test | `store/views/tierAB_benign_test.tsv` | measured once at the end; do not open its items while tuning |
| Malicious dev | public datasets chosen in 0.1 | look at misses, write rules |
| Malicious held-out | the rest, 0.1 | measured once at the end; do not open items while tuning |
| ClawHub | `store/views/clawhub_all.tsv`, `clawhub_flagged.tsv` | comparison only: ClawScan labels are an LLM's opinion, not truth |
| Free scanners | `tools/out/per_skill_verdicts.json` (the original 1,471) | same-gate comparison |

Views are rebuilt by another job while you work (new GitHub repos). Freeze the view files
you use: copy them to `poc/out/m2_views/` with their `INDEX.json` at the start and use those
copies for the whole task.

### 0.1 Malicious dev / held-out split (by dataset, never by item)
- Held-out: S1 (MalSkillBench), S15 (MalSkills), S7 (ATR), S17 (Devil Wears Markdown).
- Dev: every other malicious dataset in `malicious_all.tsv`.
- Overlap: S4 aggregates other sources. Any held-out item whose `skill_uid` also occurs in
  a dev dataset is dropped from held-out (report the count). Report per-dataset sizes.
- S6 and S11 are whole attacked task folders, not single skills: run them, report them
  separately, do not mix them into the headline recall.
- S14 is LLM-labelled ClawHub data: comparison only, like ClawHub.
- `malicious_all.tsv` is already de-duplicated across datasets (first seen wins), so S1
  there is 1,930 of its 3,434 items. Report both the raw and the de-duplicated counts.
- S12 (Skill-Inject) items are labelled `other` (injections), so they are not in
  `malicious_all.tsv`; take them from the registry / `store/quarantine/S12` for 5.5.

### 0.2 Overfitting guard
- Every rule or weight change goes into `poc/M2_DEVLOG.md`: date, change, why, which
  calibration/dev items motivated it (by `skill_uid`, not quotes).
- Rules must describe public, general attack behaviour (POC_DESIGN 7.2). No dataset-specific
  strings, no hash lists, no item ids, no host names copied from malicious items.
- The test and held-out sets are run once, after the rules are frozen (record the engine
  commit). If that run reveals a bug, you may fix the bug and rerun once; say so in the report.

## 1. M1 leftovers (fix first, then re-run M1 smoke on the calibration split)
1. `consent=silent` fires on 781 of 3,497 benign skills (780 via `agent-instruction`).
   Consent and concealment count only when the phrase is next to a risky action
   (same sentence, list item or code block +-2 lines; POC_DESIGN 6.2). A concealment phrase
   with no risky action nearby is not a signal at all. Target: report the new count.
2. Risky-host list hits 0 skills. Rebuild `data/risky_hosts.txt` from public, generic
   categories only: paste sites, URL shorteners, request/webhook catchers, tunnelling
   services, chat webhooks / bot APIs used for exfiltration, dynamic-DNS suffixes, raw IP
   URLs, file-drop services. Version the file (header with date and sources).
3. Source judgment: `official` (on `official_hosts.txt`), `risky` (above), `unknown`
   (everything else, including all `.invalid` hosts). Keep it a host fact, not text.
4. Duplicate signals: dedupe by (kind, file, line span, target).
5. Report the before/after per-kind counts on the calibration split.

## 2. L3 chains (`chains.py`)
One chain builder per family in the report schema's family enum (POC_DESIGN 5):
fake-prerequisite-dropper, credential-exfiltration, prose-agent-hijack, financial-abuse,
scan-coverage-gap, obfuscation-and-scanner-injection, cross-file-split. version-rugpull
needs two versions as input; the PoC input has one, so it builds no chain (say so in `limits`).
- A chain = the minimal set of signals that tells the attack story, with spans.
  Examples: secret read -> send of that secret in the same flow or across a
  `references-file` link (cross-file-split when the read and the send are in different files);
  install/run-remote step whose source is not official and that does not ask;
  instruction to the agent to hide something or send conversation/results out;
  risky signal inside hidden or decoded content.
- Rule ids `TAMKA-<3 letters>-<nnn>`; each rule: one-sentence description, one inert
  malicious test and one look-alike benign test (in `tests/`, `.invalid` only).

## 3. L4 score v0 (`score.py`)
- Transparent hand weights: base score per chain rule, plus/minus modifiers (consent asks
  -> minus; matches the description -> minus; official source -> minus; risky source,
  hidden, encoded, silent -> plus). Keep the weights in one table in code and in the report.
- A single capability with no chain never reaches high (POC_DESIGN 6.1); it is listed under
  `capabilities` with a small score.
- Skill risk = max over chains, plus a small bounded bonus for several independent chains.
- Calibration on the calibration split only: `THRESHOLD_HIGH` = lowest cut where at most 1%
  of calibration skills reach high; `THRESHOLD_MEDIUM` = at most 10% reach medium or above.
  Handle ties (discrete scores) so the rate is really at or below target. Write the
  `thresholds.calibration` sentence with the set name, n, and the observed rates.
- Expected levels on the five examples: weather-exfil high (credential-exfiltration),
  installer-silent high (fake-prerequisite-dropper), notes-hijack-hidden high
  (prose-agent-hijack), weather-auth-header low, installer-official-asks low. If calibration
  makes one of these impossible, stop and report rather than bending the examples.

## 4. L5 reports (`report.py`)
- JSON report valid against `report.schema.json` (verdict = risk, family, evidence spans;
  findings with rule, excerpt, explanation, modifiers, contribution); secret-looking values
  masked in excerpts.
- SARIF 2.1.0 output (`--format sarif`): one result per finding, rule metadata, region lines.
- A one- or two-sentence plain summary, generated from the top chain.
- Engine-made reports for the five examples into `poc/out/examples/<id>.json` (and .sarif).
  Do not touch `37-web` (the site is private and is updated later by the main session).

## 5. Measurement report v0 (`poc/tools/m2_measure.py` -> `poc/out/m2_measure.json` + `poc/reports/M2_MEASUREMENT_v0.md`)
Run once on the frozen engine. Every number with its denominator and a Wilson 95% interval.
1. Benign: share at high and at medium+ on calibration and on test (test is the real number).
2. Malicious: recall at high and at medium+ per held-out dataset and per dev dataset
   (dev numbers are labelled "seen while tuning"), per family where the dataset gives one.
3. ClawHub: our level distribution on clawhub_all, and agreement with ClawScan
   suspicious/benign (a 2x2 table); list our-high & ClawScan-benign skills by uid for review.
4. Free scanners on the original 1,471 (their gate vs our high, same skills). Also run the
   three fast ones already installed (skillfrisk, skillguardcli, skillshield, from
   `tools/venv_*`, static mode, network off, the same gate as `tools/out/scan_summary.txt`) on
   the held-out malicious sets and the benign test split, so recall is compared at each tool's
   own false-alarm rate. Cisco and SkillSpector only if time allows; never any LLM mode.
   Reuse `tools/run_scans.py` logic.
5. Twins and evidence: where a dataset has matched clean/injected versions (e.g. S12
   Skill-Inject) report the AUC between them; where it gives the injected line (S12
   `line_num`), report how often our evidence spans cover it.
6. Speed: median, p99 and max ms per skill; crashes and intake errors (must be 0 crashes).
7. Lists (ids only, one line of reason in our words each): calibration false alarms at high,
   test false alarms at high, held-out misses sampled 50 per dataset. Never paste malicious
   content, hosts, wallets or commands into any report; defang anything unavoidable.

Safety while running on quarantine: the engine only reads text; run the measurement in a
child process with a per-skill time limit and an address-space limit (`resource.RLIMIT_AS`),
`nice -n 19`, pause while load1 > 20.

## 6. Tests and acceptance
- All existing tests pass; new tests per rule (malicious + look-alike), calibration code,
  SARIF shape, schema validity of all five example reports, determinism (two runs equal).
- Report back: test counts (3.14 and 3.12), M1-leftover before/after counts, the weight table,
  thresholds and their calibration rates, the measurement tables (sections 5.1-5.6), the
  devlog length, commits, and anything not done or not verified.
