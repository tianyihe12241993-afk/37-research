# Feasibility inputs for a hidden, refreshed benchmark of agent-skill (SKILL.md) security scanners

Compiled 2026-12-01 (UTC). Tags: **VERIFIED** = the primary page was read in this pass. **CLAIMED** = search snippet, secondary source, or a figure carried over from the sibling notes in `research_notes/에이전트 스킬 보안 문헌과 시장/` and not re-read here. Where my arithmetic produced a number, the inputs are shown. No skill archives, samples, payloads or IOC lists were downloaded. Only web pages and JSON metadata were read.

## Q1. Supply: how many new skills appear per day/week, and are there feeds and terms that allow automated access?

### Takeaway
Supply is not the constraint. ClawHub alone adds roughly 100–150 skills per day (one 34-hour snapshot on 2026-11-30/12-01) and has a documented, unauthenticated "newest first" API. skills.sh has an API but no newest-first feed, and its leaderboard now shows about 1.6M entries. GitHub holds about 3.8M SKILL.md files (July 2026). The real constraints are four. Raw counts include bulk uploads and duplicates (about 50% of GitHub copies are verbatim). Registries publish per-skill security verdicts that miners could look up. skills.sh lacks a "new skills" feed. SkillsMP's terms could not be read.

### Cited Findings

**ClawHub (OpenClaw)**
- Public read endpoints need no auth. `GET /api/v1/skills` takes `limit` 1–200 and `sort` = `updated` (default), `createdAt` (newest), `downloads`, `stars`, `trending` and others, with cursor pagination. Per-skill `/versions`, `/file`, `/scan`, `/verify` and `/moderation` endpoints exist, plus `POST /api/v1/skills/-/security-verdicts` for batch verdicts on up to 100 exact skill versions. **VERIFIED.** [ClawHub HTTP API docs](https://docs.openclaw.ai/clawhub/http-api)
- Rate limits: read 3,000/min per IP (12,000/min per key), download 1,200/min per IP (6,000/min per key), write 300/min per IP. The token-only `GET /api/v1/skills/export` is described as "Bulk export of latest public skills for offline analysis" and returns ZIPs of up to 250 per page. **VERIFIED.** [ClawHub HTTP API docs](https://docs.openclaw.ai/clawhub/http-api)
- Automated access is explicitly contemplated: "Third-party directories may use the public read endpoints to list or search ClawHub skills." Clients should cache, honor `429`/`Retry-After`, and "not attempt to mirror hidden, private, or moderation-blocked content outside the public API surface." **VERIFIED.** [ClawHub HTTP API docs](https://docs.openclaw.ai/clawhub/http-api)
- The acceptable-usage policy has no scraping clause. It prohibits "automation built to avoid detection", "multi-account automation", "rate-limit abuse", inflating installs, downloads or stars through automation, and "Republishing someone else's skill … without permission." **VERIFIED.** [ClawHub acceptable usage](https://docs.openclaw.ai/clawhub/acceptable-usage)
- Publishing is open: "anyone can upload, but publishing requires a GitHub account old enough to pass the upload gate." **VERIFIED.** [ClawHub docs](https://docs.openclaw.ai/clawhub)
- **Live daily-rate snapshot (my measurement, VERIFIED from the API JSON):** `GET https://clawhub.ai/api/v1/skills?sort=createdAt&limit=200` on 2026-12-01 returned items from createdAt 1796129256219 (= 2026-12-01T12:47:36Z) back to 1796007862788 (= 2026-11-30T03:04:22Z). That is 33.7 h, with about 187–200 items (the page was read in three truncated chunks), or **≈133–142 new skills/day**. The oldest part of the window is a single-owner bulk upload: every item in the last chunk belongs to owner "crossly" (`crossly-*`, created within about 80 s), so the organic rate is lower. The newest ~90 items spanned 2026-11-30T18:36Z to 2026-12-01T12:47Z (18.2 h, ≈119/day). [ClawHub API](https://clawhub.ai/api/v1/skills?sort=createdAt&limit=200). (The fetch tool's own epoch-to-UTC conversion was wrong. I recomputed the times in Python.)
- History: ClawHub daily submissions rose from "<50 in mid-January to >500 in early February 2026". **CLAIMED** (sibling note, Snyk). [Snyk ToxicSkills](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/)
- ClawHub grew "from 2,857 to over 10,700 skills" by 2026-02-16. **CLAIMED** (sibling note). [Koi/PANW](https://www.paloaltonetworks.com/blog/?p=373131)
- The ClawHub Security Signals dataset has 66.2k rows (HF viewer; splits train 46.3k / val 9.93k / test 6.6k / eval_holdout 3.34k). The card shows no snapshot date. A sample row has `checked_at` 2026-04-30, and the dataset is linked to arXiv 2606.01494. **VERIFIED.** [HF dataset](https://huggingface.co/datasets/OpenClaw/clawhub-security-signals). The accompanying PDF states 67,453 skills with verdicts clean 61.9% / suspicious 37.8% / malicious 0.3%. **CLAIMED** (sibling note; the PDF could not be text-extracted here). [ClawHub Security Signals PDF](https://openclaw.ai/publications/clawhub-security-signals.pdf)
- The ClawHub homepage shows no live total; its only count is the decorative "30 skills 12 plugins". **VERIFIED.** [clawhub.ai](https://clawhub.ai/)

**skills.sh (Vercel)**
- The homepage leaderboard tab reads **"All Time (1,595,982)"** on 2026-12-01. The page does not say whether this counts skills or installs. The top skill (find-skills) shows 4.6M installs, and 20 agents are listed. **VERIFIED.** [skills.sh](https://skills.sh/)
- "669,670 skills listed on skills.sh as of June 2026" (page updated 2026-07-24). **CLAIMED** (secondary). [TerminalBlog](https://terminalblog.com/blog/agent-skills-670k-security-reckoning/)
- 2026-02-17: 4,257 skills, "~147 added per day" (Snyk). The same day Vercel said audits cover ">60,000 skills". The conflict is unresolved, likely listed vs. indexed counts. **CLAIMED** (sibling note). [Snyk×Vercel](https://snyk.io/blog/snyk-vercel-securing-agent-skill-ecosystem/); [Vercel changelog](https://vercel.com/changelog/automated-security-audits-now-available-for-skills-sh)
- The leaderboard "ranks skills based on anonymous telemetry data collected from the `skills` CLI", so a skill appears once someone installs it. **VERIFIED.** [skills.sh docs](https://skills.sh/docs)
- API: `GET /api/v1/skills` takes `view` = all-time | trending | hot, `per_page` 1–500, and has a 100,000-row serving window. Also search (`limit` ≤200), curated, detail, and `GET /api/v1/skills/audit/{source}/{skill}` for public per-skill audits. **There is no sort-by-newest/created option.** Authenticated (Vercel OIDC) rate limit is 600/min per (team, project). The unauthenticated limit is not stated. **VERIFIED.** [skills.sh API docs](https://www.skills.sh/docs/api)
- Terms: "Use of the public API is rate-limited per IP"; "scraping that bypasses the rate limit, or use that materially degrades service for others may result in IP-level blocks"; "Reasonable use, including caching results on your own infrastructure, is encouraged and not restricted." The terms do not address research, evaluation or AI-training use, and show no effective date. **VERIFIED.** [skills.sh terms](https://skills.sh/terms)

**SkillsMP**
- The developer portal claims "2M+ Agent Skills" with a keyword search API (`/api/v1/skills/search`, Bearer key or anonymous). The portal returned HTTP 403 to my fetch, so the limits and terms are unread. No SkillsMP terms page was found. **CLAIMED** (search snippet). [SkillsMP developers](https://skillsmp.com/developers); [SkillsMP API docs](https://skillsmp.com/en/docs/api)
- Earlier estimates of SkillsMP size range from 364k to 500k+ (scraped GitHub, minimal curation). **CLAIMED** (sibling note). [skillsdirectory stats](https://www.skillsdirectory.com/blog/claude-skills-statistics)

**GitHub**
- GitSkills (arXiv 2608.10906v1, submitted 2026-08-11), collected July 2026: **3,797,117 SKILL.md files in 282,200 public repos (195,841 accounts), 1,877,981 distinct contents, ~50.5% verbatim copies.** Collection was read-only through code-search, REST and GraphQL and the raw CDN. Because code search caps each query at 1,000 results, they partitioned by file size, and they note the API's `total_count` was unreliable (≈349k reported vs >3.8M retrieved). The paper reports no growth time series and no license statistics. **VERIFIED.** [arXiv 2608.10906](https://arxiv.org/html/2608.10906v1)
- agent-skills-corpus (snapshot 2026-07-18): 55,698 unique skills from 14,784 repos after dedup (49,604 duplicates collapsed); GitHub 46,735, GitLab 8,713, Gitee 250. Sourcegraph reports ≈746k files across ≈18,521 repos as the reference population. Code search was throttled to 10 requests/min. **VERIFIED.** [agent-skills-corpus](https://github.com/lawrence3699/agent-skills-corpus)
- Early growth: GitHub repos mentioning "agent" and "skill" grew from 17 (2023) to "over 23,900" in Q1 2026. "31,000+" skill definitions in `.claude/skills/` (undated). **VERIFIED** (post dated 2026-03-24; method not stated). [OSSInsight](https://ossinsight.io/blog/agent-skills-explosion-2026)

**Official vendor directories**
- openai/skills (Codex) has System, Curated and Experimental tiers with **~36–44 curated skills** (aggregators disagree). One listing says the repo is deprecated in favor of an OpenAI Plugins repo (unconfirmed). **CLAIMED.** [Codex catalogue write-up](https://codex.danielvaughan.com/2026/05/14/openai-skills-catalogue-codex-cli-official-curated-experimental-skill-installer/); [rywalker](https://rywalker.com/research/openai-skills)
- No count was found for the Anthropic (anthropics/skills) or Cursor directories in this pass (see Gaps).

### Inferences
- A window of 3,000 fresh benign skills is easy to fill. ClawHub alone yields about 3,000 new skills in roughly 3 weeks at ~140/day before any filtering. GitHub's new SKILL.md commits are orders of magnitude larger. The binding step is labelling, not supply: picking "benign" and de-duplicating against the about 50% verbatim-copy rate and against bulk single-owner uploads like the `crossly-*` burst.
- **Label-leak risk:** ClawHub exposes per-version security verdicts publicly (`/scan`, `/moderation`, batch `security-verdicts`), and skills.sh exposes public per-skill audits from Gen, Socket and Snyk. A "hidden" set drawn verbatim from these registries is therefore not hidden: a miner can look up the registry verdict by slug or content hash. Options are to sample skills before registry verdicts post, to draw from sources without public verdicts (e.g., fresh GitHub commits), or to apply semantics-preserving transformations.
- skills.sh lacks a newest-first sort, so freshness there must be inferred from the "trending"/"hot" views or by diffing the all-time list. ClawHub's `sort=createdAt` is the cleanest fresh-skill feed. GitHub needs size-sharded code search or commit search.
- Organic ClawHub velocity appears to have fallen from the >500/day peak in early February 2026 to ~120–140/day now. That is one snapshot only and not a trend.

### Gaps
- No primary current total exists for ClawHub (the homepage shows none, and the API exposes no total). Counting would mean paginating `nextCursor` to the end, which was not done.
- No week-scale ClawHub rate: only one 34-hour window was sampled. A weekly rate needs paging through about 7 days of `sort=createdAt`.
- skills.sh: it is unclear whether "1,595,982" counts skills or installs. There is no primary daily-add rate after February 2026.
- SkillsMP terms and API limits are unread (403). No primary SkillsMP growth figure.
- GitHub: no dated monthly series of new SKILL.md repos or files found. GitSkills has none.
- Anthropic (anthropics/skills, claude.com directory) and Cursor marketplace counts were not found.

## Q2. Licensing: what share of skills carry a license, and is private, non-redistributed evaluation use acceptable?

### Takeaway
ClawHub sidesteps the licensing question entirely: every published skill is MIT-0. On GitHub, about half of unique skills sit in repos with a clear license (52.4% in a July 2026 corpus). Using public skills as private, non-redistributed test inputs fits well within US fair-use precedent (iParadigms) and the EU DSM Article 4 TDM exception, subject to machine-readable opt-outs. Redistributing the text is what creates licence exposure.

### Cited Findings
- ClawHub: "All skills published on ClawHub are licensed under `MIT-0`"; "Attribution is not required"; "ClawHub does not support per-skill license overrides." **VERIFIED.** [ClawHub skill format](https://docs.openclaw.ai/clawhub/skill-format)
- skills.sh: "Skills shown in the directory are the property of their authors" and fall under their source repositories' licenses. The site does not own, host or relicense skill content. **VERIFIED.** [skills.sh terms](https://skills.sh/terms)
- GitHub-scale license share: of 55,698 unique skills (snapshot 2026-07-18), **29,205 (≈52.4%) had a clear open-source/CC license** and were redistributed. **26,493 (≈47.6%) had no clear license** and were kept "local-only". The license is the repo's SPDX license, which "may differ from a per-file license." **VERIFIED.** [agent-skills-corpus](https://github.com/lawrence3699/agent-skills-corpus)
- GitHub Acceptable Use, scraping: researchers may use public, non-personal information for research only if the resulting publications are "open access". Selling the information is prohibited. Collection through the API is not classed as scraping (API terms are in ToS §H). "Excessive automated bulk activity" and "undue burden on our servers through automated means" are prohibited. **VERIFIED.** [GitHub AUP](https://docs.github.com/en/site-policy/acceptable-use-policies/github-acceptable-use-policies)
- EU DSM Directive Art. 4(1): Member States must provide an exception "for reproductions and extractions of lawfully accessible works … for the purposes of text and data mining". Art. 4(2): copies "may be retained … for as long as is necessary for the purposes of text and data mining". Art. 4(3): the exception applies only if use "has not been expressly reserved by their rightholders in an appropriate manner, such as machine-readable means in the case of content made publicly available online." **VERIFIED.** [Directive 2019/790 Art. 4 (legislation.gov.uk copy)](https://www.legislation.gov.uk/eudr/2019/790/article/4)
- EU DSM Art. 3: a non-opt-outable TDM exception limited to research organisations and cultural heritage institutions doing scientific research. Copies must be stored "with an appropriate level of security." **VERIFIED.** [Directive 2019/790 Art. 3](https://www.legislation.gov.uk/eudr/2019/790/article/3)
- US fair use, closest analogue: *A.V. ex rel. Vanderhye v. iParadigms* (4th Cir., 2009-04-16) held that archiving complete student papers to detect plagiarism was fair use. The use "was completely unrelated to expressive content". A use can be transformative "in function or purpose without altering or actually adding to the original work". Commercial use "is not determinative in and of itself". On market harm, "any harm here is not of the kind protected against by copyright law". **VERIFIED.** [FindLaw opinion](https://caselaw.findlaw.com/us-4th-circuit/1248473.html); summary at [US Copyright Office](https://www.copyright.gov/fair-use/summaries/a.v.-vanderhye-iparadigms-4thcir2009.pdf) (PDF not text-extractable here)
- Dataset precedent: MaliciousSkillBench is CC BY 4.0 for its own material, while "third-party Agent Skill artifacts keep their upstream terms". **VERIFIED.** [HF card](https://huggingface.co/datasets/ProtectSkills/MaliciousSkillBench). SkillTrustBench is NC-SA and MalSkillBench is "academic-research-only". **CLAIMED** (sibling note).

### Inferences
- A hidden benchmark that only stores skills privately, runs scanners on them, and publishes aggregate scores and hashes (never the text) resembles the iParadigms fact pattern: a non-expressive, functional use with no market substitution. It is also plausibly "TDM" under DSM Art. 2(2)/4, since running automated analysis over text to generate information such as error rates fits the definition. This is my legal inference, not legal advice, and no court has ruled on scanner benchmarks.
- A subnet operator would be a commercial actor, so in the EU it relies on Art. 4, which yields to opt-outs, rather than Art. 3. Practical rule: skip sources that reserve TDM in a machine-readable way (robots/TDMRep/ToS). ClawHub's MIT-0 removes the issue for ClawHub content.
- The GitHub AUP's "open access publication" condition applies to scraping, not to API collection. Collecting through the GitHub API, under the API terms, is the safer path.
- Redistribution (e.g., publishing past windows after they rotate out) is where licensing bites. About 48% of GitHub skills have no clear license. A post-window release should be limited to MIT-0/permissive items or to metadata and hashes.

### Gaps
- DSM Art. 2(2) definition text and Recital 18 were not re-read here (the EUR-Lex fetch returned empty).
- No reading of GitHub ToS §H (API terms) or of Vercel's general API terms as they apply to skills.sh.
- US case law on generative-AI training (e.g., 2025 rulings) and the CJEU's pending TDM reference were not researched in this pass.
- No measured share of ClawHub or skills.sh skills with a machine-readable TDM reservation.

## Q3. Compute: cost of an open ~8B judge per window (3,000 skills × N miners), and published per-skill cost of existing scanners

### Takeaway
On one FP8 H100, an 8B instruct model at 5,000 input / 500 output tokens sustains about 6.4 requests/s (≈23k skills/hour). An L40S sustains about 1.8 req/s (≈6.4k/h). One 3,000-skill pass therefore costs about $0.35–0.65 of GPU time, and 3,000 × 64 miners costs about $23–41 per window on rented GPUs. Dynamic detonation is about 60–150× more expensive per skill (≈153 s, 14.1K tokens), so it suits once-per-skill ground-truth labelling, not per-miner scoring.

### Cited Findings
**Throughput**
- NVIDIA NIM benchmark v1.8.0, Llama-3.1-8B-Instruct, FP8, TP1, ISL 5000 / OSL 500, total output token throughput:
  - 1×H100 80G: 2,765.71 tok/s at concurrency 50 (TTFT 818 ms, ITL 16.5 ms) and **3,180.16 tok/s at concurrency 100** (TTFT 915 ms, ITL 29.7 ms). It saturates at ≈3,378 tok/s at concurrency 200, where TTFT is 4.4 s.
  - 1×L40S 48GB: 806 tok/s at concurrency 50 (TTFT 830 ms, ITL 60.5 ms) and **889.32 tok/s at concurrency 100** (TTFT 9.0 s).
  - No single-GPU A100 result.
  - The engine is a NIM container; the page does not say vLLM or TRT-LLM.
  - **VERIFIED.** [NVIDIA NIM perf (1.0.0 docs)](https://docs.nvidia.com/nim/benchmarking/llm/1.0.0/performance.html)
- MLPerf Inference v5.1 (Red Hat, published 2025-10-31), vLLM 0.10.0, FP8 Llama-3.1-8B-Instruct, CNN-DailyMail (avg input 778, avg output 73 tokens): **1×H100 SXM 5,777.08 tok/s offline / 5,103.99 server; 1×L40S 1,642.22 offline / 1,207.14 server.** **VERIFIED.** [Red Hat blog](https://www.redhat.com/en/blog/efficient-and-reproducible-llm-inference-red-hat-mlperf-inference-v51-results)
- RTX 4090 + vLLM + Llama-3.1-8B: GPTQ ≈599 tok/s, AWQ ≈579 tok/s. One batched test with a related Llama-based 8B reached ≈2,700–2,770 tok/s aggregate at 300 concurrent requests. **CLAIMED** (secondary blogs). [markaicode](https://markaicode.com/benchmarks/vllm-llama-31-rtx-4090-throughput-benchmark/)

**GPU prices (on-demand, per GPU-hour)**
- RunPod, page "Updated November 26, 2026" (Secure / Community):
  - H100 SXM $4.39 / $2.69; H100 PCIe $2.89 / $1.99
  - A100 80GB SXM $2.19 / $1.39
  - L40S $1.09 / $0.79
  - RTX 4090 $0.89 / $0.34; RTX 5090 $1.39 / $0.69
  - Serverless: H100 $5.89/h, L40S $1.89/h, 4090 $1.34/h
  - **VERIFIED.** [RunPod pricing](https://www.runpod.io/pricing)
- Lambda (1×, undated, "© 2026"): H100 SXM $4.89, H100 PCIe $3.79, GH200 $2.59, A100 40GB $1.99, A10 $1.29, A6000 $1.09, B200 $7.99. **VERIFIED.** [Lambda pricing](https://lambda.com/pricing)
- Modal (per second, undated): H100 $0.001097 (≈$3.95/h), A100 80GB $0.000694 (≈$2.50/h), L40S $0.000542 (≈$1.95/h), L4 $0.000222. **VERIFIED.** [Modal pricing](https://modal.com/pricing)
- Vast.ai's pricing page showed no numeric rates, only that interruptible is "50%+ cheaper" and reserved is "Up to 50% Off". **VERIFIED.** [Vast pricing](https://vast.ai/pricing)

**Existing scanners' per-skill cost and latency**
- arXiv 2607.02357v2 (SkillCloak/SkillDetonate, 2026-07-03), Table V: **SkillDetonate 14.1K tokens, 153 s per skill**; Cisco scanner 5.6K tokens, 21 s; naive agent 2.6K tokens, 38 s (DeepSeek via opencode). No dollar figures are given. The authors call 153 s acceptable for "an offline, once-per-skill install gate." Per-skill timeout is 900 s. **VERIFIED.** [arXiv 2607.02357v2](https://arxiv.org/html/2607.02357v2)
- OASB Skills Security Benchmark (results 2026-05-27) reports "Avg Scan Time" 4,692 (unit not given) for the HMA full pipeline. **VERIFIED** (page read; the unit is ambiguous). [benchmarklist OASB](https://benchmarklist.com/benchmarks/oasb_skills/)
- SkillTrustBench (Tencent, 2026-06-17): GLM-5.1's evaluation token cost is "under 10%" of Claude Opus 4.6's. Absolute figures are not given. **VERIFIED.** [Tencent Zhuque](https://matrix.tencent.com/en/2026/06/17/first-skill-trust-bench)
- NVIDIA SkillSpector docs: static checks "fast and deterministic" by default, an optional LLM semantic layer (`--no-llm` to disable), and no timing figures. **VERIFIED.** [NVIDIA docs](https://docs.nvidia.com/skills/scanning-agent-skills.md)
- Snyk agent-scan requires a Snyk account and `SNYK_TOKEN`. "Free-tier users … are subject to a daily usage limit" (number unstated), with no per-scan price. Skill content is sent to Snyk's API after secrets are redacted. **VERIFIED.** [snyk/agent-scan](https://github.com/snyk/agent-scan)

### Inferences (my arithmetic; inputs above)
- Requests/s = output tok/s ÷ 500:
  - H100: 6.36 req/s at concurrency 100 (≈22,900 skills/h); 5.53 req/s at concurrency 50.
  - L40S: 1.78 req/s at concurrency 100 (≈6,400/h).
  - Per-request latency at H100 concurrency 100 ≈ 0.92 s + 500 × 29.7 ms ≈ 15.8 s.
- Per 3,000-skill pass (one miner's policy, or one fixed judge):
  - H100: 0.131 GPU-h → **$0.35 (RunPod community) – $0.58 (RunPod secure) – $0.64 (Lambda) – $0.52 (Modal)**.
  - L40S: 0.468 GPU-h → **$0.37–0.51 (RunPod)**, $0.91 (Modal).
- Per window of 3,000 × N on H100:

  | N miners | Requests | H100 GPU-h | Cost range |
  |---|---|---|---|
  | 16 | 48k | 2.1 | $5.6–10.3 |
  | 64 | 192k | 8.4 | $22.6–41.0 |
  | 256 | 768k | 33.5 | $90–164 |

  L40S costs are about the same per request: $23.7–32.7 for N = 64, with 3.6× the GPU-hours.
- 500 output tokens is generous for a verdict. With ~50–100 output tokens the job becomes prefill-bound. The MLPerf numbers imply ≈62k input tok/s on an H100 (5,777 ÷ 73 × 778, assuming MLPerf's tokens/s counts output tokens). That suggests a ceiling of roughly 15 req/s at 4k input, about 2× cheaper than the table. This is an unverified extrapolation.
- RTX 4090 has no verified FP8/FP16 8B number. As the same Ada generation as the L40S with half the memory, it is plausibly at or below L40S throughput, at $0.34–0.89/h. That makes it cost-competitive but not verified.
- Dynamic labelling (SkillDetonate-style, 153 s, 2 vCPU/4 GiB assumed):
  - Compute per skill: ≈$0.0070 on E2B or ≈$0.016 on Modal sandboxes. Per 3,000 skills: **≈$21 (E2B) – $48 (Modal) compute + 42.3M agent tokens**.
  - Elapsed time: 127.5 sandbox-hours, or ≈1.3 h wall-clock at 100 concurrent sandboxes.
  - This cost is independent of N if run once per skill for ground truth.
- Per-miner static or LLM scanners like Cisco (21 s/skill) take ≈17.5 sequential hours per 3,000 skills unless parallelised. Latency, not dollars, constrains how long a window must be.

### Gaps
- No verified vLLM benchmark at ~3–5k input / ~100 output tokens on a single A100, L40S or 4090. The NIM 5000/500 figure is the nearest primary source, and its engine is unnamed.
- MLPerf's metric definition (output-only tokens/s) was not confirmed on the page.
- No published dollar-per-scan price for any commercial skill scanner (Snyk, Cisco AI Defense, Socket, Gen). Snyk's free-tier daily cap is unspecified.
- The DeepSeek API token price used by SkillDetonate was not checked, so the LLM cost of detonation is not priced.

## Q4. Sandboxing: isolation used for executing untrusted skills or packages, and cost per execution

### Takeaway
The norm is container-plus-hardening (gVisor) or microVMs (Firecracker). Academic skill detonation still uses plain Docker with eBPF tracing and fake-secret markers. Per-execution compute costs are under 2 cents for a 2–3 minute run.

### Cited Findings
- SkillDetonate:
  - It "runs an unmodified agent in a Docker sandbox, with eBPF pinned to the container's PID namespace."
  - Egress connects directly, with no TLS-interception proxy.
  - Sensitive paths outside the skill closure (e.g., `~/.ssh/*`, `*.env`) return an opaque marker such as `#dataNN`, so the real secret is never read. Other paths return ENOENT.
  - The paper does not mention gVisor or mocked services.
  - **VERIFIED.** [arXiv 2607.02357v2](https://arxiv.org/html/2607.02357v2)
- OpenSSF Package Analysis: "Sandboxing via gVisor containers ensures the packages are isolated". Nested gVisor runs under podman (needs `--privileged`). It records strace output, packet data and connections, files accessed and commands run, and loads results into public BigQuery. No per-package cost is given. **VERIFIED.** [ossf/package-analysis](https://github.com/ossf/package-analysis)
- E2B pricing:
  - $0.000014 per vCPU-second, $0.0000045 per GiB-second, CPU-only.
  - Hobby plan: $0, a one-time $100 credit, 10 concurrent sandboxes, 1 h sessions.
  - Pro plan: $150/month, 100 concurrent sandboxes (up to 1,100 with add-ons), 24 h sessions.
  - Enterprise: $3,000/month minimum.
  - **VERIFIED.** [E2B pricing](https://e2b.dev/pricing)
- Modal sandboxes cost $0.00003942 per core-second and $0.00000667 per GiB-second: "Sandboxes are billed at non-preemptible rates of 3x list price." **VERIFIED.** [Modal pricing](https://modal.com/pricing)
- Isolation technology per vendor: E2B uses Firecracker microVMs (own kernel per sandbox), Modal uses gVisor, Vercel Sandbox uses Firecracker, and Northflank supports Kata, Firecracker and gVisor. **CLAIMED** (vendor comparison pages, not primary docs). [Northflank](https://northflank.com/blog/e2b-vs-modal); [Vercel](https://vercel.com/i/e2b-alternatives)

### Inferences
- For a benchmark that detonates suspected-malicious skills to make labels, the minimum bar should be gVisor or Firecracker, not plain Docker. Add default-deny egress with a logging sinkhole, rather than SkillDetonate's direct egress, which lets a live payload actually exfiltrate or fetch a second stage, plus marker or canary secrets in place of real ones.
- Cost per execution is negligible: about $0.007–0.016 per 153 s run at 2 vCPU/4 GiB. The concurrency cap (100 on E2B Pro) sets wall-clock time, not dollars.

### Gaps
- Primary docs for E2B (Firecracker) and Modal (gVisor) isolation were not read. Anthropic's, OpenAI's and Cursor's own sandboxes for skills (bubblewrap/seatbelt, network-off containers) were not researched.
- No published per-execution figures from Socket, Phylum or OpenSSF.

## Q5. Safe handling: defanging, distribution norms, and legal or ethical guidance on dual-use artifacts

### Takeaway
Practice varies. Classic malware datasets defang (SOREL-20M zeroes PE header fields) or wrap samples (password "infected" ZIPs). Agent-skill datasets mostly publish raw malicious text with only credential scrubbing and a responsible-use notice. US policy (DOJ 2022) protects good-faith security research but not attacks. GitHub allows dual-use content short of directly supporting active campaigns. A hidden benchmark naturally satisfies "do not publish working payloads", because it never releases its samples.

### Cited Findings
- SOREL-20M (Sophos, 2020):
  - "The OptionalHeader.Subsystem flag and the FileHeader.Machine header value were both set to 0" so the binaries will not execute.
  - Benign samples are withheld because of IP risk.
  - "we cannot assist anyone in re-arming the file". Release is governed by Terms of Use.
  - Rationale: the disarmed set "will have much more value to researchers" than to attackers.
  - **VERIFIED.** [SOREL-20M](https://github.com/sophos/SOREL-20M)
- Datadog malicious-software-packages-dataset:
  - Each sample is a ZIP "encrypted with the password `infected`", with the warning "Do not run it on your machine."
  - Apache-2.0; **29,847 packages**; ecosystems npm, PyPI, IDE extensions and **AI Skills**.
  - Manually triaged; updated "regularly" with no fixed schedule.
  - **VERIFIED.** [DataDog dataset](https://github.com/DataDog/malicious-software-packages-dataset)
- MaliciousSkillBench (HF):
  - 7,505 malicious / 2,235 benign; CC BY 4.0; not gated.
  - Exact frozen skill text is public for 9,735 identities. For 5 records with credential material, "the exact original text is withheld and a sanitized representation is provided instead".
  - The card advises isolated, non-production environments and not executing untrusted skills or following embedded destinations.
  - **VERIFIED.** [HF card](https://huggingface.co/datasets/ProtectSkills/MaliciousSkillBench)
- ClawHub Security Signals (HF, MIT) ships `skill_md_content` and `skill_bundle_content` (full skill text and bundled files) alongside the scanner verdicts. The card does not mention redaction or defanging. **VERIFIED.** [HF dataset](https://huggingface.co/datasets/OpenClaw/clawhub-security-signals)
- SkillCloak/SkillDetonate states no release policy for the cloaking tool, no responsible-disclosure process with vendors, and no defanging. It links an archived ClawHub snapshot that includes removed malicious skills. **VERIFIED.** [arXiv 2607.02357v2](https://arxiv.org/html/2607.02357v2)
- GitHub AUP prohibits content that "directly supports unlawful active attack or malware campaigns that are causing technical harms" (e.g., delivering malicious executables, attack infrastructure). The prohibition is scoped to content without a dual-use purpose "prior to the abuse occurring". Bug-bounty activity "must only affect the organization whose bug bounty program authorized the activity." **VERIFIED.** [GitHub AUP](https://docs.github.com/en/site-policy/acceptable-use-policies/github-acceptable-use-policies)
- ClawHub permits defensive security tooling when "framed for authorized review, preserves evidence, and keeps human approval boundaries clear". It bans pipe-to-shell installers. **VERIFIED.** [ClawHub acceptable usage](https://docs.openclaw.ai/clawhub/acceptable-usage)
- US DOJ CFAA charging policy (2022-05-19): prosecutors "should decline prosecution if available evidence shows the defendant's conduct consisted of, and the defendant intended, good-faith security research". Good faith means accessing a computer "solely for purposes of good-faith testing, investigation, and/or correction of a security flaw or vulnerability" (definition borrowed from the Copyright Office DMCA rulemaking). The policy binds only DOJ, not state prosecutors or civil suits. **CLAIMED** (law-firm summaries). [Morrison Foerster](https://www.mofo.com/resources/insights/220525-cyber-crime-charging-policy); [Krebs](https://krebsonsecurity.com/2022/06/what-counts-as-good-faith-security-research/)
- Prompt-injection exposure while researching: the arXiv HTML page for GitSkills (2608.10906v1) ended with "a block of instructions and an embedded base64 payload that decodes to a SKILL.md file". The fetch tool flagged and ignored it. **VERIFIED** (observed in this pass). [arXiv 2608.10906v1](https://arxiv.org/html/2608.10906v1)

### Inferences
- For a hidden benchmark, the norm-compliant design is:
  - Keep sample text private.
  - Publish only aggregate metrics plus content hashes and metadata.
  - If past windows are ever released, release them like MaliciousSkillBench or Datadog (encrypted archive, warning, credential scrub) or like SOREL (disarmed). For text skills, disarming means replacing live URLs, domains, wallet addresses and keys with inert placeholders while keeping structure.
- Any LLM-based component of the pipeline, including validators' judges and the research tooling itself, will ingest adversarial text. Treat every skill as an injection carrier, as the GitSkills page showed.
- Synthetic attack generation (e.g., cloaking real malicious skills) produces new working payloads. Stating a no-release policy and running a disclosure channel to scanner vendors would match the CFAA "good faith" framing and the GitHub AUP dual-use line.

### Gaps
- EU and US export-control treatment of "intrusion software" (EU Dual-Use Regulation 2021/821, Wassenaar) was not researched.
- The EU Cyber Resilience Act and NIS2 duties on vulnerability handling, and coordinated-disclosure standards (ISO/IEC 29147/30111), were not researched.
- The text of the DOJ policy itself was not read, only law-firm summaries.
- No academic venue policy on releasing malicious-skill payloads (e.g., USENIX/IEEE S&P ethics guidance) was checked.

## Q6. Existing efforts that could make a new benchmark redundant

### Takeaway
Several public benchmarks and per-skill verdict feeds exist, but none combines a hidden test set with a fixed refresh cadence and fresh in-the-wild benign skills. Each is either a static public set (gameable once published), a registry's own verdicts (silver labels, no scanner error rates), or a small leaderboard. The gap a hidden, rotating benchmark would fill still appears open.

### Cited Findings
- ClawHub publishes per-version security verdicts through a public API (`/scan`, `/moderation`, batch `security-verdicts`) **VERIFIED** ([ClawHub API](https://docs.openclaw.ai/clawhub/http-api)), plus a 66.2k-row dataset with ClawScan, static, VirusTotal and SkillSpector fields and an `eval_holdout` split of 3.34k. No refresh cadence is stated. **VERIFIED.** [HF dataset](https://huggingface.co/datasets/OpenClaw/clawhub-security-signals)
- skills.sh exposes public per-skill audits from Gen, Socket and Snyk via `/api/v1/skills/audit/{source}/{skill}`. **VERIFIED.** [skills.sh API docs](https://www.skills.sh/docs/api)
- SkillTrustBench (Tencent Zhuque Lab + CUHK-Shenzhen, 2026-06-17):
  - 5,520 cases from 62,652 real skills, 9 threat categories, some "attack injection".
  - Metrics are recall, FPR and F1. Example result: Cisco Skill Scanner FPR 24%.
  - Published on HF. No hidden set is mentioned; the project promises "continuously enriching" the dataset with no schedule.
  - **VERIFIED.** [Tencent Zhuque](https://matrix.tencent.com/en/2026/06/17/first-skill-trust-bench)
- OASB Skills Security Benchmark (opena2a-org; results updated 2026-05-27): only 3 entries, metrics including FPR and average scan time. Hidden status and cadence are not stated. **VERIFIED.** [benchmarklist OASB](https://benchmarklist.com/benchmarks/oasb_skills/)
- The Datadog dataset covers malicious "AI Skills" with ongoing additions but no benign set. **VERIFIED.** [DataDog dataset](https://github.com/DataDog/malicious-software-packages-dataset)
- skillscan.sh benchmark: 1,002 skills (507 malicious, only 5 real in-the-wild). **CLAIMED** (sibling note). [skillscan.sh](https://skillscan.sh)
- arXiv 2611.30913 (2026-11-23) evaluated 6 detectors on 1,477 skills. The best (skill-scanner + Qwen3.6) missed 4.9% of malicious skills and flagged 17.8% of benign ones. **CLAIMED** (sibling note). [arXiv 2611.30913](https://arxiv.org/abs/2611.30913)

### Inferences
- Public static sets (SkillTrustBench, MaliciousSkillBench, ClawHub Signals) are now training data, and any scanner can overfit them. That supports a hidden, rotating set as a differentiator.
- Registry verdict feeds are a competing "label" source and a leakage channel. A subnet must assume miners will query ClawHub and skills.sh verdicts for any skill it serves verbatim.

### Gaps
- The live SkillTrustBench and SkillVetBench HF leaderboards were not loaded, so current entries and any planned refresh or hidden splits are unknown. A search summary described SkillVetBench as a live HF leaderboard (LLM-as-judge, zero FP on 22 benign controls), but returned no URL for it, so it stays unsourced.
- No registry was found that publishes its own scanner error rates (FP/FN against adjudicated labels) on a recurring schedule.
