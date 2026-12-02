# AK — Gamma, subnet leasing, collateral, buyback paths (2026-12-02)

Written 2026-12-02 16:32Z, §4a added 16:36Z (`date -u`). This is read-only research. Nothing was signed or submitted, and no wallet or key was used.
Labels: **VERIFIED** means read in source (file:line), in the official docs, or on chain at the stated block. **INFERENCE** means my reading. **UNKNOWN** means not found.
Source tree: `ref/subtensor`, local HEAD a68c6e8c6 (2026-11-21). After `git fetch`, the newest tag is **v497** = origin/main 24e1fc7b1 (2026-11-25). Line numbers below are from local HEAD unless marked origin/main. Only one gamma code change landed after HEAD: 7f92c988b, which is in v497. See §1.10.
Chain: finney, block **9,635,405** (gamma) and **9,635,414** (leases, emission vectors), read about 16:30Z. Read with bittensor SDK 10.5.0 `substrate.query`/`query_map`.

## 5-line answer
1. Gamma is a non-transferable, non-redeemable on-chain credit, fixed at 1 gamma = $1. A customer coldkey mints it by paying TAO: the chain buys the subnet's alpha, burns it, and values the result with a root-appointed TAO/USD oracle. Minting can also burn alpha stake the customer already holds. The credit sits in a deposit keyed by a throwaway "API-key" hotkey. That hotkey spends it fee-free at a service hotkey that the subnet owner or a validator has listed on chain.
2. **The service receives nothing on chain.** A spend destroys the gamma and adds to a public `GammaSpent(netuid, service, hotkey)` counter. The provider reads that counter, credits the hotkey's balance in its own off-chain database, and authenticates API calls by `btauth/1` hotkey signatures. All the economic value goes to alpha holders: TAO enters the pool and alpha is burned.
3. There is no official or third-party card/fiat-to-gamma portal that I could find. Every documented path starts from TAO or alpha held in a wallet. Billing a customer in dollars and doing `add_stake_burn` ourselves has the same token effect as their mint: the same buy and the same burn. It creates no gamma and no on-chain proof of customer spend.
4. Gamma is live and in real use. 24 subnets have it enabled and 21 list a service. There are 208 deposits holding 24.9k gamma, and **131.4k gamma ($131k) has been spent since the GammaSpent counter was added (about 11-19); 104k of that in the last 7 days**, 85% of it at Lium (SN51). About 78% of Lium's spend comes from other subnets' "gamma emission", not from outside customers. The biggest outside-customer totals are SN80 OpenRoboto (8.3k), SN28 SayGM (6.5k) and SN117 everyframe (2.6k).
5. Subnet leasing (crowdloan → `register_leased_network`) works in code but **has never been used on mainnet** (`NextSubnetLeaseId` = 0). All 16 mainnet crowdloans paid a plain `target_address`. Collateral is an optional miner-registration bond and does not apply to an owner. The one official buyback-and-burn call besides gamma is `add_stake_burn`, which anyone can call and which has no rate limit.

Surprises: (a) a subnet can pay up to 10% of its own emission per target, at most 16 targets, into **other** subnets' gamma. Five subnets do this into Lium today, so Lium earns gamma revenue from subnets as well as from customers. Being on the root whitelist for this is a demand channel. (b) A burn slot in the emission vector does **not** raise `MinerBurned`, so it carries no TAO-share penalty (§8).

---

## 1. Gamma lifecycle

### 1.1 Switches — VERIFIED
- Network-wide `GammaEnabled` is root-only: admin-utils `sudo_set_gamma_enabled`, lib.rs:3005-3014 (call_index 118). On chain it is **true**.
- Per-subnet `SubnetGammaEnabled` is set by the subnet owner or root: `sudo_set_subnet_gamma_enabled`, admin-utils lib.rs:2973-3003 (call 117). The owner is rate-limited and blocked during the admin freeze window, and root netuid 0 is refused. The default is false (docs `hyperparameters/gamma-enabled.mdx`).
- A mint needs both flags, plus subtoken enabled: `ensure_gamma_mintable`, gamma.rs:20-28. Turning a flag off stops only new mints. Existing deposits can still be spent, moved and closed (docs guides/gamma.mdx).

### 1.2 Minting — VERIFIED
- `mint_gamma(hotkey, netuid, amount_tao, min_amount_out, daily_spend_cap)` is call 166 (dispatches.rs:3155-3176) → `do_mint_gamma` (gamma.rs:332-364). Anyone with TAO can sign it. It takes TAO from the signer coldkey and buys alpha on that subnet's pool, "as staking does without a stake position". It settles the swap fee to the block author, refunds unused TAO, **records a TAO inflow**, and burns the alpha (`buy_and_burn_alpha`, gamma.rs:153-169).
- `mint_gamma_with_stake(origin_hotkey, destination_hotkey, netuid, alpha_amount, …)` is call 167 → gamma.rs:369-402. It burns alpha stake the signer already holds, through `do_burn_alpha`.
- Only alpha **of the same subnet** mints that subnet's gamma. A deposit is keyed by (netuid, hotkey) (lib.rs:4180-4190), so SN51 gamma can only be spent at SN51 services. Gamma emission (§1.8) is the only cross-subnet path.
- Valuation (gamma.rs:130-149; docs "Minting"):
  - `TAO value = alpha_burned × min(SubnetGammaPrice, spot)`, with spot read **before** the trade.
  - `gamma = TAO value × TaoUsdPrice / 1e9`.
  - Amounts are 10^9 units per gamma, and 1 gamma = 1 USD (docs: "One gamma is minted for each dollar the burned alpha is worth").
- `SubnetGammaPrice` is updated every block (stake_utils.rs:123-137, called from block_step.rs:65). It falls to spot at once. It rises by ln2/600 of the gap per block, at most ln2/600 of itself, so it can at most double every ~600 blocks (~2 h).
  - INFERENCE: a mint right after a price pump is valued at the lagging lower price.
  - INFERENCE: the mint's own slippage and pool fee come out of the customer's gamma, because only the alpha actually received is valued.
- Minimums and limits:
  - A mint must credit at least 0.1 gamma (`MIN_GAMMA_AMOUNT`, lib.rs:283-285).
  - TAO input is capped at the add-stake swap limit of 1000 × pool TAO (add_stake.rs:171-184).
  - `min_amount_out` gives slippage protection. The SDK default is 5% below the quote.
  - The runtime API offers `sim_mint_gamma` / `quote_mint_gamma` (rpc_info/gamma_info.rs:68-97).
- Fees: `mint_gamma` is `Pays::Yes`, a normal tx fee, plus the AMM swap fee. `spend_gamma` is `Pays::No` (dispatches.rs:3253).

### 1.3 TAO/USD oracle — VERIFIED
- One oracle account, set by root (`sudo_set_tao_usd_price_oracle`, admin-utils lib.rs:2957-2971; setting it clears the price), feeds `feed_tao_usd_price(price)` at most once per block. The fee is free on success (dispatches.rs:3146-3153; tao_usd_price.rs:31-54).
- The accepted price falls to a lower feed at once. It rises toward a higher feed by at most 66 ppm per block (`TAO_USD_PRICE_MAX_STEP`, lib.rs:293-294), about 2%/h and about 61%/day.
- A mint needs a feed at most 300 blocks (1 h) old (lib.rs:290-291, tao_usd_price.rs:22-27). Otherwise it fails with `TaoUsdPriceUnavailable`.
- Scaling is **10^9 per USD**, now VERIFIED from the docs. D_refresh had this as INFERENCE.
- Live, block 9,635,405: oracle `5G1tkR8SckuTi6r3EVqAkZQ8X5uhjj9vyVFroLyDdQDrhM24`; accepted = feed = 181,694,980,125 → **$181.69/TAO**, fed_at 9,635,392, 13 blocks earlier.
- UNKNOWN: who runs the oracle and what its upstream price source is. Neither code nor docs say.

### 1.4 Where the credit sits — VERIFIED
- `GammaDeposits(netuid, hotkey) → {coldkey, balance, daily_spend_cap}` (lib.rs:718-728, 4180-4190). The index `ColdkeyGammaHotkeys(netuid, coldkey)` holds at most 64 per coldkey per subnet (lib.rs:274-275, 4192-4202).
- One deposit per (netuid, hotkey). The first opener holds the slot. If the hotkey already has a staking owner, only that coldkey can open a deposit at it (gamma.rs:46-78).
- The coldkey that funded the deposit controls it: it sets the cap, moves the balance between its own hotkeys, and closes it when empty. The hotkey can only spend. Staking ownership grants no control over a deposit.
- Moving the balance away revokes an API key (gamma.rs:53-56; `move_gamma` call 160, gamma.rs:404-494).
- **No transfer to another coldkey, and no conversion back to alpha or TAO.** Docs: "Gamma cannot be transferred to another coldkey or converted back". The code has no such extrinsic.
- To "give" someone gamma, you open a deposit at their hotkey. The deposit stays yours and you can pull it back.
- Coldkey swaps move deposits (gamma.rs:641-666). Hotkey swaps move or pause them (gamma.rs:603-639).
- Dissolving or pruning the subnet **destroys all its gamma and clears `GammaSpent`** (docs Limitations; tests/networks.rs:987-993).

### 1.5 Daily spend cap (rate limit) — VERIFIED
- The cap is optional and per deposit. It is a token bucket that refills linearly at cap per 7200 blocks, up to cap (gamma.rs:93-104; `GAMMA_REFILL_BLOCKS`, lib.rs:280-281).
- cap = 0 pauses the deposit. Any other cap must be at least 0.1 gamma (gamma.rs:111-119).
- It is set with `set_gamma_deposit_daily_spend_cap` (call 163). A mint can name the cap; a mismatch with an existing cap fails (gamma.rs:171-215).
- Pool rule: a hotkey can have only **one spend pending per subnet** until it lands in a block (extensions/subtensor.rs:520-531).
- Live: of 208 deposits, 185 have no cap, 20 are capped and 3 are paused.

### 1.6 Services ("listed on the subnet") — VERIFIED
- `set_service(netuid, hotkey, url)` is call 169 (dispatches.rs:3262-3276; serving.rs:162-194).
  - It is signed by the coldkey that owns the hotkey.
  - The hotkey must be registered on the subnet **and** either hold a validator permit or be the subnet owner hotkey signed by the subnet owner.
  - The only stored field is `ServiceInfo { url }`, at most 256 bytes (lib.rs:491-496, 296-297). An empty url removes it.
- The service is removed when its neuron deregisters (tests/uids.rs:53-67). It follows a hotkey swap.
- **Miners cannot list a service.** Only validators with a permit and the owner can.
- The url points to a JSON document. Its convention is off chain, in docs guides/services.mdx: `name`, `description`, `publishers[{netuid,hotkey}]`, `services[{type: openapi|mcp|http, endpoint}]`, `payments[{type: "gamma", signature: "btauth/1", balance: url} | {type: "x402"}]`. The chain does not validate it.
- On a leased subnet, the beneficiary acts through its `SubnetLeaseBeneficiary` proxy.

### 1.7 Spending and how a provider verifies — VERIFIED
- `spend_gamma(service, netuid, amount)` is call 168 (dispatches.rs:3247-3261; gamma.rs:542-601).
  - It is signed by the **deposit hotkey**. Since 2026-11-19 (commit 027c16fc4) there is no separate "spender".
  - `service` must have a `Services` entry on that subnet.
  - amount ≥ 0.1, or the whole balance; ≤ balance; ≤ cap allowance.
  - The gamma is **destroyed**, and `GammaSpent(netuid, service, hotkey) += amount` (lib.rs:4205-4217). Event `GammaSpent`.
  - Invalid spends are refused at the transaction-pool stage, so the spend can safely be free (extensions/subtensor.rs:130-136, 983-1000).
- **What the provider receives on chain: nothing.** Docs: "Spent gamma pays the service nothing on chain: the burned alpha's value accrues to the subnet's alpha holders."
- Provider side (docs services.mdx "Accepting gamma"):
  1. At a finalized block, read `GammaSpent` for each hotkey at each of your published service hotkeys.
  2. Credit the increase since your last read to that hotkey's off-chain balance.
  3. Store `RegisteredSubnetCounter` and reset if it grows, because the netuid was reused.
  4. Handle the `NetworkRemoved` block from events.
- Request authentication is `btauth/1` (docs guides/signed-requests.mdx). Headers are `X-Bittensor-Hotkey`, `-Receiver`, `-Nonce` (nanoseconds), `-Signature`, and others. They are built with `bt.http_auth.sign` and checked with `bt.http_auth.verify`, which rejects wrong receiver, stale, replayed and bad-signature requests.
- So the "API-key hotkey" is just a keypair. It needs no registration and no TAO, and the customer holds it.
- Live examples of the provider side (web, fetched 2026-12-02):
  - SayGM: "credits $1 per gamma … a few minutes after the spend finalizes … non-refundable"; HTTP 402 on insufficient balance (https://saygm.com/gamma/guide.md).
  - ms.computer: per-second billing, 402 / 429, at most 600 signed requests per minute per hotkey (https://api.ms.computer/services.json).
  - Lium: "Gamma spent at Lium's service hotkey becomes the hotkey's USD balance" (https://lium.io/api/gamma/service.json).
- Refunds and expiry: none on chain, and gamma does not expire (code has neither). A provider's own off-chain balance may carry its own terms; SayGM says non-refundable.

### 1.8 Gamma emission (subnet-to-subnet) — VERIFIED
- A subnet owner (or root) can put up to **16 gamma shares**, each **at most 10%** of alpha_out, into the emission split with `sudo_set_subnet_emission_weights_v2` (admin-utils lib.rs:3031-3068; emission_weights.rs:79-86).
  - The target subnet must have gamma enabled **and be whitelisted by root** (`sudo_set_subnet_gamma_emission_whitelisted`, call 121, admin-utils lib.rs:3070-3092).
  - Leased subnets cannot do this.
- Each epoch the paying subnet's alpha is sold (2% slippage bound), the TAO buys and burns the target's alpha, and the gamma is credited to the **paying subnet owner's deposit at its owner hotkey on the target** (gamma.rs:240-328; run_coinbase.rs:358-367, 549).
- Since v495 (commit 7f92c988b, in v497) a newly opened emission deposit has no cap (origin/main docs).
- Live whitelist: 19, 24, 28, 51, 53, 75, 94, 117.
- Live payers, from `SubnetGammaEmission`:

| payer | share | target |
|---|---|---|
| SN3 Teutonic | 10% | SN51 |
| SN97 Ingot | 10% | SN51 |
| SN120 Affine | 10% | SN51 |
| SN81 Reliquary | 8% | SN51 |
| SN91 cascade | 3% | SN51 |
| SN76 Ormas | 3% | SN28 |
| SN76 Ormas | 5% | SN53 |
| SN93 Bitcast | 0.1% | SN28 |
| SN93 Bitcast | 0.1% | SN53 |

### 1.9 Total counts — VERIFIED (chain)
See §4.

### 1.10 Version history — VERIFIED (git)
- Gamma and the TAO/USD oracle shipped in "Release 487 — Gamma + Quantum-Resistant Wallets" (8b2a978a9, 2026-11-04). The RootData announcement is dated 2026-11-11.
- Later changes:
  - 0b9d7403b, Release 489.
  - 027c16fc4 (2026-11-19): the deposit hotkey spends; the separate "spender" is gone. Call indices 158/159/162/164/165 were retired (dispatches.rs:3230-3232; migration `migrate_drop_gamma_spenders`).
  - e188d6eab (2026-11-20): hotkey-swap / sub-0.1 cap fixes.
  - 7f92c988b (2026-11-23, in v497): emission deposits open uncapped.
- The newest tag I looked at is v497. I found no newer tag upstream.

## 2. Effect on the token

- **VERIFIED: minting burns alpha, but "burn" is a specific accounting term.**
  - `burn_subnet_alpha` (coinbase/alpha.rs:51-58 → alpha-assets lib.rs:367-375) only adds to the `AlphaBurned` counter. It does **not** reduce `SubnetAlphaOut` or `TotalAlphaIssuance`.
  - "Recycle" (alpha.rs:38-49 → alpha-assets lib.rs:377-388) reduces both `SubnetAlphaOut` and `TotalAlphaIssuance`.
  - The minted alpha comes out of the pool, which raises `SubnetAlphaOut` (stake_utils.rs ~1017), and is then destroyed. No holder has it.
  - INFERENCE: circulating, holdable alpha goes down by the burned amount, while issuance counters still include it.
- **VERIFIED: a TAO mint is a pool buy.** TAO enters `SubnetTAO`, alpha leaves the pool, and the spot price rises. It also calls `record_tao_inflow` (gamma.rs:166), the same flow accounting as `stake-burn` (docs).
- **VERIFIED: emission share is EMA-price based, not flow based.** `get_shares` = EMA-price shares × (1 − MinerBurned), then the gate (subnet_emissions.rs:351-380). The flow-share functions are `#[allow(dead_code)]` (subnet_emissions.rs:132-160, 257).
  - INFERENCE: a gamma mint affects emission share only by lifting spot, and through it the EMA price. The TAO-flow record is currently not used for shares.
- **VERIFIED: gamma burns do not touch `MinerBurned`.** `MinerBurned` is set only from miner incentive withheld to owner/immune hotkeys (run_coinbase.rs:797-868).
- Pruning rank: no direct link found. INFERENCE: it acts only through price, like any buy.
- **VERIFIED side effect:** `AlphaBurned` is subtracted from the alpha base in the one-year ownership-takeover test (staking/lock.rs:1099-1117: a hotkey needs >18% of `SubnetAlphaOut − ProtocolAlpha − AlphaBurned` in conviction).
  - INFERENCE: heavy burning slightly lowers the absolute conviction needed to take over a subnet older than one year.

## 3. Practical customer path for a fiat company

- VERIFIED (docs, SayGM guide, RootData 2026-11-11): every documented path is "hold TAO (or the subnet's alpha) in a Bittensor coldkey → `btcli gamma mint` / SDK `MintGamma` → spend with the API-key hotkey".
  - I found no card/fiat → gamma on-ramp: not official, not third party, and not on any service doc I fetched.
  - A web search for a Gamma portal found only generic card → TAO exchanges (Changelly, Kraken, …).
  - So UNKNOWN / not found, rather than proven absent.
- INFERENCE: a non-crypto customer would need either:
  - (a) to buy TAO on an exchange, run a wallet, mint, and sign requests with a hotkey; or
  - (b) to let the provider do it: bill dollars off chain, and have the provider buy and burn alpha.
- Is (b) "equivalent" to gamma? VERIFIED from code:
  - `add_stake_burn` (call 132, dispatches.rs:2762-2773; recycle_alpha.rs:131-171) does a pool buy plus `burn_subnet_alpha`. It has the same pool effect, the same `AlphaBurned` counter and the same price impact as a TAO mint (docs say mint uses "the same pool and flow accounting as stake-burn").
  - Differences:
    - No gamma or `GammaSpent` record is created, so there is no public, customer-attributable on-chain proof of revenue.
    - `add_stake_burn` goes through `do_add_stake`, so it needs an existing hotkey account and creates and then removes a stake position. Gamma mint does neither.
    - Gamma valuation uses min(gamma price, spot) × oracle. A plain buyback has no USD valuation.
  - A third option: the provider mints gamma itself into deposits keyed by API-key hotkeys it hands out (or holds). The docs allow funding a deposit at someone else's hotkey while keeping control. This produces on-chain `GammaSpent` records. INFERENCE: it is chain-identical to customer minting, except that the funding coldkey is the provider's.

## 4. Live usage (block 9,635,405) — VERIFIED (chain read)

- `SubnetGammaEnabled` = true on **24** subnets: 19, 22, 23, 24, 25, 28, 37, 51, 53, 58, 64, 75, 76, 80, 81, 91, 94, 103, 105, 110, 112, 117, 118, 127. On 11-23 it was 13.
- 208 deposits, 119 coldkey-subnet indexes, **24,923 gamma outstanding**.
- 21 services listed. **251 `GammaSpent` rows totalling 131,379 gamma.**

| netuid | name | deposits (non-zero) | balance γ | service url | spent γ (spender hotkeys) |
|---|---|---|---|---|---|
| 51 | lium.io | 22 (10) | 6,396.6 | lium.io/api/gamma/service.json | **112,076** (16) |
| 80 | OpenRoboto | 74 (74) | 10,784.9 | openroboto.ai/ | 8,275 (67) |
| 28 | SayGM | 12 (9) | 534.4 | saygm.com/services.json | 6,467 (11) |
| 117 | everyframe.studio | 19 (14) | 3,599.8 | app.everyframe.studio/services.json | 2,572 (15) |
| 53 | engy | 17 (11) | 897.6 | engy.ai/services.json | 998 (15) |
| 75 | Hippius | 9 (7) | 878.8 | api.hippius.com/…/service.json | 466 (9) |
| 24 | ms.computer | 13 (4) | 1.1 | api.ms.computer/services.json | 427 (83) |
| 64 | Chutes | 8 (3) | 1.0 | api.chutes.ai/gamma/services.json | 42.8 (7) |
| 58 | Attune | 1 (1) | 1,784.9 | api.robotensor.ai/services.json | 25 (1) |
| 94 | Cathedral | 11 (3) | 3.3 | cathedral.computer/v1/gamma/services.json | 17.1 (11) |
| 19 | blockmachine | 4 (2) | 0.7 | blockmachine.io/services.json | 4.6 (4) at a delisted service |
| 127 | Zils | 4 (1) | 1.9 | training.zils.ai/…/services.json | 4.1 (4) |
| 76 | Ormas | 4 (3) | 2.1 | api.ormas.ai/services.json | 2.2 (3) |
| 91 | cascade | 3 (1) | 2.7 | api.cascade.industries/services.json | 1.4 (3) |
| 110 / 118 | Green Compute / Ditto | 1 / 1 | 0 | listed | 0.22 each |
| 22, 25, 81, 103, 105 | Desearch, UR, Reliquary, Terza, Beam | 0-2 | ≤33 | listed | 0 |
| 23, 37, 112 | Trishool, Aurelius, THOR | 0 | 0 | none | 0 |

- 20 of the 21 services are on the owner hotkey. Green Compute (SN110) is the only one listed by a validator.
- **Spend at Lium by source:**

| source | gamma |
|---|---|
| SN120 Affine owner hotkey | 55,566 |
| SN3 Teutonic owner hotkey | 19,504 |
| SN97 Ingot owner hotkey | 10,324 |
| SN91 cascade owner hotkey | 1,158 |
| SN81 Reliquary owner hotkey | 1,042 |
| other hotkeys | 24,483 |

  - So about 78% comes from gamma-emission deposits of other subnets.
  - INFERENCE: those are training/compute subnets paying Lium for GPUs out of their own emission.
  - All spend at SN28, SN80, SN24 and SN75 is from non-owner hotkeys (customers, or the owners' own test keys; this cannot be told apart on chain).
- Patterns: SN80 spends are mostly exactly 25 gamma per hotkey (median 25, max 1,200, 67 hotkeys); INFERENCE: fixed-price packs or a promotion. SN24 has many small spenders (median 1.5 γ, 83 hotkeys).
- Gamma-emission deposits held at owner hotkeys: SN120 → SN51 has 4,823 γ unspent; SN76 → SN28 / SN53 has 522 / 868 γ, **paused (cap 0)**.
- History (archive): see §4a.
- Publicly advertising gamma payment, from service docs I fetched: Lium, SayGM, ms.computer. The other urls above are listed on chain; I did not fetch them.

### 4a. Growth over time (archive) — VERIFIED (archive read, finished 16:36Z)
Same storage read at the same block offsets (7,200 blocks/day) before block 9,635,405:

| block | days ago | GammaSpent total γ | deposit balance γ | deposits | SN51 spent | SN80 spent | SN28 spent | TAO/USD |
|---|---|---|---|---|---|---|---|---|
| 9,585,005 | 7 | 27,406 | 24,398 | 131 | 22,577 | 4,450 | 2.7 | n/r |
| 9,613,805 | 3 | 74,236 | 36,108 | 164 | 59,416 | 4,450 | 6,389 | 184.04 |
| 9,628,205 | 1 | 96,127 | 46,867 | 187 | 77,695 | 7,825 | 6,436 | 185.46 |
| 9,635,405 | 0 | 131,379 | 24,923 | 208 | 112,076 | 8,275 | 6,467 | 181.69 |

- About **104k γ was spent in the last 7 days, and 35k in the last day**, of which 34.4k was at SN51. The SN51 deposit balance fell from 28.7k to 6.4k in that day. INFERENCE: the SN51 spend is a large gamma-emission deposit being drained, not many small customers.
- **Caveat on 'cumulative'.** The `GammaSpent` storage was added in commit 027c16fc4 (2026-11-19). At block 9,534,605 (14 days ago, about 11-18) the archive returned `StorageFunctionNotFound` for it, and the deposit read there returned 0, which I treat as a decode failure, not as a real zero. So the 131k is spend **since that runtime upgrade**, not since gamma launched (11-04). Spend between 11-04 and that upgrade is UNKNOWN.
- 21 days ago: the archive refused the read ("Historical work rate limit exceeded"). Not read.

## 5. Subnet leasing (leasing.rs + pallet_crowdloan) — VERIFIED (code), live

### Mechanism
1. A creator runs `Crowdloan.create(deposit ≥ 10 TAO, min_contribution ≥ 0.1 TAO, cap, end, call = SubtensorModule.register_leased_network(emissions_share, end_block), target_address = None)`.
   - Duration is 7-60 days (runtime lib.rs:1510-1521; crowdloan lib.rs:333-438).
   - At most 500 contributors.
2. Contributors call `contribute` until `raised == cap`.
3. The creator calls `finalize` (crowdloan lib.rs:615-700). This dispatches `register_leased_network` with `CurrentCrowdloanId` set.
4. `do_register_leased_network` (leasing.rs:69-176):
   - **The caller must be the crowdloan creator, who becomes the beneficiary** (leasing.rs:79-83).
   - It derives a synthetic lease coldkey and hotkey from blake2("leasing/coldkey"|id) (leasing.rs:658-668).
   - It moves all raised TAO there and registers the subnet, paying the lock.
   - It grants the beneficiary a `SubnetLeaseBeneficiary` proxy over the lease coldkey to operate the subnet.
   - Each non-beneficiary contributor gets `share = contribution / raised` (`SubnetLeaseShares`).
   - The unused cap is refunded pro rata, and the remainder goes to the beneficiary.
   - It marks `SubnetCreatedViaLease`.
   - It sets the lease hotkey take to 0.

### Payout
- `distribute_leased_network_dividends` (leasing.rs:482-640): **contributors get `emissions_share` (a Percent) of the owner cut**, split by share and paid as alpha stake every `LeaseDividendsDistributionInterval` = 100 blocks (runtime lib.rs:1074).
- The beneficiary gets the rest of the owner cut, including the "contribution" share of its own deposit.
- Payments that fail are deferred per contributor.

### End of lease
- `end_block` is optional. None means a perpetual lease: contributors are paid forever and the beneficiary never gets direct ownership.
- After `end_block`, the beneficiary calls `terminate_lease(lease_id, hotkey)`, with a hotkey it owns (leasing.rs:177-310). This settles debts and hands over `SubnetOwner`, the owner hotkey and the residual stake. The proxy is removed.

### Constraints
- **Lease-created subnets can never set the owner slot below the default 18%**, even after the lease ends (emission_weights.rs:507-512, 250-252; lib.rs comment at `SubnetCreatedViaLease`).
- They cannot have gamma shares (errors.rs:502-503).

### Beneficiary vs owner keys
- The registered owner coldkey is the synthetic lease account. The beneficiary is a different key: the crowdloan creator.
- The beneficiary cannot be chosen separately from the creator.

### Live (block 9,635,414)
- `NextSubnetLeaseId` = **0**, `SubnetLeases` empty, `SubnetCreatedViaLease` empty. VERIFIED: **no lease has ever been created on mainnet.** The id only increments, and I found no migration that resets it.
- `Crowdloan.Crowdloans`: 16 present (`NextCrowdloanId` = 17). **All are finalized and all used `target_address`, none a call.** So they were plain fundraises paid to an account, with off-chain terms.

| creator | crowdloan ids | caps (TAO) | contributors |
|---|---|---|---|
| 5GnGf… | 5-12 | 100-200 | 4-15 |
| 5GNXV… / 5Fbh2… | 13-15 | 525, 300, 500 | 47, 28, 24 |
| 5H8UN8… | 2 | 440 | 104 |

  - Which subnets these funded: UNKNOWN (not traced).
- Current lock cost: τ252.41 (`get_subnet_burn_cost`, same block). At $181.69 that is about **$45.9k**. INFERENCE: this is the cap a lease crowdloan would need to raise right now, plus fees.
- EVM: `LeasingPrecompile` at 0x…080a, with `createLeaseCrowdloan(...)` and `terminateLease(...)` (origin/main docs/guides/evm/precompiles/leasing.mdx).

## 6. collateral.rs — VERIFIED

- It is **miner registration collateral**, opt-in per subnet via the hyperparameter `CollateralLockShare` p (default 0) (collateral.rs:1-18; docs guides/mining/collateral.mdx).
- When p > 0:
  - A share p of the floating neuron-registration price is staked and locked on the registering hotkey, instead of burned.
  - It is released at `CollateralDrainRatio` k alpha per alpha of emission the hotkey earns.
  - It is never directly withdrawable and survives deregistration.
- Miners can also post voluntary deposits: `add_collateral`, `set_min_collateral` (the "Lium-style per-machine deposit" pattern in the docs).
- It has nothing to do with the subnet registration lock or with owners.
- Live: `CollateralLockShare` is non-zero on SN50 Synth (0.5), SN82 Noah (~0.95) and SN122 CookingTAO (0.5). Zero entries exist for 24, 65 and 111.
- INFERENCE: it matters to a new owner only as an optional anti-sybil tool for miner registrations.

## 7. Other buyback / revenue-routing paths — VERIFIED unless marked

- `add_stake_burn(hotkey, netuid, amount, limit)`, call 132, documented in code as "aka Subnet buyback" (dispatches.rs:2760-2773). It is the docs' `btcli tx stake-burn`.
  - **Anyone** can sign it; there is no owner check.
  - Its old rate limit (`SubnetBuybackRateLimitExceeded`) was removed by migration `migrate_remove_add_stake_burn_rate_limit` (2026-05-05). The error remains only as a definition.
- Others:
  - `burn_alpha` (call 102): burn your own stake; `AlphaBurned` only.
  - `recycle_alpha` (call 101): reduces `SubnetAlphaOut` and issuance.
  - The chain extension's `do_add_stake_recycle` / `do_add_stake_burn_permissionless` (recycle_alpha.rs:173-216) let ink! contracts compose buyback and burn.
- Emission-vector burn/recycle slots are a supply sink but not a revenue path (§8).
- Gamma emission whitelisting (§1.8) is the only on-chain way for *other subnets* to route value into a subnet's alpha.
- Protocol buybacks (docs concepts/emissions.mdx): uninjectable TAO buys alpha, held as protocol-owned alpha. This is automatic, not owner-controlled.
- x402 appears in the services document schema as a second payment type. It is off chain and does not touch alpha. INFERENCE: it is a path to plain dollar or stablecoin revenue that does not touch alpha.

## 8. Emission vector [burn, recycle, owner, validator, miner] (coordinator question)

### (a) Do burn/recycle slots count toward MinerBurned? VERIFIED: no.
- Burn and recycle slots are taken from alpha_out each block, before anything reaches the miner bucket (run_coinbase.rs:301-318).
- `MinerBurned` = `withheld_incentive / total_incentive`, both computed only over **miner incentives** at the epoch (run_coinbase.rs:797-868).
  - `withheld` is miner incentive that lands on owner/immune hotkeys (`get_owner_hotkeys`, run_coinbase.rs:725-760), whether recycled or burned per `RecycleOrBurn`.
  - The burn/recycle slots never enter either number.
- The TAO share is multiplied by (1 − MinerBurned) (subnet_emissions.rs:363-380).
- INFERENCE: routing up to 33% of alpha emission to burn/recycle via the vector costs no TAO share, while sending miner incentive to owner hotkeys does.

### (b) Burned vs recycled alpha — VERIFIED

| | Burn | Recycle |
|---|---|---|
| Effect | `AlphaBurned += x` only (alpha.rs:51-58; alpha-assets lib.rs:367-375) | `SubnetAlphaOut −= x` and `TotalAlphaIssuance −= x`, `AlphaRecycled += x` (alpha.rs:38-49; alpha-assets lib.rs:377-388) |
| Emission-slot alpha | Was first added to `SubnetAlphaOut` by `resolve_to_alpha_out` (alpha.rs:13-23, run_coinbase.rs:298), so it stays in AlphaOut and issuance but is held by nobody | Removed from AlphaOut and issuance |
| Docs wording | "destroyed (still counts toward issuance)" | "leaves SubnetAlphaOut and TotalAlphaIssuance" (emission-weights.mdx table) |

- Neither touches the pool reserves (`SubnetAlphaIn` / `SubnetTAO`).
- INFERENCE: neither moves the spot price directly.
- INFERENCE: recycle lowers issuance, and issuance feeds the halving and root-proportion math (emissions.mdx: injection cap uses alpha_issuance). Burn does not. I did not trace the halving inputs.
- `AlphaBurned` lowers the takeover threshold base (§2).

### (c) Rate limit and who may change — VERIFIED
- Live `SubnetEmissionWeightsRateLimit` = **360 blocks** (chain, block 9,635,414; default lib.rs:3971-3984). It is keyed per subnet; the first change is free and root is exempt.
- Root sets the limit with `sudo_set_subnet_emission_weights_rate_limit` (admin-utils call 131, lib.rs:3260-3266).
- The vector is changed by the **subnet owner or root**, via `sudo_set_subnet_emission_weights` (call 114, admin-utils lib.rs:2776-2790) or `_v2` (call 120, with gamma shares). Both respect the admin freeze window.
- Bounds (emission_weights.rs:71-77, 490-521):

| slot rule | bound |
|---|---|
| burn + recycle | ≤ 33% |
| owner | ≤ 33% (≥ 18% if lease-created) |
| validator | ≤ 50%, and strictly above root's baseline share |
| miner | ≥ 33% |
| each gamma share | ≤ 10%, at most 16 shares |

### (d) Live non-zero burn/recycle slots — VERIFIED (chain, block 9,635,414)
- Only **2 of 132** subnets:
  - SN7 Allways: burn 0.04, owner 0.25, validator 0.38, miner 0.33.
  - SN114 SOMA: burn 0.19, owner 0.18, validator 0.30, miner 0.33.
  - Both have MinerBurned 0.00.
  - Neither uses the recycle slot.
- The most common vector is [0, 0, 0.18, 0.41, 0.41] (94 subnets).
- Separately, `RecycleOrBurn` (which applies to owner-hotkey miner incentive, not the slots) is set to Recycle on 7, 34, 51, 62, 74, 90, 104, 117 and to Burn on 92 and 103. The rest default to Burn.

---

## Not verified
- I did not follow which subnets the 16 crowdloans funded, or their off-chain terms.
- Who operates the TAO/USD oracle and what its price source is.
- Whether "other" spenders at SN51/80/28 are real outside customers, or owners' own and promotional keys. Chain data cannot tell.
- The service JSON for subnets other than Lium, SayGM and ms.computer was not fetched. OpenRoboto's url is a homepage with no payment info.
- No card/fiat on-ramp found. This is a search result, not proof of absence.
- Halving and other uses of `TotalAlphaIssuance` versus `AlphaBurned` were not traced (§8b).
- Live numbers are single-block reads, plus 3 archive points (§4a). Spend from before the `GammaSpent` storage existed (11-04 to about 11-19) is unknown. The 14-day and 21-day archive points failed.
- Why crowdloan id 16 is missing from storage (probably dissolved; not checked).

## Sources
- Code: `ref/subtensor` at a68c6e8c6 (2026-11-21) and origin/main = v497 24e1fc7b1 (2026-11-25). Files: pallets/subtensor/src/{subnets/gamma.rs, subnets/tao_usd_price.rs, subnets/leasing.rs, subnets/collateral.rs, subnets/serving.rs, subnets/emission_weights.rs, lib.rs, macros/dispatches.rs, macros/events.rs, macros/errors.rs, coinbase/run_coinbase.rs, coinbase/alpha.rs, coinbase/subnet_emissions.rs, staking/stake_utils.rs, staking/recycle_alpha.rs, staking/lock.rs, extensions/subtensor.rs, rpc_info/gamma_info.rs}; pallets/admin-utils/src/lib.rs; pallets/alpha-assets/src/lib.rs; pallets/crowdloan/src/lib.rs; runtime/src/lib.rs.
- Official docs, in repo at origin/main and live at bittensor.com/docs:
  - docs/guides/gamma.mdx (live page checked: https://www.bittensor.com/docs/guides/gamma)
  - docs/guides/services.mdx, docs/guides/signed-requests.mdx
  - docs/hyperparameters/gamma-enabled.mdx
  - docs/concepts/emission-weights.mdx, docs/concepts/emissions.mdx
  - docs/guides/mining/collateral.mdx, docs/guides/evm/precompiles/leasing.mdx
  - docs/tx/stake-burn.mdx
- Web:
  - https://www.rootdata.com/news/824928 (Gamma announcement, 2026-11-11)
  - https://cryptobriefing.com/bittensor-gamma-tokens-subnet-collaboration/ (Sept proposal, search snippet only)
  - https://saygm.com/gamma/guide.md
  - https://lium.io/api/gamma/service.json
  - https://api.ms.computer/services.json
  - https://saygm.com/services.json
- Chain: finney blocks 9,635,405 / 9,635,414; archive for §4a. Raw dumps are in the scratchpad only (not kept).
