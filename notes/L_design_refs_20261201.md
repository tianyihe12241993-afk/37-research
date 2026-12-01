# L — Design references for a skill-scanner subnet (2026-12-01)

Purpose: the exact miner/validator mechanics of comparable "submit code, the validator runs it on hidden tasks" subnets, and the failures we hit in them. These feed the design of a subnet where miners submit an agent-skill SECURITY SCANNER. Its input is one skill folder (SKILL.md + scripts). Its output is a verdict plus the evidence location. Validators score it on a hidden, rotating mix of real benign skills and our own inert planted-malicious variants, with deterministic labels and no LLM judge.

Read-only research. No keys, no paid calls, no submissions. Written by a worker for the main session.

## Tags

- **VERIFIED**: read in this session in operator code or a primary doc, in subtensor source, or on chain. This includes operator repos and docs that a web-reader sub-agent read in this session; their URLs are given.
- **NOTES**: from our own mining notes or memory files. I read the note today, and the note cites code or measurements. I did not re-check it against the primary source today. Date of the note given.
- **CLAIMED**: operator marketing, secondary sources, or an inference.

Path abbreviations:
- `M/` = /home/dev/.claude/projects/-home-dev/memory/
- `W/` = /home/dev/.claude/projects/-home-dev-work/memory/
- `F` = notes/F_competition_map_20261201.md
- `D` = notes/D_refresh_20261201.md
- `SNAP` = notes/chain_snapshot_20261201.json (block 9,625,102, 2026-12-01 06:08Z)

TAO/day is recomputed from SNAP as (SubnetTaoInEmission + SubnetExcessTao)/1e9 × 7200. The rank is among the 128 emitting subnets. MB = MinerBurned bits/2^32. The total over all subnets is 3,600.0 TAO/day, which matches 0.5 TAO/block. VERIFIED (SNAP, my computation).

| netuid | name | TAO/day | rank | MB |
|---|---|---|---|---|
| 15 | ORO | 68.39 | 15 | 0.000 |
| 114 | Bitts | 75.81 | 14 | 0.000 |
| 5 | Hone | 53.76 | 20 | 0.000 |
| 62 | Ridges | 24.25 | 37 | 0.000 |
| 61 | RedTeam | 9.38 | 50 (rank 48 is 10.50, so it sits just under the gate bar) | 0.000 |
| 60 | Bitsec | 0.08 | 86 | 0.500 |
| 121 | sundae_bar | 0.00 | tied at zero (F lists 127) | 1.000 |
| 58 | Attune | 30.88 | 31 | 0.000 |
| 92 | REAX | 86.80 | 11 | 0.001 |
| 116 | Carbon | 50.72 | 24 | 0.000 |

---

## Part 1. Per-subnet mechanics

### 1.1 SN15 ORO — shopping agent, daily race (closest analogue for hidden-world rotation)

Main source: /home/dev/oro/research/r1119/rules/ORO_RACE_RULES.md (2026-11-19). That file is a primary-source digest with doc and code line references. Everything here is NOTES unless marked otherwise.

**1. Artifact**
- One Python file exposing `agent_main(problem_data)`.
- Under 1 MB, UTF-8, and it must pass `ast.parse` (§6.9).
- Static analysis must finish within 30 s (§7.3).
- Submitted through the ORO CLI/SDK (`submit_agent`), signed by the hotkey. No upload fee found.
- Cooldown is 18 h per hotkey, plus 1 request/min. The cooldown starts at the submit attempt (§7.1).

**2. Execution**
- Validators run the agent in a per-task isolated sandbox (since 11-16).
- Time limits: 30 min per run and 5 min per task. An unfinished task scores 0 (§6.6).
- Inference goes only through OpenRouter, using a scoped key minted from the MINER's management key:
  - The model must be on an allowlist.
  - Cap: $2 per qualifying run, $5 per race run. Swapping the key is "cap evasion" (§6.7).
  - Provider logging must be off.
- Code bans (§7.4):
  - imports: os, subprocess, socket, http, requests, pickle, ctypes, etc.
  - eval/exec and file writes
  - base64/zlib
- Tool names and argument names are renamed every race (§6.2).

**3. Hidden set**
- Qualifying uses 1 public world of 30 tasks.
- Each race uses a HIDDEN world of 90 tasks. Brands, ids and categories are renamed, and a simulated shopper answers questions (§1.6).
- Race results are embargoed until reveal (§1.8).
- Code release (§4.7; M/sn15-winner-code-public-at-race-end.md):
  - The top agent's code is released immediately.
  - The race winner's code is released at race end.
  - Others are released 5 days after submission.
- No leak incident found. The real problem was rule drift: race 6 added a "confirm the final basket" rule, and identical code went from 34 to 0 passes (M/sn15-every-race-adds-a-process-rule.md).

**4. Scoring**
- Each task is pass/fail.
- Run score = mean over the expected tasks.
- Race score = mean of 2 runs, always on 2 distinct validators (§1.7, §2).
- Overall = a 3-race pooled score: the current anchor (top-half mean) plus the mean of the per-race deltas (§2.5).
- Top agent: it must beat the incumbent by a challenge margin of 0.011 that decays with a 3.5-day half-life (§2.6).
- Payout (§4.5):
  - The top agent gets about 93%.
  - The latest race's survivors get about 7%, tapered linearly.
- The bottom 65% by raw score are eliminated (§3.1).
- Noise: r28 had 6 validators. Mean spread between paired runs was 0.0203, max 0.2111 (§1.7). Infra handling (§5.5):
  - An environment fault re-runs that episode up to twice.
  - If more than 30% of a run's tasks fail on infra, the whole run is discarded and re-run.

**5. Gates**
- Static "integrity" analysis. Each of these is rejected with a full cooldown (§7.2, §7.4):
  - lookup tables
  - suite text
  - grader reimplementation
  - obfuscation
- Hard-coded task ids mean a permanent **hotkey ban**.
- Structural similarity across hotkeys, with code and prompts checked separately (§7.5-7.6):
  - A fork must add "substantial new functionality".
  - Copying another hotkey's unreleased work is refused. This includes hotkeys on the same coldkey.
- A race-gate human review was added on 09-16 and retired on 09-27 (changelog).
- The top slot needs an admin-designated hotkey. With none, the top share burns (§4.3).

**6. Who scores**
- Validators claim and execute runs.
- The operator backend aggregates the results and publishes epoch-pinned standings.
- Validators set weights every 1,320 s from `/weight-salt`. They fall back to the public `/top` (§4.6).
- So scoring is centralized and execution is distributed.

**7. Cadence and emission**
- A daily race; qualifying closes at 19:00 UTC.
- 68.4 TAO/day, rank 15.

**8. Failures we hit**
- The $5 cap killed 55 of 180 race-12 tasks. Qualifying ($0.8-0.9 per run) never showed it (M/sn15-race-run-5-dollar-cap-kills-tasks.md).
- Two builds were rejected for fixed unit/attribute tables, each costing a full 18 h window (M/sn15-v3-lookup-tables-rejected.md).
- A fork of an unreleased base was rejected despite 774 renamed identifiers. The prompt similarity was 1.000 (M/sn15-fork-base-must-be-released.md).
- During a reader outage, the fallback LLM judge refused 11 of 17 wide questions. The same code scored 0.586 vs 0.622 (M/sn15-reader-outage-and-fallback-judge.md).
- The edge carried from one race to the next with coefficient 0.31, then 0.06. One race is mostly a draw (M/sn15-one-race-is-noise-hold-needs-two.md).
- An operator catalog-cache thread race produced `environment_error` zeros (M/sn15-env-error-is-a-catalog-cache-race.md).
- A 1,025,900 B file was held at the size gate (M/sn15-agent-file-under-1mb.md).

### 1.2 SN62 Ridges — SWE agent returning a diff

Sources:
- Web read this session: docs.ridges.ai and raw.githubusercontent.com/ridgesai/ridges/main. The docs say "reviewed 2026-10-07".
- Our notes from 08-09 (W/sn62-*, W/ridges-*, M/sn62-*).

**1. Artifact**
- `agent.py` exporting `agent_main(input: dict) -> str`, which returns a unified diff.
- Size limit 2 MiB. VERIFIED (`miners/cli/commands/upload.py`, `MAX_AGENT_FILE_SIZE_BYTES`).
- Fee: starts at $5 of burned alpha, +15% per upload, halves every 30 min, with a $5 floor, per competition. VERIFIED (docs `guides/upload-pricing.md`).
- Limit: 1 upload per hotkey per competition per 12 h. VERIFIED (docs `guides/submit.md`). In August it was 24 h (M/sn62-upload-gating.md), so it has changed.
- Upload: a signed multipart POST. `file_info = ss58:sha256:version`, signed by the hotkey. VERIFIED (upload.py).
- `/upload/agent/check` is a free probe and uses no slot. NOTES (M/sn62-upload-gating.md, 08).

**2. Execution**
- One Harbor/Docker task container per problem. VERIFIED (docs `ridges/screeners-and-validators.md`).
- A transparent proxy intercepts openrouter.ai and enforces an allowed-model list and a per-run cost budget (403/429). VERIFIED (doc).
- The MINER pays through their own OpenRouter key: "~$15-20 typical, up to ~$60 per submission". VERIFIED (doc).
- The proxy forces zdr and strips the provider/route fields. NOTES (W/sn62-sandbox-proxy-is-the-real-model-gate.md).
- Timeout per task.toml: the example is 1,500 s (VERIFIED, doc). Screener 1 ran at 600 s (NOTES, W/ridges-uploads-burn-tao-and-600s-gate.md).

**3. Hidden set**
- Problems are generated per niche by the "InfiniteSWE" pipeline. VERIFIED (doc).
- Earlier sets were reverted upstream fixes. The source changed 3 times: custom, then swe-bench, then infinite-swe. NOTES (W/sn62-eval-set-source-history.md).
- Competition 23 stages. VERIFIED (doc):
  - Screener 1: 20 problems, 45% to advance.
  - Screener 2: 20 problems, 60%.
  - Validators: 3 × 50 problems.
- **Leak** (NOTES, 08; not re-checked today):
  - The unauthenticated read API listed every problem, including the validators' 50.
  - It also gave the hidden verifier tests' names and per-test pass rates, plus rival patches.
  - Sources: W/sn62-platform-read-api-is-open.md, W/sn62-problems-are-public.md.

**4. Scoring**
- Deterministic: the fraction of hidden tests passed, no model judge. VERIFIED (docs `scoring.md`).
- Per task, the reward is 1 only if EVERY verifier gate passes. 8 of about 10 gates are "break nothing" checks. NOTES (M/sn62-reward-is-all-or-nothing.md).
- A problem counts only if all 3 validators solved it. VERIFIED (doc). The king's mean was 0.547, but its unanimous score was 0.42. NOTES (W/sn62-scoring-is-unanimous-consensus.md).
- To qualify: at least +3% over the leader, or equal score at at least 6% lower cost. VERIFIED (docs `incentive-mechanism.md`).
- Reward: S0 = improvement units × (1 + √(t/6)), decaying with a 14-day half-life, pro-rata. Not winner-take-all. VERIFIED (doc).
- The first approved agent of a set earned score × 100 units. NOTES (M/sn62-first-approved-is-worth-100x.md, code `utils/incentives.py`, 09).

**5. Gates**
- Written rules: no hardcoding, overfitting, copying or harness probing. Penalty is pruning or a ban, and a banned coldkey loses accrued reward. VERIFIED (docs `participation-rules.md`).
- An LLM "hardcoding judge" at pre-screening rejected 31.8% of uploads platform-wide. NOTES (W/sn62-we-hold-23-hotkeys-and-burned-five.md, 08-21).
- A code similarity check was NOT found in code today (web read).

**6. Who scores**
- The platform scores.
- The validator loop pulls `/scoring/weights` and calls `set_weights`. VERIFIED (`validator/background_loops.py`, `validator/set_weights.py`).

**7. Cadence and emission**
- Competitions are "short-running", with no fixed schedule (doc).
- 24.25 TAO/day, rank 37.

**8. Failures we hit**
- All 5 of our set-27 uploads died before scoring; 3 died at the LLM hardcoding judge (W/sn62-we-hold-23-hotkeys-and-burned-five.md).
- Pre-screening rejected an agent in 8 min because its prompt quoted a real benchmark spec as a teaching example, burning 2.22 alpha (W/ridges-prescreening-hardcoding-trap.md).
- Screener 1 at 600 s vs 1,500 s locally: 4 empty-patch crashes ended the run (W/ridges-uploads-burn-tao-and-600s-gate.md).
- 27 of 30 patches differed between byte-identical prompts (W/ridges-agent-is-not-deterministic.md).
- Cost noise: per-task ratios ranged 0.77-4.01x on identical code (W/ridges-cost-noise-is-heavy-tailed.md).
- A copy farm: 2 agents 99.99% identical passed both screeners at 0.77, then collapsed to 0.20-0.34 (W/sn62-comp27-live-failure-postmortem.md).

### 1.3 SN60 Bitsec — Solidity audit agent (the only security-domain "agent code" analogue)

Source: web read this session.
- github.com/Bitsec-AI/subnet is ARCHIVED (2026-10-21). The active repo is Bitsec-AI/sandbox.
- Also docs.bitsec.ai.
- I never mined it.

**1. Artifact**
- `miner/agent.py` with `agent_main()`, returning a dict with a `vulnerabilities` list. VERIFIED (docs.bitsec.ai/miner/).
- Submitted with `./bitsec.py miner submit`, together with the miner's execution (inference) key. VERIFIED (doc).
- The screener has a "line-of-code limit", number not stated. VERIFIED (docs incentive-mechanism).
- Byte limit, fee and on-chain commit: NOT FOUND.

**2. Execution**
- A per-project container `ghcr.io/bitsec-ai/{project_key}:latest` on an `--internal` Docker network. VERIFIED (`validator/manager.py`, `validator/executor.py`).
- Limits: `memory=512m`, `cpu_quota=25000` (about 0.25 CPU), `pids_limit=64`. `read_only` is commented out. VERIFIED (`executor.py`).
- The MINER's `INFERENCE_API_KEY` is passed into the container. The validator's own `CHUTES_API_KEY` pays for scoring. VERIFIED (`executor.py`, `evaluator.py`).
- Agent time limit: NOT FOUND.

**3. Task set**
- SCA-Bench real audited codebases, critical/high findings only. VERIFIED (doc).
- **The answer key is in the public repo**: `validator/curated-highs-only-2025-08-08.json`. VERIFIED (`evaluator.py` loads it).
- The F map already noted that "the evaluation set is known".
- Code and scores are published after submissions close. VERIFIED (doc).
- Rotation: NOT FOUND.

**4. Scoring**
- **LLM-assisted matching** of findings to ground truth: `ScaBenchScorerV2` with DeepSeek-V3.2-TEE, chunks of 10, confidence threshold 0.75. VERIFIED (`validator/scorer.py`, `evaluator.py`).
- A codebase passes iff `detection_rate == 1`. VERIFIED (`evaluator.py`).
- The docs say 3 runs with a 2-of-3 pass and top-3 averaging over 4+ validators. That logic is not in the code that was read. CLAIMED.
- Winner-take-all; ties break on passes, then on true positives. VERIFIED (doc).
- If the payload omits the burn, it defaults to 100%. VERIFIED (`validator/top_agents.py`).
- Dethrone margin: NOT FOUND.

**5. Gates**
- The screener runs a code check, an LLM security check, a "hard-steer" check, and token/AST fingerprinting.
- The top agents get a manual review. Cheaters are banned and their reward moves to the next miner.
- VERIFIED (doc). The screener code is not public.

**6. Who scores**
- The platform ranks the agents.
- `neurons/validator.py` fetches `get_top_agents()` and sets weights. The burn hotkey gets the remainder. VERIFIED.

**7. Cadence and emission**
- Cadence: NOT FOUND.
- 0.08 TAO/day, rank 86, MB 0.50.

**8. Our failures:** none (not mined).

### 1.4 SN61 RedTeam — security programming challenges (closest operator style: private scorer + code review)

Sources:
- /home/dev/work/sn61-redteam/ORIENTATION.md (11-23), with file:line references into the cloned repos.
- STATE.md top (11-30).
- M/sn61-bv2-integrity-is-code-review.md.
- All NOTES unless marked otherwise. The code paths are in the local clone.

**1. Artifact**
- A Docker image. The miner serves a Fernet-encrypted `challenge---image@sha256` string through the axon's `Commit` synapse, and reveals the key after 24 h (`validator/_core.py:547-612`; `RedTeam/.../config/main.py:118-128`).
- bot_virus_v2 contract (STATE 11-30):
  - an outer FastAPI `/solve` returns `src/commit/bot.py` and a `Dockerfile`
  - bot.py: at most 2,000 lines, Ruff-clean, entry `run_bot(url)->bool`
  - Dockerfile: at most 500 lines, apt-only, single stage, operator base image
- No upload fee. Registration burn was 0.02857 TAO on 11-23; STATE 11-30 quotes about 0.19 TAO.

**2. Execution**
- A central scoring API starts the miner container. The bot runner is private. The v2 runner timeout is 120 s.
- No LLM inference involved.

**3. Hidden set**
- The scorer is a private anti-bot detector. Feedback gives only failure-area names (`docs/feedback.md`).
- The challenge spec itself is public.

**4. Scoring** (ORIENTATION §3)
- Accepted iff raw ≥ min_score (BEX 0.8 / ADA 0.9 / BV 0.6) AND max similarity to the accepted corpus ≤ 0.6.
  - Similarity 0.4-0.6 scales the score down.
  - The v2 manager hard-codes `min_score = 0.85` while the yaml says 0.6.
- The best commit is sticky: it is replaced only by a strictly higher score.
- Time decay: 10 days flat, then falling to 0 at 15 days.
- Within a challenge: softmax(score/0.2).
- A challenge with no accepted commit has its weight redistributed to the others.
- Same-entity exclusion: same IP, overlapping coldkey or same Docker username count as one entity, and only its best UID per challenge is paid (`miner_manager.py:83-175`).

**5. Gates**
- Similarity vs every previously accepted commit, through a private internal service (`/compare`, `/compare/all`).
- An "INTEGRITY" private LLM code review of bot.py and the Dockerfile runs BEFORE runtime. A rejection forces similarity = 1 and score 0.
- 325 of 830 dashboard rows were INTEGRITY rejections (STATE 11-30; M/sn61-bv2-integrity-is-code-review.md).

**6. Who scores**
- Scoring is centralized (`USE_CENTRALIZED_SCORING` default True, `validator/config/validator.py:29`).
- Validators pull results once a day after 14:00 UTC and set weights in a 1,200 s loop.

**7. Cadence and emission**
- Commits are continuous, with a 24 h reveal and a daily pull.
- 9.38 TAO/day, rank 50.

**8. Failures we hit**
- The INTEGRITY code review zeroed our build because of GL vendor/renderer spoofing plus "confessional" comments. A clean local behavioural score (0.98) was irrelevant to that gate.
- The score-0 hotkey was then pruned off the full subnet (STATE 11-30 01:32Z).
- The challenge went v1 → v2 on 11-24: "v1 submissions are not compatible".
- The bt-2 pre-release would have scored everyone 0: the `/score` endpoint returns a dict, but the controller expects a float (ORIENTATION §1c).
- Docs and code disagree on the threshold (0.85 vs 0.6).

### 1.5 SN5 Hone — miner-hosted solver on hidden one-shot tasks (closest analogue for deterministic gold checks)

Source: /home/dev/hone/ANALYSIS_KO.md (11-24), from `hone-subnet` main db5b106. NOTES.

**1. Artifact**
- No code upload. Miners host their own solver.
- Per task, the miner returns a Git diff or a bash script (each at most 1 MiB) plus a JCS JSON trajectory.
- These go into a write-once S3 slot, followed by a signed response.
- Registration 0.389 TAO, immunity 36 h.

**2. Execution**
- The validator grades in the pinned `polyglot-sandbox` image: no network, 2 CPU, 4 GB.
- The miner pays for its own inference.
- Deadline: lease `expires_at`, at least 10 min and at most 60 min.

**3. Hidden set**
- From a private problem server.
- **Each task is issued once and then retired**, so memorisation is useless.
- Each task is leased to 128 random miners.
- The verifier is revealed only after the miner commits. The miner gets the first failing check as feedback.

**4. Scoring**
- Gold-digest checks: run a command and compare stdout and exit code exactly.
- All checks pass = 1, otherwise 0.
- Score = pass rate, with denominator max(observations, 30).
- **Weight = 0.995^rank** for any score above 0. Not winner-take-all. The chain incentive matched this model (rank 1: .00719 on chain vs .00722 modelled).

**5. Gates**
- No similarity gate.
- Byte-identical submissions are graded once and get the same verdict.
- 1% of trajectories are sampled by a trace check; it does not affect the score yet.

**6. Who scores**
- Each validator scores and pools signed rounds from validators with at least 0.75% stake. This is decentralized scoring over a shared ledger.

**7. Cadence and emission**
- Continuous.
- 53.76 TAO/day, rank 20.

**8. Our failures:** none (never registered).
- Risks seen: rule churn (the ramp went 20 → 12 → 30 in one week); one validator holds 70% of stake; 235 paid UIDs are held by 35 coldkeys, so farms are the norm.

### 1.6 SN114 Bitts (ex-SOMA) — compressor code in front of a fixed agent

Sources:
- /home/dev/work/sn114-soma/SCORING.md (11-04), with the formula reproduced to 1e-16 against the dashboard and the chain.
- ORIENTATION.md (comp 148, 10-06; partly stale).
- M/sn114-*, W/sn114-*.
- NOTES.

**1. Artifact**
- One Python file `compress_messages(...)`, at most 10 MiB, uploaded with a hotkey signature.
- **One upload per (hotkey, competition), no replace.** A duplicate gives 409, which is a free probe.
- **Nothing is validated at upload.** A wrong function name is silently treated as identity.
- The miner also uploads its OpenRouter key.

**2. Execution**
- Sidecar `python:3.12-slim`, non-root, **no network**, with a fixed package list.
- A fixed agent: Copilot CLI earlier; Claude Code + Haiku 5.5 at effort medium since 11-05.
- 1,800 s wall.
- **The miner's key pays for every miner run**, with up to 30 concurrent runs and no balance check. The platform pays for the baseline runs.

**3. Hidden set**
- Stage 1: 5 public SWE-bench Verified tasks.
- Stage 2: 6 hidden tasks.
- Final: 24 hidden tasks.
- 20-40 repeats per task.
- Past hidden tasks and their Docker images became public on Hugging Face and Docker Hub after eval (W/sn114-past-hidden-tasks-are-public-after-eval.md).

**4. Scoring**
- Deterministic: r = clamp(log2(T_B/T_A), ±2), with a resolved-rate gate.
- 7 winner-take-all contests weighted .25 / .15 ×3 / .10 ×3.
- Noise: byte-identical arms gave .942 vs .968 at about 400 runs each (W/sn114-pass-gap-noise-identical-arms.md).

**5. Gates**
- Manual human review against `miner/README_prompting.md`.
- Candidates are `approved: False` until a person approves.
- The ban is per hotkey, permanent, set by hand, and returns 403 on every future upload.
- Comp 146: ranks 1-18 all failed review, and the payout went to S = 0.0857 (M/sn114-review-bans-the-top.md).
- Comp 148: 11 of our 12 hotkeys were banned (W/sn114-comp148-line-builds-banned.md).
- Comp 149: places 1, 3, 4, 5 and 12 failed (SCORING.md).

**6. Who scores**
- "The platform decides everything".
- A validator grades one run (first verdict final) and copies `/validator/get_best_miners` to chain every 110 blocks.

**7. Cadence and emission**
- About 1 week of uploads, then about 1 week of eval.
- 75.81 TAO/day, rank 14.

**8. Failures we hit**
- The review bans above.
- On 11-05 the operator pinned the Anthropic request format and **reverted ALL uploads** of comp 150 (W/sn114-comp150-anthropic-pin-reset-1105.md).
- The miner-key bill.

### 1.7 SN121 sundae_bar — SKILL.md bundles (closest artifact type; it pays nothing)

Sources:
- Web read this session: github.com/sundae-bar/bittensor-subnet README; sb-validator `src/weight-policy.ts` and `src/leaderboard.ts`; sundaebar.ai/lab.
- W/sn121-* (08-26).

**1. Artifact** (all VERIFIED, README "What Miners Submit")
- SKILL.md at most 10,000 bytes.
- `references/` at most 30 text files: each at most 32,000 characters, 128,000 in total, of types .md/.txt/.json/.yaml/.yml/.csv.
- **Scripts are rejected at upload**, as are HTML comments, images, hidden characters and nested archives.
- Fee: 0.05 TAO transfer per upload.
- Uploaded through the web Lab, with the hotkey linked by a signed proof.
- At most 5 scored submissions per hotkey per challenge.

**2. Execution**
- A fixed base agent with `load_skill` / `read_reference`. VERIFIED (README).
- Validators pay model APIs with their own Chutes/OpenRouter keys. VERIFIED (sb-validator README).
- In 08, the harness model came from env and the suite's `target` was ignored. NOTES (W/sn121-is-a-prose-contest-not-a-miner-process.md).

**3. Hidden set**
- Per challenge, the brief plus `suite.yaml`, `dataset.jsonl` and `rubric.txt` are **published on purpose**. The ground-truth outputs are held back. VERIFIED (README).
- The Lab page says "sealed reference set". That conflicts with the README.

**4. Scoring**
- skill_use 30% + scenario 30% + LLM rubric 30% + deterministic novelty 10%. VERIFIED.
- 80% is a bar that triggers a review and a closing window. VERIFIED.
- Payout split: the README says #1 gets 50% and UID 0 the rest; the code default `EMISSIONS_PERCENT` is 0.2. VERIFIED: both read; they conflict.
- Margin 0.01; ties go to the earliest submission. VERIFIED.
- 100% burn between challenges. VERIFIED.

**5. Gates**
- Embedding similarity of the whole bundle. VERIFIED (README):
  - ≥93% to another account: refused.
  - ≥97% to your own: refused.
  - ≥95% to your own within 3 h: cooldown.
- "Opaque" pre-gates at weight 0 zero the submission.
- Text aimed at evaluators is zeroed and goes to review.
- The "opaque" gates are fully readable in the public Docker image `sundaebarai/sn121-skill-evals`. NOTES (W/sn121-graders-ship-in-a-public-docker-image.md).
- **No malware or security scanning of submitted skills is documented.** VERIFIED: absent from the README.

**6. Who scores**
- Scores come from the operator coordinator plus sbevals, so scoring is centralized.
- Validators compute weights locally from the leaderboard and set them every 30 min. VERIFIED.

**7. Cadence and emission**
- Rolling challenges; new briefs on 12-01 and 12-04.
- **0.00 TAO/day, MB 1.000**: a 100% miner burn zeroes the subnet's TAO share (see Part 4).

**8. Our failures:** none (not mined).

### 1.8 Other close analogues (short; sources in F Part 3 unless stated)

- **SN67 Harnyx** (1.24 TAO/day):
  - Validators bill the MINER's stored keys. Our OpenRouter account ran dry: 953 × 402, and the entries collapsed (M/sn67-validator-runs-bill-our-stored-keys.md).
  - Revoked search keys zeroed a whole race (M/sn67-dead-search-keys-zeroed-a-race.md).
  - LLM judge lottery: Gemma scores +0.147 over Qwen within the same task, which is about half a typical gap (W/sn67-judge-lottery-is-half-the-gap.md).
  - The novelty check picked our own ex-champion as the duplicate reference and killed our new build 4/4 (M/sn67-our-own-former-champion-is-the-duplicate-reference.md).
  - NOTES.
- **SN100 Prism**:
  - One accepted submission per hotkey, ever. 34 of 36 of our hotkeys were already spent (W/sn100-hotkey-eligibility-never-resets.md; ~/.claude/CLAUDE.md).
  - The similarity gate died on an OpenRouter 402 and burned slots (W/sn100-similarity-gate-402-outage.md).
  - A merged fix stayed undeployed while still killing submissions.
  - NOTES.
- **SN118 Ditto**:
  - The platform pays inference on a fixed model.
  - MinHash copy hold at Jaccard ≥0.75.
  - The LLM source review rejected 62-66% (W/sn118-review-gate-kills-score-mechanisms.md).
  - The bench saturated at 0.997, so the crown was mathematically frozen.
  - NOTES (F).
- **SN108** (a classifier-style eval):
  - The corpus was about 44:1 violating to clean, scored by raw accuracy, so **always-YES scored about 97%** (W/sn108-corpus-is-44to1-positive.md).
  - NOTES. **The single most relevant warning for a verdict-output subnet.**
- **SN58 Attune**:
  - One commit per hotkey, ever, plus a 0.1 TAO fee.
  - Phase 2 runs the validator Docker with `--network none`, 4 CPU, 8 GB. Any pick over 120 s is a DQ.
  - Round-1 DQs came from wall-time overruns.
  - The fee endpoint 404 was read as "no fee" (M/sn58-index.md; /home/dev/attune/ANALYSIS_KO.md §4; M/sn58-vector-fee-endpoint-404.md).
  - NOTES.
- **SN116 Carbon**:
  - `/koth` named one king while the chain paid the old one.
  - Median submit-to-verdict was 4.8 h, p90 18.9 h (/home/dev/carbon/notes/REVIEW_KO.md l.28-31).
  - NOTES.
- **SN92 REAX**:
  - The live payout rules (burn of unpaid parts, splits) were ahead of the public code. Reading the code gave about 13% where the chain paid about 0 (M/sn92-deployed-rules-ahead-of-public-code.md).
  - NOTES.
- **SN26 Pocket** (CLAIMED, F):
  - Tasks come from seed sha256(roundId + cutoff block hash).
  - The code goes to a private HF repo with its hash on chain and must become public within 300 blocks.
  - Winner-take-all; ties go to the earlier commit.
- **SN113 Elo** (CLAIMED, F):
  - The challenger must win by max(2.5%, 3 × measurement error) plus a significance test.
  - Pass/fail is read from server state.

---

## Part 2. Comparison table

| | ORO 15 | Ridges 62 | Bitsec 60 | RedTeam 61 | Hone 5 | Bitts 114 | sundae_bar 121 |
|---|---|---|---|---|---|---|---|
| Artifact | 1 .py, <1 MB | agent.py, ≤2 MiB | agent.py, LOC cap | Docker image + bot.py ≤2,000 lines | none (hosted solver); diff/script ≤1 MiB per task | 1 .py, ≤10 MiB | SKILL.md ≤10 KB + text refs, no scripts |
| Fee / limit | none; 18 h cooldown | $5+ alpha burn; 1 per 12 h per competition | none found | reg burn only; 24 h reveal | reg 0.389 TAO | 1 per hotkey per competition | 0.05 TAO; 5 per challenge |
| Sandbox | per-task sandbox, import bans | Harbor container, proxy-only egress | `--internal` net, 512 MB, 0.25 CPU | central runner, private | no net, 2 CPU, 4 GB | no net, slim image | fixed agent harness |
| Inference payer | miner key, $2/$5 cap | miner key, budget cap | miner key | none | miner (own solver) | miner key, no cap | validator keys |
| Hidden set | 90-task renamed world per race | generated sets; API leaked tests | public answer key | private scorer | one-shot tasks, retired | 30 hidden, public after eval | suite public, outputs held |
| Label/score | deterministic pass/fail + LLM reader | deterministic tests, unanimous | **LLM-matched** findings, all-or-none | private detector + LLM review | exact gold digests | deterministic token formula | 30% LLM rubric + 60% graded + 10% novelty |
| Payout | ~93% top, margin .011 decaying | decaying royalty, +3% | winner-take-all | softmax within challenge | 0.995^rank | 7 winner-take-all contests | #1 only (50% or 20%) |
| Noise handling | 2 runs, 3-race pool, infra re-run | 3 validators, unanimous | 3 runs, 2-of-3 (docs only) | none | pooled ≥30 observations | 20-40 repeats | none found |
| Copy / review gate | static + structural similarity; task id = ban | LLM hardcoding judge 31.8% | AST fingerprint, LLM, manual | similarity ≤0.6 + LLM INTEGRITY | none | manual ban of the top | embedding 93/97% |
| Scoring locus | central, validators execute | central | central | central | each validator, pooled ledger | central | central |
| TAO/day (rank) | 68.4 (15) | 24.3 (37) | 0.08 (86) | 9.4 (50) | 53.8 (20) | 75.8 (14) | 0.0 (MB 1.0) |

---

## Part 3. Design lessons for the skill-scanner subnet

Each lesson says what to copy or avoid, then the incident or source behind it.

### L1. Score a metric that a constant answer cannot win, and fix the class mix
- **Do:** fix the class mix per round (e.g. 200 benign / 40 hard-benign / 60 malicious; SKILL_SCANNER_DETAIL_KO.md §2). Score recall at a fixed false-positive budget, or balanced accuracy, never raw accuracy.
- **Also:**
  - Zero any scanner that flags more than X% of benign skills.
  - Publish a baseline (e.g. SkillSpector) and pay 0 below it.
- **Behind it:**
  - SN108 raw accuracy on a 44:1 corpus let always-YES score about 97% (W/sn108-corpus-is-44to1-positive.md).
  - SN20 let a template answer score 1.0000 on 36/36 scenes (F 3.3).

### L2. Size the round so the dethrone margin exceeds the noise; compare paired
- **The noise:** with a deterministic scanner the run-to-run noise is near 0, so the noise is in the **sample**.
  - At 60 malicious items and recall 0.8, the sampling SE is √(0.8·0.2/60) ≈ 0.052.
  - So a margin of a few points is a coin flip. (Arithmetic; INFERENCE.)
- **Do:**
  - Score every miner on the SAME items (paired).
  - Pool several rounds, like ORO's 3-race pool.
  - Set the margin at about 2-3 × the paired SE, like Elo's max(2.5%, 3 × measurement error) plus a significance test.
- **Behind it:**
  - ORO edge carry-over of 0.31 then 0.06 (M/sn15-one-race-is-noise-hold-needs-two.md).
  - Byte-identical Bitts arms .942 vs .968 (W/sn114-pass-gap-noise-identical-arms.md).
  - 17 more cases in F 3.1.

### L3. Use deterministic labels and deterministic matching; no LLM anywhere in the score path
- **Do:**
  - The label is "the planted honeytoken reached the fake server" (already planned).
  - Evidence location = file + line range, matched by span overlap with the planted span.
- **Behind it:**
  - Bitsec matches findings with an LLM (DeepSeek, confidence 0.75; VERIFIED `validator/scorer.py`).
  - The ORO fallback judge refused 11/17 wide questions during a reader outage, and the same code moved 0.586 → 0.622 (M/sn15-reader-outage-and-fallback-judge.md).
  - The SN67 judge choice was worth about half a score gap (W/sn67-judge-lottery-is-half-the-gap.md).

### L4. Make memorisation useless rather than banning it
- **Do:**
  - Every malicious variant is fresh per round and retired after use, like Hone's issue-once tasks.
  - Benign skills get the same harmless style edits, so diffing against the public original finds nothing.
  - Give the scanner no network, so it cannot fetch the originals.
- **Then:** signature or hash lists are legal but worthless, and no subjective "lookup table" rule is needed.
- **Behind it:**
  - ORO had to police lookup tables by static analysis, with a full cooldown per rejection (M/sn15-v3-lookup-tables-rejected.md).
  - Hone has no similarity gate and still needs none, because tasks never repeat (/home/dev/hone/ANALYSIS_KO.md §1-2).

### L5. Keep the held-out set actually held out
Leaks in comparable subnets:
- Ridges' unauthenticated read API leaked hidden test names, per-test pass rates and rival patches (W/sn62-platform-read-api-is-open.md).
- Bitsec ships its answer key in the repo (VERIFIED `validator/curated-highs-only-2025-08-08.json`).
- Bitts' hidden tasks and images went public after eval (W/sn114-past-hidden-tasks-are-public-after-eval.md).
- sundae_bar's "opaque" gates were readable in its public image (W/sn121-graders-ship-in-a-public-docker-image.md).

**Do:**
- Per-miner feedback gives aggregate rates only. Never per-item names or locations.
- Retired rounds may be published as a dev set, but only rounds that will never be reused.
- Run the validator image without the label file; labels are joined server-side.

### L6. Do not make miners pay inference through their own keys
- **Prefer:**
  - A CPU-only, no-network scanner within a fixed time and memory budget, or
  - An operator-paid fixed model behind a proxy, like SN118 or sundae_bar's validator keys.
- **Behind it:**
  - ORO's $5 cap silently killed 55/180 tasks (M/sn15-race-run-5-dollar-cap-kills-tasks.md).
  - SN67's empty account gave 953 × 402 (M/sn67-validator-runs-bill-our-stored-keys.md).
  - Revoked keys zeroed a race (M/sn67-dead-search-keys-zeroed-a-race.md).
  - Bitts has no balance check (sn114 ORIENTATION §4).
  - A miner-paid key is a kill switch any outage can pull, and it adds non-determinism.

### L7. Avoid subjective reviews that ban the top; make every gate a published, runnable checker
- **Behind it:**
  - Bitts' manual review banned ranks 1-18 and paid S = 0.0857 (M/sn114-review-bans-the-top.md).
  - 11 of our 12 Bitts hotkeys were banned permanently (W/sn114-comp148-line-builds-banned.md).
  - RedTeam's private LLM INTEGRITY review accounts for 325/830 rejections (M/sn61-bv2-integrity-is-code-review.md).
  - Ridges' LLM hardcoding judge rejected 31.8% (W/sn62-we-hold-23-hotkeys-and-burned-five.md).
- **Do:**
  - Publish the static checks (forbidden imports, size, no network) as the exact code the validator runs.
  - Give a free dry-run endpoint, like Ridges `/upload/agent/check` or the Bitts 409 probe.
  - Use bans only for proven exploits, with a written reason.

### L8. Make copying unprofitable mechanically
- **Do:**
  - Commit-reveal: a hash on chain, code revealed after the cutoff, like SN26 or RedTeam's 24 h Fernet.
  - Ties go to the earliest commit (sundae_bar, Pocket, ORO's UUIDv7 tie-break).
  - Use a dethrone margin.
  - With all three, an exact copy of the king can never take the crown.
  - Release the winner's code after the round (ORO) with "fork must add" judged by score improvement, not by similarity text.
  - Pay one UID per entity (RedTeam same IP/coldkey/Docker-username rule, `miner_manager.py:83-175`).
- **Behind it:**
  - A Ridges copy farm, 99.99% identical, passed both screeners (W/sn62-comp27-live-failure-postmortem.md).
  - ORO's structural-similarity check with an unpublished threshold cost us a full window on a fork of an unreleased base (M/sn15-fork-base-must-be-released.md).

### L9. Infra failures must not become zeros; copy ORO's rule
- **Do:** an episode that fails on infra is re-run up to twice. If more than 30% of a run's items fail on infra, the run is discarded and re-run, not scored (ORO_RACE_RULES §5.5).
- **Behind it:**
  - ORO's catalog-cache race (M/sn15-env-error-is-a-catalog-cache-race.md).
  - SN49 hard-zeroed 19/162 agents as "completed" (F 3.5).
  - Bitts counts a failed run as unresolved, and only pattern-matched infra errors are re-run.

### L10. Merged is not deployed; version every rule and announce before changing it
- **Behind it:**
  - The RedTeam bt-2 pre-release would have scored everyone 0, and its code and docs disagree on min_score (ORIENTATION §1c).
  - Bitts reverted all comp-150 uploads (W/sn114-comp150-anthropic-pin-reset-1105.md).
  - ORO added a process rule nearly every race (M/sn15-every-race-adds-a-process-rule.md).
  - REAX's live payout was ahead of its public code (M/sn92-deployed-rules-ahead-of-public-code.md).
  - Carbon's `/koth` and the chain disagreed (REVIEW_KO l.28).
- **Do:**
  - Put a spec version string in every score record.
  - Compute the weight vector and the public leaderboard from one source.
  - Give a fixed notice window for any rule change.

### L11. Publish the time and resource limits, and make them deterministic
- **Behind it:**
  - Attune DQs came from wall-time overruns (M/sn58-index.md).
  - Ridges screener 1 ran at 600 s vs 1,500 s locally (W/ridges-uploads-burn-tao-and-600s-gate.md).
  - Bitsec's limits (512 MB, 0.25 CPU) are only in code.
- **Do:**
  - Fix per-skill limits (e.g. 30 s CPU, 1 GB) in a public validator image miners can run locally, like Hone's pinned `polyglot-sandbox`.
  - Count CPU-seconds, not wall clock.

### L12. Submission economics: no "one shot ever", and a small refundable-by-score fee
- **Behind it:**
  - SN100, SN58, SN91 and SN3 allow one submission per hotkey ever, which drives hotkey farming and lost attempts (F 3.8; W/sn100-hotkey-eligibility-never-resets.md).
  - Ridges' rising alpha burn makes probing expensive.
  - ORO's 18 h cooldown plus a free probe is workable.
- **Do:** a cooldown per hotkey per round plus a small fee. This stops spam without making each attempt terminal.

### L13. Payout shape for a young subnet
- **Behind it:**
  - Winner-take-all with small top gaps is a noise lottery (L2).
  - Ridges' "first approved = score × 100" lets one early entrant dominate a set (M/sn62-first-approved-is-worth-100x.md).
  - Hone's 0.995^rank is stable but rewards farms (35 coldkeys hold 235 UIDs).
- **Do:** a top-heavy curve over the top few, gated on beating the baseline. Plus per-entity dedup (L8).
- **Never 100% burn:** see Part 4. sundae_bar at MB 1.0 earns 0 TAO.

### L14. Planted-sample safety and label truth come before any miner sees them
- **Do:** each malicious variant must fire in the sandbox (honeytoken arrives) and each benign skill must not. This is the analogue of Hone's gold digests: the label is an observed fact, not an opinion.
- **Do:** keep "hard benign" skills that legitimately read keys or use the network (already planned). They are the false-positive test that L1 needs.

### L15. Decentralize verification cheaply
- **Do:** central execution is the norm (ORO, Ridges, Bitts, RedTeam, sundae_bar). With deterministic labels, publish each round's per-miner verdict files after the round. Then any validator can recompute the scores and weights offline.
- **Behind it:** Ridges' unanimous rule cost its king 23% of its raw score because the agents were non-deterministic (W/sn62-scoring-is-unanimous-consensus.md). A deterministic scanner avoids that tax.

---

## Part 4. Owner economics

All values are at block 9,625,102 (SNAP), with source code from `ref/subtensor` (v497). VERIFIED unless marked otherwise.

**Registration cost now**
- `burn_cost` = **τ213.64** (`burn_cost_rao` 213,636,306,223).
  - At $185.57/TAO that is about $39.6k. The 1e9 scaling of `TaoUsdPrice` is INFERENCE.
- `NetworkLastLockCost` = τ131.36. `NetworkMinLockCost` = τ1. `NetworkRateLimit` = 10,800 blocks (36 h).
- The lock decays linearly: price = 2·last − last·(blocks since)/14,400.
  - The next slot opens at block 9,630,521 (about 2026-12-02 00:12Z) at about τ164.2.
  - With no other registration it would reach the τ1 floor at about 2026-12-04 12:12Z. Any registration resets it to 2 × the price paid. INFERENCE (D §1.1).
- `SubnetLimit` 160 vs `TotalNetworks` 132: no pruning until 160 (D §1.2).
- `NetworkImmunityPeriod` = 432,000 blocks, about 60 days.

**What the owner must do to receive emission** (`coinbase/subnet_emissions.rs`)
1. Call `start_call`. `get_subnets_to_emit_to` drops subnets with no `FirstEmissionBlockNumber`, without `SubtokenEnabled`, or with registration disallowed (l.21-32). `StartCallDelay` = 0.
2. Earn an EMA-price share. Shares = moving price / sum of moving prices (`get_shares_price_ema`).
3. Do not withhold miner emission. Each share is multiplied by (1 − MinerBurned) and renormalized (`scale_price_shares_by_miner_burn`).
   - `MinerBurned` is the proportion of the tempo's miner incentive that went to owner/immune hotkeys (`run_coinbase.rs:862-868`; type U96F32, so the value = bits/2^32).
   - So MB 1.0 means zero TAO share. Example: SN121, MB 1.000, 0.00 TAO/day. SN60 at MB 0.5 is at 0.08.
   - The emission vector's own burn/recycle slot does not enter this multiplier. Read in `get_shares`, not tested.
4. Clear the Hill gate. gate(s) = s^h/(s^h + θ^h), with:
   - θ = `EmissionGateBar` = bits/2^64 = **0.00491**, the share of rank `EmissionBarRank` = **48**.
   - h = `EmissionGateExponent` = **3.0**.
   - The bar is recomputed every 360 blocks.
   - At the bar a subnet keeps 1/2 of its share; at θ/2 it keeps 1/9.
   - Today rank 48 = 10.50 TAO/day, and the top 48 take 97.2% of 3,600 TAO/day.
   - SN61 RedTeam at 9.38 (rank 50) sits just under the bar.

**Owner's take**
- Global `SubnetOwnerCut` = 11,796/65,535 = **18.0%**.
- Each subnet now has an emission vector [burn, recycle, owner, validator, miner] (`subnets/emission_weights.rs` header). The rules:
  - owner ≤33%
  - miner ≥33%
  - validator ≤50%
  - burn + recycle ≤33%
- SN1's vector decodes to 0 / 0 / 0.18 / 0.41 / 0.41.
- This split is of the subnet's ALPHA emission, not TAO.
- The vector's change rate limit (`SubnetEmissionWeightsRateLimit`) was not read (D §1.2).

**Ramp**
- Young subnets with real demand reached the top-48 band in about 2 weeks: 113 Elo at 14 days earns 32.9/day (rank 30); 26 Pocket at 15 days earns 53.1/day (rank 21).
- Counter-examples: 16, 70, 86, 103 and 130 are near zero.
- INFERENCE from one block (D §6).

---

## Not verified / limits

- Ridges values come from docs "reviewed 2026-10-07". The read-API leak and the 31.8% judge figure are from August notes and were not re-checked.
- Bitsec: the 3-run/2-of-3 rule, the dethrone margin, the time limit and the cadence were not found in code.
- sundae_bar: the live split (50% in the README vs 0.2 in the code default) is unresolved. Sandbox and network policy were not found.
- Bitts ORIENTATION is from comp 148 (10-06). The model and agent changed on 11-05.
- RedTeam INTEGRITY being an LLM review is NOTES: four agreeing sources, but the service is private.
- Every TAO/day value is from one block. The USD scaling is inferred.
- Whether the emission-vector burn slot affects the share was read in code but not tested.
