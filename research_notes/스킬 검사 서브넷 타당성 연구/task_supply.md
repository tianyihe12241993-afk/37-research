# Task supply and verdict demand for a skill-scanner subnet

Written 2026-12-01 13:03Z. Tags: **VERIFIED** means I read the primary page (or the API response itself). **CLAIMED** means a secondary source, a search snippet, or a figure I did not read on the primary page. "Sibling note" means `../에이전트 스킬 보안 문헌과 시장/` from an earlier research pass. I re-checked none of those, so they carry CLAIMED here. No skills, payloads or IOC lists were downloaded. The API reads used only listing metadata.

## 1. Where new skills appear, at what rate, and whether feeds exist

### Takeaway
ClawHub is the only skill registry with a public, no-auth, cursor-paged "newest first" API plus a batch verdict API, so it is the natural live feed. On 2026-12-01 it was adding about 140 new skills and about 300 new versions a day, far below the March 2026 peak of about 1,150 new skills a day. skills.sh has an API but needs auth and has no new-skill feed. SkillsMP and GitHub are much larger but only reachable by crawling. The official MCP registry has an `updated_since` incremental-sync parameter.

### Cited Findings
**ClawHub (OpenClaw)**
- Public HTTP API, no auth for reads. `GET /api/v1/skills` takes `sort` = `updated` (default), `recommended`, `createdAt` (alias `newest`), `downloads`, `stars`, `name` or `trending`, plus `limit` 1–200 and `cursor`. `GET /api/v1/skills/{slug}/versions` and `/download` return versions and ZIPs. `GET /api/v1/skills/export` (API token) exports latest public skills by `startDate`/`endDate`. Read limit is 3,000/min per IP (12,000/min with a key), download 1,200/min per IP. Malicious package releases return `403` on download. VERIFIED — [ClawHub HTTP API docs](https://docs.openclaw.ai/clawhub/http-api)
- Live rate, measured by me on 2026-12-01 with `sort=createdAt&limit=50`: the newest 45 skills ran from 05:06:16 to 12:47:43 UTC, about **5.8 new skills/hour (~140/day)**. 44 of 45 were at version 1. VERIFIED (API response) — [ClawHub API, newest](https://clawhub.ai/api/v1/skills?sort=createdAt&limit=50)
- Same day, `sort=updated&limit=200`: about 100 items were visible, spanning 07:17–12:55 UTC (5.6 h). About 70 had `stats.versions > 1`, i.e. updates of existing skills, which is **~12 version updates/hour (~300/day)**. The fetch was truncated, so counts are approximate. VERIFIED (API response, partial) — [ClawHub API, updated](https://clawhub.ai/api/v1/skills?sort=updated&limit=200)
- Weekly new-skill counts from a third-party tracker (snapshot 2026-05-11): 3,226 (week of 02-23), 4,363 (03-02), 6,322 (03-09), **8,105 (03-16, peak ≈1,158/day)**, 7,214, 6,305, 5,301, 5,122, 4,243, 3,411, 2,443 (05-04). Cumulative was 66,210 skills, 20,621 owners and 45.5M downloads. VERIFIED (tracker page read; the tracker's method is unstated) — [ClawHub Trends](https://clawhubtrends.com/)
- Trent AI (post dated 2026-06-09): 52,652 skills. The oldest package is 99 days old and the median 26 days; 46% were created in the past month. There are 18,358 maintainers, 65% of them with a single package; the top maintainer has 1,941 packages. 60 packages have more than 50 versions, one has 1,294. Median downloads are 171, and 65% of packages were never installed. VERIFIED — [Trent AI, ClawHub By the Numbers](https://trent.ai/blog/clawhub-by-the-numbers/)
- SkillSieve says daily submissions briefly passed 500 during the Jan–Feb 2026 rush. CLAIMED (search summary; not on the v3 page I read) — [SkillSieve arXiv](https://arxiv.org/html/2604.06550v1)
- An academic crawl of 85,130 ClawHub skills appears in the paper dated 2026-11-23. VERIFIED — [Demystifying Detectors Guarding Agent Skill Hubs, arXiv 2611.30913](https://arxiv.org/html/2611.30913v1)
- The ClawHub snapshot of 2026-05-31 normalises to 67,478 latest-version skills from 187,423 artifact rows. CLAIMED (sibling note) — [arXiv 2606.01494](https://arxiv.org/html/2606.01494)

**skills.sh (Vercel)**
- `GET /api/v1/skills` offers the views `all-time`, `trending` and `hot`, with `per_page` up to 500 and a 100,000-row serving window. Also documented: search, curated, detail (`hash` = SHA-256 of the files, for change detection, plus file contents) and `GET /api/v1/skills/audit/{source}/{skill}`. No endpoint lists new or updated skills, and none takes a date filter. Auth is a Vercel OIDC token, limited to 600 req/min. VERIFIED — [skills.sh API docs](https://www.skills.sh/docs/api)
- An unauthenticated call to `/api/v1/skills` returned HTTP 401 on 2026-12-01. VERIFIED (my request) — [skills.sh API](https://skills.sh/api/v1/skills?per_page=1)
- Size points: 54,090 (Manifold, undated, ~Feb 2026); 86,800 (9 Mar 2026, arXiv 2603.16572). CLAIMED — [Manifold market](https://manifold.markets/event/how-many-agent-skills-will-there-be); [arXiv 2603.16572 via sibling note](https://arxiv.org/html/2603.16572v2)
- The top skill `find-skills` has about 3.6–4.6M installs, depending on source and date. CLAIMED — search summary of [Linkly best-skills](https://github.com/LinklyAI/best-skills)

**SkillsMP / GitHub-wide**
- skillsmp.com returned HTTP 403 to my fetch. VERIFIED (my request) — [skillsmp.com](https://skillsmp.com/)
- 185,359 skills on SkillsMP on 2026-02-11, while ClawHub had 8,420 on 2026-02-18. VERIFIED (market text; it is itself a secondary count) — [Manifold](https://manifold.markets/event/how-many-agent-skills-will-there-be)
- SkillsMP "indexes over four million skill files" (paper of 2026-11-23). VERIFIED (as the paper's statement) — [arXiv 2611.30913](https://arxiv.org/html/2611.30913v1)
- Other figures: ~1.9M SkillsMP skills scraped from GitHub (DataLLM Lab) and 364,000+ (AGI Store, June 2026). A July 2026 GitHub crawl found about 3.8M SKILL.md files in about 282,200 public repos. CLAIMED — [DataLLM Lab](https://www.datallmlab.com/blog/agent-skills-marketplace.html); [AGI Store](https://agistore-beta.vercel.app/blog/ai-agent-skills-statistics-2026); [LinkedIn post](https://mx.linkedin.com/in/mayrop)

**Vendor directories**
- Anthropic opened a Claude directory submission portal on 2026-09-25 for paid plans. Every submission is reported to be validated and safety-scanned. Skills are not a stand-alone submission type and must ship in a bundle. CLAIMED — [Unite.AI](https://www.unite.ai/anthropic-opens-directory-submission-portal-for-claude-plugins/); [Mixed News](https://mixed-news.com/en/anthropic-claude-directory-plugin-submission-portal-safety-scan/); [claude.com submit docs (snippet)](https://claude.com/docs/plugins/submit)
- OpenAI's `openai/skills` catalogue for Codex has system and curated tiers, with about 44 curated skills in mid-2026. It is small and slow-moving. CLAIMED — [Daniel Vaughan, Codex skills catalogue](https://codex.danielvaughan.com/2026/05/14/openai-skills-catalogue-codex-cli-official-curated-experimental-skill-installer/)

**MCP registries (adjacent supply)**
- The official registry's `GET /v0.1/servers` takes `updated_since` (RFC 3339) for incremental sync, which turns on `include_deleted` automatically. Metadata is immutable except `status`. CLAIMED (search summary of the primary doc) — [official-registry-api.md](https://github.com/modelcontextprotocol/registry/blob/main/docs/reference/api/official-registry-api.md)
- Official registry size: 9,652 latest records (24 May 2026); 30,375 servers / 99,114 version records (10 Sep 2026); 52,042 (28 Oct 2026). PulseMCP had 21,614 and reportedly paused new submissions on 31 Oct 2026. CLAIMED — [eSEOspace](https://eseospace.com/blog/mcp-statistics/); [DEV, registry by the numbers](https://dev.to/amareswer/the-mcp-registry-by-the-numbers-38nc); [Apideck](https://www.apideck.com/blog/mcp-server-directories)

**Extension-store analogy**
- Socket advertises scanning of VS Code Marketplace extensions. CLAIMED (site banner seen in search results only) — [socket.dev](https://socket.dev/supply-chain-attacks)

### Inferences
- A validator can poll ClawHub `sort=createdAt` and `sort=updated` every few minutes within the rate limits and get about 440 real artifacts a day (140 new skills plus 300 versions) at the current pace. That pace comes from a single morning sample, so the daily rate is extrapolated. In a surge like March 2026 it could be 1,000+ new skills a day, plus versions.
- The publishing rate is falling. ClawHub's weekly new-skill count fell about 70% from the mid-March peak by early May, and the 2026-12-01 sample (~140/day) sits lower still. Task supply cannot rest on one registry's new uploads alone. Versions (updates, including drift after a clean first release) are now about twice the new-skill volume.
- skills.sh is reachable only through its index, per-skill hash polling, or a GitHub crawl of the repos it lists. It is GitHub-backed, so watching GitHub pushes to listed repos is the practical "update feed".
- The GitHub/SkillsMP long tail runs to millions of SKILL.md files. It suits backfill and "rescan old skills" jobs, not a freshness feed.

### Gaps
- No primary skills.sh or SkillsMP count for late 2026: the API needed auth and the site returned 403.
- No official ClawHub statistic for daily publications or versions. The live rate rests on one 7.7-hour sample on a Tuesday. A full day or a week of polling would firm it up.
- I did not research rates for the Cursor or Microsoft (Copilot/VS Code) skill directories. The Chrome Web Store and VS Code Marketplace review volumes were not found.
- The `/skills/export` date-range endpoint needs an API token, and I did not test how tokens are issued.

## 2. Demand for verdicts: who scans skills today, and at what volume

### Takeaway
Verdicts are already consumed at registry scale. ClawHub audits every release with several scanners and serves a public batch verdict API. skills.sh runs five partner auditors automatically after a skill's first install. Standalone scanners see real use: Cisco `skill-scanner` at about 440k PyPI downloads a month, Snyk `agent-scan` at about 57k. Publishers file issues asking for re-audits and disputing false positives. I found no hard count of scans per day at any registry or enterprise.

### Cited Findings
- ClawHub audit pages combine SkillSpector, A.I.G (Tencent) and ClawScan risk analysis. "ClawHub audits submitted release artifacts." A `Pending` state exists, and low-confidence findings are hidden from the public rollup. VERIFIED — [ClawHub Security Audits](https://docs.openclaw.ai/clawhub/security-audits)
- Public verdict APIs: `GET /skills/{slug}/scan`, `GET /skills/{slug}/verify` (returns raw `scannerReports.aig` SARIF and `scannerReports.skillspector`), and `POST /api/v1/skills/-/security-verdicts` (batch of up to 100 `{slug, version}`). The HTTP API page does not mention VirusTotal, though other sources say VT is part of the pipeline. VERIFIED — [ClawHub HTTP API](https://docs.openclaw.ai/clawhub/http-api)
- By 31 May 2026, 67,453 ClawHub skills had a ClawScan verdict, and the evidence came from several scanners. CLAIMED (sibling note) — [arXiv 2606.01494](https://arxiv.org/html/2606.01494)
- skills.sh audit partners are Gen Agent Trust Hub, Socket, Snyk, Runlayer and ZeroLeaks, each returning `pass|warn|fail`, `riskLevel` and `auditedAt`. "Audits run automatically after a first install" (a delay of a few minutes). VERIFIED — [skills.sh API docs](https://www.skills.sh/docs/api)
- Publishers ask skills.sh to re-index and re-audit after security fixes (issues #2840 and #2795) and dispute Snyk false positives ("E005 conflates synthetic security-test fixtures with runtime download behavior", #1722). CLAIMED (issue titles in search results) — [vercel-labs/skills #2840](https://github.com/vercel-labs/skills/issues/2840); [#2795](https://github.com/vercel-labs/skills/issues/2795); [#1722](https://github.com/vercel-labs/skills/issues/1722)
- PyPI downloads, read 2026-12-01 (7-day smoothed). `cisco-ai-skill-scanner`: 9,261 last day, 53,282 last week, 439,704 last month. `snyk-agent-scan` (the renamed `mcp-scan`): 3,650 / 15,102 / 57,275. VERIFIED — [pypistats cisco-ai-skill-scanner](https://pypistats.org/packages/cisco-ai-skill-scanner); [pypistats snyk-agent-scan](https://pypistats.org/packages/snyk-agent-scan)
- `mcp-scan` is now a redirect package to `snyk-agent-scan`. CLAIMED (search summary of PyPI page) — [PyPI mcp-scan](https://pypi.org/project/mcp-scan/)
- The Anthropic directory safety-scans every plugin submission. CLAIMED — [Mixed News](https://mixed-news.com/en/anthropic-claude-directory-plugin-submission-portal-safety-scan/)
- The deployed detectors per hub: ClawHub runs skillspector, AI-Infra-Guard and its own ClawHub-Mod; skills.sh integrates Snyk Agent Scan, Socket and Gen Agent Trust Hub. VERIFIED — [arXiv 2611.30913](https://arxiv.org/html/2611.30913v1)

### Inferences
- The buyers of verdicts already exist and already pay vendors in some form: the two biggest registries plus Anthropic's directory. A subnet's realistic consumers are (a) registries adding another evidence provider, which is how ClawHub already structures scanners; (b) CI/pre-install tools that call a verdict API by hash or slug; and (c) publishers wanting a pre-publish check that will not false-positive them. Point (c) is supported by the FP-dispute issues.
- PyPI download counts include CI reinstalls and mirrors, so they are not scan counts. They still show tens of thousands of automated installs of a skill scanner a week, which suggests a "scan in CI" habit that a hosted verdict API could serve.
- skills.sh's "audit after first install" means its demand is triggered by installs, not uploads. A subnet verdict keyed by content hash would fit both models.

### Gaps
- No public number for ClawScan runs per day, skills.sh audits per day, or how many registry clients call the batch verdict API.
- No evidence found on enterprise allowlisting volumes (how many orgs gate skill installs, and how often). This is the biggest unknown for paid demand.
- No download or star data gathered for SkillSpector or Gen Agent Trust Hub usage.

## 3. How Bittensor subnets turned competition into useful work with steady task flow

### Takeaway
The working pattern is a **synthetic or benchmark backbone that guarantees task flow and honest scoring, plus an organic side-channel for real user work**. Gradients prioritises organic training jobs and fills gaps with synthetic ones. BitMind mixes real, generated and validator-made media. Macrocosmos SN1 added organic chat prompts as a "secondary layer". Vidaio scores synthetic jobs against a reference and organic uploads without one. No subnet I found publishes an organic share of its scored tasks, and Ridges' current competition tasks are hidden and synthetic.

### Cited Findings
- **Gradients SN56**: "Validators also channel organic tasks from real users into the network." "The system prioritises organic tasks—those created from real user needs." Synthetic tasks "maintain consistent network activity during periods of lower organic demand." Synthetic type probabilities are instruct 0.25, DPO 0.1, GRPO 0.3 and image 0.35, "adjusted to complement the organic job proportions." Language-model score = 0.7 × held-out test loss + 0.3 × synthetic loss. Test hold-out = min(10%, 1,000 examples). No organic job counts are given. VERIFIED (v2 dated 3 Sep 2025) — [arXiv 2506.07940](https://arxiv.org/html/2506.07940)
- Gradients tournaments: miners submit training code, validators run it, and the winning script is open-sourced. CLAIMED — [SimplyTAO guide](https://simplytao.ai/blog/your-simple-guide-to-gradients-sn56)
- **Ridges SN62**: `ridges-bench` holds "a small set of synthetic coding tasks miners can run their agent against locally". They "will not be used for evaluations", and difficulty should not be inferred from them. Folders are dated `30_06_2026` and `13_08_2026`, with themes `db-engineering` and `test-generation`. VERIFIED — [ridgesai/ridges-bench](https://github.com/ridgesai/ridges-bench)
- The main repo README says only "Validators pull submitted code and run it on benchmark problems." VERIFIED — [ridgesai/ridges](https://github.com/ridgesai/ridges)
- Earlier Ridges evaluation used 50 SWE-bench Verified questions plus Polyglot, i.e. real GitHub issues in a fixed benchmark. CLAIMED — [SimplyTAO](https://simplytao.ai/blog/your-simple-guide-to-ridges-sn62); [Ridges on X](https://x.com/ridges_ai/status/1963628092963918147)
- **BitMind SN34**: "Discriminative miners are continually evaluated against a mix of data from generative miners, real world data, and data generated locally on the validator." "Datasets refresh weekly with fresh GAS-Station data alongside static benchmarks." No real:synthetic ratio is given. VERIFIED — [BitMind README](https://raw.githubusercontent.com/BitMind-AI/bitmind-subnet/main/README.md)
- BitMind serves organic requests through a ValidatorProxy for its consumer detection app and browser extension. CLAIMED — [Brave New Coin](https://bravenewcoin.com/insights/bitmind-launches-subnet-in-bittensor-to-combat-the-growing-threat-of-deepfakes); [HF Q&A of validator code](https://huggingface.co/datasets/beshard/bittensor-sn-34/viewer/default/train)
- **Macrocosmos SN1 (2024-07-26)**: organic prompts come from the Chattensor query DB as a "secondary layer" on top of synthetic benchmarking. Each organic prompt goes to about 5 of about 1,000 miners and is scored against a Llama3-70B reference answer. The method is "better at responding to true/false queries than open-ended". The motivating risk: "miners over-fit their responses to specific synthetic prompts". VERIFIED — [Macrocosmos, Organic matters](https://macrocosmosai.substack.com/p/organic-matters-bringing-more-organic)
- **Vidaio SN85**: synthetic jobs downscale a known high-resolution clip and score the restoration with VMAF/PieAPP. For organic jobs, "real-world video data uploaded by users" is chunked, processed by miners, and "aggregated and delivered back to users". VERIFIED (HF mirror of README) — [Vidaio README mirror](https://huggingface.co/DavidHstar/vidaio/blob/main/README.md)
- Organic Vidaio jobs are scored with the no-reference metric ClipIQA+. CLAIMED — [Subnet Alpha SN85](https://subnetalpha.ai/subnet/subnet-85/)
- **Chutes SN64** volume claims conflict. Self-reported: ~160B tokens/day and 400k users. OpenRouter-routed: a peak of about 42B/day on 2026-02-07, then about 6.8–12B/day. One write-up says about 75% organic / 25% sponsored revenue. All CLAIMED — [ownyourmind.ai](https://ownyourmind.ai/tokenomics/chutes-bittensor-revenue-machine/); [Pine Analytics](https://pineanalytics.substack.com/p/the-bear-case-for-bittensor-tao); [Kollab3](https://kollab3.substack.com/p/bittensor-ecosystem-deep-dive-how)
- **Bitsec SN60** (code vulnerability subnet): validators "create challenges using a mix of synthetic and real codebases". A claim of 160+ findings on a "live client codebase" is self-reported. CLAIMED — [Subnet Alpha, Bitsec](https://subnetalpha.ai/subnet/bitsec/); [HackerNoon](https://hackernoon.com/bitsec-claims-wider-vulnerability-coverage-than-jailbroken-claude-fable-5)
- **Score SN44**: reportedly serves business clients, with PwC France as partner. CLAIMED — [CoinMarketCap AI](https://coinmarketcap.com/cmc-ai/score/what-is)
- Zeus SN18 scores on synthetic data when no genuine queries arrive. Synth SN50's demand is said to be largely captive (its builder Mode is the main consumer). CLAIMED — [Bittensor123 SN18](https://bittensor123.com/subnets/sn18/); [A Bittensor Journey, SN50](https://www.abittensorjourney.com/p/synth-sn50-the-subnet-that-sells)

### Inferences
- Every subnet that keeps tasks flowing owns a generator for synthetic or benchmark tasks: Gradients' synthetic jobs, BitMind's generative miners, Vidaio's downscaled clips, Ridges' hidden sets. Organic work is layered on top and is usually scored more weakly (a reference model or a no-reference metric) or not at all. For a scanner subnet this means a **planted-malicious generator is the scoring backbone**, and real registry uploads are the "organic" layer. They are useful, but they cannot carry honest scoring alone.
- Macrocosmos's stated motive (overfitting to synthetic prompts) maps directly onto a scanner subnet. If planted items come from a fixed template family, miners will learn the templates, so a stream of real, unlabelled uploads mixed in keeps the planted items from being recognisable.
- None of the "useful output" claims (Chutes, Score, Bitsec) are independently audited. Organic share is a weak spot across Bittensor, not a solved problem to copy.

### Gaps
- Not researched within budget: Targon SN4, Templar SN3 and Dippy SN11 task sourcing.
- No subnet publishes the fraction of scored tasks that are organic. Gradients' paper gives probabilities only for the synthetic mix.
- Ridges' current competition task source (real repos versus generated) is not public beyond "synthetic" local samples.

## 4. Analogies outside Bittensor: VirusTotal, npm/PyPI malware programs, OpenSSF

### Takeaway
VirusTotal's flywheel is a free public scan, then uploaded samples, then a corpus for engines and paying researchers. It reaches about 1.5M samples a day, roughly half of them benign, and most new samples show zero detections at first sight. Package ecosystems settled on trusted reporters, quarantine and an open OSV-format feed of confirmed malicious packages, with explicit withdrawal for false positives. Volume comes from making the scan free and automatic at the point of publish or download. Usefulness comes from publishing machine-readable verdicts that others consume (osv.dev, GitHub advisories, registry takedowns).

### Cited Findings
- **VirusTotal file feed, 2021-11-19 to 2021-12-20**: mean 1,681,470 reports/day, 1,493,410 samples/day, 1,028,370 new samples/day. Peak 2,492,454 reports/day. Full year: 328.3M reports and 235.7M samples. About 48–50% benign. 85% of reports had no detections, and 53% of new samples had zero detections on first submission. VT's statistics page claimed "over 2M daily file submissions". VERIFIED — [van Liebergen et al., arXiv 2210.15973](https://ar5iv.labs.arxiv.org/html/2210.15973)
- VT combines 70+ AV scanners and URL blocklists with user contributions (comments and votes). Uploaded samples are shared with AV/security partners and vetted researchers, and premium customers get search over samples. CLAIMED (search summary of VT docs and a historic privacy policy) — [VT docs](https://docs.virustotal.com/docs); [VT historic privacy policy](https://docs.virustotal.com/docs/historic-privacy-policy)
- **OpenSSF Malicious Packages**: an open database of malicious-package reports in OSV format, consumable via osv.dev. Anyone can PR. Producers "with a record of high-quality detections and few false positives" can have reports consumed automatically from S3/GCS. False positives move to `osv/withdrawn/`, and reports are never deleted. Stats are updated daily. VERIFIED — [ossf/malicious-packages README](https://raw.githubusercontent.com/ossf/malicious-packages/main/README.md)
- It held over 15,000 reports at launch (Oct 2023), and GitHub's Advisory Database ingests it for malware advisories across 8 ecosystems. CLAIMED — [OpenSSF launch blog](https://openssfv2.lfprojects.linuxfoundation.org/blog/2023/10/12/introducing-openssfs-malicious-packages-repository/); [GitHub blog](https://github.blog/security/vulnerability-research/how-we-took-malware-advisories-beyond-npm/)
- **PyPI 2025**: "processed more than 2000 malware reports". 66% were handled within 4 h and 92% within 24 h. There were 130,000+ new projects and 3.9M new files in 2025. VERIFIED — [PyPI 2025 in review](https://blog.pypi.org/posts/2025-12-31-pypi-2025-in-review)
- PyPI trusted reporters' reports "add weight and can trigger an automated quarantine" (litellm/telnyx incident, 2026). In 2024 the web button brought 498 reports and the beta reporting API 403. About 140 projects had been quarantined by late 2024. CLAIMED (search summaries of PyPI posts) — [PyPI incident report 2026-04-02](https://blog.pypi.org/posts/2026-04-02-incident-report-litellm-telnyx-supply-chain-attack/); [PyPI 2024 security review](https://blog.pypi.org/posts/2024-08-16-safety-and-security-engineer-year-in-review/); [PyPI quarantine](https://blog.pypi.org/posts/2024-12-30-quarantine/)
- **Socket** replicates every package published to major registries within seconds, detects about 100 supply-chain attacks a week, and has catalogued 16,000+ malicious packages. In 2023 it flagged 5,000+ npm packages that npm then took down. CLAIMED — [risky.biz Socket profile](https://risky.biz/catalog/socket/); [Socket 2023 retrospective](https://socket.dev/blog/2023-npm-retrospective)
- npm and PyPI together publish "close to 100,000 packages a day". CLAIMED, and it conflicts in scale with PyPI's own 3.9M files/year (~10.7k files/day), so the figure is likely npm-dominated version counts — [Trickest](https://trickest.com/blog/how-we-scan-thousands-of-packages)

### Inferences
- The VT numbers say a real upload stream is mostly benign and initially unlabelled, and that labels firm up later. For a scanner subnet, real uploads cannot be scored at submission time. They can be scored retroactively once ground truth arrives: a registry block, an OSV-style confirmation, a takedown.
- The OpenSSF "trusted producer" rule (automatic ingestion earned by a low false-positive record) is a ready-made reputation model for a subnet's published verdict feed. So is PyPI's "trusted reporter, then auto-quarantine". A subnet could aim to become a trusted producer for ClawHub, skills.sh or an OSV-like skills feed.
- Package-ecosystem volume came from **automatic per-publish scanning by registries and vendors**, not from users uploading by hand. ClawHub and skills.sh already work this way. The subnet's realistic volume source is the registries' publish streams, not end-user uploads.

### Gaps
- No current (2026) primary VirusTotal volume figure: the stats page rendered empty and the PDF catalogue was unreadable.
- No figures for browser extension store review volume (Chrome Web Store, VS Code Marketplace).
- No primary source on how Socket or Phylum feed PyPI or npm, or on report-to-takedown rates.

## 5. Mechanisms that combine usefulness with honest scoring

### Takeaway
The mixed design is well established in crowdsourcing as hidden "gold" items among real work, and it has a known weakness: small gold pools get identified by colluders. Several subnets run versions of it (Gradients 0.7 real held-out + 0.3 synthetic, BitMind real + generated, SN1 organic + synthetic, Vidaio synthetic-with-reference + organic). I found **no published bounty for confirmed malicious skills or packages**. Standard bug bounties do not cover them, so a "confirmed real find" reward would be novel.

### Cited Findings
- Gold questions are the most popular crowdsourcing quality control. They should be indistinguishable from regular items, and a small gold pool across a large batch is weak because workers can share which items are gold. Programmatic gold generation has been proposed to raise the gold ratio. CLAIMED (search summary) — [Survey on task assignment, arXiv 2111.08501](https://arxiv.org/pdf/2111.08501); [arXiv 2105.09457](https://arxiv.org/pdf/2105.09457)
- Checco, Bates and Demartini show colluding workers can infer gold items from the limited gold set, and common countermeasures fail in practice. CLAIMED — [IJCAI 2019](https://ijcai.org/proceedings/2019/850.md); [White Rose eprint](https://eprints.whiterose.ac.uk/155704)
- Gradients blends real held-out loss with synthetic loss (0.7/0.3), and organic jobs are prioritised over synthetic fill. VERIFIED — [arXiv 2506.07940](https://arxiv.org/html/2506.07940)
- BitMind mixes generative-miner, real-world and validator-local data, with weekly dataset refresh. VERIFIED — [BitMind README](https://raw.githubusercontent.com/BitMind-AI/bitmind-subnet/main/README.md)
- SN1 runs an organic layer scored against a reference LLM, which penalises better-than-reference answers. VERIFIED — [Macrocosmos](https://macrocosmosai.substack.com/p/organic-matters-bringing-more-organic)
- OpenSSF handles FPs with a withdrawn folder and per-version FP lists. Reports are never deleted. VERIFIED — [ossf/malicious-packages](https://raw.githubusercontent.com/ossf/malicious-packages/main/README.md)
- ClawHub exposes per-version moderation state (`isSuspicious`, `isMalwareBlocked`, `verdict`, `reasonCodes`, `updatedAt`) publicly for flagged skills. Package security shows `trust.pending` and `trust.stale`. VERIFIED — [ClawHub HTTP API](https://docs.openclaw.ai/clawhub/http-api)
- Bounties: no program pays for reporting malicious skills or packages. A Socket glossary entry notes that a malicious package is not a flaw in anyone's code, so bug bounties do not cover it. Adjacent programs: the "Outtake Bounty Network" ClawHub skill pays for malicious *domains*, and Polkadot/Kusama pays a per-site anti-scam takedown bounty. CLAIMED — [Socket glossary](https://socket.dev/glossary/bug-bounty-program.md); [ClawHub Outtake skill audit](https://clawhub.ai/jamesouttake/skills/outtake-bounty-network/security-audit); [Polkadot anti-scam bounty doc](https://docs.google.com/document/d/11Ub5Jc1pQ46knHEQ1kdPrlmGdpARSWf7F1aSuR2UVEE/export?format=pdf)
- Unit 42 found 5 unblocked malicious ClawHub skills across Feb–May 2026, after VT and ClawScan were added. CLAIMED (sibling note) — [Unit 42](https://unit42.paloaltonetworks.com/openclaw-ai-supply-chain/)
- Confirmed malicious prevalence on general registries is about 0.1–0.6% (0.16% in Jan 2026 on skills.rest+SkillsMP; 0.3% silver-labelled on ClawHub in May 2026), against about 8–12% on ClawHub during the Feb 2026 ClawHavoc burst. CLAIMED (sibling note) — [arXiv 2602.06547](https://arxiv.org/html/2602.06547v4); [arXiv 2606.01494](https://arxiv.org/html/2606.01494)

### Inferences
- A workable design, inferred from the above:
  - **(a) Scored stream.** Hidden planted items (labelled malicious variants plus hidden benign hard negatives) mixed into a larger stream of real new ClawHub uploads and versions, all formatted identically.
  - **(b) Published output.** Verdicts on the real items go out as an OSV-like feed keyed by content hash.
  - **(c) Retroactive scoring.** Real items are scored later when ground truth arrives (a ClawHub `isMalwareBlocked` flip, a vendor report, human confirmation).
  - **(d) Bounty.** A bonus for the first miner to flag a real item later confirmed malicious.
- Base rate check: about 440 real artifacts a day × ~0.3% ≈ 1 confirmed malicious real item every day or two in quiet periods. That is far too few to score miners. Planted items must carry nearly all of the scoring weight, and real finds suit a sparse, high-value bounty.
- To counter gold-pool identification, planted items need high diversity (many generator families, rotated) and should be wrapped in real benign skill bodies drawn from the live stream. Otherwise miners will learn "what a planted item looks like" rather than "what malware looks like". This mirrors the SN1 overfitting concern.
- A human confirmation queue is needed only for the rare real positives. It can piggyback on registry moderation: report to ClawHub, then watch its moderation state.

### Gaps
- I found no published system that explicitly mixes unlabelled real security uploads with planted labelled malware to score competing detectors. VT's partners are not scored this way publicly. A citable precedent needs a deeper search (for example academic "honeypot sample" evaluation of AV engines).
- No public data on how quickly ClawHub's moderation state flips after publication, which sets how long retroactive scoring must wait.
- I did not research reCAPTCHA-style known+unknown designs or the AV-TEST/AV-Comparatives methods.

## 6. Rough task volume a validator could process per day

### Takeaway
Scanner runtime is not the bottleneck. Static tiers run in 0.05–4 s per skill and LLM tiers in about 20–160 s per skill at $0.0004–$0.55. One validator with a static-first cascade could scan all of ClawHub's current daily output (~440 artifacts) in well under an hour, and a whole 85k-skill catalogue in hours to a day. The binding limits are LLM cost per miner-verdict and, as section 5 shows, the scarcity of real positives.

### Cited Findings
- Per-skill averages (16-core i9-12900K; local models on 4×H100; cost at OpenRouter prices), paper dated 2026-11-23. VERIFIED — [arXiv 2611.30913, Table V](https://arxiv.org/html/2611.30913v1)
  - Static: ClawHub-Mod 0.05 s (row inferred from table layout), skillspector 1.0 s, skill-scanner 4.0 s, skillscan-security 25.0 s.
  - skill-scanner LLM: GPT-5.4 21.6 s / $0.031; Qwen3.6 69.3 s / $0.0004; DeepSeek-V4 68.9 s / $0.0013.
  - skillspector LLM: GPT-5.4 20.5 s / $0.162; Qwen3.6 160.0 s / $0.0032.
  - AI-Infra-Guard LLM: GPT-5.4 109.5 s / $0.553; Qwen3.6 115.9 s / $0.0047.
- SkillSieve (on a $440 4-core ARM board, no GPU): Layer 1 averages 37.6 ms per skill (P95 126.6 ms), and 49,592 skills took 1,863 s (31 min). 13.86% escalate to the LLM layer, at "typically 2–5 seconds" and about $0.04 per escalated skill. Corpus average is about $0.006 per skill, versus about $0.01 for VirusTotal Code Insight. VERIFIED — [SkillSieve arXiv 2604.06550v3](https://arxiv.org/html/2604.06550v3)
- SkillSpector LLM mode on one large skill (~2,500 lines, 46 LLM calls): ~320 s serial, ~206 s at concurrency 4, with a 540 s scan deadline. CLAIMED (issue title and summary) — [NVIDIA/SkillSpector #730](https://github.com/NVIDIA/SkillSpector/issues/730)
- Other per-skill LLM latencies are SkillSpector 47.7 s / 40.1 s / 22.2 s (SkillSentry) and 6.8–12.4 s (SkillLite). NVIDIA reportedly says 10–30 s. CLAIMED — [SkillSentry arXiv 2608.03485](https://arxiv.org/html/2608.03485); [SkillLite arXiv 2609.36879](https://arxiv.org/html/2609.36879); [mech.app](https://www.mech.app/articles/skillspector-how-nvidia-built-a-security-scanner-that-catches-malicious-agent-skills-before-installation/)
- skills.sh audits complete "a few minutes" after first install. VERIFIED — [skills.sh API docs](https://www.skills.sh/docs/api)

### Inferences (my arithmetic on the figures above)
- **Static tier, one core, serial:** 86,400 s ÷ 4.0 s ≈ 21,600 skills/day (skill-scanner static); ÷ 1.0 s ≈ 86,000/day (skillspector static); ÷ 0.0376 s ≈ 2.3M/day (SkillSieve L1). All far above the live supply.
- **LLM tier with API models:**
  - Serial: 86,400 ÷ 21.6 s ≈ 4,000 skills/day per stream, and concurrency multiplies this.
  - Cost at today's ClawHub supply (~440/day): about $14/day (skill-scanner + GPT-5.4) or about $71/day (skillspector + GPT-5.4).
  - With a ~14% escalation cascade: about 62 LLM-scanned skills/day, i.e. a few dollars a day.
- **Local open-weights on 4×H100:** about 540–1,250 skills/day per serial stream (160 s or 69 s per skill). Batching under vLLM would raise this, but no batched figure was published.
- **Supply-side ceiling:** ClawHub at the March 2026 peak was about 1,150 new skills a day plus versions. Even that is within one validator's static capacity on a single core, and within a modest LLM budget with a cascade.
- If every miner must analyse every task, the per-task cost multiplies by the number of miners answering. Mixing in planted items (section 5) adds further load on top of the real stream. Validators should size the planted:real ratio by LLM budget, not by scanner speed.

### Gaps
- Latencies come from research setups (single skills, specific models). No registry publishes production per-scan latency or queue depth.
- No figures for dynamic or sandbox execution latency in production. SkillSieve excludes dynamic analysis, and the honeypot/Docker approaches in other papers (60 s timeout per skill, sibling note) were not re-read.
