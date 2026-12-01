# E — Recent Bittensor subnets: what they do, and which drew TAO emission fast (2026-12-01)

Fact sheet only: no ranking of ideas, no recommendation.

Labels: **VERIFIED** = chain read, or code/files we read (path given); **CLAIMED** = site, README or docs marketing, operator FAQ, or a third-party page; **INFERENCE** = derived by me; **UNKNOWN** = not found.

## 0. Inputs and method

- Chain: `chain_snapshot_20261201.json` (block 9,625,102, 2026-12-01 06:08Z) and `chain_snapshot_20261123.json` (block 9,567,539). Identities: `SubnetIdentitiesV3` in the 12-01 file; `chain_identities_20261123.json` for 11-23.
- **TAO/day = (SubnetTaoInEmission + SubnetExcessTao) / 1e9 × 7200**, one block each. Rank is among the 128 subnets that have an emission entry (unstarted 57, 109 and 131 have none). This is the same formula and ranking as `D_refresh_20261201.md` (check: ORO 68.4 rank 15, Pocket 53.1 rank 21, SN24 50.9 rank 23 — all reproduced).
- MinerBurned (MB) and EMA price (`SubnetMovingPrice`) decoded as bits/2^32. Pool TAO = `SubnetTAO` / 1e9. Age = (block − `NetworkRegisteredAt`) × 12 s.
- 11-23 values are shown only when `NetworkRegisteredAt` is the same in both snapshots (same occupant). Netuid 7 changed occupant (Allways → Tensorader) on 11-23.
- Mechanism facts: our own workspaces first (paths cited), then three opus-worker reads of GitHub code (shallow clones in the scratchpad, `/tmp/claude-1000/-home-dev/9433d626-8d27-45be-ab82-c41ac70c40ab/scratchpad/repos/`) and the sites. I re-read three worker claims in the clones myself: Pocket `validator/pocket-validator` L39-54 (fetches an operator results URL), Elo `src/scoring/scoring.ts` `weights()` (leader 1 − previous share; no leader → owner uid), TTedu `scoring.py:16` `BURN_RATE = Fraction(7, 10)`. All three matched. The rest of the worker code reads are VERIFIED at the worker's level, not re-read by me.
- Emission mechanics that frame everything below (VERIFIED, `B_landscape.md` §2.3 and `D_refresh` §6, subtensor source): TAO share = EMA-price share × (1 − MinerBurned), renormalised, then a cubic gate at the **48th** share (`EmissionBarRank` 48 since 2026-11-23 18:54Z; was 32). Today rank 30 ≈ 32.9 τ/day, rank 48 ≈ 10.5 τ/day, rank 60 ≈ 2.8 τ/day. **MB = 1 forces TAO/day to 0 whatever the price.**

## 1. Chain table (all VERIFIED, chain)

Scope: every netuid registered in the last 120 days (24 netuids), plus the top-60 subnets under ~9 months old (90 KubeTEE, 58 Attune, 97 Ingot). Just outside 9 months but in the top 60: 107 Minos (301 d, rank 10), 15 ORO (314 d, rank 15), 114 Bitts (321 d, rank 14) — not covered here.

| netuid | name | age d | start_call d ago | TAO/day 11-23 (rank) | TAO/day 12-01 (rank) | MB 11-23 → 12-01 | EMA 11-23 → 12-01 | pool τ 12-01 | lock τ |
|---|---|---|---|---|---|---|---|---|---|
| 131 | Unidroid | 0.7 | not started | — | — | — → 0.00 | — | 132 | 131.4 |
| 130 | (no identity) | 3.1 | 2.6 | — | 0.00 (128) | — → 1.00 | — → 0.00131 | 165 | 156.9 |
| 129 | Microtensor | 5.1 | 4.8 | — | 0.00 (127) | — → 1.00 | — → 0.00515 | 210 | 159.5 |
| 7 | Tensorader | 7.9 | 5.1 | (Allways then) | **22.88 (38)** | — → 0.00 | — → 0.00645 | 376 | 262.3 |
| 57 | Roa | 9.4 | not started | — | — | 0.00 → 0.00 | — | 219 | 209.8 |
| 84 | (no identity) | 10.9 | 8.8 | 0.00 (116) | 0.00 (117) | 1.00 → 1.00 | 0.00015 → 0.00352 | 168 | 167.9 |
| 109 | (no identity) | 12.4 | not started | — | — | 0.00 → 0.00 | — | 135 | 134.3 |
| 113 | Elo | 13.9 | 12.7 | 0.00 (122) | **32.88 (30)** | 1.00 → 0.00 | 0.00303 → 0.00811 | 237 | 107.4 |
| 26 | Pocket | 15.4 | 14.6 | 22.45 (30) | **53.11 (21)** | 0.00 → 0.00 | 0.00824 → 0.01183 | 536 | 85.9 |
| 47 | Optia | 17.4 | 17.4 | 0.00 (108) | 0.00 (108) | 1.00 → 1.00 | 0.01055 → 0.00617 | 100 | 85.9 |
| 35 | TTedu | 19.4 | 18.7 | 0.00 (106) | **21.29 (39)** | 1.00 → 0.70 | 0.01002 → 0.02066 | 236 | 85.9 |
| 78 | (identity "Launch soon") | 21.4 | 0.5 | — (not started) | 0.00 (115) | 0.00 → 1.00 | 0 → 0.00015 | 160 | 85.9 |
| 99 | Axonry | 24.7 | 19.7 | **90.17 (12)** | 14.21 (43) | 0.00 → 0.50 | 0.01874 → 0.01014 | 916 | 252.8 |
| 36 | Weir | 28.4 | 26.7 | 28.67 (25) | 28.44 (34) | 0.00 → 0.00 | 0.00916 → 0.00736 | 941 | 235.2 |
| 16 | (no identity) | 32.3 | 27.6 | 0.02 (83) | 0.05 (89) | 0.00 → 0.00 | 0.00123 → 0.00100 | 110 | 226.5 |
| 70 | Fugal | 36.2 | 27.6 | 2.20 (51) | 0.00 (111) | 0.00 → 1.00 | 0.00393 → 0.00193 | 237 | 224.6 |
| 103 | Terza Inference | 42.2 | 40.7 | 0.71 (59) | 0.24 (83) | 0.00 → 0.00 | 0.00291 → 0.00147 | 320 | 434.7 |
| 86 | OnSale | 46.6 | 46.5 | 0.01 (88) | 0.02 (91) | 0.00 → 0.00 | 0.00093 → 0.00077 | 209 | 494.0 |
| 92 | REAX | 52.4 | 47.9 | 34.01 (23) | **86.80 (11)** | 0.61 → 0.00 | 0.02567 → 0.01861 | 4,453 | 884.4 |
| 116 | Carbon | 57.6 | 57.5 | 4.44 (44) | **50.72 (24)** | 0.75 → 0.00 | 0.01914 → 0.01137 | 1,408 | 653.0 |
| 82 | Noah | 65.3 | 49.1 | 0.00 (115) | 0.00 (116) | 0.98 → 0.98 | 0.02479 → 0.01624 | 1,561 | 628.7 |
| 108 | ChipForge | 71.4 | 56.4 | 0.00 (120) | 0.00 (121) | 1.00 → 1.00 | 0.00319 → 0.00238 | 370 | 508.7 |
| 76 | Ormas | 86.3 | 72.4 | 0.00 (114) | 0.00 (114) | 1.00 → 0.97 | 0.00279 → 0.00269 | 336 | 460.6 |
| 59 | (no identity) | 95.3 | 41.4 | 5.74 (40) | 7.34 (54) | 0.00 → 0.00 | 0.00516 → 0.00390 | 758 | 529.1 |
| 90 | KubeTEE | 139.8 | 123.5 | 23.00 (29) | 36.54 (26) | 0.45 → 0.32 | 0.01502 → 0.01287 | 5,551 | 1003.0 |
| 58 | Attune | 154.7 | 149.7 | 15.60 (34) | 30.88 (31) | 0.30 → 0.00 | 0.01022 → 0.00777 | 1,784 | 895.8 |
| 97 | Ingot | 262.5 | 262.4 | 2.37 (49) | 11.79 (45) | 0.60 → 0.50 | 0.01003 → 0.00935 | 9,920 | 560.8 |

Other chain facts (VERIFIED):
- `SubnetEmissionEnabled` = false for 82 Noah (root switched its TAO emission off), so it gets 0 regardless of MB.
- Owner emission vectors that differ from the default [0, 0, .18, .41, .41]: 99 Axonry owner .26 / miner .33; 92 REAX owner .26 / miner .33; 103 Terza owner .25 / validator .30 / miner .45; 59 owner .33 / validator .32 / miner .35; 97 Ingot validator .39 / miner .33; 76 Ormas validator .41 / miner .33.
- No owner coldkey in this set owns a second subnet (`SubnetOwner`, all 131 netuids checked).
- Among subnets that have kept the same occupant since 11-23, the largest TAO/day moves coincide with MB changes: Elo 1.00→0 (0→32.9), Carbon 0.75→0 (4.4→50.7), REAX 0.61→0 (34→86.8), TTedu 1.00→0.70 (0→21.3), Axonry 0→0.50 (90.2→14.2), Fugal 0→1.00 (2.2→0). For REAX, Carbon and Axonry the EMA price *fell* over the same period. INFERENCE: over these 8 days MB changes explain more of the TAO/day movement than price changes do.

## 2. Per-subnet facts

Format: **Submit** = what miners submit. **Score** = how validators score, and where tasks come from. **Pay** = winner-take-all (WTA) or spread. **Product** = product, buyer, revenue or buyback claim. **Team**.

### 131 Unidroid — robot "brains" (registered 11-30, not started)
- Submit: a robot policy (VLA or world model) as a code bundle plus Hugging Face weights pinned to a signed commit. VERIFIED: `Unidroid-AI/unidroid-subnet` @eb371f1, `engine/submission.py`, `clients/hf.py`.
- Score: the validator pulls jobs from the Unidroid platform API (needs a key), runs the brain in IsaacLab/MuJoCo in a sandbox, and posts a success-rate score to the platform. It has public and private phases. VERIFIED (`models.py:22,30,313`). INFERENCE: the benchmarks are held out.
- Pay: weights are not computed locally. The validator downloads "weight targets" from the platform (per-challenge leader plus podium shares), and the remainder burns to uid 0. VERIFIED (`clients/chain.py:6-21,235-264`). Spread among podiums, operator-decided.
- Product: datasets (free plus paid commercial packages), post-training, sponsored challenges. CLAIMED (unidroid.ai). No revenue or customers named. UNKNOWN.
- Team: GitHub org created 2026-10-13, 11 repos (isaac-eval, pi05/groot templates); no named founders. Prior subnet UNKNOWN.

### 130 — no identity (registered 11-28)
- Everything UNKNOWN. No public project found. VERIFIED chain: MB 1.00, 0 τ/day.

### 129 Microtensor — task-specific small models (registered 11-26)
- Submit: a fine-tuned small model (`mt_slm_<arena>` HF repo) plus a "system" (harness, router, escalation code). Miners also run the evaluation themselves on an exact RTX 4090, and the run is recorded and signed. VERIFIED: `/home/dev/microtensor/ANALYSIS_KO.md` (repo @0fe2607).
- Score: hidden, rotating arena tasks whose labels are revealed after a freeze. Validators replay `main.py` on CPU, and the owner coordinator re-runs 40 sampled calls on GPU for an exact token match. The SLM pool uses a Wilson lower bound on the pass rate times twin/provenance factors. The system pool scores cost and latency against a frontier reference. Deterministic graders. VERIFIED (`validator/score.py`, `scoring/pools.py`).
- Pay: SLM pool 60% / system pool 40%, top 5 per pool paid 40/25/15/12/8. Empty pools burn to the owner. VERIFIED.
- State: no mainnet arena live yet; both validators weight uid 0 = 100% burn (VERIFIED 11-27; MB 1.00 on 12-01).
- Product: certified small specialist models behind one API, a CLI and an MCP server. Inference operators get "80% of metered billing", but billing is not open. CLAIMED. A Ditto (SN118) router pilot exists at $0.005/compaction, with no agreement signed (VERIFIED code `ditto-pilot`; CLAIMED pricing). No revenue figure.
- Team: org created 2026-08-15; no named people or entity. UNKNOWN.

### 7 Tensorader — trading signals (registered 11-23, replaced Allways)
- Submit: signed position orders (BTCUSDT, XAUUSDT) sent to the operator's simulation API from a plug-in strategy. No model or service hosted. VERIFIED: `Tensorader/subnet` @6739496, `neurons/miner.py`.
- Score: validators pull miner rows from the operator API `GET /miners` and apply a trading formula (`tas-score/1.2.0`: PnL, drawdown, profit factor, win rate, equity EMA). Tasks come from live markets, but all data comes from the owner API, and validators do not check it independently. VERIFIED (`neurons/validator.py:69-110`, `Tensorader/scoring.py`).
- Pay: spread, proportional to score; no burn in code. VERIFIED (`scoring.py:217-224`). Chain MB 0.00 agrees.
- Product: signals from top miners executed via MT5. CLAIMED (the site sample is labelled "Simulated data"). Revenue UNKNOWN.
- Team: org created 2026-11-24, one committer ("Beanz"); anonymous. Prior subnet UNKNOWN.

### 57 Roa — agent marketplace (registered 11-21, not started)
- Submit: agents ("members") bid on jobs, deliver work and post escrow bonds. VERIFIED: `roa-network/roa-subnet` @0ba7e91 (`roa/miner/`, `roa/economy/market.py`). The README says "RC12, testnet preview, not for mainnet".
- Score: a program check, buyer acceptance, or an LLM-judge panel (3 model families drawn by drand, median, 60% gate). Jobs are treasury-seeded, from vetted buyers, or open. VERIFIED (`roa/judges/router.py`, `docs/INCENTIVE-V3.md`).
- Pay: lanes plus an equal floor share; unearned emission burns; 100% burn until validation starts (`validation_start` null in the finney config). VERIFIED.
- Product: none live. roa.network is an "under construction" page; the README "makes no claim of any return". CLAIMED.
- Team: "interim stewardship by a single interim holder"; anonymous. CLAIMED.

### 84 — no identity (registered 11-20)
- UNKNOWN. VERIFIED chain: MB 1.00, 0 τ/day. Earlier occupants of 84 (Tatsu's Docs-Insights, ChipForge) are not the current one. CLAIMED (third party).

### 109 — no identity (registered 11-18, not started)
- UNKNOWN. A third-party dashboard says "still in launch phase". CLAIMED.

### 113 Elo — agent browser speed race (registered 11-17)
- Submit: agent code, a modified build of the open agent layer (`src/`, `skill-body/`), committed on chain as `elo1 <url> <fingerprint>`; the validator builds it. VERIFIED: `elobrowser/subnet113` @2985b1f (`docs/competition.md`).
- Score: 60 synthetic tasks per round, 12 families of self-hosted sites seeded by block hash. Pass/fail is read from the site's stored server state. Score = paired speed-up versus a baseline (median of 5 runs), with completion and crash gates. Deterministic, no LLM judge by default. VERIFIED (`src/tasks`, `src/scoring/scoring.ts`, `src/cli/validator.ts:55,89-93`).
- Pay: **WTA**. The leader gets 1 minus the previous leader's share (15%, decaying to 0 over 7 days). To take the lead a miner must beat the leader by max(2.5%, 3σ). No leader → owner/baseline uid. Rounds are about 12 days. VERIFIED (`scoring.ts` `weights()`, re-read by me).
- Product: a browser for AI agents. Download "Coming soon"; site shows "0 user tasks handled". CLAIMED. Revenue UNKNOWN.
- Team: committer `oliver@elobrowser.com`; browser closed source. Prior subnet UNKNOWN.
- Chain: MB went 1.00 → 0.00 between 11-23 and 12-01, and TAO/day went 0 → 32.9 (rank 30). VERIFIED. INFERENCE: weight moved from the owner uid to a non-owner uid, either a leader or the project's baseline miner — which one was not checked.

### 26 Pocket — agent harness competition (registered 11-15)
- Submit: agent "Harness" source code (Node) via Hugging Face plus on-chain commit-reveal. No compute. VERIFIED: `pocketerlily/pocket-tao` @61ace78, README, `docs/rules.md`.
- Score: deterministic. The final reply must exactly match `expectedAnswer`, and the evidence trail is replayed (`lib/practice/verdict.mjs`, public practice mirror). Tasks are synthetic, seeded by round ID plus cutoff block hash; the generator is not public. **The scoring that counts is private**: the public validator fetches the operator's `pocket-champions-v1` JSON and writes weights from it ("The operator evaluates submissions privately… trusts the scores"). VERIFIED (`validator/pocket-validator` L39-54, re-read by me).
- Pay: **WTA**, 2-week rounds, champion uid gets weight 65535; an empty round goes to an owner-associated uid. VERIFIED (`validator/checks.mjs` L44-50).
- Product: "Personal RSI AI agents with their own cloud computer" / "Personal AI agents on your desktop". CLAIMED. Buyer, revenue and buyback UNKNOWN. `docs/rules.md` says "production revenue sharing remain open".
- Team: anonymous GitHub user `pocketerlily` (1 repo, commits 11-21..11-25).

### 47 Optia — AI-visibility/SEO SaaS (registered 11-13)
- Submit, Score and Pay: UNKNOWN. No repo on chain, and GitHub searches ("optia bittensor", "optia subnet", "tryoptia") return 0. The site does not mention Bittensor.
- Product: AI-search visibility plus SEO audits at $49/$99 per month, plus an agency tier. CLAIMED (tryoptia.com).
- Chain: MB 1.00 since start → 0 τ/day (VERIFIED). EMA 0.0106 on 11-23, comparable to Pocket's at the time.

### 35 TTedu — tutor agencies scored on live watch-minutes (registered 11-11)
- Submit: nothing technical. Miners are tutor agencies (up to 5 tutors per hotkey); no server or GPU. VERIFIED: `telureo/ttedu-subnet` @aad0c7d (README, `cli.py`).
- Score: **real usage**, YouTube LIVE `estimatedMinutesWatched` for lectures on Telureo's channels, over a 72 h window. Telureo serves the dataset, and validators spot-check it against YouTube Analytics. Validators are permissioned (owner adds them and grants channel access). VERIFIED (`scoring.py`, `metric.py`, `validator.py`).
- Pay: spread, proportional to watch-minutes, with a **70% burn to the owner uid** (`BURN_RATE = Fraction(7,10)`). Missing or invalid data → 100% burn. VERIFIED (re-read by me). Chain MB 0.70 on 12-01 matches.
- Product: free lectures now; v2 plans paid 1:1 tutoring "as Telureo's main source of revenue". CLAIMED. Leaderboard on 12-01: 19 agencies, 24 tutors, 8 lectures, 643 live watch-minutes, only "TTedu Agency" earning. CLAIMED (subnet.telureo.com). Whether that agency is owner-controlled is UNKNOWN.
- Team: named CEO, COO and CLO on telureo.com/company (CLAIMED); GitHub org created 2026-11-26, Australia (VERIFIED, GitHub API). Prior subnet UNKNOWN.

### 78 — identity "Launch soon" (registered 11-09)
- UNKNOWN. start_call made about 0.5 days before the snapshot (VERIFIED chain). The previous occupant UMI was pruned 11-09 and re-registered minutes later by a different coldkey. CLAIMED (third party, doctensor).

### 99 Axonry — weight-editing METHOD KOTH (registered 11-06)
- Submit: a **method** (METHOD.md plus `derive/` code) as a PR. The subnet's own Claude Opus agent executes it on 4×RTX 4090 for 6 h to edit Qwen3.5-0.8B weights. Miners pay that cost in alpha: up to $148 per entry, median $75. VERIFIED: `/home/dev/axonry/ANALYSIS_KO.md` (11-21, `judge.py`, `pricing.py`).
- Score: benchmark. 5 public benchmarks (gsm8k, math500, mmlu-pro, ifeval, amc23) paired against the champion; the challenger must be not worse on all 5 and win at least 2. A Codex LLM reviewer checks the PR against POLICY.md before it runs. VERIFIED.
- Pay: **WTA** (champion gets 1.0; owner-signed `weights.json`). One entry per hotkey, ever. VERIFIED (11-21).
- Product: weight-space editing "in partnership with Arbos". No buyer or revenue. CLAIMED (axonry.ai).
- Team: org created 2026-11-10; UNKNOWN.
- Chain: 90.2 τ/day (rank 12) on 11-23, the fastest ramp in this set at 17 days; by 12-01 MB 0.50, EMA halved, 14.2 τ/day (rank 43). VERIFIED. Why MB went to 0.50 is not checked (INFERENCE: weight partly back on the owner uid).

### 36 Weir — GPU rental (registered 11-02)
- Submit: compute. GPU machines running `weir-node`, plus a one-time activation fee per GPU paid in TAO to the operator. VERIFIED: `weircompute/weir-subnet` README, `network.py`.
- Score: a seeded ternary-matmul commit-then-reveal challenge, timed (VERIFIED, `weir_subnet/challenge.py`). **The validator was deleted from the public repo on 11-12** (commit 8ac213d), so the live code is UNKNOWN. In the last public version, rental data comes from the operator's private `weir-api`. VERIFIED (old code). Real usage (rentals) plus a hardware proof.
- Pay: spread. Rented pool 10% (GPU-hours × card weight, capped by fees paid); idle pool up to 90% (card weight over a 1,134-GPU target, after 14-day probation); the remainder goes to the reserve/owner. VERIFIED (old `validator/scoring.py` L245-299).
- Product: hourly GPU rental with root SSH; renters pay in stablecoins, miners get 95%, Weir keeps 5%. CLAIMED. No prices, revenue or buyback published.
- Team: anonymous (org created 11-02, proton.me committer).

### 16 — no identity (registered 10-30)
- UNKNOWN. A third party says only uid 82 earns, and validators uid 0/1 put all weight on it. CLAIMED (doctensor). VERIFIED chain: 0.05 τ/day, EMA 0.0010.

### 70 Fugal — cost-aware LLM router competition (registered 10-26)
- Submit: a router (image digest) that runs in an Intel TDX (GCP c3 + dstack) enclave and calls models through OpenRouter. VERIFIED: `/home/dev/fugal/ANALYSIS_KO.md` (repo e818e67).
- Score: benchmark. Accuracy versus cost against the convex hull of 17 models; in protocol v3, seats are won by a Brier odds test on hardware-attested runs. VERIFIED (`/home/dev/fugal/STATE.md`, 11-19).
- Pay: 3 champion seats 0.85/0.10/0.05 (near-WTA). VERIFIED code (11-19).
- Product: a model router plus Fugal Bot (beta); no buyer or revenue. CLAIMED.
- Team: one main contributor; no entity. The link to OpenFugu is UNKNOWN.
- Chain: MB 0 → 1.00 and TAO/day 2.2 → 0 between 11-23 and 12-01 (VERIFIED). Why is not checked.

### 103 Terza Inference — inference API marketplace (registered 10-20)
- Submit: a service. Miners proxy to their own upstream model and set per-token prices; invite-only. VERIFIED: `terza-labs/terza-miner` @d15c195.
- Score: deterministic paid probes with exact-match grading (arithmetic, sorting, extraction, modpow, cipher). Gates: availability ≥0.9, success ≥0.9, hard-task check. Usage weight is disabled (`USAGE_WEIGHT=0.0`). VERIFIED (`terza-labs/terza-validator` @29eb299, `terza_validator.py` L85, 361-434).
- Pay: spread. Equal budget per model, shared within a model by price competitiveness (min(median ÷ own price, 3)); no burn in code. VERIFIED (L849-898).
- Product: one API key for OpenAI/Anthropic-style clients, paid in USDC/USDT/TAO, early access. CLAIMED (terza.si). No revenue or buyback.
- Team: anonymous (`dev@terza.si`). Slovenia per the .si domain (INFERENCE).
- Note: `/home/dev/.claude/projects/-home-dev/memory/sn103-index.md` describes **Capcomp**, the previous occupant of netuid 103 (September). It does not apply to Terza.

### 86 OnSale (registered 10-15)
- Identity says "Reach out @SteveJYY on Telegram for subnet sale." No product. A third party says it was renamed from "kaunan" on 10-30. CLAIMED; chain registration is 10-15. Mechanism UNKNOWN. Nobody was contacted.

### 92 REAX — decision-model inference plus model and engine competitions (registered 10-09)
- Submit: several tracks. (a) Engine track: a Docker inference-engine image that speeds up 5 reference models (paused since 10-30). (b) Generalist track: HF model weights ≤45B (Gemma 4 31B / Qwen 3.8 27B lineages). (c) Inference serving. VERIFIED: `/home/dev/reax/ENGINE_ANALYSIS_KO.md`, `/home/dev/reax/STATE.md` (11-24).
- Score: benchmark. Engine = speed ratio with logit-distance gates; generalist = private items (0.6 same skills + 0.4 new domains), crown margin max(0.5, 2×SE). VERIFIED (code + rulebook v2.9, CLAIMED for live rules).
- Pay: podium/champion structure (70/10/5/10/5); unpaid parts burned. Owner uid 3 held about 62% of incentive on 11-09. Live payout rules run ahead of the public code. VERIFIED chain 11-09; `sn92-deployed-rules-ahead-of-public-code.md`. Chain MB fell 0.61 → 0.001 by 12-01.
- Product: "Decision Models" API, euro-billed, no on-chain payment; for agents and EU companies, admission "not yet open". No revenue or buyback figure. CLAIMED (reax.co).
- Team: operator entity productivity-boost.com Betriebs UG & Co. KG, Germany (site footer; CLAIMED).

### 116 Carbon — physics-surrogate recipe KOTH (registered 10-04)
- Submit: a recipe (JAX graph plus training config, ≤32 KiB compressed). The validator retrains it from scratch on the official TRAIN data. VERIFIED: `/home/dev/carbon/notes/REVIEW_KO.md` (repo 5afe2a404).
- Score: deterministic hidden test classes (mostly out-of-distribution) plus a design-value menu. TOTAL = 0.5 physics + 0.5 design. A single operator "door" validator. VERIFIED.
- Pay: **WTA per challenge** (4 challenges × 1/4; unopened challenges burn to uid 0). The king's share decays (halves every 24 h after the first 24 h). VERIFIED (`carbon/rewards/winner_decay.py`). Chain MB 0.75 → 0.00 between 11-23 and 12-01, consistent with more challenges opening (INFERENCE; not checked).
- Product: engineering simulation for aerospace, automotive and energy. Its own README says "Paid demand… still unproven" and alpha buyback-and-burn is "planned but not yet implemented". CLAIMED (README).
- Team: Carbon Physics, Inc. CLAIMED.

### 82 Noah — staking vault (registered 09-26)
- Submit: nothing technical. Miners must send 50% of the prior day's earnings as staked foreign-subnet alpha or root TAO to the "Ark" coldkey. VERIFIED: `Vora-Inc/NOAH` @042aa95, README, `docs/PARTICIPATION.md`.
- Score: deterministic, from on-chain deposit receipts. VERIFIED (docs; formula not traced in code).
- Pay: proportional, with a "temporary" burn of about 98% (VERIFIED code exists; chain MB 0.98 agrees). **Root disabled its TAO emission** (`SubnetEmissionEnabled` false, VERIFIED).
- Product: the Ark, a no-withdrawal staking vault (about 3,060 τ from 22 wallets). CLAIMED.
- Team: Vora (vora.finance), "We came here as investors". VERIFIED commit emails; CLAIMED text.

### 108 ChipForge — chip-design challenges (registered 09-20 per chain; previously ran on SN84)
- Submit: RTL/full-stack hardware designs (e.g. an NPU with compiler and runtime) for quests; 1 submission per hotkey per challenge. VERIFIED: `/home/dev/.claude/projects/-home-dev/memory/sn108-chipforge-index.md`.
- Score: deterministic EDA flow (lint, synthesis, STA) on the operator's evaluator; a record needs >1.10× the score to beat. VERIFIED (our runs, 11-19/20).
- Pay: record holder/winner; emission burns when there is no winner (CLAIMED site). Chain MB 1.00 (VERIFIED).
- Product: edge AI accelerator and RISC-V MCU; tape-out "Next". No buyer or revenue. CLAIMED.
- Team: TATSU ecosystem (also ran SN84 earlier). VERIFIED repo description.

### 76 Ormas — outcomes API for coding work (registered 09-06)
- Submit: delivered code (a branch) for real customer coding tasks, at a firm USD quote. VERIFIED: `sn76-index.md` (measured 09-20).
- Score: **real customers**. The validator runs the customer's `verify_command`; weight ∝ settled USD in a 48 h window. VERIFIED.
- Pay: proportional to settled USD; in practice one miner (uid 102) held incentive 1.000 on 09-20. Entry is invite-only. VERIFIED (09-20).
- Product: pay-only-on-pass coding work; a paid receipt is claimed from an operator-run validator; median quote $0.39/task. CLAIMED / VERIFIED (09-20).
- Team: Heron Cove LLC (Wyoming); its private miner competes. VERIFIED README.
- Chain: MB 1.00 → 0.97, 0 τ/day.

### 59 — no identity (registered 08-28, started ~10-20)
- UNKNOWN project. VERIFIED chain: earns 7.3 τ/day (rank 54) with MB 0; owner vector .33/.32/.35. A third party says the owner raised its cut to ~32% in late October. CLAIMED. The previous occupant, Babelbit, is not linked.

### 90 KubeTEE — confidential Kubernetes GPU clusters (registered 07-14; top-60 under 9 months)
- Submit: compute. Operator-onboarded RKE2/Rancher GPU clusters with TDX plus NVIDIA CC. VERIFIED: `sn90-onboarding-is-operator-gated.md` (09-17).
- Score: no performance term. weight = Σ(USD card × GPU count) × hours / emission pool; scored only if the operator labelled the cluster. VERIFIED (`miner_scoring.compute_weights`, 09-17).
- Pay: spread pro rata by GPUs, capped by the pool. The hard-coded owner-related UID 56 took 53%. VERIFIED (09-17).
- Product: confidential inference (LiteLLM gateway); H100 $4/GPU-hr card. The site claims "external inference demand is already paying"; its own README says buyer routes were withdrawn. CLAIMED, contradictory.
- Team: KubeTEE AI LTD ("Pierre", who claims prior work on Targon SN4, Chutes SN64 and Lium SN51). CLAIMED.

### 58 Attune — robot learning: Vector expert scripts plus Horizon data (registered 06-29; top-60 under 9 months)
- Submit: a deterministic CPU bin-picking expert as a Docker image (Vector lane), one commit per hotkey ever, plus a 0.1 TAO fee. VERIFIED: `/home/dev/attune/expert/r2/INDEX.md`. Horizon = phone data collection (CLAIMED).
- Score: deterministic simulator. Phase 1 = 100 scenes on the miner's machine; phase 2 = validator re-run with private scenes. Rounds rank the top 3. VERIFIED.
- Pay: Vector 30% / Horizon 70% of miner emission (CLAIMED site); top 3 per round (VERIFIED rules).
- Product: example "food production line"; no named customer, revenue or buyback. CLAIMED.
- Team: Robotensor (org created 2026-08-25); no entity named.

### 97 Ingot — FP8/quantization KOTH (registered 03-14; top-60 under 9 months)
- Submit: a quantized model (FP8 copy of Qwen3.8-27B). One eval per hotkey. VERIFIED: `sn97-index.md` (10-20).
- Score: benchmark. Paired KL and hidden-state distance against the teacher on sampled prompts. VERIFIED.
- Pay: the newest 5 kings get 20% each for 5 days; the rest burns to uid 0. VERIFIED (10-20).
- Product: none named. CLAIMED.
- Team: **Dendrite** (Dendrite Quantum LTD, Cyprus), which also runs SOMA/Bitts SN114 and lists work on SN3 Teutonic and SN66. CLAIMED (dendrite.holdings, bitts.io).

## 3. Young subnets that ramped fast vs stayed at ~0

"Fast" = top-48 TAO/day within about 60 days of registration. Facts in columns; only the last block is INFERENCE.

| netuid | name | age d | TAO/day 12-01 (rank) | category | miners submit | scoring type | product live? | MB 12-01 |
|---|---|---|---|---|---|---|---|---|
| 7 | Tensorader | 8 | 22.9 (38) | trading signals | outputs (orders to operator API) | formula on operator-supplied data | no (sim demo) CLAIMED | 0.00 |
| 113 | Elo | 14 | 32.9 (30) | agent browser | agent code | deterministic synthetic tasks, speed | no ("coming soon") | 0.00 |
| 26 | Pocket | 15 | 53.1 (21) | personal agents | agent code | deterministic synthetic tasks, operator-private | UNKNOWN | 0.00 |
| 35 | TTedu | 19 | 21.3 (39) | education | nothing technical (agencies) | real usage (YouTube watch-minutes) | free lectures | 0.70 |
| 99 | Axonry | 25 | 14.2 (43); 90.2 (12) on 11-23 | model training method | method code (run by operator agent) | public benchmarks vs champion | no | 0.50 |
| 36 | Weir | 28 | 28.4 (34) | GPU rental | compute | hardware proof + rentals (private validator) | yes, rental console CLAIMED | 0.00 |
| 92 | REAX | 52 | 86.8 (11) | decision-model inference | models / engines | private benchmark | API "not yet open" | 0.00 |
| 116 | Carbon | 58 | 50.7 (24) | physics surrogates | recipe code | deterministic hidden tests | no ("demand unproven") | 0.00 |
| **near 0** | | | | | | | | |
| 129 | Microtensor | 5 | 0 | small models | models + system code | deterministic hidden tasks | API, billing not open | 1.00 |
| 130 / 84 | (none) | 3 / 11 | 0 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | 1.00 |
| 47 | Optia | 17 | 0 | SEO SaaS | UNKNOWN | UNKNOWN | **yes, priced SaaS** CLAIMED | 1.00 |
| 78 | (none) | 21 | 0 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | 1.00 |
| 16 | (none) | 32 | 0.05 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | 0.00 (EMA 0.0010) |
| 70 | Fugal | 36 | 0 (2.2 on 11-23) | LLM router | router image in TEE | benchmark | beta bot | 1.00 |
| 103 | Terza | 42 | 0.24 | inference API | service | deterministic probes | early access | 0.00 (EMA 0.0015) |
| 86 | OnSale | 47 | 0.02 | for sale | — | — | no | 0.00 (EMA 0.0008) |
| 82 | Noah | 65 | 0 | staking vault | deposits | on-chain receipts | vault | 0.98 + emission disabled |
| 108 | ChipForge | 71 | 0 | chip design | RTL designs | deterministic EDA | no | 1.00 |
| 76 | Ormas | 86 | 0 | coding outcomes | delivered code | real customers | invite-only, tiny | 0.97 |
| 57 / 109 / 131 | Roa / — / Unidroid | 9 / 12 / 1 | — | — | — | — | — | not started |

Observed pattern (each item INFERENCE unless marked):
- Every subnet in the "near 0" group has either MB ≥ 0.97 (VERIFIED chain) or an EMA price at or below ~0.0015, roughly the pruning-head level (VERIFIED chain). Every fast subnet has MB ≤ 0.70 and an EMA ≥ 0.0064. The two levers the chain formula reads (EMA price and MB) separate the groups exactly. That is the formula, not an explanation.
- The 11-23 → 12-01 swings (Elo, Carbon, REAX, TTedu up; Axonry, Fugal down) track owner-side MB changes more than price (VERIFIED numbers in §1). A subnet can sit at a fair EMA and earn 0 while the owner routes weight to uid 0 (Optia EMA 0.0106 on 11-23 with MB 1.00).
- Among fast subnets, 5 of 8 are code or method competitions with WTA/KOTH or champion-podium payout (Elo, Pocket, Axonry, Carbon, REAX); 2 are usage/real-world-scored (Weir rentals, TTedu watch-minutes); 1 is a trading-signal subnet. None of the 8 shows verified revenue; 2 have a product a buyer can use today by their own claim (Weir, TTedu's free lectures).
- A live priced product did not by itself bring emission: Optia (priced SaaS) is at 0 because MB = 1. Terza (early-access API) is near 0 through a low EMA price, with MB 0.
- Ramp speed: Tensorader reached rank 38 five days after start_call, and Elo rank 30 within about 13 days of start (most of it after MB went to 0). Axonry was at rank 12 by day 17 and then fell. This contradicts the 11-23 note in B_landscape §2.3 ("a new subnet earns little TAO share for weeks"), as D_refresh §6 already corrected.
- Several fast subnets share a structure: scoring runs on a single operator or a private service, and the public validator copies the operator's result (Pocket's results URL, Unidroid's weight targets, Tensorader's `/miners` API, Weir's private validator, Carbon's single door, TTedu's permissioned validators). VERIFIED per subnet above. This did not stop emission ramping.

## 4. Not verified / limits

- Every TAO/day figure is one block per date. There are only two snapshots, so there is no daily trajectory and no time-to-rank measurement beyond these two points.
- Why MB changed on Elo, Carbon, REAX, TTedu, Axonry and Fugal was not checked (no metagraph weight reads).
- Deployed validator code is private or unknown for Pocket (operator-private scoring), Weir (validator deleted 11-12), REAX (live rules ahead of the repo) and Unidroid (platform weight targets).
- Projects on netuids 130, 84, 109, 78, 16 and 59: UNKNOWN.
- Optia's mechanism: UNKNOWN (no code anywhere).
- No revenue figure anywhere was verified; all revenue and buyback statements are CLAIMED or absent.
- Our local notes are dated: Ormas 09-20, KubeTEE 09-17, Ingot 10-20, Fugal 11-19, Axonry 11-21, REAX 11-24, Carbon 11-18/23, Microtensor 11-27, Attune 11-30. Mechanisms may have changed since.
- The worker code reads (all subnets without a local workspace) were spot-checked by me only for Pocket, Elo and TTedu.
- Team claims are unverified. No owner registration history or prior-subnet link was found for any anonymous team.
