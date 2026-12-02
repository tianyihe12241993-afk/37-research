# AM: How new Bittensor subnets meet investors, and how the last 12 months of launches fared (2026-12-02)

Written 2026-12-02T18:11Z (`date -u`); chain head read at block 9,635,562 (2026-12-02). Facts only, no strategy.
Labels: VERIFIED (URL or chain read named), CLAIMED (a party says so about itself), INFERENCE, UNKNOWN.
Companion data: `notes/AM_new_subnets_20261202.csv`, one row per subnet *occupant* (netuid plus registration block) registered since block 7,000,000 (2025-12-03).

## Answer in 6 lines

1. Reaching the top 48 fast is common, and it does not predict survival. 42 subnets registered since 2025-12-03 have passed day 60. 32 of them were in the top 48 by TAO emission at some point within 60 days, and 17 of those 32 have since been pruned. (VERIFIED: chain, 26 archive samples.)
2. The ones that held rank after immunity have a named team or entity and a public mechanism that is running, for example Minos SN107, ORO SN15, SOMA/bitts.io SN114 and KubeTEE SN90. Fast starters that faded include Verathos (rank 6 at day 30, now 96), cascade (10, now 86) and CookingTAO (8, then 124). Ralph was #1 at day 15 and is now next in line to be pruned.
3. New subnets reach stakers through:
   - the on-chain identity, which Taostats and TAO.com read
   - the Bittensor Discord (50k members)
   - podcasts: Novelty Search, Revenue Search, Hash Rate, Bittensor Guru
   - newsletters
   - events: Exploit Montréal (~400 people, 70+ teams); Proof of Talk Paris
   None of these publishes a paid slot or an application path. Most audience sizes are UNKNOWN.
4. Money:
   - Yuma (DCG): accelerator for 20 subnets that can fund registration.
   - DSV: pays for the slot and runway in exchange for a share of owner emission.
   - Bitstarter: crowdloans in which backers buy owner alpha at 25-40% off with a 3-6 month lock.
   Other terms are not public.
5. Validator support is automatic. Every new owner hotkey is child-keyed by 30-63 validators, including OTF, Taostats, Yuma and TAO.com. kitani had 61 within about 5 hours. It costs nothing and does not separate winners from losers.
6. Investors say they want paying customers, revenue that funds buybacks, a public team, a deep pool and no owner selling. Red flags: anonymity, ~100% burn, plagiarism (Quasar). There are 0 leases on chain. 16 crowdloans (~3,426 TAO) were all alpha-sale raises.

## 1. Every subnet registered in the last ~12 months (Q1)

### Method and inputs (VERIFIED, chain)
- **Source.** Read-only queries to the archive endpoint (`bittensor.Subtensor('archive')`, SDK 10.5.0).
  - 26 full samples every 108,000 blocks (~15 days), from block 7,224,000 (2026-01-01) to 9,635,562 (2026-12-02).
  - 5 more samples back to 6,900,000 read registration data only.
  - Head cross-check: finney at block 9,635,476.
- **Maps read at each sample:**
  - `NetworkRegisteredAt`
  - `FirstEmissionBlockNumber` (start_call)
  - `SubnetMovingPrice` (the EMA used for pruning; decoded as bits/2^32)
  - `SubnetTaoInEmission`
  - `SubnetExcessTao` and `MinerBurned`, from block 8,412,000 on only
  - `NetworkImmunityPeriod`, `SubnetLimit`, timestamp
  - `SubnetTAO` (pool) at the samples used for day 30 and day 60
- **Occupant.** A (netuid, registration block) pair. An occupant counts as pruned when the next sample shows a different registration block on that netuid. The death date is therefore a ~15-day window.
- **Day 30 / day 60.** The sample nearest start_call + 216,000 / + 432,000 blocks, within ±54,000 blocks (±7.5 d). Dates come from on-chain timestamps.
- **TAO-rank.** Rank by TAO/day = (TaoIn + Excess)/1e9 × 7,200. A subnet that receives 0 TAO has no rank.
  - Before 2026-06-15 the figure excludes `SubnetExcessTao` (not read), so totals there are ~2,100-2,900 τ/day, not 3,600.
- **EMA-rank.** Rank by `SubnetMovingPrice` among all subnets.
- **Prune pos.** Rank from the bottom of EMA among non-immune subnets, using `NetworkImmunityPeriod` read at that sample. Position 1 is the next to go.
- **Immunity.** `NetworkImmunityPeriod` read 864,000 blocks (120 d) up to the 2026-10-13 sample and 432,000 (60 d) from the 2026-10-28 sample on. The exact change block was not bisected.
- **How the emission gate shows in the data.**
  - Since mid-June 2026 the top 48 by TAO-in take 97-100% of emission (0.973 at head).
  - In Jan-Mar 2026, 100-110 subnets received TAO and the top 48 took 76-81%.
  - So "top 48" means almost all emission only from about June 2026.
  - Subnets receiving any TAO: 27 at 2026-06-15, 64 at 06-30, 103 at head.

### Cohort counts (VERIFIED, chain; counting rule above)
- 67 occupants registered since block 7,000,000. 24 are pruned, 43 alive. 4 never called start_call (86 Jul occupant, pruned; 109, 57 and 131 are still young).
- 42 occupants have a day-60 sample:
  - 32 were in the TAO top 48 at some sample within 60 days; 17 of those 32 are now pruned.
  - 20 were in the top 48 at day 60 itself.
  - 34 were in the EMA top 48 at some sample within 60 days; 16 of those are now pruned.
  - 8 never reached the EMA top 48 within 60 days; 5 of those are pruned.
- 41 occupants have passed immunity end. 19 of them are pruned.
- Pruned occupants often changed their on-chain name late in life:
  - 116 (May) → "for sale"
  - 92 (Jun) "wgmi" → "Available"
  - 16 (Jun) "Fast Thinker" → "end game"
  - 103 (Aug) → "Deprecated"
  - 92 (Dec) "PharmaInvest" → "TensorClaw"
  - 47 (Jan) "EvolAI" → "GPUForge"
  - 99 (Jan) "Problems" → "Leoma"; "Leoma" also appears on 36 (Apr)
  - INFERENCE: these look like attempts to sell the slot, or slot resales.
- Not every pruned occupant was weak early:
  - 84 (May): TAO-rank 7 at day 30, 99 at day 60, pruned 11-20..11-27.
  - 116 (May): best EMA-rank 7, then prune pos 2 at immunity end.
  - 82 Compelle (Apr): TAO-rank 16 at day 30.
  - 103 (Aug): TAO-rank 27 at day 30, 73 at day 60.

### Per-occupant table: registered up to 2026-10-03, so day 60 has passed or nearly
TAO-rank / EMA-rank at day 30 and day 60. Pool τ = `SubnetTAO` at that sample, where read. Full fields are in the CSV.

| netuid | name (on chain) | registered | started | d30 TAO-rank/EMA-rank (pool) | d60 TAO-rank/EMA-rank (pool) | best TAO-rank ≤60 d | outcome |
|---|---|---|---|---|---|---|---|
| 92 | PharmaInvest | 2025-12-03 | 2025-12-23 | 54/61 (313τ) | 81/122 (601τ) | 54 | pruned 2026-05-31..2026-06-15 (last name 'TensorClaw') |
| 90 |  | 2025-12-09 | 2025-12-17 | 45/58 (392τ) | 61/84 (762τ) | 45 | pruned 2026-06-30..2026-07-15 |
| 108 | Prometheon | 2025-12-15 | 2025-12-22 | 41/65 (369τ) | 48/82 (779τ) | 41 | pruned 2026-09-13..2026-09-28 |
| 113 | TensorUSD | 2025-12-17 | 2025-12-24 | 59/74 (477τ) | 53/86 (921τ) | 39 | pruned 2026-11-12..2026-11-20 |
| 80 | OpenRoboto | 2025-12-22 | 2025-12-29 | 93/114 (106τ) | 71/76 (403τ) | 71 | alive; now TAO-rank 19, EMA-rank 22, prune pos 92/111 |
| 31 | rec4ll | 2025-12-25 | 2026-01-01 | 91/82 (109τ) | 74/92 (388τ) | 74 | alive; now TAO-rank 50, EMA-rank 61, prune pos 62/111 |
| 87 | Provenonce | 2025-12-30 | 2026-01-06 | 96/118 (59τ) | 80/96 (306τ) | 80 | alive; now TAO-rank 0 TAO, EMA-rank 98, prune pos 25/111 |
| 67 | Harnyx | 2026-01-03 | 2026-03-27 | 19/36 (742τ) | 18/35 (2049τ) | 13 | alive; now TAO-rank 70, EMA-rank 104, prune pos 19/111 |
| 109 | Reserved | 2026-01-05 | 2026-01-12 | 93/109 (129τ) | 51/76 (468τ) | 51 | pruned 2026-11-12..2026-11-20 (last name 'Finsight') |
| 38 | ChronoLLM | 2026-01-09 | 2026-01-16 | 94/124 (96τ) | 34/32 (564τ) | 34 | alive; now TAO-rank 53, EMA-rank 65, prune pos 58/111 |
| 114 | bitts.io | 2026-01-13 | 2026-01-23 | 89/50 (97τ) | 23/26 (693τ) | 23 | alive; now TAO-rank 13, EMA-rank 15, prune pos 99/111 |
| 47 | EvolAI | 2026-01-17 | 2026-01-24 | 87/95 (159τ) | 48/93 (448τ) | 48 | pruned 2026-11-12..2026-11-20 (last name 'GPUForge') |
| 15 | ORO | 2026-01-21 | 2026-02-01 | 44/17 (225τ) | 15/18 (972τ) | 15 | alive; now TAO-rank 16, EMA-rank 19, prune pos 95/111 |
| 99 | Problems | 2026-01-27 | 2026-02-02 | 86/64 (109τ) | 42/69 (436τ) | 42 | pruned 2026-06-30..2026-07-15 (last name 'Leoma') |
| 107 | Minos | 2026-02-02 | 2026-02-09 | 18/15 (449τ) | 15/27 (1372τ) | 15 | alive; now TAO-rank 10, EMA-rank 11, prune pos 101/111 |
| 126 | Attelier | 2026-02-12 | 2026-02-19 | 55/43 (152τ) | 28/50 (681τ) | 28 | alive; now TAO-rank 0 TAO, EMA-rank 75, prune pos 48/111 |
| 76 | Phylax | 2026-02-19 | 2026-02-19 | 56/41 (153τ) | 31/59 (611τ) | 31 | pruned 2026-08-29..2026-09-13 |
| 91 | cascade | 2026-02-27 | 2026-03-09 | 17/28 (715τ) | 10/20 (2610τ) | 10 | alive; now TAO-rank 86, EMA-rank 84, prune pos 39/111 |
| 96 | Verathos | 2026-03-07 | 2026-04-25 | 6/18 (1382τ) | 18/19 (2768τ) | 6 | alive; now TAO-rank 96, EMA-rank 97, prune pos 26/111 |
| 97 | Ingot | 2026-03-13 | 2026-03-13 | 2/3 (2050τ) | 2/8 (5165τ) | 2 | alive; now TAO-rank 39, EMA-rank 31, prune pos 86/111 |
| 70 | NexisGen | 2026-03-20 | 2026-03-20 | 30/55 (304τ) | 32/60 (1043τ) | 24 | pruned 2026-07-30..2026-08-14 |
| 102 | ConnitoAI | 2026-03-28 | 2026-04-03 | 12/29 (654τ) | 11/23 (2616τ) | 6 | alive; now TAO-rank 64, EMA-rank 72, prune pos 51/111 |
| 36 | Leoma | 2026-04-04 | 2026-04-04 | 25/48 (401τ) | 29/58 (1170τ) | 24 | pruned 2026-08-14..2026-08-29 |
| 78 | Umi | 2026-04-14 | 2026-04-14 | 23/41 (622τ) | 0 TAO/72 (1074τ) | 20 | pruned 2026-10-28..2026-11-12 |
| 82 | Compelle | 2026-04-22 | 2026-04-22 | 16/17 (510τ) | 25/59 (1051τ) | 16 | pruned 2026-09-13..2026-09-28 |
| 57 |  | 2026-04-27 | 2026-04-27 | 25/51 (1649τ) | 0 TAO/47 (2313τ) | 16 | pruned 2026-11-20..2026-11-27 |
| 84 |  | 2026-05-01 | 2026-05-01 | 7/19 (3523τ) | 0 TAO/108 (1782τ) | 7 | pruned 2026-11-20..2026-11-27 |
| 26 | Perturb | 2026-05-06 | 2026-05-06 | 19/39 (2819τ) | 0 TAO/52 (2908τ) | 17 | pruned 2026-11-12..2026-11-20 |
| 69 | Herald | 2026-05-08 | 2026-05-08 | 16/32 (4817τ) | 0 TAO/20 (6256τ) | 11 | alive; now TAO-rank 0 TAO, EMA-rank 63, prune pos 60/111 |
| 122 | CookingTAO | 2026-05-22 | 2026-05-22 | 8/26 (2205τ) | 0 TAO/35 (2195τ) | 8 | alive; now TAO-rank 71, EMA-rank 93, prune pos 30/111 |
| 116 | Memo | 2026-05-30 | 2026-05-30 | 0 TAO/27 (2134τ) | 0 TAO/58 (1401τ) | 8 | pruned 2026-09-28..2026-10-13 (last name 'for sale') |
| 92 | wgmi | 2026-06-07 | 2026-06-07 | 0 TAO/29 (1760τ) | 0 TAO/91 (943τ) | 14 | pruned 2026-09-28..2026-10-13 (last name 'Available') |
| 40 | Ralph | 2026-06-15 | 2026-06-15 | 0 TAO/17 (3141τ) | 37/52 (2102τ) | 1 | alive; now TAO-rank 85, EMA-rank 126, prune pos 1/111 |
| 16 | Fast Thinker | 2026-06-22 | 2026-06-22 | 0 TAO/56 (820τ) | 0 TAO/124 (507τ) | – | pruned 2026-10-28..2026-11-12 (last name 'end game') |
| 58 | Attune | 2026-06-29 | 2026-07-04 | 0 TAO/35 (996τ) | 0 TAO/30 (1076τ) | – | alive; now TAO-rank 33, EMA-rank 37, prune pos 81/111 |
| 99 | Thirty Spokes | 2026-07-07 | 2026-07-08 | 48/82 (730τ) | 0 TAO/112 (620τ) | 48 | pruned 2026-10-28..2026-11-12 |
| 90 | KubeTEE | 2026-07-14 | 2026-07-30 | 0 TAO/8 (2418τ) | 15/15 (3163τ) | 15 | alive; now TAO-rank 30, EMA-rank 24, prune pos 90/111 |
| 86 |  | 2026-07-24 | never | – | – | – | pruned 2026-10-13..2026-10-28 |
| 103 | Capcomp | 2026-08-03 | 2026-08-03 | 27/35 (795τ) | 73/123 (326τ) | 27 | pruned 2026-10-13..2026-10-28 (last name 'Deprecated') |
| 70 |  | 2026-08-12 | 2026-08-12 | 0 TAO/80 (451τ) | 80/122 (257τ) | 68 | pruned 2026-10-13..2026-10-28 |
| 36 | Epago | 2026-08-20 | 2026-09-09 | 0 TAO/121 (292τ) | – | 84 | pruned 2026-10-28..2026-11-12 (last name 'Bittensor') |
| 59 |  | 2026-08-27 | 2026-10-20 | 37/43 (775τ) | – | 37 | alive; now TAO-rank 54, EMA-rank 66, prune pos 57/111 |
| 76 | Ormas | 2026-09-05 | 2026-09-19 | 0 TAO/44 (530τ) | 0 TAO/85 (359τ) | – | alive; now TAO-rank 103, EMA-rank 89, prune pos 34/111 |
| 35 |  | 2026-09-11 | 2026-09-12 | 0 TAO/118 (431τ) | – | 86 | pruned 2026-10-28..2026-11-12 |
| 108 | ChipForge | 2026-09-20 | 2026-10-05 | 0 TAO/50 (550τ) | 0 TAO/96 | 87 | alive; now TAO-rank 0 TAO, EMA-rank 96, prune pos 27/111 |
| 82 | Noah | 2026-09-26 | 2026-10-13 | 0 TAO/6 (2238τ) | – | – | alive; now TAO-rank 0 TAO, EMA-rank 18, prune pos 96/111 |

### Registered after 2026-10-03 (still inside the 60-day window)

| netuid | name | registered | started | best TAO-rank so far | now TAO-rank / EMA-rank | pool τ now |
|---|---|---|---|---|---|---|
| 116 | Carbon | 2026-10-04 | 2026-10-04 | 19 | 21 / 25 | 1556 |
| 92 | REAX | 2026-10-09 | 2026-10-14 | 11 | 12 / 14 | 4498 |
| 86 | OnSale | 2026-10-15 | 2026-10-15 | 63 | 93 / 128 | 208 |
| 103 | Terza Inference | 2026-10-20 | 2026-10-21 | 48 | 83 / 124 | 319 |
| 70 | Fugal | 2026-10-26 | 2026-11-03 | 34 | 0 TAO / 112 | 241 |
| 16 |  | 2026-10-29 | 2026-11-03 | 75 | 90 / 127 | 109 |
| 36 | Weir | 2026-11-02 | 2026-11-04 | 25 | 34 / 38 | 1053 |
| 99 | Axonry | 2026-11-06 | 2026-11-11 | 26 | 26 / 30 | 948 |
| 78 | Sentinel | 2026-11-09 | 2026-11-30 | – | 0 TAO / 113 | 155 |
| 35 | TTedu | 2026-11-11 | 2026-11-12 | 11 | 11 / 13 | 367 |
| 47 | Optia | 2026-11-13 | 2026-11-13 | – | 0 TAO / 45 | 102 |
| 26 | Pocket | 2026-11-15 | 2026-11-16 | 24 | 25 / 29 | 635 |
| 113 | Elo | 2026-11-17 | 2026-11-18 | 28 | 28 / 33 | 328 |
| 109 |  | 2026-11-18 | not started | – | 0 TAO /  | 135 |
| 84 |  | 2026-11-20 | 2026-11-22 | – | 0 TAO / 52 | 239 |
| 57 | Roa | 2026-11-21 | not started | – | 0 TAO /  | 219 |
| 7 | Tensorader | 2026-11-23 | 2026-11-26 | 42 | 42 / 47 | 323 |
| 129 | Microtensor | 2026-11-26 | 2026-11-26 | – | 0 TAO / 46 | 208 |
| 130 |  | 2026-11-28 | 2026-11-28 | – | 0 TAO / 105 | 162 |
| 131 | Unidroid | 2026-11-30 | not started | – | 0 TAO /  | 133 |
| 132 | kitani | 2026-12-02 | 2026-12-02 | – | 0 TAO / 129 | 231 |

Pool τ at registration includes the TAO paid in by the registration lock (INFERENCE from the size: 2,000-3,500 τ for May-June 2026 registrations, ~240-320 τ for November ones), so pool size in the first weeks is not demand alone.

### Fast starters that faded (VERIFIED, chain; rank = TAO-rank)
- Verathos 96: 6 at day 30, 18 at day 60, now 96.
- cascade 91: 17 → 10 → now 86.
- Harnyx 67: 19 → 18 → now 70.
- ConnitoAI 102: 12 → 11 → now 64.
- Ingot 97: 2 → 2 → now 39.
- Herald 69: 16 → 90 → now 112.
- CookingTAO 122: 8 → 124 → now 71.
- Ralph 40: #1 at the 2026-06-30 sample (511 τ/day, EMA 0.033, 15 days after registration), 82 at day 30, 37 at day 60. Now 85 and **prune pos 1/111**.

## 2. The best and the worst: what they did before and during the first 60 days (Q2)

Selection, from the chain table above:
- **Best**: held a top-48 rank past day 60 and are still there, or are rising fast now.
- **Worst**: reached a high rank within 60 days and were then pruned or collapsed.

Owner alpha selling was **not read** (per-coldkey stake history is not cheap on the archive). It is UNKNOWN for all of them.

### Best

| subnet | chain path (TAO-rank: d30 → d60 → now) | team | product at launch | revenue / buyback | testnet / docs | labels |
|---|---|---|---|---|---|---|
| Minos SN107 (reg 2026-02-02) | 18 → 15 → **10** | Named CEO, Alfonso Ayuso (aggregator). Bitstarter incubated it "before they got their subnet" (TAO Times). | Partnership with Manifold/Targon (SN4). Miners mine by running "MinosVM via Targon". Public macOS beta on 2026-11-07, "with subnet rewards off". | none found | Incubated before the slot; testnet UNKNOWN | chain VERIFIED; team and product CLAIMED (taodaily, tao-times #53, edgex news) |
| ORO SN15 (reg 2026-01-21) | 44 → 15 → **16** | Named co-founder and CEO Shardul Bansal (ex U of Toronto; early Bittensor benchmarking 2020). Interview with Ala Shaabana (TAO Daily). | ShoppingBench agent benchmark deployed, with CLI and docs. The GitHub said emissions burned to UID 0 "while we finalize our infrastructure". Blog: "we gave away 85000 in the past 21 days". | none found. ORO token reported accepted into Y Combinator (cryptoast, read earlier) | docs.oroagents.com | chain VERIFIED. Token sites list launch 2025-10-03, which conflicts with chain reg 2026-01-21. INFERENCE: an earlier launch elsewhere or on another netuid. |
| SOMA / "bitts.io" SN114 (reg 2026-01-13) | 89 → 23 → **13** | Dendrite Holdings (Dendrite Quantum LTD, Cyprus), which also runs Ingot SN97 | MCP-server contest. SOMARIZER text-compression tool released (TAO Daily, April roundup). | none found | public README | chain VERIFIED; team CLAIMED |
| Ingot SN97 (reg 2026-03-13) | **2 → 2** → 39 | Dendrite (same as SN114) | Launched as "Albedo" (distillation), renamed Ingot (faithful FP8 compression). Published Ingot-XVII (27B in 6 GB). | none found | HF model releases | chain VERIFIED; history CLAIMED (alphasignal.ai) |
| KubeTEE SN90 (reg 2026-07-14, start 07-30) | 0 TAO at d30 (EMA-rank high) → 15 → **30** | KubeTEE AI LTD, "Pierre", who claims prior work on Targon, Chutes and Lium | LiteLLM gateway llm.kubetee.ai; confidential Kubernetes GPU clusters. README: attestation scoring is "future". | Contradictory revenue claims (note E) | public repo | chain VERIFIED; rest CLAIMED (notes B, E) |
| OpenRoboto SN80 (reg 2025-12-22) | 93 → 71 → **19** (late climber) | "OpenRoboto Core"; chain contact riccardo@openroboto.ai | VLA fine-tuning competition (π0.5, LIBERO sim). Mainnet launch announced 2026-08-06. "Shift" data platform. Alpha bridged to Base (09-17). Pilot with Vulcan Shield Hungary (Nov 2026 press release). Appeared on Novelty Search (Oct). | Pilot named; no figure | public README | chain VERIFIED; rest CLAIMED (iq.wiki, cryptobriefing, webdisclosure) |
| REAX SN92 (reg 2026-10-09; young) | 28 → (d60 not yet) → **12** | German operator, productivity-boost.com Betriebs UG & Co. KG | "Decision Models" API, euro-billed; admission "not yet open" | none | public repo | chain VERIFIED; rest CLAIMED (note E) |
| Carbon SN116 (reg 2026-10-04; young) | EMA-rank 8-14 from week 2 but **0 TAO** until the 11-27 sample → d60 21 → **21** | Carbon Physics, Inc. Won Bitstarter's Pitchtensor live raise at Exploit (09-28/29). | Physics-surrogate recipe KOTH. README: "Paid demand… still unproven"; buyback "planned but not yet implemented". | none | public README | chain VERIFIED; why TAO-in was 0 for ~6 weeks UNKNOWN; rest CLAIMED |

Common traits (INFERENCE from these 8):
- 6 of 8 have a named person or legal entity.
- All 8 had a public mechanism or repo running from the start.
- None has a verified revenue figure.
- The two strongest long-run holders (Minos, ORO) went through an incubator or programme and an interview circuit (Bitstarter; Ala Shaabana / TAO Daily) before or at launch.

### Worst

| subnet | chain path | team | what they did | labels |
|---|---|---|---|---|
| Ralph SN40 (reg 2026-06-15) | **#1** at the 06-30 sample (511 τ/day, EMA 0.033), EMA-rank 17 at d30, TAO-rank 37 at d60. Now TAO-rank 85, EMA-rank 126, **prune pos 1/111** (next to be pruned). | RalphLabs AI, which "has not publicly named its team members" | v1 training-recipe subnet (Ralph-1, 254M); pivot to model compression in Aug 2026. Team "permanently locked all of its SN40 alpha" in July 2026. No revenue claim. | chain VERIFIED; rest CLAIMED (subnetalpha.ai) |
| SN84 (reg 2026-05-01) | TAO-rank **7** at d30 (EMA-rank 19) → 0 TAO at d60 (EMA-rank 108). Pruned 11-20..11-27. | No on-chain identity at the d30, mid-life or last sample | nothing public found | chain VERIFIED; web UNKNOWN |
| SN116 (reg 2026-05-30) | best EMA-rank 7 and TAO-rank 8 within 60 d → EMA-rank 58 at d60 → prune pos 2/113 at immunity end. Pruned 09-28..10-13. | No identity at the first sample; mid-life identity "Memo"; last identity "**for sale**" | nothing public found | chain VERIFIED |
| Capcomp SN103 (reg 2026-08-03) | TAO-rank 27 at d30 → 73 at d60 (EMA-rank 123). Pruned 10-13..10-28, likely right after immunity was cut to 60 days. | Mid-life identity "Capcomp", capcomp.ai, "Capability Composition Subnet"; last identity "**Deprecated**" | — | chain VERIFIED |
| CookingTAO SN122 (reg 2026-05-22) | TAO-rank 8 at d30 → 0 TAO at d60 → now 71 (EMA-rank 93) | Anonymous; "incubated by Lamida Global" | Mining-as-a-service marketplace; whitepaper late June 2026 | chain VERIFIED; rest CLAIMED (subnetalpha.ai) |

Other notes:
- The SN103 slot held earlier by a 2025 registrant (block 5,515,448) was pruned 07-30..08-14. INFERENCE: that earlier occupant was Djinn, which crowdfunded 600 TAO in Jan 2026; not verified.
- ChipForge SN108 (TATSU) never received TAO in its first 60 days (EMA-rank 50 → 96) and is still alive at prune pos 27/111.

Common traits (INFERENCE from these 5):
- 3 of 5 (SN84, SN116, SN103) had no on-chain identity at their first sample after registration.
- Several used the identity field late to advertise the slot ("for sale", "Available", "end game").
- A high early rank came with no product or team signal and did not hold.

## 3. Where a new subnet meets TAO stakers (Q3)

| channel | how a new team gets on | cost | audience (public figure) | label |
|---|---|---|---|---|
| On-chain identity (`set_subnet_identity`: name, repo, contact, url, discord, description, logo, additional) | Owner coldkey sets it at registration or later. Taostats reads it straight from chain ("This is how Taostats shows your name, logo, and links"); `logo_url` must be a raw image URL. | tx fee only | every explorer | VERIFIED (taostats owner guide, reviewed 2026-12-01) |
| Taostats subnet page | Automatic from chain identity. No listing form or "verified" badge found. | 0 | UNKNOWN | VERIFIED (guide) / badge UNKNOWN |
| TAO.com app (ex-TAO.app / Latent; Bittensor Guru validator joined Tensora → "TAO.com") | Email support@TAO.com to claim the profile; verification by DM from the Discord user listed as owner "in the official Bittensor Discord channel for the subnet", or via the subnet's X account listed on chain. Then CMS access; category tags by request. "must not make false claims". | none stated | UNKNOWN | VERIFIED (support.tao.com claim page) |
| Bittensor Discord (official server) | Per-subnet channels exist (moderators point users to a channel and a "get the subnet role" channel). No published procedure for obtaining a channel was found. | UNKNOWN | 50,055 members, 4,925 online (discord.com server page, read 2026-12-02) | member count VERIFIED; process UNKNOWN |
| Novelty Search (OTF / const, streamed on the Bittensor Discord; X Space) | Episodes 2026: E067 Chutes (Feb), E070 Covenant (Mar), SN107 Minos edition, SN80 OpenRoboto (Oct), E097 (late Nov: "paying customers and thinner alpha pools"). Guests are established subnets; no application path published. | 0 | UNKNOWN | VERIFIED episodes (TAO Daily); selection UNKNOWN |
| Revenue Search: Inside Bittensor (DSV Fund: Mark Creaser, Siam Kidd) | "Subnet Session" interviews (e.g. SN122 Bitrecs, SN48, SN103 Djinn, SN91 Tensorprox, SN78 Vocence). Format questions revenue claims. No booking path published; DSV contact is @dsvfund / email. | 0 | UNKNOWN | VERIFIED (Apple/Audible listings) |
| Bittensor Guru (Keith Singery) | Weekly long-form with subnet builders; now refocused on TAO.com's subnet-evaluations team. No booking path; Keith is on Bitstarter's advisory panel. | 0 | UNKNOWN | VERIFIED (podcast listing; bitstarter.ai panel) |
| Hash Rate (Mark Jeffrey) / TAO Daily / TAO Times / Subnet Edge / Bittensor Daily (1t1b.ai Discord digest) / A Bittensor Journey | Editorial coverage; TAO Daily runs "OUTsider INsights", subnet explainers. No paid-placement terms found. | UNKNOWN | UNKNOWN | VERIFIED existence; terms UNKNOWN |
| Exploit Summit (Bittensor Commons, Montréal, 2026-09-28/29) | Speaker proposals by email, sponsorships open; Bitstarter "Pitchtensor" live raise on stage (Carbon won). 2027 edition not announced. | tickets from $100; sponsorship price UNKNOWN | ~400 attendees, 70+ subnet teams (organiser release 2026-10-06) | VERIFIED (newsfile releases, luma) |
| Proof of Talk, Paris (Louvre), 2026-06-02/03 — Bittensor track on the Taostats stage | "Proof of Pitch – Bittensor Track, live crowdfunding with Bitstarter" (const, Chris Zacharia). 2025 Bittensor-track winner: Synth. | UNKNOWN | UNKNOWN | VERIFIED (proofoftalk.io session page) |
| Breakout (pre-Exploit, San Francisco) | ticketed meetup | $99 | UNKNOWN | VERIFIED (luma) |
| X Spaces | Ad-hoc: joint X Space + Discord sessions (e.g. SN64 2026-02-05), "Subnet Summer" Spaces (TAO Times). No recurring open-pitch series found. | 0 | UNKNOWN | VERIFIED examples; no schedule |
| Bitstarter crowdloan page (app.bitstarter.ai) | Apply / "Contact us"; screened by "Bittensor core team members, veteran builders, and top-tier VCs". | UNKNOWN fee | 200+ contributors over its first 5 raises (Avark case study) | VERIFIED (site) |

## 4. Funds, accelerators, incubators; validator support (Q4)

| who | status (latest seen) | what they offer / ask | how to apply | label |
|---|---|---|---|---|
| Yuma (DCG subsidiary) accelerator | Active. Pulse2 report (2026-09-15): 20 accelerated subnets; cohort market cap +134% in 2026. Named cohort companies include RedTeam/Innerworks, Bitsec/Sentios, Score/Manako, Yanez. Yuma also runs funds (Composite, Large Cap, Total Market Fund, launched 2026-06-25) and a validator with $200M+ stake. | yumaai.com/accelerator: "Capital & Registration: funding ... including the cost of registering it on Bittensor", go-to-market, partner intros, technical advisory, events. One profile describes equity-style partnerships; exact terms not published. | "Talk to Yuma" contact form only; no public cohort application found. | VERIFIED page text; terms UNKNOWN |
| DSV Fund (Mark Creaser, Siam Kidd) | Active. First incubator deal Leadpoet SN71 (2025-10-14). Many OTC alpha deals ($50-200K reported: Synth, Sportstensor, Hippius, Vericore, Vidaio, Bitcast). Runs the Revenue Search podcast. | Funds the registration slot and runway; takes a share of owner-key emissions. Stated criterion: "clear real-world utility and a path to revenue". | X @dsvfund or mark@dsvfund.com | VERIFIED (DSV posts/press); deal sizes CLAIMED |
| Bitstarter (Chris Zacharia, UK) | Active. Crowdloan launchpad plus ML incubator "backed by Jacob Steeves"; advisory panel includes Rob Greer (Stillcore), Keith Singery (Bittensor Guru), Cameron Fairchild (Latent). Incubated Minos SN107 before it got its slot (TAO Times). Ran Pitchtensor (Exploit, Carbon won) and Proof of Pitch (Louvre). | Crowdloan backers buy owner alpha at a discount: 25% off with a 3-month lock, 40% off with a 6-month lock. Early raises: 2,000+ TAO, 5 projects, 200+ contributors. Fee UNKNOWN. | app.bitstarter.ai "Apply"/"Contact us"; screened by "Bittensor core team members, veteran builders, and top-tier VCs". | VERIFIED site; fee UNKNOWN |
| Stillcore Capital (Mark Jeffrey, Rob Greer, Jason Calacanis) | Fund investing in TAO/alpha; incubation mentioned but no programme page found. | UNKNOWN | UNKNOWN | INFERENCE / UNKNOWN |
| Unsupervised Capital (Crucible Labs) | Liquid fund. Named "potential investor of up to 1,000 TAO" in the OTF + HackQuest Subnet Ideathon (ended 2026-02-25; ~$23K prizes; winners entered the Bitstarter accelerator). No 2026-H2 Ideathon found. | UNKNOWN beyond the Ideathon | via hackathon only | VERIFIED (HackQuest page) |
| General Tensor (ex General TAO Ventures) | Raised $5M (2026-03-11). Its validator parents 8 of 29 new owner hotkeys. | UNKNOWN | UNKNOWN | VERIFIED raise |
| tao5 / dao5 | Incubator since Dec 2024; validator parents 12 of 29 new owners (kitani included). | UNKNOWN | UNKNOWN | VERIFIED existence |
| "TAO Ventures" | Not found under that name. | | | UNKNOWN |

**Validators and child keys (chain, VERIFIED).** Read on finney at block 9,635,476 (2026-12-02): `ParentKeys(owner_hotkey, netuid)` for all 29 subnets registered in the last ~6.5 months.
- Every one has 30-63 parent validators, almost all at proportion 1.0.
- Counts of the 29 by parent: Openτensor Foundaτion 26, Taostats 25, BinanceStaking 25, TAO.com 24, Bitstarter.ai 24, Yuma 23, Rizzo 21, Crucible Labs 20, Kraken 15, Datura 13, tao5 12, General Tensor 8.
- SN132 kitani registered at block 9,633,939, about 5 hours before the read, and already had 61 parents.
- The count does not separate winners from losers. REAX has 60 parents and Ralph 42. ChipForge has 52 and KubeTEE 30.
- INFERENCE: large validators child-key new owner hotkeys by routine, probably with automation. An owner gets validator weight without asking, and it buys no stake or price. Docs describe child keys as an opt-in btcli action; no rule forcing it was found.

## 5. What investors and analysts say they look for (Q5)

Quotes, VERIFIED at source unless marked otherwise:
- FalconX, "State of Bittensor" (2026-05-13):
  - 21.3% of TAO is staked into subnets.
  - 67 of 128 subnets burned at least 99% of miner emission (04-16).
  - "most participants are likely not confident enough in the subnets yet".
  - Only 9 subnets had more than 1,000 traders.
  - Chutes and Lium put revenue into buybacks. Covenant sold all its tokens in April.
- kafka (Substack, 2026-03-17): five questions, covering product, flow, team, flywheel and exit. "Validator count = Board quality".
- 0xJeff (2026-03-19): owner selling is "akin to teams dumping". Under 0.5% of TAO in the pool is a red flag. Thin pools are "exit liquidity".
- Own Your Mind (buttondown, updated 2026-10-20): "Anonymous teams with no public presence are a red flag". Check the owner coldkey on taostats. Owners may take up to 33% since Oct 2026.
- TAO Daily (2025-09-03): team, narrative, users, revenue, backers.
- SubConnect Revenue Index (Aug 2026, via Crypto Briefing 2026-09-21):
  - 24 subnets earn $28-35M a year combined.
  - 14 run buybacks.
  - Revenue covers about 9-12% of emissions.
- const (2026-07-08): weekly emission pause for subnets with no miner distribution or no working code. Taostats counted more than 50 affected (Hackernoon).
- Novelty Search E097 recap (TAO Daily, 2026-11-28): "paying customers and thinner alpha pools". The gate widened from 32 to 48.

Red flags named in these sources:
- anonymous team
- owner selling alpha
- burning ~100% of miner emission (no live mechanism)
- thin pool
- revenue claims that cannot be checked
- copied code or plagiarism

Case: Quasar SN24 (Aug 2026). A plagiarism audit was followed by about −75% in hours and the owner being ousted. Its legitimacy had rested on DSV and const being backers.

Also seen:
- Hotfix of 2026-05-08: owners receive zero alpha at registration (tao.media). INFERENCE: this removes the free owner bag at launch.
- Emission-taper proposal for idle subnets (2026-09-27): discussion only.

## 6. Crowdloans and leasing in practice (Q6, market side)

Chain, finney block 9,635,460 (VERIFIED):
- `SubnetLeases` holds 0 entries, so no subnet is leased today.
- `Crowdloan.Crowdloans` holds 16 entries, all finalized. None carries a `register_leased_network` call; all transfer to a target address. None of the targets owns a subnet now. The total raised is about 3,426 TAO.

| crowdloan id | end (approx.) | TAO / contributors | matched public campaign | label |
|---|---|---|---|---|
| #2 | 2025-11-29 | 440 / 104 | AlphaCore SN66 (Bitstarter livestream pitch 11-21; "104 contributors") | match INFERENCE |
| #3+#4 | 2026-01-07 | ~400 / 66 | Quasar SN24 ("400 TAO, 66 backers") | match INFERENCE |
| #5-7 | 2026-01-30 | 600 / 35 | Djinn SN103 ("600 TAO in 51 minutes, 35 participants"; bi-weekly alpha distributions from 2026-02-02) | match INFERENCE |
| #8-9 | 2026-02-20 | 220 / 13 | Handshake58 | INFERENCE |
| #10-12 | 2026-03-27 | 400 / 18 | unknown | UNKNOWN |
| #13, #14 (same creator) | 2026-06-10, 06-26 | 525 / 47, 300 / 28 | possibly Proof of Pitch (Louvre 06-02/03) and AdTAO | INFERENCE |
| #15 | 2026-10-06 | 500 / 24 | possibly Pitchtensor at Exploit, won by Carbon (SN116 registered 10-04, 500 TAO target) | INFERENCE |

One creator address created #5-12. INFERENCE: it is the Bitstarter operator.

How they were marketed:
- a live pitch or livestream (AlphaCore; Pitchtensor on stage at Exploit; Proof of Pitch at the Louvre)
- X threads announcing the fill speed ("51 minutes")
- discount and lock terms (25% off with a 3-month lock, 40% off with a 6-month lock)
- the backers' names (Quasar)

Outcome:
- Quasar collapsed (Aug 2026).
- Djinn: not verified whether it is the SN103 occupant pruned in October.
- Carbon is top-21 by TAO emission today.

## Not verified

- **Owner alpha selling.** Not read for any subnet, best or worst.
- **Sampling resolution.** Day-30 and day-60 values come from 15-day archive samples (±7.5 days), not daily data. A spike between samples, such as Ralph's #1, may be over- or under-stated. Death dates are ~15-day windows.
- **Missing inputs before mid-June.**
  - Before 2026-06-15, TAO/day excludes `SubnetExcessTao` and `MinerBurned` (not read for older samples).
  - The 6 samples below 7,224,000 read registration data only.
- **Immunity.** The block at which `NetworkImmunityPeriod` fell from 864,000 to 432,000 lies between the 10-13 and 10-28 samples; it was not bisected.
- **Zero TAO-in.** Why some subnets with a top-20 EMA got 0 TAO-in for weeks is UNKNOWN. Examples: Carbon from 10-13 to 11-12; Noah throughout, where `SubnetEmissionEnabled` reads false now.
- **Identities of unnamed pruned occupants** (84, 57, 70-Aug, 86, 35, 90-Dec) were blank at every sample read. Who ran them is UNKNOWN.
- **Djinn.** That Djinn was the pre-Aug SN103 occupant is INFERENCE.
- **Crowdloans.** All crowdloan-to-project matches are INFERENCE, made on date, amount and contributor count.
- **Team, product and revenue claims** come from project sites, aggregators (subnetalpha.ai) and newsletters. They are CLAIMED, not audited.
  - Minos CEO name, ORO's YC acceptance and the ORO launch-date conflict are single-source.
- **Audience sizes** of the podcasts, newsletters, TAO.com and Taostats are UNKNOWN. Only the Discord member count and the Exploit attendance are published.
- **Programme terms.** Yuma accelerator terms, the DSV emission share, the Bitstarter fee and Stillcore's programme are not published. The 2027 events calendar was not found.
- **How validators decide to child-key new owners** (automation or policy) is INFERENCE. Only the outcome is VERIFIED on chain.
- **Investor quotes** were read from the outlets named. Their claims about the market (e.g. revenue index figures) were not re-derived.

## Sources

Chain (read-only):
- Archive endpoint via `bittensor.Subtensor('archive')`, SDK 10.5.0, blocks 6,900,000-9,635,562.
- Finney blocks 9,635,460 (leases, crowdloans) and 9,635,476 (identities, pools, owners, `ParentKeys`).
- Scratch scripts and raw JSON are in the session scratchpad (not kept).
- Earlier snapshots: `notes/chain_snapshot_20261123.json`, `notes/chain_identities_20261123.json`.

Web (read 2026-12-01/02):
- taostats owner guide; support.tao.com profile-claim page; discord.com Bittensor server page.
- taodaily.io: Novelty Search recaps (E067, E070, E097), Minos/Manifold, ORO/Ala Shaabana, SOMA, Djinn breakdown, ecosystem highlights.
- tao-times.beehiiv.com #52, #53.
- Podcast listings: Revenue Search (Apple, Audible), Bittensor Guru.
- Events: Exploit Summit newsfile releases and luma pages; proofoftalk.io (Proof of Pitch); Breakout on luma.
- Funds and programmes:
  - yumaai.com/accelerator.html; Yuma pulse2 report (2026-09-15)
  - DSV Fund posts (Leadpoet incubation, 2025-10-14)
  - bitstarter.ai and app.bitstarter.ai
  - hackquest.io Bittensor Subnet Ideathon
  - General Tensor raise (2026-03-11)
- Investor and analyst writing:
  - falconx.io "State of Bittensor" (2026-05-13)
  - kafka Substack (2026-03-17); 0xJeff (2026-03-19)
  - buttondown.com/ownyourmind (updated 2026-10-20)
  - Crypto Briefing on the SubConnect Revenue Index (2026-09-21)
  - Hackernoon on const's emission pause (2026-07-08)
  - tao.media on the 2026-05-08 hotfix
  - theblock.co on Yuma's State of Bittensor (2026-03-05)
- Subnet pages:
  - subnetalpha.ai pages for Ralph, CookingTAO, Minos, ORO, Verathos
  - alphasignal.ai (Ingot-XVII)
  - iq.wiki, cryptobriefing.com and webdisclosure.com (OpenRoboto)
  - github.com: ORO-AI/oro, DendriteHQ/SOMA, verathos-ai/verathos, openroboto-ai
- Local notes: `notes/E_recent_subnets_20261201.md` (team and product lines for REAX, Carbon, KubeTEE, Weir, TTedu and others), `notes/D_refresh_20261201.md`, `notes/B_landscape.md`.
