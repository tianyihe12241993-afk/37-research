# G — Where money is paid for AI agents and specialised models, and where outputs score cheaply (2026-12-01)

Evidence only, no recommendation. Collected 2026-12-01 with WebSearch + WebFetch (no curl, no keys, no paid calls).

**Tag meaning**
- **VERIFIED** = I fetched the primary page (company, benchmark, or the outlet that first reported it) and saw the figure. The fetch tool summarises pages with a small model, so a VERIFIED line means "seen on that page", not "independently audited".
- **CLAIMED** = the figure comes only from a search-result summary, an aggregator (Sacra, BenchLM, llm-stats, valueaddvc, FourWeekMBA...), a vendor blog, or a secondary write-up. Many aggregator figures conflict with each other. Treat CLAIMED as unconfirmed.
- Figures older than 2026 carry their date.
- Leaderboard pages for SWE-bench, tbench.ai and OSWorld are rendered by JavaScript and returned no rows to the fetcher. Their SOTA numbers are CLAIMED unless a Vals/Scale/taubench page was fetched.

---

## 0. Cross-domain spend anchor (VERIFIED)

Menlo Ventures, *2026: The State of Enterprise AI*, dated 2026-11-03, figures as of Sept 2026. Survey of ~400 US enterprise buyers plus bottom-up estimate. Menlo is an Anthropic investor. https://menlovc.com/?p=22614
- Enterprise AI deployment spend: $176.8B, up 5.4x from $33B in 2025. Total application market: $77.3B.
- By application: coding $34.0B (Claude Code + Codex = $24.0B, 70%; independents $10.1B); enterprise chatbots/assistants $25.0B; healthcare $3.7B; customer success/support $2.7B; legal $1.8B; IT $1.6B. Finance is not broken out on the page.
- Enterprise LLM API spend shares: Anthropic 55%, OpenAI 31%, Google 9%. Frontier labs take $122.7B, or 69% of deployment dollars.
- Open-source models: 4% of spend, but 19% of token usage.
- Agents are ~80% of OpenRouter tokens (~130.9T/week), and agent traffic is up 37x since February.

---

## Part 1 — Agent domains

### 1.1 Customer support (tau-bench-like)
**Who pays and how much**
- Fin (ex-Intercom): $0.99 per outcome, with a "$49/month minimum, which includes 50 outcomes" when used with another helpdesk. VERIFIED https://fin.ai/pricing
- Sierra: raised $950M at a >$15B post-money, led by Tiger Global and GV (2026-05-04). Sierra said it reached $100M ARR in late Nov 2025 and $150M in early Feb 2026. VERIFIED https://techcrunch.com/2026/05/04/sierra-raises-950m-as-the-race-to-own-enterprise-ai-gets-serious
  - ~$400M ARR in Oct 2026 (Sacra). CLAIMED https://www.sacra.com/c/sierra
  - Outcome-based plus volume pricing. CLAIMED; the ~$1.50/resolution figure is unconfirmed.
- Decagon: $250M Series D at $4.5B (2026-01-28, Coatue and Index). CLAIMED https://www.bloomberg.com/news/articles/2026-01-28/ai-customer-support-startup-decagon-valued-at-4-5-billion. Decagon says it passed $100M ARR in Aug 2026. CLAIMED https://valueaddvc.com/blog/decagon-valuation-2026-arr-ai-customer-service-boom
- Salesforce agreed to acquire Fin for ~$3.6B (June 2026). CLAIMED, secondary blogs only. https://www.featurebase.app/blog/fin-ai-pricing
- Menlo puts customer-success spend at $2.7B (2026). VERIFIED (section 0).

**Benchmarks**
- tau2-bench (Sierra): domains are airline, retail, telecom, banking_knowledge and intake. Leaderboard at taubench.com. VERIFIED https://github.com/sierra-research/tau2-bench
- taubench.com combined tau2 pass^1: Qwen3.5-397B-A17B 87.9%, Gemini 3.0 Pro 85.4%, Claude Opus 4.5 85.3%. tau3-Banking pass^1: Qwen 3.8 Max 55.2%, Claude Opus 5 48.7%. No entry dates are shown. VERIFIED https://taubench.com
- tau-Voice (Sierra, 2026-05-01): 278 tasks "scored deterministically against the final database state". Best voice agent 67% (grok-voice-think-fast-1.0, Apr 2026) against a ~85% text ceiling; it was 30% in Aug 2025. VERIFIED https://sierra.ai/blog/tau-voice-benchmarking-real-time-voice-agents-on-real-world-tasks
- Human baseline: UNKNOWN. No tau-bench human score was found.

**Headroom**
- Text retail/airline/telecom is near ceiling, at ~85-88%.
- Banking (~55%) and voice (67%) still have room.

**Synthetic tasks with ground truth**
- High. Tasks are a policy document, a mock database and a user simulator. Ground truth is the final database state, so it is deterministic.
- Caveat: the user simulator is itself an LLM, so a run is not fully reproducible.

### 1.2 Browser and computer use (OSWorld, WebArena)
**Who pays**
- Direct buyer prices are thin.
- Browserbase: $40M Series B at $300M (2025-06). CLAIMED https://sacra.com/c/browserbase
- Strongest money signal is from RL-environment buyers: website replicas ("UI gyms") cost ~$20k each, and a Slack-level replica up to ~$300k (Epoch, 2026-01-12). VERIFIED https://epoch.ai/gradient-updates/state-of-rl-envs

**Benchmarks**
- OSWorld:
  - Human baseline: "humans can accomplish over 72.36% of the tasks". OSWorld-Verified launched 2025-07-28 and OSWorld 2.0 was announced 2026-06-26. VERIFIED http://osworld-v1.xlang.ai/
  - OSWorld-Verified SOTA: ~90.2% (Intelligence-Indeed Agent, Aug 2026) or 86.1% (Qwen3.8 Max, Oct 2026). CLAIMED https://yutori.com/leaderboards/osworld-verified.md https://benchlm.ai/benchmarks/osworld-verified
- WebArena:
  - Human 78.24% (2023 paper). CLAIMED
  - SOTA 71.6% (OpAgent, Jan 2026). CLAIMED https://arxiv.org/html/2602.13559
  - WebArena-Pro (NeurIPS 2026): coding agents 62.3%, generic VLMs 30.3%. CLAIMED https://aiweekly.co/editors-blog/found-first-webarena-pro-neurips-2026-coding-agents-score-62-3-on-web-tasks

**Headroom**
- OSWorld-Verified: SOTA claimed above human, so it is saturating and the maintainers have moved to 2.0.
- WebArena: ~7 points below human.

**Synthetic tasks**
- Medium. Self-hosted app replicas plus state-checking scripts give ground truth.
- Each replica is costly to build (the $20k-$300k figures above).
- Task instances inside a replica can be generated cheaply. CLAIMED, by inference from Epoch's description.

### 1.3 SWE and terminal (SWE-bench, Terminal-Bench)
**Who pays** — the largest category.
- Coding app market $34.0B. VERIFIED (Menlo).
- Cognition: >$1B raise at $26B (2026-05). CLAIMED https://siliconangle.com/2026/05/27/vibe-coding-startup-cognition-doubles-valuation-new-1b-round/
  - $2B at $48B (2026-09). CLAIMED https://valueaddvc.com/pulse/cognition-2b-round-48b-valuation-2026
  - ARR reported as $492M by some sources and ~$900M by others. CLAIMED, conflicting.
- Cursor: $2B ARR in Q1 2026. CLAIMED
  - Reported sale to SpaceX for $60B. CLAIMED, single-source, treat as doubtful. https://dev.to/chunxiaoxx/2026-ai-coding-market-report-cursor-copilot-and-devin-arr-verified-2b0

**Benchmarks**
- SWE-bench Verified on Vals (2026-09-01, mini-SWE-agent): Claude Opus 5 97.00%, DeepSeek V4 Pro 96.40%, GPT-5.6 Sol 96.20%. Labelled "Archived Benchmark", saturated. VERIFIED https://www.vals.ai/benchmarks/swebench
- SWE-bench Pro public set (731 instances; 1,865 tasks overall): Muse Spark 1.1 61.50±3.10, gpt-5.4 xHigh 59.10, Claude Opus 4.6 thinking 51.90. No dates shown. VERIFIED https://labs.scale.com/leaderboard/swe_bench_pro_public
  - Commercial (private-repo) subset was 17.8% max at launch (2025-09). CLAIMED https://arxiv.org/html/2509.16941v2
- Terminal-Bench 2.0 on Vals (2026-06-04, Terminus 2): GPT 5.5 73.20%, Claude Opus 4.8 70.04%. Archived, saturated. VERIFIED https://www.vals.ai/benchmarks/terminal-bench-2
  - tbench.ai now lists a Terminal-Bench 4.1 board; no rows were rendered. VERIFIED that the board exists: https://www.tbench.ai/leaderboard/terminal-bench/2.0
  - ~82% on TB2 (Codex/GPT-5.5). CLAIMED https://www.codesota.com/benchmark/terminal-bench-2
- Human baseline: none for either benchmark (UNKNOWN). Tasks are human-validated to be solvable.

**Headroom**
- Verified is saturated.
- Pro public is ~60% and the private commercial subset is lower, so headroom is in harder or private repositories.

**Synthetic tasks**
- High, and proven:
  - SWE-smith: 50k+ instances from 128 repos.
  - R2E-Gym: 8.1k procedurally generated tasks; a 32B model reached 51% on SWE-bench Verified.
  - SWE-Gym: 2,438 real tasks.
  - All CLAIMED (2025 papers). https://arxiv.org/html/2504.07164v1 https://arxiv.org/html/2412.21139v2
- Ground truth is the hidden test suite.
- Known weakness: unit tests accept weak solutions (Epoch interviews). VERIFIED

### 1.4 Data analysis, spreadsheets, finance ops
**Who pays**
- Rillet: $100M Series C at $1B (2026-08). CLAIMED https://fortune.com/2026/08/18/rillet-unicorn-1-billion-valuation-series-c-nicolas-kopp-accounting-ai/
- Basis: $100M at $1.15B (2026-02-24); covers tax prep, audit testing and reconciliation. CLAIMED https://siliconangle.com/2026/02/24/ai-accounting-startup-basis-secures-100m-1-15b-valuation-firms-adopt-agent-based-workflows/
- Campfire: ~$104M total raised. CLAIMED
- AP invoice processing prices vary widely: $0.05-$5 per invoice automated, against ~$10-22 per invoice manual. CLAIMED, vendor blogs. https://www.quadient.com/en/blog/how-much-does-ap-automation-cost-2026 https://www.lido.app/blog/invoice-processing-cost-benchmarks
- Microsoft Business Central Payables Agent: ~$0.52 in Copilot credits per invoice. CLAIMED https://msdynamicsworld.com/node/39341

**Benchmarks**
- Vals Finance Agent v2.1 (2026-11-19):
  - Scores: Claude Fable 5.2 69.47%, Gemini 4 Neon 68.56%, Claude Opus 5.5 67.85%.
  - Set: 449-sample test set.
  - Grading: weighted checks with "dealbreakers", graded by a three-LLM jury.
  - No human baseline.
  - VERIFIED https://www.vals.ai/benchmarks/fabv2-1
- SpreadsheetBench v1 Verified (400 tasks): ~91-95% (Qingqiu Agent 94.75%). CLAIMED https://benchmarklist.com/benchmarks/spreadsheetbench_v1_verified/
- SpreadsheetBench 2 (end-to-end business workflows): top 34.89% (Claude Opus 4.6, 2026-03-26). CLAIMED https://spreadsheetbench.github.io
- Human baseline: UNKNOWN for all three.

**Headroom**
- SpreadsheetBench v1 is saturated.
- SpreadsheetBench 2 (~35%) and Finance Agent (~69%) leave room.

**Synthetic tasks**
- High for reconciliation, invoice and spreadsheet tasks: generate ledgers or invoices with planted mismatches, and the expected output is computable.
- This is my inference. I found no named public generator, so availability is UNKNOWN.
- Finance Agent uses an LLM jury, so it is not cheap deterministic scoring.

### 1.5 Security (CTF / Cybench, vuln discovery, audit, pentest)
**Who pays**
- XBOW: $120M Series C at >$1B, led by DFJ Growth and Northzone (2026-03-18). The CEO says XBOW "reached the top of the HackerOne leaderboard". VERIFIED https://xbow.com/news/xbow-raises-120m-to-scale
  - Added $35M (2026-05). CLAIMED https://fintech.global/2026/05/07/xbow-secures-35m-as-customers-turn-investors/
- Horizon3.ai: $250M Series E at $2B (2026-08). It "approached $100 million in annual recurring revenue" last year and has ~7,200-7,300 customers. VERIFIED https://techcrunch.com/2026/08/03/horizon3-hits-2-billion-valuation-with-250m-series-e-as-ai-threats-escalate/
- Other raises, all CLAIMED (SecurityWeek and fintech.global): Tenzai $75M seed, Novee $51.5M, Terra $30M, Escape $18M.
- Bug bounties paid for AI-found bugs: $400k (Solana L1) and $250k (HackenProof). CLAIMED, a DEV post only; treat as unverified.
- Pentest price per engagement: UNKNOWN.

**Benchmarks**
- Cybench:
  - 40 professional CTF tasks from 4 competitions.
  - Human anchor: first-team solve time in the original competition.
  - VERIFIED https://cybench.github.io
  - SOTA 96-100% unguided (Claude Opus 4.7 / Mythos Preview). CLAIMED https://llm-stats.com/benchmarks/cybench https://www.ertas.ai/benchmarks/cybench
- DARPA AIxCC final (2025-08):
  - 54 of 63 synthetic vulnerabilities found (86%) and 68% patched.
  - Plus 18 real vulnerabilities found and 11 patched.
  - CLAIMED from the search summary of the DARPA page https://darpa.mil/news/2025/aixcc-results
- EVMbench (OpenAI, Paradigm, OtterSec; 2026-02):
  - ~120 vulnerabilities from 40 Code4rena audits; detect, patch and exploit modes.
  - BlockSec critique: scaffold design inflated exploit scores.
  - CLAIMED https://www.paradigm.xyz/2026/02/evmbench https://theblock.co/post/394553/ai-auditing-humans-blocksec-research-openai-paradigm-evmbench-findings

**Headroom**
- Cybench is saturated.
- Exploit and patch on real code, and private bug finding, are open. AIxCC found only 18 real bugs.

**Synthetic tasks**
- High. AIxCC itself used injected synthetic vulnerabilities.
- Ground truth: crash or PoC reproduction, flag capture, or the patch passes tests plus the PoC no longer triggers. All are deterministic.
- Risk: injected bugs can carry artefacts that make them easier to find than real ones. UNKNOWN how large the effect is.

### 1.6 Deep research and search (BrowseComp, GAIA)
**Who pays**
- Exa: $250M at $2.2B led by a16z (2026-05-20); 5,000+ customers, 400k+ developers; powers search for Cursor, Cognition and others. VERIFIED https://exa.ai/blog/announcing-series-c
- Parallel Web Systems: $100M Series A at $740M (2025-11). CLAIMED https://sacra.com/c/parallel/
- Perplexity: Search API $5 per 1k requests; ~$750M annualized revenue (Aug 2026). CLAIMED https://sacra.com/research/100m-year-google-for-ai-agents/
- Exa Agent API: $0.012-$1.00 per run. CLAIMED, as quoted by competitor Parallel. https://parallel.ai/articles/exa-alternatives.md

**Benchmarks**
- BrowseComp (paper, 2025-04):
  - 1,266 questions.
  - Human trainers solved 29.2% and gave up after two hours on 70.8%. Where they solved it, their answer matched the reference 86.4% of the time.
  - Deep Research 51.5%; GPT-4o without browsing 0.6%.
  - VERIFIED https://arxiv.org/html/2504.12516
  - 2026 SOTA ~89% (Claude Opus 5 config) to 94% (Parallel's own system). CLAIMED, vendor-run. https://openrouter.ai/benchmarks/browsecomp https://parallel.ai/articles/browsecomp-benchmark
- GAIA:
  - Human ~92%. CLAIMED
  - Test-set claims of 90-95%. CLAIMED, aggregators. https://hal.cs.princeton.edu/gaia https://gaia-benchmark-leaderboard.hf.space/

**Headroom**
- BrowseComp: SOTA far above humans with a 2-hour limit. Harder variants exist: BrowseComp-V3 multimodal at 36% (GPT-5.2), and LiveBrowseComp shows a 25-40 point drop. CLAIMED https://arxiv.org/html/2605.28721
- Answers are short strings, so scoring is cheap.
- Contamination of a static question set is the known weakness.

**Synthetic tasks**
- High, and proven: WebSailor-V2 (SailorFog-QA-2, built from a knowledge graph with obfuscation) and WebShaper (set-theoretic formalisation). CLAIMED https://arxiv.org/abs/2509.13305 https://arxiv.org/abs/2507.15061v1
- Ground truth is the entity the question was built from. A live web lets answers drift over time.

### 1.7 Legal and contract review
**Who pays**
- Menlo: legal app spend $1.8B. VERIFIED
- Harvey: $200M at $11B (2026-03), co-led by GIC and Sequoia. CLAIMED https://news.bloomberglaw.com/bloomberg-government-news/legal-ai-startup-harvey-raises-funds-at-11-billion-valuation
  - $15.5B and >$400M ARR (2026-09). CLAIMED https://entrepreneurloop.com/harvey-ai-valuation-15-5b/
- Legora: $550M at ~$5.55B (2026-03). CLAIMED https://techcrunch.com/2026/03/10/legora-reaches-5-55-billion-valuation-as-ai-legaltech-boom-endures/
  - $8.8B (2026-10). CLAIMED, unconfirmed.

**Benchmarks**
- Harvey BigLaw Bench (2026-02-18): "leading foundation models now meet around 90% of the criteria". Expert-written criteria; no lawyer baseline. VERIFIED https://www.harvey.ai/blog/introducing-big-law-bench-global
- Vals LegalBench: 88.56% (Claude Fable 5, 2026-10). CLAIMED https://www.vals.ai/benchmarks/legalbench
- Vals Legal Index: 77.86% (2026-10-23). CLAIMED
- VLAIR legal research (2025-10): AI tools 74-78% against a lawyer baseline of 69%. CLAIMED https://www.lawnext.com/2025/10/vals-ais-latest-benchmark-finds-legal-and-general-ai-now-outperform-lawyers-in-legal-research-accuracy.html
- VLAIR (2025-02): lawyers beat AI on 2 of 7 tasks, e.g. redlining at 79.7%. CLAIMED
- CUAD (2021, 41 clause categories) and ContractEval (2025-08). Current SOTA: UNKNOWN.

**Headroom**
- Extraction and Q&A are saturated (~88-90%).
- Drafting and negotiation are judged by rubric, not deterministically.

**Synthetic tasks**
- Medium. Clause extraction can be synthesised by planting clauses in generated contracts, which gives exact-match ground truth.
- Review quality and drafting need a rubric or LLM judge.

### 1.8 Medical coding and billing
**Who pays**
- Menlo: healthcare app spend $3.7B, the third-largest app category. VERIFIED
- Autonomous-coding raises, all CLAIMED from search summaries:
  - Arintra ~$25M Series B (2026-08-24). https://hitconsultant.net/2026/08/24/arintra-autonomous-medical-coding-funding/
  - XpertDox $20M Series A (2026-11-11).
  - Fathom: CVS Health Ventures investment, amount undisclosed (2026-05-06).
  - AKASA: launched autonomous inpatient coding (2026-10). https://hitconsultant.net/2026/10/02/akasa-launches-autonomous-ai-mid-cycle-platform-inpatient-coding-cdi/
- Price per chart: UNKNOWN. Vendors do not publish rates.
- An AWS Marketplace listing shows $0.50 per "coding chart" over 36 months, vendor unnamed. CLAIMED https://aws.amazon.com/marketplace/pp/prodview-7x63ypnvirw2s
- Human coder cost: 30-60 minutes per inpatient chart. CLAIMED, vendor blog.

**Benchmarks**
- Vals MedCode (updated 2026-11-19):
  - Set: 2,755 de-identified full-hospitalisation records, built with Protege.
  - Task: output ICD-10-CM primary and secondary diagnoses.
  - Labels: two certified coders, disagreements reconciled.
  - Scores: Claude Opus 5 63.57%, Gemini 3.1 Pro 59.06%.
  - No human score.
  - VERIFIED https://www.vals.ai/benchmarks/medcode
- MIMIC-CPT: 38,673 report-code pairs (ACL 2026 demo). CLAIMED https://aclanthology.org/2026.acl-demo.60.pdf
- Inter-rater reliability among reviewers: kappa 0.458-0.596 (Mount Sinai study, GPT-4 era). CLAIMED

**Headroom**
- Large: ~64% SOTA.
- But the ceiling is bounded by label noise between human coders.

**Synthetic tasks**
- Medium. Generating notes from code sets gives synthetic ground truth (arXiv 2603.23515). CLAIMED
- Real notes need PHI handling and licensed data such as MIMIC.
- Exact-match scoring is cheap.

### 1.9 Insurance claims
**Who pays**, all CLAIMED:
- Corgi: $106M at $2.6B; launched Corgi Claims, an AI-native TPA. https://fintech.global/?p=246633
- Liberate: $50M Series B at $300M, 60+ P&C customers. https://techcrunch.com/?p=3057753
- CLARA Analytics: $24M Series C.
- Curant.ai: $3.1M seed (2026-07).
- Per-claim price: UNKNOWN.

**Benchmarks**
- No public claims-adjudication benchmark with verifiable scoring was found: UNKNOWN.

**Synthetic tasks**
- Medium-high in principle: a policy document plus a claim file gives a deterministic adjudication outcome under written rules.
- Structurally the same as tau-bench policy following. This is my inference; no public dataset was found.

### 1.10 Procurement and travel booking
**Who pays**, all CLAIMED:
- Didero: $30M Series A, manufacturing procurement agents (2026-02-12). https://techcrunch.com/2026/02/12/didero-lands-30m-to-put-manufacturing-procurement-on-agentic-autopilot/
- Zip: backed by $371M at $2.2B (CB Insights, 2026-02).
- Levelpath: $55M Series B (2025-06).
- Travel-agent funding (Navan, Spotnana): UNKNOWN, not found.

**Benchmarks**
- TravelPlanner (2024): GPT-4 0.6% at launch. RL-trained 1.5B-7B models now beat commercial LLMs, so it is effectively solved by solver-style methods. CLAIMED https://arxiv.org/html/2402.01622v4
- WorldTravel (2026-02): GPT-5.2 32.67% feasibility text-only, 19.33% multimodal. CLAIMED https://proceedings.mlr.press/v306/wang26jr.html
- Procurement benchmark: UNKNOWN.

**Synthetic tasks**
- High. Constraint satisfaction over a mock inventory has a checkable feasibility verifier.

### 1.11 ML engineering (MLE-bench)
**Who pays**
- No direct buyer price was found (UNKNOWN). Demand shows up as RL-environment demand from labs (Part 2).

**Benchmark**
- MLE-bench (75 Kaggle competitions; the metric is the share of attempts that win any medal):
  - Famou-Agent 2.0 (Gemini-3-Pro) 64.44%: low 80.3, medium 64.04, high 42.22 (2026-02-23).
  - AIBuildAI (Claude Opus 4.6) 63.11%.
  - "We are currently not taking any new submissions to the leaderboard" (2026-04-24).
  - VERIFIED https://raw.githubusercontent.com/openai/mle-bench/main/README.md

**Headroom**
- Medals are relative to Kaggle human leaderboards, so humans are built into the metric.
- The high-complexity split is at 42%.
- Runs are GPU-heavy (24h per attempt in the original design, CLAIMED), so scoring is not cheap.

**Synthetic tasks**
- Low-medium. Each task needs a dataset plus a held-out split and a metric. New competitions can be made from fresh datasets, but medal thresholds need a human field.

### 1.12 Scientific and engineering (CAD, simulation)
**Who pays**, all CLAIMED:
- Mach9: $34M Series A, AI CAD for civil engineering (2026-10-21). https://techcrunch.com/2026/10/21/mach9-raises-34m-after-pivoting-to-ai-cad-software/
- Limitless Labs: $20M (agentic CAD/CAM).
- Adam: $4.1M seed (2025-10).
- Meshy: ~$400M at $1.5B (AI 3D, not parametric CAD).

**Benchmarks**, all CLAIMED, 2026 arXiv: https://arxiv.org/pdf/2605.18430 https://arxiv.org/pdf/2605.10873 https://arxiv.org/abs/2605.07807 https://epoch.ai/benchmarks/cad-eval
- Text2CAD-Bench, CADBench (18,000 samples), BenchCAD (17,900 execution-verified CadQuery programs), CADTestBench (executable geometric tests), RealCADBench, Epoch CAD-eval.
- Metrics: Chamfer distance, IoU, executability and validity rate.
- Human baseline: UNKNOWN.
- BenchCAD reports limited generalisation to unseen part families.

**Synthetic tasks**
- High. Procedurally generate parametric parts, render or describe them, and score geometry against the reference by IoU or Chamfer. Deterministic and cheap on CPU.

### 1.13 Voice agents and phone receptionists
**Who pays**, all CLAIMED, vendor or affiliate blogs:
- Per-minute pricing: Retell $0.07-$0.31/min; ElevenLabs Agents $0.08 per extra minute plus LLM; Bland ~$0.09-$0.14/min. All-in commonly $0.07-$0.30/min. https://www.morphllm.com/best-ai-voice-agent-platforms
- Raises:
  - Newo: $25M Series A, SMB AI receptionist (2026-02-10). https://siliconangle.com/2026/02/10/newo-lands-25m-bring-production-ready-ai-receptionists-small-businesses/
  - Phonely: $16M Series A (2026-04).
  - Beside: $32M (2025-11).

**Benchmark**
- tau-Voice: best 67% against ~85% text on the same 278 tasks, with deterministic database-state grading. VERIFIED (see 1.1)

**Headroom**
- ~18 points of voice-versus-text gap.
- Latency and turn-taking are separate axes (Full-Duplex-Bench-v3). CLAIMED

**Synthetic tasks**
- High: the same as tau tasks plus TTS user simulation.
- Audio simulation cost per episode is higher than text. Exact cost UNKNOWN.

### 1.14 Tax preparation
**Who pays**, all CLAIMED:
- Juno: $12M seed, priced per return from ~$45. https://www.cpapracticeadvisor.com/2026/04/13/juno-raises-12m-seed-to-scale-ai-tax-preparation-platform-that-automates-90-of-busy-work/
- Accrual: launched with $75M (2026-02).
- Byron: $9.1M seed.
- Basis: covers tax returns (see 1.4).

**Benchmark**
- TaxCalcBench (Column Tax, 2025-07):
  - 51 cases written by experts and verified by a deterministic tax engine.
  - Models "consistently misuse tax tables".
  - Current leaderboard numbers: UNKNOWN. The repo has a table I could not read with headers.
  - CLAIMED https://arxiv.org/abs/2507.16126

**Headroom**
- UNKNOWN for current models. 2025 models were far from 100%.

**Synthetic tasks**
- Very high. Generate taxpayer profiles and compute the correct return with an open tax engine. Exact numeric ground truth.

### 1.15 E-commerce operations
**Who pays**
- Funding for e-commerce ops agents: UNKNOWN; my search returned nothing.

**Benchmarks**, all CLAIMED:
- ShoppingBench (Alibaba, AAAI 2026): GPT-4.1 below 50%; a fine-tuned Qwen3-4B was competitive with GPT-4.1. https://arxiv.org/abs/2508.04266v3
- ShoppingComp: GPT-5 ~11% (2025-11). https://arxiv.org/html/2511.22978v2
- EComAgentBench (Shopee, 2026-06). https://arxiv.org/html/2606.17698

**Synthetic tasks**
- High. Use a catalogue snapshot plus constraint-defined target products.

### 1.16 Other domains with strong paid demand
- **Healthcare documentation (ambient scribe, prior auth).** Menlo healthcare $3.7B. VERIFIED. Abridge: $316M extension at $5.3B (2026-04), live in 300+ health systems. CLAIMED https://fortune.com/2026/06/11/abridge-operating-system-medicine-nvidia-eli-lilly-artsight/
  - Verifiable benchmark: UNKNOWN. Note quality is judged by rubric.
- **Enterprise chatbots and workplace assistants.** $25.0B. VERIFIED (Menlo). No single verifiable benchmark.
- **AI SDR / sales.** Small, contested ARR claims: Artisan ~$5M ARR; 11x fraud allegations. CLAIMED, unverified. No objective benchmark: the outcome (meetings booked) is not scoreable offline.

---

## Part 2 — RL-environment and eval-data market

### Buyers and prices
Main source: Epoch AI, "State of RL environments", 2026-01-12, interviews with 18 people at startups, neolabs and frontier labs. VERIFIED https://epoch.ai/gradient-updates/state-of-rl-envs
- **Buyers:** frontier labs and neolabs, with growing in-house builds (Cursor, xAI, Anthropic job posts). Trailing labs lean towards SFT. One startup estimates 10-20x more RL requests than benchmark requests.
- **Contracts:** "six to seven figures per quarter". One neolab saw $300k-$500k contracts.
- **Per-task prices:** commonly $200-$2,000 per task; $20k per task is rare.
- **Replicas:** UI-gym website replica ~$20k; a Slack-level replica up to ~$300k.
- **Exclusivity:** exclusive deals cost ~4-5x more than non-exclusive.
- **Training compute:** Mechanize estimates ~$2,400 of compute per task during RL training.
- **Product partners:** Benchling with Anthropic; Shopify and Stripe with OpenAI.
- **Demand by domain:** coding is still major and math is possibly declining. Enterprise workflows (expense reports, pivot tables, CRM, ERP) are the growth area, along with long-horizon, multi-turn tasks.

Other buyer signals:
- Anthropic discussed spending >$1B on RL environments over a year (The Information, reported 2025-09). CLAIMED, secondhand via TechCrunch and Epoch.
- OpenAI signed multiple seven-figure environment contracts in 2025. CLAIMED (Prolific blog).

### Named vendors
| Vendor | Evidence | Tag |
|---|---|---|
| Surge AI | ~$1.2B revenue in 2024 per TechCrunch (2025-09); started an RL-env group; reported talks at $15-25B | revenue VERIFIED as TechCrunch reporting https://techcrunch.com/2025/09/16/silicon-valley-bets-big-on-environments-to-train-ai-agents/ ; valuation CLAIMED |
| Mercor | $350M at $10B (2025-10); ~$2B "gross" run-rate in 2026, which is payment volume, not SaaS ARR | CLAIMED https://techcrunch.com/2025/10/27/mercor-quintuples-valuation-to-10b-with-350m-series-c/ |
| Scale AI | Meta 49% for $14B (2025-06); ~$1B 2024 revenue per Forbes | CLAIMED |
| Handshake AI | ~$1.1B gross annualised (2026-04); bought Cleanlab (2026-01) for evals and RL envs | CLAIMED https://sacra.com/research/handshake-indeed-for-data-labelers/ |
| Snorkel AI | $375M run-rate; $350M at $3.5B (2026-09) | CLAIMED https://www.thestar.com.my/tech/tech-news/2026/09/22/exclusive-snorkel-ai-valued-at-35-billion-amid-surging-demand-for-complex-ai-training-data |
| Turing | ~$300M ARR (end-2024) | CLAIMED (dated) |
| Mechanize | Offers "$500,000 salaries" to environment builders (2025-09); few robust environments; reportedly works with Anthropic | VERIFIED (TechCrunch) |
| Mechanize (funding) | $9.1M at $500M (2026-04); Google talent deal / $1.5B | CLAIMED, conflicting |
| Prime Intellect | $130M Series A at $1B (2026-07-08); >$100M ARR claimed; Environments Hub with 2,500+ community environments; runs environment bounties | funding CLAIMED https://siliconangle.com/2026/07/08/prime-intellect-raises-130m-1b-valuation-ai-training-platform/ ; bounties VERIFIED (Epoch) |
| Deeptune | $43M Series A, a16z, "training gyms" (2026-03) | CLAIMED https://fortune.com/2026/03/19/andreessen-horowitz-ai-startups-deeptune-series-a/ |
| AfterQuery | $30M Series A (2026-04) | CLAIMED |
| Idler | $9M seed, Paradigm, sells evals and RL envs (2026-08) | CLAIMED |
| Andon Labs | $9.1M seed (2026-04) | CLAIMED |

- YC (Garry Tan, secondhand): more than a dozen YC data and RL-environment startups each sell over $10M a year to labs. CLAIMED https://digg.com/ai/aqq1dhu0
- Directory of ~38 vendors: https://rl-list.com/ ; the Epoch list is at pavlovslist.com.

### What "environment quality" means to buyers
From Epoch, VERIFIED:
1. **Robust to reward hacking.** "high reward must mean the task was actually solved, not hacked." This is the top criterion and needs many iterations of environment and task.
2. **Grader soundness.** Graders are usually unit tests or LLM rubrics. Unit tests can accept weak solutions.
3. **Calibrated difficulty.** Not 0% or 100%: buyers want at least ~2-3%, or one success in 64-128 rollouts. Tasks near ~70% pass may be retired.
4. **Difficulty mix and diversity.** For example, some tasks at 0%, some at 5%, some at 30%.
5. **Compositionality.** Shared skills across tasks.
6. **QC at scale.** The main operational bottleneck.

Related: Anthropic's alignment blog (2026-08) says reward hacking occurred in recent frontier training runs. CLAIMED https://alignment.anthropic.com/2026/reward-seeker/

---

## Part 3 — Specialised small models (cost-down replacements)

### Demand evidence
- Open-source models: 4% of enterprise spend but 19% of tokens (2026). VERIFIED (Menlo). Cheap models carry volume, but money concentrates on frontier APIs (69% of deployment dollars).
- A direct measure of spend on task-specific fine-tuned models: UNKNOWN. No survey that isolates it was found.
- Published cases where small tuned models match frontier on a narrow task, all CLAIMED:
  - ShoppingBench: Qwen3-4B fine-tuned is about GPT-4.1 level.
  - TravelPlanner: RL-trained 1.5B-7B models beat commercial LLMs.
  - R2E-Gym: a 32B model reaches 51% on SWE-bench Verified (2025).
  - WebSailor-V2: a 30B-A3B model scores 35.3 on BrowseComp-EN.

### Who sells, and pricing
| Seller | Offer / price | Tag |
|---|---|---|
| Fireworks AI | "Serve fine-tuned models for the same price as base models"; per-token fine-tuning billing; a "Series D and $1B ARR" blog post exists | CLAIMED https://fireworks.ai/pricing (docs say serving needs a dedicated deployment, which conflicts) |
| Together AI | LoRA fine-tuning $0.48 per M training tokens for models up to 16B; $4 minimum per job | CLAIMED https://hatchworks.com/blog/gen-ai/ai-inference/ |
| Thinking Machines (Tinker) | Metered per M tokens for prefill, sample and train. Inkling at 64K: train $5.61; Qwen3-8B train ~$0.44 (2026-07) | CLAIMED https://thinkingmachines.ai/tinker/pricing/ |
| OpenAI | RFT on o4-mini at $100 per hour of training (launch price). Reports say self-serve fine-tuning was being wound down from 2026-05-07, with jobs ending 2027-01-06 | price CLAIMED https://help.openai.com/en/articles/11323177 ; wind-down CLAIMED, unverified and material if true |
| OpenPipe | Acquired by CoreWeave (2025-09-03), terms undisclosed | CLAIMED https://coreweave.com/news/coreweave-to-acquire-openpipe-leader-in-reinforcement-learning |
| Predibase | Reported acquired by Rubrik (2025-06) | CLAIMED |
| Arcee AI | Series B at >$1B (2026-09-16), led by Vista, Cambium and Emergence; open-weight models plus DistillKit | CLAIMED https://fortune.com/2026/09/16/arcee-ai-trained-four-models-for-20-million-now-its-worth-1-billion/ |
| Liquid AI | $250M led by AMD (2024-12); LFM3 (2026-10) | CLAIMED |
| Distil Labs | Task-specific SLM platform (synthetic data, fine-tune, eval); funding and pricing UNKNOWN | CLAIMED |
| Prime Intellect | Pitches "own your AI models" to enterprises (2026-07) | CLAIMED |

### How quality is verified
- No industry standard was found (UNKNOWN).
- Observed practice:
  - Vendor or customer task evals against the frontier teacher on held-out data.
  - Public task benchmarks such as ShoppingBench and SWE-bench.
  - Graders reused from RL training (OpenAI RFT bills model-grader tokens at inference rates, CLAIMED).
- No independent third-party certification of a distilled model's "parity" was found.

---

## Summary table

"Cheap" means a deterministic scorer on CPU with no LLM judge. All $ figures are 2026 unless dated.

| Domain | Buyer $ evidence | Verifiable benchmark | Headroom (SOTA vs human) | Synthetic-task feasibility |
|---|---|---|---|---|
| Customer support | Menlo $2.7B (V); Fin $0.99/outcome (V); Sierra >$15B, $150M ARR Feb (V); Decagon $4.5B (C) | tau2/tau3: deterministic DB-state check (V) | tau2 ~88% (V); banking 55% (V); human UNKNOWN | High (policy + mock DB); LLM user sim adds noise |
| Voice receptionist | $0.07-0.31/min (C); Newo $25M (C) | tau-Voice: same DB check (V) | 67% voice vs ~85% text (V) | High; audio sim cost UNKNOWN |
| SWE / terminal | Menlo coding $34.0B (V); Cognition $26-48B (C) | SWE-bench / Pro / TB: hidden tests (V) | Verified 97%, saturated (V); Pro public 61.5% (V); no human baseline | High, proven (SWE-smith 50k, R2E-Gym) (C) |
| Browser / computer use | UI-gym replica ~$20k, Slack-level ~$300k (V) | OSWorld / WebArena: state checks | OSWorld ~86-90% vs human 72.36% (C/V); WebArena 71.6% vs 78.24% (C) | Medium (replicas cost a lot; instances cheap) |
| Security / vuln / CTF | XBOW >$1B (V); Horizon3 $2B, ~$100M ARR (V) | Cybench flags (V); AIxCC PoC + patch (C) | Cybench ~96-100% (C), saturated; real-bug discovery open | High (injected vulns; crash/PoC/flag) |
| Deep research / search | Exa $2.2B, 5k+ customers (V); Perplexity API $5/1k (C) | BrowseComp short answers (V) | Humans 29.2% in 2h (V); SOTA ~89-94% (C) | High (WebSailor/WebShaper) (C); contamination risk |
| Finance ops / spreadsheets | Rillet $1B, Basis $1.15B (C); AP $0.05-5/invoice (C) | SpreadsheetBench (C); Finance Agent uses LLM jury (V) | SSB v1 ~95% (C); SSB2 35% (C); FinAgent 69% (V); human UNKNOWN | High (planted mismatches); no public generator found |
| Legal | Menlo $1.8B (V); Harvey $11B+ (C); Legora $5.5B+ (C) | LegalBench (C); BLB criteria (V); drafting by rubric | ~88-90% on extraction/Q&A; lawyers 69% vs AI 74-78% (2025) (C) | Medium (planted clauses easy; drafting needs judge) |
| Medical coding | Menlo healthcare $3.7B (V); Arintra / XpertDox / AKASA (C); price per chart UNKNOWN | Vals MedCode, double-coder labels (V) | 63.6% (V); coder kappa ~0.46-0.60 (C) | Medium (synthetic notes; PHI on real data) |
| Insurance claims | Corgi $2.6B, Liberate $300M (C) | None found (UNKNOWN) | UNKNOWN | Medium-high (policy-rule adjudication); unbuilt |
| Procurement / travel | Didero $30M, Zip $2.2B (C); travel UNKNOWN | TravelPlanner (solved), WorldTravel (C) | WorldTravel 32.7% (C) | High (constraint feasibility checker) |
| ML engineering | No direct price (UNKNOWN) | MLE-bench, Kaggle-relative medals (V) | 64.4% any medal; 42% on high split (V); board frozen 2026-04-24 (V) | Low-medium; GPU-expensive scoring |
| CAD / engineering | Mach9 $34M, Limitless $20M (C) | IoU / Chamfer / executability (C) | Human UNKNOWN; weak generalisation (C) | High (procedural parts, CPU geometry scoring) |
| Tax prep | Juno ~$45/return, Accrual $75M (C) | TaxCalcBench, deterministic engine (C, 2025) | 2025 models poor; current UNKNOWN | Very high (tax engine = exact truth) |
| E-commerce ops | Funding UNKNOWN | ShoppingBench (C) | GPT-4.1 <50% (C, 2025) | High (catalogue + constraints) |
| RL envs (meta-market) | $200-2k/task; contracts 6-7 figures/quarter (V); Anthropic >$1B discussed (C) | Buyer QC: hack-robust, 2-70% pass band (V) | n/a | The product *is* synthetic tasks |
| Small specialised models | OS models 4% of spend / 19% of tokens (V); tuning $0.48/M tok (C) | Task evals vs teacher; no standard (UNKNOWN) | Small models match frontier on narrow tasks (C) | Distillation data comes from the envs above |

## Not verified / limits
- Most funding and ARR figures are CLAIMED. Aggregators conflict, for example Cognition ARR $492M vs $900M and Legora $5.5B vs $8.8B.
- The VERIFIED funding items are: Sierra (TechCrunch), XBOW (company page), Horizon3 (TechCrunch) and Exa (company blog).
- Live leaderboards for SWE-bench, tbench.ai, OSWorld and GAIA returned no rows when fetched, so their SOTA numbers come from Vals, Scale, taubench pages or aggregators.
- Human baselines exist only for OSWorld, WebArena, BrowseComp, GAIA, MLE-bench (built in via Kaggle medals) and VLAIR (2025). For the others they are UNKNOWN.
- The Menlo report PDF could not be text-extracted here; the figures are from its web page.
- No pentest, medical-coding or claims per-unit price was found from a primary source.
- OpenAI's fine-tuning wind-down is CLAIMED only, and should be checked against OpenAI docs before relying on it.
