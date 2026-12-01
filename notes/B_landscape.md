# B — Landscape: hosting / compute / sandbox subnets, and launching a subnet (2026-11-23)

Fact-gathering only, no recommendations. Each claim is labelled **VERIFIED** (primary source: chain read, repo code/README, official docs), **INFERENCE**, **UNKNOWN**, or **CLAIMED** (stated by a team or a third party, not checked). Every number carries its date.

Inputs:
- Finney chain reads 2026-11-23 06:15Z, blocks 9,567,529–9,567,546, runtime spec 493, read-only.
- Subtensor source at tag v493.
- Subnet repos and web pages fetched 2026-11-23.

Raw chain data:
- `chain_snapshot_20261123.json`: per-subnet registration block, lock, EMA price, MinerBurned, TAO-in/excess emission, emission weights.
- `chain_identities_20261123.json`: on-chain subnet names, repos and URLs.

Part 1 was gathered by a worker agent. The main facts were spot-checked on 2026-11-23:
- Chutes DefiLlama monthly series: re-fetched from `api.llama.fi/summary/fees/chutes`. Same numbers, series ends 2026-09-06.
- Lium anti-relay comment: present at `neurons/validators/src/services/matrix_validation_service.py:214`.
- Weir commit-reveal/timing design: `weir_subnet/challenge.py` L5-18.

## 0. Emission ranking of relevant subnets (VERIFIED, chain, block 9,567,539, 2026-11-23 06:15Z)

How to read the table:
- TAO/day = (`SubnetTaoInEmission` + `SubnetExcessTao`) at one block × 7,200.
- Network total is 0.5 τ/block = 3,600 τ/day. The share is EMA-price based (Part 2.3), so it moves slowly, but this is still one block.
- MB = `MinerBurned`, the fraction of miner emission routed to the owner. MB = 1 forces the TAO share to 0.
- Rank = among the 128 subnets by that per-block TAO emission.

| netuid | on-chain name | rank | τ/day | pool TAO | MB | age (days) | note |
|---|---|---|---|---|---|---|---|
| 51 | lium.io | 1 | 636.6 | 193,603 | 0.00 | 778 | GPU rental |
| 64 | Chutes | 2 | 317.0 | 193,195 | 0.00 | 699 | serverless AI |
| 4 | Targon | 3 | 273.8 | 137,395 | 0.00 | 1133 | TEE compute |
| 75 | Hippius | 11 | 96.8 | 36,743 | 0.00 | 620 | storage/VMs |
| 24 | ms.computer | 22 | 44.3 | 14,901 | 0.00 | 976 | hosting/sandboxes |
| 36 | Weir | 25 | 28.7 | 775 | 0.00 | 20 | GPU rental (new) |
| 90 | KubeTEE | 29 | 23.0 | 5,881 | 0.45 | 132 | confidential K8s |
| 26 | Pocket | 30 | 22.4 | 153 | 0.00 | 7 | agent harness (new) |
| 19 | blockmachine | 31 | 20.6 | 29,177 | 0.00 | 1057 | RPC nodes |
| 62 | Ridges | 33 | 16.3 | 25,040 | 0.00 | 707 | coding agents |
| 94 | Cathedral | 95 | ~0 | 2,272 | 0.90 | 362 | TEE CPU sandboxes |
| 12 | Compute Horde | 102 | ~0 | 12,475 | 0.99 | 1015 | GPU for validators |
| 110 | Green Compute | 124 | 0 | 12,258 | 0.00 | 550 | **`SubnetEmissionEnabled`=false** (root switched TAO emission off) |
| 128 | ByteLeap | 63 | 0.4 | 3,897 | 0.00 | 515 | cloud VMs |

INFERENCE: several infra subnets (Compute Horde, Cathedral, Verathos, Actual) route most miner emission to the owner (MB 0.8-1.0), so under the v493 rule they get almost no TAO emission. Their miners are paid mostly in alpha, or the subnet is in a burn/standby mode.

# Part 1 — Comparable subnets

Compiled 2026-11-23 (UTC). Read-only research. Labels: **VERIFIED** = read in a primary source (repo code/README, official docs, on-chain read); **INFERENCE** = my reading, not stated by the source; **UNKNOWN** = not found; **CLAIMED** = a number stated by the team or a third party and not checked.

## 1.0 On-chain netuid map (worker read, VERIFIED; its "em share" counts TAO-in only, not excess TAO — section 0 above is the fuller figure)

- Source: read-only `Subtensor.all_subnets()` on finney (bittensor SDK 10.5.0, no wallet), block 9567537, 2026-11-23T06:15Z. Names and GitHub/URL come from each subnet's on-chain identity.
- "em share" = that subnet's `tao_in_emission` divided by the sum over all subnets, **at that one block**. It is a one-block snapshot, not a 7-day or 30-day average. INFERENCE: it tracks the current emission split, but single-block values can be noisy. Several subnets showed 0.0 at that block, including SN12 ComputeHorde, SN95 Actual and SN110 Green Compute. "price rank" = rank by alpha price (TAO) among 128 subnets.

| netuid | on-chain name | price (TAO) | price rank | em share (1 block) | em rank | repo (identity) |
|---|---|---|---|---|---|---|
| 4 | Targon | 0.05287 | 3 | 4.64% | 6 | github.com/manifold-inc/targon |
| 12 | Compute Horde | 0.00464 | 57 | 0.00% (that block) | - | github.com/backend-developers-ltd/ComputeHorde |
| 19 | blockmachine | 0.00794 | 39 | 0.72% | 34 | github.com/taostat/blockmachine |
| 24 | ms.computer | 0.01150 | 30 | 1.05% | 28 | github.com/misscomputer/mscomputer-miner |
| 26 | Pocket | 0.00846 | 38 | 2.13% | 17 | github.com/pocketerlily/pocket-tao |
| 27 | **Komms** (not Neural Internet) | 0.00226 | 120 | 0.00% | - | github.com/Komms-protocol/komms-docs |
| 36 | **Weir** (not Autoppia) | 0.00895 | 34 | 2.72% | 14 | github.com/weircompute/weir-subnet |
| 51 | lium.io | 0.12269 | 1 | 11.22% | 1 | github.com/Datura-ai/lium-io |
| 54 | **Yanez** (not WebGenie) | 0.00442 | 60 | 0.32% | - | github.com/yanez-compliance/MIID-subnet |
| 62 | Ridges | 0.00716 | 41 | 0.69% | 35 | github.com/ridgesai/ridges |
| 64 | Chutes | 0.06173 | 2 | 5.42% | 3 | github.com/chutesai/chutes |
| 75 | Hippius | 0.01971 | 15 | 1.89% | 19 | github.com/thenervelab/thebrain |
| 90 | KubeTEE | 0.01500 | 24 | 2.18% | 16 | github.com/KubeTEE-AI/kubetee-subnet |
| 94 | Cathedral | 0.00440 | 61 | 0.00% | - | github.com/cathedralai/cathedral-sandbox |
| 96 | Verathos | 0.00263 | 99 | 0.00% | - | github.com/verathos-ai/verathos |
| 103 | Terza Inference | 0.00281 | 92 | 0.07% | - | github.com/terza-labs/terza-miner |
| 110 | Green Compute | 0.02387 | 13 | 0.00% (that block) | - | (none on chain), green-compute.com |
| 128 | ByteLeap | 0.00258 | 102 | 0.04% | - | github.com/byteleapai/byteleap-Miner |

- No on-chain identity on netuids 1-128 names Autoppia, WebGenie, Neural Internet / NI Compute or Celium (VERIFIED: grep of the full identity dump). INFERENCE: those projects were deregistered or renamed. Their netuids now belong to other projects.
- SN65 "True Performance Network" (taofu-labs) is now a quantized-LLM subnet, not the old TPN VPN subnet (VERIFIED from README).
- (Worker raw dump was scratch-only and is not kept.)

## Cross-subnet revenue sources (secondary, CLAIMED)

- SubConnect "Bittensor Revenue Index", published late Aug 2026, relayed by CryptoBriefing/EdgeX on 2026-09-21. It estimates **24 revenue-generating subnets at $28-35M annualized**, with compute/infra at $23.1-27.3M (78-82%). Lium is put at $8-10M, Targon $5.5-6M, Chutes $4-5M. **14 of the 24 subnets buy back their own alpha** (not named). "Two subnets earn more from customers than from miner emissions" (not named). URL: https://pro.edgex.exchange/en-US/news/article/bittensor-subnets-customer-revenue
- TAO Daily, 2025-09-25: Chutes $4.3M ARR, Targon $10.4M ARR ("according to the team"), Lium $5.3M run-rate. https://taodaily.io/bittensors-ai-compute-subnets-collectively-reach-20m-arr

---

## SN64 Chutes (serverless AI inference)

- **(a) netuid 64.** VERIFIED on chain, and in the chutes-miner README ("Register as a miner on subnet 64").
- **(b) Miners provide** GPU worker nodes plus a control-plane cluster (API, gepetto, postgres, redis, registry proxy). Chutes runs customer models on them. Incentive = "total compute time", summed over 7 days. VERIFIED: https://github.com/rayonlabs/chutes-miner (README).
- **(c) Verification:**
  - **TEE-only network now.** VERIFIED in the README: "The legacy GraVal-based GPU verification is no longer supported". Nodes without the `chutes/tee=true` label (set by the sek8s deployment) are rejected. The attestation service "serves TDX quotes and NVIDIA trust evidence", and the validator "performs its own attestation verification".
  - Docs (VERIFIED, https://chutes.ai/docs/core-concepts/security-architecture, undated, "(c) 2026"):
    - TDX measured boot into RTMRs. TD Quote with a validator-supplied nonce. The validator checks the Intel signature, then the NVIDIA GPU attestation report, then compares measurements to a "golden" sek8s config.
    - LUKS root FS whose key is released only after attestation.
    - cosign image signing enforced by an admission controller. NVIDIA Protected PCIe.
  - Non-TEE / legacy layer:
    - graval-priv "Proof of Consecutive VRAM Work", which derives an AES key from GPU UUID + challenge.
    - inspecto (bytecode hash) and cfsv (filesystem-digest challenges).
    - chutes-net-nanny (egress block).
  - "Watchtower" random challenges, including hashing a random slice of the model weights.
  - cllmv per-token proofs bind the model name and revision to outputs.
  - Gaps the docs themselves state:
    - Several components are closed source (cfsv, inspecto, cllmv, graval-priv, net-nanny).
    - Periodic TDX re-attestation is not described.
    - Runtime weight checks are marked "Optional".
  - The validator is Chutes' own API (centralized). INFERENCE.
- **(d) Revenue:**
  - VERIFIED data (DefiLlama API, adapter `fees/chutes-ai.ts`, which pulls `api.chutes.ai/daily_revenue_summary`). Categories: subscriptions, pay-go, private instances, sponsored inference.
    - Monthly USD: 2026-01 $487k, 02 $464k, 03 $441k, 04 $495k, 05 $495k, 06 $376k, 07 $381k, 08 $388k. Sept stops at 2026-09-06 ($74k for 6 days).
    - Total since 2025-12-24: $3.69M.
    - The series ends 2026-09-06. When I called `api.chutes.ai/daily_revenue_summary` on 2026-11-23 it returned "Can't find a user with that api key". INFERENCE: the endpoint became key-gated, so there is no public data after early Sept 2026.
  - CLAIMED by the Chutes team at Novelty Search (TAO Daily recap, 2026-02-07): $1,355,176 "last quarter", $9-20k/day. Revenue covers "30 to 40 percent" of daily costs (a "sustainability ratio" vs emissions).
  - CLAIMED, via TAO Daily 2025-10-07 relaying a founder X post: ~$6M ARR in early Oct 2025.
- **(e) Token link:**
  - CLAIMED (TAO Daily 2025-10-07): "Revenue funds buybacks to offset 100% of miner TAO emissions, including unsold portions", with the offset ratio "nearing full coverage".
  - I found no 2026 primary source for the current buyback mechanics or volumes: UNKNOWN.
  - Feb 2026 claim of 30-40% coverage. INFERENCE: revenue covered well under 100% of emission cost then.
- **(f)** em share 5.42% (rank 3), price rank 2. VERIFIED on chain, 2026-11-23.

## SN51 Lium (GPU rental marketplace; formerly "Celium")

- **(a) netuid 51.** VERIFIED on chain and in the README.
- **(b) Miners provide** GPU nodes running the node agent (SSH-accessible, Sysbox runtime, at least 3 public renting ports, at least 100 Mbps). A "provider coordinator" holds the hotkey. Earnings: "a share of what renters pay, and Bittensor emission", with emission split into rented / idle / burn pools. Rental payouts go daily to the coldkey. VERIFIED: https://github.com/Datura-ai/lium-io README.
- **(c) Verification:** VERIFIED from validator source, `neurons/validators/src/services/...`.
  - Node check every 15 min over SSH. Nodes accept checks only from validator hotkeys compiled into the node image.
  - **Encrypted matmul work-proof** (`matrix_validation_service.py`):
    - Uses a closed-source C++ `.so` (DMCompVerify: `generateChallenge`, `getCipherText`, `unsealResult`).
    - The executor returns a sealed {uuid, metrics} blob, authenticated with a generate-side key.
    - An all-claimed-cards probe sends a challenge keyed to each card.
    - VRAM reserve is set from validator constants, "not host-reported memory_used_mb", so a host cannot shrink its own challenge.
  - **GPU model truth check** (`gpu_model_truth.py`): compares compute capability and SM count read by CUDA during the sealed matmul with the claimed model (e.g. an A100 claiming H100 = 8.0/108 vs 9.0/132).
  - GPU UUID set anchoring (`gpu_fingerprint.py`), duplicate-UUID-across-nodes check, VerifyX network speed test, port verification.
  - Other checks: clock-lock, thermal, power-limit, memory-health, rental verification, post-rental recheck. Optional Intel TDX host (`tdx_host.py`, `dstacktee/`) as one route to idle pay for 8x H200/B200/B300.
  - **Anti-proxy gap stated in the code**: the all-cards probe "proves N cards' worth of capacity existed in the window, NOT that the cards share one chassis — a relay to a genuine 8-GPU host still passes. Chassis-binding (NCCL) is a follow-on ticket." VERIFIED.
  - Collateral: `neurons/miners/src/core/collateral.py` and a validator `collateral_status` check exist (VERIFIED file names). Amounts UNKNOWN.
- **(d) Revenue:**
  - CLAIMED (SubConnect, Aug 2026): $8-10M annualized, the largest of all subnets.
  - CLAIMED (CoinMarketCap AI summary): "$17M annualized". Date unclear, low reliability.
  - CLAIMED (TAO Daily, 2025-09-25): $5.3M run-rate.
  - CLAIMED, aggregated by search results: ~$400K TAO deposit revenue in under a month (report dated 2026-08-13), all used for buyback/burn.
  - No primary revenue dashboard found: UNKNOWN for an exact current figure.
- **(e) Token link** (CLAIMED by the Lium owner and lium.io on X, relayed by TAO Daily 2026-04-08, https://taodaily.io/lium-ramps-up-deflationary-strategy-with-daily-auto-burns-and-a-700k-buyback):
  - Since 2025-11-07, payments for credits are bought into SN51 alpha and burned ("amount burned will always equal protocol revenue").
  - Daily auto-burn of 1,412 alpha (~$20k/day) from 2026-04-05.
  - A $700k revenue-funded buyback+burn, completed by 2026-04-08.
  - CMC reports a >$150k buyback on 2026-05-04.
  - On-chain verification of the burns: not done (UNKNOWN).
- **(f)** em share 11.22% (rank 1), price rank 1. VERIFIED on chain, 2026-11-23.

## SN4 Targon (confidential compute marketplace, Manifold Labs)

- **(a) netuid 4.** VERIFIED on chain.
- **(b) Miners provide** whole 8-GPU TEE nodes on **TargonOS**, which replaced the TVM installer. Accepted profiles:
  - Intel TDX: H100/H200/B200/B300/RTX PRO 6000.
  - AMD SEV-SNP: B300, RTX PRO 6000, CPU.
  - CPU-only nodes: at least 48 threads and 512 GB.
  - At least 3 TB storage. Disks are wiped and LUKS-encrypted.
  - VERIFIED: `docs/miner/miner.md`.
- **(c) Verification:** VERIFIED from source, `internal/attest/cvm/cvm.go`, `internal/attest/types.go`, `internal/attest/nonce/nonce.go`.
  - The validator generates a nonce (sha256(miner ss58) prefix + random UUID). It POSTs it to the node's `/api/v1/evidence` (ports 8980/8080) with Epistula signed headers.
  - The node returns a TDX/SNP quote plus `user_data`: GPU card IDs, CPU cards, node_type, NVIDIA CC GPU and NVSwitch attestation tokens, auction_name, nonce, cvm_id, RAM/storage bytes, and optionally TPM evidence (AK pub, quote, PCRs).
  - The validator checks the nonce, then **delegates verification to the operator's central "tower" service** (`<towerURL>/api/v1|v2/verify-attestation`), sending the attestation **and the node IP**. INFERENCE: the IP binds the attestation to the reachable address, which helps against relaying.
  - TargonOS "attests to the Targon network" on every boot (VERIFIED, miner doc).
  - Validators themselves run in AMD SEV-SNP VMs (VERIFIED, `docs/validator/validator.md`).
- **Scoring** (`internal/validator/callbacks/weights.go`, VERIFIED):
  - Payout is per verified card per auction class. pool = TargetPrice x TargetCards, and per-card pay = min(pool/nodes, MaxPrice) in USD-cents/hour.
  - Unallocated emission is **burned** to burn UIDs.
  - Live targets are at stats.targon.com/targets.
- **(d) Revenue:**
  - CLAIMED (SubConnect, Aug 2026): $5.5-6M annualized.
  - CLAIMED by the team (TAO Daily, 2025-09-25): $10.4M ARR.
  - CLAIMED (RootData, updated 2026-10-30, self-reported): ~$100K over the trailing 90 days.
  - These conflict. UNKNOWN which is current.
- **(e) Token link:** no buyback program found (UNKNOWN). Burns of unallocated emission happen via weights (VERIFIED in code). RootData claim: ~803 alpha burned vs ~244K alpha emitted in the 30 days to 2026-10-18.
- **(f)** em share 4.64% (rank 6), price rank 3. VERIFIED on chain, 2026-11-23.

## SN12 ComputeHorde (GPU compute for other subnets' validators)

- **(a) netuid 12.** VERIFIED on chain.
- **(b) Miners provide** "executors" (dockerized GPU job runners; the README says A6000 is the only supported class, A100 next). Jobs come from other subnets' validators through the "Facilitator"/SDK. VERIFIED: README.
- **(c) Verification** (VERIFIED, README plus `docs/synthetic-jobs-flow.md`):
  - **Synthetic jobs** are pre-generated and sent to all executors **simultaneously behind a sync barrier**, with staggered starts per executor class's spin-up time. Times are recorded and scored. Order is randomized to avoid a first-come advantage.
  - A **"trusted miner"** (the validator's own GPU, not in the metagraph) pre-runs part of the tasks to establish expected results, used for cross-validation.
  - Hardware-class matching. Job-started and job-finished **receipts** are exchanged and stored.
  - **Collateral** (EVM contract on subtensor): validators can require it for organic jobs and **slash** for incorrect organic results (`validator/collateral/README.md`).
  - "Executor dancing": moving GPUs across UIDs is rewarded, which weakens weight-copying.
- **(d) Revenue:** UNKNOWN. No figure found. Paying users are described as other subnets' owners/validators (INFERENCE from the README; the payment flow is not described).
- **(e) Token link:** UNKNOWN.
- **(f)** em share 0.00% at the sampled block (moving-price share 0.39%), price rank 57. VERIFIED on chain, 2026-11-23. INFERENCE: low or zero current emission.

## SN36 Weir (GPU rental marketplace; new occupant of 36)

- **(a) netuid 36.** VERIFIED on chain and in the README ("finney, netuid 36"). Autoppia is no longer here.
- **(b) Miners provide** GPU machines rented by the hour on weircompute.com: H100, A100/A800, RTX 5090/4090.
  - Sysbox runtime required.
  - **One-time activation fee per GPU, paid in TAO** to a platform address, non-refundable.
  - Rent is paid to miners in USDT/USDC weekly, minus a 5% fee.
  - Emission split: 10% rented pool, up to 90% idle pool (at least 14 days of consecutive passed checks), remainder to a "network fund" reserve hotkey.
  - Control endpoints are registered privately, not on chain.
  - VERIFIED: README.
- **(c) Verification:** VERIFIED from `weir_subnet/challenge.py`, which is shared by miner and validator. This is the clearest **matmul proof-of-work** in the set.
  - The validator sends a seed. The node builds `count` pairs of n x n ternary {-1,0,1} matrices and multiplies them in fp16. Values stay exact, so GPU and CPU agree bit for bit.
  - The node commits sha256 over per-row non-linear fingerprints. Only after that does the validator pick random rows, which the node reveals, and the validator recomputes them on CPU.
  - "The validator times the commitment. Only a card of the claimed class finishes inside the time limit."
  - Matrix count is sized to fill about 70% of VRAM.
  - Catch rate is stated as 68% per challenge for a node skipping 25% of pairs, with challenges hourly.
  - INFERENCE: nothing here prevents relaying a challenge to a remote real GPU. Timing alone bounds it. No TEE.
- **(d) Revenue:** UNKNOWN (no numbers found).
- **(e) Token link:** activation fees paid in TAO to the platform (VERIFIED). No buyback found (UNKNOWN).
- **(f)** em share 2.72% (rank 14), price rank 34. VERIFIED on chain, 2026-11-23.

## SN75 Hippius (decentralized storage, S3 + IPFS; own Substrate chain)

- **(a) netuid 75.** VERIFIED on chain.
- **(b) Miners provide:**
  - Storage miners (IPFS; S3 node types `StorageS3`).
  - Compute miners act as VM hypervisors (README mentions a VM API with VNC).
  - A `GpuMiner` type is listed.
  - Users pay via the Hermes S3 gateway in fiat (Stripe) or TAO (RootData, secondary).
  - VERIFIED: https://github.com/thenervelab/thebrain README.
- **(c) Verification** (VERIFIED, `incentives.md` in the repo):
  - Placement keeps R=5 replicas across distinct "families" (linked nodes count as one) to stop Sybil clustering.
  - Eligibility requires ping reliability of at least 0.8 (last 10 pings).
  - On-chain weight = 80% storage-share score + 20% pin-success ratio, smoothed 0.7/0.3.
  - **The doc says: "Helper scoring functions for ping, storage-proof, reputation bonus, and diversity exist but are not currently included in the final weight."** So no cryptographic proof-of-storage is in the weight path per that doc. Third-party descriptions of a "Ziggy" proof-of-storage scheme (RootData) are not reflected there.
  - Pin checks are the main live check. INFERENCE: pin success is an availability probe, not a proof of retention.
- **(d) Revenue:** UNKNOWN (no figures found). Miner pay is calculated from bytes stored over time, priced in USD, settled daily (Hippius blog 2026-08-07, VERIFIED official).
- **(e) Token link** (VERIFIED, official blog 2026-08-07, https://hippius.com/blog/the-hippius-bridge-is-live-what-alphanomics-phase-one-means; plus repo `incentives.md`):
  - Unused miner emission is bridged onto the Hippius chain as "hAlpha".
  - Dividends go to stakers during the holding window.
  - Marketplace alpha split: 75% rankings / 25% marketplace, and era payout 75% validators / 25% treasury.
  - No buyback mentioned.
- **(f)** em share 1.89% (rank 19), price rank 15. VERIFIED on chain, 2026-11-23.

## SN24 ms.computer (hosting / sandboxes / inference; public-web facts only)

- **(a) netuid 24.** VERIFIED on chain (identity "ms.computer", repo misscomputer/mscomputer-miner).
- **(b) Miners provide** hosts running a Python axon plus a Go agent that "run customer workloads in an isolated sandbox runtime on your host". Inbound ports 8091/8094, no tunnel. "Proprietary, source-available" license. VERIFIED: repo README.
- **Product** (VERIFIED, https://ms.computer, 2026-11-23):
  - "Host": static sites, containerized APIs and backends, "free at launch".
  - "Run": hourly sandboxes for code and agents. No prices shown.
  - "Connect": an inference pool, waitlist only.
  - The site does not mention Bittensor.
- **(c) Verification:** the README only says validators "continuously check that registered miners run the published agent with the resources they advertise and serve work correctly". Endpoints are learned via "signed endpoint enrollment", with about 4 h of qualification before earning. Mechanics UNKNOWN from public sources.
- **(d) Revenue:** UNKNOWN. Hosting is free at launch, per the site.
- **(e) Token link:** UNKNOWN.
- **(f)** em share 1.05% (rank 28), price rank 30. VERIFIED on chain, 2026-11-23.

## SN90 KubeTEE (confidential Kubernetes clusters)

- **(a) netuid 90.** VERIFIED on chain.
- **(b) Miners provide** external RKE2/Rancher GPU clusters (Blackwell, 8-GPU passthrough) with Kata + Confidential Containers TDX runtime classes. Product: LiteLLM gateway `llm.kubetee.ai`.
- **(c) Verification** (VERIFIED, README "Validator Scoring & Attestation"):
  - Validator v1 is live. It gives a **binary infrastructure-readiness verdict read from the Rancher API**: hotkey binding, readiness, HA topology, capacity, GPU passthrough, runtime handler.
  - Pay is USD-targeted, priced from Taostats TAO/USD and **clamped to Targon's per-card payouts** (stats.targon.com API).
  - The README states: "Attestation, Armada, and serving gates are future scoring dimensions ... Until they land, the weights make no claim about attested TEE health or job quality."
  - Another section says "no attestation means no emissions". The README contradicts itself. VERIFIED that both statements are present.
- **(d) Revenue:** paid jobs are "Phase 1 work in progress, not a deployed billing flow" (VERIFIED, README). Revenue is effectively none / UNKNOWN.
- **(e) Token link:** planned, with SN90 alpha / TAO accepted for jobs. Not live (VERIFIED, README).
- **(f)** em share 2.18% (rank 16), price rank 24. VERIFIED on chain, 2026-11-23.

## SN94 Cathedral (sealed CPU sandboxes; TEE)

- **(a) netuid 94.** VERIFIED on chain.
- **(b) Miners provide** AMD SEV-SNP bare metal (and Intel TDX VMs in testing). **Only approved hotkeys earn** ("gated compute"). There is also an "Escape Room" contest where miners are paid for proven sandbox breakouts. VERIFIED: README dated 2026-11-12.
- **(c) Verification** (VERIFIED, README):
  - Validators verify fresh SNP/TDX evidence and **bind it to the live HTTPS key** (the TLS key is generated inside the guest).
  - Duplicate machines are rejected (duplicate hardware scores 0).
  - A bounded **SAT task** is run.
  - Stated limit: "A machine quote does not remotely prove its container image digest or continuous runtime integrity after boot."
- **Weights:** ~10% to approved compute miners, ~10% to proven escapes, the rest burned (VERIFIED).
- **(d) Revenue:** "lease and sandbox products are live on SN94"; the public sealed tier runs on SNP hosts that Cathedral leases; access by request. Numbers UNKNOWN.
- **(e) Token link:** UNKNOWN beyond the burn of unallocated weight.
- **(f)** em share 0.00% at the sampled block, price rank 61. VERIFIED on chain, 2026-11-23.

## SN19 Blockmachine (decentralized RPC / archive nodes)

- **(a) netuid 19.** VERIFIED on chain (repo taostat/blockmachine).
- **(b) Miners provide** RPC and archive nodes (Bittensor, Ethereum, BSC) behind gateways `rpc.blockmachine.io` etc. Users are "billed only on success".
- **(c) Verification** (VERIFIED, blockmachine-validator README):
  - Validators read gateway traffic logs from public S3.
  - A verification loop samples served queries and **re-executes them against reference nodes at the same block**. "A confirmed hash mismatch ... results in a permanent coldkey ban". The top-level README says responses are "checked with Merkle proofs".
  - Weight = CU_served x target_usd_per_cu, as a share of the 41% miner pool.
  - Burn only when there is no traffic.
  - Gateway auth via a hotkey challenge (auth.taostats.io).
- **(d) Revenue:** UNKNOWN. The website has a "Buybacks" nav link with no figures read.
- **(e) Token link:** "Buybacks" is mentioned on the site, details UNKNOWN.
- **(f)** em share 0.72% (rank 34). VERIFIED on chain, 2026-11-23.

## SN110 Green Compute (renewable-powered RTX 4090/5090 rental)

- **(a) netuid 110.** VERIFIED on chain (name only, no repo in identity).
- **(b)** RTX 4090 from $0.40/GPU-h, 5090 from $0.70/GPU-h, OpenAI-compatible API. Miners must prove clean power via a carbon registry and hardware-location proofs (CLAIMED, https://www.green-compute.com/, 2026-11-23). Validator mechanics UNKNOWN; no public repo.
- **(d)** CLAIMED on its own roadmap: "$82,000 in profitable revenue in the first month" (milestone dated June 2026).
- **(e)** CLAIMED: an "$8,200 (37 TAO) buyback using 10% of contract revenue, locked in treasury", with buyback receipts promised.
- **(f)** em share 0.00% at the sampled block, moving-price share 2.03%, price rank 13. VERIFIED on chain, 2026-11-23.

## SN128 ByteLeap (cloud VMs)

- **(a) netuid 128.** VERIFIED on chain.
- **(b)** Workers provide CPU/GPU (A100/H100/H200/B200 plus consumer cards) with VFIO passthrough for libvirt VMs. Score = 100% lease revenue x availability multiplier (169-hour window). VERIFIED: miner README.
- **(c)** "Challenges target only unleased workers": **CPU/GPU matrix-multiplication benchmarks** (VERIFIED, worker README). Exact protocol not read: UNKNOWN.
- **(d)/(e)** UNKNOWN.
- **(f)** em share 0.04%. VERIFIED on chain, 2026-11-23.

## SN103 Terza Inference (model API marketplace) and SN96 Verathos (verifiable inference)

- **Terza (103), VERIFIED README:**
  - Miners expose a public HTTPS endpoint proxying to "an upstream that serves the models" and set per-token prices.
  - Admission requires an invite code and a hotkey-signed challenge (origin/account/hotkey/nonce/expiry checks).
  - INFERENCE: the miner may itself be a reseller of any upstream, so there is no hardware verification. Revenue UNKNOWN.
- **Verathos (96), VERIFIED README:**
  - "responses carry proof metadata and operators face unpredictable audits of execution and available capacity".
  - The subnet moved to "Verathos Decide" on 2026-10-15, a new repo not read.
  - Revenue UNKNOWN.

## SN26 Pocket (agent harness competition; "every agent has its own cloud computer")

- **(a) netuid 26.** VERIFIED on chain.
- **(b)** Miners submit **source code only** (an agent "Harness") in 2-week winner-take-all rounds. "There is no compute to rent and nothing to keep online: the validator builds and runs your Harness in its own sandbox." The cloud computer is the product, run by the operator, not miner-supplied infrastructure. VERIFIED: README.
- **(c)** Commit-reveal on chain. Task set derived from the cutoff block hash. Eligibility gate plus "trust errands", scored on fact-task pass rate.
- **(d)/(e)** UNKNOWN.
- **(f)** em share 2.13% (rank 17). VERIFIED on chain, 2026-11-23.

## SN62 Ridges (coding agents)

- **(a) netuid 62.** VERIFIED on chain.
- **(b)/(c)** Miners submit agent code. "Validators pull submitted code and run it on benchmark problems"; the top agent earns. The miner toolkit runs Harbor tasks; inference via OpenRouter/Targon/Chutes. VERIFIED: README. Not live infrastructure.
- **(d)/(e)** UNKNOWN (not researched further; out of the live-infrastructure focus).
- **(f)** em share 0.69% (rank 35). VERIFIED on chain, 2026-11-23.

## Not on chain under their names (2026-11-23)

- **Autoppia** (was SN36; "Infinite Web Arena", web agents) and **WebGenie** (was SN54; prompt-to-website): no on-chain identity names them. SN36 = Weir, SN54 = Yanez. Secondary pages still describe the old mappings: RootData/Grafa for WebGenie SN54, learnbittensor/subnetalpha for Autoppia SN36.
- **Neural Internet / NI Compute** (was SN27): SN27 = Komms. No 2026 deregistration announcement found. UNKNOWN whether NI moved or ended.
- I found no subnet whose miners host arbitrary third-party websites, other than ms.computer (SN24). Search "bittensor subnet hosting/VPS/sandbox" surfaced only KubeTEE, Cathedral and ms.computer.

## Verification-technique summary (VERIFIED unless marked)

| Technique | Where seen |
|---|---|
| Seeded matmul with commit-then-reveal-rows + timing | Weir SN36 (open source); Lium SN51 (encrypted challenge via closed .so, sealed results, CC/SM model check); ByteLeap SN128 (matmul benchmark, protocol not read) |
| TEE attestation (TDX/SNP quote + NVIDIA CC GPU/NVSwitch tokens + nonce) | Targon SN4 (verified by operator's central "tower", node IP sent along); Chutes SN64 (TDX + NVIDIA, golden measurements, LUKS key release, cosign); Cathedral SN94 (SNP/TDX bound to in-guest TLS key); Lium (optional TDX path); KubeTEE (planned, not in weight path) |
| Reference re-execution of served responses | Blockmachine SN19 (sampled RPC queries vs reference nodes, permanent coldkey ban) |
| Synchronized synthetic jobs + trusted-miner cross-check + collateral slashing | ComputeHorde SN12 |
| Ping/pin availability + replica family diversity (no storage proof in weight) | Hippius SN75 |
| Anti-relay | Lium code admits relay to a real host passes (chassis-binding not done); Targon sends node IP to tower (INFERENCE: IP binding); Cathedral binds attestation to the live HTTPS key; Weir relies on timing only (INFERENCE) |

## Not verified / limits

- Emission shares are a single-block snapshot. They are not averaged.
- No burn or buyback transaction was checked on chain.
- Revenue figures other than Chutes' DefiLlama series (which ends 2026-09-06) are all claims.
- Closed components were not inspected: the Chutes TEE verifier, Targon's tower, and Lium's .so.
- Validator repos not read: Weir (only the shared challenge file), Cathedral (`cathedral-validator`), Hippius off-chain workers, ms.computer.

# Part 2

## Part 2 — Launching a subnet now (chain read 2026-11-23 ~06:15Z, finney block ~9,567,530, runtime spec 493)

Method. All numbers below come from read-only storage queries against finney (bittensor SDK 10.5.0, `/home/dev/work/sn15-oro/.venv`), checked against the subtensor source at tag `v493` (commit 8b407e40, 2026-11-20). That tag matches the live `spec_version` 493. `main` is already at 494. The raw per-subnet snapshot is in `/home/dev/work/jm-subnet-research/notes/chain_snapshot_20261123.json`. Source checkout: `/home/dev/work/jm-subnet-research/ref/subtensor-v493`. The older checkout the brief mentioned (`reg-dashboard/ref/subtensor`) does not exist on this box.

**The official docs disagree with the chain on several parameters.** bittensor.com/docs/guides/subnets (fetched 2026-11-23) gives a 1,000 TAO minimum lock, a 100,800-block reduction interval, a 7,200-block rate limit and 6-month immunity. Those are the runtime's genesis constants (`runtime/src/lib.rs` L1047-1052). Governance has since changed the live storage values, and the live values are what the code actually applies. The docs also say the owner needs the normal stake threshold to set weights, but v493 code exempts the owner hotkey (see 2.6). Use the chain values below.

### 2.1 Registration cost — VERIFIED (chain + source)
- **Current lock cost: τ273.47** at block 9,567,530 (`get_subnet_burn_cost`). At the chain oracle price this is about $52k. The oracle reads `TaoUsdPrice` = 190.63 USD/TAO, 1e9-scaled per `gamma.rs` `gamma_for_alpha`. The scaling is INFERENCE from code, though it is a plausible price.
- Formula (`coinbase/root.rs::get_network_lock_cost`): `cost = max(min_lock, 2·last_lock − last_lock·(blocks_since_last_reg / I))`. Here `I = NetworkLockReductionInterval × (block_emission/1 TAO)`, which is 28,800 × 0.5 = **14,400 blocks (≈2 days)** after the halving.
  - In other words, the price doubles at each registration, then decays linearly to the floor within about 4 days.
  - Live values: `NetworkLastLockCost` 209.82 TAO; last registration block 9,557,498 (2026-11-21 ~20:51Z); `NetworkMinLockCost` **1 TAO**.
  - Check: 2·209.82 − 209.82·10,041/14,400 = 273.5, which matches the SDK value.
- **Rate limit: one registration network-wide per `NetworkRateLimit` = 10,800 blocks (≈36 h).** It is keyed on the global last-lock block (`utils/rate_limiting.rs` L89). The next slot opens around block 9,568,298 (≈2026-11-23 08:45Z, estimated at 12 s/block). The price at that moment would be about τ262, which is 1.25 × 209.82.
- **The lock is NOT refundable for new subnets.** The whole lock becomes the pool's TAO reserve, and the pool's alpha is sized at the median subnet alpha price (`subnets/subnet.rs` L470-490). The owner gets **no alpha** for it (`SubnetAlphaOut` = 0). On dissolution, the TAO reserve is paid pro-rata to alpha holders. An owner refund applies only to subnets registered before `NetworkRegistrationStartBlock` = 6,573,966 (`staking/remove_stake.rs` L610-665). The owner gets money back only through owner-cut alpha.
- **Recent lock history** (from `SubnetLocked` + `NetworkRegisteredAt`; dates estimated at 12 s/block):

| date (UTC) | netuid | lock τ |
|---|---|---|
| 2026-11-21 | 57 | 209.82 |
| 2026-11-20 | 84 | 167.86 |
| 2026-11-18 | 109 | 134.29 |
| 2026-11-17 | 113 | 107.43 |
| 2026-11-15 | 26 | 85.94 |
| 2026-11-13 | 47 | 85.94 |
| 2026-11-11 | 35 | 85.94 |
| 2026-11-09 | 78 | 85.94 |
| 2026-11-06 | 99 | 252.78 |
| 2026-11-02 | 36 | 235.20 |
| 2026-10-30 | 16 | 226.54 |
| 2026-10-26 | 70 | 224.64 |
| 2026-10-20 | 103 | 434.68 |
| 2026-10-15 | 86 | 493.99 |
| 2026-10-09 | 92 | 884.38 |
| 2026-10-04 | 116 | 653.02 |
| 2026-09-26 | 82 | 628.71 |
| 2026-07-14 | 90 | 1002.99 |
| 2026-05-08 | 69 | 2632.76 |

  INFERENCE: since 2026-11-09, every slot has been taken at the first block the rate limit allowed.
  - While the slots were 48 h apart, the price stayed flat at 85.94, because decaying over 2·I returns exactly to the previous lock.
  - Since about 11-17 the slots are 36 h apart, and each registration costs 1.25× the previous one.
  - The pattern suggests a queue of registrants sniping each slot. Expect roughly 260 → 330 → 410 TAO for the next slots if that continues.
- Registration queue: `NetworkRegistrationQueue` = [] and `DissolveCleanupQueue` = []. When pruning is needed, a registration is escrowed and completes after the pruned subnet's cleanup finishes (`subnet.rs` L282-325).

### 2.2 Subnet cap, pruning, immunity, activation — VERIFIED (chain + source)
- `SubnetLimit` = **128** non-root subnets, and `TotalNetworks` = 129 including root, so the chain is **full**. Every new registration therefore deregisters someone.
  - A 2026-07-27 commit is titled "release v440: emission gate, subnet limit 256", but the live storage says 128.
- **Pruning rule** (`root.rs::get_network_to_prune`): among non-immune subnets, the one with the **lowest `SubnetMovingPrice`** (the EMA alpha price) is removed. Ties go to the earliest registration. There is no activity test.
  - Current lowest non-immune EMA prices: netuid 7 (0.00187), 55 (0.00207), 66 (0.00213), 40 (0.00216), 98, 72 (~0.00226).
- **Network immunity: `NetworkImmunityPeriod` = 432,000 blocks ≈ 60 days.** The docs say 6 months; that is the genesis default. 17 of the 128 subnets are currently immune. If every subnet is immune, registration fails with `SubnetLimitReached`.
- **Activation:** `StartCallDelay` = **0**, so the owner can call `start_call` immediately. Emission starts only after `start_call` (`FirstEmissionBlockNumber`). It also requires `SubtokenEnabled` and the subnet's `NetworkRegistrationAllowed` = true (`subnet_emissions.rs::get_subnets_to_emit_to`).
- Netuids are reused. A pruned subnet's stakers are paid out pro-rata from its TAO reserve.
- **Ownership takeover:** after the subnet is **1 year** old, ownership passes to any single hotkey whose lock-conviction exceeds 18% of eligible alpha (`staking/lock.rs::change_subnet_owner_if_needed`). `OwnerCutAutoLockEnabled` can auto-lock the owner cut, which defends against this.

### 2.3 Emission model at spec 493 — VERIFIED (source + chain cross-check)
- **TAO emission share is EMA-price based, not TAO-flow based.**
  - The share comes from `get_shares` = `get_shares_price_ema`, then a `(1 − MinerBurned)` reweight, then a Hill "emission gate".
  - `get_shares_flow` (taoflow) still exists but is `#[allow(dead_code)]` and is never called (grep of v493 and main 494).
  - `NetTaoFlowEnabled` = true on chain, but it has no effect on shares.
  - Git history: "Switch subnet emissions to price-based shares" was committed 2026-06-22, the emission gate in v440 (2026-07-27), and miner-burn scaling was restored 2026-08-12. These are commit dates, not deploy dates.
  - **The memory note "emission share = EMA price (spec 484)" is still true at spec 493, but incomplete:** the miner-burn penalty and the top-32 gate were added on top.
- Steps:
  1. `share_i = EMA_price_i / Σ EMA_price` over started subnets that allow registration.
  2. Multiply by `(1 − MinerBurned_i)` and renormalise. `MinerBurned` is the fraction of miner incentive that went to owner or immune hotkeys last epoch (`run_coinbase.rs` L840-868). **A subnet that routes 100% of miner emission to the owner/burn gets zero TAO share.** On chain, 22 subnets have MinerBurned = 1 and 46 have it above 0.5.
  3. Gate: `s·1/(1+(θ/s)^h)` with **h = 3** (`EmissionGateExponent`). θ (`EmissionGateBar`) is the **32nd-largest share** (`EmissionBarRank` = 32), recomputed every 360 blocks; on chain θ = 0.00840.
  - Shares well below the 32nd subnet are suppressed roughly as (s/θ)³. In my reconstruction the top 32 subnets take 95.8% of TAO emission and the chain's per-block TAO-in totals give 96.1%. Median subnet share is about 0.013%.
- Block emission: **0.5 TAO/block** after the halving. Σ(`SubnetTaoInEmission` + `SubnetExcessTao`) = 0.5000 in the snapshot.
- **Alpha emission is not share-dependent:** every started subnet mints `alpha_out` = 1.0 alpha/block (chain read for 13 subnets). The TAO share only decides how much TAO goes into the pool or into protocol buybacks (`get_subnet_terms`). TAO in excess of the injection cap is used to buy alpha ("chain buys").
- **The EMA price of a new subnet starts at 0** and its smoothing ramps in with `blocks_since_start_call/(b + 201,600)` (`stake_utils.rs::update_moving_price`, `EMAPriceHalvingBlocks` default 4 weeks, spot clamped at 1.0). A new subnet therefore earns little TAO share for weeks.
  - Observed: netuid 26 (7 days old) gets 0.0031 τ/block (0.6%). Netuid 99 (17 days) gets 0.0125 τ/block (2.5%). Netuid 16 (24 days, EMA 0.0012) gets about 0.
- **Owner cut:** the per-subnet emission vector is `[burn, recycle, owner, validator, miner]`, with default `[0, 0, 0.18, 0.41, 0.41]` (chain `SubnetEmissionWeights`; `SubnetOwnerCut` = 11,796/65,535 = 18.0%). The owner can change it once a week within these bounds: owner ≤ 33%, burn+recycle ≤ 33%, validator ≤ 50%, miner ≥ 33% (`subnets/emission_weights.rs` L70-77). Example live vectors: SN92 [0, 0, .26, .41, .33]; SN51 [0, 0, .09, .41, .50].
  - Root's dividend is carved out of the validator slot.
  - INFERENCE: owner income ≈ 0.18 × 7,200 alpha/day × alpha price. At an alpha price of 0.008 τ (a typical young subnet) that is about τ10/day (~$2k/day) before sell-side slippage. Selling it depresses the price, which lowers both the EMA share and the pruning rank.
- **Root can switch a subnet off:** `SubnetEmissionEnabled` can be set false by root, and that subnet then gets zero TAO-side emission. VERIFIED: `subnet_emissions.rs::get_subnet_block_emissions`; SN110 and SN82 are false on 2026-11-23.
- **Low alpha price:** TAO share falls with the EMA price, the subnet becomes the pruning candidate once immunity ends, and below the top-32 bar the cubic gate pushes its TAO share toward 0.
- Gamma (new, live): `GammaEnabled` = true and 13 subnets have it on (25, 28, 37, 51, 53, 58, 75, 76, 80, 81, 94, 103, 117), with 95 deposits. Gamma is "a subnet's service credit, minted by burning its alpha and valued in US dollars" (`subnets/gamma.rs` header), spent by API-key hotkeys at services listed on the subnet. It is a native on-chain way for customers to pay a subnet, and its effect is to burn alpha.

### 2.4 Owner obligations in practice
- VERIFIED (v493 source, `lib.rs::check_weights_min_stake` and `epoch/run_epoch.rs` L763-791): **the owner hotkey may set weights regardless of stake and always holds a validator permit.** It is also exempt from the stake filter. All other validators need stake weight ≥ `StakeThreshold` = 1e12 rao = **1,000** (alpha + TAO-weighted root stake). This exemption is present in v493 (2026-11-20). When it was introduced, and whether any earlier runtime had it: UNKNOWN; the docs say the opposite.
- VERIFIED (`staking/auto_parent.rs`, called from `set_new_network_state`): at registration, **every root validator is auto-childkeyed (100%) to the owner hotkey**, unless that validator disabled auto-parent or already has children on the subnet. This lends the owner validator stake weight from day one.
- Owner-side work (INFERENCE from mechanics): run the owner validator and the validator software that third-party validators will run, attract third-party validators/stake, and keep the EMA alpha price above the bottom of the 128 by day 60. The bottom non-immune EMA price today is about 0.0019. Do not route miner emission to the owner, because that zeroes the TAO share.
- Typical minimum viable capital: the registration lock (currently about τ262-330 per slot and rising 25% per slot) plus operating costs. It is not refundable; recovery is only through the owner cut. A dollar "minimum to be viable" figure: UNKNOWN; no source.
