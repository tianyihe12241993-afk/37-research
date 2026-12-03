# Build order (algorithm first vs LLM now) and subnet fit for LLM-calling scanners

Researched 2026-12-03 (stamp 10:24Z). Labels: **[PRIMARY]** = the operator's or author's own page, code docs or paper; **[VENDOR]** = a company's claim about its own product, not independently checked; **[PEER]** = peer-reviewed paper; **[PREPRINT]** = arXiv, not reviewed; **[SECONDARY]** = press or aggregator; **[LOCAL]** = the user's own first-hand records on this machine (not web-verified); **[PRIOR]** = already sourced in `reports/에이전트 스킬 보안 문헌과 시장.md` or `research_notes/스킬 검사 서브넷 타당성 연구/bittensor_fit.md`, not re-fetched. "Undated" pages were read on 2026-12-03.

## Q1. How comparable security products sequenced rules and ML/LLM, and what went wrong in each order

### Takeaway
In every product found, a deterministic layer existed first and stayed in place. ML or LLMs were added on top for three jobs: the residual classes rules cannot express, triage of rule findings, and explanation or fixes. The two "learned-first" cases both failed in instructive ways. Cylance's pure-ML antivirus fell to a universal string-append bypass (2019). Datadog's LLM-first scanner had to bolt a static domain check in front of the LLM (2026).

### Cited Findings

**Spam filtering (rules → statistical learning on top, rules kept)**
- 2002-08: Paul Graham's "A Plan for Spam" contrasted statistical filtering with "feature-recognizing" rule filters that give each message a score. He argued that a probability means more than a score. [PRIMARY] — [A Plan for Spam](https://www.paulgraham.com/spam.html)
- SpamAssassin's rules were hand-written: "over three hundred hand-coded Perl routines as feature recognizers". [PEER/tech report] — [MERL TR2004-091](https://www.merl.com/publications/docs/TR2004-091.pdf)
- A 2002 article said keeping SpamAssassin effective "requires a number of highly dedicated people to actually read all that spam and come up with new rules". [SECONDARY] — [LWN](https://lwn.net/Articles/9460/)
- SpamAssassin later added a Bayes plugin "based on the one detailed in Paul Graham's A Plan For Spam". The incumbent kept its rules and added learning as one more scored signal. [PRIMARY] — [SpamAssassin Bayes plugin doc](https://spamassassin.apache.org/full/3.3.x/doc/Mail_SpamAssassin_Plugin_Bayes.txt)
- 2019-02-06, Gmail added TensorFlow models **on top of** its existing ML and rule-based systems, which already blocked ">99.9%" of spam. The new models targeted the residual: image-based spam, hidden embedded content, and spam from newly created domains. They blocked about 100M more messages per day. [PRIMARY/VENDOR] — [Google Workspace blog](https://workspace.google.com/blog/product-announcements/ridding-gmail-of-100-million-more-spam-messages-with-tensorflow)

**Malware/AV (signatures → ML; the ML-first product broke; LLM reasoning now goes on the residual, grounded in tool evidence)**
- 2019-07: Skylight Cyber bypassed Cylance's ML-based "AI antivirus" by appending strings taken from a video game to the malware. CERT describes it as a concatenation bypass that needs no rewriting of the malware. It was patched on 2019-07-21. Cylance disputed the word "universal", and Skylight argued for hybrid over "pure AI" AV. [PRIMARY for the CERT note; SECONDARY otherwise] — [CERT VU#489481](https://www.kb.cert.org/vuls/id/489481); [Tom's Hardware](https://www.tomshardware.com/news/blackberry-cylance-ai-antivirus-security-vulnerability,39984.html); [SecurityWeek](https://www.securityweek.com/blackberry-cylance-downplays-patches-antivirus-bypass)
- 2025-08-05, Microsoft Project Ire works in three steps. Deterministic reverse-engineering tools do triage and rebuild the control-flow graph (angr, Ghidra). The LLM then calls tools (Freta-based memory sandboxes, decompilers, documentation search). Every tool result is added to an auditable "chain of evidence". A validator tool cross-checks the report's claims against that chain, and in one case it flagged an unsupported anti-debugging claim. [PRIMARY/VENDOR] — [Microsoft Research blog](https://www.microsoft.com/en-us/research/blog/project-ire-autonomously-identifies-malware-at-scale/)
  - Results on public Windows drivers: precision 0.98, recall 0.83, 2% of benign files flagged.
  - Results on about 4,000 "hard-target" files that "no other automated tools at Microsoft could classify", created after the model's training cutoff: precision 0.89, **recall 0.26**, FPR 4%.
  - The LLM agent was aimed at the residual that the existing automation could not handle, not at the main detection path.

**SAST: Semgrep (rules engine → LLM triage of rule findings → LLM detection that uses the rules engine as a tool)**
- 2025-01-22 Semgrep blog on Assistant (Autotriage): [VENDOR] — [Semgrep blog](https://semgrep.dev/blog/2025/building-an-appsec-ai-that-security-researchers-agree-with-96-of-the-time/)
  - The LLM receives an *existing* Semgrep finding plus rule metadata, previous triage decisions, the surrounding code, the data-flow steps and "Memories". It returns a binary true/false-positive verdict with reasoning.
  - On 2,000+ findings, agreement with researchers started at 91% on true positives and 25% on false positives, and ended at 96% and 41%.
  - Overall initial agreement was about **55%**, against the ">90%" that user feedback had suggested. The feedback was low-volume and biased.
  - Improving false-positive filtering tended to increase missed true positives, so the team optimised to minimise false negatives.
- A Memory scoped to one rule that had more than 3,000 findings filtered 588 false positives, against 18 without it. [VENDOR] — [Semgrep search summary of docs/blog](https://semgrep.dev/blog/2025/making-zero-false-positive-sast-a-reality-with-ai-powered-memory)
- 2025 "AI-powered detection" for IDOR and broken auth starts from Semgrep Pro Engine findings, which the LLM uses as a tool. [VENDOR] — [Semgrep blog](https://semgrep.dev/blog/2025/ai-powered-detection-with-semgrep)
  - An earlier Semgrep study found that 78% of Claude's IDOR findings were false positives, and that repeated runs of the same prompt gave different results. — [Semgrep IDOR study](https://app.semgrep.dev/blog/2025/can-llms-detect-idors-understanding-the-boundaries-of-ai-reasoning)
  - 2026: workflow-based detection claims 8× more true positives and 50% fewer false positives than an **LLM-only baseline whose findings were 88% false positives**. — [Semgrep Custom Workflows, 2026](https://ai.semgrep.dev/blog/2026/introducing-semgrep-custom-workflows)
  - Docs (undated): AI findings are **non-deterministic**, beta, and all share one "high" severity. — [Semgrep docs](https://semgrep.dev/docs/semgrep-code/ai-powered-detection-concepts)

**SAST: GitHub CodeQL + Copilot Autofix (detection stays deterministic, the LLM only fixes)**
- 2024-03-20: Autofix launched. The LLM receives CodeQL alert data (SARIF) and generates a fix, and the fix is validated by re-running CodeQL. [PRIMARY] — [GitHub blog](https://github.blog/2024/03/20/found-means-fixed-introducing-code-scanning-autofix-powered-by-github-copilot-and-codeql/); [GitHub docs](https://docs.github.com/en/code-security/concepts/code-scanning/copilot-autofix-for-code-scanning)
- The agentic autofix iterates until CodeQL passes. It was in public preview on 2026-07-10 and generally available on 2026-10-15. [PRIMARY] — [changelog 07-10](https://github.blog/changelog/2026-07-10-agentic-autofix-for-code-scanning-alerts-in-public-preview/); [changelog 10-15](https://github.blog/changelog/2026-10-15-agentic-autofix-for-code-scanning-alerts-general-availability)

**SAST: Snyk DeepCode AI (symbolic detection; ML mines candidate rules that humans vet; generated fixes are re-scanned)**
- Snyk describes DeepCode AI as symbolic AI plus generative AI plus several ML methods, sold as accuracy "without hallucinations". [VENDOR] — [snyk.io/platform/deepcode-ai](https://snyk.io/platform/deepcode-ai/)
  - ML mines new rules from permissively licensed repositories. Security analysts vet and curate them before they enter the symbolic engine.
  - A generated fix is sent back through the symbolic engine before it is recommended.
- A 2024 Snyk blog claimed 72% OWASP-benchmark accuracy against 53% for "another reputable brand". [VENDOR; seen only through a search summary, page not fetched] — [Snyk blog](https://snyk.io/blog/snyk-safe-adoption-of-ai/)

**Academic SAST evidence**
- IRIS (ICLR 2025): an LLM infers taint source/sink specifications, and **CodeQL performs the analysis**. [PEER] — [arXiv 2405.17238](https://arxiv.org/abs/2405.17238v3)
  - Detection: 55 of 120 CWE-Bench-Java vulnerabilities with GPT-4, against 27 for CodeQL (v3).
  - Average false discovery rate 84.82%, which is 5.21% lower than CodeQL's.
  - The figures differ between arXiv versions; v1 said 69.
- Ullah et al. (IEEE S&P 2024) tested 8 LLMs on 228 code scenarios. They found "non-deterministic responses, incorrect and unfaithful reasoning", and failure on real-world projects. Renaming functions or variables changed answers in 26% of cases for PaLM2 and 17% for GPT-4. [PEER] — [arXiv 2312.12575](https://arxiv.org/abs/2312.12575v2)

**Secret scanning: GitHub (regex for formatted secrets first; AI added only for the class regex cannot express)**
- Regex works for "strict, provider-minted formats". It "struggles with … generic passwords, often generating excessive noise". [PRIMARY] — [GitHub engineering blog, 2025-03-04](https://blog.github.com/engineering/platform-security/finding-leaked-passwords-with-ai-how-we-built-copilot-secret-scanning/)
  - The first version used GPT-3.5-Turbo few-shot. It did well offline but "would fail spectacularly in some customer repositories".
  - The team pre-filtered out media files and paths containing "test", "mock" or "spec".
  - **Voting gave "more deterministic responses" but "no material impact on our precision"**. A GPT-4 confirming pass improved precision.
  - The evaluation set grew from hand-curated cases, plus preview reports, plus GPT-4-generated cases.
  - The reported result is a "94% reduction in false positives across organizations" in some cases.
  - Cost grows linearly with customers. The biggest scaling fix was workload-aware rate management.
- The feature went generally available on 2024-10-21. [PRIMARY] — [GitHub changelog](https://github.blog/changelog/2024-10-21-copilot-secret-scanning-for-generic-passwords-is-generally-available/)
- The docs (undated) say generic detection "may generate more false positive alerts" than pattern detection. It stops alerting on a file once 5 or more of its detections are marked false positive. [PRIMARY] — [GitHub docs](https://docs.github.com/en/enterprise-cloud@latest/code-security/responsible-use/responsible-ai-generic-secrets)

**Package-malware detection**
- Socket (2023-03): when its static analysis finds an issue (for example an install script), it sends the code to ChatGPT for a risk assessment. Cost was a constraint, so AI advisories were prioritised for paid customers. [VENDOR + SECONDARY] — [Socket blog](https://socket.dev/blog/introducing-socket-ai-chatgpt-powered-threat-analysis); [The Register 2023-03-30](https://www.theregister.com/2023/03/30/socket_chatgpt_malware/)
- SocketAI paper (arXiv 2403.12196, Zahan et al. with Socket co-authors), on 5,115 npm packages (2,180 malicious): [PREPRINT] — [arXiv 2403.12196](https://arxiv.org/abs/2403.12196)
  - GPT-4 reached 99% precision and 97% F1, against CodeQL with 39 custom rules: +16% precision, +9% F1.
  - **Static pre-screening cut the files sent to the LLM by 77.9%, and cost by 60.9% (GPT-3) and 76.1% (GPT-4).**
  - Stated open problems: mode collapse, large files, and prompt injection.
- Datadog BewAIre (2026-06-02) is **LLM-first**: a cheap LLM filter with a "fixed gating rate of 95%" passes about 5% of items on to a reasoning agent. [VENDOR] — [Datadog engineering](https://www.datadoghq.com/blog/engineering/scaling-malicious-code-detection.md)
  - Cost per package: p50 $0.025, p90 $0.072.
  - Without tools, the filter misclassified Datadog-like typosquat domains, so the team **added a static domain check ahead of the LLM**.
  - Verdicts are cached by hash because LLM checks are "expensive, nondeterministic".
  - On pull requests, accuracy went from 97.4% to 99.86% over 690 diffs, and false positives from 17 to 0. Packages: 95.5% detection on confirmed malicious packages, with no false-positive figure given.

**Agent-skill scanners (adds detail to the prior report)**
- SkillSieve (arXiv 2604.06550v3) ablation on a 390-skill benchmark. [PREPRINT] — [arXiv 2604.06550v3](https://arxiv.org/html/2604.06550v3)

  | Configuration | F1 | FPR |
  |---|---|---|
  | Static layer only | 0.509 | 0.316 |
  | + LLM layer | 0.797 | 0.084 |
  | + 3-model jury | 0.929 | 0.015 |

  The static layer's recall was 1.000 throughout. The paper reports **no LLM-only ablation**.
- SkillLite (arXiv 2609.36879v1, 2026-09-29) on the in-the-wild MASB set: [PREPRINT] — [arXiv 2609.36879v1](https://arxiv.org/html/2609.36879v1)
  - The same Gemma4 e4b model scored **F1 0.071 zero-shot and 0.807 when fed deterministic evidence**.
  - On MalSkillBench, static-only scanners scored F1 0.373 (Cisco) and 0.567 (SkillSpector), against 0.905 for SkillLite.

### Inferences
- The shared sequence is: (1) a deterministic detector plus a labelled evaluation set; (2) an LLM on the triage of its findings, or on one named class the rules cannot express (generic passwords, IDOR, "hard-target" binaries); (3) LLM explanations and fixes that are re-checked by the deterministic engine. Nobody found removed the deterministic layer once the LLM arrived.
- The failure modes split by order:
  - **Learned-first:** brittle to a cheap adversarial trick (Cylance), or needs static checks bolted on afterwards (Datadog).
  - **LLM-only:** mostly false positives (78–88% in Semgrep's IDOR studies) and unstable across runs (Ullah; Semgrep docs).
  - **Rules-only:** cannot reach some classes (GitHub generic passwords; SkillSieve static-only FPR 0.316). It also needs a permanent rule-writing staff (SpamAssassin).
- For Winnow, the class rules cannot express is prose-only attacks (instruction override, goal hijack, consent abuse with no code). The prior report notes they are hard even for dynamic analysis. That is where an LLM would earn its place, and it would see the structured evidence Winnow already extracts. The SkillLite 0.071 → 0.807 jump suggests that the *evidence pipeline being built now* is what makes a later small model useful. It is not wasted work if an LLM is added.
- Two products built the evaluation set before trusting the AI layer, and both report that user perception overstated accuracy (Semgrep: ~55% real against >90% perceived). Winnow's next step after chaining and scoring should therefore be a frozen, labelled evaluation harness. That harness is also what the subnet validator will need.

### Gaps
- No primary source gives Semgrep's, Snyk's or Socket's internal timeline ("we deliberately waited N years before adding ML"). The order is visible from launch dates, but the stated reasons are not.
- No independent (non-vendor) evaluation of Semgrep Assistant, Snyk DeepCode AI or Datadog BewAIre was found.
- I did not fetch the Snyk 2024 blog behind the 72% OWASP figure.
- No package-malware vendor published a head-to-head "rules-first vs LLM-first" comparison on the same data. SocketAI's pre-screening figures are the closest.

## Q2. Hybrid architecture patterns: triage gating, evidence-grounded judging, explainer-only, juries; controlling cost, latency, determinism and prompt injection

### Takeaway
The patterns with the best published numbers keep the deterministic stage in charge of *what* the LLM sees and *whether* it is asked. Static triage forwards 5–22% of items. The LLM judges structured evidence rather than raw files, and in SkillLite that was the difference between F1 0.071 and 0.807. A refusal or a parse failure counts as a fail-closed signal.

Juries and voting improve consistency more than accuracy. Temperature 0 does not give determinism on shared inference endpoints.

Prompt injection aimed at the scanner is now seen in the wild. One small study, not yet verified, reports it working against most LLM backends. Injection text therefore has to be a scored signal in its own right.

### Cited Findings

**1. Static triage decides what reaches the LLM**
- SkillSieve: the static layer flagged 6,871 of 49,592 skills (13.86%) and "filters about 86% of packages at zero API cost". [PREPRINT] — [arXiv 2604.06550v3](https://arxiv.org/html/2604.06550v3)
  - Layer 1 takes 37.6 ms per skill (P95 126.6 ms) on a $440 Orange Pi. The LLM layer takes 2–5 s.
  - Average cost is about $0.006 per skill, or about $0.04 per escalated skill.
  - In a Feishu sample, the static layer flagged 14 of 52 (26.9%) and the LLM layer cleared 13 of them.
- SocketAI: pre-screening sent 77.9% fewer files to the LLM, at 60.9–76.1% lower cost. [PREPRINT] — [arXiv 2403.12196](https://arxiv.org/abs/2403.12196)
- Datadog: a cheap-LLM gate passes about 5% of packages to the reasoning agent. A static domain check had to be added ahead of the gate. [VENDOR] — [Datadog](https://www.datadoghq.com/blog/engineering/scaling-malicious-code-detection.md)
- GitHub: path and file-type pre-filtering (media, test/mock/spec) runs before the LLM. [PRIMARY] — [GitHub blog](https://blog.github.com/engineering/platform-security/finding-leaked-passwords-with-ai-how-we-built-copilot-secret-scanning/)

**2. Evidence-grounded judging (the LLM sees extracted evidence, not the raw item)**
- SkillLite: [PREPRINT] — [arXiv 2609.36879v1](https://arxiv.org/html/2609.36879v1)
  - Deterministic analyzers record each finding as behaviour, source artifact, supporting evidence and attributes.
  - An LLM infers the declared purpose from SKILL.md.
  - An LLM adjudicator returns JSON with `suspicious_evidence_review`, **`benign_counterevidence`**, `abuse_chain`, `is_malicious`, `confidence_score` and `reasoning`.
  - It runs locally (Ollama, one RTX A6000 per model instance) at 19.4–28.5 s per skill.
- Project Ire builds a chain of evidence from tool outputs, and a separate validator checks every report claim against that chain. [PRIMARY/VENDOR] — [Microsoft Research](https://www.microsoft.com/en-us/research/blog/project-ire-autonomously-identifies-malware-at-scale/)
- Semgrep Autotriage gives the LLM the rule finding, the data-flow trace, rule metadata and the confidence value. Adding the rule confidence "helped the model weigh findings". [VENDOR] — [Semgrep](https://semgrep.dev/blog/2025/building-an-appsec-ai-that-security-researchers-agree-with-96-of-the-time/)
- In IRIS, the LLM only proposes specifications and the static engine computes the result. [PEER] — [arXiv 2405.17238](https://arxiv.org/abs/2405.17238v3)

**3. LLM as explainer or fixer only, with no say in detection**
- Copilot Autofix: CodeQL detects, the LLM fixes, and CodeQL re-validates. [PRIMARY] — [GitHub docs](https://docs.github.com/en/code-security/concepts/code-scanning/copilot-autofix-for-code-scanning)
- Snyk: generated fixes are re-scanned by the symbolic engine. [VENDOR] — [Snyk](https://snyk.io/platform/deepcode-ai/)
- Caution from the prior report: an LLM layer that reads raw content can be steered even when it only "explains". In 2026-06, padding a skill with 100,000 blank lines got it past both VirusTotal Code Insight and a GPT-5.5 guard. [PRIOR] — [Trail of Bits 2026-06-03](https://blog.trailofbits.com/2026/06/03/the-sorry-state-of-skill-distribution/)

**4. Multi-model jury and voting**
- SkillSieve jury: three models (GLM-5.1, Qwen3-235B, DeepSeek-V3.1). [PREPRINT] — [arXiv 2604.06550v3](https://arxiv.org/html/2604.06550v3)
  - Round 1 is an independent vote, and a unanimous result is final. Round 2 is a debate.
  - A 2-of-3 SAFE split is still held as malicious and goes to a human.
  - Of 83 cases, 76 were unanimous in round 1 and 4 (4.8%) stayed contested.
- GitHub found that voting gave more deterministic answers but **no material precision gain**. A stronger confirming model did raise precision. [PRIMARY] — [GitHub blog](https://blog.github.com/engineering/platform-security/finding-leaked-passwords-with-ai-how-we-built-copilot-secret-scanning/)

**5. Determinism**
- 2025-09-10, Thinking Machines: [PRIMARY] — [Thinking Machines](https://thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/)
  - 1,000 temperature-0 completions from Qwen3-235B gave **80 unique outputs**. The cause is that server load changes the batch size, and the kernels are not batch-invariant.
  - Batch-invariant kernels made all 1,000 identical. Run time for 1,000 sequences on Qwen3-8B went from 26 s to 55 s, or 42 s with an improved attention kernel.
- A 2026 critique (LLM-42) reports a matmul peak of 194 TFLOPS for the batch-invariant kernel against 527 TFLOPS for cuBLAS. It calls deterministic inference "largely confined to debugging and verification". [PREPRINT, seen through a search summary] — [arXiv 2601.17768](https://arxiv.org/pdf/2601.17768)
- SkillSieve: outputs are "non-deterministic even at temperature 0", so the archived run is only a snapshot. [PREPRINT] — [arXiv 2604.06550v3](https://arxiv.org/html/2604.06550v3)
- In 2026-11, skill scanners run three times under the same configuration changed their verdict on 57.4% (SkillSpector) and 64.3% (A.I.G) of MalWild samples. [PRIOR] — [arXiv 2611.30913](https://arxiv.org/html/2611.30913v1)
- Datadog caches verdicts by content hash to avoid paying for, and re-rolling, "expensive, nondeterministic" checks. [VENDOR] — [Datadog](https://www.datadoghq.com/blog/engineering/scaling-malicious-code-detection.md)

**6. Prompt injection aimed at the scanner (in the wild since late 2025)**
- npm `eslint-plugin-unicorn-ts-2` v1.2.1 embedded an instruction telling LLM scanners to treat the code as legitimate. Earlier versions had been flagged in 2024-02 and were not removed. [SECONDARY, reporting Koi Security] — [The Hacker News, 2025-12](https://thehackernews.com/2025/12/malicious-npm-package-uses-hidden.html)
- Zscaler says a "Hades" PyPI wave added prompt injection to mislead LLM-based scanners. The prompt was framed around bioweapons, so that the scanner would refuse. [VENDOR research] — [Zscaler](https://www.zscaler.com/blogs/security-research/shai-hulud-campaign-evolution-miasma-hades-and-ai-scanner-evasion)
  - The search summary dates this to a 2026-06-08 wave. I did not fetch the Zscaler page, so that date was not checked against it.
- 2026-06-15, JFrog: the sample sought a **refusal**, not a "clean" verdict. [VENDOR research] — [JFrog](https://research.jfrog.com/post/prompt-injection-vs-scanners/)
  - Claude refused analysis in every mode tested. Gemini's API refused. ChatGPT, DeepSeek and a local Qwen flagged both the injection and the payload.
  - JFrog's advice:
    - fence the content and say it is data, not a request;
    - **do not treat a refusal as a pass**;
    - keep the non-AI detections running;
    - treat injection text itself as a signal.
- PkgScanArena tested 3,000 npm/PyPI packages against 25 LLM backends. [CLAIM, a researcher's LinkedIn post seen through a search summary; no paper found] — [LinkedIn](https://ae.linkedin.com/in/kamalmouawad)
  - Evasion up to 73.0% and sabotage (benign judged malicious) up to 31.1% on open-weight models; denial up to 19.6% on a proprietary model.
  - Benign accuracy fell in 23 of the 25 backends.

### Inferences
- A pattern consistent with the evidence:

  > static extract → deterministic risk score → escalate only the ambiguous band → LLM judges an evidence bundle → JSON verdict that must cite evidence IDs → deterministic arbiter

  The arbiter would reject verdicts that cite nothing, and treat a refusal or parse failure as "suspicious".

  This bounds cost (SkillSieve's ~14% escalation, $0.006 per skill), limits what injected text can reach, and keeps the final number reproducible, because only the escalated band carries LLM noise.
- Feeding the LLM extracted evidence instead of raw files is also a prompt-injection control. The scanned prose reaches the model only as quoted evidence, and Winnow's hidden-content detector can strip or flag hidden spans first. JFrog's "treat injection as a signal" fits what Winnow already does. This is an inference: no source measured injection resistance of evidence-only prompting. SkillLite explicitly did not test it.
- Voting or juries are worth their cost only if a disagreement between models is itself treated as a "suspicious" signal (SkillSieve holds a 2-of-3 SAFE split as malicious). Voting does not buy precision (GitHub).

### Gaps
- No source measured how robust "LLM judges only extracted evidence" is against injection, compared with "LLM reads the raw file". This would be a cheap, useful experiment for Winnow.
- The PkgScanArena numbers are unverified (no paper found).
- No published per-skill cost/latency comparison runs one local small model against a frontier API on the same evidence-grounded pipeline.

## Q3. Bittensor precedent: subnets where miners submit code or agents that call LLMs, and how cost, fairness and abuse are controlled

### Takeaway
The live code-competition subnets that let miner code call LLMs all route calls through an **operator-controlled proxy**. The proxy enforces a model allowlist and a per-run dollar cap. Network access and direct HTTP libraries are banned, and provider logging must be off so the hidden tasks cannot leak.

The variants seen:
- **Ridges SN62:** OpenRouter MITM proxy, budget per run.
- **ORO SN15:** the miner pays through a scoped per-run key of $2 or $5. Tasks still running when the cap is hit score 0.
- **Harnyx SN67:** validator-hosted tool endpoint. Raw keys never reach the sandbox, and cost feeds into ranking.
- **SOMA SN114:** the operator fixes one model per competition (local record).

I found no subnet where the validator hosts a local open model for miner code. Recorded problems include tasks killed by the cost cap, cap-evasion rules, hardcoding and lookup-table bans, judge and review lotteries, and benchmark overfitting.

### Cited Findings

**Ridges (SN62, software-engineering agents)**
- `docs/sandbox.md` (undated, read 2026-12-03): [PRIMARY] — [ridges docs/sandbox.md](https://github.com/ridgesai/ridges/blob/main/docs/sandbox.md)
  - The sandbox proxy "intercepts all traffic to `openrouter.ai` via DNS aliasing and MITM SSL certificates".
  - `RIDGES_MAX_COST_USD` sets "the maximum USD budget for the current evaluation run" (example value 0.29).
  - A disallowed model gets 403 and an over-budget request gets 429.
  - `AGENT_TIMEOUT` defaults to `task.toml` (example 1500 s).
  - The allowed-model list is on Discord. No temperature or seed control is mentioned.
- README (undated): [PRIMARY] — [ridgesai/ridges](https://github.com/ridgesai/ridges)
  - Providers are OpenRouter, Targon and Chutes; the agent contract is `agent_main(input) -> str`.
  - Uploads need an OpenRouter runtime key plus a management key.
  - The OpenRouter workspace must have input/output logging, broadcast and data-discount logging **disabled**, and no BYOK keys.
  - Uploading costs a per-competition alpha burn.
- A Ridges PR classifies 400/404/422/429 errors as the agent's fault ("wrong model, exceeded cost limit"). Repeated provider errors are classed as platform errors and not scored against the agent. [SECONDARY mirror of a GitHub PR] — [mirror of ridges PR #332](https://gh.r-mj.com/ridgesai/ridges/pull/332)
- As of 2026-09, an LLM "hardcoding judge" rejected 31.8% of uploads. [PRIOR] — `research_notes/스킬 검사 서브넷 타당성 연구/bittensor_fit.md`
- Ridges claims 80.3% on SWE-bench. A mixed set including Polyglot reportedly dropped from 88% to about 17–18%. [CLAIMED/SECONDARY] — [iq.wiki](https://iq.wiki/wiki/ridges-ai)

**ORO (SN15, shopping agents)**
- Inference providers page (undated, read 2026-12-03): [PRIMARY] — [ORO inference providers](https://oroagents.com/docs/miners/inference-providers); [ORO miner overview](https://oroagents.com/docs/miners/overview)
  - Inference is billed to the miner's OpenRouter account.
  - For each run, ORO mints a scoped key with a 1-hour expiry and a USD cap: **qualifying $2, race $5**. The cap is described as "approximate".
  - At the cap, in-flight calls finish, new calls fail, and **tasks still running score zero**.
  - Changing the key during a run counts as **cap evasion**.
  - OpenRouter "Input & Output Logging" and "Broadcast" must be off, or no key is minted.
  - Models come from a curated allowlist (`GET /v1/public/inference/models?provider=openrouter`). Search-enabled and routing IDs are excluded.
- Code requirements page (undated): [PRIMARY] — [ORO code requirements](https://oroagents.com/docs/miners/code-requirements)
  - LLM calls must go through `/inference/*`.
  - Banned imports: `os`, `subprocess`, `socket`, `http`, `urllib`, `requests`, `ctypes`, `pickle` and others. `eval`/`exec` are banned, as are encoding imports (`base64`, `zlib` …).
  - Banned content:
    - hardcoded task, product or variant IDs, in any encoding;
    - fixed lookup tables of units, attributes or synonyms, "even when used only in prompts";
    - reimplementing the grader;
    - routing on time, validator identity or phase ("One strategy").
  - Structural-similarity checking defeats renaming. A proxy rate cap applies (30 rps, burst 50), and static analysis must finish in 30 s.
  - Consequences: hardcoded task IDs get the hotkey banned. Other integrity violations are rejected with a full cooldown. A successful submission brings an 18-hour cooldown.
- Race 12 (2026-11-02), from local records: [LOCAL] — `/home/dev/.claude/projects/-home-dev/memory/sn15-race-run-5-dollar-cap-kills-tasks.md`
  - One build spent $5.24 against the $5.00 cap and **lost 55 of 180 race tasks** (`_miner_inference_key_exhausted: true`).
  - The same build cost $0.8–0.9 per 30 qualifying tasks, so the cap never showed in qualifying. The leader ran at $3.42.
- 2026-10-22, from local records: two builds were rejected for fixed lookup tables, and the server listed no violating lines. [LOCAL] — `/home/dev/.claude/projects/-home-dev/memory/sn15-v3-lookup-tables-rejected.md`

**Harnyx (SN67, deep research)**
- README (undated): [PRIMARY] — [harnyx/harnyx](https://github.com/harnyx/harnyx)
  - Validators run miner scripts in sandboxed containers under "a tight tool budget".
  - Reference answers come from "a more expensive model than the typical miner budget allows".
  - Score = 0.30 × mean F1 + 0.70 × mean pairwise-judge score. The judge runs twice with the order swapped.
  - Cost decides qualification ties ("lower reference cost") and dethroning ("median cost").
  - Novelty preflight classes: near_duplicate ×1, notable_change ×3, novel ×10.
- `docs/api/flows.md`: [PRIMARY] — [harnyx flows.md](https://github.com/harnyx/harnyx/blob/main/docs/api/flows.md)
  - "Sandboxed agent code invokes host-managed tools (search/LLM/etc.) over HTTP" (`POST /v1/tools/execute`).
  - "Raw provider API keys are never returned to validators or sandboxes."
  - The example budget is `session_budget_usd` 0.1 with a hard limit of 0.1, and `limit_seconds` 300. These are example values, not stated policy.
- Identical code scored 5.00 and 3.50 in different runs, an LLM-judge lottery. [PRIOR/LOCAL] — `research_notes/스킬 검사 서브넷 타당성 연구/bittensor_fit.md` (failure table)

**Other precedents (local first-hand records; not web-verified)**
- SOMA (SN114): the operator fixed one model per competition. Comp 147 (2026-09-22) used `deepseek/deepseek-v4.1-flash` through OpenRouter at about $0.02 per run, and every lever had to be re-measured when the model changed. In comp 146, all builds ranked 1–18 were banned by manual review, apparently for steering the agent to take fewer turns to cut tokens. Payout went to clean builds at S ≈ 0.086. [LOCAL] — `/home/dev/.claude/projects/-home-dev/memory/sn114-comp147-model-is-v41-flash.md`; `/home/dev/.claude/projects/-home-dev/memory/sn114-review-bans-the-top.md`
- Apex (SN1): the final gate is an LLM review, in which Qwen and Gemma must both pass and "uncertain" holds the win. [LOCAL] — `/home/dev/.claude/projects/-home-dev/memory/sn1-index.md`
- RedTeam (SN61): a private LLM code review of the submitted `bot.py` runs before runtime and can zero a submission. [LOCAL] — `/home/dev/.claude/projects/-home-dev/memory/sn61-bv2-integrity-is-code-review.md`
- Gradients (SN56): a dedup LLM judge treats forks that only tune knobs on the incumbent as duplicates. [LOCAL] — `/home/dev/.claude/projects/-home-dev/memory/sn56-index.md`
- Affine (SN120) v2 is **not** a precedent for LLM-calling code. Miners upload an RL batch file. The validator trains one GRPO step and keeps it only if a held-out gate passes (gain > 0, z > 1, ≥100 tasks). [PRIMARY] — [AffineFoundation/affine](https://github.com/AffineFoundation/affine)

### Inferences
- The consensus controls, ranked by how often they appear:
  1. proxy-only network access, with direct HTTP libraries banned;
  2. a model allowlist;
  3. a per-run dollar cap, with a hard failure at the cap;
  4. provider logging disabled, or keys kept away from the sandbox;
  5. static anti-hardcoding and similarity checks;
  6. cooldowns and burns per upload.

  No precedent was found that controls temperature or seeds. Every operator treats LLM nondeterminism as part of the score noise.
- Why provider logging must be off (my reading; neither ORO nor Ridges states the reason): when miners bring their own provider account, the hidden test items pass through an account the miner controls. Logging would let a miner harvest the hidden set. ORO's "race inputs stay private" rule points the same way.

  For Winnow's hidden benign/malicious skills this is the decisive argument. The choice is either a validator-hosted model, or a platform-held key with logging off.
- Dollar caps turn cost into a hidden scoring lever, and they fail abruptly (ORO: 55 of 180 tasks lost). The race distribution can differ from qualifying, so a cap tuned in qualifying can bite only in the race.

  A *token* cap per skill on a fixed local model would be more predictable than a dollar cap on miner-chosen APIs. That is an inference, and it fits section 7 of the design doc.
- Where LLMs enter *judging* (Harnyx pairwise judge, Apex and RedTeam LLM reviews, SOMA manual review), the recorded problems are lotteries and opaque bans. Winnow's design of deterministic labels with no LLM judge avoids this class of problem. Allowing LLMs *inside miner code* does not require an LLM judge.

### Gaps
- **No subnet was found where validators host a local open model that miner code must use.** Every case found uses a proxied commercial API (OpenRouter, Chutes, Targon) or validator-proxied tools. Validator GPU cost and determinism for that design have no Bittensor precedent.
- Ridges' allowed-model list and production cap value are only on Discord; not read.
- The ORO and Harnyx pages carry no dates; changelogs not read.
- I did not find whether Harnyx's $0.1 per-session budget is the production value.
- I found no public post-mortem from any operator on cost blow-ups. The ORO cap-kill evidence is the user's own record.

## Q4. For a subnet scoring scanners on a hidden set, does allowing LLMs make the competition better or worse?

### Takeaway
The evidence cuts both ways.

LLMs raise the achievable ceiling on the class that matters most for skills. Prose attacks are invisible to rules: static-only F1 is 0.37–0.57 against 0.81–0.93 for hybrid pipelines. A code-only competition may therefore crown a scanner worse than one LLM call.

LLMs also bring four specific risks to a hidden-set competition:
- **score noise**, larger than typical margins;
- **cost as a hidden lever** with hard failures;
- **hidden-set leakage** through miner-held provider accounts;
- **memorisation**: public malicious-skill corpora and registry verdicts end up in model weights.

The precedent-backed compromise is a fixed, validator-controlled model behind a token cap, judging evidence rather than raw text, with deterministic scoring. A code-only phase comes first to measure the noise floor.

### Cited Findings

**For allowing LLMs (better ceiling)**
- Static-only skill scanners score F1 0.373 (Cisco) and 0.567 (SkillSpector) on MalSkillBench. The evidence-grounded small model scores 0.905, and 0.807 on wild MASB. [PREPRINT] — [arXiv 2609.36879v1](https://arxiv.org/html/2609.36879v1)
- SkillSieve: static only F1 0.509 / FPR 0.316; full hybrid 0.929 / 0.015. [PREPRINT] — [arXiv 2604.06550v3](https://arxiv.org/html/2604.06550v3)
- The design doc cites frontier LLM 81% against static 32% (small sample, secondary). [PRIOR] — `design/DESIGN_KO.md` §7
- Prose attacks (instruction override 63.3%, goal hijack 68.9%) were the hardest to make manifest even dynamically, and rules cannot express them at all. [PRIOR] — [MalSkillBench](https://arxiv.org/html/2606.07131v2)
- Distilling attacks into a Qwen2.5-Coder-7B scanner caught 88.2% of the hardest 76 cases, where open-source and commercial scanners caught 2–17%. [PRIOR] — [SkillMutator](https://arxiv.org/abs/2606.14154)

**Against, or needing controls (reproducibility, cost, gaming, memorisation)**
- Nondeterminism: 80 unique outputs in 1,000 runs at temperature 0. [PRIMARY] — [Thinking Machines](https://thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/)
- Skill-scanner verdicts flipped on 57–64% of wild samples across 3 runs. [PRIOR] — [arXiv 2611.30913](https://arxiv.org/html/2611.30913v1)
- Renaming identifiers changed GPT-4 vulnerability verdicts in 17% of cases. [PEER] — [arXiv 2312.12575](https://arxiv.org/abs/2312.12575v2)
- Memorisation of public benchmarks: on 2026-02-23 OpenAI stopped reporting SWE-bench Verified. It said gains "track training-time exposure" rather than ability, and that frontier models could reproduce reference solutions. [PRIMARY] — [OpenAI](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)
  - A single secondary mention says OpenAI retracted its SWE-bench Pro recommendation in 2026-07. [UNVERIFIED, one arXiv mention seen through a search summary] — [arXiv 2610.11424](https://arxiv.org/pdf/2610.11424)
- Train-on-public, test-on-new-source collapses even without LLMs: TF-IDF macro-F1 dropped from 0.88–0.93 to 0.653–0.665, with benign FPR 62.4%. [PRIOR] — [MaliciousSkillBench](https://arxiv.org/html/2608.19901v1)
- Provider refusals change verdicts by vendor. Claude refused every mode in JFrog's test, while ChatGPT and DeepSeek flagged the sample correctly. So "which model the miner picked" can decide a test item. [VENDOR research] — [JFrog](https://research.jfrog.com/post/prompt-injection-vs-scanners/)
- Bittensor experience: cost caps zero tasks (ORO: 55 of 180 lost); operators need cap-evasion, logging and hardcoding rules (ORO, Ridges); LLM or manual review gates act as lotteries (SN67, SN114). See Q3 for sources: [ORO inference providers](https://oroagents.com/docs/miners/inference-providers); [ORO code requirements](https://oroagents.com/docs/miners/code-requirements); [ridges docs/sandbox.md](https://github.com/ridgesai/ridges/blob/main/docs/sandbox.md); [LOCAL] notes listed in Q3.

### Inferences
- **Rough cost arithmetic (my own calculation, not measured):** at SkillLite's 19–28 s per skill on one A6000, 20 miners × 1,000 hidden skills ≈ 20,000 scanner runs ≈ **~140 GPU-hours per round** if every miner sends every skill to the model.

  At SkillSieve's ~14% escalation it is ~20 GPU-hours. Batched serving of a fixed model would cut wall time further, but SkillLite's latency includes multiple agentic calls.

  This is why "token cap per skill" plus "static triage inside the miner's code" matters. It also suggests capping *total* tokens per round, not only per skill.
- **Fairness:** if miners may pick any API model, the competition partly measures model choice and spend. Copying is also trivial: the same prompt with a better model. A fixed model makes the scanner *code* (evidence extraction, triage, prompt, arbiter) the thing being ranked. That matches SOMA's fixed-model approach [LOCAL] and section 7 of the design doc.
- **Leakage:** a fixed validator-hosted model or a platform-held key with logging off is required. Miner-held keys would route the hidden benign/malicious skills through miner-visible logs (Q3 inference).
- **Memorisation:** a fixed *open* model trained before the round cannot have seen post-deadline registry items. That favours the design's "only skills published after the deadline" rule. Public malicious-skill corpora (MASB, MalSkillBench) are likely in model training data, so they must not be the scored set (inference).
- **Noise:** with a nondeterministic model in the loop, the margin needed to dethrone must be set from measured repeat-run variance on the hidden set. Alternatively, the validator can pin batch-invariant inference, at ~1.6–2× slower serving per Thinking Machines' Qwen3-8B numbers, or cache verdicts by (skill hash, miner hash).
- **Build-order answer (synthesis):**
  1. Finish the algorithmic engine (chaining + scoring) and a frozen labelled evaluation harness now. Every product precedent did this first, and it is also the validator's core.
  2. Make the engine's output a structured evidence record with IDs. That is the input a later small model needs (SkillLite 0.071 → 0.807 with evidence).
  3. Then add an LLM only on the escalated ambiguous band and on the prose-attack class, with fail-closed handling of refusals and injection-as-signal.
  4. For the subnet, the evidence favours launching with LLM access *allowed but fixed*: validator-hosted open model, per-skill and per-round token caps, no network, deterministic scoring.

  A first code-only window to establish the no-LLM baseline and the noise floor is optional but cheap. This is synthesis, not a sourced fact.

### Gaps
- No subnet or benchmark compares the same hidden-set competition with and without LLM access. The "better or worse" judgment is inferred from components.
- No measurement of validator GPU cost for a fixed small model on skills at subnet scale. The figure above is arithmetic on SkillLite's per-skill latency, and it has not been tested.
- No source on whether open small models (Gemma4 e4b, Qwen3.5-9B) have memorised specific public malicious-skill samples. This could be tested by checking whether a model completes known sample text verbatim.
- No evidence found on whether batch-invariant serving is practical for a Bittensor validator fleet, or on how much score variance remains when it is used.
