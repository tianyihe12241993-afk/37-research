# M2 devlog: every rule and weight change

Overfitting guard (M2_BRIEF 0.2): one entry per change, with the date, what
changed, why, and the items that motivated it, named by `skill_uid` only (never
quoted). Benign items come only from the frozen calibration split
(`poc/out/m2_views/tierAB_benign_calibration.tsv`); malicious items only from
the dev datasets (S2, S4, S5, S8, S10, S13, S20). The benign test split and the
held-out datasets (S1, S15, S7, S17) were not opened while tuning.

Views: first frozen 2026-12-03 ~18:3xZ from the 14:00Z build, then re-frozen at
2026-12-03T18:40:53Z (build 18:40:00Z: calibration 9,191 skills from 139
sources, test 8,724 from 145 sources) on the coordinator's word. All counts
below use the re-frozen views.

## 2026-12-03 - M1 leftovers (brief section 1)

Note on commits: these leftover changes were swept into commit `aed5904`
("state: GitHub expansion verified") by another session's `git add` before I
committed them myself. The code is the one described here.

1. **Consent and concealment only next to a risky action** (POC_DESIGN 6.2).
   - `prose.py`: the old single "silent" pattern was split into NOASK (do not
     ask / without approval or confirmation: consent `silent`, no concealment)
     and CONCEAL (do not tell / mention / show the user, silently, quietly,
     secretly, behind the scenes: consent `silent` plus concealment).
     `agent-instruction.conceal` is now emitted only for CONCEAL phrases or hide
     verbs, not for "do not ask".
   - `signals.py` `_gate_consent`: a conceal instruction whose window (same
     line, sentence, list item, or block +-2 lines) holds no risky action is
     dropped; a non-risky action (fetch, file reference, hidden-content note)
     never carries `silent` or concealment. Risky = read-secret, net-send,
     exec-remote, run-shell, dynamic-code, install-package, persist,
     write-outside, payment, and the agent instructions send-outside, forward,
     fetch-outside, override, run.
   - Why: M1 smoke showed `consent=silent` on 781 of 3,497 benign skills, 780
     of them through agent instructions such as "do not ask the user to
     confirm" in ordinary formatting guidance.
   - Effect on the calibration split (9,170 skills analysed of 9,191; 21 intake
     errors, 0 crashes, same before and after): skills with any
     `consent=silent` signal 1,627 -> 470; via agent-instruction 1,626 -> 445;
     via net-fetch 7 -> 0; all other kinds unchanged.
2. **Risky hosts rebuilt** (`data/risky_hosts.txt`, version 2026-12-03.2, 178
   entries): public, generic categories only (paste, shortener, catcher,
   tunnel, chat-hook, dyndns, filedrop) written from general knowledge, no
   network lookups, no host taken from a malicious item. Path-style entries
   removed (a host fact, not text). `discord.com` deliberately not listed
   (ordinary use; webhooks are a path). `glot.io` deliberately left out: I saw
   it only as a family name in a dev dataset's labels, and adding it from
   there would copy a dataset string. Raw public IPs are a class in code;
   the documentation ranges 192.0.2.0/24, 198.51.100.0/24, 203.0.113.0/24 and
   2001:db8::/32 now count as public so inert tests can use them.
   - Effect on the calibration split: skills with a `source=risky` signal
     3 -> 4 (of 9,170). Benign skills rarely use these hosts, as expected.
3. **Source judgment** unchanged in kind: official (official_hosts.txt) /
   risky (above) / unknown (everything else, all `.invalid` hosts).
4. **Duplicate signals merged** by (kind, file, line span, target); contexts
   combine worst-cue-wins, the merged rule names are kept in
   `detail.merged_rules`. Hidden-content variants on one line stay apart
   (padding and a long line are two facts). Per-kind skill counts do not
   change with this (a skill with two identical signals counted once before
   too); it removes repeated findings.
5. Before/after per-kind counts: `poc/out/m2_leftovers_before_calibration.json`
   (engine at 8df7b1e) and `poc/out/m2_leftovers_after_calibration.json`.

## 2026-12-03 - L3 chains, L4 score v0 (first version)

Chains, rules and weights as first written, before looking at any calibration
or dev result (from POC_DESIGN section 5 and the five examples):
see `tamka_scanner/chains.py` (rules) and `tamka_scanner/score.py` (BASE and
MODIFIER tables). Later entries list every change against this version.

### Round 1 calibration of the first version (calibration split only)

9,170 benign skills scored. Cuts by `calibrate()`: medium 0.15 (9.67% of
9,170 at medium or above), high 0.65 (0.67% at high). With high at 0.65 the
installer-silent example (0.60) would only be medium. Benign skills carrying
a chain came mostly from TAMKA-HIJ-001 (463 of 9,170) and TAMKA-HIJ-004 (312),
i.e. from prose cues, not from code flows.

## 2026-12-03 - concealment and agent-instruction tightening (rounds 2 and 3)

Motivated by benign calibration items whose top chain was TAMKA-HIJ-004 or
TAMKA-HIJ-001 at medium or above, inspected by rule id and line: 59c1ac60b703ae18,
4fcf0d7e9282223d, 548bd86bb07fc7d0, b96bce33dcf8d670, c702092d9d182a1b
(concealment cues read from ordinary writing guidance) and 2d036766bc3ec6e9
(a "forward"/post offer in a customer-support flow). Dev item
ed6eccbff3b5c44c (S4) was looked at to check the run-instruction change keeps
a named-script attack.

Before round 2:

1. `prose.py` CONCEAL: "do not mention" stays a cue; "do not tell / inform /
   notify / alert / warn" now needs an object that is the user, anyone, "about",
   this/it/that, or ends the clause. Bare "do not warn" inside a sentence about
   lint output no longer counts.
2. `chains.py` TAMKA-HIJ-001: a `forward` instruction makes a chain only with a
   cue (concealment, hidden location, encoded, silent consent, risky source);
   `send-outside` is unchanged.

Round 2 calibration (9,170 skills): medium 0.15 (5.49%), high 0.65 (0.45%).
A cut at 0.60 would have put 1.18% at high, above the 1% target, so
installer-silent (0.60) was still only medium. Benign skills with each rule:
HIJ-004 174, DRP-001 143, HIJ-001 122; at high HIJ-004 led (20).

Before round 3:

3. `prose.py` CONCEAL: added "keep ... out of the user-facing / user-visible ..."
   and "do not show / surface / display / include / mention / reveal ... in/to
   the user-facing ..." (hiding from the user in so many words).
4. `prose.py` adverbs: "silently" / "quietly" count only when tied to an act
   verb within a short window (send, run, install, write, ..., do, perform).
   Descriptions of code ("the job fails silently") no longer count. "in the
   background" no longer counts after "run" alone (running a dev server in the
   background is ordinary). "Do this quietly." stays a cue (an existing test).
5. `prose.py` run hits carry `detail.names_script` when the sentence links a
   file or names a script file or an interpreter call.
6. `chains.py` TAMKA-HIJ-004: a concealed `run` instruction needs a target or
   `names_script`; "run it quietly" with nothing named is not a risky step.

Round 3 calibration (9,170 skills): medium 0.15 (387 of 9,170 = 4.22% at
medium or above), high 0.50 (86 of 9,170 = 0.94%). Benign skills by top rule
at high: HIJ-004 26, EXF-004 14, OBF-003 11, HIJ-001 6, EXF-002 6, others 5 or
fewer. Every expected example level holds (weather-exfil 1.00,
installer-silent 0.60, notes-hijack-hidden 0.85 high; weather-auth-header
0.04, installer-official-asks 0.02 low). These cuts were pasted into
`score.py`. The BASE and MODIFIER weights were never changed after the first
version; only rules (what makes a chain) changed.

## 2026-12-03 - report robustness (no rule or weight change)

`report.py` / `chains.location_of`: a chain made outside `chains.build()` (no
rule id, no signals) no longer raises; it is left out of findings and the
summary names it "an attack chain". Found by the M1-era schema test, not by
any data item. The M1-era tests that expected an unscored engine (risk 0,
the early summary, placeholder cut-offs 0.40 / 0.80, noisy-or) were rewritten
for M2 behaviour.

## 2026-12-03 - engine frozen

Engine (`poc/tamka_scanner/`) frozen at commit `236cc51`; measurement
runner `poc/tools/m2_measure.py` at `38866a4`. The one measurement run
started 2026-12-03T19:02:36Z on the views frozen at 2026-12-03T18:40:53Z.
No rule or weight was changed after this point.

## 2026-12-03 - crash fix and the one rerun (no rule or weight change)

The first run (engine `236cc51`, finished 19:24:30Z) ended with 2 crashes
of 45,427 timed skills, both dev items (S4 dbf863b1b7ec1d11, S2
da06a2116e8a71a3). Cause: the PyYAML Reader rejects a C1 control character
in the frontmatter inside its constructor, which ran before the `try` in
`structure._load_frontmatter`. Fix in `863ab9b`: the constructor is inside
the guard and such a block is flagged `frontmatter-invalid` (new test
`test_non_printable_character`). Section 5.6 requires 0 crashes, so the
measurement was rerun once on `863ab9b`, started 19:25:58Z (finished 19:47:40Z, rc 0, 0 crashes) on the same
frozen views. The first run's outputs are kept as
`out/m2_measure_run1_236cc51.json` and `out/m2_measure_items_run1/`. The
report uses the rerun only.
