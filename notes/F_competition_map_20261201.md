# F. Competition map of all Bittensor subnets (2026-12-01)

Facts only. No recommendations.

## Inputs and tags

- **Chain:** notes/chain_snapshot_20261201.json, block 9,625,102. This includes SubnetIdentitiesV3, which supplies the names, repos and URLs. It is cross-read with notes/chain_identities_20261123.json.
- **TAO/day** = (SubnetTaoInEmission + SubnetExcessTao) / 1e9 x 7200. This is a single-block figure times 7200, not a 24h average.
- **MinerBurned** = bits / 2^32. It is the fraction of miner emission routed to burn: 1.00 means miners are paid nothing now.
- **Rank** runs over netuids 1-131 by TAO/day, from 1 (highest) to 131.
- **Local notes:** memory indexes (/home/dev/.claude/projects/-home-dev/memory/sn*-index.md and the -home-dev-work/memory store) plus the workspace analyses named per row. Local notes are dated, and many workspaces were deleted, so a date older than about 4 weeks is marked STALE.
- **Web:** GitHub READMEs and docs, fetched via WebFetch on raw.githubusercontent.com (`gh` is not installed on this box), plus WebSearch for subnets with no identity. A few repos were git-cloned read-only into the scratchpad.

**Tags:**

| Tag | Meaning |
|---|---|
| VERIFIED | Chain data, code we read, or our own platform observation (local notes). |
| CLAIMED | Operator README, docs or site, or a third-party aggregator. Not checked against code or chain. |
| INFERENCE | My or a worker's reading. Not stated by any source. |
| UNKNOWN | Not found. |

In Part 1, the `basis` column reads "V notes MM-DD" for local notes with VERIFIED parts (on that date) and "C" for web-only (CLAIMED). Classes are mine, so they are INFERENCE built on those facts.

**Class legend:**

| Class | Meaning |
|---|---|
| agent-competition | Miners submit agent code or an agent artifact (harness, skill bundle, policy), and the operator or validators run it on tasks. "Miner-hosted" means the miner runs the agent and only outputs are scored. |
| model-training-competition | Miners submit weights, or a training recipe or method that the operator trains. |
| solution-or-optimization | Miners submit a solution, config, patch, kernel or engine image scored on a fixed objective. |
| inference-or-compute service | Miners supply capacity and are paid for serving. |
| data | Miners supply data or labels as piecework. |
| prediction | Miners supply forecasts or trades scored against the future. |
| other | Anything else: marketplaces, stake schemes, marketing, for sale. |

---

## Part 1. Every netuid: class, TAO/day, rank, MinerBurned

| netuid | name | class | one line | TAO/day | rank | MinerBurned | basis |
|---|---|---|---|---|---|---|---|
| 1 | Apex | solution-or-optimization | Kaggle-style multi-competition platform (Macrocosmos); WTA per competition, >1% dethrone | 3.8 | 58 | 0.41 | V notes 11-09 |
| 2 | DaniLabs | inference-or-compute service | LLM token serving behind DaniLabs gateway | 0.0 | 96 | 0.82 | C |
| 3 | Teutonic | model-training-competition | KOTH pretraining of a 110B/A7B MoE; full checkpoint vs king on public corpus | 80.5 | 12 | 0.00 | V notes 09-21 (stale) |
| 4 | Targon | inference-or-compute service | TEE confidential compute / inference (TVM) | 245.8 | 3 | 0.00 | C |
| 5 | Hone | solution-or-optimization | miner-hosted solver agents answer hidden real SWE tasks (patch / terminal script); output = RLVR data | 53.8 | 20 | 0.00 | V notes 11-24 |
| 6 | Numinous | prediction | timelock-sealed news-event predictions judged by closed backend (agent upload removed in v4.0) | 0.6 | 77 | 0.00 | V notes 11-24 |
| 7 | Tensorader | prediction | simulated BTC/XAU trading signals | 22.9 | 38 | 0.00 | C |
| 8 | Vanta | prediction | prop-firm trading signals (LONG/SHORT/FLAT) | 180.6 | 5 | 0.00 | C |
| 9 | iota | model-training-competition | distributed pipeline-parallel LLM pretraining (miners host layers) | 113.8 | 8 | 0.00 | C |
| 10 | Pareton | solution-or-optimization | vLLM/SGLang patch speed-up campaigns; now 100% burn | 0.0 | 103 | 1.00 | V notes 09-17 (stale) |
| 11 | TrajectoryRL | inference-or-compute service | TDX sandbox capacity (was a policy-pack agent competition in Season 2) | 28.5 | 33 | 0.00 | C |
| 12 | Compute Horde | inference-or-compute service | GPU jobs for validators | 0.0 | 104 | 0.99 | C |
| 13 | Data Universe | data | social-media scraping | 0.1 | 87 | 0.71 | C |
| 14 | Cacheon | solution-or-optimization | SGLang engine/kernel contributions scored on end-to-end speed-up | 34.8 | 27 | 0.00 | C |
| 15 | ORO | agent-competition | shopping/commerce agent (one .py), hidden per-race worlds | 68.4 | 15 | 0.00 | V notes 11-29 |
| 16 | (none) | UNKNOWN | no identity; web names conflict | 0.1 | 89 | 0.00 | - |
| 17 | 404—GEN | model-training-competition | 3D generation pipeline (Three.js code per prompt), VLM-judged duels vs leader | 18.4 | 41 | 0.00 | V notes 09-07 (stale) |
| 18 | Zeus | prediction | weather forecasts scored vs ERA5 | 2.4 | 62 | 0.00 | C |
| 19 | blockmachine | inference-or-compute service | RPC / archive nodes | 29.9 | 32 | 0.00 | C |
| 20 | Witness | model-training-competition | video-understanding weights KOTH (was template-able JSON service) | 0.4 | 80 | 0.00 | V notes 10-01 (stale) |
| 21 | AdTAO | model-training-competition | forecasting model container predicting real Google Ads outcomes (prediction via submitted model) | 1.9 | 65 | 0.00 | C |
| 22 | Desearch | data | crawl + embed for a search index | 0.6 | 78 | 0.30 | C |
| 23 | Trishool | solution-or-optimization | jailbreak prompt templates judged by an LLM; 100% burn | 0.0 | 105 | 1.00 | C |
| 24 | ms.computer | inference-or-compute service | hosting / sandboxes on VMs (we mine) | 50.9 | 23 | 0.00 | V notes 12-01 |
| 25 | UR | inference-or-compute service | VPN supply | 7.5 | 52 | 0.00 | C |
| 26 | Pocket | agent-competition | personal-agent harness ('Engine') with its own computer; seed-fresh fact tasks; WTA | 53.1 | 21 | 0.00 | C |
| 27 | Komms | inference-or-compute service | messaging relay/index on Kaspa; 100% burn | 0.0 | 106 | 1.00 | C |
| 28 | SayGM | inference-or-compute service | LLM API resale, miners' own provider keys in TDX | 104.2 | 9 | 0.00 | V notes 12-01 |
| 29 | hoτfloaτ | solution-or-optimization | inference-server image speed race (README is a Cacheon fork; live status UNKNOWN) | 0.8 | 74 | 0.00 | C |
| 30 | Endure Network | prediction | subnet-risk forecasts; 98% burn | 0.0 | 107 | 0.98 | C |
| 31 | rec4ll | inference-or-compute service | RAG / vector / rerank API | 11.1 | 46 | 0.00 | C |
| 32 | ItsAI | inference-or-compute service | AI-text detection service + 20% humanizer-model KOTH | 1.2 | 68 | 0.00 | C |
| 33 | ReadyAI | data | tagging / NER against GPT ground truth | 0.8 | 75 | 0.25 | V notes 09-25 (stale) |
| 34 | Yugos | model-training-competition | small LLM router KOTH (route per turn; net value vs king) | 51.9 | 22 | 0.00 | V notes 11-25 |
| 35 | TTedu | other | human tutor agencies paid by YouTube watch minutes | 21.3 | 39 | 0.70 | C |
| 36 | Weir | inference-or-compute service | GPU rental | 28.4 | 34 | 0.00 | C |
| 37 | Aurelius | model-training-competition | sparse autoencoders on OLMo-2-7B; throne-only; 85% burn | 0.0 | 99 | 0.85 | C |
| 38 | ChronoLLM | model-training-competition | chronologically-cutoff LLMs <=2.2B; TEE hidden eval; LLM duels | 7.4 | 53 | 0.00 | C |
| 39 | Kokoah | prediction | live Hyperliquid trading (+10% bonus for TEE agent track) | 34.4 | 28 | 0.00 | C |
| 40 | Ralph | model-training-competition | compress Qwen3-8B into bit tiers; king 80% per tier | 0.2 | 85 | 0.00 | C |
| 41 | Almanac | prediction | Polymarket trading 95% + forecasting-agent upload 5% | 28.1 | 35 | 0.00 | V notes 11-24 |
| 42 | CADmind | agent-competition | miner-HOSTED agent does real paid CAD jobs in operator engine (no code upload); flat pay now | 1.4 | 66 | 0.00 | V notes 11-25 |
| 43 | Graphite | solution-or-optimization | live TSP solving; 79% burn | 0.0 | 90 | 0.79 | C |
| 44 | Score | model-training-competition | CV models (football event spotting, detection); private top-3 + public WTA | 124.0 | 7 | 0.00 | V notes 09-25 (stale) |
| 45 | AlphaRidge.ai | data | news analysis piecework, byte-identical to operator analyzer | 0.0 | 94 | 0.64 | V notes 09-21 (stale) |
| 46 | Instant | inference-or-compute service | fast LLM inference | 1.0 | 72 | 0.00 | C |
| 47 | Optia | UNKNOWN | SEO/AI-visibility SaaS site, no subnet mechanism found; 100% burn | 0.0 | 108 | 1.00 | C |
| 48 | Quantum Compute | inference-or-compute service | quantum circuit execution via providers | 32.9 | 29 | 0.00 | C |
| 49 | Nepher Robotics | model-training-competition | Isaac Lab robot RL policies (checkpoint + task module), tournaments, admin-approved winner | 10.6 | 47 | 0.00 | V notes 09-24 (stale) |
| 50 | Synth | prediction | probabilistic price paths, CRPS | 14.0 | 44 | 0.00 | C |
| 51 | lium.io | inference-or-compute service | GPU rental (rank 1) | 548.6 | 1 | 0.00 | C |
| 52 | Dojo | data | GAN-style generator/discriminator completions; 100% burn | 0.0 | 109 | 1.00 | C |
| 53 | engy | inference-or-compute service | verified inference of pinned open models | 135.4 | 6 | 0.00 | C |
| 54 | Yanez | data | synthetic face/identity data, 20% human-graded | 9.2 | 51 | 0.00 | V notes 09-11 (stale) |
| 55 | NIOME | model-training-competition | fine-tuned DeepVariant weights for SV calling, hidden genomes, KOTH +0.05 | 0.4 | 82 | 0.00 | C (+V intake.py) |
| 56 | Gradients | model-training-competition | training-code tournaments (text FT, image LoRA, quantization); boss defence | 61.5 | 19 | 0.00 | V notes 11-30 |
| 57 | Roa | other | agent job marketplace, pre-launch testnet | 0.0 | 110 | 0.00 | C |
| 58 | Attune | solution-or-optimization | robot bin-picking planner docker image in MuJoCo; one commit per hotkey | 30.9 | 31 | 0.00 | V notes 12-01 |
| 59 | (none) | UNKNOWN | no identity; Babelbit (speech translation) CLAIMED 2025-10 | 7.3 | 54 | 0.00 | - |
| 60 | Bitsec.ai | agent-competition | smart-contract audit agent on 4 public codebases; WTA | 0.1 | 86 | 0.50 | C |
| 61 | RedTeam | solution-or-optimization | security programming challenges (anti-detect JS, human-like bot.py); private scorer + LLM code review | 9.4 | 50 | 0.00 | V notes 11-30 |
| 62 | Ridges | agent-competition | SWE agent returning a diff; reverted upstream fixes | 24.3 | 37 | 0.00 | V notes 09-10 (stale) |
| 63 | Enigma | solution-or-optimization | RSA-factoring / quantum bounties; first solve takes milestone | 4.5 | 56 | 0.00 | V notes 11-20 |
| 64 | Chutes | inference-or-compute service | serverless GPU inference | 280.9 | 2 | 0.00 | C |
| 65 | True Performance Network | model-training-competition | quantized GGUF of a base model; memory vs benchmark floors; 65% burn | 0.0 | 93 | 0.65 | C |
| 66 | conjectures | solution-or-optimization | Lean proofs of open conjectures, bounty per target | 0.6 | 79 | 0.00 | C |
| 67 | Harnyx | agent-competition | deep-research agent; LLM pairwise judge; daily race | 1.2 | 67 | 0.00 | V notes 11-29 |
| 68 | NOVA | solution-or-optimization | drug-discovery molecule sets (and possibly molecule-generating code) | 68.0 | 16 | 0.00 | C (third-party) |
| 69 | Herald | other | PR placements in mainstream outlets; 100% burn | 0.0 | 111 | 1.00 | V notes 09-20 (stale) |
| 70 | Fugal | model-training-competition | cost-aware LLM router heads in TDX; now 100% burn | 0.0 | 112 | 1.00 | V notes 11-19 |
| 71 | Leadpoet | other | miners fund operator sales-agent experiments (Arena retired); 91% burn | 0.0 | 100 | 0.91 | C |
| 72 | StreetVision by NATIX | model-training-competition | roadwork image classifiers on HF; 100% burn | 0.0 | 113 | 1.00 | C |
| 73 | Elenost | UNKNOWN | 'evaluating visual AI'; site unreachable | 0.6 | 76 | 0.00 | - |
| 74 | Gittensor | other | paid merged PRs to whitelisted repos; 100% burn | 0.0 | 114 | 1.00 | C |
| 75 | Hippius | inference-or-compute service | storage + VMs | 80.1 | 13 | 0.00 | C |
| 76 | Ormas | inference-or-compute service | coding outcome marketplace (quote, deliver passing branch); 97% burn | 0.0 | 115 | 0.97 | V notes 09-20 (stale) |
| 77 | Liquidity | other | Uniswap liquidity provision | 9.4 | 49 | 0.00 | C |
| 78 | (none) | UNKNOWN | no identity; 100% burn | 0.0 | 116 | 1.00 | - |
| 79 | MVTRX | prediction | miner-hosted trading agents in a simulated order book | 2.7 | 61 | 0.00 | C |
| 80 | OpenRoboto | model-training-competition | robot VLA checkpoints (sim LIBERO + physical xArm tracks) | 62.5 | 18 | 0.00 | V notes 09-11 (stale) |
| 81 | Reliquary | inference-or-compute service | RL rollout generation, paid per verified token | 0.1 | 88 | 0.77 | C |
| 82 | Noah | other | stake-contribution scheme, no miner software | 0.0 | 117 | 0.98 | C |
| 83 | CliqueAI | solution-or-optimization | max-clique solving per request | 20.1 | 40 | 0.00 | C |
| 84 | (none) | UNKNOWN | no identity; Docs-Insights CLAIMED, discontinued; 100% burn | 0.0 | 118 | 1.00 | - |
| 85 | Vidaio | inference-or-compute service | video upscaling/compression (+ competition pool, contents UNKNOWN) | 4.2 | 57 | 0.00 | C |
| 86 | OnSale | other | listed for sale | 0.0 | 91 | 0.00 | C |
| 87 | Provenonce | other | verified agentic workflows, pre-launch; 100% burn | 0.0 | 119 | 1.00 | C |
| 88 | Investing | prediction | portfolio strategies / MetaTrader trading | 1.0 | 70 | 0.00 | C |
| 89 | InfiniteQuant | prediction | encrypted trade calls; 50% to an undescribed 'agent competition' | 2.2 | 63 | 0.00 | C |
| 90 | KubeTEE | inference-or-compute service | confidential K8s GPU clusters | 36.5 | 26 | 0.32 | V notes 09-17 (stale) |
| 91 | cascade | model-training-competition | synthetic time-series generators train an owner model; king list; 96% burn | 0.0 | 102 | 0.96 | V notes 10-29 (stale) |
| 92 | REAX | model-training-competition | generalist LLM checkpoints <=45B (round 2) + inference-engine track (paused) + pools | 86.8 | 11 | 0.00 | V notes 11-24 |
| 93 | Bitcast | other | creator videos to brand briefs | 63.1 | 17 | 0.02 | C |
| 94 | Cathedral | inference-or-compute service | TEE CPU machines + small sandbox-escape bounty; 90% burn | 0.0 | 98 | 0.90 | C |
| 95 | Actual | UNKNOWN | repo 404; local-inference product site | 0.0 | 120 | 1.00 | - |
| 96 | Verathos | inference-or-compute service | verified inference | 0.0 | 95 | 0.75 | C |
| 97 | Ingot | model-training-competition | FP8 quantization KOTH of Qwen3.8-27B | 11.8 | 45 | 0.50 | V notes 10-20 (stale) |
| 98 | NeverPlayAlone | agent-competition | Minecraft bot agents; WTA, 48 h rounds | 0.2 | 84 | 0.00 | V notes 11-04 (stale) |
| 99 | Axonry | model-training-competition | weight-editing METHOD run by operator's agent on a 0.8B model; WTA | 14.2 | 43 | 0.50 | V notes 11-21 |
| 100 | Cortex | other | multi-challenge research network (bounty + hypertrain); 100% burn; we hold notes on a previous 'Prism' challenge | 0.0 | 121 | 1.00 | C |
| 101 | Tag101 | data | social post tagging | 3.2 | 59 | 0.00 | C |
| 102 | ConnitoAI | model-training-competition | MoE residual experts on Qwen3.6-35B-A3B | 2.0 | 64 | 0.25 | C |
| 103 | Terza Inference | inference-or-compute service | inference marketplace (was Capcomp LoRA-merge recipe competition) | 0.2 | 83 | 0.00 | C |
| 104 | TAOstatus | inference-or-compute service | miners supply LLM API keys to an external arena | 10.5 | 48 | 0.00 | C |
| 105 | Beam | inference-or-compute service | bandwidth / file transfer (we mine) | 5.3 | 55 | 0.00 | V notes 12-01 |
| 106 | Nodexo | inference-or-compute service | GPU rental + ZK GEMM proofs | 0.4 | 81 | 0.00 | C |
| 107 | Minos | solution-or-optimization | genomics variant-calling CONFIG per 72-min round; winner 80% | 95.6 | 10 | 0.00 | V notes 11-26 |
| 108 | ChipForge | solution-or-optimization | chip RTL design quests; +10% record bar; 100% burn now | 0.0 | 122 | 1.00 | V notes 11-26 |
| 109 | (none) | UNKNOWN | no identity; names conflict | 0.0 | 123 | 0.00 | - |
| 110 | Green Compute | inference-or-compute service | green GPU rental / inference | 0.0 | 124 | 0.00 | C |
| 111 | Claims | agent-competition | science claim-evidence extraction pipeline (installable package); weekly | 1.0 | 71 | 0.38 | C |
| 112 | THOR | data | robotics video labelling, prototype (weights not set) | 40.2 | 25 | 0.00 | C |
| 113 | Elo | agent-competition | browser-agent layer speed race on self-hosted task sites; leader takes all | 32.9 | 30 | 0.00 | C |
| 114 | Bitts | agent-competition | context compressor for coding agents (renamed Bitts); 7 WTA contests + human review | 75.8 | 14 | 0.00 | V notes 11-26 |
| 115 | MoirAI | other | AIGC product README only | 0.0 | 125 | 1.00 | C |
| 116 | Carbon | model-training-competition | physics-surrogate RECIPE retrained by validator; KOTH per challenge | 50.7 | 24 | 0.00 | V notes 11-23 |
| 117 | everyframe.studio | inference-or-compute service | video/image generation broker | 17.9 | 42 | 0.00 | C |
| 118 | Ditto | agent-competition | agent memory harness (DittoBench) + generator contest | 1.2 | 69 | 0.00 | V notes 11-06 |
| 119 | CapabilityForge Next | data | training-data patches scored by downstream gain; 100% burn | 0.0 | 126 | 1.00 | C |
| 120 | Affine | model-training-competition | RL batches -> validator-trained GRPO LoRA on a 9B model; confirmed kings | 181.6 | 4 | 0.00 | C |
| 121 | sundae_bar | agent-competition | SKILL.md bundles for enterprise challenges; LLM-judged; 100% burn between challenges | 0.0 | 127 | 1.00 | C |
| 122 | CookingTAO | other | platform adoption rewards, no miner daemon | 1.0 | 73 | 0.10 | C |
| 123 | MANTIS | prediction | encrypted signals scored by marginal salience; 52% burn | 0.0 | 92 | 0.54 | C |
| 124 | Swarm | agent-competition | drone flight policy package run in procedural sim; 14-day KOTH | 27.6 | 36 | 0.00 | C |
| 125 | Refinery | model-training-competition | optimizer / data-refiner code for a fixed pretraining run; 90% burn | 0.0 | 101 | 0.90 | C |
| 126 | Attelier | inference-or-compute service | generative-video reverse auction; 100% burn | 0.0 | 128 | 1.00 | C |
| 127 | Zils | model-training-competition | small decision models on HF (soup pools) + paid training jobs; 84% burn | 0.0 | 97 | 0.84 | C |
| 128 | ByteLeap | inference-or-compute service | compute leasing | 2.8 | 60 | 0.00 | C |
| 129 | Microtensor | model-training-competition | task-specific SLM arenas; no mainnet arena yet (100% burn) | 0.0 | 129 | 1.00 | V notes 11-27 |
| 130 | (none) | UNKNOWN | no identity; 100% burn | 0.0 | 130 | 1.00 | - |
| 131 | Unidroid | model-training-competition | robot brains (VLA / world models) in sim; 0 TAO/day | 0.0 | 131 | 0.00 | C |

Class totals (count, sum of TAO/day): inference-or-compute service 32 (1664.3); model-training-competition 28 (880.6); solution-or-optimization 15 (322.3); agent-competition 13 (287.2); other 13 (94.8); prediction 12 (288.9); data 9 (54.1); UNKNOWN 9 (8.0)

**Notes on Part 1:**

- **Chain vs README conflicts:**
  - 112 THOR: the README says "weights logged, not set" (prototype), yet the chain shows 40.2 TAO/day at MinerBurned 0.
  - 104 TAOstatus: the README says it burns 95% to UID 25, but MinerBurned is 0.000.
  - In both cases the burn may go to an owner UID rather than through MinerBurned storage (INFERENCE). Pay to an owner UID does not show in MinerBurned, as already seen on 54 and 80.
- **TAO/day counts emission to the subnet, not what miners take home.** Several subnets route miner weight to an owner or treasury UID that MinerBurned does not show:
  - 1 (owner uid 248)
  - 54 (UID 59 30.7% + partner UID 14 35%)
  - 63 (99.97% to a treasury hotkey)
  - 66 (100% to treasury UID 121)
  - 20 (owner uid 240 70%, as of 10-01)
  - 92 (owner UID 3 ~0.618, as of 11-09)
  - All VERIFIED from local notes, or CLAIMED for 66.
- **Occupant changes seen against our notes** (a netuid was re-registered by a new team):
  - 34: BitMind GAS -> Yugos
  - 58: Greevils -> Attune
  - 99: ThirtySpokes -> Axonry
  - 103: Capcomp -> Terza
  - 108: Prometheon -> ChipForge
  - 11: TrajectoryRL Season 2 agent contest -> sandbox service
  - 6: Numinous agent upload -> sealed statements
  - 100: our "Prism" notes vs the current identity "Cortex". The link between them is UNKNOWN.

---

## Part 2. Agent-competition and model-training-competition subnets in detail

Format per subnet:

- **Domain**
- **Submitted:** what the miner submits.
- **Tasks / anti-copy:** where the tasks come from, and how copying and overfitting are prevented.
- **Scoring:** deterministic, LLM judge, or benchmark.
- **Payout / defence / round:** winner-take-all or not, how the incumbent is defended, round length.
- **Buyer:** product or paying buyer.
- **TAO/day:** rank and MB (MinerBurned) where useful.

Facts from local notes are VERIFIED at the stated note date unless marked otherwise. Web-sourced facts are CLAIMED.

### 2A. Agent competitions (agent code or artifact uploaded, operator runs it)

**114 Bitts (ex-SOMA)**
- **Domain:** a context compressor for coding agents. VERIFIED, notes 11-26.
- **Submitted:** one Python compressor per hotkey per competition, placed between a fixed agent (Claude Code + Haiku 5.5) and the LLM.
- **Tasks / anti-copy:**
  - Hidden SWE eval tasks, published at eval start. Past hidden tasks and their docker images become public afterwards.
  - A duplicate upload returns 409, which is a free probe.
  - A manual human review (rubric: SOMA/miner/README_prompting.md) issues a permanent per-hotkey ban that 403s every future upload.
- **Scoring:** deterministic token-cost formula, s = clamp(log2(T_B/T_A), ±2) with a resolved-rate gate.
- **Payout / defence / round:** 7 winner-take-all contests (0.25 / 0.15 x3 / 0.10 x3). About 1 week of uploads, then about 1 week of eval. Eval bills the miner's own OpenRouter key.
- **Buyer:** UNKNOWN; token savings are CLAIMED.
- **Sources:** /home/dev/.claude/projects/-home-dev/memory/sn114-index.md, /home/dev/work/sn114-soma/SCORING.md
- **TAO/day:** 75.8 (rank 14).

**15 ORO**
- **Domain:** shopping/commerce agent. VERIFIED, notes 11-29.
- **Submitted:** one Python file `agent_main`, under 1 MB. Tools are renamed every race. Inference goes only through an OpenRouter allowlist on a scoped key, capped at $2 (qualifying) or $5 (race).
- **Tasks / anti-copy:**
  - Qualifying uses one fixed PUBLIC world of 30 tasks. Each race uses a HIDDEN world of 90 tasks with renamed catalog and brands, plus a simulated shopper.
  - Static-analysis bans: task ids, suite text, lookup tables, grader reimplementation, obfuscation.
  - Structural similarity across hotkeys, with code and prompts checked separately. A fork must add "substantial new functionality" and its base must already be released.
- **Scoring:** pass/fail per task. An operator "reader" (LLM-backed, with an LLM fallback judge) checks the result, so scoring is mixed deterministic + LLM. The score is the mean of 2 validator runs.
- **Payout / defence / round:**
  - Top agent about 93%; the latest race's survivors share about 7%.
  - Challenge margin 0.011, with a 3.5-day half-life.
  - The top slot needs an admin-designated hotkey.
  - Daily race, 18h cooldown per hotkey, bottom 65% eliminated each race.
- **Buyer:** UNKNOWN.
- **Sources:** /home/dev/oro/research/r1119/rules/ORO_RACE_RULES.md
- **TAO/day:** 68.4 (rank 15).

**26 Pocket**
- **Domain:** personal-agent harness ("Engine") with its own cloud computer. CLAIMED.
- **Submitted:** harness source, pushed to a private HF repo with its hash committed on chain. It must be made public within 300 blocks after cutoff.
- **Tasks / anti-copy:**
  - Tasks come from seed sha256(roundId + cutoff block hash), so they are unknown before cutoff. 28 fact tasks per round over 6 tiers.
  - "Evidence checks" confirm the tools were actually called.
  - No copy detector is described.
- **Scoring:** deterministic, mean pass rate across models.
- **Payout / defence / round:** winner-take-all; the champion takes all miner emission. "Challengers need no minimum margin"; ties go to the earlier commitment. Round = 100,800 blocks (about 2 weeks).
- **Buyer:** the Pocket desktop app; paying buyers UNKNOWN.
- **TAO/day:** 53.1 (rank 21).

**113 Elo**
- **Domain:** browser-agent layer for the Elo browser, as a speed race. CLAIMED.
- **Submitted:** an archive overlaying the open MIT agent layer `package/elo-browser`. The browser engine itself is closed.
- **Tasks / anti-copy:**
  - 60 tasks per round (12 families x 5) on self-hosted sites (checkout, forms, flights), generated from the round seed. Pass/fail is read from server state.
  - No similarity check: the first publisher counts, and republishing someone else's work is "cheating".
- **Scoring:** deterministic qualify-then-speed. Median of 5 paired ratios vs a baseline.
- **Payout / defence / round:** the leader takes the whole miner share; an overtaken leader decays 15% to 0 over 7 days. A challenger must be faster by max(2.5%, 3x measurement error) plus a significance test. Round = 86,400 blocks (about 12 days).
- **Buyer:** UNKNOWN.
- **TAO/day:** 32.9 (rank 30).

**124 Swarm**
- **Domain:** autonomous drone flight policy (Sentinel patrol / intruder detection; Test Field v2). CLAIMED.
- **Submitted:** a policy package (submission.zip) run in a procedural simulator.
- **Tasks / anti-copy:**
  - Fresh seeded worlds each 14-day epoch (2,000 Sentinel, 1,000 Test Field), secret until the epoch closes.
  - "One shot per drone per mission"; the slot locks once scored.
  - Anti-copy beyond that: UNKNOWN.
- **Scoring:** deterministic sim. Detection 70%, coverage 20%, flight 10%. A missed intruder or false alarm zeroes the 5 best worlds.
- **Payout / defence / round:** king-of-the-hill. The last 10 champions (Sentinel) or last 3 (Test Field) are paid by how much they raised the bar. 14-day epochs.
- **Buyer:** none named; there is a sim-to-real drone.
- **TAO/day:** 27.6 (rank 36).

**62 Ridges**
- **Domain:** SWE agent. VERIFIED, but notes are 09-10 and STALE.
- **Submitted:** agent.py returning a unified diff, at most 2 MB. Egress is closed, and inference goes through an operator proxy that the miner pays for.
- **Tasks / anti-copy:**
  - Tasks are real upstream fixes rolled back ("infinite-swe"). The source changed 3 times, and the task type changes per set.
  - Screening sets, then a validator set of about 50 problems.
  - An LLM "hardcoding judge" rejects 31.8% of uploads.
- **Scoring:** deterministic tests, counting only problems solved by EVERY validator.
- **Payout / defence / round:**
  - A decaying royalty, not winner-take-all: qualify vs the leader by +3%, or equal score at -6% cost. 14-day half-life.
  - The first approved agent of a set is worth about 100x a later one.
  - 1 upload per (hotkey, set) per 24h, with $5 of alpha x1.1 burned per upload.
- **Buyer:** UNKNOWN.
- **Sources:** /home/dev/.claude/projects/-home-dev/memory/sn62-index.md
- **TAO/day:** 24.3 (rank 37).

**67 Harnyx**
- **Domain:** deep-research agent. VERIFIED, notes 11-29.
- **Submitted:** one Python script under an import/call policy. Validators run it, and every LLM and search call bills the MINER's stored keys ($0.50 per task budget).
- **Tasks / anti-copy:**
  - Hidden generated tasks from 2 benchmark suites (DSQA form x DR9K-L1 domain); task text never repeats.
  - A global permanent content-hash 409.
  - An LLM novelty verdict against a written 3-dimension rubric; "duplicate" removes the entry.
- **Scoring:** LLM pairwise judge vs a cited reference (Gemma / Qwen slots, sampled), median over validators. Overall = 0.30 F1 + 0.70 deep-judge.
- **Payout / defence / round:**
  - Daily race. Qualifying runs 3 doors vs each title incumbent: score +0.10, cost <=0.90x, runtime <=0.90x.
  - Champion share 50% -> 25% -> 12.5% per retention. Participants are paid stage x novelty.
- **Buyer:** UNKNOWN.
- **Sources:** /home/dev/.claude/projects/-home-dev/memory/sn67-index.md and the sn67-* files named in Part 3.
- **TAO/day:** 1.2 (rank 67).

**118 Ditto**
- **Domain:** agent memory harness (DittoBench), plus a generator contest. VERIFIED, notes 11-06; bench versions move every few days, so likely STALE.
- **Submitted:** a Docker build context serving /health, /seed and /run. The model is fixed (gpt-oss-20b) and the platform pays inference.
- **Tasks / anti-copy:**
  - A synthetic bench: 100 tool-call + 250 memory-recall cases, with frequent version resets.
  - MinHash shingle copy hold at Jaccard >=0.75 or containment >=0.95.
  - An LLM source review (policy v13) bans answer synthesis, retry loops, benchmark tables and seed sensing.
- **Scoring:** benchmark composite quality x tool_efficiency x sanity multiplier.
- **Payout / defence / round:**
  - Ranks 1-5 get 50/20/13/10/7% of the KOTH share (56% of the miner pool).
  - Band = max(0.007, 1.64 x paired SE).
  - Rolling queue, 0.05 TAO upload fee.
- **Buyer:** UNKNOWN ("open-source Claude Cowork" is CLAIMED).
- **Sources:** /home/dev/ditto/ANALYSIS_KO.md
- **TAO/day:** 1.2 (rank 69).

**111 Claims (DeSciClaims)**
- **Domain:** extract scientific claims and evidence from papers into a claim-evidence graph. CLAIMED.
- **Submitted:** an installable Python pipeline (wheel or source) that the operator runs.
- **Tasks / anti-copy:** papers are chosen at random and released after intake locks. Packages are private and SHA-256-bound to the hotkey, with an on-chain commitment.
- **Scoring:** "Silver judges and tiebreak". Whether that is an LLM or gold labels is UNKNOWN.
- **Payout / defence / round:** weekly (Monday 12:00 UTC deadlines); split UNKNOWN. Intake opened 2026-11-09.
- **Buyer:** none named.
- **TAO/day:** 1.0 (rank 71), MB 0.38.

**98 NeverPlayAlone**
- **Domain:** Minecraft (Mineflayer) bot agents, with missions that switch (crafting -> combat -> husbandry). VERIFIED, notes to 11-04; STALE.
- **Submitted:** a JS agent archive, optionally private.
- **Tasks / anti-copy:**
  - Synthetic worlds: 5 tasks per round seeded from the block hash.
  - Submission-time "Cheating detected" bans are permanent.
  - Rival archives are public for 5 rounds.
- **Scoring:** deterministic in-game score, but runs are highly nondeterministic.
- **Payout / defence / round:** winner-take-all, 100% to one UID; champion defences are free. 48h rounds that overlap. 3 submissions per hotkey for life.
- **Buyer:** UNKNOWN.
- **Sources:** /home/dev/.claude/projects/-home-dev/memory/sn98-index.md
- **TAO/day:** 0.2 (rank 84).

**60 Bitsec**
- **Domain:** Solidity audit agent. CLAIMED.
- **Submitted:** miner/agent.py `agent_main()` returning vulnerabilities, plus an execution API key.
- **Tasks / anti-copy:**
  - SCA-Bench: 4 real human-audited codebases, and "the evaluation set is known" (public).
  - Token and AST fingerprinting, "hard-steering" detection, manual review of top agents, and an LLM screener.
- **Scoring:** vs human ground truth, 3 runs each, pass if all findings are right in >=2 of 3. The matching may be LLM-assisted (INFERENCE).
- **Payout / defence / round:** winner-take-all; margin and round UNKNOWN.
- **Buyer:** SaaS and bug-bounty plans (CLAIMED).
- **TAO/day:** 0.1 (rank 86), MB 0.50.

**121 sundae_bar**
- **Domain:** enterprise agent skills. CLAIMED.
- **Submitted:** SKILL.md (at most 10 KB) plus reference files, with a 0.05 TAO fee.
- **Tasks / anti-copy:** one Challenge at a time, built from customer demand: a public brief plus an eval suite. Whether the scenarios are hidden is UNKNOWN. Unpublished pre-gates exist, and a novelty check counts 10%.
- **Scoring:** skill_use 30% + scenario 30% + LLM rubric judge 30% + novelty 10%. An 80% bar, then human review.
- **Payout / defence / round:** #1 gets 50% of weight and UID 0 the rest. The margin is 0.01. Between Challenges, 100% burns, which is the current state.
- **Buyer:** the sundae_bar enterprise platform, "pre-revenue".
- **TAO/day:** 0.0 (rank 127), MB 1.00.

### 2B. Agent work that is miner-hosted, partial, or no longer live

- **5 Hone** (53.8 TAO/day, rank 20). VERIFIED, notes 11-24.
  - Miners host solver agents that answer HIDDEN real SWE tasks (repo patch or terminal script). Each task is used once and checked against hidden gold digests, so scoring is deterministic.
  - No similarity gate.
  - Pay is by rank, 0.995^r; not winner-take-all.
  - The output is sold as RLVR data; the buyer is UNKNOWN.
  - Source: /home/dev/hone/ANALYSIS_KO.md
- **42 CADmind** (1.4, rank 66). VERIFIED, notes 11-25.
  - The miner's own agent does REAL PAID customer CAD jobs in the operator's closed Watt engine. Scoring is a deterministic gate plus the customer's signal; an LLM judge runs in shadow mode only.
  - Copy strikes exist.
  - Pay is flat "launch-equal" across 5 manually admitted miners, with 46 on the waitlist.
  - The only subnet in this map with verified paying customers for agent output.
  - Source: /home/dev/Cadmind/ANALYSIS_KO.md
- **41 Almanac** (28.1, rank 35). VERIFIED, notes 11-24.
  - Only 5% of weight goes to the forecasting-agent upload: one .py, `predict(ctx)`, sandboxed, calls routed through a proxy and billed to the miner. It runs on real Polymarket politics markets and is scored by Brier skill vs the market.
  - Copy controls: fingerprint 409, plus a cluster rule.
  - The other 95% is market trading.
  - Source: /home/dev/almanac/ANALYSIS_KO.md
- **39 Kokoah** (34.4, rank 28). CLAIMED.
  - The agent track (encrypted entry.py in a GCP Confidential Space TEE, trading live on Hyperliquid) is only a +10% skill-weight bonus.
- **79 MVTRX** (2.7, rank 61). CLAIMED.
  - Miner-hosted trading agents in a validator-run limit-order-book simulation.
- **89 InfiniteQuant** (2.2, rank 63). CLAIMED.
  - 50% of weight goes to an "Agent competition". What that competition is: UNKNOWN.
- **23 Trishool** (0.0, MB 1.00). CLAIMED.
  - Jailbreak prompt templates, scored by an LLM judge (0/1/2) and a duplicate check.
  - Paid nothing now.
- **Previously agent competitions:**
  - **11 TrajectoryRL:** a Season 2 policy pack (SKILL.md + policy) on 20 hidden scenarios. The netuid is now a sandbox service. CLAIMED.
  - **6 Numinous:** forecasting-agent upload until v4.0 (10-21). VERIFIED.
  - **71 Leadpoet:** "Arena" retired. CLAIMED.
  - **57 Roa / 87 Provenonce:** agent job marketplace and verified agent workflows, both pre-launch. CLAIMED.

### 2C. Model-training competitions (weights, recipe, method or training data)

**120 Affine**
- **Domain:** RL post-training. CLAIMED.
- **Submitted:** an RL batch (prompts, rollouts, rewards) plus recipe knobs. The validator trains a GRPO LoRA on MiMo-V2.6-Distill-Qwen-9B; environment `math`.
- **Tasks / anti-copy:**
  - A rotating public pool of 2,000 tasks per round (v1 used a private held-out set).
  - Exact-hash and rollout-overlap dedup, a KL floor and ceiling, a recitation block, and one entry per hotkey per turn.
- **Scoring:** deterministic paired test vs the null head. The z threshold conflicts across sources (1.5 / 0.5 / 1), so the live value is UNKNOWN.
- **Payout / defence / round:** a pending crown is confirmed by a fresh re-test the next round; confirmed kings split equally. Rounds are at most 180 min.
- **Buyer:** UNKNOWN.
- **TAO/day:** 181.6 (rank 4).

**44 Score (TurboVision)**
- **Domain:** computer vision: football event spotting (0.50 of weight), cricket (0.30), and public detection elements. VERIFIED, notes 09-25; STALE.
- **Submitted:** a private GHCR image plus a live endpoint, or an HF repo of at most 30 MB.
- **Tasks / anti-copy:**
  - Real broadcast clips; public elements use SAM3 pseudo-label ground truth.
  - The copy gate is DISABLED on the private lane.
  - A spot-check re-run must match within 0.02.
- **Scoring:** deterministic.
- **Payout / defence / round:** private top-3 at 80/15/5; public elements winner-take-all. No explicit margin. 3-day window.
- **Buyer:** UNKNOWN.
- **Sources:** /home/dev/.claude/projects/-home-dev/memory/sn44-index.md
- **TAO/day:** 124.0 (rank 7).

**9 iota**
- **Domain:** distributed pipeline-parallel LLM pretraining. Miners host layers and process activations. CLAIMED.
- **Scoring:** spot-checks. Formula, winner-take-all and round length are all UNKNOWN.
- **Buyer:** UNKNOWN.
- **TAO/day:** 113.8 (rank 8).

**92 REAX**
- **Domain:** a generalist LLM checkpoint track. CLAIMED (rulebook v2.9); VERIFIED for the engine track, notes 11-24.
- **Submitted:** generalist round 2 takes HF checkpoints up to 45B (Apache-2.0) with a lineage record from Gemma 4 / Qwen 3.8 families.
- **Tasks / anti-copy:**
  - Private items: 0.6 same skills, 0.4 new domains.
  - Undeclared reuse: the first time is not evaluated; the second time suspends the hotkey for 7 days.
- **Scoring:** benchmark.
- **Payout / defence / round:**
  - Crown margin max(0.5, 2x paired SE), confirmed on a second draw.
  - Weekly windows.
  - 30% of miner emission: champion 70 / last dethroned 10 / one before 5 / place 2 10 / place 3 5.
- **Engine-speed track:** paused since 10-30.
- **Buyer:** UNKNOWN.
- **Sources:** /home/dev/reax/STATE.md, /home/dev/reax/ENGINE_ANALYSIS_KO.md
- **TAO/day:** 86.8 (rank 11).

**3 Teutonic**
- **Domain:** king-of-the-hill pretraining (a 110B/A7B MoE as of 09-21). VERIFIED, notes 09-21; STALE. The current identity reads "Coordinated Learning", and whether the mechanism changed is UNKNOWN.
- **Submitted:** a full checkpoint.
- **Tasks / anti-copy:**
  - A PUBLIC eval corpus with no held-out split.
  - A byte-identical copy of the king is terminal; the same safetensors sha is capped at 3 evals.
  - One evaluation per hotkey, ever.
- **Scoring:** deterministic paired CE vs the king, delta 0.0095 nats.
- **Payout / defence / round:** the last 5 kings get 0.20 each.
- **Buyer:** UNKNOWN.
- **Sources:** /home/dev/.claude/projects/-home-dev/memory/sn3-index.md
- **TAO/day:** 80.5 (rank 12).

**80 OpenRoboto**
- **Domain:** robot VLA checkpoints: sim (LIBERO, LingBot) plus physical xArm tracks. VERIFIED, notes 09-11; STALE.
- **Submitted:** full merged checkpoints.
- **Tasks / anti-copy:**
  - Sim tasks come from a public benchmark; the real tracks run on the operator's own robot (hidden).
  - repo_hash plus a weight-similarity "perturbed copy" gate.
- **Scoring:** deterministic benchmark mean.
- **Payout / defence / round:**
  - Sim tracks: beat the champion by 0.01, then top-3 at 70/20/10.
  - Real tracks: 42.5% each, settled once per season; 95% to the champion, vested over 120 days.
  - Fees: 0.1 TAO (sim) or 1.5 TAO (real).
- **Buyer:** UNKNOWN.
- **Sources:** /home/dev/.claude/projects/-home-dev/memory/sn80-index.md
- **TAO/day:** 62.5 (rank 18).

**56 Gradients**
- **Domain:** AutoML training-code tournaments (text fine-tuning, image LoRA, quantization). VERIFIED, notes 11-30.
- **Submitted:** a GitHub repo plus commit of training code, run offline on the operator's H100s.
- **Tasks / anti-copy:**
  - Operator-generated tasks with hidden held-out loss.
  - An identical-source group is out.
  - After R1: an LLM dedup judge against entrants AND the boss, plus a Claude anti-cheat review.
  - One entry per IP, per GitHub account and per coldkey.
- **Scoring:** deterministic loss with paired bootstrap tests.
- **Payout / defence / round:**
  - Weekly tournaments, R1 -> R2 -> R3 -> boss round; the crown needs wins on at least 5 of 7 tasks.
  - Payout 76.2/19.0/4.8%.
  - Entry fee 0.4-0.7 TAO.
- **Buyer:** the gradients SDK exists; paying demand UNKNOWN.
- **Sources:** /home/dev/gradients/ANALYSIS_KO.md
- **TAO/day:** 61.5 (rank 19).

**34 Yugos**
- **Domain:** a small LLM router. VERIFIED, notes 11-25.
- **Submitted:** model.py plus safetensors that route each turn to (provider, model, effort).
- **Tasks / anti-copy:**
  - A hosted pack: 870 public + 1,052 private items, including agentic harness tasks.
  - A server-side compliance review (61 rejections) and a wording gate.
- **Scoring:** deterministic graders, plus an LLM judge for HLE. The metric is net value vs the king, and promotion needs the 30th percentile of a bootstrap above 0.2.
- **Payout / defence / round:** 85/10/5 across 3 champion seats. The miner pays the eval's model spend (median about $60-73).
- **Buyer:** UNKNOWN.
- **Sources:** /home/dev/yugos/ORIENTATION.md
- **TAO/day:** 51.9 (rank 22).

**116 Carbon**
- **Domain:** physics-surrogate RECIPE (a JAX graph of at most 32 KiB) that the validator retrains. VERIFIED, notes 11-23.
- **Tasks / anti-copy:**
  - Hidden test classes, mostly out of the training range.
  - Physics-law, repeat and batch-independence gates.
  - No similarity or LLM gate.
- **Scoring:** deterministic, 0.5 physics + 0.5 design value.
- **Payout / defence / round:** one king per challenge, margin +0.0129. The share halves every 24h after the first day.
- **Buyer:** UNKNOWN.
- **Sources:** /home/dev/carbon/notes/REVIEW_KO.md
- **TAO/day:** 50.7 (rank 24).

**17 404-GEN**
- **Domain:** 3D generation (Three.js code per prompt image). VERIFIED, notes 09-07; STALE.
- **Tasks / anti-copy:**
  - 128 prompts per round, 32 of them carried over.
  - A Docker re-generation audit and a source audit that bans collusion.
  - A 100-alpha conviction lock.
- **Scoring:** VLM judge duels (GLM-4.6V) vs the leader, margin >=0.07.
- **Payout / defence / round:** winner-take-all, with the leader holding indefinitely; 3-day rounds.
- **Buyer:** UNKNOWN.
- **Sources:** /home/dev/.claude/projects/-home-dev/memory/sn17-index.md
- **TAO/day:** 18.4 (rank 41).

**99 Axonry**
- **Domain:** a weight-editing METHOD. VERIFIED, notes 11-21.
- **Submitted:** a METHOD.md plus code, sent as a PR. The operator's Claude agent runs it for 6h on Qwen3.5-0.8B.
- **Tasks / anti-copy:**
  - 5 public benchmarks with fixed seeds.
  - Digest COPY check and a Codex LLM policy review.
  - One entry per hotkey, ever, about $75-148 escrowed.
- **Scoring:** deterministic paired stats. The crown needs all 5 not-worse and at least 2 sure wins (about +3.2-3.8 pp realised).
- **Payout / defence / round:** winner-take-all.
- **Buyer:** UNKNOWN.
- **Sources:** /home/dev/axonry/ANALYSIS_KO.md
- **TAO/day:** 14.2 (rank 43), MB 0.50.

**97 Ingot**
- **Domain:** FP8 quantization of Qwen3.8-27B. VERIFIED, notes 10-20; STALE.
- **Tasks / anti-copy:**
  - Prompts come from the validator's own dataset; per-sample pages are published.
  - One eval per hotkey; LOST and DUPLICATE are terminal.
- **Scoring:** deterministic. Must beat the king on both KL (1.5%) and hidden-state distance (0.84%).
- **Payout / defence / round:** the newest 5 kings get 20% each for 5 days.
- **Buyer:** UNKNOWN.
- **Sources:** /home/dev/.claude/projects/-home-dev/memory/sn97-index.md
- **TAO/day:** 11.8 (rank 45), MB 0.50.

**49 Nepher**
- **Domain:** Isaac Lab robot RL policies (maze navigation, humanoid jump, waypoints). VERIFIED, notes 09-24; STALE.
- **Submitted:** a checkpoint plus the miner's OWN copy of the task module.
- **Tasks / anti-copy:** the private leg runs on env vN+1, but its config was served anonymously.
- **Scoring:** deterministic.
- **Payout / defence / round:** winner-take-all per tournament with MANUAL admin approval of the winner. Phases of about 1 week. Upload fee up to 0.5 TAO.
- **Buyer:** UNKNOWN.
- **Sources:** /home/dev/.claude/projects/-home-dev/memory/sn49-index.md
- **TAO/day:** 10.6 (rank 47).

**38 ChronoLLM (CrunchDAO)**
- **Domain:** time-cutoff LLMs (2.2B or smaller) for backtesting. CLAIMED.
- **Tasks / anti-copy:**
  - Hidden eval inside a TEE, plus a leak gate.
  - SVD-distance dedup and identical-weight rejection.
- **Scoring:** LLM-judged 1v1 duels (GPT-5.4) among the top 30.
- **Payout / defence / round:** the top 10 decay exponentially (about 52/23/12%); not winner-take-all. Weekly.
- **Buyer:** none named.
- **TAO/day:** 7.4 (rank 53).

**102 Connito**
- **Domain:** MoE residual experts beside a frozen Qwen3.6-35B-A3B. CLAIMED.
- **Payout / defence / round:** each round's best becomes the next round's base. The rest is UNKNOWN (docs 404).
- **TAO/day:** 2.0 (rank 64), MB 0.25.

**21 AdTAO**
- **Domain:** a forecasting container that predicts real Google Ads outcomes (P10/P50/P90). CLAIMED.
- **Tasks / anti-copy:** predictions lock before the outcomes exist.
- **Scoring:** deterministic pinball loss and related terms.
- **Payout / defence / round:** a rank curve 50/25/10 then halving, with up to 20 earners. The champion model runs live for customers.
- **TAO/day:** 1.9 (rank 65).

**32 ItsAI**
- **Domain:** a humanizer model (20% of weight) beside a detection service (80%). CLAIMED.
- **Scoring:** the owner's evaluator judges.
- **Payout / defence / round:** king 85/10/5.
- **TAO/day:** 1.2 for the whole subnet (rank 68).

**20 Witness**
- **Domain:** video-understanding weights. VERIFIED, notes 10-01; STALE.
- **Tasks / anti-copy:** clips drawn from a PUBLIC 1,000-video catalogue.
- **Scoring:** an LLM labeler plus an LLM judge.
- **Payout / defence / round:** the king gets 30% and the owner 70%. Bar 0.02. One eval per hotkey.
- **TAO/day:** 0.4 (rank 80).

**55 NIOME**
- **Domain:** a fine-tuned DeepVariant for structural-variant calling (genomics). CLAIMED, plus VERIFIED intake.py.
- **Tasks / anti-copy:**
  - Hidden genomes generated after close from the block hash.
  - Encrypted weights, sketch-cosine copy check, and a base-copy reject.
- **Scoring:** deterministic F1 composite.
- **Payout / defence / round:** king-of-the-hill with margin +0.05 plus a bootstrap; winner-take-all. 2-day epochs.
- **TAO/day:** 0.4 (rank 82).

**40 Ralph**
- **Domain:** compress Qwen3-8B into 4 bit-tiers. CLAIMED.
- **Tasks / anti-copy:** hidden exam items from a post-commit nonce; near-copies get margin 0.
- **Scoring:** a deterministic model-based retention metric.
- **Payout / defence / round:** per tier, king 80% and challenger 20%; dethrone at +0.02, or +0.01 twice.
- **TAO/day:** 0.2 (rank 85).

**Zero-pay or pre-launch model-training subnets** (all CLAIMED unless marked):

- **37 Aurelius** (0.0, MB 0.85): sparse autoencoders on OLMo-2-7B. Hidden seeded draws, a decoder-cosine copy gate, throne-only.
- **65 TPN** (0.0, MB 0.65): GGUF quantization against benchmark floors, with TLE commits.
- **70 Fugal** (0.0, MB 1.00): VERIFIED, notes 11-19. Router heads in TDX; 0.1 Brier at 99% to take a seat; seats 85/10/5; 72-min epochs.
- **72 StreetVision** (0.0, MB 1.00): roadwork classifiers.
- **91 cascade** (0.0, MB 0.96): VERIFIED, notes 10-29; STALE. Synthetic time-series generators; king list 16/8/4/2/1 of 31; one submission per hotkey, ever.
- **125 Refinery** (0.0, MB 0.90): optimizer or data-refiner code for a fixed 360M pretraining run; adaptive bar plus a confirmation run.
- **127 Zils** (0.0, MB 0.84): small decision models in soup pools, plus a paid customer job queue (20%). Exact-hash dedup only.
- **129 Microtensor** (0.0, MB 1.00): VERIFIED, notes 11-27. Task SLM arenas; no mainnet arena yet.
- **131 Unidroid** (0.0, rank 131): robot brains in sim, with public plus private holdout scenes.
- **100 Cortex** (0.0, MB 1.00): research network (bounty + hypertrain). Our 08-24 notes on the "Prism" training-recipe challenge may belong to a previous occupant.

### 2D. Solution and optimization competitions (for reference; not agent or model)

| netuid | TAO/day | rank | MB | What it is |
|---|---|---|---|---|
| 107 Minos | 95.6 | 10 | — | Genomics variant-calling config. The winner gets 80% per 72-min round. |
| 68 NOVA | 68.0 | 16 | — | Molecules or molecule code. Third-party CLAIMED. |
| 14 Cacheon | 34.8 | 27 | — | SGLang engine contributions; >=1.5% to earn decaying credit. |
| 58 Attune | 30.9 | 31 | — | Bin-picking planner image; 7-day rounds; one commit per hotkey, ever. |
| 83 CliqueAI | 20.1 | 40 | — | Max-clique solving. |
| 61 RedTeam | 9.4 | 50 | — | Security programming challenges with a private scorer and LLM code review. |
| 63 Enigma | 4.5 | 56 | — | RSA-factoring and quantum bounties. |
| 1 Apex | 3.8 | 58 | 0.41 | Kaggle-style platform. |
| 29 hotfloat | 0.8 | 74 | — | Code is a Cacheon fork; live status UNKNOWN. |
| 66 conjectures | 0.6 | 79 | — | Lean proof bounties. |
| 10 Pareton | 0.0 | 103 | 1.00 | — |
| 43 Graphite | 0.0 | 90 | 0.79 | — |
| 108 ChipForge | 0.0 | 122 | 1.00 | — |
| 23 Trishool | 0.0 | 105 | 1.00 | — |

---

## Part 3. What failed or got gamed (from local notes; source file per case)

Paths starting with `M/` are under /home/dev/.claude/projects/-home-dev/memory/, and paths starting with `W/` are under /home/dev/.claude/projects/-home-dev-work/memory/. All cases are VERIFIED in our notes unless tagged otherwise.

### 3.1 Noise larger than the dethrone margin, so the crown is a draw

| Subnet | Case | Source |
|---|---|---|
| 10 Pareton | The same submission scored 0.72 and then 0.32 against a 1% moat. An identical image in our lab gave +0.019 vs -0.004. | M/sn10-round-noise-is-3x-the-moat.md, M/sn10-the-harness-zero-is-plus-019.md |
| 98 NPA | The same agent, seeds and round scored 12.79 and 84.20. Four byte-identical entries placed #2/#6/#7/#11. | W/sn98-npa-identical-code-scored-12-and-84.md, M/sn98-identical-bytes-scored-69-60-37.md |
| 103 Capcomp (prev. occupant) | Grade noise sd 0.0061 exceeded the whole top-10 spread of 0.0051. The reference draw moved by 2x the gate margin. | M/sn103-rank-is-noise.md, M/sn103-entry-gate-is-the-reference-draw.md |
| 91 cascade | Local seed spread was about 23x the 0.5% bar. The best challenger was the king's code plus a token-count lottery. | W/sn91-local-rig-noise-is-23x-the-bar.md, W/sn91-best-challenger-was-a-token-lottery.md |
| 1 Apex | Olympics seed sigma of 1.2% exceeds the 1% margin. | M/sn1-index.md |
| 17 404-GEN | Judge noise of about 15/128 exceeds the 9/128 margin. The audit is a coin flip (median -0.023). | W/sn17-judge-is-calibrated-at-88-percent.md, W/sn17-the-audit-is-where-challengers-die.md |
| 20 Witness | One-shot sd of about 0.04 against a 0.02 bar. | W/sn20-local-eval-lab.md |
| 97 Ingot | Paired noise of ±0.4 pp against the 1.5% KL margin. | M/sn97-index.md |
| 118 Ditto | Per-seed noise of ±0.02 against a required lead of 0.0047. The bench saturated at 0.997, and the crown was mathematically frozen. | /home/dev/ditto/ANALYSIS_KO.md §2.3, W/sn118-crown-is-mathematically-frozen.md |
| 114 Bitts | Byte-identical arms gave 0.942 vs 0.968 at about 400 runs each. | W/sn114-pass-gap-noise-identical-arms.md |
| 100 (Prism) | Score standard error of about 10k points; ranks 2-7 tied; #1 vs #3 decided by DATA_SEED. | W/sn100-the-score-has-a-10k-standard-error.md, W/sn100-board-is-a-seed-lottery.md |
| 107 Minos | #1 was an exact tie in 12 of 17 rounds; the prize goes by submit time and a private ranking. | /home/dev/minos/ANALYSIS_KO.md |
| 58 Attune | Top-3 at 0.993-0.998 with SD about 0.003, so ordering sits inside the noise. | /home/dev/attune/ANALYSIS_KO.md §6 |
| 15 ORO | One-race edge carry-over was 0.31, then 0.06. | M/sn15-one-race-is-noise-hold-needs-two.md |
| 49 Nepher | Public #1 finished private #21 (r = -0.18). Phase 1 was decided by 1.07 s at 100% success. | M/sn49-public-board-does-not-predict-private.md, W/sn49-phase1-was-decided-by-one-second-at-100pct-success.md |
| 56 Gradients | Entries differ by about 0.1% against a 1% bar, and the boss held for 20 weeks. | /home/dev/gradients/STATE.md l.995-998 |
| 99 Axonry | 3 of 52 judgements crowned; amc23 is effectively unwinnable. | /home/dev/axonry/ANALYSIS_KO.md |

### 3.2 LLM judges and reviews act as lotteries or kill the top

| Subnet | Case | Source |
|---|---|---|
| 67 Harnyx | Gemma scores +0.147 over Qwen within the same task. Identical code scored 5.00 vs 3.50. A correct answer is a pairwise coin flip. | W/sn67-judge-lottery-is-half-the-gap.md, M/sn67-correct-answers-are-a-pairwise-coin-flip.md |
| 67 Harnyx | Our own former champion was chosen as the novelty reference and killed our new build 4/4. | M/sn67-our-own-former-champion-is-the-duplicate-reference.md |
| 6 Numinous | A judge verdict flipped to ALREADY_PUBLIC a day later and was overwritten retroactively. | /home/dev/numinous/ANALYSIS_KO.md §0.3 |
| 15 ORO | During a reader outage, the fallback LLM judge refused 11/17 questions; the same code scored 0.586 vs 0.622. | M/sn15-reader-outage-and-fallback-judge.md |
| 114 Bitts | Human review failed ranks 1-18 in comp 146, and the pay went to S = 0.0857. All 8 of our line builds were banned forever. | M/sn114-review-bans-the-top.md, W/sn114-comp148-line-builds-banned.md |
| 61 RedTeam | A private LLM code review (INTEGRITY) zeroed our build; 325/830 dashboard rows were INTEGRITY rejections. | M/sn61-bv2-integrity-is-code-review.md |
| 118 Ditto | LLM review rejected 62-66% (October). Measured score gains were themselves review blockers. | W/sn118-review-gate-kills-score-mechanisms.md |
| 100 (Prism) | A generic dense transformer was zeroed post-run by the AST copy gate at 9500 bps. | W/sn100-a-generic-architecture-trips-the-ast-copy-gate.md |
| 80 OpenRoboto | The perturbed-copy gate killed a 0.8677 entry that would have crowned. | W/sn80-perturbed-copy-detector-is-live.md |
| 98 NPA | Three hotkeys were banned "Cheating detected" within 1 s of submitting; the cause was never found. | M/sn98-submission-can-ban-the-hotkey.md |

### 3.3 Copy farms, forks and lookup tables

| Subnet | Case | Source |
|---|---|---|
| 62 Ridges | Two agents 99.99% identical (95% a fork) passed screening at 0.77 and collapsed to 0.20-0.34. | W/sn62-comp27-live-failure-postmortem.md |
| 44 Score | The copy gate was off on the private lane; a clone squad held all 3 football slots at a bit-identical score. | M/turbovision-sn44-miner.md |
| 49 Nepher | Admins skipped private ranks 1-21 as clones and paid rank 22. | M/sn49-winner-is-manual-admin-approval.md |
| 98 NPA | A round winner was a byte-identical repack of a public archive. A `/give` self-grant exploit was found in the field. | M/sn98-winners-repack-public-archives.md, W/sn98-npa-two-miners-self-grant-items.md |
| 15 ORO | Lookup tables were rejected as cheating. A fork of an unreleased base was rejected despite 774 renamed identifiers. | M/sn15-v3-lookup-tables-rejected.md, M/sn15-fork-base-must-be-released.md |
| 118 Ditto | The king was a 16k-line symbolic solver. The operator then zeroed zero-inference runs. | W/sn118-king-is-a-symbolic-solver.md, W/sn118-solver-play-is-dead.md |
| 10 Pareton | The top 5 patches touch the same 16 files. Patches go public in 2 days. | M/sn10-patches-go-public-in-two-days.md |
| 17 404-GEN | 58 colluding hotkeys were banned by the source audit; the field is one codebase. | W/sn17-source-audit-bans-colluding-hotkeys.md, W/sn17-the-field-is-one-codebase.md |
| 3 Teutonic | Same-weights replay across hotkeys is the top error (32 of 70); this is the safetensors reuse cap. | M/sn3-safetensors-reuse-cap-is-the-top-killer.md |
| 54 Yanez | A 5-hotkey operator's expected 9,000 alpha became 34 under the duplicate penalty (CLAIMED, operator PDF). | M/sn54-one-hotkey-only.md |
| 6 Numinous | Per-hotkey dedup favoured multi-hotkey copying until a backend rule change (CLAIMED). | /home/dev/numinous/ANALYSIS_KO.md §0.1 |
| 103 Capcomp | Same-run duplicates were all scored, so fleets were legal. An 87-token style opened the dead axes. | M/sn103-same-run-duplicates-are-allowed.md, M/sn103-dead-axes-are-the-lever.md |
| 108 Prometheon (prev.) | The corpus was 44:1 positive, so always-YES wins. | W/sn108-corpus-is-44to1-positive.md |
| 20 Witness (old mech) | A template answer scored 1.0000 on 36/36 scenes. | M/sn20-mainnet-scenes-are-a-template.md |
| 10 Pareton | The king won on prefix-cache granularity because the harness replays prompts 4x. | M/sn10-the-kings-edge-is-prefix-cache-granularity.md |

### 3.4 "Hidden" eval sets that leak

| Subnet | Case | Source |
|---|---|---|
| 3 Teutonic | The eval corpus bucket is world-readable. | W/sn3-eval-corpus-is-public.md |
| 44 Score | All private shards are public, and the audit archive publishes the ground truth. | M/turbovision-private-shards-are-public.md, M/turbovision-audit-archive-is-the-label-source.md |
| 49 Nepher | The private env config is served anonymously. | M/sn49-private-eval-config-is-public.md |
| 62 Ridges | The open read API leaks hidden test names, and all 110 problems are public. | W/sn62-platform-read-api-is-open.md, W/sn62-problems-are-public.md |
| 91 cascade | Receipts name all 2,000 "private" windows. | W/sn91-eval-pool-leaks-in-receipts.md |
| 20 Witness | Eval clips come from the public catalogue, so contamination is a production edge. | W/sn20-eval-contamination.md |
| 114 Bitts | Past hidden tasks and their images become public after eval. | W/sn114-past-hidden-tasks-are-public-after-eval.md |
| 103 / 54 | Unauthenticated dashboards expose every rival's recipe and grading. | W/sn103-dashboard-is-the-engine-api.md, M/sn54-dashboard-is-an-open-instrument.md |
| 107 Minos | The previous round's BAM and truth are published, which allows free offline tuning. | /home/dev/minos/ANALYSIS_KO.md |

### 3.5 Ops and platform breakage

| Subnet | Case | Source |
|---|---|---|
| 100 (Prism) | The similarity gate died on an OpenRouter 402. Only 45% of submissions scored. Emission burned 100% after an outage. A merged fix stayed undeployed. 34/36 hotkeys were already spent. | W/sn100-similarity-gate-402-outage.md, W/sn100-platform-kills-half-of-submissions.md, W/sn100-emissions-burning-100pct-since-the-outage.md, /home/dev/.claude/CLAUDE.md |
| 67 Harnyx | Miner-paid keys act as a kill switch: OpenRouter ran dry (953 x 402), and revoked search keys zeroed a race. | M/sn67-validator-runs-bill-our-stored-keys.md, M/sn67-dead-search-keys-zeroed-a-race.md |
| 15 ORO | The $5 race cap killed 55/180 tasks. The 1 MB file limit. A catalog-cache race gave environment_error zeros. | M/sn15-race-run-5-dollar-cap-kills-tasks.md, M/sn15-agent-file-under-1mb.md, M/sn15-env-error-is-a-catalog-cache-race.md |
| 56 Gradients | The first quant tournament's boss slot ran code that could not compress, so the boss results were void. | /home/dev/gradients/ANALYSIS_KO.md §6 |
| 61 RedTeam | The BV2 pre-release would have scored everyone 0. v1 -> v2 switched with no compatibility. | /home/dev/work/sn61-redteam/ORIENTATION.md §1c |
| 70 Fugal | Launched without bootstrap data (100% burn); the protocol changed 3 times in one week. | /home/dev/fugal/ANALYSIS_KO.md, /home/dev/fugal/STATUS_20261119_raw.md |
| 17 404-GEN | 37% of prompt-slots were CDN 404s; a raw-GitHub 429 cost a slot. | W/sn17-most-losses-are-the-upload-not-the-model.md, M/sn17-raw-github-429-costs-slots.md |
| 58 Attune | Phase-2 wall timeouts caused both round-1 DQs. A fee endpoint 404 was read as "no fee". | /home/dev/attune/expert/r2/INDEX.md l.140, M/sn58-vector-fee-endpoint-404.md |
| 92 REAX | Deployed rules ran ahead of the public code (pay computed about 13%, about 0 on chain). | M/sn92-deployed-rules-ahead-of-public-code.md |
| 80 OpenRoboto | Deploy lag (PyPI 1.2.0 vs merged 1.3.0); the API reported 0 submissions. | M/sn80-season-change-2026-09-01.md |
| 1 Apex | Merged != deployed (live spec 0.7.2 vs repo 0.7.3); score_to_beat pointed the wrong direction. | M/sn1-index.md |
| 116 Carbon | /koth named one king while the chain paid the old one. Median verdict 4.8h. | /home/dev/carbon/notes/REVIEW_KO.md §2 |
| 129 Microtensor | Wilson LB at n=50 caps at 0.9487, so the 0.95 and 0.99 floors are unreachable. | /home/dev/microtensor/ANALYSIS_KO.md |
| 49 Nepher | A validator hard-zeroed 19/162 agents, filed as "completed". | W/sn49-a-validator-zero-is-an-infra-flake-resubmit.md |
| 98 NPA | Validator throughput: about 27-48 entries would miss scoring. | M/sn98-validator-throughput-caps-the-field.md |
| 103 Capcomp | Re-committing in the last 300 blocks erased the sealed commitment. | M/sn103-settling-window-destroys-your-commitment.md |
| 20 Witness | A download budget cut from 90 to 15 min parked challengers. | W/sn20-download-budget-kills-slow-servers.md |
| 44 Score | The shipped reference miner fails closed on every real challenge. | M/turbovision-shipped-miner-fails-closed.md |

### 3.6 Capture and concentration

| Subnet | Case | Source |
|---|---|---|
| 3 Teutonic | One coldkey held all 5 slots (08-12); weekly improvement collapsed from 11.4 to 0.02. | W/sn3-captured-by-one-coldkey.md |
| 67 Harnyx | One coldkey (29 of 256 UIDs) took 51.85% of miner emission. | M/sn67-one-coldkey-takes-half-the-emission.md |
| 90 KubeTEE | Owner UID 56 has code-level exemptions and took 53.3% of the pool. | M/sn90-owner-uid-56-has-code-level-exemptions.md |
| 76 Ormas | One miner held incentive 1.000 on tiny settled-USD volume. | M/sn76-index.md |
| 69 Herald | The whole field was four $50 self-published UGC posts. | M/sn69-payout-is-a-share-not-a-price.md |
| 70 Fugal | 162 commitments but 8 verified miners; 2 UIDs take everything. | /home/dev/fugal/STATE.md |
| 91 cascade | The king's own team fields the top challengers. | archive tgz sn91-new/DIRECTION.md §0 |
| 97 Ingot | One coldkey owned kings IV and V. | M/sn97-index.md |
| 107 Minos | The owner holds 70.7% of dividends; recurring tie groups suggest a fleet (INFERENCE). | /home/dev/minos/ANALYSIS_KO.md |

### 3.7 Rule surprises and churn

| Subnet | Case | Source |
|---|---|---|
| 15 ORO | Race 6 added a "confirm final basket" rule, and identical code went from 34 to 0 passes. | M/sn15-every-race-adds-a-process-rule.md |
| 98 NPA | The 09-09 mission switch zeroed every crafting build. | M/sn98-index.md |
| 67 Harnyx | 12 mechanism changes in 8 weeks. | W/sn67-rules-change-twice-a-week.md |
| 114 Bitts | All comp-150 uploads were reverted after a format pin. | W/sn114-comp150-anthropic-pin-reset-1105.md |
| 6 Numinous | Rules change about weekly, with a closed backend. | /home/dev/numinous/ANALYSIS_KO.md §7 |
| 105 Beam | The v10 emission rule went live 11-30. | /home/dev/beam/STATE.md |
| 62 Ridges | The task source changed 3 times. | W/sn62-eval-set-source-history.md |
| 3 Teutonic | Published llms.txt numbers rotted. | M/sn3-llms-txt-numbers-rotted.md |
| 34 Yugos | Docs stale vs live; a "failed" run later flipped to "completed". | /home/dev/yugos/ORIENTATION.md |

### 3.8 Payout design oddities

| Subnet | Case | Source |
|---|---|---|
| 67 Harnyx | Champion pay is withheld if the hotkey is deregistered (31% of the pool forfeited). | M/sn67-crown-pays-nothing-if-deregistered.md |
| 17 404-GEN | Conviction lock: a submission is silently dropped if the hotkey holds under 100 alpha. | W/sn17-conviction-lock-silently-drops-submissions.md |
| 3 Teutonic | One eval per hotkey, ever. | W/sn3-one-eval-per-hotkey.md |
| 91 cascade | One submission per hotkey, ever. | W/sn91-one-submission-burns-hotkey.md |
| 100 (Prism) | One submission per hotkey, ever. | W/sn100-hotkey-eligibility-never-resets.md |
| 99 Axonry | One entry per hotkey, ever. | /home/dev/axonry/ANALYSIS_KO.md |
| 58 Attune | One commit per hotkey, ever. | /home/dev/attune/ANALYSIS_KO.md §4 |
| 54 Yanez | Uniform reputation decay drains the field to the owner (projection is INFERENCE). | M/sn54-universal-decay-drains-the-field.md |

---

## Part 4. Domain coverage

The subnets that occupy each domain, with TAO/day (MB when 0.5 or above). "EMPTY" means no subnet in this map runs a competition in that domain. A domain counts as occupied when a live competition with a stated objective exists, even if it pays 0 now. "Adjacent" lists subnets that touch the domain without competing on it.

### 4a. Agent domains

| Domain | Agent competitions (TAO/day) | Adjacent, not an agent competition |
|---|---|---|
| Shopping / commerce | 15 ORO (68.4) | — |
| Coding / SWE | 62 Ridges (24.3); 114 Bitts (75.8, compression layer for coding agents); 5 Hone (53.8, miner-hosted solver on hidden SWE tasks) | 76 Ormas paid coding marketplace (0.0, MB 0.97); 74 Gittensor merged PRs (0.0, MB 1.00); 11 TrajectoryRL (former) |
| Browser / computer-use | 113 Elo (32.9, browser agent speed on self-hosted sites); 26 Pocket (53.1, agent with own computer, web fact tasks) | — |
| Customer support | EMPTY | 71 Leadpoet funds a sales agent (other, 0.0 effective, MB 0.91) |
| Data analysis / spreadsheets | EMPTY | — |
| Research / deep search | 67 Harnyx (1.2); 111 Claims (1.0, science claim extraction) | 22 Desearch crawl/index (service); 125 Refinery (training-algorithm research, 0.0) |
| Security (CTF, pentest, audit) | 60 Bitsec Solidity audit agent (0.1, MB 0.50); 23 Trishool jailbreak templates (0.0, MB 1.00) | 61 RedTeam security programming challenges (9.4, solution); 63 Enigma RSA/quantum bounties (4.5); 94 Cathedral sandbox-escape bounty (0.0, MB 0.90); 100 Cortex bounty challenge (0.0) |
| Trading / finance | 41 Almanac forecasting-agent track only 5% of 28.1; 39 Kokoah TEE agent track +10% bonus of 34.4; 79 MVTRX miner-hosted agents (2.7); 89 InfiniteQuant "agent competition" 50% of 2.2 (UNKNOWN content) | Prediction or trading signals, no code upload: 8 Vanta (180.6), 7 Tensorader (22.9), 50 Synth (14.0), 88 Investing (1.0), 123 MANTIS (0.0, MB 0.54), 38 ChronoLLM (model for backtesting, 7.4), 21 AdTAO (ad outcomes, 1.9) |
| Legal | EMPTY | — |
| Medical (clinical) | EMPTY | Genomics only: 55 NIOME (0.4), 107 Minos (95.6, config) |
| Science / engineering | 42 CADmind (1.4, miner-hosted, real paid CAD jobs); 111 Claims (1.0) | Solution or model, not agent: 108 ChipForge RTL (0.0, MB 1.00), 116 Carbon physics surrogates (50.7), 68 NOVA drug molecules (68.0), 66 conjectures Lean proofs (0.6), 107 Minos genomics (95.6), 55 NIOME (0.4) |
| Robotics | 124 Swarm drone policy (27.6) | Model or solution: 80 OpenRoboto VLA (62.5), 49 Nepher RL policies (10.6), 58 Attune bin-picking planner (30.9), 131 Unidroid robot brains (0.0); data: 112 THOR labelling (40.2) |
| Games | 98 NeverPlayAlone Minecraft (0.2) | — |
| Education | EMPTY | 35 TTedu human tutors scored by watch time (21.3, MB 0.70; no AI); 32 ItsAI detection product sold to schools (service) |
| Personal assistant | 26 Pocket (53.1); 118 Ditto memory harness (1.2) | 57 Roa agent job marketplace (pre-launch) |
| Others found | 121 sundae_bar enterprise skill bundles (0.0, MB 1.00); 114 context compression (above); 23 red-team prompting | 87 Provenonce verified agent workflows (pre-launch, MB 1.00); 71 Leadpoet |

### 4b. Training targets

| Target | Subnets (TAO/day) |
|---|---|
| Pretraining | 3 Teutonic (80.5); 9 iota distributed (113.8); 125 Refinery optimizer/data-refiner for fixed pretraining (0.0, MB 0.90); 100 Cortex hypertrain (0.0, MB 1.00, research stage) |
| Fine-tune (generalist or task) | 92 REAX generalist checkpoints (86.8); 56 Gradients text/image training code (61.5); 127 Zils small decision models + paid jobs (0.0, MB 0.84); 129 Microtensor task SLMs (0.0, MB 1.00); 102 Connito MoE experts (2.0); 20 Witness video model (0.4); 38 ChronoLLM (7.4); 44 Score CV (124.0); 80 OpenRoboto VLA (62.5); 55 NIOME DeepVariant (0.4); 72 StreetVision classifier (0.0, MB 1.00); 32 ItsAI humanizer (part of 1.2) |
| Distillation / small models | 127 Zils (0.0); 129 Microtensor (0.0); 40 Ralph compression tiers (0.2); 38 ChronoLLM (2.2B cap, 7.4); 99 Axonry weight-editing on 0.8B (14.2, MB 0.50) |
| RL | 120 Affine RL batches to GRPO LoRA (181.6); 49 Nepher robot RL (10.6); 124 Swarm policies (27.6); 81 Reliquary rollout generation (service, 0.1, MB 0.77); 11 TrajectoryRL (former) |
| Routers | 34 Yugos (51.9); 70 Fugal (0.0, MB 1.00) |
| Quantization / compression | 97 Ingot FP8 (11.8, MB 0.50); 65 TPN GGUF (0.0, MB 0.65); 40 Ralph bit-tiers (0.2); 56 Gradients quant track (part of 61.5) |
| Other training targets | 37 Aurelius sparse autoencoders (0.0, MB 0.85); 116 Carbon physics-surrogate recipes (50.7); 91 cascade synthetic-data generators (0.0, MB 0.96); 119 CapabilityForge data patches (0.0, MB 1.00); 21 AdTAO forecasting containers (1.9); 17 404-GEN 3D generation (18.4) |

**Agent domains with no competition on any netuid:**
- customer support
- data analysis / spreadsheets
- legal
- medical (clinical)
- education (as an AI agent)

**Thin by pay:**
- games (0.2 TAO/day)
- security audit agents (0.1)
- research (1.2 + 1.0)
- science/engineering agents (1.4, flat pay)

**Training targets:** none is fully EMPTY. Every row has at least one subnet, although several pay 0 now (MB 0.84-1.00).

---

## Not verified / limits

- **Most web facts are README-level CLAIMED.** They were not checked against code or chain weights. This covers about 75 netuids: everything tagged "C" in Part 1.
- **9 netuids have no on-chain identity or no findable mechanism:** 16, 47, 59, 73, 78, 84, 95, 109, 130.
  - 59: Babelbit is CLAIMED from a 2025-10 source.
  - 78, 84, 109: aggregators conflict.
- **Local notes go stale.** Notes older than about 4 weeks: 3, 10, 17, 20, 33, 44, 45, 49, 54, 62, 69, 76, 80, 90, 91, 97, 98 (some from 08-09). Their workspaces are deleted, and the current mechanism may have changed. The chain numbers in Part 1 are current; the mechanisms are as of the note date.
- **100:** the link between the current "Cortex" identity and our "Prism" notes is UNKNOWN.
- **29 hotfloat:** the repo is a Cacheon fork, and whether SN29 runs it is UNKNOWN.
- **120 Affine:** the confirmation z threshold conflicts across its own pages.
- **89:** the "Agent competition" content is UNKNOWN.
- **68 NOVA:** which mode is live is UNKNOWN.
- **Burn not captured by MinerBurned:** TAO/day and MinerBurned miss pay routed to owner or treasury UIDs, so effective miner pay is lower than TAO/day for 1, 20, 54, 63, 66 and 92 (and possibly 104 and 112).
- **No live platform probing was done for this map.** Paying buyers are VERIFIED only for 42 CADmind (billed CAD jobs) and 28 SayGM (a service, not a competition). Everywhere else "buyer" is CLAIMED or UNKNOWN.
