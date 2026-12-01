# Bittensor subnet development flow, idea to stable mainnet (state as of 2026-12-01)

Scope: official steps and tooling, costs and parameters, how code-competition subnets are built, first-weeks failure modes, validator expectations, timelines. Written for planning phases and go/no-go gates for our subnet: miners submit agent-skill security-scanner containers, and validators run them offline on hidden test sets.

Tagging:
- **[VERIFIED]**: I fetched and read the primary page.
- **[CLAIMED]**: secondary source or search snippet only.
- **[ON-CHAIN]**: my own read of Finney/testnet state with `btcli` 11.3.0 at 2026-12-01 12:53Z. These are primary data. The URL attached is where to cross-check, not where the number came from.

Method caveat: WebFetch returns a small-model summary of each page, not the raw text. Numbers marked [VERIFIED] were quoted by that summarizer. Where the stakes are high (lock cost, rate limits, immunity), re-read the raw markdown before acting on them.

**Big picture change in 2025-2026.** The official docs moved, SDK v11 removed the networking stack, the subnet template was archived, and emission rules changed three times. They went from price-based (dTAO, Feb 2025) to net-flow "Taoflow" (Nov 2025), then back to price-based with a miner-burn penalty and an emission gate (July 2026). Any guide dated before July 2026 is partly stale.

---

## Q1. Official steps and tools (local chain, testnet, mainnet; btcli, SDK, templates)

### Takeaway
The official docs now live at bittensor.com/docs; the old docs.learnbittensor.org URLs return 301 redirects there. The current stack is **bittensor 11.x**, which bundles btcli and has **no Axon/Dendrite/Synapse**: subnets bring their own HTTP server and client and sign requests with `bt.http_auth`. The old `bittensor-subnet-template` is **archived and does not work with v11**. The official flow is:
1. Run a local chain in Docker (fast blocks).
2. Move to testnet (subnet registration there cost τ1 today).
3. On mainnet, run `query subnet-registration-cost`, then `tx register-subnet --dry-run`, then `tx register-subnet`, then `tx start-call`, then set identity and hyperparameters.

### Cited Findings

**Docs location and index**
- `https://docs.learnbittensor.org/subnets/create-a-subnet` and `.../subnet-hyperparameters` both return **301 to https://bittensor.com/docs** (seen 2026-12-01). Links to the old docs site are stale. [VERIFIED] — [bittensor.com/docs](https://bittensor.com/docs)
- The docs publish a curated machine-readable index at `/llms.txt`, plus catalogs `/catalog/intents.json` (transactions), `/catalog/reads.json` (queries) and `/catalog/errors.json`. [VERIFIED] — [llms.txt](https://bittensor.com/llms.txt)
- Key pages, from the llms.txt index [VERIFIED] — [llms.txt](https://bittensor.com/llms.txt):
  - Running a subnet: https://www.bittensor.com/llms.mdx/docs/guides/subnets/content.md
  - Hyperparameters: https://www.bittensor.com/llms.mdx/docs/hyperparameters/content.md
  - Local development: https://www.bittensor.com/llms.mdx/docs/guides/local-development/content.md
  - Validating: https://www.bittensor.com/llms.mdx/docs/guides/validating/content.md
  - Timelock (commit-reveal machinery): https://www.bittensor.com/llms.mdx/docs/guides/timelock/content.md
  - Migration to v11: https://www.bittensor.com/llms.mdx/docs/migration/content.md
  - Signed requests: https://www.bittensor.com/llms.mdx/docs/guides/signed-requests/content.md
  - Emissions: https://www.bittensor.com/llms.mdx/docs/concepts/emissions/content.md
  - Etao: https://www.bittensor.com/llms.mdx/docs/guides/etao/content.md
  - Collateral: https://www.bittensor.com/llms.mdx/docs/guides/mining/collateral/content.md
  - Release process (devnet, testnet, mainnet): https://www.bittensor.com/llms.mdx/docs/internals/release-process/content.md
  - Release notes: https://www.bittensor.com/releases

**SDK and btcli versions**
- **bittensor 11.3.7** was released Nov 25, 2026, and is the latest. **11.0.0** came out Jul 17, 2026. The **last 10.x was 10.5.0**, Jun 25, 2026. Python 3.10 to 3.14 is required. [VERIFIED] — [PyPI bittensor](https://pypi.org/project/bittensor/)
- The local machine has `btcli` 11.3.0 installed. [ON-CHAIN/local check]
- v11 merges the SDK (10.x) and `bittensor-cli` (9.x) into one package. Other changes:
  - `AsyncSubtensor` is gone.
  - About 165 methods were replaced by typed read namespaces and an intent-based `plan`/`execute` pipeline.
  - btcli now uses `btcli query <name>` and `btcli tx <name>`.
  - Flags were renamed: `--wallet`/`-w`, `--json`, `--yes`/`-y`.
  - The config moved to `~/.bittensor/btcli.json`.
  - `--dry-run` is new. Without a TTY and without `--yes`, a mutation is declined with exit code 1.

  [VERIFIED] — [Migration v9/v10 to v11](https://www.bittensor.com/llms.mdx/docs/migration/content.md)
- **"v11 contains no miner/validator networking stack."** `bt.Axon`, `bt.Dendrite`, `bt.Synapse`, `bt.StreamingSynapse`, `bt.SubnetsAPI` and `bt.Tensor` no longer exist.
  - Hotkey signing is now `bt.http_auth.sign` and `bt.http_auth.verify`, using the btauth/1 wire format.
  - The guide supplies a FastAPI recipe for the server and an httpx recipe for the client.
  - Miners still publish their endpoint with `bt.ServeAxon`, and validators set weights with `bt.SetWeights`.

  [VERIFIED] — [Migration](https://www.bittensor.com/llms.mdx/docs/migration/content.md)
- v431 (July 2026) introduced the v11 SDK. [VERIFIED] — [v431 upgrade](https://www.bittensor.com/releases/v431-upgrade)

**Template status**
- `bittensor-subnet-template` (now under RaoFoundation) was **archived on Jul 10, 2026**. Its notice says it "will not work with current releases", because it targets SDK v10. The template still documents the old staging, testnet and mainnet progression (`running_on_staging.md`, `running_on_testnet.md`, `running_on_mainnet.md`) and a `min_compute.yml` convention. [VERIFIED] — [GitHub template](https://github.com/opentensor/bittensor-subnet-template)

**Local chain**
- Command: `docker run --rm --name local_chain -p 9944:9944 -p 9945:9945 ghcr.io/raofoundation/subtensor-localnet:devnet`.
  - Blocks are 0.25 s by default. Append `False` for 12 s blocks.
  - Image tags: `devnet`, `testnet`, `main`/`latest`, `sha-<commit>`, `v<spec_version>`.
  - Source build: `github.com/RaoFoundation/subtensor`, `./scripts/localnet.sh`.
  - The pre-funded Alice account holds 1,000,000 TAO.

  [VERIFIED] — [Local development](https://www.bittensor.com/llms.mdx/docs/guides/local-development/content.md)
- The documented local sequence is:
  1. `btcli tx register-subnet -w owner --network local`
  2. `btcli tx start-call --netuid 2 ...`
  3. `btcli tx burned-register --netuid 2 -w validator|miner`
  4. `btcli query metagraph --netuid 2 --json`

  [VERIFIED] — [Local development](https://www.bittensor.com/llms.mdx/docs/guides/local-development/content.md)
- **Caveat:** fast blocks make rate limits, immunity and tempo run about 48× faster than mainnet. Use `False` when testing timing. [VERIFIED] — same page
- Public OTF endpoints are rate-limited to about 1 req/s per IP. "Serious validator, miner, or indexer work" against testnet or mainnet should use your own node. [VERIFIED] — same page

**Testnet**
- Registering a subnet on **testnet costs τ1.000** today, and testnet already has **662 netuids**. [ON-CHAIN, `btcli query subnet-registration-cost --network test`] — cross-check [taostats](https://taostats.io)
- Testnet TAO faucet:
  - The official local-development page describes only a local-build `faucet` extrinsic (1,000 TAO per call, disabled on mainnet). [VERIFIED] — [Local development](https://www.bittensor.com/llms.mdx/docs/guides/local-development/content.md)
  - The archived template says the testnet faucet is disabled and to ask on Discord, and that a subnet needs about 100 test TAO. This is dated. [CLAIMED] — [template running_on_testnet.md](https://github.com/opentensor/bittensor-subnet-template/blob/main/docs/running_on_testnet.md)
  - Lium's staging doc cites `btcli wallet faucet --network test`. [CLAIMED] — [docs.lium.io staging](https://docs.lium.io/providers/staging)
  - `btcli tx --help` in 11.3.0 lists no faucet command. [local check]

**Mainnet**
- The sequence is:
  1. `btcli query subnet-registration-cost --json`
  2. `btcli tx register-subnet --dry-run -w <coldkey>`
  3. `btcli tx register-subnet -w <coldkey>`, which wraps the `register_network` extrinsic.
  4. `btcli tx start-call --netuid N -w <coldkey>` (owner-only, once).
  5. `set-subnet-identity` (overwrites the whole public record) and `update-symbol`.

  `register_network_with_identity` exists but `register-subnet` does not expose it. [VERIFIED] — [Running a subnet](https://www.bittensor.com/llms.mdx/docs/guides/subnets/content.md)
- "On" is two flags:
  - `subnet_is_active` is set by the owner's start-call.
  - `subnet_emission_enabled` is controlled by root. New subnets start with it on, and root can disable it per subnet.

  [VERIFIED] — same page

### Inferences
- Build directly on SDK 11.x. Implement validator-to-miner traffic, if any is needed, with `bt.http_auth` plus FastAPI/httpx. In our design the validators pull container images by digest, so no axon traffic may be needed at all. Do not fork the archived template.
- Phase gate for "local done": the full loop runs on a localnet started with `False` (12 s blocks), so that commit-reveal, immunity and weights rate limits behave as on mainnet. Our hidden-set evaluation must fit inside a tempo-scaled schedule.
- Testnet costs effectively nothing (τ1), so a testnet phase is cheap. Its only real costs are finding testers and getting test TAO.

### Gaps
- I did not read the "release process" page or the "signed requests" guide in full.
- I found no 2026 official statement on testnet faucet availability.
- Numbers came through a summarizer. Re-read the raw markdown for any number that will gate a spend.

---

## Q2. Registration cost, owner duties, and hyperparameters

### Takeaway
- **Cost.** The subnet lock is **non-refundable** and becomes the pool's initial TAO reserve. It doubles on every registration and decays linearly over about 2 weeks. **It was τ195.15 on 2026-12-01**, down from about 1,300 TAO in July 2026. This contradicts the guide's stated 1,000 TAO floor.
- **New risks for owners (2026):**
  - Emission share is driven by EMA price and passes an **emission gate** around rank 32, so a new subnet earns very little until it attracts demand.
  - **Burning miner emission to the owner hotkey now cuts the subnet's network emission share proportionally.**
  - Ownership becomes contestable after 1 year through conviction locks.
- **Parameters for a code competition:**
  - Turn commit-reveal on (it is the default on new subnets).
  - Keep `immunity_period` greater than `commit_reveal_period × tempo`.
  - Use burn registration with sensible min/max, and consider registration collateral.
  - Use mechanisms if we want separate competitions.
  - Plan the Etao split.

### Cited Findings

**Subnet registration cost (lock)**
- The cost **doubles on each subnet registration**, then **decays linearly over 100,800 blocks (~2 weeks)**, with a floor at `NetworkMinLockCost` (default **1,000 TAO**). [VERIFIED] — [Running a subnet](https://www.bittensor.com/llms.mdx/docs/guides/subnets/content.md)
- The **lock is not refundable**. The whole lock becomes the pool's initial TAO reserve, and the alpha reserve is sized so the starting price equals the median alpha price across subnets. "Nothing is recycled at registration." [VERIFIED] — same page
- **Live cost today: τ195.154** (`btcli query subnet-registration-cost --network finney`, 2026-12-01 12:53Z). This **contradicts the 1,000 TAO floor** stated in the guide: either the mainnet minimum is set lower, or the guide is stale. [ON-CHAIN] — cross-check [Running a subnet](https://www.bittensor.com/llms.mdx/docs/guides/subnets/content.md)
- The v440 "Emission Gate" note (July 2026) cites a "current ~1300 TAO slot cost". It says that under the gate, slot cost "should fall toward the cost of the registration transaction", and that a slot is "a starting position, not an income stream". [VERIFIED] — [v440 upgrade](https://www.bittensor.com/releases/v440-upgrade)
- Historical figures: cost jumped from 230 to 1,500 TAO around May 12 (2026), about $470K. [CLAIMED] — [cryptobriefing](https://cryptobriefing.com/bittensor-subnet-registration-cost-rises/); [valuethemarkets](https://www.valuethemarkets.com/cryptocurrency/news/bittensors-subnet-registration-costs-soar-to-470000-implications-for-investors)
- Subnet registrations are limited to **one per 7,200 blocks (~1 day) network-wide**. [VERIFIED] — [Running a subnet](https://www.bittensor.com/llms.mdx/docs/guides/subnets/content.md)
  - Conflict: FalconX (May 2026) said "at least two days between registrations or deregistrations". [CLAIMED/dated] — [FalconX](https://www.falconx.io/newsroom/state-of-bittensor-subnet-adoption-trends-network-mechanics-and-covenants-departure)
- Recent mainnet registrations: SN129 at block 9,588,339, SN130 at 9,602,979, SN131 at 9,619,721, against a current block of 9,627,131. That is roughly 5.4, 3.4 and 1.0 days ago. [ON-CHAIN, `subnet-start-schedule`] — cross-check [taostats SN129](https://taostats.io/subnets/129)
- Crowdloans and leases let contributors fund the lock:
  - Duration is 50,400 to 432,000 blocks (7 to 60 days).
  - `emissions_share` is a percentage of the 18% owner cut.
  - Dividends are paid every 100 blocks.

  [VERIFIED] — [Running a subnet](https://www.bittensor.com/llms.mdx/docs/guides/subnets/content.md)

**Activation, limit, pruning, immunity**
- The guide gives **no numeric start-call delay**. On-chain, `start_call_delay = 0` for netuids 128 to 131, so activation can be immediate. SN131, registered about 1 day ago, is still `subnet_is_active = false`. [ON-CHAIN] — cross-check [Running a subnet](https://www.bittensor.com/llms.mdx/docs/guides/subnets/content.md)
- Subnet limit and pruning: [VERIFIED] — same page
  - The **subnet limit is 128**. At the cap, a new registration prunes the **non-immune subnet with the lowest EMA alpha price**, and the new subnet reuses its netuid.
  - New subnets are immune for **1,296,000 blocks (~6 months)**.
  - There is no inactivity-based deregistration.
  - On dissolution, the TAO reserve is paid pro-rata to alpha holders.
- Conflicts with the 128 cap and immunity figures:
  - Today **netuids 1 to 131 all exist with neurons**, which contradicts a 128 cap. The cap appears to have been raised, or the guide is stale. [ON-CHAIN, `btcli query subnets`]
  - FalconX (May 2026) said new-subnet immunity was **four months**. [CLAIMED/dated] — [FalconX](https://www.falconx.io/newsroom/state-of-bittensor-subnet-adoption-trends-network-mechanics-and-covenants-departure)
  - v440 says raising the cap is "deferred to a later release". [VERIFIED] — [v440](https://www.bittensor.com/releases/v440-upgrade)
- Under v431 (July 2026), `register_network` may emit `NetworkRegistrationQueued` without creating a subnet when capacity is full or cleanup is pending. [VERIFIED] — [v431](https://www.bittensor.com/releases/v431-upgrade)
- Deregistration history: price-ranked deregistration existed before dTAO, was removed at dTAO (Feb 2025), and **returned in Sep 2025**. [VERIFIED] — [Running a subnet](https://www.bittensor.com/llms.mdx/docs/guides/subnets/content.md)

**How a subnet earns network emission now (changed in 2026)**
- **v431 (July 2026):** TAO emission across subnets is "determined solely by each subnet's moving-average price, weighted by a miner-burn penalty". The root-proportion term was removed from the cross-subnet calculation. [VERIFIED] — [v431](https://www.bittensor.com/releases/v431-upgrade)
  - This replaced **Taoflow (Nov 2025)**, which set emissions by net TAO flows using an ~87-day EMA. [CLAIMED] — [FalconX](https://www.falconx.io/newsroom/state-of-bittensor-subnet-adoption-trends-network-mechanics-and-covenants-departure)
- **Miner-burn penalty:**
  - Formula: `burn_adjusted_share = demand_share × (1 − miner_burned) / Σ(...)`.
  - `MinerBurned` is the share of the last tempo's miner incentive **directed to subnet-owner hotkeys**. It counts whether that incentive was recycled or burned.

  [VERIFIED] — [Emissions](https://www.bittensor.com/llms.mdx/docs/concepts/emissions/content.md)
- **Emission gate (v440, July 2026):**
  - Formula: `gate = 1/(1+(θ/share)^h)` with h = 3, and θ the 32nd-highest adjusted share, recomputed every 360 blocks.
  - In a July snapshot of 126 subnets, mid-tail subnets kept 15–30% of their linear share and deep-tail subnets kept 1–5%. The top 8 went from 32.8% to 52.7% of emission.

  [VERIFIED] — [v440](https://www.bittensor.com/releases/v440-upgrade); [Emissions](https://www.bittensor.com/llms.mdx/docs/concepts/emissions/content.md)
- **A new subnet's EMA price starts near zero**, using an age-dependent smoothing factor with `halving_blocks` = 201,600 (~4 weeks). This "blunts launch pumps". Young subnets can mint up to 2 alpha per block. [VERIFIED] — [Emissions](https://www.bittensor.com/llms.mdx/docs/concepts/emissions/content.md)
- As of Apr 16, 2026, **67 of 128 subnets burned ≥99% of miner incentives**, and 20 burned 0%. [CLAIMED] — [FalconX, May 13 2026](https://www.falconx.io/newsroom/state-of-bittensor-subnet-adoption-trends-network-mechanics-and-covenants-departure)

**Owner emission split (Etao)**
- **Etao (runtime v480/v481, Oct 2026)** gives each subnet a five-slot vector: burn, recycle, owner, validator, miner.
  - Default: 0 / 0 / **18 / 41 / 41**.
  - Rules: burn + recycle ≤ 33%; owner 0–33%; validator ≤ 50% and above root's baseline (example floor ~5.4%); miner ≥ 33%.
  - Deprecated calls `sudo_set_subnet_owner_cut` and `sudo_set_owner_cut_enabled` now return `Deprecated`.

  [VERIFIED] — [Etao guide](https://www.bittensor.com/llms.mdx/docs/guides/etao/content.md); [Releases index](https://www.bittensor.com/releases)
- Rate limit on changing the vector: **conflicting sources.**
  - The Etao page says once per **360 blocks**, and "before runtime 494 the limit was 50,400 blocks". [VERIFIED] — [Etao](https://www.bittensor.com/llms.mdx/docs/guides/etao/content.md)
  - The subnets guide says "once a week". [VERIFIED] — [Running a subnet](https://www.bittensor.com/llms.mdx/docs/guides/subnets/content.md)
  - The v494 release page calls itself a "release candidate" with no activation date. [VERIFIED] — [v494](https://www.bittensor.com/releases/v494-upgrade)
- Observed splits: SN120 runs **13 / 36 / 41** (owner / validator / miner, so 10% burn or recycle). SN3 runs **18 / 36 / 36**. SN62, SN56, SN64, SN11, SN61 and SN67 run the default 18 / 41 / 41. [ON-CHAIN, `subnet-hyperparameters`]

**Ownership can now be lost (conviction)**
- **v431, v446 and v447 (Jul–Aug 2026):** on a subnet **at least one year old**, ownership (including the owner cut) transfers to a hotkey whose own conviction exceeds **18% of eligible alpha** and also exceeds the owner's conviction.
  - Owner-hotkey locks mature instantly. A challenger's conviction takes ~43 days to approach its locked mass.
  - The median cost of a challenge position was **3,915 τ**.
  - On every mainnet subnet past the age gate, the owner is currently the conviction leader.
  - The `owner_cut_auto_lock_enabled` hyperparameter can auto-lock the owner cut.

  [VERIFIED] — [Conviction normalization](https://www.bittensor.com/releases/conviction-normalization); [v431](https://www.bittensor.com/releases/v431-upgrade); [Running a subnet](https://www.bittensor.com/llms.mdx/docs/guides/subnets/content.md)

**Owner duties and habits**
- From the subnets guide [VERIFIED] — [Running a subnet](https://www.bittensor.com/llms.mdx/docs/guides/subnets/content.md):
  - Decide the `registration_allowed` policy before activation, and keep at least one registration method (burn or PoW) on.
  - **Run a validator on the owner hotkey.**
  - **Don't mine on the owner hotkey.** Miner emission sent to owner hotkeys is burned or recycled, never paid.
  - Make the owner account a **multisig** and grant an ops key the narrow **Owner proxy**.
  - Set identity. `logo_url` must point to a raw image.
- Owner admin limits [VERIFIED] — same page:
  - Each hyperparameter can change about once per **2 tempos** (`OwnerHyperparamRateLimit` = 2), tracked per parameter.
  - Owner calls are rejected in the last ~10 blocks of each tempo (`AdminFreezeWindow`).
  - `trim-subnet` is limited to once per 216,000 blocks (~30 days), with a floor of 64 UIDs. Survivors are renumbered.
- **Weights:**
  - The subnets guide says "Owners get no exemption" from the stake threshold for setting weights, and that the usual bootstrap is a root validator adding your validator hotkey via `set-children`. [VERIFIED] — [Running a subnet](https://www.bittensor.com/llms.mdx/docs/guides/subnets/content.md)
  - The validating guide says "the subnet owner's UID always gets a permit and is exempt from the threshold". [VERIFIED] — [Validating](https://www.bittensor.com/llms.mdx/docs/guides/validating/content.md)
  - **These two statements conflict.** Test it on localnet or testnet before launch.

**Hyperparameter defaults (from the subnets guide)** [VERIFIED] — [Running a subnet](https://www.bittensor.com/llms.mdx/docs/guides/subnets/content.md); names and owner/root split from [Hyperparameters](https://www.bittensor.com/llms.mdx/docs/hyperparameters/content.md)

| Parameter | Default | Who sets it / notes |
|---|---|---|
| tempo | 360 | owner, range 360–50,400 blocks |
| immunity_period | 4,096 | owner. **New subnets SN129–131 show 5,000 on-chain** |
| min_burn / max_burn | 0.0005 τ / 100 τ | owner |
| burn_half_life / burn_increase_mult | 360 / 1.26 | owner; shared by burn and PoW |
| max_allowed_uids | 256 | owner, floor 64 |
| registration_allowed / network_pow_registration_allowed | true / false | owner |
| activity_cutoff_factor | 13,889 per-mille of tempo (≈5,000 blocks) | owner (activity_cutoff itself is root) |
| commit_reveal_weights_enabled / commit_reveal_period | true / 1 tempo | owner |
| liquid_alpha_enabled / yuma3_enabled | false / false | owner |
| bonds_moving_avg | 900,000 | owner |
| immune_owner_uids_limit | 1 (max 10) | owner |
| collateral_lock_share / collateral_drain_ratio | 0 / 1.0 | owner; lock share capped at 95% (added v437, Jul 2026) |
| kappa, max_allowed_validators (128), weights_set_rate_limit (100), target_regs, max_regs_per_block, difficulty | — | **root-only** |

- Commit-reveal is drand-timelock based. "There is no manual reveal step." Owners **must keep `immunity_period` greater than `commit_reveal_period × tempo`**, and commit-reveal "only helps if miner rankings change during the concealment window". [VERIFIED] — [Validating](https://www.bittensor.com/llms.mdx/docs/guides/validating/content.md); [Timelock](https://www.bittensor.com/llms.mdx/docs/guides/timelock/content.md)
- **Registration collateral (v437, Jul 2026):**
  - Formula: burned share = (1 − p) × T; locked = p × T.
  - The lock is released only as the hotkey earns (at k = 1, one alpha earned frees one alpha). It is not released on deregistration.
  - Design goal: "forgetting is never cheaper than T". It is a sybil and anti-spam tool.

  [VERIFIED] — [Collateral](https://www.bittensor.com/llms.mdx/docs/guides/mining/collateral/content.md)
- **Mechanisms:**
  - 2 by default, hard maximum 16. Each runs Yuma independently. A miner keeps one UID across mechanisms.
  - Yuma requires `max_allowed_uids × mechanism_count ≤ 256`.
  - Count and split changes are limited to once per 7,200 blocks.

  [VERIFIED] — [Running a subnet](https://www.bittensor.com/llms.mdx/docs/guides/subnets/content.md)
- **v494 (release candidate, not yet activated)** adds:
  - **Per-mechanism commitment channels** (512 bytes plaintext) with an optional **owner-configured burn per commit** that rises on use and decays by half-life. This could serve as an on-chain submission fee.
  - **Validator weight delegation** to one operational hotkey per subnet and mechanism.

  [VERIFIED] — [v494](https://www.bittensor.com/releases/v494-upgrade)

**What other subnets actually run (on-chain, 2026-12-01)** [ON-CHAIN, `btcli query subnet-hyperparameters`] — cross-check [taostats](https://taostats.io/subnets/62)

| | SN62 Ridges | SN120 Affine | SN56 Gradients | SN3 | SN64 Chutes | SN11 | SN61 | SN67 |
|---|---|---|---|---|---|---|---|---|
| tempo | 360 | 360 | 360 | 360 | 360 | 360 | 360 | 360 |
| immunity_period | 7,400 | 5,000 | 5,000 | 10,000 | 5,000 | 10,800 | 14,400 | 14,400 |
| max_validators | 64 | **1** | 64 | 64 | 64 | 64 | 64 | 64 |
| commit-reveal | off | on (1) | off | on (**4**) | off | on (1) | on (1) | on (1) |
| min_burn τ | 0.0005 | 0.5 | 0.0005 | 1 | 0.0005 | 0.02 | 0.0005 | 0.0005 |
| burn_increase_mult | 1.26 | 1.50 | 1.26 | 1.50 | 1.26 | 1.26 | 1.26 | 1.26 |
| weights_version | 6 | 0 | 0 | 2000 | 0 | 0 | 0 | 0 |
| current miner reg burn τ | 0.0005 | 0.52 | 0.0005 | 1.0 | 0.0005 | 0.02 | 0.139 | 0.0005 |
| UIDs | 256 | 1,000 | 256 | 256 | 256 | 256 | 256 | 256 |

- In every subnet above, `weights_rate_limit` = 100, `activity_cutoff` = 5,000, `yuma_version` = 2, liquid alpha is off, and `collateral_lock_share` = 0. [ON-CHAIN]

### Inferences
- **Go/no-go gate, cost:** re-quote `btcli query subnet-registration-cost` right before registering. The cost doubles after every registration by anyone, and 3 subnets registered in the last 5.4 days. Today's τ195 could be τ390 after one more registration.
- **Go/no-go gate, emission reality:** a new subnet starts near-zero EMA and is gated below about the 32nd rank. Plan for months of tiny network emission. Do not plan to cover costs from emissions in the first ~4 to 8 weeks (EMA halving is 201,600 blocks, ~4 weeks).
- **Bootstrap burning is no longer free.** Pointing weights at the owner UID to burn miner emission during development (common through April 2026) now multiplies the subnet's emission share by (1 − burned). The Etao `burn`/`recycle` slots (≤33%) are the sanctioned way to hold back emission. We should check whether those slots count toward `MinerBurned`; the doc defines `MinerBurned` only as incentive directed to owner hotkeys.
- **Starting values for our subnet:**
  - tempo 360.
  - Commit-reveal on, period 1. Raise it if the evaluation cycle is longer than 1 tempo, so that weights stay hidden until the next evaluation round.
  - `immunity_period` well above 360 × period. Peers use 5,000 to 14,400.
  - Burn registration with `min_burn` ≥ 0.02 to 1 τ, as SN11, SN3 and SN120 do, to throttle sybil UIDs.
  - Consider `collateral_lock_share` > 0 against hotkey churn.
  - Raise `weights_version` to force validator upgrades.
  - Consider 2 mechanisms if we want separate competitions (for example static vs. dynamic scanners), within the 256-UID budget.
- **Governance hygiene from day one:** multisig owner plus an Owner-proxy ops key. Watch for conviction challenges after month 12.

### Gaps
- I did not find the current mainnet `NetworkMinLockCost` value. The τ195 live cost contradicts the documented 1,000 TAO floor.
- I did not find the current subnet cap. 131 subnets are live against a documented cap of 128.
- I could not confirm whether v494 (and so the 360-block Etao limit) is active on mainnet.
- I could not confirm whether Etao burn/recycle slots count toward `MinerBurned`.
- I did not find the historical start-call delay value or when it became 0.

---

## Q3. How code-competition subnets structure repos and infrastructure

### Takeaway
The dominant 2025-2026 pattern is a **central owner platform** that takes uploads (or pinned repos or digests), runs staged screening, keeps the problem set hidden, and either sets weights itself (Ridges, Affine) or drives validators that run the code in **network-isolated Docker** on fixed hardware (Gradients). Common features:
- Submissions are pinned by **immutable hash**: a commit SHA, `repo@sha256` digest, or on-chain `set_reveal_commitment`.
- Copies are removed by **dedup checks**, sometimes with an LLM copy judge.
- **Winning code is published after the fact**.
- Payout goes to a **king/boss or improvement-over-best** rule, not a broad distribution.

### Cited Findings

**Ridges (SN62), agent-file competitions**
- Repo top-level directories: `api`, `validator`, `execution`, `k8s`, `miners`, `ridges_harbor`, `db`, `alembic`, `queries`, `models`, `docs`, `tests`. It ships `Dockerfile.api`, `Dockerfile.validator`, `Dockerfile.iptables-init` and `docker-compose.yml`. [VERIFIED] — [github.com/ridgesai/ridges](https://github.com/ridgesai/ridges)
- Miner flow is `ridges miner run-local`, then `ridges upload --file agent.py`, which uploads to the platform rather than the chain. [VERIFIED] — same
  - **The upload price starts at $5, rises ~15% per upload, and halves every 30 min back toward $5**, paid by burning alpha.
  - The team grants one-shot upload credits.
  - The miner's OpenRouter workspace must have logging, broadcast and data discount disabled and no BYOK keys, or "uploads and evaluation inference are refused".
- Flow: Screener 1, then Screener 2, then validators, each running problems in an isolated sandbox. [VERIFIED] — [docs.ridges.ai/flow.md](https://docs.ridges.ai/flow.md)
  - **The platform decides qualification and "sets on-chain weights across all qualifying agents".**
  - Emissions are split among approved agents "in proportion to how much it improved on the best agent at the time it was approved".
  - Code is published when an agent is unseated. Leaders stay private while they lead.
- Design principles: [VERIFIED] — [docs.ridges.ai/ridges/ridges-way.md](https://docs.ridges.ai/ridges/ridges-way.md)
  - Problems are "hidden and randomized", with per-problem inference seeds.
  - A **pre-screening judge rejects agents that hardcode benchmark behavior or target verifier details**.
  - The sandbox has "no network access except metered inference".
  - The harness, container and verifier are kept away from miners, and the miner submits only the agent file.
- Validator setup: fresh Ubuntu, Docker, PM2 and uv; `uv run -m validator.main`. Widen Docker's address pool to `172.20.0.0/14` with size 24, or concurrent sandboxes are capped. [VERIFIED] — [docs.ridges.ai/guides/validator-setup.md](https://docs.ridges.ai/guides/validator-setup.md)
- On-chain: commit-reveal is **off**, `weights_version` = 6. This fits a design where the platform sets the weights. [ON-CHAIN]

**Gradients (SN56), training-code tournaments**
- "Each miner enters a tournament with a GitHub repository at a pinned commit." Validators run the code on their own GPUs. Tournaments run weekly for text, image and compression. [VERIFIED] — [github.com/rayonlabs/G.O.D (gradients-ai)](https://github.com/rayonlabs/G.O.D)
- Submission and execution: [VERIFIED] — [docs/miner.md](https://raw.githubusercontent.com/gradients-ai/G.O.D/main/docs/miner.md)
  - The miner serves `GET /training_repo/{task_type}`, returning a repo URL plus a full 40-character SHA. Branch names are rejected.
  - The trainer clones the repo, builds the miner's Dockerfile (**45 min build limit**), and runs it on **H100s** on an **internal Docker bridge with no internet**. `/cache` is read-only and CUDA must be ≤12.8.
  - The container is killed at the deadline.
- Anti-copy and anti-cheat: [VERIFIED] — same
  - Identical commits, or source identical after normalisation, are eliminated before round 1.
  - Code an **LLM judges a copy** at round 2 is **held for an operator**.
  - "No obfuscated or compiled-only code."
  - The challenger needs ≥5 of 7 head-to-head wins against the boss, with margins of 1% (3% for freeform compression), plus paired tests.
- Payouts and openness: [VERIFIED] — same
  - The top 3 are paid 76.2 / 19.0 / 4.8%.
  - A share for an unregistered hotkey is burned.
  - Winners' repos are published at github.com/gradients-opensource.
- History: [CLAIMED, promotional outlet] — [taodaily, Oct 17 2025](https://taodaily.io/from-exploits-to-excellence-how-gradients-reinvented-ai-competitions)
  - July 6, 2025: "open-source tournament winners every 2 weeks" (v5.0).
  - Oct 1, 2025: announced an exclusive switch to tournaments.
- On-chain: commit-reveal off. [ON-CHAIN]

**Affine (SN120), central controller with replayable verification (v2, 2026)**
- `subnet.service` is the epoch controller. [VERIFIED] — [Affine ARCHITECTURE.md](https://github.com/AffineFoundation/affine/blob/main/docs/ARCHITECTURE.md)
  - It publishes a **signed manifest**, gives each miner a single-object presigned PUT into **private R2**, and **freezes** files at closure.
  - Separate verifiers replay every turn with TOPLOC fingerprints at a 1e-5 log-prob tolerance.
  - Duplicate keys "earn zero for everyone".
  - "Uploaded artifacts never select executable code or a reward function."
  - The held-out contract is disjoint from training submissions.
  - "An empty score window produces no extrinsic."
- Lesson stated in the doc: "GPU proofs fail honest CPU checks and broad relaxation admitted attacks." [VERIFIED] — same
- Pass/fail gate: "GREEN iff gain > 0, z > 1 … pooled cap-hit < 0.33 and at least 100 tasks scored". GREEN artifacts are public. [VERIFIED] — [github.com/AffineFoundation/affine](https://github.com/AffineFoundation/affine)
  - The repo ships ops checks: `python -m ops.new_subnet_checks`, `ops.check_epoch_evidence`, `ops.check_service_evidence`.
  - It has a `dashboard/` with a `/pool` page.
- On-chain: **max_validators = 1**, so effectively a single validator. Commit-reveal is on, the registration burn is ≥0.5 τ, and there are 1,000 UIDs. [ON-CHAIN]
- Older Affine (v1) wrote a model reference and revision on-chain via `bittensor.set_reveal_commitment`. [CLAIMED, search snippet] — [affine-cortex MINER.md](https://raw.githubusercontent.com/AffineFoundation/affine-cortex/main/docs/MINER.md)

**Templar (SN3)**
- The decentralized-training protocol "is not currently active". SN3 now runs **Crusades**, an MFU-optimization competition. [VERIFIED] — [github.com/tplr-ai/templar](https://github.com/tplr-ai/templar)
- The original design: DCT plus top-k compressed gradients in shared storage, scored by loss before and after on deterministic per-UID data, with W&B and Grafana dashboards. [VERIFIED] — same
- Covenant (Templar, Grail, Basilica) left Bittensor in **April 2026**. [CLAIMED] — [FalconX](https://www.falconx.io/newsroom/state-of-bittensor-subnet-adoption-trends-network-mechanics-and-covenants-departure)

**Container or digest submission examples (closest to our design)**
- **Albedo (SN97):** miners commit `v7|<repo>|<digest>` on-chain via `set_reveal_commitment`, pinning a Hippius `sha256:` digest or an HF commit SHA. [VERIFIED] — [albedo MINING.md](https://raw.githubusercontent.com/unarbos/albedo/main/docs/MINING.md)
  - Validators scan commitments oldest block first.
  - Dedup verdicts (COPY, NOISE-COPY, LINEAR-COMBO and similar) **permanently block the hotkey**.
  - Hotkeys get three validation strikes.
- **Talkhead (README example uses netuid 108):** miners advertise a `repo@sha256:` image digest, changeable **at most once every 4 days** per hotkey. [VERIFIED] — [talkhead README](https://raw.githubusercontent.com/talkheadai/talkhead-subnet/main/README.md)
  - The validator's in-process executor pulls the image and talks to it through file IPC (`/input`, `/output`), with warmup then scored runs.
  - Scoring is winner-take-all minus a `BURN_RATIO`.
- **Chain primitive:** the Commitments pallet accepts `TimelockEncrypted {encrypted, reveal_round}` via `bt.calls.Commitments.set_commitment(...)` signed by the hotkey. It auto-reveals on the drand pulse, and failures are terminal (`TimelockRevealFailed`). This lets a miner commit a digest that stays hidden until a deadline. [VERIFIED] — [Timelock guide](https://www.bittensor.com/llms.mdx/docs/guides/timelock/content.md)
- **SN9 pretraining (Oct 2024):** credit for duplicates goes by "who uploads first", checked by upload block order. [VERIFIED] — [Macrocosmos Substack, Oct 31 2024](https://macrocosmosai.substack.com/p/monsters-vampires-and-x-rays-subnet)

### Inferences
- Our closest template is the **Gradients plus Albedo hybrid**:
  - The miner commits an image digest, timelock-encrypted, on-chain. On-chain commitment gives a public first-commit timestamp for copy disputes.
  - The validator pulls the image by digest and runs it **with no network** (Docker internal bridge) against a hidden set.
  - Scores are reported by an owner-run aggregator, or each validator sets its own weights.
- **Decide early who sets weights.** Ridges and Affine centralize it, with commit-reveal off on SN62 and `max_validators` = 1 on SN120. That is simpler and resists collusion, but it is centralized and reduces validator dividends. A distributed design needs a deterministic, replayable evaluation so validators agree (vtrust).
- **Copy defense is mandatory at launch, not later:**
  - Exact-digest dedup, normalized-source dedup, and a similarity or LLM copy judge with an operator hold.
  - A first-commit block-order rule.
  - Publication of winners only after they are dethroned (Ridges) or at tournament end (Gradients).
- An **upload fee** (Ridges' $5, +15%, halving every 30 min, paid in alpha) or a v494 commit-channel burn is the standard way to throttle submission spam and the probing of hidden sets.

### Gaps
- I did not read Chutes (SN64) docs; it is an inference-hosting subnet rather than a code competition.
- I did not read Ridges' competition overview (screener thresholds and set sizes).
- I could not open Affine's `LIVE_SUBNET.md` (HTTP 503).
- I did not verify Talkhead's actual netuid.

---

## Q4. What went wrong in the first weeks or months, and the fixes

### Takeaway
The recurring failure classes are:
- **Copying** (models, repos, weights).
- **Leakage or overfitting to the evaluation set** (training on test data, hardcoding benchmark answers, harness-level leaks).
- **Gaming the format** (padded models, self-mining).
- **Validator weight copying**.
- **Economic or governance shocks** (emission burning, team exit, slot-sale drama).

The fixes were structural rather than detective: hidden and randomized or synthetic sets, immutable hashes plus first-commit order, dedup and LLM copy judges, commit-reveal, open-sourcing winners, and sealed sandboxes. **I found no official launch checklist and few formal post-mortems.**

### Cited Findings
- **Weight copying:** validators copy the public weight matrix instead of evaluating. Commit-reveal timelocks weights "to defeat weight copying", but "only helps if miner rankings change during the concealment window". [VERIFIED] — [Validating guide](https://www.bittensor.com/llms.mdx/docs/guides/validating/content.md)
  - OTF's paper on weight copying, dated 29 May 2024. [CLAIMED, not opened] — [BT_Weight_Copier-29May2024.pdf](https://docs.learnbittensor.org/papers/BT_Weight_Copier-29May2024.pdf)
- **SN9 (Oct 2024), copied and padded models:** [VERIFIED] — [Macrocosmos, Oct 31 2024](https://macrocosmosai.substack.com/p/monsters-vampires-and-x-rays-subnet)
  - "Vampires" re-uploaded existing models. "Monsters" padded ~7B models to pass as 14B.
  - Both were detected with per-layer weight-distribution "X-ray" plots.
  - Fixes: credit to the first upload by block order, an architecture update, and public X-ray tooling.
- **Gradients (2025):** [CLAIMED, promotional] — [taodaily, Oct 17 2025](https://taodaily.io/from-exploits-to-excellence-how-gradients-reinvented-ai-competitions)
  - Miners found the original datasets and **trained on test data**. Fix: synthetic same-distribution datasets.
  - Miners **cloned top repos** under other accounts. Fix: unique names, timestamps and hash verification, with auto-disqualification of identical submissions.
  - **Self-mining.** Fix: thresholds plus independent datasets.
  - **Memorization.** Fix: hybrid tasks and randomized linguistic transforms.
  - The end state was open-source, validator-run tournaments.
  - The current miner doc confirms normalized-source dedup and an LLM copy judge with operator hold. [VERIFIED] — [G.O.D docs/miner.md](https://raw.githubusercontent.com/gradients-ai/G.O.D/main/docs/miner.md)
- **Ridges (agent benchmarks):** "Hardcoding known solutions is the most basic form of cheating", blocked structurally by hidden randomized problems and a pre-screening judge. Ridges cites UPenn work showing the most impactful cheating happens at the **harness level** ("answers leaked into their execution environment through the submitter's scaffold"). It responds by letting miners submit only the agent file. [VERIFIED] — [ridges-way.md](https://docs.ridges.ai/ridges/ridges-way.md)
  - I found no Ridges-specific incident report. A search returned none. [search, 2026-12-01]
- **Affine:** verification relaxed to admit GPU proofs "admitted attacks". They moved to a strict CPU float32 verifier. [VERIFIED] — [Affine ARCHITECTURE.md](https://github.com/AffineFoundation/affine/blob/main/docs/ARCHITECTURE.md)
- **Emission burning as the default state:** as of Apr 16, 2026, 67 of 128 subnets burned ≥99% of miner incentives. [CLAIMED] — [FalconX](https://www.falconx.io/newsroom/state-of-bittensor-subnet-adoption-trends-network-mechanics-and-covenants-departure)
  - Since v431 (Jul 2026) this is penalized through `MinerBurned`. [VERIFIED] — [Emissions](https://www.bittensor.com/llms.mdx/docs/concepts/emissions/content.md)
- **Team exit shock:** Covenant (Templar SN3, Grail, Basilica) left in April 2026 and sold its tokens. Subnet prices fell up to 40% and TAO fell 24% within hours. [CLAIMED] — [FalconX](https://www.falconx.io/newsroom/state-of-bittensor-subnet-adoption-trends-network-mechanics-and-covenants-departure)
  - SN3 was reportedly left without an owner and with emissions stalled. [CLAIMED, aggregator] — search snippet via [KuCoin insight](https://www.kucoin.com/news/insight/TAO/69d8f6a9ece6110007484ad2)
- **Slot-sale controversy, SN114 (Oct 2025):** a new team bought the slot only. The prior owners sold their accumulated tokens into a speculative rise around the coldkey swap, and the community was angry. Lessons the team states: "Communication beats cleverness", timing matters, "assume speculation". [VERIFIED, team's own account] — [dev.to SN114](https://dev.to/level_114/sn-114-our-side-of-the-story-58hc)
- **Weights not matching claims, SN24 Quasar:** an analyst reportedly found weights inconsistent with the team's claims. [CLAIMED, unverified snippet] — [KuCoin insight](https://www.kucoin.com/ru/news/insight/BTC/6a6e88fc9bd7940008578395)
- **Builder lessons, Macrocosmos (May 7, 2025):** [VERIFIED] — [Macrocosmos](https://macrocosmosai.substack.com/p/how-do-you-build-a-robust-subnet)
  - "The more complex the scoring, the more likely there will be an exploit you didn't think of" (SN1).
  - "Miners are incentivized to break your system" (SN25).
  - "If there's a potential exploit, someone will find it… You can't rely on hope", so monitor from day one (SN9/SN37).
- A training-subnet post-mortem advised building logging and alerting from day one and designing miner allocation before launch. It also noted that end-of-cycle latency pushed weight submissions into the next window. [CLAIMED, snippet only; page returned 404] — [doc-eww lessons](https://doc-eww.pages.dev/blog/lessons-from-building-training-subnet)
- **Supply-chain risk:** OTF's July 2024 post-mortem traced an ~$8M wallet exploit to a malicious package upload. [CLAIMED] — [The Block](https://www.theblock.co/post/303547/bittensor-exploit)
- Official "checklist" material is thin. The archived template advises local, then testnet, then mainnet, and making the incentive mechanism abuse-resistant before mainnet. [VERIFIED] — [template](https://github.com/opentensor/bittensor-subnet-template). Affine ships an `ops.new_subnet_checks` script. [VERIFIED] — [Affine README](https://github.com/AffineFoundation/affine)

### Inferences
- For a hidden-test-set scanner competition, the highest-risk first-week exploits are:
  - **Probing the hidden set by repeated submission.** Throttle it with a fee, a cooldown (Talkhead's 4 days) and per-hotkey strikes.
  - **Copying the current leader's image.** Use digest and normalized dedup, first-commit block order, and keep the leader private until dethroned.
  - **Scanner exfiltration of test items.** Run with no network and a read-only filesystem, and collect only the output file.
  - **Scanners that detect the evaluation environment** (for example by flagging everything). Score against a benign stratum as well, as in our existing design.
- Gate "mainnet launch" on a red-team week on testnet with paid or bounty testers, explicitly trying each class above.

### Gaps
- I found no formal post-mortem from Ridges, Affine or Gradients naming dates and losses.
- I found no official OTF/RaoFoundation launch checklist.
- I could not verify the SN24 or Templar ownerless claims.

---

## Q5. What validators expect, and how owners attract validators and miners

### Takeaway
Validators need stake above a ~1,000 TAO-equivalent threshold to set weights, and must be in the top K by stake (64 on most subnets) for a permit. The community bar for serious validators is about 20k+ TAO-equivalent. A new subnet usually bootstraps by having established (root) validators **childkey** its validator, by the owner validating on its own hotkey, or by centralizing evaluation in an owner platform. Code-competition validators expect Docker-based, scripted setup (often PM2) and sometimes heavy GPUs.

### Cited Findings
- Validator permits: [VERIFIED] — [Validating](https://www.bittensor.com/llms.mdx/docs/guides/validating/content.md)
  - Permits go to the top K by stake weight (`MaxAllowedValidators`, default 128).
  - The mainnet `StakeThreshold` is about **1,000 TAO-equivalent**. Stake weight is alpha plus TAO × `TaoWeight` (0.18 on mainnet).
  - The community rule of thumb is "about 20k+ TAO-equivalent for serious validation".
  - Losing a permit stops dividends and deletes bonds.
  - Inactivity: a validator that sets no weights within `activity_cutoff` (~5,000 blocks) is masked out.
  - A stale `weights_version` fails with `IncorrectWeightVersionKey`.
- Observed: most subnets run `max_validators` = 64, and SN120 runs 1. [ON-CHAIN]
- Bootstrap: "a common bootstrap is for an established root validator to add your validator hotkey as a childkey with `set-children`". [VERIFIED] — [Running a subnet](https://www.bittensor.com/llms.mdx/docs/guides/subnets/content.md)
- v494 (release candidate) adds **weight delegation**: a validator can authorize one operational hotkey to submit its weights for one subnet and mechanism. [VERIFIED] — [v494](https://www.bittensor.com/releases/v494-upgrade)
- Typical validator setup, Ridges: fresh Ubuntu, a Docker, PM2 and uv setup script, `uv run -m validator.main`, and Docker pool tuning for concurrent sandboxes. [VERIFIED] — [Ridges validator setup](https://docs.ridges.ai/guides/validator-setup.md)
- Typical validator setup, Gradients: validators run miners' training on their own H100s. [VERIFIED] — [G.O.D README](https://github.com/rayonlabs/G.O.D); [miner.md](https://raw.githubusercontent.com/gradients-ai/G.O.D/main/docs/miner.md)
- Typical validator setup, Talkhead: Python 3.11, Docker with GPU and the NVIDIA Container Toolkit, ffmpeg. [VERIFIED] — [talkhead README](https://raw.githubusercontent.com/talkheadai/talkhead-subnet/main/README.md)
- Convention: a `min_compute.yml` in the repo lists minimum compute. [VERIFIED] — [template](https://github.com/opentensor/bittensor-subnet-template); [templar](https://github.com/tplr-ai/templar)
- Operational advice: keep the coldkey off the validator box; don't let weight submissions lapse; don't validate on Windows; run your own chain node, since public endpoints allow about 1 req/s. [VERIFIED] — [Validating](https://www.bittensor.com/llms.mdx/docs/guides/validating/content.md); [Local development](https://www.bittensor.com/llms.mdx/docs/guides/local-development/content.md)
- Attraction levers:
  - **Crowdloan or lease** funding of the lock, with contributors paid from the owner cut. [VERIFIED] — [Running a subnet](https://www.bittensor.com/llms.mdx/docs/guides/subnets/content.md)
  - The **Yuma (DCG) accelerator** "has accelerated 20 subnets" and can cover the registration fee. [CLAIMED] — search snippets via [pulse2](https://pulse2.com/yuma-reaches-200-million-in-staked-assets-as-accelerator-portfolio-grows-134/)
  - Ridges grants one-shot **upload credits**. [VERIFIED] — [ridges repo](https://github.com/ridgesai/ridges)
  - Public dashboards and leaderboards (Ridges, Affine `/pool`, Templar Grafana/W&B). [VERIFIED] — pages above
  - Testnet testers recruited via the Bittensor Discord. [CLAIMED/dated 2024] — [Sami Kassab, Jun 14 2024](https://samikassab.substack.com/p/launching-a-bittensor-subnet-the)
- Miners arrive fast on their own. SN129 had **72 neurons ~5.4 days** after registration, and SN130 had **182 neurons ~3.4 days** after. Both are active with commit-reveal on. [ON-CHAIN, `btcli query subnets`/hyperparameters]

### Inferences
- In a hidden-set design, the validator's heavy job is running N containers × M test items. Publish `min_compute.yml` and a one-command Docker setup. Pin images by digest. Bump `weights_version` on each mandatory update instead of relying on auto-update scripts; I did not find an official auto-update standard.
- Expect weak validator interest at launch, because the emission gate makes young subnets earn little. Plan for the owner validator plus 1 to 3 childkeyed root validators. Alternatively, start with a central evaluator and add independent validators once evaluation is replayable.

### Gaps
- I found no official auto-update or watchtower guidance in the 2026 docs pages I read.
- I found no data on how many validators a typical new subnet has at week 1 or week 4.
- The Yuma accelerator's terms and timeline are unverified.

---

## Q6. Typical timeline and team size, idea to mainnet

### Takeaway
I found almost no documented timelines or team sizes. The usable signals are:
- Registration cadence on mainnet, now about every 1 to 3 days.
- Ridges' claim of reaching 80.3% on SWE-bench "from zero in ~45 days" with under $1M paid to miners.
- Gradients taking roughly a year of iterations to reach its current tournament design.
- The new-subnet EMA dynamics, which imply about 1 month or more before emission is meaningful.

### Cited Findings
- Ridges said its top agent reached 80.3% on full SWE-bench "from zero in 45~ days and < $1M rewarded to miners". [CLAIMED, search snippet of the Ridges account via trade press] — [altcoinbuzz](https://www.altcoinbuzz.io/bittensor-subnet-62-shows-decentralized-ai-beats-giants); [taodaily](https://taodaily.io/ridges-ai-achieves-80-3-on-swe-bench-outpacing-industry-giants)
- Gradients' milestones: open-source tournaments promised July 6, 2025, and an exclusive switch to tournaments announced Oct 1, 2025. [CLAIMED] — [taodaily](https://taodaily.io/from-exploits-to-excellence-how-gradients-reinvented-ai-competitions)
- New-subnet EMA smoothing has a ~4-week halving (201,600 blocks). [VERIFIED] — [Emissions](https://www.bittensor.com/llms.mdx/docs/concepts/emissions/content.md)
- Registration cadence: 3 mainnet subnets registered in the last ~5.4 days (SN129, SN130, SN131). [ON-CHAIN]
- Team size: SN25's founder said it is "impossible to do it by yourself". [CLAIMED, snippet] — [Macrocosmos interview](https://macrocosmosai.substack.com/p/you-get-torn-apart-but-thats-how)
- Yuma accelerator examples: Loosh AI launched with Yuma support in January 2026. [CLAIMED] — via search results ([businesswire](https://www.businesswire.com/news/home/20251009638800/en))

### Inferences
Suggested phases and gates for our subnet. This is my synthesis, not a documented standard.
1. **P0, design freeze.** Scoring, hidden-set refresh, copy policy, fee, and who sets weights.
   - Gate: written rules plus a threat list mapped to the Q4 classes.
2. **P1, localnet (12 s blocks).** Full loop: digest commit, validator pull, sandbox run, score, weights.
   - Gate: deterministic replay gives the same score on two machines, and commit-reveal and immunity timing are checked.
3. **P2, testnet (τ1 to register).** 2 to 4 weeks with external miners, a red-team bounty and at least 2 independent validators.
   - Gate: no open exploit class, vtrust agreement between validators, and dashboard live.
4. **P3, mainnet registration.**
   - Gate: re-quote the lock cost (it doubles per registration); multisig owner plus Owner proxy; Etao split chosen; burn and collateral parameters set; `weights_version` = 1.
5. **P4, weeks 1 to 8 on mainnet.** Expect near-zero network emission (EMA warm-up plus the gate), miner influx within days, and copy and probe attempts in week 1.
   - Gate: copy and probe detections working and published.
6. **P5, month 12 onward.** Conviction-ownership exposure begins.

### Gaps
- I found no published team-size or calendar data for recent (2026) subnet launches.
- I found no post-mortem giving a full idea-to-mainnet timeline.
- I found no 2026 Yuma accelerator cohort timeline.
