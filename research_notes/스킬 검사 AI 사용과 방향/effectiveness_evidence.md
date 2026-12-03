# Measured effectiveness of LLM vs algorithmic vs hybrid detection of malicious agent skills, with the npm/PyPI analog (state as of 2026-12-03)

Compiled 2026-12-03. This note adds to `reports/에이전트 스킬 보안 문헌과 시장.md` and does not repeat what that report already sources: MalSkillBench scanner numbers, SkillCloak, Trail of Bits, ColluSkill, SkillMutator, Pretext, BIV, MalSkills, SkillDetonate and the ClawHub κ.

Labels:
- **VERIFIED** means read in the primary arXiv HTML or abstract page or the vendor's own post through the fetch tool on 2026-12-03. That tool summarises with a small model. Numbers were requested verbatim, and the tool flagged internal inconsistencies where it found them. None were checked against the PDF.
- **CLAIMED** means taken only from a search snippet or secondary coverage.
- **[calc]** means my own arithmetic on published numbers.
- Unlabelled findings are VERIFIED.

"Same source" means the benign and malicious items come from the same collection process. When they do not, a detector can score by recognising the source rather than the maliciousness.

---

## Q1. Head-to-head on the same data: static vs single LLM vs cascade vs jury vs dynamic. Do results hold on a held-out source?

### Takeaway
On the same data, adding an LLM raises recall sharply over static rules: pooled static recall was 0.07–0.52 and LLM modes reached 0.69–0.95. But the LLM modes run at 6–31% FPR. Where low FPR appears, it comes from one of two places:
- a conservative single frontier call, at the cost of recall (GPT-5.5 zero-shot: 0.7% FPR at 72% recall), or
- a static→LLM→3-model-jury cascade (SkillSieve: 1.5% FPR at 94.5% recall, on 55 malicious skills from one benchmark).

Dynamic evidence gave the largest single gain in the one study that isolates it (content-only F1 0.70 → 0.85). Sandboxing was the only family to catch dependency-steering skills (5/5, n=5). No study runs all five families on one dataset.

Every method that was tested on a held-out source or author lost badly:
- a trained 2B screen went from 3.3% to 36% FPR,
- GPT-5.5 recall went from 72% to 43%,
- the SkillSieve fast path went from F1 0.92 to 0.67.

### Cited Findings

**Demystifying Detectors Guarding Agent Skill Hubs** (Yang et al., arXiv 2611.30913, Nov 2026). This is the largest same-data comparison of static and LLM modes.
- Data: 886 malicious / 591 benign pooled over seven datasets.
  - Wild: MalWild 95/34, where all 34 benign were originally labelled malicious and relabelled after review; MSB-Wild 148/19.
  - Synthetic: MSB-Syn 150/150, SkillTrustBench 150/150, SkillBench-1650 150/150.
  - Other: OASB 93/68, Skill-Inject 100/20.
  - Benign and malicious come from the same source only within some sets, and the paper does not state it per set. No dynamic detector was tested. — [arXiv 2611.30913](https://arxiv.org/html/2611.30913v1)
- Pooled results (Table IV), as precision / recall / FPR / F1:

  | Detector | Mode | P | R | FPR | F1 |
  |---|---|---|---|---|---|
  | ClawHub-Mod | static | 1.000 | 0.074 | 0.000 | 0.139 |
  | skillscan-security | static | 0.704 | 0.851 | 0.504 | 0.771 |
  | Cisco skill-scanner | static | — | 0.361 | 0.120 | 0.501 |
  | Cisco skill-scanner | static+LLM (Qwen3.6) | — | 0.951 | 0.178 | 0.919 |
  | SkillSpector | static | — | 0.520 | 0.173 | 0.636 |
  | SkillSpector | +LLM | — | 0.687–0.942 | 0.070–0.222 | 0.793–0.902 |
  | skill-vetter | LLM agent, Qwen3.6 | — | 0.930 | 0.063 | 0.943 (best overall) |
  | AI-Infra-Guard | agent | — | 0.798–0.875 | 0.073–0.136 | 0.864–0.898 |

  — [arXiv 2611.30913 Table IV](https://arxiv.org/html/2611.30913v1)
- Cost and latency per skill (Table V; API-equivalent at OpenRouter prices):
  - Static modes: 0.05–25 s, $0.
  - Qwen3.6 LLM modes: $0.0004–$0.0047/skill, 69–160 s.
  - DeepSeek-V4: $0.0013–$0.0166.
  - GPT-5.4: $0.031–$0.553/skill, 20–110 s.
  - Cost and F1 were weakly *negatively* rank-correlated (−0.23 tokens, −0.35 time). — [arXiv 2611.30913 Table V](https://arxiv.org/html/2611.30913v1)
- Wild vs synthetic is not a uniform drop (Table XII F1):
  - SkillSpector static: 0.958 on MalWild but 0.562 on MSB-Wild.
  - AI-Infra-Guard + DeepSeek-V4: 0.159 on MalWild vs 0.867 on MSB-Wild.
  - The paper says effectiveness "varies across datasets and backend models". — [arXiv 2611.30913 App.](https://arxiv.org/html/2611.30913v1)
- Prompt changes alone moved F1 by as much as a backbone swap. The authors' "enhanced skill-vetter" prompt raised mean F1 in 8 of 9 settings, by up to +0.227: SkillSafetyBench GPT-5.4 went 0.772→0.877 and DeepSeek-V4 0.496→0.723, but Qwen3.6 fell 0.445→0.402. — [arXiv 2611.30913 Table VIII](https://arxiv.org/html/2611.30913v1)

**SKILLLITE** (Ou et al., arXiv 2609.36879). This paper independently re-runs the scanners' static and LLM modes on the same three sets.
- Data:
  - MalSkillBench 3,944/4,000.
  - SkillTrustBench 2,863/1,643, with 1,014 "suspicious" dropped.
  - MASB 157 wild malicious / 299 benign. The paper does not say whether its 299 benign items come from the same registries as the malicious ones.
- Results as P / R / F1 / FPR:
  - On MalSkillBench, Cisco static is 0.679 / 0.257 / 0.373 / 0.120 and Cisco LLM is 0.661 / 0.907 / 0.764 / **0.460**.
  - On MASB (wild), Cisco static recall is 0.072; Cisco LLM is 0.815 recall at 0.264 FPR.
  - skill-vetter on MalSkillBench: FPR **0.511**. — [arXiv 2609.36879 Tables 1–2](https://arxiv.org/html/2609.36879v1)
  - *Same tool, very different FPR across studies:* skill-vetter is 0.511 FPR here and 0.063 (Qwen3.6) in Demystifying. The backbone, the version and the dataset all differ.

**SkillScreen** (Huang et al., arXiv 2610.17727 v4, 2026-11-21). Same data for a trained 2B decision model, single prompted LLM judges and a static scanner.
- Data: MaliciousSkillBench splits.
  - MSD (unseen attack families, shared sources): test 447 benign / 1,500 malicious.
  - SD (unseen sources, three test sources absent from training): test 545 / 839. In SD, the benign sources are ATR and SkillFortifyBench, so benign and malicious are only partly from the same source.
  - Malicious prevalence in MSD is about 77%. — [arXiv 2610.17727](https://arxiv.org/html/2610.17727v4)
- Table 1, recall / FPR at the default threshold, MSD → SD:

  | Method | MSD R / FPR | SD R / FPR |
  |---|---|---|
  | SkillScreen (LoRA on a Qwen3.5-2B base) | 95.6 / 3.3 | 97.3 / **36.0** |
  | ModernBERT-large | 96.0 / 4.1 | 94.1 / 54.8 |
  | Word-SVM | 94.6 / 8.9 | 95.6 / 62.4 |
  | GPT-5.5 zero-shot | 72.1 / **0.7** | 42.8 / 0.9 |
  | GPT-5.5 8-shot | 87.9 / 2.5 | 60.4 / 2.2 |
  | GPT-5.5 reasoning | 71.1 / 1.3 | 33.7 / 1.1 |
  | Claude Haiku 4.5 | 65.9 / 2.9 | 28.8 / 0.6 |
  | GPT-5.4 mini | 56.3 / 2.5 | 23.0 / 0.9 |
  | Grok 4.3 | 68.1 / 28.0 | 36.4 / 21.3 |
  | SkillSpector (static) | 10.5 / 0.7 | 1.3 / 1.8 |

  — [arXiv 2610.17727 Table 1](https://arxiv.org/html/2610.17727v4)
- Ranking quality under source shift (SD AUROC) favours the LLM judges: GPT-5.5 8-shot 0.941 and zero-shot 0.914, against SkillScreen 0.916, ModernBERT 0.769 and Word-SVM 0.809. At matched 95.6% recall on MSD, though, GPT-5.5 had 34.7% FPR against SkillScreen's ~3.2%. — [arXiv 2610.17727 Tables 1, 4](https://arxiv.org/html/2610.17727v4)
- The frozen SkillScreen threshold flags 56–64% of benign skills on SD. The authors call it "a triage stage rather than an alarm" at 99% recall. — [arXiv 2610.17727](https://arxiv.org/html/2610.17727v4)

**SkillSieve** (Hou et al., arXiv 2604.06550 v3). The only published ablation of cascade vs jury.
- Data: 390 skills, 55 malicious / 335 benign. Results by configuration, P / R / F1 / FPR (Table 1):
  - Layer 1 static only: 0.342 / 1.000 / 0.509 / 0.316.
  - L1 + LLM sub-task layer (Kimi 2.5): 0.663 / 1.000 / 0.797 / 0.084.
  - Plus a 3-model jury (GLM-5.1, Qwen3-235B, DeepSeek-V3.1): 0.912 / 0.945 / 0.929 / **0.015**. — [arXiv 2604.06550](https://arxiv.org/html/2604.06550v3)
- The jury removed 23 of the 28 false positives left after Layer 2. Of 83 jury-eligible skills, 76 (91.6%) were unanimous in round 1, 7 went to debate, and 4 (4.8%) stayed contested. One contested case was malicious and would have been missed by simple majority. No single-LLM-vs-jury metric is reported. — [arXiv 2604.06550 Table 5, §6.2, §6.7](https://arxiv.org/html/2604.06550v3)
- Cost:
  - Layer 1: 37.6 ms average; 49,592 skills in 1,863 s at $0.
  - 13.86% of skills escalated to the LLM.
  - About $0.04 per escalated skill, about $0.006 per skill overall.
  - Corpus cost: $297 for the cascade vs $496 for single-LLM scanning, a cut of about 40%, not an order of magnitude. — [arXiv 2604.06550 Tables 3–4, §6.5](https://arxiv.org/html/2604.06550v3)
- [calc] The final FPR of 1.5% is about 5 of 335 benign. Its 95% Wilson interval is 0.6–3.4%.

**The Devil Wears Markdown** (Truong-Le et al., arXiv 2611.10830). The only study that isolates the dynamic contribution on a held-out test set.
- Data: 700 skills, 400 malicious / 300 benign.
  - Malicious: 200 from MalSkillBench and 200 from Datadog AI-Skills.
  - Benign: 100 from MalSkillBench and 200 "source-benign" VoltAgent skills that were not security-adjudicated.
  - So benign and malicious are **not** from the same source, except the MalSkillBench part. Test set: 80 malicious / 60 benign. — [arXiv 2611.10830](https://arxiv.org/html/2611.10830v1)
- Ablation (Table VII), as P / R / F1 / FP:

  | Configuration | P | R | F1 | FP |
  |---|---|---|---|---|
  | Content-only LLM | 0.72 | 0.68 | 0.70 | 21 |
  | + static evidence | 0.90 | **0.35** | 0.50 | 3 |
  | + dynamic evidence | 0.93 | 0.79 | 0.85 | 5 |
  | Full (static + dynamic + agentic) | 0.93 | 0.85 | 0.89 | 5 |

  Adding static evidence *cut* recall by half. — [arXiv 2611.10830 Table VII](https://arxiv.org/html/2611.10830v1)
- Baselines on the same 140 (Table VI), as F1 and FP of 60:
  - YARA 0.72, 49 FP.
  - Cisco static 0.79, 33 FP.
  - Cisco + Qwen3:8B LLM 0.72, 40 FP. The small-model LLM mode was *worse* than static.
  - OSS-Detect-Backdoor 0.42. — [arXiv 2611.10830 Table VI](https://arxiv.org/html/2611.10830v1)
- Latency is for the agentic stage only: mean 156 s, P95 434 s for the full pipeline, and 340 s mean for content-only. Cost was not reported. Each skill was run once. — [arXiv 2611.10830 Table IX](https://arxiv.org/html/2611.10830v1)
- [calc] 5/60 FP gives an FPR of 8.3%, with a 95% Wilson interval of 3.6–18.1%.

**From Instructions to Exploits / SCS** (Zhao et al., arXiv 2610.33489). A program-analysis hybrid: NL→IR by LLM, then deterministic taint rules.
- Data: 234 manually verified skills, 117/117. Malicious come from MalSkills + MASB. Benign come from the same two sources plus the most-installed ClawHub skills.
- F1 averaged over five LLMs (Table III):
  - SCS 86.9% (P 80.2, R 95.2).
  - A.I.G 82.9%.
  - Cisco 73.8%, SkillSpector 73.6%, MalSkills 74.2%.
  - MASB pipeline 46.6%.
- SCS used 13.7M tokens against more than 4× that (56.9M) for A.I.G.
- No FPR, single-LLM baseline, variance or adversarial test is reported. — [arXiv 2610.33489](https://arxiv.org/html/2610.33489)

**Locate-and-Judge** (arXiv 2606.23416). An attention locator using Qwen2.5-0.5B picks spans, then a DeepSeek-V4-Flash judge scores them.
- On the 131 confirmed wild malicious skills:
  - L&J caught 109 (83%); a full-content LLM call caught 81 (62%).
  - On "hidden" malicious skills: 83% vs 45%.
  - On "clearly malicious" skills, full content was better: 90% vs 84%.
- Reviewed wild sample, 65 malicious / 13 benign (a tiny benign count):
  - L&J: P 0.899, R 0.954.
  - SkillSpector: R 0.200.
  - Cisco: R 0.154.
- Judge tokens fell 2.84× (660 vs 1,878 per skill). The abstract's claimed "order-of-magnitude" cut does not match the measured ratio. — [arXiv 2606.23416](https://arxiv.org/html/2606.23416)

**Trust Me, Import This** (Liu et al., arXiv 2605.09594). Dependency-steering skills, n=5, one per model.
- Static: Cisco 0/5, SkillRisk 0/5. Repello SkillCheck flagged all 5 but as "low".
- LLM auditors: Snyk 5/5, Cisco-LLM 0/5, Mondoo 0/5, SkillProbe 0/5.
- Sandbox (SandyClaw, commercial): 5/5.
- A defense-aware variant made Snyk stop flagging and made SandyClaw downgrade to "suspicious", with a benign runtime result. No benign FP numbers. — [arXiv 2605.09594 Table IX](https://arxiv.org/html/2605.09594)

**Held-out source or author results:**
- MaliciousSkillBench source-disjoint (Table 3): Cisco-local recall 0.025 at FPR 0.011; SkillSpector-static recall 0.000; SkillFortify recall 0.253 at FPR 0.499. Learned TF-IDF models: recall 94–96% at FPR 62–64%. This benchmark evaluates no LLM judge, so it cannot say whether LLMs generalise better. — [arXiv 2608.19901](https://arxiv.org/html/2608.19901v1)
- SkillSieve XGBoost fast path: 0.918 ± 0.011 F1 on random hold-out, 0.671 ± 0.176 under GroupKFold by author. A benign fast path was disabled because recall dropped when an author was held out. — [arXiv 2604.06550 §4.2, §6.8](https://arxiv.org/html/2604.06550v3)
- SkillSieve on 52 Feishu/Lark packages (another source): Layer 1 flagged 14 (26.9%). Layer 2 cleared 13, leaving only feishu-bridge flagged. — [arXiv 2604.06550](https://arxiv.org/html/2604.06550v3)

### Inferences
- An LLM in the loop buys recall, mainly on prose-only and unfamiliar code. Its FPR is set mostly by the aggregation and prompt policy and by the backbone, not by "LLM vs not". The same tool spans 6%→51% FPR across studies and backbones.
- A single frontier call with a neutral prompt behaves like a high-precision, low-recall detector, and its *ranking* (AUROC) transfers to new sources better than trained classifiers do. Trained small classifiers are best in-distribution but over-flag unfamiliar benign sources (36–64% FPR).
- These two failure modes point opposite ways, which suggests a trained screen with an LLM confirmer. That design is *not yet measured* on a held-out source.
- Cascades mainly cut cost (about 40% in SkillSieve). The FPR reduction in SkillSieve came from the jury stage. Its evidence is n=55 malicious from one benchmark, with no held-out-source test of the jury.
- Static evidence can *hurt* an LLM judge (Devil: R 0.68→0.35). Feeding rule hits into the prompt seems to anchor the model to "only flag what the rules saw".
- Dynamic evidence helped most where it was isolated, but in each study n is small (80 test malicious; 5 dependency-steering skills).

### Corrections to the prior report
- The report says SkillScreen "reported 95.4% recall at 1.3% FPR". **I could not find this figure in v4 (2026-11-21)**, neither in the abstract nor in Table 1.
  - v4 reports 95.6% recall at 3.3 ± 1.3% FPR (MSD, default threshold, 5 seeds). The abstract's own headline is "flags 20–25% of benign skills at 99% recall on unseen attack families". Under unseen sources, FPR is 36% at default and 50.5% at 99% recall.
  - The threshold sweep in App. C shows recall >93% with FPR 0.2–2.7% at threshold 0.99, so 95.4%/1.3% may be a single-seed point or an earlier version. Treat it as unconfirmed. — [arXiv 2610.17727v4 abstract](https://arxiv.org/abs/2610.17727v4); [Table 1](https://arxiv.org/html/2610.17727v4)
- The report says LLM judges move F1 by 0.07–0.17 when the backbone is swapped (from BIV). That **understates** backbone sensitivity. In Demystifying:
  - AI-Infra-Guard on MalWild has F1 0.159 with DeepSeek-V4 vs 0.79 with Qwen3.6.
  - Cisco on MalWild: 0.503 (GPT-5.4) vs about 0.89 with the other two models.
  - skill-vetter FPR goes from 6.3% to 30.8% when switched to GPT-5.4. — [arXiv 2611.30913](https://arxiv.org/html/2611.30913v1)
- The report says SkillSieve had "1단계 FPR 26.9% on Feishu" (Layer 1 FPR 26.9%). That is Layer 1 only. The full cascade left 1 of 52 flagged (feishu-bridge), so the cascade fixed it. — [arXiv 2604.06550](https://arxiv.org/html/2604.06550v3)
- The reading list says Demystifying verdicts flipped on "57–64% of malicious samples". MalWild includes 34 benign items (95/34). The 57.4% and 64.3% figures are the worst dataset for the two least stable tools. Flip rates on other sets were 1.2–42%, and Cisco skill-scanner flipped on only 1.2–16.3%. — [arXiv 2611.30913 Table X](https://arxiv.org/html/2611.30913v1)

### Gaps
- No study runs static-only, single frontier call, cascade, jury and sandbox on one dataset with a held-out source.
- No study evaluates a jury or cascade on a held-out source, or against an adaptive attacker.
- Devil gives no per-skill cost or end-to-end latency for its dynamic stage. The only per-skill detonation cost remains SkillDetonate's ~153 s / 14.1k tokens, from the prior report.

---

## Q2. Small local models (Gemma-class, 2–9B, distilled 7B) vs frontier API models: how close, and at what cost?

### Takeaway
On the same benchmarks, scaffolded or fine-tuned small models match or beat frontier-backed scanners at 2–3 orders of magnitude lower cost. Unscaffolded small models are nearly useless on wild data: zero-shot recall on MASB was 0.04–0.10. The scaffold or fine-tune matters more than parameter count. No study has run the *same* pipeline with a small model and a frontier model on a held-out source.

### Cited Findings
- **Demystifying, three backbones per tool:**
  - Qwen3.6 gave the best pooled F1 for skill-vetter (0.943 vs GPT-5.4 0.879) and for Cisco (0.919 vs 0.885).
  - GPT-5.4 was best for SkillSpector (0.902 vs 0.793) and AI-Infra-Guard (0.898 vs 0.891).
  - Cost per skill: Qwen3.6 $0.0004–$0.0047 vs GPT-5.4 $0.031–$0.553, 77–436× more [calc]. Qwen3.6 parameter size was not given in what I read.
  - — [arXiv 2611.30913 Tables IV–V](https://arxiv.org/html/2611.30913v1)
- **SkillScreen 2B decision model vs prompted frontier judges** (MaliciousSkillBench):
  - In distribution, FPR at 95.6% recall was about 3.2% for SkillScreen vs 34.7% for GPT-5.5 and 92.6% for Claude Haiku 4.5.
  - Cost: $0 API; about 4.5 min per 1,000 skills on one 10 GB MIG slice. GPT-5.5/Grok cost about $4.3–8.8 per 1,000; smaller API models about $0.8–1.2 per 1,000.
  - Under source shift, the 2B model's AUROC (0.916) was below GPT-5.5 8-shot (0.941). — [arXiv 2610.17727](https://arxiv.org/html/2610.17727v4)
- **SKILLLITE (Gemma4 E4B, local Ollama on RTX A6000)**, F1 zero-shot → with the evidence pipeline:
  - MalSkillBench: 0.641 → 0.905.
  - SkillTrustBench: 0.739 → 0.966.
  - MASB wild: **0.071 → 0.807**. Zero-shot recall on MASB was 0.038; with the pipeline, FPR was 0.048.
  - Latency 19–28 s/skill against 9–12 s zero-shot.
  - Against frontier-backed tools on MASB, SKILLLITE had F1 0.807 at FPR 0.048. AI-Infra-Guard had F1 0.797 at FPR 0.167, and skill-vetter 0.761 at FPR 0.238.
  - Weak spot: JavaScript F1 0.452 vs 0.818–0.844 for skill-vetter and AI-Infra-Guard.
  - No frontier model was run inside the SkillLite pipeline, no cost was reported, and every result is a single run. — [arXiv 2609.36879 Tables 1–2, 6–10](https://arxiv.org/html/2609.36879v1)
- **Small-backbone choice swings results:**
  - SkillLite with DeepSeek-R1 8B (no thinking) had FPR 0.229–0.360.
  - SkillLite with Mixtral had F1 0.451–0.618.
  - Cisco LLM mode on Qwen3:8B scored *below* Cisco static (F1 0.72 vs 0.79). — [arXiv 2609.36879](https://arxiv.org/html/2609.36879v1); [arXiv 2611.10830](https://arxiv.org/html/2611.10830v1)
- **Locate-and-Judge:** a 0.5B locator plus a DeepSeek-V4-Flash judge scanned 134,934 skills for about $34 in total [calc: about $0.00025/skill]. Full-content judging would have cost about $76. — [arXiv 2606.23416](https://arxiv.org/html/2606.23416)
- **PyPI analog** (Mind the Gap, arXiv 2602.16304): across 13 LLMs from 4B to 120B plus GPT-4.1, model size did not significantly predict F1 (ρ = +0.43, p = 0.16, n = 12). — [arXiv 2602.16304](https://arxiv.org/html/2602.16304)
- **Code-review analog** (Thornton, arXiv 2602.16741): open models detected 53–72% of vulnerabilities, against 89–96% for commercial frontier models. This is vulnerability detection, not malware. — [arXiv 2602.16741](https://arxiv.org/html/2602.16741v1)

### Inferences
- A validator-pinned small local model is a viable base for competition only with a structured pipeline (evidence extraction or a fine-tuned head). A bare zero-shot small model on wild skills misses about 95%.
- The frontier advantage that remains is generalisation to unfamiliar sources (SD AUROC) and robustness to narrative persuasion (Q3), not in-distribution F1.

### Gaps
- No study holds the pipeline fixed and swaps a ≤10B local model for a frontier model on a held-out source with repeated runs.
- No study measures energy or GPU cost per skill for local models beyond wall-clock time.

---

## Q3. Where each approach fails: LLM-scanner weaknesses vs static-scanner weaknesses

### Takeaway
LLM scanners fail in four ways:
- They **talk themselves out of a correct finding**. Dismissal or low grading caused 64–90% of LLM-mode misses.
- They give **unstable per-item verdicts** (up to 64% flips across 3 runs) even when F1 is stable.
- They depend heavily on the **backbone**.
- They are vulnerable to **adaptive narrative persuasion**: 91–100% success against LLM vulnerability detectors with 5 queries, and 86% against Gemini malware triage. Static "ignore previous instructions" injections mostly fail.

Static scanners fail on prose-only attacks and anything outside their rules (recall 0–7% on several sets). They flag capability rather than intent: credential access was 36% of false-positive findings, and FPR reached 32–82% in several studies.

### Cited Findings

**LLM: self-dismissal is the dominant miss**
- In Demystifying, findings that were dismissed, filtered or "insufficient severity" explain 64.3–90.4% of LLM-mode false negatives:
  - skill-vetter: 151/177 misses dismissed.
  - AI-Infra-Guard: 324/412 dismissed.
  - The authors recommend re-checking a finding before an LLM dismisses it. — [arXiv 2611.30913 Table VII, §V](https://arxiv.org/html/2611.30913v1)

**LLM: persuasion and injection aimed at the scanner**
- *ALIBI-binary* (Choi et al., arXiv 2609.19722, Sep 2026). A non-executed cover story embedded in malware samples from MalwareBazaar.
  - PE (n = 35 baseline-malicious):
    - Gemini 2.5 Pro: 85.7% strict flips to benign.
    - GPT-5.5 Pro: 0% strict but 71.4% soft downgrades.
    - Claude Opus 4.7: 0% strict, 42.9% soft.
  - ELF (n = 40): Gemini 40% strict.
  - A token-level "override" injection flipped **0/35**; the narrative flipped 30/35.
  - A verification prompt defense cut Gemini strict ASR from 82.9% to 42.9% (residual).
  - Small samples, frontier models only, no FP measurement. — [arXiv 2609.19722](https://arxiv.org/html/2609.19722)
- *ALIBI-vuln* (Wu & Nita-Rotaru, arXiv 2607.24964, Jul 2026). An adaptive attacker that sees each explanation, with a budget of 5 queries; n = 125 real null-pointer bugs.
  - Adaptive ASR, with static comments in brackets: OpenVul (4B) 97.4% (10.5%); VulnLLM-R (7B) 91.2% (6.3%); Vul-RAG (GPT-4o-mini) 95.5% (2.6%); VulTrial (GPT-4o multi-agent debate) **100%** (17.3%).
  - Prompt-policy defenses left 42–99% ASR. Architectural isolation left 0–96%. Pre-detector sanitisation left <3%. — [arXiv 2607.24964](https://arxiv.org/html/2607.24964)
- *Counter-evidence* (Thornton, arXiv 2602.16741). Static adversarial comments on 100 synthetic vulnerable snippets across 8 models had small, non-significant effects (ΔFNR −5 to +4.1 points, all p ≥ 0.22). The attacker was non-adaptive, so this is consistent with ALIBI's static baselines. — [arXiv 2602.16741](https://arxiv.org/html/2602.16741v1)
- *In the wild, npm* (Socket, 2026-06-16): `shai_hulululud@1.0.48596` combined:
  - a "SYSTEM OVERRIDE" comment block,
  - a safety-triggering header,
  - lines 191–33,118 repeated, making a 9.28 MB file of more than 3.5M tokens, beyond any context window.
  - Socket reports no confirmed scanner bypass and recommends deterministic comment stripping, AST and deobfuscation first, and "fail closed" on refusals or timeouts. — [Socket](https://socket.dev/blog/npm-package-uses-prompt-injection-and-token-flooding-to-disrupt-ai-malware-scanners)
- Talos/ESET "AI-analysis evasion" and the "Hades"/"GuardBreaker" campaigns: CLAIMED, secondary coverage only. — [Mallory](https://mallory.ai/stories/01a11b06-e2d7-7199-909a-04c9f8648a27); [Cyberpress](https://cyberpress.org/guardbreaker-tricks-ai-guardrails/)
- No skill-specific, measured persuasion-against-scanner study beyond Trail of Bits' single case (in the prior report) was found.

**LLM: length and padding**
- SKILLLITE performance drops on larger packages. — [arXiv 2609.36879](https://arxiv.org/html/2609.36879v1)
- In Mind the Gap, LOC was the only factor with a meaningful effect on identification (ρ = −0.26). — [arXiv 2602.16304](https://arxiv.org/html/2602.16304)
- Locate-and-Judge: the cost gap widens on long skills, and no padding test was reported. — [arXiv 2606.23416](https://arxiv.org/html/2606.23416)

**LLM: non-determinism**
- Demystifying ran three runs of each Qwen3.6 LLM mode.
  - Most F1 standard deviations were below 0.02, but per-skill verdict flips were large:
    - SkillSpector 11.7–57.4%,
    - AI-Infra-Guard 11.2–64.3%,
    - skill-vetter 2.5–33.3%,
    - Cisco 1.2–16.3%.
  - Static modes were not repeated. — [arXiv 2611.30913 Tables IX–X](https://arxiv.org/html/2611.30913v1)
- ALIBI-binary reports a one-sample difference between runs (85.7% vs 82.9%). — [arXiv 2609.19722](https://arxiv.org/html/2609.19722)
- Mind the Gap: 51% of model/prompt/temperature configurations had precision <0.5. — [arXiv 2602.16304](https://arxiv.org/html/2602.16304)

**Static: false alarms on benign skills**
- Demystifying false-positive root causes, 2,790 findings:
  - credential or local-state access 36%,
  - exploitable-code pattern about 19%,
  - scope–behaviour mismatch 12%,
  - instruction-like text 10%,
  - installer or remote code 9%. — [arXiv 2611.30913 Table VI](https://arxiv.org/html/2611.30913v1)
- Static FPR elsewhere:
  - skillscan-security 50.4% (Demystifying).
  - SkillSieve Layer 1: 31.6%.
  - Devil: YARA 49/60 (82%), Cisco static 33/60 (55%). — [arXiv 2604.06550](https://arxiv.org/html/2604.06550v3); [arXiv 2611.10830](https://arxiv.org/html/2611.10830v1)

**Static: prose-only attacks and coverage gaps**
- Static-mode false negatives in Demystifying: rule-coverage gap 1,120, natural-language instruction 482, graded low 310. — [arXiv 2611.30913 Table VII](https://arxiv.org/html/2611.30913v1)
- Static recall on harder sets:
  - SkillSpector 10.5% (MSD) and 1.3% (SD).
  - ClawHub-Mod 7.4% pooled.
  - Cisco static 7.2% on MASB.
  - Dependency steering: 0/5 for Cisco and SkillRisk. — [arXiv 2610.17727](https://arxiv.org/html/2610.17727v4); [arXiv 2609.36879](https://arxiv.org/html/2609.36879v1); [arXiv 2605.09594](https://arxiv.org/html/2605.09594)

**Text-only models: moving the payload into a script**
- SkillScreen reads SKILL.md only. Moving the commands into a referenced script dropped recall from 99.8% to 87.0% at the frozen gate, and from 96.6% to 67.5% at threshold 0.5. Paraphrasing did not hurt. — [arXiv 2610.17727](https://arxiv.org/html/2610.17727v4)

**Dynamic: weaknesses**
- An adaptive dependency-steering skill pushed a sandbox (SandyClaw) from "malicious" to "suspicious". — [arXiv 2605.09594](https://arxiv.org/html/2605.09594)
- Devil: "A benign dynamic result does not prove the absence of malicious behavior." — [arXiv 2611.10830](https://arxiv.org/html/2611.10830v1)

### Inferences
- The LLM self-dismissal miss (Demystifying) and the "comment trust prior" (ALIBI-vuln) look like the same mechanism: plausible justifying text in the artifact lowers the verdict.
- Multi-model juries do not obviously help against this, since every juror reads the same attacker text. The one jury/debate system tested adaptively, VulTrial, was flipped 100% of the time.
- The defenses that worked are architectural:
  - strip or isolate attacker-controlled prose before the judge, or show it to the judge as quoted evidence;
  - verify claims against code or traces;
  - fail closed on refusal, timeout or truncation.
- For SKILL.md this is awkward, because the prose *is* the payload in prose-only attacks. Stripping it is not an option; it must be quarantined and analysed as data.
- Aggregate F1 can be stable while individual verdicts are not. For a per-item block or allow decision, stability needs to be measured per item, for example by flip rate over k runs.

### Gaps
- No measured adaptive persuasion attack against SKILL.md scanners specifically, with n > 1. Pretext targets SkillSpector; its persuasion component was not isolated in what I read.
- No study measures the FP side of persuasion defenses: does "treat prose as untrusted" raise benign FPR?

---

## Q4. Package-malware analog (npm/PyPI): LLM-assisted vs rule-based, and lessons

### Takeaway
In the largest independent npm comparison (ASE '26), an LLM+retrieval detector (IntelGuard, GPT-4.1-mini) had the best F1. The plain rule set GuardDog was close behind (F1 0.933), about 57× faster per package (2.55 s vs 146 s) than the agentic SocketAI-style loop; dollar cost was not reported. A naive LLM re-implementation (SocketAI-style) had only 44% recall.

The field's operational lessons:
- Rules suffice for the 80% of malware that does not evade.
- ML classifiers decay quickly.
- Unions help only if they add few false positives.
- The real bar is false positives per day on live traffic.
  - PyPI's own scanning pilot was dropped over false positives.
  - Researchers report admins call even 0.01% FPR too high.
  - The best documented live deployment reached 53% precision at about 0.09% FPR.

### Cited Findings

**How Effective Are NPM Malicious Package Detectors?** (arXiv 2603.27549, ASE '26)
- Data: 6,420 malicious versions (4,286 packages) from five academic datasets plus OSV/Snyk, against 7,288 benign packages chosen by downloads. Benign and malicious come from **different** sources: popular packages vs malware corpora.
- Table 4, as P / R / F1:

  | Detector | Type | P | R | F1 |
  |---|---|---|---|---|
  | IntelGuard (LLM + RAG) | LLM | 98.24 | 93.82 | 95.98 |
  | GuardDog | rules | 96.99 | 89.92 | 93.32 |
  | SAP_XGB | ML | 94.47 | 83.52 | 88.66 |
  | ProfMal | ML graph | 97.55 | 77.45 | 86.34 |
  | SocketAI re-implementation (GPT-4.1-mini) | LLM | 98.21 | 44.41 | 61.16 |
  | Packj_static | static | 50.41 | 98.69 | 66.73 |
  | OSSGadget | static | 50.41 | 91.56 | 65.02 |

  - IntelGuard: 108 FP, i.e. about 1.5% FPR [calc]. GuardDog: about 179 FP, i.e. about 2.5% FPR [calc].
  - Packj_static produced 6,234 FP.
  - Runtime per package: GuardDog 2.55 s, SocketAI 146 s (57× slower). — [arXiv 2603.27549](https://arxiv.org/html/2603.27549)
- Other findings:
  - 80.3% of malware uses no evasion.
  - 72.2% abuse install hooks.
  - 21.2% contain no malicious JavaScript.
  - ML decays: SAP_DT went from 87.2% (2021) to 39.5% (2023).
  - The union of IntelGuard and MalPacDetector_SVM gave F1 97.0. "False-positive introduction matters more than paradigm diversity."
  - IntelGuard's own paper claims 99.80% precision on npm; this independent run measured 98.24%.
  - No LLM variance, backbone or cost figures. — [arXiv 2603.27549](https://arxiv.org/html/2603.27549); IntelGuard self-report [arXiv 2601.16458](https://arxiv.org/html/2601.16458) (CLAIMED via snippet)

**SocketAI original** (Zahan, Burckhardt, Lysenko, Aboukhadijeh, Williams; arXiv 2403.12196). Vendor co-authored.
- Data: 5,115 npm packages, 2,180 malicious.
- GPT-4: precision 99%, F1 97%. GPT-3: precision 91%, F1 94%.
- Against 39 CodeQL rules: +16% precision, +9% F1.
- A static pre-screener cut LLM-analysed files by 77.9% and cost by 60.9% (GPT-3) / 76.1% (GPT-4). — [arXiv 2403.12196](https://arxiv.org/abs/2403.12196)
- Contrast: the independent re-implementation above got 44% recall, which shows that LLM detector results hinge on the implementation and model. — [arXiv 2603.27549](https://arxiv.org/html/2603.27549)

**Mind the Gap** (arXiv 2602.16304). LLMs on PyPI.
- Data: 4,070 packages, 370 malicious / 3,700 benign, from different sources (a malicious-indicator dataset vs MalGuard benign).
- The detection task actually sampled **10 malicious + 93 benign**.
- Mean F1 across 13 models: 0.40–0.99; best-configuration mean 0.91.
- 51% of configurations had precision <0.5.
- Indicator-level identification: weighted F1 0.48, recall 0.41.
- Most-hallucinated indicator: install-time execution, with 12,109 false positives.
- Verdict: use LLMs for triage, not explanation. — [arXiv 2602.16304](https://arxiv.org/html/2602.16304)

**Bad Snakes / benchmark of Python malware detectors** (Vu, Newman, Meyers; arXiv 2209.13288, ICSE 2023)
- PyPI's malware checks, Bandit4Mal and OSSGadget had FPR of 15–97%. Raising thresholds "renders the true positive rate useless".
- Repository admins consider "a false positive rate of even 0.01%" unacceptably high. — [arXiv 2209.13288](https://arxiv.org/abs/2209.13288)
- Chainguard's write-up says about 15% of 986 random packages triggered an alert. At about 20,000 releases a week with about 20 malicious among them, that means more than 4,000 false positives a week. CLAIMED, from a snippet. — [Chainguard](https://www.chainguard.dev/unchained/taming-bad-python-packages-assessing-python-malware-detectors-with-a-benchmark-dataset)

**One Detector Fits All** (Montaruli, Compagna, Ponta, Balzarotti; arXiv 2512.04338). XGBoost on static features, no LLM.
- Live PyPI run: 37 days (2025-03-31 to 05-06), 91,949 releases, tuned at 0.1% FPR.
- 92 true positives (2.48 a day) and 81 false positives (2.18 a day). Precision 53.18%, recall 42.59%.
- [calc] Implied FPR about 0.09%; base rate about 0.23%.
- Adversarial training raised recall at 1% FPR on an adversarial test set from 24.3% to 86.8%.
- The paper attributes to Vu et al. that PyPI's malware-scanning pilot was "discontinued two years later due to the overwhelming number of false positives". — [arXiv 2512.04338](https://arxiv.org/html/2512.04338)

**Amalfi** (Sejfia & Schäfer, ICSE 2022). Classifiers on new npm releases: 96,287 versions in one week, 95 previously unknown malware, false positives "a manageable number" (no figure in the abstract). — [arXiv 2202.13953](https://arxiv.org/abs/2202.13953)

**Cross-registry transfer** is near chance. A model trained on npm and tested on PyPI scored ROC-AUC 0.498 (Sci. Rep. 2026). CLAIMED, from a snippet. — [Nature Sci Rep](https://www.nature.com/articles/s41598-026-71750-5)

### Inferences
- The package field has converged on a three-step design:
  1. Deterministic preprocessing and rules, cheap with high recall on non-evasive malware.
  2. An LLM or ML confirmer to cut false positives.
  3. Human confirmation before a takedown.
- LLM-only is neither the cheapest nor clearly the most accurate. Its marginal value is on the hard tail and in explanations, and the explanations themselves are unreliable (Mind the Gap).
- The analog warns that offline F1 hides the real problem: false-positive volume at registry scale. Skill scanners report F1 on 14–78%-malicious benchmarks, as package detectors did before live deployments exposed 15–97% FPR.
- The SocketAI paper vs re-implementation gap (F1 0.97 vs recall 0.44) is the package-world version of the skill-vetter FPR spread (6% vs 51%). Published LLM-detector numbers do not travel with the method name.

### Gaps
- No independent npm/PyPI study reports LLM run-to-run variance or per-package dollar cost.
- I did not read the Bad Snakes full text for per-day alert counts; the 4,000/week figure is from Chainguard (CLAIMED).
- No measured result was found for Socket's production AI scanner (precision or alerts per day); only the vendor-co-authored paper exists.

---

## Q5. Base rates in the wild, and what FPR a blocking verdict needs

### Takeaway
New registry-scale scans agree with the prior report: confirmed malicious is about 0.1–1% of a registry snapshot.
- 0.097% of 134,934 skills across three hubs.
- 0.95% of 66,157 ClawHub skills, a campaign-heavy snapshot.
- 0.23% of PyPI releases.

At these rates, a detector with 90% recall needs FPR ≤0.27% (prevalence 0.3%) or ≤0.9% (prevalence 1%) just for half of its alerts to be real. For 90% precision it needs ≤0.03% or ≤0.1%. No skill detector has demonstrated that on random fresh registry traffic.

### Cited Findings
- **Locate-and-Judge marketplace scan:**
  - Coverage: Lobehub 102,194, ClawHub 30,228, Skills.sh 2,512.
  - Flagged 359 (0.27%). Confirmed 131 malicious (0.097% of the corpus [calc]), plus 80 offensive or dual-use, 27 false alarms and 121 disputed.
  - Flag precision 0.833 on decided cases, 0.89 counting dual-use. Wild recall is unknown.
  - By hub: Skills.sh had 0 flags; ClawHub had 101 flags and 48 confirmed. — [arXiv 2606.23416](https://arxiv.org/html/2606.23416)
- **SCS, ClawHub snapshot of 2026-04-20:** 66,157 skills, 2,473 flagged (3.7%), 627 confirmed malicious (0.95%) after dynamic plus manual review.
  - [calc] Flag precision about 25%.
  - Concentration: hightower6eu 56.5%, sakaen736jih 31.6%. — [arXiv 2610.33489](https://arxiv.org/html/2610.33489)
- **PyPI live:** base rate about 0.23% of releases [calc]; 53% precision at about 0.09% FPR. — [arXiv 2512.04338](https://arxiv.org/html/2512.04338)
- **Tolerance:** PyPI admins call 0.01% FPR unacceptably high, and PyPI's 2020 pilot was stopped over false positives. — [arXiv 2209.13288](https://arxiv.org/abs/2209.13288); [arXiv 2512.04338](https://arxiv.org/html/2512.04338)
- **Authors' own framing:** SkillScreen says that at 99% recall and about 21% FPR, precision is 34% at 10% prevalence and 4.5% at 1%, so the tool is "triage rather than an alarm". — [arXiv 2610.17727](https://arxiv.org/html/2610.17727v4)
- **Precision at assumed prevalence** [calc], using P = Rπ / (Rπ + FPR(1−π)) on each study's own reported R and FPR:

  | Detector (source, n) | R | FPR | P@0.3% | P@1% | P@10% |
  |---|---|---|---|---|---|
  | GPT-5.5 zero-shot, MSD (SkillScreen; 447 benign) | 0.721 | 0.7% | 24% | 51% | 92% |
  | same, unseen sources (SD; 545 benign) | 0.428 | 0.9% | 13% | 32% | 84% |
  | SkillSieve full cascade (335 benign) | 0.945 | 1.5% | 16% | 39% | 88% |
  | IntelGuard npm (7,288 benign) | 0.938 | 1.5% | 16% | 39% | 88% |
  | GuardDog npm (7,288 benign) | 0.899 | ~2.5% | 10% | 27% | 80% |
  | SkillScreen MSD default | 0.956 | 3.3% | 8% | 23% | 76% |
  | SKILLLITE Gemma4 E4B, MASB (299 benign) | 0.737 | 4.8% | 4% | 13% | 63% |
  | skill-vetter + Qwen3.6 (Demystifying; 591 benign) | 0.930 | 6.3% | 4% | 13% | 62% |
  | Devil full pipeline (60 benign) | 0.85 | 8.3% | 3% | 9% | 53% |
  | Cisco + Qwen3.6 (Demystifying) | 0.951 | 17.8% | 1.6% | 5% | 37% |
  | SkillScreen, unseen sources | 0.973 | 36% | 0.8% | 3% | 23% |
  | XGBoost PyPI live (91,608 benign) | 0.426 | 0.09% | 59% (measured 53% at 0.23%) | 83% | 98% |

  — sources as cited in Q1–Q4.
- **Required FPR** [calc] for recall 0.9:
  - Precision 50%: FPR ≤0.27% at π = 0.3%; ≤0.91% at π = 1%.
  - Precision 90%: FPR ≤0.03% at π = 0.3%; ≤0.10% at π = 1%.
- **Small benign samples make low FPRs uncertain** [calc]:
  - Devil 5/60 → 95% CI 3.6–18.1%.
  - SkillSieve about 5/335 → 0.6–3.4%.
  - GPT-5.5 MSD about 3/447 → 0.2–2.0%.

### Inferences
- The only live operating points with known precision are an ML detector tuned to 0.1% FPR (PyPI, 53%) and a locator+LLM with human review of 359 flags (83%). Both use far lower flag rates than any benchmark operating point in Q1.
- For blocking without human review, the documented evidence supports nothing current. Every skill detector's measured FPR is at least an order of magnitude above the ≤0.03–0.1% needed for 90% precision.
- Realistic deployments are "flag → human or sandbox confirm", the same place the package ecosystem landed.
- Benchmarks at 14–78% malicious prevalence make every detector in the table look good. At 10% prevalence most exceed 60% precision; at 0.3% most fall below 20%.

### Gaps
- No study measures FPR on a random sample of fresh skill-registry uploads at a pre-registered threshold.
- Wild recall is unknown for every registry-scale scan, because misses are unobserved.
- No source states a registry's own blocking threshold or tolerated FPR for skills. The PyPI 0.01% figure is the only stated tolerance and comes from the package world.
