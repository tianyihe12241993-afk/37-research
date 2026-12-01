# Why Bittensor? Fit of Bittensor for a continuous agent-skill security-scanner competition (fact base, as of 2026-12-01)

Tag legend:
- **[VERIFIED]**: I read the primary page in this session (2026-12-01).
- **[VERIFIED-LOCAL]**: from chain reads or subtensor source read by this project. The source is named: `notes/B_landscape.md` (spec 493, read 2026-11-23), `notes/chain_snapshot_20261201.json` (block 9,625,102), or `notes/F_competition_map_20261201.md`. These are under /home/dev/work/37/37-research/. Not re-read on the web by me.
- **[CLAIMED]**: a secondary page, a search snippet, or an operator's own claim that I did not verify.
- **[INFERENCE]**: my reasoning, not stated by any source.

Dates are given wherever the source gives one. Facts older than about 4 weeks carry their own date.

## 1. What Bittensor's incentive mechanism concretely provides (dTAO, alpha, emission split, Yuma, commit-reveal), with current numbers

### Takeaway
Every started subnet mints its own token ("alpha"), about 1 alpha per 12-second block to participants. By default, 41% of that goes to miners, 41% to validators and stakers, and 18% to the owner. Validators' stake-weighted, clipped weights (Yuma Consensus) decide which miner gets the miner share, and this repeats every tempo (360 blocks, about 72 minutes) with no end date and no sponsor. That is the whole "why miners keep improving" story: whoever currently ranks top is paid every ~72 minutes until someone beats them.

The catch is that the TAO-denominated value depends on the subnet's market price and on a steep top-32 gate. The median subnet receives about 1.9 TAO/day of TAO-side emission, while the top 5 receive 180-549 TAO/day. A new subnet also starts with an EMA price of 0 and needs weeks to earn a meaningful share.

### Cited Findings
**Core mechanics (official docs, current)**
- Each subnet "has its own token, alpha, traded against TAO in the subnet's pool". Staking swaps TAO to alpha at the pool price, and unstaking swaps back. [VERIFIED] [bittensor.com/docs/concepts/network](https://bittensor.com/docs/concepts/network)
- "At the epoch boundary Yuma Consensus combines those weights — weighted by validator stake — into ranks, trust, and incentive, which set each participant's share of the emission." [VERIFIED] [docs/concepts/network](https://bittensor.com/docs/concepts/network)
- Validator permits:
  - Permits go to the top neurons by stake weight, up to `max_allowed_validators` (default 128), recalculated every epoch.
  - Registering on a full subnet "evicts the lowest-ranked non-immune neuron".
  - [VERIFIED] [docs/concepts/network](https://bittensor.com/docs/concepts/network)
- Block emission and halving:
  - "current emission is 0.5 TAO per block, roughly 3,600 TAO per day". The first halving was in December 2025.
  - Halvings trigger on issuance thresholds, not block counts.
  - dTAO launched in February 2025 (first dTAO block 4,920,351). Default tempo is 360 blocks.
  - [VERIFIED] [bittensor.com/docs/concepts/emissions](https://bittensor.com/docs/concepts/emissions)
- Subnet share of TAO emission is computed in three stages:
  1. Each eligible subnet's EMA price becomes a share of total demand.
  2. The share is scaled by `1 − MinerBurned` ("withheld incentive counts whether it is recycled or burned").
  3. An emission gate whose midpoint `theta` defaults to the 32nd-highest share reduces weak shares.
  - [VERIFIED] [docs/concepts/emissions](https://bittensor.com/docs/concepts/emissions)
- Gate and history detail (from source):
  - The gate is `s/(1+(θ/s)^3)`, and θ is recomputed every 360 blocks (θ = 0.00840 on 2026-11-23).
  - The taoflow share code is dead code in v493.
  - Commit history: "Switch subnet emissions to price-based shares" on 2026-06-22; the emission gate in v440 on 2026-07-27; miner-burn scaling restored on 2026-08-12. These are commit dates, not deploy dates.
  - [VERIFIED-LOCAL] `notes/B_landscape.md` §2.3, read from subtensor tag v493 ([github.com/opentensor/subtensor](https://github.com/opentensor/subtensor))
- History: in November 2025 "Taoflow" based emissions on net TAO flows (about an 87-day EMA). Before that, dTAO prices set shares, and before dTAO the top 64 validators by stake decided. [VERIFIED] [FalconX "State of Bittensor", 2026-05-13](https://www.falconx.io/newsroom/state-of-bittensor-subnet-adoption-trends-network-mechanics-and-covenants-departure)
  - This was superseded by the price-EMA shares above, per the docs and source.
- Default split: 18% owner, 41% miners, 41% validators and their stakers. The owner can change it within chain bounds: miners ≥ 33%, validators ≤ 50%. [VERIFIED] [docs/concepts/emissions](https://bittensor.com/docs/concepts/emissions)
  - Chain detail: `SubnetOwnerCut` = 11,796/65,535 = 18.0%. Owner ≤ 33%, burn+recycle ≤ 33%, changeable once a week. [VERIFIED-LOCAL] `notes/B_landscape.md` §2.3
  - Live examples on 2026-11-23: SN92 [owner .26, val .41, miner .33]; SN51 [.09, .41, .50]. [VERIFIED-LOCAL] same file
- Yuma Consensus math:
  - Consensus is "the highest weight level supported by at least `kappa` of active stake" (kappa ≈ 0.5). "Weights above consensus are clipped down to it."
  - Miner rank is the stake-weighted sum of clipped weights, and normalised ranks become incentive.
  - Bonds use an EMA with alpha 0.1 by default. Validator dividends = bonds × miner incentive.
  - Liquid alpha (0.7-0.9) applies only when `yuma3_enabled` is on.
  - [VERIFIED] [docs/concepts/emissions](https://bittensor.com/docs/concepts/emissions)
- Alpha minting:
  - Up to 1 alpha per block goes to participants (`alpha_out`), plus an `alpha_in` pool injection. A young subnet can mint up to 2 alpha per block in total.
  - Root's baseline share is "taken off the top of the validator slot".
  - [VERIFIED] [docs/concepts/emissions](https://bittensor.com/docs/concepts/emissions)
  - Chain read: every started subnet mints `alpha_out` = 1.0 per block regardless of its TAO share. The TAO share only sets how much TAO enters the pool or funds "chain buys". [VERIFIED-LOCAL] `notes/B_landscape.md` §2.3

**Commit-reveal and weight copying**
- `commit_reveal_weights_enabled` is on "(the default for new subnets)". Plain `set_weights` is then rejected.
  - Weights are committed as a salted hash, or as a drand timelock payload that the chain "auto-decrypts at a drand round, no reveal transaction needed".
  - Values "only become public an epoch or more later". The period is set by `commit_reveal_period`.
  - Purpose: "so weight-copying validators cannot free-ride on others' scoring work by mirroring their submissions in the same epoch."
  - [VERIFIED] [bittensor.com/docs/hyperparameters/commit-reveal-weights-enabled](https://www.bittensor.com/docs/hyperparameters/commit-reveal-weights-enabled)
- Limits of commit-reveal:
  - The older docs caveat: "This only works if the consensus weight matrix changes sufficiently on the time scale of the commit reveal interval". They suggest Liquid Alpha 2 to deregister copiers when weights change slowly. [CLAIMED, snippet] [docs.learnbittensor.org/concepts/commit-reveal](https://docs.learnbittensor.org/concepts/commit-reveal) (that URL now redirects to bittensor.com/docs)
  - Opentensor working papers model copying as a repeated game: "Weight Copying in Bittensor" (May 2024), "Amplifying the Weight-copying Penalty" (July 2024), and a CCS 2024 poster (Liu, Yu, Steeves). They are not peer-reviewed. [CLAIMED] [BT_Weight_Copier-29May2024.pdf](https://docs.learnbittensor.org/papers/BT_Weight_Copier-29May2024.pdf), [ACM_CCS2024_Poster.pdf](https://docs.learnbittensor.org/papers/ACM_CCS2024_Poster.pdf)

**In practice the owner is the evaluator**
- In v493 the owner hotkey may set weights regardless of stake and always holds a validator permit. At registration, every root validator is auto-childkeyed (100%) to the owner hotkey. The docs say the opposite about the stake requirement. [VERIFIED-LOCAL] `notes/B_landscape.md` §2.4 (`check_weights_min_stake`, `staking/auto_parent.rs`)
- sundae_bar's README: "Some validators child-key to sundae_bar's scoring validator and copy its weights." [VERIFIED] [github.com/sundae-bar/bittensor-subnet](https://github.com/sundae-bar/bittensor-subnet)

**Emission per subnet now (TAO side)**

Chain block 9,625,102, 2026-12-01. TAO/day = (`SubnetTaoInEmission` + `SubnetExcessTao`) at one block × 7,200. This is a single-block figure, not an average.

| Measure | Value |
|---|---|
| Total | 3,600 TAO/day |
| Top 5 | SN51 Lium 548.6; SN64 Chutes 280.9; SN4 Targon 245.8; SN120 Affine 181.6; SN8 Vanta 180.6 |
| Median subnet | 1.94 TAO/day |
| Subnets ≥ 100 TAO/day | 9 |
| Subnets ≥ 50 | 24 |
| Subnets ≥ 10 | 48 |
| Subnets ≥ 1 | 70 |
| Subnets ≈ 0 (< 0.05) | 39 |
| Top-32 share | 88.6% |

[VERIFIED-LOCAL] My computation from `notes/chain_snapshot_20261201.json`. The 2026-11-23 snapshot gave a top-32 share of 95.8-96.1% (`notes/B_landscape.md`). The two single-block reads disagree, so quote it as "roughly 90-96%".

**Burned miner emission**
- MinerBurned on 2026-12-01: 21 subnets ≈ 1.0 (miners paid nothing) and 41 above 0.5. [VERIFIED-LOCAL] chain snapshot
- FalconX: as of 2026-04-16, "67 of 128 subnets burned 99%+ of incentives, and 20 burned 0%". [VERIFIED] [FalconX](https://www.falconx.io/newsroom/state-of-bittensor-subnet-adoption-trends-network-mechanics-and-covenants-departure)

**Entering as a new subnet**
- **EMA ramp:** a new subnet's EMA price starts at 0 and ramps over about 4 weeks (`EMAPriceHalvingBlocks`). Observed shares: a 7-day-old subnet got 0.6% of emission, and a 17-day-old one got 2.5%. [VERIFIED-LOCAL] `notes/B_landscape.md` §2.3
- **Lock cost:** τ273.47 on 2026-11-23 (about $52k at the chain oracle's 190.63 USD/TAO).
  - The price doubles at each registration and decays to a 1-TAO floor over about 4 days. Only one registration is allowed network-wide per about 36 h.
  - The lock is not refundable for new subnets; the owner recoups only through the owner cut.
  - [VERIFIED-LOCAL] `notes/B_landscape.md` §2.1
- **Cap and pruning:** the cap is 128 subnets, and the chain is full. At each new registration, the non-immune subnet with the lowest EMA price is pruned.
  - Immunity is 432,000 blocks (about 60 days) on chain. The docs say 6 months (genesis default), and FalconX said four months in May 2026. The sources disagree; the chain value applies.
  - [VERIFIED-LOCAL] `notes/B_landscape.md` §2.2; [VERIFIED] [FalconX](https://www.falconx.io/newsroom/state-of-bittensor-subnet-adoption-trends-network-mechanics-and-covenants-departure)
- **Root kill switch:** root can switch off a subnet's TAO emission (`SubnetEmissionEnabled`). It was false for SN110 and SN82 on 2026-11-23. [VERIFIED-LOCAL] `notes/B_landscape.md` §2.3
- **Ownership takeover:** after a subnet is 1 year old, ownership passes to any hotkey whose lock-conviction exceeds 18% of eligible alpha. `OwnerCutAutoLockEnabled` defends against this. [VERIFIED-LOCAL] `notes/B_landscape.md` §2.2
- **Gamma:** a "service credit, minted by burning [a subnet's] alpha and valued in US dollars", spent by API-key hotkeys. It was live on 13 subnets on 2026-11-23. This is a native on-chain way for customers to pay a subnet. [VERIFIED-LOCAL] `notes/B_landscape.md` §2.3 (`subnets/gamma.rs`)

**Network context (May 2026)**
- 128 subnets, up from 64 at the dTAO launch.
- 21.3% of TAO staked to subnets and 49.6% to root (as of 2026-05-01).
- TAO market cap about $2.4B.
- Only 9 subnets have more than 1,000 traders, and only 4 have $1M+ of 2% AMM depth.
- [VERIFIED] [FalconX, 2026-05-13](https://www.falconx.io/newsroom/state-of-bittensor-subnet-adoption-trends-network-mechanics-and-covenants-departure)

### Inferences
**Plain-language version for a non-crypto team.**
- The network prints a fixed budget of subnet tokens every 12 seconds. For a scanner subnet, 41% of that budget is paid continuously to the scanner authors that the validators currently rank best.
- Nobody has to fund a prize pool, and the competition never "closes". An incumbent keeps earning only until a challenger beats it by the subnet's margin, so improvement is the only way to keep income.
- Miner income ≈ 0.41 × 7,200 alpha/day × alpha price (in TAO). At a young-subnet alpha price of 0.008 τ and about $190/TAO, that is about 23.6 τ, or about $4.5k per day, for the whole miner pool. This is before slippage when miners sell.
- That number moves with the token price. It is not a fixed prize.

**Five design consequences for a scanner subnet:**
1. **A burn hiatus starves the subnet.** A subnet that pays 100% to burn between rounds gets a zero TAO share. sundae_bar is a live example: MinerBurned 1.00, rank 127 on 2026-12-01.
2. **Visible activity is needed.** A new subnet earns little TAO share for weeks. It must hold an EMA price above the pruning floor by about day 60.
3. **Yuma does not decentralise the judging.** The owner validator effectively scores, and others child-key to it or copy it. So "decentralised judging" is not what Bittensor provides for an operator-run benchmark. What it provides is permissionless entry, an on-chain payment rail, and on-chain timestamps.
4. **Re-runnable scoring is the honest substitute.** A deterministic evaluator whose code and post-round items are published is what lets third parties check the owner.
5. **Commit-reveal and copying are separate problems.** Commit-reveal targets validator weight-copying. Miner code copying is a separate problem that the subnet must solve itself (see Q2).

### Gaps
- There is no official published figure for "emission per subnet range". The distribution above is a single-block computation from our chain snapshot; a 7- or 30-day average was not computed.
- How long `commit_reveal_period` defaults to now: the page links it, but I did not read the hyperparameter page itself.
- Whether `yuma3_enabled` / liquid alpha is on by default for new subnets was not checked.
- The current TAO/USD price was not fetched live. The 190.63 figure is the chain oracle reading on 2026-11-23, and its scaling is an inference.

## 2. Subnets that run "submit code, validator benchmarks it on hidden or fresh tasks" competitions: mechanics and outcome evidence

### Takeaway
At least 12 live subnets run agent-code competitions, and another ~25 run model, recipe or solution competitions. The design vocabulary is mature:
- seeded or hidden per-round tasks
- on-chain hash commitments
- upload fees
- similarity and LLM code-review gates
- dethrone margins with decay
- mostly winner-take-all or top-heavy pay

Outcome evidence that a competition beat a public baseline is thin and almost entirely self-reported. The strongest cases are Templar's Covenant-72B (a training run, not a code benchmark) and Ridges' and Gradients' own benchmark claims. Our own first-hand records show recurring failures: score noise larger than the margin, "hidden" sets that leak, copy farms, and LLM-judge lotteries.

The only security-audit agent subnet, Bitsec SN60, is small: 0.1 TAO/day and MinerBurned 0.50 on 2026-12-01.

### Cited Findings
**Ridges (SN62, SWE agents)**

*Mechanism:*
- Miners upload `agent.py` with contract `agent_main(input) -> str`, which returns a diff.
- Uploads need OpenRouter runtime and management keys with logging, broadcast and data-discount logging disabled.
- "The highest-scoring agent earns emissions."
- The upload price "starts at $5, rises about 15% with every upload" and "halves every 30 minutes back toward $5", paid by burning alpha.
- [VERIFIED] [github.com/ridgesai/ridges](https://github.com/ridgesai/ridges) (README, undated)

*Earlier project notes (2026-09-10, stale):*
- Tasks were real upstream fixes rolled back. Screening sets came first, then a validator set of about 50 problems.
- An LLM "hardcoding judge" rejected 31.8% of uploads.
- Only problems solved by every validator counted.
- Pay was a decaying royalty: +3% vs the leader, a 14-day half-life, and the first approved agent of a set was worth about 100x a later one.
- [VERIFIED-LOCAL] `notes/F_competition_map_20261201.md` §2A

*Leaks and copies (our notes, 09-10):*
- The open read API leaked hidden test names, and all 110 problems were public.
- Two 99.99%-identical agents passed screening at 0.77, then collapsed to 0.20-0.34.
- [VERIFIED-LOCAL] `F_competition_map` §3.3-3.4

*Outcome claims:*
- 80.3% on SWE-bench (2025, team-relayed). [CLAIMED] [TAO Daily](https://taodaily.io/ridges-ai-achieves-80-3-on-swe-bench-outpacing-industry-giants)
- A mixed-set benchmark including Polyglot reportedly dropped from 88% to about 17-18%. [CLAIMED] [iq.wiki](https://iq.wiki/wiki/ridges-ai)
- SWE-bench Verified itself is now considered contaminated (see Q5).

**Affine (SN120, RL post-training)**
- Miners submit an RL batch plus recipe knobs, and the validator trains a GRPO LoRA on a 9B model.
- It uses a rotating public pool of 2,000 tasks per round. Defences: exact-hash and rollout-overlap dedup, a KL floor and ceiling, a recitation block, and one entry per hotkey per turn.
- A pending crown is confirmed by a fresh re-test, and confirmed kings split equally.
- [CLAIMED] `F_competition_map` §2C, from [github.com/AffineFoundation/affine](https://github.com/AffineFoundation/affine)
- Chain: 181.6 TAO/day, rank 4 (2026-12-01). [VERIFIED-LOCAL]
- Outcome evidence: none found.

**Gradients (SN56, AutoML training-code tournaments)**
- Miners submit a GitHub repo and commit of training code, run on the operator's H100s against hidden held-out loss.
- Defences: an identical-source group is removed; an LLM dedup judge checks against entrants and the incumbent "boss"; a Claude anti-cheat review; one entry per IP, GitHub account and coldkey.
- Weekly R1→R3→boss round; the crown needs wins on at least 5 of 7 tasks. Payout 76.2/19.0/4.8%, entry fee 0.4-0.7 TAO.
- [VERIFIED-LOCAL] notes 11-30 in `F_competition_map` §2C
- Entries differ by about 0.1% against a 1% bar, and the boss held for 20 weeks. [VERIFIED-LOCAL] §3.1
- Outcome claim (self-reported, arXiv 2506.07940): 180 fine-tuning experiments (70M-70B). Gradients won 82.8% against HF AutoTrain and 100% against TogetherAI, Databricks and Google Cloud, with mean improvements of 11.8% and 42.1%. [CLAIMED] [arXiv 2506.07940](https://arxiv.org/html/2506.07940v2); no independent replication found.

**Templar → Covenant → Teutonic (SN3, decentralised pretraining)**
- Covenant-72B was pretrained by 20+ permissionless peers (each with at least 8×B200) using SparseLoCo and the "Gauntlet" incentive.
  - The paper says about 1.1T tokens and compares it to LLaMA-2-70B; the HF card describes a 420B-token checkpoint.
  - This is the strongest public "competition produced a real artifact" case, though it is a training run, not a code benchmark.
  - [CLAIMED] [arXiv 2603.08163](https://arxiv.org/abs/2603.08163v2), [HF model card](https://huggingface.co/1Covenant/Covenant72B/blob/main/README.md)
- Covenant then left Bittensor in April 2026 (see Q4). SN3 restarted "aiming to train a 1B-parameter model". [VERIFIED] [FalconX](https://www.falconx.io/newsroom/state-of-bittensor-subnet-adoption-trends-network-mechanics-and-covenants-departure)
- SN3 is now "Teutonic", "Coordinated Learning", with contact arbos@bittensor.com. [VERIFIED-LOCAL] chain identity, 2026-12-01
- Our notes (09-21, stale) on Teutonic:
  - king-of-the-hill full checkpoints on a public eval corpus
  - one eval per hotkey, ever
  - one coldkey held all 5 slots on 08-12, and weekly improvement collapsed from 11.4 to 0.02
  - [VERIFIED-LOCAL] `F_competition_map` §3.6

**Bitsec (SN60, smart-contract audit agent; the closest analogue)**
- The miner submits `miner/agent.py`. "The agent must expose `agent_main()` and return a JSON-serializable report with a top-level `vulnerabilities` list."
- The miner supplies an execution API key.
- Validators run agents in sandboxed containers, "score their findings against benchmark ground truth", and "submit results back to the platform".
- Anti-copy and reward rules are deferred to docs.bitsec.ai.
- [VERIFIED] [Bitsec-AI/sandbox README](https://raw.githubusercontent.com/Bitsec-AI/sandbox/main/README.md)
- Earlier worker read (not re-checked by me):
  - SCA-Bench is 4 real human-audited codebases, and "the evaluation set is known".
  - Defences: token and AST fingerprinting, "hard-steering" detection, manual review of the top agents, and an LLM screener.
  - Pass requires all findings to be right in at least 2 of 3 runs. Winner-take-all.
  - [CLAIMED] `F_competition_map` §2A
- Outcome claim: "47+ agents" in the latest round, with the top agent above 50% on its own suite. [CLAIMED] [TAO Daily](https://taodaily.io/bitsec-sn60-just-hit-a-new-standard-for-ai-security-agents/)
- Chain: 0.1 TAO/day, rank 86, MinerBurned 0.50 (2026-12-01). [VERIFIED-LOCAL]

**sundae_bar (SN121, enterprise agent skills; same artifact type: SKILL.md)**

*Submission and fees:*
- `SKILL.md` ≤ 10,000 bytes, plus up to 30 reference files.
- "Every submission pays a fee of 0.05 TAO", and a low or gated score is not refunded.
- At most 5 scored submissions per hotkey per Challenge.

*Challenges and scoring:*
- Challenges come from "Real business demand", with a public brief and an evaluation suite.
- The suite (scenarios, rubric, graders) is open to audit. The agent sees only the scenario input. Pre-gates that can zero a submission are unpublished: "We do not publish how they decide."
- Weights: skill_use 30% (LLM), scenario quality 30%, LLM rubric judge 30%, deterministic novelty 10%.

*Anti-copy:*
- Embedding similarity is checked before the fee is taken: ≥ 93% to another account is refused, and ≥ 97% to one's own is refused.

*Pay:*
- The leader must beat the incumbent by 0.01, and ties go to the incumbent.
- "#1 miner receives 50% of validator weight; UID 0 the other 50%." Between Challenges, 100% is burned.
- A 20% leader-share fee was switched off on 2026-11-27.

*Company:*
- Sundae Bar AI PLC is AIM-listed. A portion of commercial revenue "is intended to support buybacks". No customers are named.

[VERIFIED] [github.com/sundae-bar/bittensor-subnet](https://github.com/sundae-bar/bittensor-subnet)

- Note: the earlier map entry said "80% bar, then human review". The README now describes an automated "research agent" with no human reviewer, so the README supersedes the map.
- Chain: 0.0 TAO/day, rank 127, MinerBurned 1.00 (2026-12-01). [VERIFIED-LOCAL]

**Other live agent-code competitions**

[VERIFIED-LOCAL notes or CLAIMED README per `F_competition_map` §2A; TAO/day is from 2026-12-01]

| Subnet | Domain | Mechanics | TAO/day |
|---|---|---|---|
| SN114 Bitts | context compressor for coding agents | hidden SWE tasks that become public after eval; duplicate upload → 409; permanent per-hotkey ban on manual review; deterministic token-cost score | 75.8 |
| SN15 ORO | shopping agent | hidden 90-task world per race; static-analysis bans on lookup tables; structural similarity check; top agent about 93% | 68.4 |
| SN26 Pocket | personal agent harness | tasks seeded from sha256(roundId + cutoff block hash); hash committed on chain, source made public within 300 blocks; ties go to the earlier commitment; winner-take-all | 53.1 |
| SN113 Elo | browser agent speed | 60 seeded tasks on self-hosted sites; challenger must win by max(2.5%, 3x measurement error) plus a significance test | 32.9 |
| SN124 Swarm | drone policy | fresh seeded worlds every 14 days | 27.6 |
| SN67 Harnyx | deep research | LLM pairwise judge; global content-hash 409 | 1.2 |
| SN118 Ditto | memory harness | MinHash copy hold at Jaccard 0.75 | 1.2 |
| SN111 Claims | science claim extraction | — | 1.0 |
| SN98 NeverPlayAlone | Minecraft bots | — | 0.2 |

**First-hand failure record across these subnets**

[VERIFIED-LOCAL] `notes/F_competition_map_20261201.md` Part 3; each case is sourced to a memory file there.

| Failure | Cases |
|---|---|
| Noise larger than the dethrone margin | 17 cases, e.g. SN10 (same submission scored 0.72 then 0.32 against a 1% moat); SN98 (byte-identical entries placed #2/#6/#7/#11); SN118 (crown mathematically frozen) |
| LLM reviews or judges acting as lotteries | SN67: identical code scored 5.00 vs 3.50. SN114: human review failed ranks 1-18. SN118: review rejected 62-66% |
| "Hidden" sets leaking | 9 cases: SN3 world-readable bucket, SN44 private shards public, SN62 open read API |
| Copy farms | SN44 clone squad held all 3 slots; SN49 admins skipped ranks 1-21 as clones; SN17 banned 58 colluding hotkeys |
| Capture | SN67: one coldkey took 51.85% of miner emission |

### Inferences
- **The building blocks for a scanner competition already exist on Bittensor and have been field-tested:** seeded or hidden rounds, an on-chain commitment hash for priority, upload fees as a spam and copy brake, a similarity gate before the fee, margin plus decay for the incumbent, and post-round publication. A new subnet would not be inventing the format.
- **The design should lean on things that do not depend on the judge.** The commonest failures are measurement failures, not mechanism failures: noise above the margin, leaks, and LLM-judge variance. That argues for deterministic labels, a large fresh item set per round, a margin set from measured noise, and items released only after the round.
- **No subnet shows independently verified evidence that its competition beat a strong public baseline.** The chapter should not claim Bittensor competitions are proven to produce state of the art. "Plausible and sometimes self-reported" is the honest wording.
- **The security-audit niche on Bittensor is thin.** Bitsec earns 0.1 TAO/day with MinerBurned 0.50, and Bitsec's eval set is public (per the earlier worker read). Skill-malware detection specifically is unoccupied, consistent with `notes/N_corrections_20261201.md` item 21.

### Gaps
- Bitsec's current reward and anti-copy rules (docs.bitsec.ai) were not read in this session.
- Ridges' current problem source and payout (docs.ridges.ai) were not read; our Ridges mechanism notes date from 2026-09-10.
- Affine's outcome evidence (any eval showing its trained LoRAs beat a baseline): none found.
- No independent (non-team) evaluation of any subnet's output against a public baseline was found.

## 3. Does any subnet earn external revenue or have paying customers? (amounts, dates, buybacks)

### Takeaway
Yes, but it is concentrated in compute and inference subnets, estimated rather than audited, and small relative to emissions. SubConnect's 2026-11-04 estimate is about $70M ARR across subnets (off-chain records, unaudited). That covers only 9-23% of more than $300M per year of emissions. Compute and infrastructure make up 78-82% of it.

No benchmark or competition subnet has verified paying customers for its competition output. Buybacks are real at a few subnets (Lium, Chutes), and Bittensor now has a native on-chain payment path (Gamma).

### Cited Findings
**Network-level estimates**
- **SubConnect, 2026-11-04:**
  - About $70M ARR, up from about $50M in October (a 40% month-on-month increase), with a $32-35M baseline in late Aug and early Sep 2026.
  - Leaders: Lium SN51, Targon SN4 and Engy SN53; Bitcast, Almanac, Score and Vanta also contribute. No per-subnet amounts are given.
  - Compute/infra is 78-82%. "They are estimates drawn from off-chain payment records", not audited.
  - Emissions are estimated at more than $300M per year, and revenue covers 9-23% of that.
  - Fourteen revenue-generating subnets were buying back alpha at the index launch.
  - [VERIFIED, article read; figures CLAIMED by SubConnect] [Crypto Briefing](https://cryptobriefing.com/bittensor-revenue-run-rate-70m/)
- **SubConnect index, Aug 2026:**
  - 24 subnets at $28-35M annualised, with Lium at $8-10M, Targon $5.5-6M and Chutes $4-5M.
  - 14 of 24 buy back their own alpha.
  - "Two subnets earn more from customers than from miner emissions" (unnamed).
  - [CLAIMED] [EdgeX relay, 2026-09-21](https://pro.edgex.exchange/en-US/news/article/bittensor-subnets-customer-revenue), via `notes/B_landscape.md`
- **About $43M** "AI service revenue" in Q1 2026. This may be one estimate repeated across outlets. [CLAIMED] [BlockEden blog, 2026-05-03](https://blockeden.xyz/blog/2026/05/03/bittensor-43m-revenue-decentralized-ai-inflection/)
- **Protocol-level revenue:** "$17M+" annualised per Artemis, from registration and transaction fees. This is not customer revenue.
  - Chutes' alpha was down about 78% from its April 2025 high.
  - "Chutes and Lium reportedly direct most or all revenue to buybacks."
  - As of 2026-05-04, 42 subnets received chain buys of up to 330 TAO/day.
  - [VERIFIED] [FalconX, 2026-05-13](https://www.falconx.io/newsroom/state-of-bittensor-subnet-adoption-trends-network-mechanics-and-covenants-departure)

**Individual subnets**
- **Chutes (SN64):**
  - DefiLlama's revenue series (adapter pulls `api.chutes.ai/daily_revenue_summary`) ends 2026-09-06, after which the endpoint became key-gated. [VERIFIED-LOCAL] `notes/B_landscape.md` (SN64 section)
  - The team reported $1,355,176 "last quarter" and $9-20k/day, with revenue covering "30 to 40 percent" of daily costs. [CLAIMED] TAO Daily recap 2026-02-07, as cited in `notes/B_landscape.md`; the URL was not recorded there.
- **Lium (SN51):**
  - Since 2025-11-07, credit payments are bought into SN51 alpha and burned ("amount burned will always equal protocol revenue").
  - A $700k buyback-and-burn was completed by 2026-04-08.
  - [CLAIMED] [TAO Daily, 2026-04-08](https://taodaily.io/lium-ramps-up-deflationary-strategy-with-daily-auto-burns-and-a-700k-buyback)
- **sundae_bar (SN121):**
  - Owned by Sundae Bar AI PLC (AIM: SBAR).
  - Revenue is future tense: "flat-rate Agent subscription together with usage-based fees".
  - A portion of revenue "is intended to support buybacks of ALPHA (121)". Pre-revenue.
  - [VERIFIED] [README](https://github.com/sundae-bar/bittensor-subnet)
- **Verified buyers in the competition map:**
  - Paying buyers are VERIFIED only for SN42 CADmind (real billed CAD jobs done by miner-hosted agents) and SN28 SayGM (a service, not a competition).
  - Everywhere else in the map the buyer is CLAIMED or UNKNOWN.
  - [VERIFIED-LOCAL] `notes/F_competition_map_20261201.md` "Not verified / limits"
- **Gamma (native payment path):**
  - A dollar-valued on-chain service credit, minted by burning a subnet's alpha.
  - 13 subnets have it enabled (25, 28, 37, 51, 53, 58, 75, 76, 80, 81, 94, 103, 117), with 95 deposits as of 2026-11-23.
  - [VERIFIED-LOCAL] `notes/B_landscape.md` §2.3

### Inferences
- **Revenue at Bittensor's revenue leaders comes from reselling a commodity** (GPU hours, inference), not from selling the output of a competition. A scanner subnet would be in the unproven category.
- **The honest pitch is "a perpetual R&D subsidy that might later be matched by revenue"**, not "a revenue-backed market".
- **Gamma (or an off-chain API whose fees buy back alpha) is the concrete mechanism** that would let registry or vendor buyers pay in dollars while supporting the token. It is the same pattern Lium uses.
- **The scanner market itself is mostly free and loss-leader.** See the sibling note `research_notes/에이전트 스킬 보안 문헌과 시장/vendors_buyers_pain.md`: Cisco and Snyk scanners are Apache-2.0, skills.sh audits are free, and only tiny paid offers exist. Buyer revenue for a scanner subnet should therefore be modelled as uncertain.

### Gaps
- No audited, on-chain revenue figure exists for any subnet; all ARR figures are off-chain estimates.
- The per-subnet revenue split in the November report was not published.
- The Stillcore Capital estimate ($50-65M/yr, Sept 2026) appeared only in a search summary with no traceable URL, so it was excluded.
- Which two subnets "earn more from customers than from emissions" is unnamed.

## 4. Strongest published criticisms: emission farming, weight copying, low real usage, validator centralisation, token-price dependence

### Takeaway
The strongest criticisms are documented, not speculative:
- **Concentration (peer-reviewed):** rewards track stake far more than performance (Lui & Sun, MARBLE 2025).
- **Governance (a demonstrated event):** Covenant/Templar, the subnet behind the network's flagship achievement, quit in April 2026, calling Bittensor "decentralization theatre". TAO fell about 15-27%.
- **Subsidy versus usage:** emissions run about 4-11x customer revenue (Q3), and most subnets burn incentives or have thin markets.
- **Price dependence:** miner pay is a token-denominated subsidy that tracks a thinly traded alpha price.

Weight copying is acknowledged by Opentensor itself and only partially fixed by commit-reveal.

### Cited Findings
**Concentration (academic)**
- Lui & Sun, "Bittensor Protocol: The Bitcoin in Decentralized Artificial Intelligence? A Critical and Empirical Analysis", arXiv 2507.02951 (v1, 2025-06-29), MARBLE 2025.
  - Using on-chain data from "all 64 active Bittensor subnets", they find "considerable concentration in both stake and rewards" and that "rewards are overwhelmingly driven by stake".
  - They propose performance-weighted emission splits and a stake cap at the "88th percentile".
  - [VERIFIED] [arXiv abstract](https://arxiv.org/abs/2507.02951)
- Secondary summaries of its tables:
  - top-1% wallets hold a median 89.8% of a subnet's stake
  - stake-reward correlation 0.50-0.80, performance-reward correlation 0.10-0.30
  - over half of subnets need under 1% of wallets for 51% of stake
  - stake Gini about 0.98
  - The data window ends Feb 2025, before dTAO's full effect and before taoflow and the price-EMA rules.
  - [CLAIMED] [proofoftalk.io](https://proofoftalk.io/blog/bittensor-at-the-louvre-decentralised-ai-institutional-summit/), [chatpaper](https://chatpaper.com/paper/158917)

**Governance: the Covenant exit**
- In April 2026, Covenant (Templar SN3, Basilica SN39, Grail SN81, three of the top 15 subnets by market cap) left and sold all its subnet tokens.
  - Subnet prices fell as much as 40%, and TAO fell 24% within hours.
  - Covenant cited governance and Jacob Steeves' control. Steeves disputed this, and the announcement was reportedly "written entirely in AI".
  - Steeves then promoted "Locked Stake" to stop sudden owner sales.
  - Verbatim FalconX risk lines: "heavily subsidizing subnets relative to what they have produced so far"; "a subnet's team can sell its tokens at any moment and wind down the project suddenly"; "128 subnets may simply be too many projects for investors to properly assess".
  - Note the author's conflict of interest: Gaspar also owns SubnetStats.
  - [VERIFIED] [FalconX, 2026-05-13](https://www.falconx.io/newsroom/state-of-bittensor-subnet-adoption-trends-network-mechanics-and-covenants-departure)
- Sam Dare called the structure "decentralization theatre", citing a "triumvirate" multisig for upgrades. He alleged that Steeves suspended emissions to Covenant's subnets.
  - Critics say Dare sold about 37,000 TAO of alpha before announcing.
  - Coverage is dated 2026-04-09; TAO drop estimates vary from 9% to 27% by outlet.
  - [CLAIMED] [The Block](https://www.theblock.co/news/ecosystems/2026-04-09-covenant-ai-exits-bittensor-tao-396959), [Cointelegraph](https://cointelegraph.com/news/covenant-ai-leaves-bittensor-decentralization-tao-drops-18)
- The mechanism for that allegation exists in code: root can set `SubnetEmissionEnabled` = false, which zeroes a subnet's TAO-side emission. It was false for SN110 and SN82 on 2026-11-23. [VERIFIED-LOCAL] `notes/B_landscape.md` §2.3

**Validator and owner control**
- Yellow.com, 2026-04-27:
  - Owners may control the validators that score their own subnet.
  - The top 10 validators can form a supermajority. Three colluding large validators could decide which miners survive "regardless of actual model quality".
  - Where ground truth is hard, "power shifts from objective metrics to validator judgment".
  - Competitive mining costs $1,500-6,000 per month.
  - It also claims "the top 64 validators control the entire flow of TAO emissions across all subnets". That describes the pre-dTAO rule and is contradicted by the current price-EMA share rule.
  - Few figures are sourced.
  - [VERIFIED, read; weakly sourced] [yellow.com](https://yellow.com/research/bittensor-decentralized-ai-market-control-2026); contradicted on emission control by [docs/concepts/emissions](https://bittensor.com/docs/concepts/emissions)
- In code, the owner hotkey always holds a validator permit and may set weights regardless of stake, and root validators are auto-childkeyed to the owner. [VERIFIED-LOCAL] `notes/B_landscape.md` §2.4
- sundae_bar documents that validators copy its scoring validator via child keys. [VERIFIED] [README](https://github.com/sundae-bar/bittensor-subnet)

**Weight copying**
- Opentensor's own working papers (2024) treat validator weight copying as a free-rider equilibrium. [CLAIMED] [BT_Weight_Copier-29May2024.pdf](https://docs.learnbittensor.org/papers/BT_Weight_Copier-29May2024.pdf)
- Commit-reveal is now default-on for new subnets, but it works only if weights change within the reveal window (older docs). [VERIFIED] [commit-reveal hyperparameter](https://www.bittensor.com/docs/hyperparameters/commit-reveal-weights-enabled); [CLAIMED] caveat at [docs.learnbittensor.org/concepts/commit-reveal](https://docs.learnbittensor.org/concepts/commit-reveal)
- Taostats calls weight copying a controversial topic. [CLAIMED] [docs2.taostats.io/concepts/weight-copying](https://docs2.taostats.io/concepts/weight-copying/)

**Low real usage and emission farming**
- External revenue covers only 9-23% of more than $300M per year of emissions (2026-11-04). [VERIFIED, article] [Crypto Briefing](https://cryptobriefing.com/bittensor-revenue-run-rate-70m/)
- As of 2026-04-16, 67 of 128 subnets burned 99%+ of incentives. Only 9 subnets have more than 1,000 traders, and over a third have volume driven largely by their top 20 holders. [VERIFIED] [FalconX](https://www.falconx.io/newsroom/state-of-bittensor-subnet-adoption-trends-network-mechanics-and-covenants-departure)
- Registration slots have been taken at the first allowed block since 2026-11-09, and the lock rises 1.25x per slot. This is consistent with a queue of registrants competing for emission. [VERIFIED-LOCAL; the queue reading is INFERENCE] `notes/B_landscape.md` §2.1

**Token-price dependence**
- Subnet emission share = EMA alpha price, gated at the 32nd share; pruning removes the lowest-EMA-price subnet. [VERIFIED] [docs/concepts/emissions](https://bittensor.com/docs/concepts/emissions); [VERIFIED-LOCAL] `notes/B_landscape.md` §2.2
- Chutes' alpha was about 78% below its April 2025 all-time high in May 2026. [VERIFIED] [FalconX](https://www.falconx.io/newsroom/state-of-bittensor-subnet-adoption-trends-network-mechanics-and-covenants-departure)
- Subnet token halvings start for the oldest subnets "as early as 2027". [VERIFIED] same source

**Miner-side gaming (first-hand)**
- Copy farms, leaks, noise lotteries, rule churn (SN67: 12 mechanism changes in 8 weeks) and capture. [VERIFIED-LOCAL] `notes/F_competition_map_20261201.md` Part 3

### Inferences
- **The governance risk is concrete for a scanner subnet.** The root multisig can switch off emission and the triumvirate controls upgrades. Covenant shows a flagship team can lose emissions or leave, and the subnet's token holders take the loss.
- **The chapter should name this risk** and the mitigations: a published evaluator, independently re-runnable results, and no dependence on one validator.
- **The "rewards follow stake, not performance" finding mainly concerns validator dividends and older multi-validator subjective subnets.** For a deterministic, owner-run benchmark, miner incentive follows the owner validator's scores. The risk shifts from "stake decides" to "the owner decides". Publishing scores and items is the counter.
- **Emission farming is a real pressure on design.** Miners optimise for the scorer, not the goal. Every documented failure in Part 3 is a scorer weakness that miners found faster than operators.

### Gaps
- No Messari, Delphi, Galaxy or Coinbase research report was read in this session. The criticisms above rest on an academic paper, a FalconX market note, a Yellow.com piece and news coverage.
- No current (post-dTAO) quantitative measure of validator stake concentration (e.g. top-10 share of root stake) was found.
- The status of on-chain governance replacing the triumvirate (FalconX: targeted "by the end of 2026") was not checked as of 2026-12-01.

## 5. Alternatives: Kaggle, bug bounties, audit contests, academic leaderboards, vendor in-house teams. How each is funded, how it stays honest, and what it lacks or does better

### Takeaway
Every alternative is funded by a sponsor per event or per finding, and that is both its strength and its limit.
- **Kaggle-style contests and DARPA AIxCC:** a sponsor pays a fixed prize once, gets a license or open-source release, and the contest ends.
- **Bug bounties:** about $89M per year at HackerOne alone. They pay per real vulnerability on the customer's own assets, not for a reusable scanner.
- **Audit contests:** sponsors fund each codebase's pool, and the model proved fragile: Code4rena shut down in May 2026.
- **Academic leaderboards:** cheap and credible, but static sets get contaminated. OpenAI stopped reporting SWE-bench Verified in Feb 2026, and fresh-task variants (SWE-rebench, K Prize) need a funder to keep refreshing.
- **Vendor in-house scanners:** free loss-leaders without independent comparison.

**What a permanent, emission-funded, deterministic competition uniquely adds** is continuity with no per-round sponsor, plus a standing incentive to beat the incumbent on fresh items.

**What the alternatives do better:** real targets and real money (bounties), human-expert judgment and accountability (audit contests), stable dollar prizes with legal licensing of the winning code (Kaggle), and institutional credibility (academic and DARPA).

### Cited Findings
**Kaggle-style competitions**
- **Funding and licensing:** the host pays the prize in return for a "worldwide, perpetual, irrevocable and royalty-free license" to the winning entry, "non-exclusive unless otherwise specified". Some contests require open-source release, e.g. ARC Prize 2024 under MIT-0, and DrivenData requires MIT. [CLAIMED] [Wikipedia mirror](https://EN.wikipedia.com/wiki/Kaggle), [example Kaggle rules](https://kaggle.com/c/bnp-paribas-cardif-claims-management/rules)
- **Honesty mechanisms:**
  - The test set is split into a public leaderboard part and a private part used for final scores.
  - Competitors pick a small number of final submissions.
  - Kaggle staff verify rule compliance before the private board becomes official, and disqualifications can reshuffle it.
  - [CLAIMED] same sources
- **Known failure (PetFinder.my, 2019, disclosed Jan 2020):**
  - Winning team "Bestpetting" scraped answers for the hidden test set and encoded them as fake IDs.
  - It was found only months later, when the 6th-place finisher helped integrate solutions. The $10k prize was returned, and the lead was banned permanently.
  - [CLAIMED] [The Register](https://www.theregister.com/2020/01/21/ai_kaggle_cheat/), [Vice](https://www.vice.com/en/article/kaggle-data-science-community-rocked-by-pet-adoption-contest-cheating-scandal)
- **Konwinski (K) Prize, a contamination-free SWE-bench variant:**
  - $1M for the first team to reach 90%+.
  - Round 1 closed 2025-03-12 with 616 teams. The test set was collected from GitHub issues created after the submission freeze.
  - The winner (Eduardo Rocha de Andrade, $50k, announced around 2025-07-23) scored 7.5%, far below contaminated SWE-bench scores.
  - [CLAIMED] [Konwinski blog](https://andykonwinski.com/2025/03/12/kprize-next-steps.html), [TechCrunch](https://techcrunch.com/2025/07/23/a-new-ai-coding-challenge-just-published-its-first-results-and-they-arent-pretty)

**DARPA AI Cyber Challenge (AIxCC; government-funded, one-off, security-specific)**
- Final at DEF CON 33, August 2025: Team Atlanta won $4M, Trail of Bits $3M and Theori $1.5M.
- Teams found 86% of synthetic vulnerabilities, up from 37% at the semifinals.
- DARPA and ARPA-H gave each team an extra $200k to integrate their cyber reasoning systems into critical software, and the systems were slated for open-source release.
- [CLAIMED] [DARPA](https://darpa.mil/news/2025/aixcc-results), [Trail of Bits](https://blog.trailofbits.com/2025/08/09/trail-of-bits-buttercup-wins-2nd-place-in-aixcc-challenge/)
- Team Atlanta then disbanded, and several members, including lead Taesoo Kim, joined Microsoft Security. [CLAIMED] [Georgia Tech](https://www.cc.gatech.edu/news/where-are-they-now-team-atlanta-takes-ai-cybersecurity-beyond-competition)

**Bug bounties**
- **HackerOne 10th edition (2026):**
  - "$89.1M" in bounty payouts, July 2025 to June 2026, and 92,194 valid vulnerability reports.
  - "Valid AI vulnerability reports grew 222% in two years."
  - [VERIFIED] [hackerone.com/report](https://www.hackerone.com/report)
- **HackerOne 9th edition (Jul 2024 to Jun 2025):**
  - $81M, up 13%.
  - The top 100 programs paid $51M, and the top 10 paid $21.6M.
  - Average bounty $1,090. More than $2.1M went to AI-related vulnerabilities, up 339%.
  - [CLAIMED] [HackerOne press release](https://www.hackerone.com/press-release/hackerone-report-finds-210-spike-ai-vulnerability-reports-amid-rise-ai-autonomy)
- **Funding model:** the customer organisation pays per valid finding on its own assets, and the platform triages. [INFERENCE from the above plus general knowledge; not separately sourced]

**Smart-contract audit contests**
- **Code4rena:**
  - Sponsors create the prize pools. [CLAIMED] [Code4rena docs](https://docs.code4rena.com/llms-full.txt)
  - A Zellic post describes a 96% conditional pool, refunded if no High or Medium findings. [CLAIMED] [Zellic](https://www.zellic.io/blog/code4rena-free-contests)
  - Zellic acquired Code4rena in Aug 2024. [CLAIMED] [The Block](https://www.theblock.co/post/312583/zellic-code4rena)
  - Code4rena announced its wind-down on 2026-05-13. Open contests were to be completed, and Immunefi absorbs its bounty customers and researchers. [CLAIMED] [The Block](https://www.theblock.co/news/regulation/2026-05-13-immufefi-absorb-code4rena-bug-bounty-customers-shutdown-decision-401179), [Crypto Times](https://www.cryptotimes.io/2026/05/13/code4rena-announces-wind-down-after-securing-billions-in-defi/)
- **Sherlock:**
  - "researchers compete to find valid vulnerabilities in a team's codebase for a prize pool"
  - a Lead Senior Watson reviews the whole codebase
  - "duplicates are cleared and severities are corrected before results reach your team"
  - an "11,000+ researcher network", with contests drawing "hundreds of independent researchers depending on the prize structure"
  - [VERIFIED] [sherlock.xyz/solutions/audit-contests](https://sherlock.xyz/solutions/audit-contests)
- **Cantina** pitches "hybrid audits": Spearbit researchers plus AI review. [CLAIMED, weak source] [shattered.io](https://shattered.io/fr/immunefi-vs-sherlock-vs-cantina-2026/)

**Academic and lab benchmark leaderboards**
- OpenAI said on 2026-02-23 that it no longer reports SWE-bench Verified. Problems come from open-source repos used in training, so gains track exposure rather than skill. It recommends SWE-bench Pro. [CLAIMED] [OpenAI](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)
- Epoch AI rated SWE-bench Verified "Flawed" (2026-09-03). [CLAIMED] [Epoch AI](https://epoch.ai/benchmarks/swe-bench-verified/review)
- "The SWE-Bench Illusion" reports memorisation effects. [CLAIMED] [arXiv 2506.12286](https://arxiv.org/html/2506.12286v4)
- **Fresh-task alternatives:**
  - SWE-rebench (Nebius; NeurIPS 2025 Datasets & Benchmarks) mines fresh GitHub tasks and refreshes its leaderboard regularly, scoring about 30 models on the previous month's problems. [CLAIMED] [arXiv 2505.20411](https://arxiv.org/abs/2505.20411), [Nebius blog](https://nebius.com/blog/posts/introducing-swe-rebench)
  - SWE-bench-Live and LiveCodeBench also release new problems over time. [CLAIMED] [arXiv 2505.23419](https://arxiv.org/html/2505.23419v1)

**Vendor in-house teams and registry scanners (skill-security specific)**

From the sibling research folder; sources are listed there.
- Every large vendor ships a skill scanner and nearly all are free: Cisco skill-scanner (Apache-2.0), Snyk agent-scan (Apache-2.0, needs a Snyk token), and others. Scanning is bundled or a loss-leader. [VERIFIED per sibling] `research_notes/에이전트 스킬 보안 문헌과 시장/vendors_buyers_pain.md`
- ClawHub's pre-publication verdict comes from ClawScan (an LLM), with SkillSpector and Tencent A.I.G as supporting evidence. VirusTotal was retired in v0.26.0 (2026-11-12), and no execution sandbox was found. [VERIFIED per corrections log] `notes/N_corrections_20261201.md` items 1 and 6; [docs.openclaw.ai/clawhub/security-audits](https://docs.openclaw.ai/clawhub/security-audits), [clawhub v0.26.0](https://github.com/openclaw/clawhub/releases/tag/v0.26.0)
- Existing comparison efforts use frozen or pinned corpora: skillscan.sh, Tencent SkillTrustBench, Spellwarden. None found is hidden, continuously refreshed and run by a third party. [CLAIMED, Codex, not re-checked] `notes/N_corrections_20261201.md` item 20
- Repeat-run variability: verdicts changed on 57.4% (SkillSpector) and 64.3% (A.I.G) of a wild malicious set across 3 runs. [CLAIMED, summary only] arXiv 2611.30913, per `notes/N_corrections_20261201.md` item 9

### Inferences
**What each alternative lacks that an emission-funded, deterministic competition provides:**

| Alternative | Lacks |
|---|---|
| Kaggle / K Prize / AIxCC | Continuity. Each ends, and teams disband (AIxCC). A sponsor must fund every round; K Prize's fresh-after-freeze design is exactly what is hard to repeat without a standing budget. |
| Bug bounties | A reusable artifact or a benchmark. They pay for findings on specific assets, not for a scanner that generalises, and duplicates earn nothing. |
| Audit contests | Durability. Each codebase is a one-off sponsor purchase, and the leading venue closed in 2026. The output is findings, not tools. |
| Academic leaderboards | Item refresh and stakes. Static sets contaminate, and refresh depends on a funder (Nebius for SWE-rebench). |
| Vendor scanners | An independent, adversarial comparison on hidden items. |

**What the alternatives do better:**
- **Stable dollar prizes and legal clarity.** Kaggle hosts get a license to the winning code. A Bittensor subnet would have to impose licensing (e.g. mandatory open-source release, as Pocket does) itself.
- **Real ground truth.** Bounties and audits are paid on confirmed findings in real code.
- **Accountable human judgment and reputations.** Sherlock's Lead Senior Watson and severity correction are examples.
- **No token-price or governance risk.**
- **Institutional credibility.** DARPA and NeurIPS benchmarks carry weight with enterprise buyers that a crypto subnet does not.

**Positioning for the chapter.** Bittensor is the only option that combines four things: no per-round sponsor, rounds that never stop, permissionless global entry, and a built-in payment and commitment rail.

**What it should borrow:**
- Kaggle's private-split and final-submission discipline
- K Prize's collect-after-freeze item sourcing
- bug bounties' confirmed-label ground truth
- Sherlock-style dedup and severity correction, done deterministically

**What it must accept:** price-dependent pay and governance risk (Q1, Q4).

### Gaps
- Kaggle's own official pages on host fees and prize funding were not read; facts are from rules pages and secondary summaries.
- No current figures were found for Bugcrowd, Immunefi annual payouts, or Sherlock/Cantina total paid.
- The license terms of the open-sourced AIxCC systems were not checked.
- No data on vendor in-house security research team budgets was found in this session; the sibling notes give no price for Cisco AI Defense, Koi/AES or Snyk Evo skill scanning.
- No source compares the cost per unit of improvement across these models (e.g. dollars per point of detection gain). Any such comparison would be inference.
