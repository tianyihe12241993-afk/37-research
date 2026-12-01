# A. SN24 "Ms. Computer": what it is, as of 2026-11-23

Written 2026-11-23T06:18Z by a read-only research worker. These are facts only; there is no design advice.
Labels: **VERIFIED** = read in a primary source (file:line, URL + fetch date, or chain query);
**INFERENCE** = derived from verified facts; **UNKNOWN** = no source found.

Abbreviations for sources:
- `REPO` = /home/dev/mscomputer/mscomputer-miner (public miner repo). Docs cited at local v0.2.1 29a4944.
  The docs match origin/main v0.3.0 eb1b863 (the version on our miners) except for CHANGELOG.
  Go code is cited at `origin/main` (read via `git show origin/main:<path>`).
- `LLMS` = /home/dev/mscomputer/ref/llms.txt. It is byte-identical to https://ms.computer/llms.txt fetched 2026-11-23 06:14Z.
- `STATE` = /home/dev/mscomputer/STATE.md (our own log, newest at top). `ORI` = /home/dev/mscomputer/ORIENTATION.md.
- `CLI` = strings from /home/dev/mscomputer/competition/home/.local/share/mscomputer/versions/0.2.6-linux-amd64/mscomputer.
  I only ran `strings` on it. I did not execute it.
- `WEB` = pages fetched 2026-11-23 ~06:14Z, saved under
  /tmp/claude-1000/-home-dev/1806759e-fbbc-4b17-b057-173fc29a21e9/scratchpad/web/
- `CHAIN` = my own read-only finney query at block 9567551 (2026-11-23 ~06:17Z). It used the interpreter from the collector's cron line.

---

## Q1. Workload kinds

### static-site-v1
- **VERIFIED** The miner holds a cache of 8 GiB. The largest site is 256 MiB. Sites are **verified, then served**: content is hash-checked before serving. Past the in-flight bound the miner returns a fixed 503. Validators check the server implementation digest. Sources: `REPO docs/miner-static-sites.md` L7-24, L63-96, L126-133.
- **VERIFIED** Each site has three replicas on three operators, verified at the edge. The homepage says "free at launch" (WEB ms.computer root).
- **VERIFIED** One of our sites reached `route_active` with "Every static replica passed edge admission": bytes_verified ~73.65 MB, responses_verified 786 (= 3 x 262 files). Another hit `STATIC_ADMISSION_FAILED`, "edge did not verify every replica" (`STATE` L175-177).
- **VERIFIED** Miners have no role in upload verification. That code is private (`STATE` L181, L849-850).

### organic-oci-v1 / oci-image-v1 (container apps)
- **VERIFIED** The `small-v1` profile is 1 CPU, 1 GiB RAM, 256 processes, read-only root, 64 MiB /tmp, user 65532, no capabilities and **no egress**. The smoke test is `GET /` returning 200 twice within 60 s (`LLMS` L43-50; `REPO docs/miner-oci-runtime.md` L37-45).
- **VERIFIED** These are not supported: env vars/secrets, databases, volumes, workers, multiple services, WebSockets/streaming, request body >1 MiB, response >16 MiB (`LLMS` L30-33; `REPO docs/protocol.md` L141-165).
- **VERIFIED** Acceptance is a startup health check, and there is "no health loop after ready" (`miner-oci-runtime.md` L8-58, L52). Egress is denied: apps sit on an internal bridge (L66-91).
- **VERIFIED** Miner budget priority is sandboxes > apps > static. The app default is 5 GiB / 20 copies (`miner-oci-runtime.md` L118-167).
- **VERIFIED** Images can be read by every miner and are public (`LLMS` L86).
- **VERIFIED** Each app has a one-time application secret, and it is the only authority over the app (`LLMS` L101-104). An app is removed by teardown (`APPLICATION_ALREADY_LIVE`, `LLMS` L116-119). The newer CLI docs add in-place redeploy for container apps (`/home/dev/mscomputer/competition/dl/cli_docs_agents.txt`).
- **VERIFIED** Our first organic app was placed on m1 on 11-21 06:00Z (`STATE` L290).

### sandbox-lease-v1 (+ sandbox-ops-v1)
- **VERIFIED, isolation**: each sandbox runs in a gVisor `runsc` sandbox on a dedicated dockerd. Docker-in-docker is optional (`docker:28.3.3-dind`). Sources: `REPO docs/miner-sandbox-gvisor-backend.md` L1-7, L116-171; `docs/sandbox-docker.md`. The operator docs state: "gVisor isolates the host from customer code, not customer code from the operator" (gvisor doc L244-288).
- **VERIFIED, egress**: only public IPv4 is reachable. Private and metadata ranges are denied, SMTP is blocked, and bandwidth and connections are limited (gvisor doc L188-218). There are no secrets, no inbound ports, no GPU and no private registries (L244-288).
- **VERIFIED, resources**: the customer sandbox has a fixed size of 1 vCPU / 4 GiB / 10 GiB disk. "public API refuses any other resources (UNSUPPORTED_RESOURCES)" (`miner-quickstart.md` L100-123). The CLI has the same wording: "the only size supported at this time" (`CLI`). The mandatory miner floor is 2 vCPU / 6144 MiB / 20480 MiB, with an image cap of 10240 (gvisor doc L220-237). A miner runs at most 8 sandboxes (`miner-installer.md` L96-121).
- **VERIFIED, lifecycle**: reservation, then lease, renewal, release, receipt. `Env` is always `{}` (`pkg/protocol/sandbox_v1.go` L18-140). MaxHold is 2 min, MaxLeaseWindow 15 min (renewable), grace 30 s, direct-files port 8094 (`pkg/sandbox/vocabulary.go` L20-80).
- **VERIFIED, ops**: exec_start/run/read/cancel, file_*, lease_status, lease_usage, network_set. Limits: op window 60 s, exec timeout up to 24 h, output 16 MiB, file write 256 MiB (`pkg/sandbox/ops_v1.go` L17-101). For lease_usage the code says "nothing scores or bills by it" (same file; CHANGELOG v0.3.0).
- **VERIFIED, who requests**: the CLI has `mscomputer sandbox create [--snapshot NAME] [--ttl SECONDS] … renew … exec … delete`. "a sandbox cannot pause". Auth uses an `mct_` API token or an `msk_` project key (`CLI`). The website pitch: "A private, isolated computer you rent by the hour… let an AI agent work safely… CPU and memory recorded in a signed lease… Trusted hardware only" (WEB root).
- **VERIFIED, proof of service**: there are signed lease/receipt documents. Receipt capacity is "self-reported diagnostics and never raise the capacity a validator places against" (`sandbox_v1.go`). For edge traffic, the miner signs a Merkle batch of response receipts every second (`pkg/miner/receipts.go` L25-34). `--response-receipts on` is required (`miner-quickstart.md` L157-171).
- **VERIFIED** m1's lifetime totals by 11-20: 62 leases, 2490 ops, 23 renewals, 18 qualification jobs, 0 app deploys (`STATE` L330-341).
- **UNKNOWN** Which of those leases came from paying customers and which were validator tests. Nothing in the miner-visible data says who the requester is.

## Q2. Platform verification

- **VERIFIED, qualification**: the validator sends a memory-hard (Argon2-style) Merkle fill in two rounds and times it. "FillElapsedMS is a diagnostic; the validator times the request" (`pkg/qualification/qualification.go` L4-9, L40-54, L119-120; `fill.go` L16-50). The job limits are 100 s max, 16 GiB max fill, 4 jobs per hour per validator and a 30 s first-open timeout (`job.go` L39-63). A proof-of-space disk plot follows: 1 GiB chunks, seal plus spot reads, up to 4096 chunks, all marked PROVISIONAL (`plot.go` L18-67; `plot_store.go` L44-60). Qualification also covers a payload download and a ping. It takes "about 4 hours" (`miner-installer.md` L54-83; `ORI` L19-22).
- **VERIFIED** Observed parameters: plot chunks 1 (1.1G); fill capture lanes 4, 8 GiB; payload 32 MiB; 256 openings (`STATE` L559-566). On FR the fill was slow, the validator disconnected, and the weight went to 0 (`STATE` L728-734).
- **VERIFIED, access control**: requests use btauth plus an operator allowlist ("empty denies all"), a validator permit and a minimum stake of 1000 (`docs/protocol.md` L15-37; `miner-quickstart.md` L420-435). The TLS leaf is pinned (protocol L44-54). Endpoint enrollment is signed at api.ms.computer, valid 24 h, renewed every 6 h, and can return `enrollment_disabled` (`miner-endpoint-enrollment.md` L3-20, L75-86).
- **VERIFIED, integrity pins**: the agent sha256 is pinned (`PINNED_AGENT_SHA256`) and the published agent/resources are checked (`README.md` L17-24; `miner-installer.md` L123-136). After a restart the miner runs one verification sandbox (~5 min), with a backoff of 10 min doubling up to 2 h (miner-installer, "Upgrades and restarts").
- **VERIFIED, replica acceptance and health**: "healthy means three miner replicas passed acceptance" (`LLMS` L94-99). The CLI says "served by three miner replicas and was verified through its public URL". Our sites showed "Serving full 3/3" (`STATE` L42, L64, L102).
- **VERIFIED, "Serving origin"**: this means a temporary origin is serving the URL (`STATE` L3; `CLI`: "A temporary origin is serving the public URL"; `LLMS` L94-99).
- **VERIFIED, edge/routing/TLS**: the host pattern is `<slug>-<l><dddd>.ms.computer` (`protocol.md` L116-123). The edge calls the miner at `/runtime/<endpoint_id>` with `X-Ms-Edge-Authorization`, signed by the validator's Go service key (protocol L141-165). DNS for ms.computer, api., mirror., get. and the site hosts all resolves to Cloudflare (104.21.5.46 / 172.67.132.247; `dig` 2026-11-23 06:15Z). Response headers include `server: cloudflare` and `x-ms-edge-upstream: replica`.
- **INFERENCE** The edge/origin service is in a private repo. The CLI Go module path is `github.com/misscomputer/mscomputer-infra/pkg/appcli`, and that repo is not public (GitHub API, 2026-11-23).

## Q3. Centralisation points (all VERIFIED unless marked)
- **One validator.** On CHAIN at block 9567551, only 1 UID holds a validator permit. uid 36 holds 701 weights, last set 64 blocks earlier. The only other weight row on netuid 24 is uid 61, which holds 1 weight, last set 158,184 blocks ago (~22 days), and has no permit. uid 36 is the subnet owner hotkey (`/home/dev/mscomputer/data/uid36_history.txt`; `ORI` L25-30). The validator host is 207.188.7.11 (Dallas, Latitude.sh) (`ORI` L65-67).
- **Single operator control plane.** The following all run on the owner's ms.computer domain: the API, enrollment, the artifact mirror (api.ms.computer/v1/miner-artifacts, mirror login), the edge (behind Cloudflare), upload verification, placement (done on the validator side, with 16 capability features) and the temporary origin. Sources: `miner-quickstart.md` L73-95, L487-510; `STATE` L330-341, L181.
- **Licence.** The miner code is proprietary. The licence allows view, build-unmodified and run-unmodified only for netuid 24, forbids modification and redistribution, and is revocable (`LICENSE` L33-48).
- The owner coldkey changed twice on 11-15 (`STATE` L813). GitHub `misscomputer` is a personal account created 2026-08-21 with 1 public repo (GitHub API, 2026-11-23).
- **INFERENCE** The scoring logic and the edge are both closed, so the operator decides both what counts as work and how it is scored.

## Q4. Product side
- **VERIFIED** The free six-hour token needs no setup (`LLMS` L74-78). The homepage says static hosting is "free at launch". Sandboxes are sold as "rent by the hour", but no price is published anywhere. These pages return 404: /pricing, /sandbox(es), /docs, /terms, /privacy, /competition (WEB 2026-11-23).
- **VERIFIED** Under the AUP (last updated 8 Nov 2026), sites and sandboxes can be used "anonymously or with a project key". "Anonymous sites expire and are deleted after 7 days", and sandboxes can be stopped without notice (WEB /abuse).
- **VERIFIED** The Inference Network is marked "soon": an OpenAI-compatible service on pooled GPUs, gaming rigs and Apple Silicon, with a waitlist form (WEB root).
- **VERIFIED, website competition**: prizes are 1,024 / 800 / 600 α from owner emissions. Entries close 2026-12-06 18:00Z, winners are announced 12-07, entries are posted in Discord "website entries", and each entrant may submit up to 3 sites. **The judging criteria are not published** (`STATE` L246-249).
- **UNKNOWN** Customer counts, revenue, billing for `msk_` project keys and any public roadmap. Generic web searches on 2026-11-23 found no third-party coverage.

## Q5. Emissions (read-only)
- **VERIFIED** The source is `monitor/data/status.json` at block 9567511, 2026-11-23T06:10Z. It covers 1024 UIDs and 145 coldkeys. Emission is 295.2 α/epoch = 5,887.7 α/day = 67.7 τ/day (τ/α 0.011496, tempo 360, 19.94 epochs/day). uid 36 is weighting 701 UIDs; the top share is 0.94%.
- **VERIFIED** The owner/validator coldkey ("Missy", 1 UID) takes 29.5%, about 19.9 τ/day. "tao.bot" (1 UID) takes 17.2% and Kraken (1 UID) about 2% (**INFERENCE**: both are stake dividends). The largest miner farms are: 89 UIDs at 4.95% (~3.35 τ/day), 69 UIDs at 4.2%, 53 at 3.2%, 33, 38 and 26 UIDs. In total, 54 non-validator coldkey groups earn something.
- **VERIFIED** The distribution is flat. At 11-19 (block 9539267), 524 UIDs were weighted, top-1 0.85%, top-10 7.4%, top-100 48.3%. At 11-20 (block 9549804), 617 UIDs were weighted, top-1 1.06%, top-10 9.4%, top-100 56.5%, and 96 sat at the minimum of 0.0153% (`data/w3/sets.jsonl`).
- **VERIFIED** Earnings: median miner 0.41 α/day and mean 4.06. Ours were 4.7 and 6.2 α/day. Churn was 103 registrations per 24 h and 869 per 7 days (`STATE` L166-167). On 11-22 14:25Z, 329 UIDs dropped to the floor (339 of 747 at the floor) (`STATE` L81). Registration costs 0.1 TAO and immunity is 10,800 blocks (`ORI` L25-30).

## Q6. What our observations say about scoring (all INFERENCE)
- The scoring code is not public. No source states a formula, so the formula is **UNKNOWN**.
- Weights moved with no test traffic (`STATE` L305-306). There is no persistent order: tiers rotate every 2-3 h. Spearman is 0.64 between consecutive sets and 0.11 between 3 h windows (`ORI` L44-53; `STATE` L525-534).
- Weights correlate with sandbox ops (+0.51), leases (+0.21) and capabilities (+0.30), and negatively with qualification (-0.32) (`STATE` L525-534). Our 5/5 checks fit a trailing ~3 h sandbox-work window (`STATE` L359-364). The first weight arrives about 4.5 h after registration, with no ramp (`ORI` L44-53). Validator-side zero events recover in about 50 min (`STATE` L313-325).
- We have seen no evidence that static or app serving moves weights. Our sites and apps went live with no visible weight change. That link is not tested.

## Contradictions found (VERIFIED as text; which one is current is UNKNOWN)
1. `LLMS` L94-99 says "prelaunch origin-only mode, miner placement is disabled". Yet our deployments reached "Serving full 3/3", and m1 served other users' static sites (`STATE` L42, L231-234, L849-850).
2. The homepage says dynamic apps run "on two machines at once". `LLMS` and `CLI` say three miner replicas.
3. Anonymous site lifetime: the AUP says 7 days, while `LLMS` describes the site staying up until teardown.

## Biggest unknowns
The scoring formula. Whether any sandbox or app traffic comes from paying customers. Sandbox pricing and billing. The edge/origin implementation (private repo). The competition judging criteria. Which of each contradictory pair above is current.

Side note (no action taken): at 2026-11-23 06:15:41Z, https://hull-landscape-i4367.ms.computer returned HTTP 503 (text/plain, no `x-ms-edge-upstream`). `STATE` shows a Hull redeploy in progress at that time.
