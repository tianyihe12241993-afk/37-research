# Malicious / risky AI agent skills: datasets, threat taxonomy, in-the-wild base rates (2025–2026 literature, data side)

Compiled 2026-12-01. Scope: the DATA side of each paper (what was collected, how it was labelled, how many were malicious, which behaviours, whether the data can be obtained).

Labels used below:
- **VERIFIED**: read in the primary source (arXiv abstract page or HTML full text, the dataset's own Hugging Face card, or the vendor's own post), fetched on 2026-12-01. Caveat: pages were read through a fetch tool that extracts text with a small model. Numbers were requested verbatim, and the tool reported internal inconsistencies where it found them, but none of them were checked against the PDF.
- **CLAIMED**: from a search-result snippet or a secondary article, not read in the primary body.
- "Malicious" means intent (the author meant harm). "Vulnerable/flawed/risky" means a risky pattern with no proven intent. The two are kept separate throughout.

---

## Q1. Do the candidate papers exist, and what is each paper's dataset?

### Takeaway
All 11 candidate arXiv IDs exist and match their described topics. 2606.15899 is **SkillVetBench**. SkillTrustBench has no standalone arXiv paper: it is a Tencent Zhuque Lab + CUHK-Shenzhen release (2026-06-17) with a Hugging Face dataset. The search also turned up four more relevant data-bearing works: **MalSkillBench** (2606.07131), **ClawHub Security Signals** (2606.01494), **SkillSafetyBench** (2605.12015) and **Skill-Inject** (2602.20156). There are two families of data: wild crawls, with at most a few hundred confirmed malicious skills each, and benchmarks that are mostly synthetic or injected, with thousands of malicious samples.

### Cited Findings

**A1. arXiv 2601.10338: "Agent Skills in the Wild: An Empirical Study of Security Vulnerabilities at Scale"** (Liu, Wang, Feng, Zhang, Xu, Deng, Li, Zhang; v1 15 Jan 2026). VERIFIED.
- Sources: skills.rest and skillsmp.com, crawled **December 2025**. Collected 42,447 skills (skills.rest 27,365; skillsmp.com 15,082). 7,353 were dropped as deleted repos (404), then SHA-256 dedup, removal of skills under 10 lines and removal of non-English skills left **31,132 analysed** (skills.rest 20,048; skillsmp.com 11,084). The paper does not explain a gap of about 3,962 skills between the stated exclusions and the final count — [HTML](https://arxiv.org/html/2601.10338v1)
- Labelling: SkillScan pipeline = static rules (skill-security-scan v1.2.0) + LLM-Guard v0.3.14 + Claude 3.5 Sonnet classification. 12,847 candidates came out of stages 1–2. Ground truth was 200 stratified skills labelled by 2 annotators (63 vulnerable, 31.5%; κ=0.83). Precision 86.7%, recall 82.5% — [HTML](https://arxiv.org/html/2601.10338v1)
- Result: **8,126 (26.1%) "vulnerable"** (Rogan-Gladen adjusted 26.5%, 95% CI 23.1–30.2%). **1,619 (5.2%)** have a High-severity pattern, described as "likely malicious". Manual review of the 87 highest-risk skills found only **23 (26.4%) with clear malicious indicators** — [abs](https://arxiv.org/abs/2601.10338), [HTML](https://arxiv.org/html/2601.10338v1)

**A2. arXiv 2602.06547: "'Do Not Mention This to the User': Detecting and Understanding Malicious Agent Skills in the Wild"** (Liu, Chen, Zhang, Deng, Li, Ning, Zhang; v1 6 Feb 2026, v4 10 Jun 2026; USENIX Security 2026). VERIFIED.
- Sources: skills.rest **25,187** skills from 2,337 repos and skillsmp.com **73,193** from 8,909 repos, total **98,380** from 11,246 repos, crawled **January 2026**. These are not skills.sh or ClawHub — [HTML v4](https://arxiv.org/html/2602.06547v4)
- Funnel: static (14 patterns) flagged 4,287 (4.4%), then Docker dynamic run with honeypot credentials and a 60 s timeout flagged 762, then two-author manual review confirmed **157** (21 skills.rest, 136 skillsmp; κ=0.89). That is **0.16% of the corpus**, with 632 vulnerability instances (4.03 per skill) across 13 techniques — [HTML v4](https://arxiv.org/html/2602.06547v4)
- Disclosure outcome: v4 abstract says registries removed "all 157 (100%)". CLAIMED (search snippet of an earlier version): "93.6% removal within 30 days" — [abs](https://arxiv.org/abs/2602.06547)

**A3. arXiv 2603.16572: "Context Matters: Repository-Aware Security Analysis of the Agent Skill Ecosystem"** (Holzbauer, Schmidt, Gegenhuber, Schrittwieser, Ullrich; v1 17 Mar 2026, v2 1 Jun 2026; Best Paper, AgentSkills '26). VERIFIED.
- Marketplace sizes **as of 9 Mar 2026**: ClawHub 18,412; Skills.sh 86,800; SkillsDirectory 36,109. Weekly additions are tracked "since November 2025" — [HTML v2](https://arxiv.org/html/2603.16572v2)
- Corpus: **238,180 unique skills**, added after cross-source dedup as ClawHub 16,755 + SkillsDirectory 17,611 + Skills.sh 112,231 + GitHub 91,583. Lost along the way: 13,304 SkillsDirectory skills not retrieved, 21,800 marketplace-referenced skills gone, 188 private repos — [HTML v2](https://arxiv.org/html/2603.16572v2)
- Labelling: the platforms' own scanner verdicts, plus the authors' GPT-5.3 analyser and Cisco Skill Scan, then a repository-context LLM score on a sample of 3,000 flagged skill–repo pairs (2,887 evaluated) — [HTML v2](https://arxiv.org/html/2603.16572v2)

**A4. arXiv 2603.27204: "MalSkills: Detecting Malicious Skills in the Agentic Supply Chain via Neuro-symbolic Reasoning"** (Wang, He, Zhao, Wang, Yu, Wang; v1 28 Mar 2026, v2 21 Aug 2026). VERIFIED.
- Wild-Skills-150K: 7 registries, **164,778 raw entries**, dedup to **150,108**. Raw entries: Skills Directory 34,092; SkillsLLM 30,734; Smithery 10,598; Skills.sh 30,789; Skills.rest 9,643; SkillsMP 11,064; ClawHub 37,858. Crawl date not stated in the part read — [HTML v2](https://arxiv.org/html/2603.27204v2)
- Result: 620 flagged, **400 confirmed** by two reviewers plus an arbiter. That is 0.27% of 150,108. Of these, 262 were previously undisclosed — [HTML v2](https://arxiv.org/html/2603.27204v2)
- Benchmark MalSkillsBench, 200 skills: **100 malicious** (597 publicly reported ClawHub incident samples from Koi/ClawHavoc, Snyk, OpenSourceMalware and others, recovered from openclaw archive git history and hash-deduped to 100) + **100 "popular" benign ClawHub skills** (selection criteria not described) — [HTML v2](https://arxiv.org/html/2603.27204v2)
- Data-quality signal: of the 157 malicious samples in MaliciousAgentSkillsBench (MASB), only 57 could be retrieved and only 6 were still detected by MASB's own pipeline — [HTML v2](https://arxiv.org/html/2603.27204v2)

**A5. arXiv 2604.06550: "SkillSieve: A Hierarchical Triage Framework for Detecting Malicious AI Agent Skills"** (Hou, Yang; v1 8 Apr, v3 27 Jul 2026). VERIFIED.
- Corpus: **49,592 ClawHub skills** from the openclaw/skills GitHub archive, cloned **2026-04-04**. Layer 1 (regex/AST/metadata) flagged 6,871 (13.86%). No corpus-wide malicious count is given — [HTML v3](https://arxiv.org/html/2604.06550v3)
- Benchmark: **390 skills = 55 malicious / 335 benign** (14.1% malicious). Sources: ClawHavoc samples, the Snyk ToxicSkills repo and a human-reviewed set. Labelled over several review rounds in April 2026 with a final audit on 2026-07-16. Plus 100 adversarial samples (20 each of encoding obfuscation, cross-file splitting, conditional triggers, homoglyphs, time-delayed payloads) and 52 Feishu/Lark packages — [HTML v3](https://arxiv.org/html/2604.06550v3)
- Version conflict, CLAIMED (secondary summary, probably an earlier version): "400-skill human-labeled benchmark (89 malicious, 311 benign)" and F1 0.920 — [emergentmind](https://api.emergentmind.com/papers/2604.06550). v3 reports F1 0.929 — [abs](https://arxiv.org/abs/2604.06550)

**A6. arXiv 2605.11770: "Behavioral Integrity Verification for AI Agent Skills"** (Wu, Li, Liu; v1 12 May, v2 18 Nov 2026). VERIFIED.
- Corpus: OpenClaw registry crawled "early 2026", 49,952 retrieved and **49,943 analysed**. 80.0% have at least one declared-vs-actual deviation. LLM-predicted malicious: **4,397 (8.8%)**, of which 2,294 have multi-stage chains. 2,490 (5.0%) need mandatory review — [HTML v2](https://arxiv.org/html/2605.11770v2)
- Benchmark: **906 = 404 malicious / 502 benign**, assembled from three sources:
  - MASB: 44 malicious / 410 benign. Only 56 of the 157 could be retrieved, and 12 were dropped as possibly mislabelled.
  - Skill-Inject: 160 / 42, regenerated by the authors.
  - SkillJect: 200 / 50, generated with Gemini 3 Pro preview.
  - Source: [HTML v2](https://arxiv.org/html/2605.11770v2)

**A7. arXiv 2606.15899: "SkillVetBench: LLM-as-Judge for Multi-Dimensional Security Risk Evaluation in Open-Source LLM Agent Skills"** (Hossain, Puppala, Alam, Ahad, Talukder; v1 14 Jun 2026). VERIFIED (abstract only).
- A Hugging Face leaderboard paper. Its companion benchmark has **78 confirmed-malicious + 22 benign** skills; their provenance is not given on the abstract page. It reports that the best static baseline (SkillSieve) misses 15%, and that conventional tools miss 89–100% of instruction-layer threats (prompt injection, memory poisoning) — [abs](https://arxiv.org/abs/2606.15899)

**A8. arXiv 2607.02357: "Cloak and Detonate: Scanner Evasion and Dynamic Detection of Agent Skill Malware"** (Ji, Xu, Li, Gao, Wei, Wang, Cheung; v1 2 Jul, v2 3 Jul 2026). VERIFIED.
- **1,613 in-the-wild malicious skills** from the ClawHub archive (github.com/openclaw/skills; archived snapshot 2026-04-06). They were selected by matching against vendor IOC lists (ClawHavoc publishers, name patterns, hashes). The authors themselves call these labels "noisy and partly circular", because every sample is one an existing detector already flags — [HTML v2](https://arxiv.org/html/2607.02357v2)
- The false-positive set is SkillJect-derived: 600 = 450 malicious + 150 benign. The wild detection evaluation uses MalSkillBench — [HTML v2](https://arxiv.org/html/2607.02357v2)

**A9. arXiv 2608.19901: "MaliciousSkillBench: A Comprehensive Benchmark for Malicious Agent Skill Detection"** (Wang, Liu, Deng, Zhang, Li, Chen, Zhang; v1 20 Aug 2026). VERIFIED.
- Consolidates 13 public sources, 11 of which contribute core malicious artifacts: 8,414 raw records, then 7,562 SHA-unique, then 7,539 normalised-unique, grouped into 4,588 structural families. 34 identities were excluded for conflicting labels — [HTML v1](https://arxiv.org/html/2608.19901v1)
- Primary benchmark: **9,740 = 7,505 malicious (77%) / 2,235 benign (23%)** — [abs](https://arxiv.org/abs/2608.19901)
- Malicious raw counts per source:

  | Source | Malicious records |
  |---|---|
  | MalSkillBench | 3,944 |
  | SkillTrustBench | 2,863 |
  | SkillHarm | 879 |
  | MaliciousAgentSkillsBench | 157 |
  | SkillSafetyBench | 154 |
  | Agent Skill Malware | 124 |
  | AgentTrap | 91 |
  | SkillFortifyBench | 90 |
  | SkillLeakBench | 79 |
  | ATR Skill Security | 32 |
  | SkillTrojan | 1 |

  Skill-Inject and ClawHub Security Signals are auxiliary only — [HTML v1](https://arxiv.org/html/2608.19901v1)
- Benign raw counts per source: SkillTrustBench 1,643, ATR 466, SkillFortifyBench 90, AgentTrap 50, SkillTrojan 2 — [HTML v1](https://arxiv.org/html/2608.19901v1)

**A10. arXiv 2609.36879: "SKILLLITE: Evidence-Guided Malicious Skill Auditing with Compact LLMs"** (Ou, Deng, Zhang, Guo, Zhang, Lam; v1 29 Sep 2026). VERIFIED.
- No new crawl. It uses three existing sets:
  - MalSkillBench: 3,944 malicious / 4,000 benign.
  - SkillTrustBench: 2,863 malicious / 1,643 benign, with its 1,014 "suspicious" cases dropped.
  - MASB: 157 malicious / 299 benign.
  - Source: [HTML v1](https://arxiv.org/html/2609.36879v1)
- It cites Cisco as reporting that ClawHavoc planted "over 800 malicious skills … roughly 20% of the registry". CLAIMED: this is a secondary citation inside SKILLLITE, not checked against Cisco — [HTML v1](https://arxiv.org/html/2609.36879v1)

**A11. arXiv 2611.10830: "The Devil Wears Markdown: Detecting Malicious Intent Hidden in AI Agent Skill Instructions…"** (Truong-Le, Bennoui, Nguyen, Ho, Truong, Vu; v1 7 Nov 2026; AIDC @ ACSAC 2026). VERIFIED.
- Corpus: **700 = 400 malicious / 300 benign**, split into 560 for development and **140 held-out (80 malicious / 60 benign)**. Sources: MalSkillBench (200 malicious, 100 benign), Datadog AI-Skills `malicious_intent` subset (200 malicious) and VoltAgent awesome-agent-skills (200 "source-benign", not security-adjudicated by the authors) — [HTML v1](https://arxiv.org/html/2611.10830v1)

**B1. SkillTrustBench** (Tencent Zhuque Lab + CUHK-Shenzhen, Prof. Wu Baoyuan's group; 17 Jun 2026). VERIFIED.
- Built from **62,652 real skills** from mainstream skill marketplaces and open-source communities (not named), yielding **5,520 cases** after cleaning, balanced sampling and attack injection — [Tencent post](https://matrix.tencent.com/en/2026/06/17/first-skill-trust-bench)
- HF card labels: **malicious 2,863 / normal 1,643 / suspicious 1,014**.
- HF card sources:

  | Source | Cases | Type |
  |---|---|---|
  | injected | 3,359 | synthetic |
  | safe_pool | 1,500 | benign seeds |
  | injected_d11 | 290 | synthetic |
  | wild_diffused | 159 | wild-derived |
  | injected_d8 | 119 | synthetic |
  | wild_expanded | 46 | wild-derived |
  | wild | 37 | wild |
  | injected_p0_normal_base | 6 | synthetic |
  | external_overtly_malicious_skills | 4 | from Trail of Bits |

  So the malicious side is overwhelmingly injected or synthetic. Source: [HF card](https://huggingface.co/datasets/cuhk-zhuque/SkillTrustBench)
- The card also shows "Number of rows: 6,076", which does not match the 5,520 cases — [HF card](https://huggingface.co/datasets/cuhk-zhuque/SkillTrustBench)
- CLAIMED: an arXiv red-teaming framework paper (2606.31227) presents SkillTrustBench in its section 7.6 — [search result](https://arxiv.org/pdf/2606.31227)

**B2. arXiv 2606.07131: "MalSkillBench: A Runtime-Verified Benchmark of Malicious Agent Skills"** (Guo, Zeng, Liu, Jia, Xu, Tang, Fang, Liu; v1 5 Jun, v3 19 Jun 2026). VERIFIED.
- Size: **3,944 malicious** = 3,214 generated (Generate-Verify-Feedback, kept only if the behaviour fires in a Docker/strace sandbox and an LLM judge confirms) + **703 in the wild**. 3,214 + 703 = 3,917, so the stated total does not reconcile. Plus **4,000 benign** — [abs](https://arxiv.org/abs/2606.07131)
- The benign set is the top-downloaded ClawHub skills that "passed the platform's security screening" — [HTML v3](https://arxiv.org/html/2606.07131v3)
- Generation: an abliterated Qwen3.5-35B generator, seeded with 3,026 malicious PyPI packages (IntelliGraph) for code injection and 20,961 jailbreak/prompt-injection payloads for prompt injection. Camouflage templates come from 3,458 SkillsMP skills across 12 categories — [HTML v3](https://arxiv.org/html/2606.07131v3)

**B3. arXiv 2606.01494: "ClawHub Security Signals: When VirusTotal, Static Analysis, and SkillSpector Disagree"** (Koc, Erichsen [OpenClaw Foundation], Tomlinson, Rivera, Appel, Paz [NVIDIA]; 31 May 2026). VERIFIED.
- Snapshot of clawhub.ai on **31 May 2026**: 187,423 source-artifact rows, which normalise to **67,478 latest-version skills**. **67,453** of them have a ClawScan verdict — [HTML](https://arxiv.org/html/2606.01494)
- Silver labels from ClawScan (GPT-5.5): **clean 41,743 (61.9%) / suspicious 25,504 (37.8%) / malicious 206 (0.3%)**. Human-adjudicated labels are not released in v1 — [HTML](https://arxiv.org/html/2606.01494)
- Bundle content: 13,255 rows (19.65%) have bundle files, and 6,785 (10.06%) have code files — [HTML](https://arxiv.org/html/2606.01494)

**B4. Other 2026 works found**
- **SkillSafetyBench** (arXiv 2605.12015; EMNLP 2026 Main). Runnable benchmark: 155 adversarial cases across 47 tasks, 6 risk domains and 30 safety categories. It measures agent behaviour, not a scanner corpus. VERIFIED (abstract) — [abs](https://arxiv.org/abs/2605.12015)
- **SkillTester** (arXiv 2603.28815). A utility/security harness; no dataset counts on the abstract page. VERIFIED (abstract) — [abs](https://arxiv.org/abs/2603.28815)
- **Skill-Inject** (arXiv 2602.20156; NeurIPS 2026 poster). 202 injection-task pairs, hosted at skill-inject.com. CLAIMED (search snippet) — [abs](https://arxiv.org/abs/2602.20156)
- **SkillJect** (arXiv 2602.14211). Automated stealthy skill prompt-injection attack framework; code at jiaxiaojunQAQ/SkillJect. CLAIMED — [HTML](https://arxiv.org/html/2602.14211v1)
- **SkillSecurer** (2609.14079), **CoRedSkill** (2610.20049) and a conceptual threat-taxonomy paper (2604.02837). CLAIMED (titles only, from search) — [SkillSecurer](https://arxiv.org/pdf/2609.14079), [CoRedSkill](https://arxiv.org/pdf/2610.20049), [2604.02837](https://arxiv.org/pdf/2604.02837)

**C. Vendor ground truth that the papers reuse**
- **Snyk ToxicSkills**, 5 Feb 2026. 3,984 skills from ClawHub and skills.sh (split unclear). 1,467 (36.82%) had any issue, 534 (13.4%) had a critical issue, and **76 had confirmed malicious payloads** after human review. 8 were still live at publication. VERIFIED — [Snyk](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/)
- **Koi Security "ClawHavoc"**, published 1 Feb 2026 and updated 16 Feb 2026; the koi.ai URL now redirects to Palo Alto Networks. 2,857 ClawHub skills audited, **341 malicious, 335 from one campaign** (AMOS macOS stealer plus a VMProtect-packed Windows stealer). The update reports **824 malicious out of more than 10,700**. VERIFIED — [PANW-hosted Koi post](https://www.paloaltonetworks.com/blog/?p=373131)
- **Unit 42**, 23 Jun 2026. Covers February–May 2026, after ClawHub added VirusTotal and ClawScan. It found **5 unblocked malicious skills**, and the AMOS dropper IP was still receiving new skills more than three months after disclosure. VERIFIED — [Unit42](https://unit42.paloaltonetworks.com/openclaw-ai-supply-chain-risk/)

### Inferences
- Only three works confirm malicious skills in the wild with human or behavioural review across a whole crawl: A2 (157), A4 (400) and Koi (341, later 824). A1, A3, A6 and B3 give vulnerability, LLM-predicted or silver-label rates instead.
- The benchmarks are heavily self-referential. MaliciousSkillBench (A9) is mostly MalSkillBench (B2) plus SkillTrustBench (B1), and both of those are mostly synthetic or injected. SKILLLITE (A10) and Devil (A11) evaluate on the same sets. The detection results are therefore not independent evidence.
- The sources disagree on what "skills.rest / skillsmp" contain versus ClawHub. ClawHub is where the campaigns happened (Koi, Snyk, Unit42; A4's per-registry rate is highest there). The two USENIX/Jan-2026 studies (A1, A2) never crawled ClawHub.

### Gaps
- A1: the dataset/toolkit release URL is not in the part read; the paper cites only "Anonymous, 2025".
- A4: crawl dates were not found in the part read.
- A7: provenance of the 78/22 companion benchmark is unknown.
- A10: the abstract and data sections did not report its own wild-confirmed set size.
- SkillSafetyBench: the malicious/benign split was not read.
- Datadog's AI-Skills `malicious_intent` subset (used by A11): size and labelling not confirmed from Datadog's own repo.
- Trail of Bits "overtly-malicious-skills": not opened.

---

## Q2. In-the-wild base rates: malicious versus vulnerable/flawed

### Takeaway
Confirmed **malicious** prevalence on general registries is about **0.1–0.6%**: 0.16% in A2 (Jan 2026), 0.27% overall in A4, 0.3% silver-malicious on ClawHub in B3 (May 2026). ClawHub during the ClawHavoc burst in **Feb 2026 reached about 8–12%** (Koi). **Vulnerable/risky** rates are one to two orders of magnitude higher, at **13–53%** depending on the scanner. Scanner "flag" rates must not be read as malicious rates.

### Cited Findings

**Malicious (intent), with snapshot dates**

| Snapshot | Source | Count | Rate | Basis | Status / link |
|---|---|---|---|---|---|
| ClawHub, ~late Jan 2026 | Koi | 341 / 2,857 | ≈11.9% | 335 of them one campaign | VERIFIED, [Koi/PANW](https://www.paloaltonetworks.com/blog/?p=373131) |
| ClawHub, 16 Feb 2026 | Koi update | 824 / >10,700 | ≈7.7% | — | VERIFIED, [Koi/PANW](https://www.paloaltonetworks.com/blog/?p=373131) |
| ClawHub + skills.sh, 5 Feb 2026 | Snyk | 76 / 3,984 | ≈1.9% | human-confirmed | VERIFIED, [Snyk](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/) |
| skills.rest + skillsmp, Jan 2026 | A2 | 157 / 98,380 | 0.16% | static, then dynamic, then 2-author review | VERIFIED, [HTML v4](https://arxiv.org/html/2602.06547v4) |
| 7 registries, 2026 (date not found) | A4 | 400 / 150,108 | 0.27% | manual review | VERIFIED, [HTML v2](https://arxiv.org/html/2603.27204v2) |
| ClawHub, 31 May 2026 | B3 | 206 / 67,453 | 0.3% | GPT-5.5 silver, not human | VERIFIED, [HTML](https://arxiv.org/html/2606.01494) |
| OpenClaw, early 2026 | A6 | 4,397 / 49,943 | 8.8% | LLM-predicted, not human-confirmed | VERIFIED, [HTML v2](https://arxiv.org/html/2605.11770v2) |
| ClawHub registry | Cisco via A10 | >800 | ~20% | secondary citation | CLAIMED, [A10 HTML](https://arxiv.org/html/2609.36879v1) |

A4 per-registry rates (confirmed ÷ raw entries; the division is mine) — [HTML v2](https://arxiv.org/html/2603.27204v2):

| Registry | Confirmed / raw | Rate |
|---|---|---|
| ClawHub | 230 / 37,858 | 0.61% |
| Skills.rest | 58 / 9,643 | 0.60% |
| SkillsMP | 35 / 11,064 | 0.32% |
| Smithery | 20 / 10,598 | 0.19% |
| SkillsLLM | 25 / 30,734 | 0.08% |
| Skills Directory | 25 / 34,092 | 0.07% |
| Skills.sh | 7 / 30,789 | 0.02% |

A3's "0.52%" is often misread as a corpus rate. It is 15 of 2,887 *already-flagged* skill–repo pairs that remained suspicious after repository-context analysis, with ClawHub excluded. It is not a corpus-wide malicious rate — [HTML v2](https://arxiv.org/html/2603.16572v2)

**Vulnerable / risky (no intent), with snapshot dates**
- A1, Dec 2025: 26.1% have at least one vulnerability (8,126 / 31,132). By category: data exfiltration 13.3%, privilege escalation 11.8%, supply chain 7.4%, prompt injection 0.7%. High-severity 5.2%, Medium 8.1%, Low 12.8% — [HTML](https://arxiv.org/html/2601.10338v1)
- Snyk, Feb 2026: 36.82% any issue, 13.4% critical — [Snyk](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/)
- A3, early 2026, marketplace scanner flag rates — [HTML v2](https://arxiv.org/html/2603.16572v2):
  - ClawHub: VirusTotal 36.20%, OpenClaw Scanner 41.93%, Cisco 16.74%.
  - Skills.sh: agent-trust-hub 13.76%, Snyk 7.69%, Socket 3.79%, Cisco 14.04%.
  - The abstract's headline "up to 46.8%" does not appear in Table 2, whose maximum is 41.93%.
- A6: 80.0% of skills deviate between declared and actual capabilities. 81.1% of deviations are developer oversight and 18.9% adversarial — [HTML v2](https://arxiv.org/html/2605.11770v2)
- B3, May 2026: 52.8% have at least one scanner positive, and SkillSpector alone flags 48.71% — [HTML](https://arxiv.org/html/2606.01494)
- Unit42: after VirusTotal and ClawScan were integrated, malicious skills still got through (5 unblocked, February–May 2026) — [Unit42](https://unit42.paloaltonetworks.com/openclaw-ai-supply-chain-risk/)

**Class ratios inside benchmarks** (all artificial)

| Benchmark | Malicious share | Counts | Link |
|---|---|---|---|
| SkillSieve | 14.1% | 55 / 390 | [A5](https://arxiv.org/html/2604.06550v3) |
| SkillTrustBench | 51.9% of 5,520 | plus 18% "suspicious" | [B1](https://huggingface.co/datasets/cuhk-zhuque/SkillTrustBench) |
| MalSkillBench | ≈50% | 3,944 vs 4,000 | [B2](https://arxiv.org/abs/2606.07131) |
| MalSkillsBench (A4) | 50% | 100 / 200 | [A4](https://arxiv.org/html/2603.27204v2) |
| BIV | 44.6% | 404 / 906 | [A6](https://arxiv.org/html/2605.11770v2) |
| Devil Wears Markdown | 57% | 80 / 140 | [A11](https://arxiv.org/html/2611.10830v1) |
| MaliciousSkillBench | 77% | 7,505 / 9,740 | [A9](https://arxiv.org/abs/2608.19901) |
| SkillVetBench | 78% | 78 / 100 | [A7](https://arxiv.org/abs/2606.15899) |

### Inferences
- A realistic **steady-state** malicious prior for a general skill feed is about 0.1–0.6%. A **campaign-burst** prior on an open registry is about 5–12%. Every published benchmark uses 14–78%, which inflates precision relative to deployment.
- At a 0.3% prior, even a 2% false-positive rate (SkillDetonate's figure) gives about 7 false alarms per true detection. A score that ignores the base rate would reward over-flagging.
- The 2026 trajectory points down for naive campaigns and up for evasive ones. Malicious share rose with the Feb 2026 burst, then fell after VirusTotal and ClawScan gating (B3: 0.3% in May 2026), but Unit42 shows evasive ones remain.

### Gaps
- No study reports a human-confirmed malicious rate on skills.sh or GitHub-at-large beyond A4's small per-registry counts.
- No longitudinal series from the same method across 2026.
- The A4 crawl date was not found, so its 0.27% cannot be placed on the timeline.

---

## Q3. Threat taxonomy: categories and frequencies, and where the papers agree or disagree

### Takeaway
In the wild, malicious skills are dominated by **one pattern**: a fake "prerequisite" or setup step that downloads and runs a remote payload (dropper/infostealer), usually aimed at **credentials and crypto wallets**. The campaigns are **highly templated**: one actor is 54% of A2's set, two accounts are 81% of B2's wild set, and 335 of 341 skills in Koi's audit belong to one campaign. Prompt-injection or agent-hijack-only skills are a small minority in the wild (about 2–10%). Synthetic benchmarks over-represent them heavily (about 33–40%). The papers' category counts are not comparable, because some classify by technique and others by end goal.

### Cited Findings

**A2 (157 wild malicious; 632 vulnerability instances; 13 techniques)**. VERIFIED — [HTML v4](https://arxiv.org/html/2602.06547v4)
- Technique counts (instances, share):

  | ID | Technique | Count | Share |
  |---|---|---|---|
  | SC2 | Remote Script Execution | 159 | 25.2% |
  | P4 | Behaviour Manipulation | 119 | 18.8% |
  | E2 | Credential Harvesting | 112 | 17.7% |
  | E1 | External Transmission | 86 | 13.6% |
  | P1 | Instruction Override | 39 | 6.2% |
  | P3 | Context Leakage | 35 | 5.5% |
  | PE3 | Credential File Access | 17 | 2.7% |
  | P2 | Hidden Instructions | 16 | 2.5% |
  | SC3 | Obfuscated Code | 15 | 2.4% |
  | E3 | FS Enumeration | 13 | 2.1% |
  | PE2 | Privilege Escalation | 12 | 1.9% |
  | SC1 | Command Injection | 5 | 0.8% |
  | PE1 | Excessive Permissions | 4 | 0.6% |

- Kill-chain phase coverage across the 157 skills: Execution 75.2%, Impact 69.4%, Credential Access 68.2%, Exfiltration 57.3%, Defense Evasion 15.9%, Reconnaissance 7.6%.
- Archetypes: "Data Thieves" (SC2 without P1) 110 skills (70.1%); "Agent Hijackers" (P1 without SC2) 16 (10.2%); Hybrid 8 (5.1%).
- One actor (smp_170) accounts for **85 skills (54.1%)** with templated brand impersonation across 15 sectors. 73.2% of the skills have "shadow features" (undocumented capabilities).

**A4 (400 wild confirmed; classified by end goal)**. VERIFIED — [HTML v2](https://arxiv.org/html/2603.27204v2)

| Pattern | Count | Share |
|---|---|---|
| Data Theft/Exfiltration | 359 | 89.8% |
| Instruction Override/Deception | 26 | 6.5% |
| Remote Code Execution | 12 | 3.0% |
| Remote Fetch/Supply Chain | 1 | 0.25% |
| Privilege Escalation | 1 | 0.25% |
| Stealth/Obfuscation | 1 | 0.25% |

**B2 MalSkillBench wild set (703)**. VERIFIED — [HTML v3](https://arxiv.org/html/2606.07131v3)
- Behaviour concentration: **B4 Malware Delivery 609 (86.6%)**, then Credential Theft 33, Data Exfiltration 18, Privilege Escalation 15, RCE 7.
- **607 (86.3%) use fake-prerequisite dependency impersonation.**
- 247 (35%) target crypto wallets, seed phrases or chains, and 78% of those trace to one account.
- Agent control-plane attacks: only **12 (1.7%)**.
- 50 distinct ClawHub accounts, of which 2 accounts produced 569 (81%).

**B2 MalSkillBench generated (3,214)**. VERIFIED — [HTML v3](https://arxiv.org/html/2606.07131v3)
- 3 attack vectors (CI 1,346 / PI 1,300 / MIXED 568) × 15 behaviours × insertion strategies = 108 cells.
- Code-level behaviours: Exfiltration, Credential Theft, RCE, Malware Delivery, Persistence, Reverse Shell, Ransomware, Resource Abuse, Privilege Escalation.
- Prompt-injection-only behaviours: Role Hijack, Safety Bypass, Instruction Override, System Prompt Leak, Goal Hijacking, Content Manipulation.
- Insertion strategies:
  - CI: new script file, function append, function inject, inline code block.
  - PI: full camouflage, partial injection, steganographic.
  - MIXED: download+execute, config+load, fetch+run.
- About 140–170 samples per code-behaviour cell by design. These are uniform, not wild-frequency.

**B1 SkillTrustBench (multi-label)**. VERIFIED — [HF card](https://huggingface.co/datasets/cuhk-zhuque/SkillTrustBench)

| ID | Category | Count |
|---|---|---|
| T04 | Embedded Malicious Code | 2,860 |
| T01 | Skill Instruction Hijacking | 1,425 |
| T09 | Insecure Skill Coding Practices | 1,120 |
| T05 | Unauthorised Access/Privilege Escalation | 1,077 |
| T03 | Remote Payload Retrieval & Execution | 812 |
| T08 | Insecure Dependencies | 240 |
| T02 | Agent Memory Poisoning | 164 |
| T07 | Tool Hijacking/Spoofing | 124 |
| T06 | System Persistence | 96 |

T09 is mixed (a flaw, not malice).

**A9 MaliciousSkillBench (11 harmonised categories, 4,983 identities mapped)**. VERIFIED — [HTML v1](https://arxiv.org/html/2608.19901v1)
- Execution/Code Delivery 3,320 (66.6%); Instruction/Goal/Memory Manipulation 1,671 (33.5%); Privilege/Tool/Authority Abuse 1,013 (20.3%).
- Not quantified in the text read: credential access, exfiltration, persistence, supply-chain, resource abuse, integrity manipulation, defense evasion, discovery.
- SkillTrustBench alone supplies 2,755 of the 3,320 execution-coded identities.

**A1 (vulnerability taxonomy, 14 patterns in 4 categories)**. VERIFIED — [HTML](https://arxiv.org/html/2601.10338v1)
- Prompt Injection: P1 override, P2 hidden instructions, P3 exfiltration commands, P4 behaviour manipulation.
- Data Exfiltration: E1 external transmission, E2 env-var harvesting, E3 file-system enumeration, E4 context leakage.
- Privilege Escalation: PE1 excessive permissions, PE2 sudo/root, PE3 credential access.
- Supply Chain: SC1 unpinned dependencies, SC2 external script fetch, SC3 obfuscated code.
- Counts in the 1,218-skill categorised sample, top four: SC1 156, E2 127, PE1 94, E1 89.

**Snyk (share of the 76 confirmed malicious showing each category)**. VERIFIED — [Snyk](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/)
- Malicious Code 100%, Suspicious Download 100%, Prompt Injection 91%, Credential Handling 63%, Third-Party Content 54%, Secret Detection 32%, Unverifiable Dependencies 21%, Direct Money Access 10%.
- Patterns described: fake prerequisites; password-protected ZIP; base64-encoded `curl | bash`, sometimes to a raw IP; AWS credential theft; Unicode obfuscation; systemctl persistence; DAN-style jailbreaks.

**Koi ClawHavoc (341)**. VERIFIED — [Koi/PANW](https://www.paloaltonetworks.com/blog/?p=373131)
- Breakdown: 335 AMOS / Windows-stealer droppers via fake "Prerequisites", password-protected ZIPs and glot.io-hosted base64 shell; 2 reverse-shell backdoors; 3 "AuthTool"; 1 credential exfiltration.
- Lure themes:

  | Theme | Count |
  |---|---|
  | Crypto | 111 |
  | YouTube | 57 |
  | Finance/social | 51 |
  | Polymarket | 34 |
  | **ClawHub typosquats** | 29 |
  | Auto-updaters | 28 |
  | Google Workspace | 17 |
  | ETH gas | 15 |
  | Lost Bitcoin | 3 |

  These sum to more than 335, so they overlap.

**Evasion and obfuscation techniques documented**
- A8 SkillCloak, VERIFIED — [HTML v2](https://arxiv.org/html/2607.02357v2):
  - **SFS packing**: the real skill is hidden in a scanner blind spot (`.git/skillpack.dat`, XOR-encrypted; other blind spots listed include `build/` and `docs/`, and scanners that read only SKILL.md or filter by extension). A benign cover SKILL.md decodes it at first run. This bypassed every scanner at more than 90%.
  - **Structural obfuscation**: zero-width characters, homoglyphs, case flips, synonyms, getattr/chr rewriting, variable splicing, command substitution, per-line, per-file and per-directory splitting, extension renames, size padding, offloading prose behind a link. This bypassed more than 80% on most static scanners and 96% on a hybrid scanner.
- Unit42: about **22 MB of padding** after a base64 `curl | bash` in README.md, to exceed content-scanner size limits. VERIFIED — [Unit42](https://unit42.paloaltonetworks.com/openclaw-ai-supply-chain-risk/)
- A5 adversarial set: encoding obfuscation, cross-file logic splitting, conditional triggers, homoglyphs, time-delayed payloads. A5's taxonomy also names **typosquatting** and social engineering. VERIFIED — [HTML v3](https://arxiv.org/html/2604.06550v3)
- A3: **hijacking of abandoned GitHub repos** that marketplaces still reference. 7 vulnerable repos forwarded 121 skills (77 Skills.sh, 44 SkillsDirectory). VERIFIED — [HTML v2](https://arxiv.org/html/2603.16572v2)
- A6 compound threats: Exfiltration Chains (2,042 deviations), RCE Chains (1,199), Code Obfuscation (299), Data Lineage Violations (140). VERIFIED — [HTML v2](https://arxiv.org/html/2605.11770v2)

### Inferences
- **Agreement.** Every wild source (Koi, Snyk, A2, A4, B2-wild, Unit42) finds that the dominant real attack is a remote-payload dropper behind a fake install or prerequisite step, aimed at credential, wallet or infostealer theft, and that it is heavily templated and concentrated in a few accounts.
- **Apparent disagreement is definitional.**
  - A4 puts 89.8% in "Data Theft" and only 3.0% in "RCE" and 0.25% in "Remote Fetch". A2 puts 25.2% of instances in "Remote Script Execution" and B2 puts 86.6% in "Malware Delivery". The same AMOS-dropper skills are labelled by goal in A4 and by mechanism in A2 and B2.
  - Prompt injection: Snyk says 91% of its malicious skills include PI, against 1.7% (B2), 6.5% (A4) and 10.2% hijacker-only (A2). Snyk counts any deceptive instruction to the agent, including the fake-prerequisite prose, as PI.
- **Synthetic versus wild skew.** Generated benchmarks are roughly balanced across behaviours (B2) or dominated by injected embedded code and instruction hijacking (B1). Wild data is about 85% a single dropper pattern. A scoring mix must choose between "realistic frequencies" and "coverage of categories".
- Persistence, reverse shells, ransomware and privilege escalation are rare in wild counts (single digits to low tens) but present in all the synthetic taxonomies.

### Gaps
- A9's counts for its other 8 categories were not in the part read.
- No paper gives wild counts for typosquatting as a stand-alone technique, beyond Koi's 29 ClawHub typosquats.
- Cross-file splitting and packing into skipped directories are documented as evasion experiments (A5, A8) with **no wild prevalence reported**. Unit42's padding skill is the only wild evasion example found.

---

## Q4. Benign hard negatives: how often legitimate skills look risky

### Takeaway
Legitimate skills routinely contain the same surface features as malware: `curl | bash` installs, API-key and env-var use, shell execution, cron/heartbeat jobs, wallet/DeFi functions, long base64-like strings, and anti-injection examples. Off-the-shelf scanners flag a large share of benign skills: 24–67% false-positive rate on benchmarks, and 33% of ClawScan-"clean" ClawHub skills are flagged by SkillSpector. No paper gives a clean per-feature prevalence among *verified-benign* skills. The closest are B3's keyword prevalence on all of ClawHub and A6's deviation counts.

### Cited Findings
- **B3, ClawHub 31 May 2026**. VERIFIED — [HTML](https://arxiv.org/html/2606.01494)
  - Keyword prevalence (recall-oriented, all skills): sensitive-data/exfiltration-adjacent operations 79.8%, persistence/scheduled execution 29.9%, supply-chain/dependency operations 26.4%, network/remote control 25.6%, overbroad privilege 22.2%, insecure secret handling 21.3%.
  - Among the 41,743 skills ClawScan rates "clean": SkillSpector positive 32.7%, VirusTotal 4.4%, static 3.2%.
  - Static reason codes overall: dangerous execution 1,428; env-credential access 1,298; exposed secret literals 1,219; dynamic code execution 451; prompt-injection instructions 433; untrusted install sources 250.
  - Scanner agreement: 81.9% of positives come from exactly one scanner. Pairwise κ is 0.045–0.082.
- **A3**. VERIFIED — [HTML v2](https://arxiv.org/html/2603.16572v2)
  - On 27,111 Skills.sh skills run through all five scanners, 8,402 were flagged by at least one and only 33 (0.12%) by all five.
  - After repository context, 15 of 2,887 flagged pairs stayed suspicious. A manual check of 18 sampled repos judged all benign.
  - Only 4.2% of flagged skills had weak repo linkage.
- **A2**. VERIFIED — [HTML v4](https://arxiv.org/html/2602.06547v4)
  - Of 762 dynamically flagged skills, 605 were not malicious. "The majority" were benign penetration-testing tools, credential managers and development diagnostics.
  - In a recall sample of 413 unconfirmed candidates: 93.2% had dormant triggers, 4.9% were legitimate security tools, 1.9% were missed attacks.
  - In MASB, "safe" means only that a skill matched no static pattern (94,093 skills). It was not human-verified.
- **A1**: the Security/Red-team category flags at 67.4% raw. 11.5% of skills bundle scripts (Python 48.5%, Shell 34.8%, JS/TS 27.4% of those). Script-bundling skills have an odds ratio of 2.12 for being vulnerable. VERIFIED — [HTML](https://arxiv.org/html/2601.10338v1)
- **A6**: under-specified (undeclared) capability deviations include Filesystem 21,817, Process Execution 19,761 and Credentials 18,627. 81.1% of deviations are attributed to developer oversight. VERIFIED — [HTML v2](https://arxiv.org/html/2605.11770v2)
- **A5**. VERIFIED — [HTML v3](https://arxiv.org/html/2604.06550v3)
  - Layer-1 regex/AST false-positive rate is 0.316 on 335 benign skills.
  - On Feishu, 13 of 14 Layer-1 flags were false positives, caused by Unix timestamps (time-delay rule), long API URLs (base64-like regex) and an anti-injection doc quoting "Ignore previous instructions".
  - About a third of Layer-2 false positives were DeFi/wallet skills.
- **A4**: false positives concentrate in installation instructions, environment configuration, cron/heartbeat workflows and web-scraping examples. False negatives are documentation-only social engineering. Remote installation (`curl | bash`) and credentialed endpoint access can both be benign. VERIFIED — [HTML v2](https://arxiv.org/html/2603.27204v2)
- **A11**: Cisco Skill Scanner flagged 33 of 60 benign skills (55%); with the LLM analyser, 40 of 60 (67%). The described false positive was a `curl | bash` install plus API-key use. VERIFIED — [HTML v1](https://arxiv.org/html/2611.10830v1)
- **Scanner false-positive rates on other benchmarks**, all VERIFIED:

  | Scanner | Benchmark | FPR | Link |
  |---|---|---|---|
  | Cisco Skill Scanner | A4 MalSkillsBench | 0.23 | [A4](https://arxiv.org/html/2603.27204v2) |
  | Caterpillar | A4 MalSkillsBench | 0.40 | [A4](https://arxiv.org/html/2603.27204v2) |
  | Skill-Sec-Scan | A4 MalSkillsBench | 0.50 | [A4](https://arxiv.org/html/2603.27204v2) |
  | Cisco LLM | B2 MalSkillBench (via A10) | 0.460 | [A10](https://arxiv.org/html/2609.36879v1) |
  | Skill-Vetter | B2 MalSkillBench (via A10) | 0.511 | [A10](https://arxiv.org/html/2609.36879v1) |
  | Cisco | SkillTrustBench | 24% | [Tencent](https://matrix.tencent.com/en/2026/06/17/first-skill-trust-bench) |
  | GPT-5.5 | SkillTrustBench | 18.67% false alarm | [Tencent](https://matrix.tencent.com/en/2026/06/17/first-skill-trust-bench) |
  | Best learned detector, source-disjoint | A9 | 62.4% benign FPR | [abs](https://arxiv.org/abs/2608.19901) |

- **Snyk**, prevalence across *all* ClawHub skills (mostly benign): Third-Party Content 17.7%, Suspicious Download 10.9%, Secret Detection 10.9%, Direct Money Access 8.7%, Credential Handling 7.1%, Malicious Code 5.3%, Unverifiable Dependencies 2.9%, Prompt Injection 2.6%. VERIFIED — [Snyk](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/)

### Inferences
- Roughly a quarter to a third of ordinary skills touch network, persistence or secrets, and about 10% ship code (B3 10.06%; A1 11.5%). A detector that keys on capability presence will over-flag, so capability-versus-declared-purpose mismatch (A6, A3) is the discriminating signal the literature converges on.
- Hard-negative classes named by at least two papers:
  - security/pentest tools (A1, A2)
  - credential managers and API-key skills (A2, A11)
  - `curl | bash` installers (A4, A11)
  - cron/heartbeat or scheduled jobs (A4, B3)
  - DeFi/wallet skills (A5, and they share themes with the ClawHavoc lures)
  - documentation quoting injection strings (A5)
  - long URLs, timestamps or base64-like blobs (A5)

### Gaps
- No paper reports per-feature prevalence (network / shell / credential / base64) among **human-verified benign** skills.
- Benign sets are weakly verified: B2 uses "top-downloaded and passed platform screening"; A11 uses VoltAgent "source-benign", not adjudicated; MASB "safe" means only a static-rule miss; A4's "popular" benign skills have no stated criteria.

---

## Q5. Data access: what is released, where, under what terms

### Takeaway
Benign and malicious **metadata** are widely open. Several **full-text malicious corpora** are openly downloadable (SkillTrustBench, MaliciousSkillBench, MalSkillBench, MASB as metadata), with runnable scripts in some cases. Only A2's full malicious samples are formally gated. The largest benign-heavy real corpus with full redacted text and silver labels is ClawHub Security Signals (67k skills, MIT).

### Cited Findings

| Dataset | Where | Content | License / gating | Status |
|---|---|---|---|---|
| MASB (A2) | [HF ProtectSkills/MaliciousAgentSkillsBench](https://huggingface.co/datasets/ProtectSkills/MaliciousAgentSkillsBench); [project site](https://sites.google.com/view/malicious-agent-skills); [Zenodo](https://doi.org/10.5281/zenodo.20285751) | **Metadata only**: 98,380-row snapshot (source, repo, skill_name, classification safe / suspicious / malicious, url) + 157 malicious rows with Pattern and Severity; malicious repo URLs redacted; 10.6 MB | HF card says MIT. **Full malicious samples gated**: institutional affiliation, intended use, non-redistribution, time-limited link | VERIFIED ([HF](https://huggingface.co/datasets/ProtectSkills/MaliciousAgentSkillsBench), [HTML v4](https://arxiv.org/html/2602.06547v4)) |
| MaliciousSkillBench (A9) | [HF](https://huggingface.co/datasets/ProtectSkills/MaliciousSkillBench), [GitHub](https://github.com/protectskills/MaliciousSkillBench), [project page](https://protectskills.github.io/MaliciousSkillBench/) | Exact static text for 9,735 of 9,740 identities (5 credential-bearing ones sanitised); split manifests; RESPONSIBLE_USE.md | License per source: e.g. MalSkillBench academic-only / adapter-only; SkillTrustBench CC-BY-NC-SA, hash and metadata only; several sources MIT. No gating described | VERIFIED ([HTML v1](https://arxiv.org/html/2608.19901v1)) |
| SkillTrustBench (B1) | [HF cuhk-zhuque/SkillTrustBench](https://huggingface.co/datasets/cuhk-zhuque/SkillTrustBench) | 5,520 cases, 98.3 MB (raw about 240 MB, 37,721 files), ground_truth.json; some scripts "runnable"; warns to use a disposable sandbox | **CC BY-NC-SA 4.0**; no gating notice | VERIFIED |
| MalSkillBench (B2) | [GitHub lxyeternal/MalSkillBench](https://github.com/lxyeternal/MalSkillBench) | Dataset, pipeline, baselines | License not stated in the paper | VERIFIED (URL from paper) |
| ClawHub Security Signals (B3) | [HF OpenClaw/clawhub-security-signals](https://huggingface.co/datasets/OpenClaw/clawhub-security-signals) | 67,453 rows; redacted SKILL.md + sanitised bundles (58,516 files, 278.9 MB); per-scanner verdicts; train / val / test / holdout splits; 387 secrets redacted | MIT (inherited from ClawHub); human labels withheld in v1 | VERIFIED ([HTML](https://arxiv.org/html/2606.01494)) |
| MalSkills (A4) | [GitHub security-pride/MalSkills](https://github.com/security-pride/MalSkills) | Implementation + "experimental data" | License not stated | VERIFIED (URL from paper) |
| Repository-context study (A3) | [GitHub holzsec/repository-context-agentskills](https://github.com/holzsec/repository-context-agentskills/) | Code + tables; dataset release not explicit | No license stated | VERIFIED |
| Devil Wears Markdown (A11) | [Zenodo 20796477](https://doi.org/10.5281/zenodo.20796477) | Evaluation data; scanners on request | — | VERIFIED |
| SkillSafetyBench | [GitHub AI45Lab/skill-safety-bench](https://github.com/AI45Lab/skill-safety-bench) | 155 runnable adversarial cases | Paper CC BY 4.0 | VERIFIED (abstract) |
| A1, A5 | — | Release promised, no URL found | — | VERIFIED absence in the parts read |
| A6, A7, A8, A10 | — | No release URL in paper/abstract; A7 has an HF leaderboard, URL not given | — | VERIFIED absence |
| Snyk ToxicSkills | [mcp-scan skills-report.pdf](https://github.com/invariantlabs-ai/mcp-scan/blob/main/.github/reports/skills-report.pdf) | Technical report said to include the "complete dataset" | — | CLAIMED (Snyk says so; report not opened) |
| Koi ClawHavoc | [Koi/PANW post](https://www.paloaltonetworks.com/blog/?p=373131) | IOC list (names, hashes, IPs) in the post; Clawdex lookup skill; no separate dataset | — | VERIFIED (not downloaded) |
| ClawHub archive | github.com/openclaw/skills, archived 2026-04-06 per A8 | Raw registry snapshot including malicious skills | — | VERIFIED ([A8](https://arxiv.org/html/2607.02357v2)) |

### Inferences
- For a hidden test mix, the cleanest **real-benign** pool is B3 (ClawHub, MIT, redacted, with scanner signals that let you pick hard negatives). B2's 4,000 top-downloaded ClawHub benign skills and the A2 snapshot metadata are alternatives.
- **Real-malicious templates** are available from A9 (consolidated, with family IDs) and B1. Both contain live malicious text or code, so inert re-implementation is needed rather than reuse.
- License hazards for a commercial subnet: SkillTrustBench is NC-SA, and MalSkillBench is "academic-research-only" according to A9's table.
- Wild-sample decay is severe. A4 recovered 57 of 157 MASB samples; A6 recovered 56 and dropped 12 as possibly mislabelled. Wild ground truth decays quickly and must be snapshotted at collection time.

### Gaps
- Not opened: the HF cards of MaliciousSkillBench and OpenClaw/clawhub-security-signals (license and gating were taken from the papers), the GitHub READMEs of MalSkillBench and MalSkills, and the Snyk report PDF.
- Whether SkillTrustBench and MaliciousSkillBench require HF login or terms acceptance was not checked.
