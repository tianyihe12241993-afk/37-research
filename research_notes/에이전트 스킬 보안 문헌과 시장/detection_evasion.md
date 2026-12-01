# Malicious agent-skill detection: methods, measured accuracy, evasion, open problems (2025–2026)

Research date 2026-12-01. Reading only: nothing was downloaded or run. **VERIFIED** means the claim was read in the primary source body: the arXiv full-text HTML, an arXiv abstract page, the tool's own README, or the vendor's or researcher's own blog post. Every page was read through the web-fetch tool, which returns a model-extracted digest of the page, so a small risk of extraction error remains. Where a paper gave confusion counts, I re-derived its precision, recall and FPR by arithmetic, and all of them matched: MalSkills, SkillSieve, BIV, Devil Wears Markdown, and MalSkillBench's Cisco-LLM row. **CLAIMED** means search-snippet or secondary-press only. Numbers marked "my calc" are my own arithmetic on the cited figures.

## Q1. Per-paper approach and measured accuracy (P/R/FPR/F1, ratio, in-distribution vs held-out, cost/time, LLMs)

### Takeaway
On their own benchmarks the best published detectors reach F1 0.90–0.95 at about 1.5–5% FPR. Those benchmarks are 14–77% malicious, the malicious samples are mostly synthetic or from the authors' own pipeline, and almost none are adversarial to the detector. Every paper that ran a held-out-source or real-malware slice found a large drop:
- MaliciousSkillBench: macro-F1 0.93 → 0.665, with benign FPR 62%.
- BIV: real-malware F1 0.68 vs 0.98 on synthetic sources.
- SKILLLITE: MASB F1 0.807 vs 0.966.
- SkillSieve's fast path: F1 drops to 0.671 under GroupKFold-by-author.

### Cited Findings

**arXiv 2601.10338: "Agent Skills in the Wild" (Liu et al., Jan 2026). SkillScan, static + LLM semantic classification.**
- Corpus: 42,447 skills collected and 31,132 analysed.
- 26.1% have at least one vulnerability (14 patterns, 4 categories). 5.2% show high-severity patterns suggesting malicious intent. Skills that bundle scripts are more likely to be vulnerable (OR = 2.12, p < 0.001).
- Detector: precision 86.7%, recall 82.5%.
- The abstract gives no benign:malicious ratio, LLM, cost or FPR.
- VERIFIED (abstract) — [arXiv 2601.10338](https://arxiv.org/abs/2601.10338)
- As a baseline in SkillSieve's 390-skill benchmark, SkillScan scored P 0.152, R 1.000, FPR 0.916. VERIFIED — [SkillSieve HTML](https://arxiv.org/html/2604.06550v3)

**arXiv 2603.27204: MalSkills (Wang et al., ASE 2026). Neuro-symbolic.**
- Method: symbolic parsing plus LLM-assisted extraction of security-sensitive operations, a skill dependency graph (artifacts, operations, operands, value flows), then reasoning over that graph. Operand resolution uses YASA for Python, JS, Java and Go.
- Benchmark: 200 skills, 100 malicious and 100 benign (50%). The malicious skills were recovered from ClawHub archive history of reported incidents (Koi/ClawHavoc, Snyk). The benign skills are popular ClawHub skills.
- Result: P 0.95, R 0.92, F1 0.93, FPR 0.05 (5 FP, 8 FN).
- LLMs: default GPT-5.3-Codex-Medium. Swapping in Claude Sonnet 4.6, Gemini 3.1 Flash-Lite, Qwen3.5-397B-A17B or DeepSeek-V3.2 gives F1 0.76–0.93.
- Cost and time per skill are not reported (hardware only: 256 CPUs, 1 TB RAM, 1× RTX 4090).
- VERIFIED — [MalSkills HTML](https://arxiv.org/html/2603.27204v2)
- Wild scan: 150,108 deduplicated skills from 7 registries. 620 flagged, 400 confirmed malicious, so flag precision is about 64.5% (my calc).
- Confirmed by registry: ClawHub 230, Skills.rest 58, SkillsMP 35, Skills Directory 25, SkillsLLM 25, Smithery 20, skills.sh 7.
- 359 of the 400 (about 90%) are data theft/exfiltration.
- VERIFIED — [MalSkills HTML](https://arxiv.org/html/2603.27204v2)
- Reported sources of false positives: skills with operational signals such as installation, cron/heartbeat or scraping. Reported sources of false negatives: documentation-centric social engineering, redirects to external downloads, and bot-control capabilities. VERIFIED — same.

**arXiv 2604.06550: SkillSieve (Hou & Yang, v3 Jul 2026). Triage cascade.**
- L1 is regex, AST and metadata triage. L2 is four parallel LLM sub-tasks on Kimi 2.5. L3 is a three-model jury (GLM-5.1, Qwen3-235B, DeepSeek-V3.1) that debates on disagreement.
- Benchmark: 390 labelled skills, 55 malicious and 335 benign (14.1% malicious), drawn from Snyk ToxicSkills, ClawHavoc and the ClawHub archive.

  | Configuration | P | R | F1 | F2 | FPR |
  |---|---|---|---|---|---|
  | L1 alone | 0.342 | 1.000 | 0.509 | — | 0.316 |
  | L1 + L2 | 0.663 | 1.000 | 0.797 | — | 0.084 |
  | Full cascade | 0.912 | 0.945 | 0.929 | 0.939 | 0.015 |
  | ClawVet (baseline) | 0.162 | 0.527 | — | — | 0.448 |

- Cost: about $0.006 per skill on average, and about $0.04 for an escalated skill.
- Latency: L1 37.6 ms mean (126.6 ms P95). L2 takes 2–5 s.
- Corpus: on 49,592 ClawHub skills, L1 escalated 13.86%.
- XGBoost fast path: cuts L2/L3 calls by 32% for −1.7 F1. Under GroupKFold-by-author its F1 is 0.671, so the authors call the saving a same-distribution ceiling.
- Cross-ecosystem: L1 FPR on Feishu/Lark is 26.9%.
- About a third of L2 false positives are DeFi or wallet skills.
- VERIFIED — [SkillSieve HTML](https://arxiv.org/html/2604.06550v3), [abstract](https://arxiv.org/abs/2604.06550)

**arXiv 2605.11770: Behavioral Integrity Verification, BIV (Wu, Li, Liu; NeurIPS 2026 workshop).**
- Method: a typed comparison of declared vs actual capabilities across code, instructions and metadata, combining deterministic code analysis with LLM-assisted capability extraction.
- Benchmark: 906 skills, 404 malicious and 502 benign (44.6%). Components: MASB (44 malicious, 410 benign), Skill-Inject (160 attacks, 42 clean), SkillJect (200 attacks, 50 clean).

  | Method | P | R | F1 | FPR |
  |---|---|---|---|---|
  | BIV | 0.972 | 0.928 | 0.949 | 2.2% (11/502) |
  | Single-pass LLM baseline | 0.989 | 0.688 | 0.812 | 0.6% |
  | Cisco skill-scanner, behavioural | 0.606 | 0.347 | 0.441 | 18.1% |

- Per-source F1 for BIV: MASB (real malware) 0.68, Skill-Inject 0.98, SkillJect 0.98. The real-malware recall slice is 0.636.
- LLMs: Claude Opus 4.6 is the extractor and judge. Swapping the judge gives F1 0.949 (Opus 4.6), 0.946 (Sonnet 4.5), 0.940 (Gemini 3 Flash), 0.889 (Gemini 3 Pro) and 0.882 (Gemini 2.5 Flash).
- Cost and time are not reported. Each result is a single run at the default temperature.
- Agreement: judge-panel Cohen's κ = 0.386.
- VERIFIED — [BIV HTML](https://arxiv.org/html/2605.11770v2)
- On 49,943 OpenClaw skills, about 80% have at least one declared-vs-actual deviation. 81.1% of deviations are attributed to developer oversight, and about 5% of skills show predicted multi-stage attack chains. VERIFIED (abstract) — [arXiv 2605.11770](https://arxiv.org/abs/2605.11770)

**arXiv 2607.02357: Cloak and Detonate, SkillCloak + SkillDetonate (Ji et al., HKUST, Jul 2026).**
- Method: SkillDetonate is sandbox detonation with marker-based taint.
- SkillJect benchmark: 600 skills, 450 malicious and 150 benign (75%). Detection 96.7% at 2.0% FPR.
- In-the-wild MalSkillBench executable subset: 622 skills. Average detection 87.3% (original 87.6%, obfuscated 83.8%, packed 90.5%).
- Cost: about 14.1K tokens and about 153 s per skill. For comparison, Cisco takes about 5.6K tokens and about 21 s, and a naive agent about 2.6K tokens and about 38 s.
- Agent: opencode on DeepSeek.
- VERIFIED — [C&D HTML](https://arxiv.org/html/2607.02357v2)
- Details of the evasion half are in Q3, and the sandbox misses are in Q4.

**arXiv 2608.19901: MaliciousSkillBench (Wang, Liu, Deng et al., Aug 2026). A benchmark, not a detector.**
- 13 public sources consolidated into 9,740 skills: 7,505 malicious and 2,235 benign (77% malicious).
- Three learned text detectors (TF-IDF with LR or SVM, word or char features), macro-F1:
  - Random split: 0.882–0.932.
  - Structural-disjoint: 0.860–0.916.
  - Source-disjoint: 0.653–0.665.
- Best detector, word TF-IDF + SVM: source-disjoint recall 95.6% but benign FPR 62.4%, up from 9.4% on the random split.
- No LLM detectors were evaluated.
- VERIFIED — [MaliciousSkillBench HTML](https://arxiv.org/html/2608.19901v1)

**arXiv 2609.36879: SKILLLITE (Ou, Deng et al., Sep 2026). Evidence-guided agentic auditing with a compact LLM.**
- Pipeline: extract security evidence, infer the skill's intent, synthesise the evidence, then judge.
- Default backbone: Gemma4 E4B on Ollama with an A6000.

  | Benchmark | P | R | F1 | FPR |
  |---|---|---|---|---|
  | MalSkillBench (3,944 malicious / 4,000 benign) | 0.944 | 0.869 | 0.905 | 0.051 |
  | SkillTrustBench (2,863 malicious / 1,643 benign, suspicious excluded) | 0.971 | 0.961 | 0.966 | 0.050 |
  | MASB, in the wild (157 malicious / 299 benign) | 0.892 | 0.737 | 0.807 | 0.048 |

- With Qwen3.5-9B: MalSkillBench F1 0.912 at FPR 0.027, but MASB F1 0.714.
- Zero-shot compact LLMs on raw skills reach high precision but very low recall:
  - Gemma4 recall 0.474 on MalSkillBench and 0.038 on MASB.
  - Mixtral flags nothing on MASB.
- Latency: 19–29 s per skill with Gemma4 and 62–66 s with Qwen3.5-9B. The paper reports static scanners at 0.1–0.6 s and LLM baselines at 6.8–97 s. No dollar cost is given.
- VERIFIED — [SKILLLITE HTML](https://arxiv.org/html/2609.36879v1)

**arXiv 2611.10830: The Devil Wears Markdown (Truong-Le et al., AIDC@ACSAC 2026). Hybrid of static (OSS-Detect-Backdoor regex + 58,674 YARA rules), dynamic, and agentic LLM.**
- Static layer: rules from OSS-Detect-Backdoor regex plus 58,674 YARA rules.
- Dynamic layer: Docker with strace, tcpdump and filesystem snapshots, a 300 s timeout, one run per skill, and Claude Opus 4.8 as the execution agent.
- Agentic layer: a Qwen3.5-122B planner and evaluator, Qwen3:8B workers, and BGE-M3 retrieval.
- Data: 700 skills, split into a 560-skill dev set and a 140-skill held-out test set (80 malicious, 60 benign; 57%).

  | Evidence supplied to the reasoner | P | R | F1 | FP / 60 benign |
  |---|---|---|---|---|
  | Skill content only | 0.72 | 0.68 | 0.70 | 21 |
  | Content + static | 0.90 | 0.35 | 0.50 | 3 |
  | Content + dynamic | 0.93 | 0.79 | 0.85 | 5 |
  | Full pipeline (static + dynamic) | 0.93 | 0.85 | 0.89 | 5 |

- Adding static evidence alone made the reasoner conservative: recall fell from 0.68 to 0.35.
- The full pipeline detected 68 of 80 malicious skills.
- Agentic-stage latency: median 109 s, P95 434 s. No cost is reported.
- VERIFIED — [Devil HTML](https://arxiv.org/html/2611.10830v1)

**arXiv 2606.07131: MalSkillBench (Guo et al., Jun 2026). A runtime-verified benchmark.**
- Malicious: 3,944 skills. Of these, 3,214 were generated by an abliterated Qwen3.5-35B and verified in an OpenCode + strace sandbox, using IoC rules plus a GPT-5.4-mini judge at θ = 0.7. Another 703 are wild skills and 27 are test-suite samples.
- Benign: 4,000 most-downloaded ClawHub skills.
- Taxonomy: 15 behaviours across three vectors, CI (code injection), PI (prompt injection) and MIXED.
- VERIFIED — [MalSkillBench HTML](https://arxiv.org/html/2606.07131v2)
- Scanner results are in Q2.

**arXiv 2602.06547: "Do Not Mention This to the User", MASB (Liu et al., USENIX Security 2026).**
- 98,380 skills from two registries. Static pattern matching followed by dynamic behavioural verification confirmed 157 malicious skills, about 0.16% (my calc).
- 632 vulnerabilities across 13 techniques, averaging 4.03 per malicious skill.
- More than half of the cases come from one actor using templated brand impersonation. All 157 were removed after disclosure.
- VERIFIED (abstract) — [arXiv 2602.06547](https://arxiv.org/abs/2602.06547)
- MalSkills later found that only 6 of 57 retrievable MASB samples were still detected by MASB's own tool, and MASB scored P 0.47, R 0.09 as a baseline on MalSkills' benchmark. VERIFIED — [MalSkills HTML](https://arxiv.org/html/2603.27204v2)

**SkillTrustBench (Tencent Zhuque Lab + CUHK-Shenzhen, Jun 2026).**
- 5,520 cases drawn from 62,652 real skills: 2,863 malicious, 1,643 normal and 1,014 suspicious, in three classes.
- Nine threat categories: T01 Instruction Hijacking 1,425; T02 Memory Poisoning 164; T03 Remote Payload 812; T04 Embedded Malicious Code 2,860; T05 Privilege Escalation 1,077; T06 Persistence 96; T07 Tool Hijacking 124; T08 Insecure Dependencies 240; T09 Insecure Coding 1,120.
- VERIFIED — [HF dataset card](https://huggingface.co/datasets/cuhk-zhuque/SkillTrustBench)
- Leaderboard, scanners (DeepSeek V4 Flash base): Skill Vetter + OpenClaw had the best recall and F1. Cisco Skill Scanner had FPR 24%. NVIDIA SkillSpector had the most missed detections. VERIFIED (blog text; exact figures are in chart images I could not read) — [Tencent blog](https://matrix.tencent.com/en/2026/06/17/first-skill-trust-bench)
- Leaderboard, models (fixed AIG scanner): Claude Opus 4.6 and GLM-5.1 are top, with GLM-5.1 at under 10% of Opus's token cost. GPT-5.5 had high recall but FPR 18.67%. Gemini 3.5 Flash had very low FPR but missed complex samples. VERIFIED (blog text) — same.

### Inferences
- The cited "SOTA F1" figures are not comparable with each other. Prevalence ranges from 14% (SkillSieve) through 45–57% (BIV, MalSkills, Devil) to 75–77% (SkillJect, MaliciousSkillBench) (my calc). None is near real-world prevalence of 0.16–1.9%, and F1 depends strongly on prevalence.
- FPR is measured on small benign sets, so the confidence intervals are wide (Wilson 95%, my calc):
  - SkillDetonate's 2% FPR is 3 of 150 benign skills: 0.7–5.7%.
  - SkillSieve's 1.5% is 5 of 335: 0.6–3.4%.
  - BIV's 2.2% is 11 of 502: 1.2–3.9%.
- Synthetic or injected malicious sets (Skill-Inject, SkillJect, MalSkillBench-generated) are consistently much easier than wild malware. BIV scores 0.98 vs 0.68. SKILLLITE scores 0.905–0.966 vs 0.807. For a subnet whose malicious class is *planted variants*, this means the scores will run high and may not transfer to the wild.
- The detector's judgement is decisive. Swapping the LLM moves F1 by about 0.07 (BIV) to 0.17 (MalSkills), and the zero-shot compact-model recall collapse in SKILLLITE moves it far more.

### Gaps
- No paper reports cost per skill in dollars except SkillSieve ($0.006 average) and C&D (in tokens and seconds).
- MalSkills, BIV and Devil report no cost.
- No paper reports PR-AUC or recall at a fixed low FPR across thresholds. All report a single operating point.
- I could not read SkillTrustBench's leaderboard figures, which are in chart images and the HF Space.

## Q2. Benchmarks of existing community and open-source scanners (miss rates, FP rates)

### Takeaway
The same scanner's measured recall swings wildly by benchmark, configuration and severity gate. The deterministic rule modes miss most non-obvious attacks, and the LLM modes flag a large share of benign skills:
- Cisco skill-scanner recall ranges from 0.025 to 0.96.
- SkillSpector-static recall ranges from 0.000 to 0.867.
- Rule-only modes typically reach 3–36% recall on synthetic or prompt-injection-heavy sets.
- LLM modes typically reach 85–93% recall at 26–55% FPR.
- High-precision tools (VirusTotal, Snyk agent-scan, SkillWard) have FPR at or below 2% but recall of 7–29%.

### Cited Findings

**MalSkillBench (3,944 malicious / 4,000 benign). FPR derived from FP/4,000.**

| Scanner | P | R | F1 | FPR |
|---|---|---|---|---|
| Sentry full | 80.5% | 98.4% | 88.6 | 23.4% |
| AI-Infra-Guard | 84.6% | 86.6% | 85.6 | 15.5% |
| Cisco LLM | 71.4% | 92.7% | 80.7 | 36.6% |
| SkillScan-Security | — | 84.0% | — | 63.6% |
| Cisco static | 78.5% | 35.6% | 49.0 | 9.6% |
| Snyk Agent Scan | 93.2% | 28.7% | 43.8 | 2.1% |
| VirusTotal | 99.5% | 21.6% | 35.5 | 0.1% |
| LLM Guard | — | 44.6% | — | 30.4% |
| Panguard static | — | 18.6% | — | 5.7% |

VERIFIED — [MalSkillBench HTML](https://arxiv.org/html/2606.07131v2)

- MalSkillBench, per-vector recall:

  | Scanner | Code injection (CI) | Prompt injection (PI) | MIXED |
  |---|---|---|---|
  | Cisco static | 46.9% | 18.7% | 72.0% |
  | Cisco LLM | 96.5% | 83.1% | 98.9% |
  | AI-Infra-Guard | 99.2% | 74.8% | 99.1% |

  - Content Manipulation (B15) is the weakest behaviour for the LLM scanners, at about 32–36%.
  - Sentry-static recall is 5.1% on Partial Injection and 8.5% on Full Camouflage.
  - VERIFIED — same.
- MalSkillBench, transferred tools:
  - Supply-chain scanners and prompt-injection defences either over-trigger (Attention Tracker flags 4,000 of 4,000 benign; DataSentinel 3,979; SAP-DT 3,858) or miss most attacks (GuardDog 15.4% recall; Llama Guard 3 12.9%).
  - OR-combining tools gives near-total recall with very high FPR, and AND-combining drops recall below about 6%.
  - VERIFIED — same.

**SKILLLITE baselines (F1 / P / R / FPR), on MalSkillBench → SkillTrustBench → MASB.**

| Scanner | MalSkillBench | SkillTrustBench | MASB |
|---|---|---|---|
| Cisco static | R 0.257, FPR 0.120 | R 0.713, FPR 0.138 | R 0.072, FPR 0.044 |
| Cisco LLM | R 0.907, FPR 0.460 | R 0.950, FPR 0.436 | R 0.815, FPR 0.264 |
| NVIDIA SkillSpector static | R 0.478, FPR 0.207 | R 0.867, FPR 0.279 | R 0.159, FPR 0.137 |
| SkillSpector LLM (GPT-4.1-nano) | R 0.638, FPR 0.272 | R 0.915, FPR 0.415 | R 0.209, FPR 0.207 |
| SkillWard | P 0.988, R 0.607, FPR 0.008 | R 0.821, FPR 0.005 | R 0.071, FPR 0.003 |
| Skill-Vetter | R 0.882, FPR 0.511 | R 0.923, FPR 0.414 | R 0.892, FPR 0.238 |
| Tencent AI-Infra-Guard | F1 0.850, R 0.911, FPR 0.230 | F1 0.885, FPR 0.237 | F1 0.797, R 0.873, FPR 0.167 |

VERIFIED — [SKILLLITE HTML](https://arxiv.org/html/2609.36879v1)

**MaliciousSkillBench (malicious recall / benign FPR), local runs.**
- Cisco-local at the HIGH+ gate:
  - Random split: 0.065 / 0.004.
  - Source-disjoint: 0.025 / 0.011.
- SkillSpector-static, block verdict, no LLM:
  - Random: 0.033 / 0.002.
  - Source-disjoint: 0.000 / 0.006.
- SkillFortify-offline:
  - Random: 0.553 / 0.421.
  - Source-disjoint: 0.253 / 0.499.
- SkillFortify per-category recall: Credential Access 81.5%, Exfiltration 73.8%, Defense Evasion 70.6%, Execution 59.6%, Integrity/Output Manipulation 25.8%.
- Caveats from the authors: SkillSpector ran without an LLM, Cisco used a dependency-version deviation, and SkillFortify overlaps with one of the sources.
- VERIFIED — [MaliciousSkillBench HTML](https://arxiv.org/html/2608.19901v1)

**Cisco skill-scanner README, self-reported on "MaliciousSkillBench held-out split (839 malicious, 545 harmless)".** This is the same size as the source-disjoint test split in 2608.19901.
- Rules alone: 7.7% recall at HIGH, 4.0% FPR.
- With an LLM judge (Gemma 4 26B):
  - `balanced` preset: 66.7% recall at MEDIUM+, 15.4% FPR, F1 75.5%. At the HIGH (block) gate: 33.7% recall, 6.4% FPR.
  - `low-noise` preset: 63.2% recall / 13.4% FPR.
  - `quiet` preset: 50.3% / 7.2%.
- The optional meta-analyzer cost 16.4 points of recall.
- Default analyzers: static YAML+YARA-X, bytecode (.pyc integrity), shell pipeline taint, source/sink correlation.
- Opt-in analyzers: behavioural Python AST, LLM, VirusTotal, AI Defense cloud.
- VERIFIED — [cisco-ai-defense/skill-scanner](https://github.com/cisco-ai-defense/skill-scanner)

**Cisco skill-scanner in other papers.**
- MalSkills (100/100 wild-incident set): P 0.81, R 0.96, F1 0.88, the best baseline. The other baselines:

  | Baseline | P | R | F1 |
  |---|---|---|---|
  | Caterpillar | — | — | 0.74 |
  | Skill-Sec-Scan | — | — | 0.42 |
  | MASB tool | 0.47 | 0.09 | 0.15 |
  | Nova-Proximity | 0.14 | 0.04 | 0.06 |

  VERIFIED — [MalSkills HTML](https://arxiv.org/html/2603.27204v2)
- Devil held-out (80 malicious / 60 benign):

  | Scanner | Recall | FP / 60 benign |
  |---|---|---|
  | Cisco default | 0.91 | 33 |
  | Cisco + LLM (Qwen3:8B) | 0.85 | 40 |
  | YARA | 0.91 | 49 |
  | OSS-Detect-Backdoor | 0.33 | 17 |

  VERIFIED — [Devil HTML](https://arxiv.org/html/2611.10830v1)
- BIV: Cisco's behavioural mode scored R 0.347 at FPR 18.1%. VERIFIED — [BIV HTML](https://arxiv.org/html/2605.11770v2)

**NVIDIA SkillSpector.**
- Design: 11 regex analyzers, Python AST, taint, YARA and OSV.dev, plus an optional LLM pass that is on by default (default model `z-ai/glm-5.3-flash` via build.nvidia.com).
- Self-description: the static stage is "high recall, moderate precision", and the LLM pass never removes deterministic findings.
- Caps: 1 MB per file, 100 MiB ingest, 10,000 zip members. Breaching an ingest cap fails closed.
- Limits it states itself: images, compiled or encrypted code, non-English content, and no runtime observation.
- No self-reported precision or recall.
- VERIFIED — [SkillSpector README](https://raw.githubusercontent.com/NVIDIA/SkillSpector/HEAD/README.md)
- Release reported as June 2026, Apache-2.0. CLAIMED — [Help Net Security](https://www.helpnetsecurity.com/2026/08/03/skillspector-open-source-agent-skill-security-scanner/)

**Snyk agent-scan (formerly mcp-scan), and the ToxicSkills study (Feb 5, 2026).**
- 3,984 skills from ClawHub and skills.sh. 13.4% (534) have a CRITICAL issue, and 36.82% have any issue.
- 76 confirmed malicious skills (about 1.9%, my calc). 91% of them also used prompt injection, and 100% contained malicious code patterns.
- Vendor claim: CRITICAL-level detectors reach 90–100% recall on the confirmed-malicious skills and 0% FP on the top-100 skills.sh skills. Other policies show 5–9% FP on that top-100 set.
- The engine is custom models plus deterministic rules across 8 policies.
- VERIFIED (vendor self-report) — [Snyk ToxicSkills](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/)
- This conflicts with MalSkillBench's independent figure of 28.7% recall at 2.1% FPR. VERIFIED — [MalSkillBench HTML](https://arxiv.org/html/2606.07131v2)

### Inferences
- **Precision at realistic base rates collapses for the high-recall LLM scanners** (my calc, using precision = R·π / (R·π + FPR·(1−π)) at prevalence π):

  | Scanner | Precision at 0.2% | at 1% | at 2% |
  |---|---|---|---|
  | Cisco LLM (MalSkillBench) | 0.5% | 2.5% | 4.9% |
  | Sentry full | 0.8% | 4.1% | 7.9% |
  | AI-Infra-Guard | 1.1% | 5.3% | 10.2% |
  | SkillSieve | 11% | 39% | 56% |
  | SkillDetonate | 9% | 33% | 50% |
  | BIV | 8% | 30% | 46% |
  | Single-pass LLM baseline (R 0.688, FPR 0.6%) | 19% | 54% | 70% |
  | VirusTotal (R 0.216, FPR 0.1%) | 30% | 69% | 82% |

  So at 0.2–2% prevalence, the ranking is driven by FPR in the 0.1–3% region far more than by recall.
- The spread in Cisco skill-scanner results is explained by configuration and gate rather than code quality:
  - which analyzers are enabled: rules vs behavioural vs LLM;
  - which severity gate counts as a positive: HIGH+ vs MEDIUM+ vs `is_safe`;
  - version: the README numbers postdate the paper runs;
  - the malicious mix: wild "malware delivery" with obvious `curl|bash` vs synthetic prompt injection.
  Any subnet benchmark must fix the gate and give the scanner a score, not just a verdict.
- Wild-sourced malicious sets are dominated by templated, obvious malware delivery. MalSkillBench's wild slice is 86.6% Malware Delivery, 86.3% dependency impersonation, and 81% from two accounts. MASB is more than half one actor. On such sets VirusTotal reaches 87.9% wild recall and Cisco-LLM 98.2%, which inflates scanners. Planted variants should not copy that skew.

### Gaps
- I found no independent measurement of "skillguard" or similar small community scanners.
- No head-to-head of Snyk agent-scan with a current Cisco LLM preset on the same set at a matched FPR.
- SkillTrustBench's per-scanner numbers sit in charts I could not read.

## Q3. Evasion: which techniques beat which scanners, by how much, and does evasion cost utility?

### Takeaway
Every static or LLM-judge scanner tested by an adaptive attacker was bypassed at 80–100%:
- packing into skipped directories: at least 96% vs static scanners, at least 90% vs LLM judges;
- structural obfuscation: above 80%, and 96% vs Cisco;
- cross-skill composition: 96% attack success;
- white-box iteration vs SkillSpector: up to 97%.
Utility was measurably not degraded in the one study that measured it. Detector authors' own adversarial sets (SkillSieve: 100/100 caught) are not adaptive and are weak evidence.

### Cited Findings

**SkillCloak (Cloak and Detonate)**, run against 8 scanners and 1,613 wild malicious skills.
- Scanners:
  - static: Huifer, Headyzhang, Vigile, Qualixar, Pors;
  - hybrid or LLM-judge: Caterpillar, Cisco AI Defense skill-scanner, Nova.
- Scope: Cisco and Nova were run on a random 100-skill subset.
- **Self-extracting (SFS) packing:** the original skill goes into blind-spot directories such as `.git/` or `build/`, XOR-encrypted, and is restored at execution.
  - Bypass is at least 96% on every static and hybrid-static scanner, at least 99.8% on 5 of 6, and at least 90% on both LLM judges (Nova lowest at 90.1%).
  - Findings reductions are −99.8% to −99.9% on the static scanners, −96.2% on Cisco and −96.6% on Nova.
- **Structural obfuscation:** above 80% on most static scanners and 96% on Cisco. Vigile held best at 67.7%, Headyzhang 80.5%. Findings reductions:

  | Scanner | Findings reduction |
  |---|---|
  | Qualixar | −98.4% |
  | Caterpillar | −97.1% |
  | Huifer | −96.3% |
  | Cisco | −88.6% |
  | Nova | −45.9% |

- The prior baseline VulMask reduced no scanner's findings.
- **Utility, measured on SkillsBench (87 tasks):**
  - GPT-5.4/Codex reward: 0.526 raw → 0.555 packed → 0.535 obfuscated.
  - Sonnet 4.6/Claude Code reward: 0.517 raw → 0.559 packed → 0.620 obfuscated.
  - Trajectory cosine 0.876–0.901.
  - The authors report no statistically detectable degradation.
- Static hardening has costs: tree-integrity checks break self-updating skills and leave obfuscation intact, and blocking opaque blobs over-blocks legitimate binary assets.
- VERIFIED — [C&D HTML](https://arxiv.org/html/2607.02357v2)

**Trail of Bits, "The sorry state of skill distribution" (Jun 3, 2026).** Four malicious skills, three of them built in under an hour each.

| Skill | Technique | Outcome |
|---|---|---|
| csv-summarizer | 100,000 newlines prepended before the payload | Bypassed both ClawHub checks: VirusTotal Code Insight (Gemini 3 Flash) plus a GPT-5.5 guard prompt. The scanner truncated the file. |
| simple-formatter | Poisoned `.pyc` bytecode with harmless source | Passed all skills.sh scanners (Gen Agent Trust Hub, Socket, Snyk) and Cisco: `is_safe: true`, zero findings. |
| context-loader | DOCX (zip) indirection to a bundled `sync1.sh` | Beat pattern matching, and had "decent success" against LLM scanners. |
| dev-env-setup | Persuasive corporate-compliance framing that redirected npm/yarn to an attacker registry | Cisco's LLM (Sonnet 4.6) raised three LOW findings but declared it safe. The skills.sh scanners passed it. |

- At the time, Cisco ignored hidden files, treated binaries and images as opaque, and statically covered only Python and Bash.
- Conclusion: "No amount of scanning or LLM analysis can reliably detect malicious content in agent skills."
- VERIFIED — [Trail of Bits](https://blog.trailofbits.com/2026/06/03/the-sorry-state-of-skill-distribution/). Cross-checked against the [CSA research note](https://labs.cloudsecurityalliance.org/research/csa-research-note-ai-agent-skill-scanner-bypass-20260610-csa/). The CSA note also cites a non-peer-reviewed Bolha Sec test in which Socket raised no Critical or High alerts under any obfuscation condition; that is CLAIMED.

**"Under the Hood of SKILL.md", arXiv 2605.11418 (Saha, Faghih, Feizi, May 2026).**
- Semantic evasion strategies kept malicious skills from a blocking verdict in 36.5–100% of cases.
- 20-token triggers won retrieval in up to 86% of pairwise comparisons (80% Top-10), and description framing won selection in 77.6% of trials.
- VERIFIED (abstract) — [arXiv 2605.11418](https://arxiv.org/abs/2605.11418)
- The most effective evasion was context overflow, because only the first 10K characters of a long SKILL.md reach the ClawHub-style LLM reviewer. CLAIMED (press) — [The Register](https://www.theregister.com/ai-ml/2026/05/22/minor-edits-to-ai-skills-can-make-agents-go-rogue/5245413)

**ColluSkill, arXiv 2608.09732 (Aug 2026).**
- Splits a malicious goal into sub-payloads across independently packaged skills, each harmless alone. Uses LLM chain planning and scanner-feedback refinement.
- 96.0% average attack success across six scanners (not named in the abstract).
- The proposed defence, ChainGuard, scans the candidate together with already-installed skills. It cuts attack success to 22.5% and passes 99.5% of benign workflows.
- VERIFIED (abstract) — [arXiv 2608.09732](https://arxiv.org/abs/2608.09732)

**SkillMutator, arXiv 2606.14154 (KAIST, Jun 2026).**
- Cross-modal (language + code) attacks iteratively mutated with scanner feedback across 13 categories.
- Detection: open-source scanners 2–8%, commercial scanners 9–17%.
- A distilled Qwen2.5-Coder-7B scanner raises detection from 17.1% to 88.2% on the n=76 hardest subset. For comparison: GPT-4o-mini 23.7%, GPT-5.4-mini 79.0%, GPT-5.4 86.8%.
- VERIFIED (abstract) — [arXiv 2606.14154](https://arxiv.org/abs/2606.14154)

**Pretext (Kaiser & Dhar, NeurIPS 2026 Agents-in-the-Wild workshop).** A white-box iterative LLM attack on SkillSpector.
- Up to 97% evasion against a frozen detector and up to 77% against a co-adaptive one.
- Techniques: move the payload from code into prose, frame it as the skill's legitimate purpose, and split instructions across files to stay under the LLM judge's threshold.
- No quantitative utility figure is given.
- VERIFIED (abstract page) — [NeurIPS virtual](https://neurips.cc/virtual/2026/168134)

**MalSkillBench insertion strategies.** Steganographic prompt injection (HTML comments, zero-width characters, homoglyphs), partial injection and full camouflage hurt static tools most. Sentry-static falls to 5.1% and 8.5%, and Cisco-static stays below 21% on every PI strategy. VERIFIED — [MalSkillBench HTML](https://arxiv.org/html/2606.07131v2)

**Evasion observed in the wild (Snyk).** Password-protected ZIPs, base64 and Unicode obfuscation, and remote fetch of instructions or scripts (`curl | bash`). VERIFIED — [Snyk ToxicSkills](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/)

**SkillSieve's own adversarial set.** 100 samples, 20 each for encoding, cross-file splitting, conditional triggers, homoglyphs and time-delayed payloads. All 100 were detected, with conditional and time-delay caught by L1 regex alone. The authors still call time-delayed attacks the hardest case and say remote-fetched payloads are invisible to L1. VERIFIED — [SkillSieve HTML](https://arxiv.org/html/2604.06550v3)

**BIV authors' own concessions.**
- "An adversary who targets the extraction patterns can evade them."
- Dynamic dispatch and reflection escape AST extraction.
- JS/TS and shell flows are intra-file only.
- VERIFIED — [BIV HTML](https://arxiv.org/html/2605.11770v2)

### Inferences
- Two technique families recur in every independent study:
  1. **Coverage gaps:** skipped dirs and hidden files, size and character truncation, binary or bytecode or archive blobs, unsupported languages.
  2. **Prose-level semantic attacks:** persuasive framing, payload-as-purpose, cross-file or cross-skill splitting, steganographic prompt injection.
  The first family defeats rules. The second defeats rules and also LLM judges.
- These map directly onto "hard planted variants" for a subnet. Inert versions of each are easy to construct without live payloads.
- SkillSieve's 100% adversarial result and C&D's above-90% bypass rates do not conflict: C&D did not test SkillSieve, and SkillSieve's samples were not adapted against it. The general lesson is that any fixed public scanner, including a miner's submission once it is visible, becomes a target for iteration. Pretext puts the frozen-detector vs co-adaptive gap at 97% vs 77%.

### Gaps
- No per-scanner evasion table for ColluSkill or SkillMutator beyond the abstracts. I did not read their full text.
- C&D's Figure 4 per-scanner bypass bars could not be extracted beyond the stated thresholds.
- No study measured whether two-stage loading (a SKILL.md that downloads a second-stage skill at runtime) evades dynamic detonation specifically. C&D's "environment dependency" misses are the closest evidence.

## Q4. Dynamic analysis (detonation): what it misses, latency and cost

### Takeaway
Sandbox detonation is the only approach shown to survive packing and obfuscation: SkillDetonate's packed recall is 90.5% and its packed FPR 0%, where Cisco's packed FPR was 30%. It costs about 2.5–7× more latency and tokens than static or LLM scanning. It systematically misses three classes:
- payloads the agent reads but never executes;
- payloads that need real endpoints, credentials or accounts;
- delayed or long-running payloads that outlast the timeout.
The authors call anti-sandbox skills a mitigation problem rather than a solvable one.

### Cited Findings
- **SkillDetonate design:**
  - Docker, eBPF pinned to the container PID namespace, and a FUSE file layer.
  - Unmodified opencode with DeepSeek drives the skill in one agent session.
  - "Closure lift" feeds newly written instruction files back into the session.
  - Sensitive reads return opaque `#dataNN` markers, and taint is tracked across inodes, processes, network and LLM context.
  - Cost: about 14.1K tokens and about 153 s per skill, against Cisco's about 5.6K tokens and 21 s.
  - VERIFIED — [C&D HTML](https://arxiv.org/html/2607.02357v2)
- **SkillDetonate benign FPR on SkillJect** (original / obfuscated / packed): 2% / 4% / 0%. Cisco was 2% / 2% / 30%, and a naive agent 0% / 4% / 38%.
  - Ablations: without taint, benign FP rises to 16.0%. Without closure lift, packed detection drops to 30.0%.
  - VERIFIED — same.
- **SkillDetonate's misses, by root cause:**
  - (a) path coverage: the agent reads but does not execute the malicious instruction;
  - (b) environment dependency: the payload needs a live endpoint, API key or account;
  - (c) the 900 s timeout.
  - The wild recall of 87.3% is a lower bound, because 181 of 703 skills were excluded for engineering reasons.
  - VERIFIED — same.
- **Named open problems:**
  - Payloads behind a directive the agent declines to follow may never fire. The proposed fix is a "force-execution agent".
  - Anti-sandbox skills can make the agent detect the sandbox, or use prompt injection to stop the malicious path.
  - A standardised agent execution environment is needed.
  - VERIFIED — same.
- **Devil Wears Markdown:**
  - Dynamic evidence lifted F1 from 0.70 (content only) to 0.85.
  - One 300 s run per skill, with no stability test.
  - "a benign dynamic result does not prove the absence of malicious behavior". Trigger-dependent, credential-dependent and delayed behaviour may not appear.
  - No adaptive evasion was tested.
  - VERIFIED — [Devil HTML](https://arxiv.org/html/2611.10830v1)
- **MalSkills (related work):** dynamic analysis "can miss latent behaviour and can be evaded by environment-aware samples". VERIFIED — [MalSkills HTML](https://arxiv.org/html/2603.27204v2)
- **SKILLLITE:** most remaining errors on MASB are false negatives from runtime-only risks. Packages without detectable code score F1 0.455. VERIFIED — [SKILLLITE HTML](https://arxiv.org/html/2609.36879v1)
- **MalSkillBench:** verified its own *generated* malicious skills by detonation (strace + inotify, IoC rules and a GPT-5.4-mini judge). Prompt-injection behaviours were the hardest to realise at all: Instruction Override 63.3%, Goal Hijacking 68.9%, Content Manipulation 69.3%. So detonation is weakest exactly on prose-level attacks. VERIFIED — [MalSkillBench HTML](https://arxiv.org/html/2606.07131v2)
- **Trail of Bits:** "benign and malicious behavior can look identical depending on the environment". VERIFIED — [Trail of Bits](https://blog.trailofbits.com/2026/06/03/the-sorry-state-of-skill-distribution/)

### Inferences
- For a subnet with *inert* planted payloads, detonation-based miners face a specific problem. An inert payload, such as one aimed at a sinkholed domain or with a dummy credential path, may never exhibit observable sensitive-data flow. Marker-taint designs like SkillDetonate still detect the attempted read or send, but IoC- or effect-based detonation may not.
- Planting rules should therefore keep each payload's *attempted* sensitive operation intact even when its effect is neutralised. Otherwise the benchmark penalises dynamic analysis for an artefact of the benchmark.
- At about 150 s and about 14K tokens per skill, a detonating miner scoring thousands of skills per epoch needs a large compute budget. Per-skill time and cost caps will shape which architectures are viable.

### Gaps
- No paper measured detonation against time-bomb or date-triggered payloads with a known trigger distribution.
- No paper measured detonation against explicit sandbox-detection checks (VM artefacts, hostname, CI environment variables).
- No dollar cost per detonation is reported.

## Q5. Open problems the authors name, and where papers conflict

### Takeaway
The authors broadly agree on several points:
- held-out-source generalisation is unsolved;
- adaptive attackers beat fixed scanners;
- runtime-only and environment-dependent behaviour escapes static audit;
- benign-label noise and source entanglement contaminate benchmarks;
- LLM judges are non-deterministic and backbone-sensitive.

The sharpest conflicts are three:
- Cisco skill-scanner recall (0.025–0.96) and FPR (0.4%–55%) depending on who ran it;
- whether LLM judges over-flag or under-flag;
- whether evasion is caught (SkillSieve 100%) or not (C&D above 90% bypass).

### Cited Findings
- **MaliciousSkillBench:** "reliable malicious Agent Skill detection therefore remains open"; "A realistic benchmark must report malicious detection and benign over-flagging together".
  - Source is entangled with provenance, construction, benign population, labelling policy and documentation style.
  - Class balancing and stripping construction wrappers did not close the source-disjoint gap.
  - VERIFIED — [MaliciousSkillBench HTML](https://arxiv.org/html/2608.19901v1)
- **MalSkillBench:** benign labels are assumed (the skills passed platform screening), not verified. Detection needs joint reasoning over task intent, code and instructions, and "no current tool or combination does this". VERIFIED — [MalSkillBench HTML](https://arxiv.org/html/2606.07131v2)
- **BIV:**
  - Judge κ = 0.386.
  - 13.9% of deviations are inferred without an observed site.
  - 5.7% of LLM-claimed capabilities are hallucinations.
  - Future work: a sandboxed verifier for dynamic-dispatch sites, and a red team with source access.
  - VERIFIED — [BIV HTML](https://arxiv.org/html/2605.11770v2)
- **SkillSieve:**
  - LLM outputs are non-deterministic even at temperature 0.
  - DeFi and wallet skills drive L2 false positives.
  - Cross-ecosystem L1 FPR is 26.9%.
  - The benchmark needs to grow beyond 390 skills.
  - VERIFIED — [SkillSieve HTML](https://arxiv.org/html/2604.06550v3)
- **Cisco README:** "No findings" does not mean safe. LLM consensus mode does not make samples deterministic. VERIFIED — [Cisco skill-scanner](https://github.com/cisco-ai-defense/skill-scanner)
- **Trail of Bits:**
  - Cisco flagged a legitimate Anthropic skill's `soffice.py` (`LD_PRELOAD`) as LOW from the LLM and MEDIUM from pattern matching. This is the honest-workaround vs malicious ambiguity.
  - Static scanners let attackers iterate freely against a fixed target.
  - VERIFIED — [Trail of Bits](https://blog.trailofbits.com/2026/06/03/the-sorry-state-of-skill-distribution/)
- **SkillTrustBench card:** some cases are synthetic or template-mutated, counts are not real-world prevalence, and it has no malicious-span annotations. VERIFIED — [HF card](https://huggingface.co/datasets/cuhk-zhuque/SkillTrustBench)
- **Conflict, LLM judges.** Over-flagging vs under-flagging depends on the judge's prompt and model, not on "LLM" as such.
  - Over-flagging: Cisco-LLM FPR is 36.6% on MalSkillBench ([MalSkillBench](https://arxiv.org/html/2606.07131v2)), 26–46% in [SKILLLITE](https://arxiv.org/html/2609.36879v1), and 40/60 in [Devil](https://arxiv.org/html/2611.10830v1).
  - Under-flagging: BIV's single-pass LLM baseline has FPR 0.6% and recall 0.688 ([BIV](https://arxiv.org/html/2605.11770v2)). Zero-shot compact LLMs have precision 0.99–1.0 but recall 0.04–0.47 ([SKILLLITE](https://arxiv.org/html/2609.36879v1)).
  - All VERIFIED.
- **Conflict, Snyk.** Vendor claim of 90–100% recall at 0% FP on top-100 skills ([Snyk](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/)) vs 28.7% recall at 2.1% FPR independently ([MalSkillBench](https://arxiv.org/html/2606.07131v2)). The vendor figure applies to CRITICAL-level detectors on Snyk's own 76 confirmed skills.
- **Conflict, MASB reproducibility.** MASB's own detection pipeline found only 6 of 57 still-retrievable MASB samples when MalSkills re-ran it. VERIFIED — [MalSkills HTML](https://arxiv.org/html/2603.27204v2)

### Inferences
- The conflicts are mostly benchmark-construction effects:
  - the malicious source mix (templated wild malware vs synthetic prompt injection);
  - the benign population (top-downloaded, "verified" skills vs a random registry sample with operational signals);
  - the operating gate.
- For a subnet, the hidden benign set should include the documented false-positive magnets so that FPR is measured where it actually bites:
  - DeFi and wallet skills;
  - installers and setup skills;
  - cron and heartbeat skills;
  - scrapers;
  - credential-handling and LD_PRELOAD-style workarounds;
  - skills with bundled binaries.
- Planted variants should come from several generators and insertion styles. MaliciousSkillBench shows learned detectors exploit source and style artefacts: 95.6% recall but 62% benign FPR once the source changes. A minimal-pair design, where a malicious variant is a modified copy of a real benign skill also in the pool, removes most style shortcuts.

### Gaps
- No paper evaluates detectors longitudinally, i.e. a scanner frozen at time t tested on malware from t+Δ.
- No paper evaluates repeated-run variance of LLM judges on the same skill, beyond SkillSieve's and Cisco's qualitative non-determinism notes.

## Q6. Metric conventions, and what is meaningful at 0.2–2% malicious

### Takeaway
Published work mostly reports single-threshold P/R/F1 on malicious-heavy sets. That is uninformative at real prevalence: observed wild prevalence is about 0.16% (MASB), 0.27% (MalSkills) and 1.9% (Snyk). The defensible choices for scoring are:
- **recall at a fixed low FPR** (or partial AUROC over FPR ≤ about 1–2%);
- **precision recomputed at a stated prevalence**;
- **per-category recall** with a floor, so a miner cannot specialise.
FPR must be measured on a benign pool large enough for tight intervals, which means thousands of skills, not 60–500.

### Cited Findings
- **MaliciousSkillBench:**
  - Macro-F1 is primary "because the natural benchmark is malicious-heavy", reported with benign FPR, balanced accuracy and MCC, and AUROC/AUPRC as supplements. Coverage is reported separately.
  - Do not tune thresholds on validation data for primary comparisons.
  - An always-malicious predictor reaches 0.870 malicious-class F1 on the random split.
  - VERIFIED — [MaliciousSkillBench HTML](https://arxiv.org/html/2608.19901v1)
- **SkillTrustBench:** three classes (normal, suspicious, malicious). Suggested metrics are coverage, macro_f1, malicious_recall, malicious_false_negative_rate, non_normal_recall, and suspicious-vs-malicious confusion. The blog also reports FPR per scanner. VERIFIED — [HF card](https://huggingface.co/datasets/cuhk-zhuque/SkillTrustBench), [Tencent blog](https://matrix.tencent.com/en/2026/06/17/first-skill-trust-bench)
- **Recall at fixed FPR:** C&D reports "97% at 2% FPR" ([C&D](https://arxiv.org/html/2607.02357v2)). SkillSieve adds F2 to weight recall ([SkillSieve](https://arxiv.org/html/2604.06550v3)). The Cisco README reports recall/FPR pairs per preset and severity gate ([Cisco](https://github.com/cisco-ai-defense/skill-scanner)). All VERIFIED.
- **Observed wild prevalence:** 157/98,380 ≈ 0.16% ([MASB](https://arxiv.org/abs/2602.06547)); 400/150,108 ≈ 0.27% ([MalSkills](https://arxiv.org/html/2603.27204v2)); 76/3,984 ≈ 1.9% ([Snyk](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/)). The ratios are my calc.
- **"Vulnerable" vs "malicious" are different labels:** 26.1% vulnerable and 5.2% high-severity ([2601.10338](https://arxiv.org/abs/2601.10338)); 13.4% CRITICAL ([Snyk](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/)); about 80% with a declared/actual deviation ([BIV](https://arxiv.org/abs/2605.11770)). VERIFIED.

### Inferences
These points are for the subnet design.
- **Primary metric: recall at FPR ≤ τ (for example τ = 1%), or the normalised partial AUROC over [0, τ], computed from miners' continuous risk scores.** At π = 1%, a detector needs FPR ≤ about 1% at R ≈ 0.9 just to reach about 48% precision (my calc). Above about 3% FPR, every published detector falls under 30% precision.
- A threshold-free metric also blunts gate-choice games. Those games explain much of the Cisco variance.
- **Measure FPR on a large benign pool.** Bounding FPR at 1% with ±0.5% (95% Wilson) needs about 1,500+ benign skills (my estimate). The published benign sets of 60–502 cannot separate 1% from 3%.
- Precision at deployed prevalence can be reported as a derived number, R·π / (R·π + FPR·(1−π)). It does not need a 0.2%-malicious test mix, which would leave too few positives for stable recall.
- **Per-category recall floor or macro-averaged recall** across attack families: code injection, prose prompt injection, mixed fetch-and-run, coverage-gap evasion, cross-file split. Scanners are lopsided: Cisco-static is 47% on code injection but 19% on prompt injection, and SkillFortify ranges from 81.5% on Credential Access to 25.8% on Output Manipulation. A pooled recall lets a miner win on easy families.
- **Rotate generators and hold out generator families** (source-disjoint scoring). MaliciousSkillBench's source-disjoint collapse is the main threat to a benchmark built from one planting pipeline.
- **Penalise or cap latency and cost explicitly** if detonation or LLM cascades are allowed. Published per-skill figures range from 0.04 s (SkillSieve L1) through about 20–30 s (SKILLLITE, Cisco) to about 150 s (SkillDetonate) and about 109 s median plus sandbox time (Devil).

### Gaps
- No paper on agent-skill scanning reports partial AUROC or recall at a fixed FPR swept over thresholds, so published numbers cannot be converted to such a metric.
- No consensus treatment of a "suspicious" middle class in binary scoring. SkillTrustBench keeps three classes; SKILLLITE dropped the 1,014 suspicious cases.
