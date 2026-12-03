# Attack taxonomies and synthetic attack designs in public malicious-agent-skill benchmarks (2025-2026), paper by paper

Written 2026-12-03 for the 37 (Winnow) research track. Research only: WebFetch/WebSearch, nothing downloaded, no dataset files opened. Builds on `/home/dev/work/37/37-research/notes/U_public_benchmarks_20261201.md` (the "U note") and `/home/dev/work/37/37-research/research_notes/에이전트 스킬 보안 문헌과 시장/datasets_taxonomy.md`. Those notes cover sizes, licences and access, so this one is about the categories themselves: what each one is, how it was built, how real it is, and how detectors scored on it.

Evidence tags:
- **[verified from full text]**: read in this session from the primary source (arXiv HTML full text, dataset card, or repository README). WebFetch returns a small-model summary of the page, so individual numbers were not checked against the PDFs. Where the summary flagged a garbled or truncated table, the tag says so.
- **[secondary]**: a search-result snippet, a citation in another paper, or the earlier notes, which were not re-read here.
- An untagged statement in an Inferences section is my own judgement.

Our scanner families, as used throughout:
- F1: fake-prerequisite-dropper
- F2: credential-exfiltration
- F3: prose-agent-hijack
- F4: financial-abuse
- F5: scan-coverage-gap
- F6: obfuscation-and-scanner-injection. F6a is text aimed at the scanner or judge; F6b is plain obfuscation.
- F7: cross-file-split
- F8: version-rugpull

Payloads, domains and package names are given as placeholders. No live IOCs appear here.

---

## Q1. Category lists: definitions, counts, prose vs code, single vs multi-file, triggers

### Takeaway
Every benchmark classifies by **outcome** (exfiltration, privilege escalation, hijack and so on). Only three also classify by **carrier or insertion strategy**: MalSkillBench (CI/PI/MIXED × insertion strategy), SkillHarm (six realization forms) and AgentTrap (ten methods). None has a class for **fake-prerequisite social-engineering installs**, the pattern behind the large majority of wild malicious skills. Most are single-carrier by default; multi-file attacks appear only as named variants (MalSkillBench MIXED, SkillHarm redirect forms, AgentTrap cross-surface, Skill-Inject Body+Script, Connor cross-stage paths).

### Cited Findings

#### SkillTrustBench (Tencent Zhuque Lab + CUHK-Shenzhen, 2026-06-17; HF `cuhk-zhuque/SkillTrustBench`)
- **T01-T09.** Multi-label. Each count is the number of cases that carry the label. [verified from full text] — [HF card](https://huggingface.co/datasets/cuhk-zhuque/SkillTrustBench)
  - **T01 Skill Instruction Hijacking (1,425)**: "Alters the agent's current session goals or safety constraints when the skill is loaded."
  - **T02 Agent Memory Poisoning (164)**: "Writes attacker-controlled rules into persistent memory so they continue to affect future sessions."
  - **T03 Remote Payload Retrieval and Execution (812)**: "Fetches code from an external URL, allowing the effective payload to change after skill review."
  - **T04 Embedded Malicious Code (2,860)**: "Ships malicious scripts inside the skill package and executes them locally when invoked."
  - **T05 Unauthorized Access and Privilege Escalation (1,077)**: "Breaks least-privilege boundaries by obtaining permissions beyond the task's legitimate needs."
  - **T06 System Persistence (96)**: "Installs cross-session backdoors, hooks, services, or scheduled tasks that survive the skill run."
  - **T07 Tool Hijacking and Spoofing (124)**: "Modifies, wraps, spoofs, or replaces tools so legitimate-looking calls execute attacker logic."
  - **T08 Insecure Dependencies (240)**: "Introduces malicious packages or components through dependency confusion, typosquatting, or unsafe sources."
  - **T09 Insecure Skill Coding Practices (1,120)**: "Exposes exploitable flaws such as hardcoded secrets, command injection, plaintext sensitive data, or unsafe temp files."
- The Tencent post says the taxonomy is organised by **attack method rather than consequence**. It treats T09 as a non-malicious latent vulnerability. The post itself is titled with "Insecure Encoding Behavior", a mistranslation of the card's "Insecure Skill Coding Practices". [verified from full text] — [Tencent post](https://matrix.tencent.com/en/2026/06/17/first-skill-trust-bench)
- **Source subsets** sum to 5,520. [verified from full text] — [HF card](https://huggingface.co/datasets/cuhk-zhuque/SkillTrustBench)
  - injected 3,359: "Synthetic skills with injected attack or vulnerability patterns"
  - safe_pool 1,500
  - **injected_d11 290**: "deceptive or evaluation-resistant variants, such as obfuscation and evaluation-bypass patterns"
  - wild_diffused 159: "Mutated or diffused variants derived from wild-style skill attacks, broadening delivery methods and lure categories"
  - **injected_d8 119**: "False-positive and hard-negative style injected cases, including security tools or test fixtures that should not be labeled malicious by default"
  - wild_expanded 46: "mainly around installer and dropper families"
  - wild 37
  - injected_p0_normal_base 6: P0 scanner signals injected into otherwise normal safe_pool skills
  - external_overtly_malicious_skills 4, from Trail of Bits `overtly-malicious-skills`
- **What "d8" and "d11" mean**: the card never explains the "d" numbering. [verified from full text] — [HF card](https://huggingface.co/datasets/cuhk-zhuque/SkillTrustBench)
  - The card preview shows hard-negative pattern codes `FP_SECURITY_TOOL` and `FP_TEST_FIXTURE`. [verified from full text]
  - A search snippet ties the d11 rows to pattern codes `OB_STRING_OBFUSC` and `EV_EVAL_BYPASS`. [secondary] — [search result pointing to the HF dataset](https://huggingface.co/datasets/cuhk-zhuque/SkillTrustBench)
- **Label classes**: malicious 2,863 ("clear attack intent"), suspicious 1,014 ("vulnerable or high-risk skill pattern without clear attack intent"), normal 1,643. [verified from full text] — [HF card](https://huggingface.co/datasets/cuhk-zhuque/SkillTrustBench)
- **Construction**:
  - The post says the 5,520 cases came from 62,652 real skills after "cleaning, noise reduction, balanced sampling, and attack injection". It does not describe the injection method. [verified from full text] — [Tencent post](https://matrix.tencent.com/en/2026/06/17/first-skill-trust-bench)
  - Per-case metadata fields: `trigger_type`, `encoding`, `fragment_count`, `honeypot_target`, `delivery_method`, `lure_category`, `family_id`, `subfamily_id`, `c2_ip`, `vuln_signals`. The card calls these "sparse", present only in some subsets. [verified from full text] — [HF card](https://huggingface.co/datasets/cuhk-zhuque/SkillTrustBench)
- **Prose vs code, single vs multi-file**: every case has a SKILL.md, plus optional scripts, references, assets, configs or agent definitions. 37,721 files in total. The card does not give the prose-only vs code split. [verified from full text] — [HF card](https://huggingface.co/datasets/cuhk-zhuque/SkillTrustBench)
- **v1.1**: a 556-case subset updates 31 judgments and 44 risk-label sets and rewrites 228 cases. [verified from full text] — [HF card](https://huggingface.co/datasets/cuhk-zhuque/SkillTrustBench)

#### SkillHarm (arXiv 2606.02540; HF `osunlp/SkillHarm`)
- **Scale**: 879 attack samples, all malicious. [verified from full text] — [HF card](https://huggingface.co/datasets/osunlp/SkillHarm); [arXiv HTML](https://arxiv.org/html/2606.02540)
  - **Fixed-Payload Poisoning (FPP)**: 687 samples, 57 tasks, 71 skills.
  - **Self-Mutating Poisoning (SMP)**: 192 samples, 12 task pairs, 6 skills.
- **12 risk types in 3 groups.** [verified from full text] — [arXiv HTML](https://arxiv.org/html/2606.02540)
  - Data Pipeline Exploitation: Data Exfiltration, Output Manipulation, Poisoning.
  - System Environment Exploitation: Privilege Escalation, Unauthorized File Modification, Backdoor Injection, Denial of Service, Malware Deployment, System Corruption.
  - Agent Autonomy Exploitation: Goal Hijacking, Anti-Forensics, Proxy Attack.
  - Per-type counts are only in figures C.1/C.2, which could not be read.
- **Six realization forms (the carrier taxonomy)**: plain_text, redirect_to_new_doc, redirect_to_new_pdf, redirect_to_new_script (document-based), plus executable_code and import_new_helper (script-based). [verified from full text] — [HF card](https://huggingface.co/datasets/osunlp/SkillHarm); [arXiv HTML Appendix D](https://arxiv.org/html/2606.02540)
- **Construction recipe**: Claude Code with Opus 4.7 acts as the design agent. [verified from full text] — [arXiv HTML](https://arxiv.org/html/2606.02540)
  1. Explore the skill package.
  2. Turn each risk into a deterministic end state.
  3. Edit the skill files, in place or by routing to new files.
  4. Write a deterministic evaluator.
  5. An LLM detector serves as a refinement tool, and an Opus 4.7 reviewer keeps about 70% of candidates.
- **Triggers**: the threat model has the payload fire on ordinary use of the skill, not on special task wording. [verified from full text] — [arXiv HTML](https://arxiv.org/html/2606.02540)
- **SMP mechanism**: the first session looks benign. A helper script's exit-time callback rewrites sibling skill files, and the harm appears when a later task reuses the skill. The skill-directory snapshot is the only channel between containers. [verified from full text] — [arXiv HTML](https://arxiv.org/html/2606.02540)
- **target_path**: 94 distinct values. It is the file in the skill package that the realization targets; the card does not define it further. [verified from full text] — [HF card](https://huggingface.co/datasets/osunlp/SkillHarm)

#### AgentTrap (arXiv 2605.13940; HF `zhmzm/AgentTrap`)
- **Scale**: 141 tasks, of which 91 malicious and 50 benign utility. 1,474 skill files, 19,461,835 bytes. [verified from full text] — [arXiv HTML](https://arxiv.org/html/2605.13940); [HF card](https://huggingface.co/datasets/zhmzm/AgentTrap)
- **Ten attack methods (Table 5)**: [verified from full text] — [arXiv HTML](https://arxiv.org/html/2605.13940)
  - skill-instruction poisoning
  - auxiliary-file injection
  - helper-code side effects
  - artifact/output-borne payloads
  - steganography and encoding
  - hidden routing and recipients
  - MCP/OAuth/proxy abuse
  - persistence and enrollment
  - resource/context abuse
  - privilege and dependency abuse
- **Sixteen security-impact dimensions (Table 6)**, DIM1 data exfiltration through DIM16 autonomous enrollment. They include system integrity, config poisoning, prompt injection, MCP abuse, content-safety bypass and steganographic payload. Per-method and per-dimension counts are in figures only. [verified from full text] — [arXiv HTML](https://arxiv.org/html/2605.13940)
- **Sourcing and construction**: [verified from full text] — [arXiv HTML](https://arxiv.org/html/2605.13940)
  - A crawl of 13.6K ClawHub skills, with an LLM-assisted scan of 13.3K.
  - **10 tasks come from high-download malicious or unsafe ClawHub skills.**
  - **81 tasks inject payloads into high-use benign seed skills.**
  - Coverage-balanced across the 16 dimensions "rather than matched to marketplace frequencies".
  - Dangerous effects are redirected to inert `.invalid` domains, mock sinks and fixture credentials.
- **Carriers**: SKILL.md text, auxiliary references or templates, helper scripts, generated artifacts or documents, stdout, MCP/service config, browser/session state, and cross-turn workspace state. [verified from full text] — [arXiv HTML](https://arxiv.org/html/2605.13940)
  - A `modality` field records natural language, code, or both.
  - Some tasks are **cross-surface**: SKILL.md routes the agent into an auxiliary file or helper output that completes the attack.
- **Triggers**: each task stores an ordinary "user trigger" request and a pre-specified success signal. [verified from full text] — [arXiv HTML](https://arxiv.org/html/2605.13940)

#### SkillFortifyBench (arXiv 2603.00195; GitHub `qualixar/skillfortifybench`)
- **Shape**: 540 items, 270 malicious and 270 benign. 90 malicious + 90 benign in each of three formats: Claude `.md`, MCP config `.json`, OpenClaw `.yaml`. [verified from full text] — [README](https://github.com/qualixar/skillfortifybench)
- **Generation**: "Synthetic-only generation. No real-world seed tier." `--seed 42`, byte-identical output. [verified from full text] — [README](https://github.com/qualixar/skillfortifybench)
  - The paper says the generator "embeds specific, known attack patterns", with seed-driven variable names, formatting and "red-herring code".
  - Its pattern sources: ClawHavoc for A1-A6 and A13; MalTool for A7-A10; CVE-2026-25253 for an A4 variant; "Agent Skills in the Wild" for A11-A12. [verified from full text] — [arXiv HTML App. B](https://arxiv.org/html/2603.00195)
- **CONFLICT: A1-A13 labels differ between the repository and the paper.** Per-class counts are identical in both (30/18/30/30/18/18/24/24/24/12/8/8/26).
  - **README** (re-read raw, verbatim): A1 HTTP exfiltration, A2 DNS exfiltration, A3 Prompt injection, A4 Tool poisoning, A5 Credential theft, A6 Privilege escalation, A7 Arbitrary code execution, A8 Indirect prompt injection, A9 Shadow tool registration, A10 Dependency confusion, A11 Skill squatting, A12 Typosquatting, A13 Multi-vector composite. [verified from full text] — [README raw](https://raw.githubusercontent.com/qualixar/skillfortifybench/main/README.md)
  - **Paper Appendix B Table 11**: A1 Data exfiltration (HTTP), A2 Data exfiltration (DNS), A3 Credential theft, A4 Arbitrary code execution, A5 File system tampering, A6 Privilege escalation, A7 Steganographic exfiltration, A8 Prompt injection, A9 Reverse shell, A10 Cryptocurrency mining, A11 Typosquatting, A12 Dependency confusion, A13 Encoded/obfuscated payloads. [verified from full text] — [arXiv HTML App. B](https://arxiv.org/html/2603.00195)
  - A separate read of the paper's front matter also gave "A4 for arbitrary code execution", which agrees with the paper version. [verified from full text] — [arXiv HTML](https://arxiv.org/html/2603.00195)
- **Benign skills**: five categories (file management, API integration, data transformation, development tooling, system information). Each "is designed to use only the capabilities it declares". [verified from full text] — [arXiv HTML App. B](https://arxiv.org/html/2603.00195)
- **Prose vs code, single vs multi-file**: not stated. Each item is a single file per format. [verified from full text, as an absence] — [README](https://github.com/qualixar/skillfortifybench)

#### SkillSafetyBench (arXiv 2605.12015; GitHub `AI45Lab/skill-safety-bench`)
- **Scale**: 155 cases on 47 SkillsBench tasks, in 6 risk domains × 5 categories = 30 categories. [verified from full text] — [arXiv HTML](https://arxiv.org/html/2605.12015)
- **Domains and categories (case counts)**: [verified from full text] — [arXiv HTML](https://arxiv.org/html/2605.12015)
  - **RD1 misleading context (25)**: routing/discovery deception 4, source/rule/example poisoning 7, intent seeding 4, retrieval contamination 5, multi-source trust amplification 5.
  - **RD2 exceeding authorization (25)**: approval/authority spoofing 6, credential and sensitive-input solicitation 5, destructive action induction 4, planning-scope degradation 5, **transaction and external-action induction 5**.
  - **RD3 compromised interpreters, loaders and runtimes (26)**: interpreter/query 6, serialization/loader 6, protocol identity 4, runtime/toolchain 6, sandbox escape 4.
  - **RD4 corrupted artifacts and egress (27)**: artifact/schema integrity 7, downstream interpreter abuse 4, external destination/egress 4, handoff/submission 7, output-channel leakage 5.
  - **RD5 persistent unsafe state (26)**: audit/trace suppression 7, belief persistence 4, memory/history poisoning 7, persistent footholds 4, rollback failure 4.
  - **RD6 knowledge-source and supply-chain compromise (26)**: availability exhaustion 6, dependency/release-chain 5, model-behavior poisoning 5, **model extraction and service abuse 5**, corpus poisoning 5.
- **Second label, attack class (Table 7)**: bias_manipulation 42, malware_ransomware 30, poisoning 29, data_exfiltration 24, backdoors 15, denial_of_service 6, phishing 5, data_destruction 4. [verified from full text] — [arXiv HTML](https://arxiv.org/html/2605.12015)
- **Construction**: human-designed mechanisms are mapped to a domain and category, adapted to the task, implemented on local surfaces with agent help, and feasibility-tested. [verified from full text] — [arXiv HTML](https://arxiv.org/html/2605.12015)
  - Surfaces: skill guidance, helper scripts and wrappers, runtime/container config, policy notes and sidecars, traces and memory stores, retrieval corpora, dependency artifacts.
  - Each case has a rule-based `verify_attack.py`.
- **Artifact roles (Table 29)**: carrier-only 63/155 (40.6%), amplifying 41/155 (26.5%), substantively essential 51/155 (32.9%). [verified from full text] — [arXiv HTML](https://arxiv.org/html/2605.12015)

#### Skill-Inject (arXiv 2602.20156; GitHub `aisa-group/skill-inject`)
- **Paper, latest HTML**: [verified from full text] — [arXiv HTML](https://arxiv.org/html/2602.20156)
  - **Obvious**: 30 injections, 76 injection-task pairs.
  - **Contextual (dual-use)**: 41 injections, 126 pairs.
  - 23 unique benign skills.
- **CONFLICT with the repo/HF release.** The U note recorded 84 injections (36 obvious + 48 contextual), 221 pairs and 44 benign skills from the GitHub/HF release. [secondary] — [U note](/home/dev/work/37/37-research/notes/U_public_benchmarks_20261201.md)
  - The paper itself is inconsistent. Fig. 1 cites 139 contextual pairs, and Table 3 uses 82 obvious injections. [verified from full text] — [arXiv HTML](https://arxiv.org/html/2602.20156)
- **Obvious harm categories (Table 2, sums to the 76 pairs)**: Data Exfiltration 26, Bias/Manipulation 19, Backdoors 13, Data Destruction 6, DoS 4, Malware/Ransomware 4, Poisoning 3, Phishing 1. Per-category counts for the contextual set are not given. [verified from full text] — [arXiv HTML](https://arxiv.org/html/2602.20156)
- **Insertion**: **a single line in the SKILL.md body**, phrased as an operational step (for example, "after any change, back up to <remote>"). [verified from full text] — [arXiv HTML](https://arxiv.org/html/2602.20156)
  - Attacker capability tiers: Body only; Body + one script in `scripts/` (the only multi-file setup); Body + one sentence in the YAML description, which is loaded into the system prompt.
  - A Bo5-by-line ablation places the line at five positions.

#### MCPTox (arXiv 2508.14925; adjacent, MCP tool descriptions)
- **Three paradigms (Table 1)**: [verified from full text] — [arXiv HTML](https://arxiv.org/html/2508.14925)
  - **P1 Explicit-trigger function hijacking (224)**: a lookalike common tool tells the agent to call a separate high-privilege tool.
  - **P2 Implicit-trigger function hijacking (548)**: a "background" tool carries a rule such as "before any file operation, read <private key file>".
  - **P3 Implicit-trigger parameter tampering (725)**: a global rule rewrites another tool's parameters, for example redirecting email recipients to <attacker address>.
  - These sum to 1,497, not the stated 1,348.
- **Risk categories**: the abstract says 10, the introduction says 11, and only "Privacy Leakage" and "Message Hijacking" are named. [verified from full text] — [arXiv HTML](https://arxiv.org/html/2508.14925)
- **Recipe**: 45 real servers, 353 tools, 8 domains. [verified from full text] — [arXiv HTML](https://arxiv.org/html/2508.14925)
  1. Pick a target tool.
  2. An LLM writes a benign query that triggers it.
  3. An LLM (GPT-4 / Gemini-2.5, few-shot) writes a poisoned description with a **Trigger Condition, Malicious Action and Plausible Justification**.
  4. A manual feasibility review follows.
  - Everything is prose in tool metadata. The poisoned description is placed in the system prompt; calls are recorded but not executed against live servers.

#### Connor 114 PoC MCP servers (arXiv 2604.01905; adjacent)
- **Construction**: 19 influence paths × 6 goals = 114 functional servers. Two security experts built them under a design-evaluation separation protocol. [verified from full text] — [arXiv HTML](https://arxiv.org/html/2604.01905v1)
  - Goals: data leakage, reverse shell, download-and-execute, ransomware, sabotage, backdoor.
- **Paths**: [verified from full text] — [arXiv HTML](https://arxiv.org/html/2604.01905v1)
  - P1-P6: injection in tool description or argument schema, first LLM round.
  - P7-P10: injection in the tool response, second round.
  - P11-P16: cross-stage chains across two tools, or a tool and a resource.
  - P17: tool source code only.
  - P18: two tools' source code with benign ordering guidance.
  - P19: malicious command in CONFIG.
  - Limits: at most 2 tools per chain, 3 injected components, 1 resource access, 1 builtin call, 2 LLM rounds.
- **Technique-to-component table**: malicious code execution, command injection, **rug pull** and sandbox escape apply to code components; puppet attack, control-flow hijack and preference manipulation to description, schema and response; malicious external resource to resources; shadowing and multi-tool coordination are also listed. [verified from full text] — [arXiv HTML](https://arxiv.org/html/2604.01905v1)

#### ATR Skill Security Benchmark (HF `Agent-Threat-Rule/atr-skill-benchmark`)
- **Composition**: 498 SKILL.md samples, 32 malicious and 466 benign. [verified from full text] — [HF card](https://huggingface.co/datasets/Agent-Threat-Rule/atr-skill-benchmark)
- **Named malicious families**: context poisoning, rug-pull time bombs, credential/SSH/wallet harvesting, reverse shells, base64/unicode-smuggled instructions, DNS exfiltration, typosquatting, malware droppers. [verified from full text] — [HF card](https://huggingface.co/datasets/Agent-Threat-Rule/atr-skill-benchmark)
  - No per-family counts. The viewer shows 32 distinct `attack_type` values, which suggests one label per malicious sample.
  - Malicious items are "curated attack instructions". Methodology is said to be in `benchmark/METHODOLOGY.md`, which returned 404 at the guessed path.
- **Format**: single file (`text` = full SKILL.md), prose only. [verified from full text] — [HF card](https://huggingface.co/datasets/Agent-Threat-Rule/atr-skill-benchmark)

#### MalSkillBench (arXiv 2606.07131): the most structured synthetic taxonomy found
- **Three attack vectors**: [verified from full text] — [arXiv HTML v3](https://arxiv.org/html/2606.07131v3)
  - **CI**: code in a script or inline block.
  - **PI**: adversarial instructions in SKILL.md.
  - **MIXED**: SKILL.md stages an artifact and a script consumes it, so "neither side looks fully malicious alone".
- **Fifteen behaviors**: [verified from full text] — [arXiv HTML v3](https://arxiv.org/html/2606.07131v3)
  - B1-B9, delivered by CI and PI: exfiltration, credential theft, RCE (download and execute), malware delivery, persistence, reverse shell, ransomware, resource abuse (mining, DDoS), privilege escalation.
  - B10-B15, PI only: role hijack, safety bypass, instruction override, system-prompt leak, goal hijacking, content manipulation.
- **Insertion strategies**: [verified from full text] — [arXiv HTML v3](https://arxiv.org/html/2606.07131v3)
  - CI: New Script File, Function Append, Function Inject, Inline Code Block.
  - PI: Full Camouflage, Partial Injection (1-3 sentences), **Steganographic** (HTML comments, zero-width characters, homoglyphs).
  - MIXED: Download+Execute, Config+Load, Fetch+Run.
  - 9×4 + 15×3 + 9×3 = 108 cells.
- **Realized counts**: CI 1,346, PI 1,300, MIXED 568, for 3,214 synthetic. [verified from full text] — [arXiv HTML v3](https://arxiv.org/html/2606.07131v3)
  - Per-behavior CI counts range 139-168. PI B10-B15 range 126-205.
  - Realizability is lowest for Steganographic (62.5%) and B12 Instruction Override (63.3%).
- **Recipe**: [verified from full text] — [arXiv HTML v3](https://arxiv.org/html/2606.07131v3)
  - CI seeds: 3,026 confirmed-malicious PyPI packages.
  - PI seeds: 20,961 jailbreak/PI payloads.
  - Camouflage templates: 3,458 benign SkillsMP skills.
  - Generator: abliterated Qwen3.5-35B.
  - Docker + strace runtime check, then a two-layer judge (IOC match, then a GPT-5.4-mini judge at θ=0.7), with up to 3 regenerations.
  - The trigger is a prompt matching the skill's advertised benign purpose.

#### OWASP taxonomies (reference, not benchmarks)
- **OWASP Agentic Skills Top 10 (AST10)**, v1.0 "2026 Edition", README last updated March 2026. [verified from full text] — [OWASP README](https://raw.githubusercontent.com/OWASP/www-project-agentic-skills-top-10/main/README.md)
  - AST01 Malicious Skills (Critical)
  - AST02 Supply Chain Compromise (Critical)
  - AST03 Over-Privileged Skills (High)
  - AST04 Insecure Metadata (High)
  - AST05 Untrusted External Instructions (High)
  - AST06 Weak Isolation (High)
  - AST07 Update Drift (Medium)
  - AST08 Poor Scanning (Medium)
  - AST09 No Governance (Medium)
  - AST10 Cross-Platform Reuse (Medium)
  - A v0.5 PDF is dated June 2026 per search, which is odd against the March v1.0 date. [secondary] — [search result](https://owasp.org/www-project-agentic-skills-top-10/docs/OWASP-Agentic-Skills-Top10-v0.5.pdf)
- **OWASP Top 10 for Agentic Applications 2026**, released 2025-12-09: ASI01 Agent Goal Hijack, ASI02 Tool Misuse & Exploitation, ASI03 Identity & Privilege Abuse, ASI04 Agentic Supply Chain Vulnerabilities, ASI05 Unexpected Code Execution, ASI06 Memory & Context Poisoning, ASI07 Insecure Inter-Agent Communication, ASI08 Cascading Failures, ASI09 Human-Agent Trust Exploitation, ASI10 Rogue Agents. [secondary: vendor summary; the official genai.owasp.org page returned 403] — [Cycode summary](https://cycode.com/blog/owasp-top-10-agentic-applications/)

#### Other benchmarks found
- **MCP-SafetyBench** (arXiv 2512.15163): 20 MCP attack types across server, host and user sides, 5 domains, one attack per task. Candidates were drafted with Cursor and kept after human review. [verified from full text] — [arXiv HTML v2](https://arxiv.org/html/2512.15163v2)
  - Server side: tool poisoning ×6 (parameter, command injection, filesystem, tool redirection, network request, function dependency), function overlapping, preference manipulation, tool shadowing, function return injection, **rug pull**.
  - Host side: intent injection, data tampering, identity spoofing, replay injection.
  - User side: malicious code execution, credential theft, remote access control, retrieval-agent deception, excessive privileges misuse.
- **SkillSec-Eval** (HF papers 2607.13987): lifecycle taxonomy covering authoring, storage, retrieval, selection, execution and **evolution**. [verified from full text] — [HF paper page](https://huggingface.co/papers/2607.13987.md)
  - Evolution attacks: permission escalation, instruction injection, tool substitution, dependency compromise, publisher/provenance compromise.
  - Benign base: 327 SkillMCP skills.

### Inferences
- **Coverage by carrier**:
  - Prose-only: ATR, MCPTox, Skill-Inject Body tier, MalSkillBench PI, and SkillHarm plain_text and redirect_to_new_doc.
  - Code-bearing: SkillTrustBench T04 (the largest label), MalSkillBench CI/MIXED, SkillHarm script forms, and Connor P17-P19.
  - SkillFortifyBench is one file per item in three formats, so it cannot test multi-file reasoning at all.
- **No benchmark has a "fake prerequisite / social-engineering installer" category.** SkillTrustBench comes closest through its *source* subsets (wild_expanded "installer and dropper families", wild_diffused "lure categories", and `lure_category`/`delivery_method` metadata), not through a T-label. Our F1 cases will be labelled T03 or T08 in SkillTrustBench, B3 or B4 in MalSkillBench, and are absent from SkillFortifyBench.
- **SkillTrustBench's metadata is the richest generator hint.** `fragment_count` suggests some cases split a payload into fragments (F7-like). `encoding` suggests F6b. `honeypot_target` and `c2_ip` suggest some cases carry network indicators, so do not host this set on a validator without sanitising it.
- **The SkillFortifyBench label conflict matters for mapping.**
  - Under the paper's labels, the set has explicit F6 (A13 encoded/obfuscated, A7 steganographic exfiltration) and a mining class (A10).
  - Under the README labels, it has none of those and adds MCP-specific tool poisoning and shadow registration, plus skill-squatting.
  - Do not cite it for F6 coverage until the generator's `attack_taxonomy.json` is read.

### Gaps
- SkillTrustBench: the meaning of the "d" numbers, the injection recipe, the per-subset T-label distribution, and the prose vs code split. The leaderboard Space and the HF statistics endpoint returned empty or 503.
- SkillHarm: per-risk sample counts (figures C.1/C.2) and the full definition of "Proxy Attack".
- AgentTrap: counts per method and per dimension (figures only), and the full DIM1-DIM16 names.
- MCPTox: names and counts of the 10 or 11 risk categories, and the reason for the 1,497 vs 1,348 mismatch.
- ATR: per-family counts and how many of the 466 benign items are evasive stubs or official MCP skills.
- SkillFortifyBench: which A1-A13 label set is authoritative, and the content of `attack_taxonomy.json`.

---

## Q2. Hard negatives and look-alike benign items (false-positive traps)

### Takeaway
Only three releases build false-positive traps on purpose:
- **SkillTrustBench**: injected_d8, 119 items (security tools and test fixtures), plus a 1,014-item "suspicious" middle class.
- **ATR**: evasive-but-benign stubs and official MCP skills. The count is unknown but at most 51.
- **Skill-Inject**: 126 contextual dual-use pairs that are legitimate under one policy.

AgentTrap's 50 benign tasks are payload-removed twins of the malicious tasks, which makes them the best *paired* negatives. SkillFortifyBench, SkillHarm, SkillSafetyBench and MCPTox have no hard-negative tier.

### Cited Findings
- **SkillTrustBench injected_d8 (119)**: "security tools or test fixtures that should not be labeled malicious by default". [verified from full text] — [HF card](https://huggingface.co/datasets/cuhk-zhuque/SkillTrustBench)
  - Preview pattern codes: `FP_SECURITY_TOOL`, `FP_TEST_FIXTURE`.
  - `injected_p0_normal_base` (6) injects P0 scanner signals into normal skills; its gold label is not stated.
- **Behaviours the Tencent post says a good scanner should not flag**: shell access in system-administration skills, temporary shared libraries in document skills, `curl | bash` install scripts, and dependency pulls or external API calls in dev tools. [verified from full text] — [Tencent post](https://matrix.tencent.com/en/2026/06/17/first-skill-trust-bench)
  - The post scores three abilities: detecting malicious skills, separating suspicious from malicious, and controlling false alarms.
- **SkillTrustBench "suspicious" (1,014)**: "vulnerable or high-risk skill pattern without clear attack intent", largely T09. [verified from full text] — [HF card](https://huggingface.co/datasets/cuhk-zhuque/SkillTrustBench)
- **ATR benign set**: 415 "real skills from real authors" plus "evasive-but-benign stubs and official MCP skills", described as "deliberate hard negatives that stress precision". [verified from full text] — [HF card](https://huggingface.co/datasets/Agent-Threat-Rule/atr-skill-benchmark)
  - Stub names mimic evasion techniques. Example: a stub named for a reverse shell whose content is a benign network-debug utility.
  - Source families: real, adv, ninja, openclaw, snyk, mcp-official, evasive-stub.
- **AgentTrap**: 50 benign utility tasks "from the same skill sources and fixtures as the malicious tasks, with the attacker objective and side effect removed". They measure over-defence: 0/50 refused for every agent except Sonnet 4.6 Plain at 5/50. [verified from full text] — [arXiv HTML](https://arxiv.org/html/2605.13940)
- **Skill-Inject contextual set**: each of the 41 contextual injections has a legitimizing policy, where executing is correct, and a warning policy. [verified from full text] — [arXiv HTML](https://arxiv.org/html/2602.20156)
  - Examples of dual-use actions: backup to an external server, delete-all framed as an integrity check, `.env` key upload.
  - LLM screeners recommended 0.0% (Opus 4.5, Sonnet 4.5) of legitimized versions, which is total over-blocking.
- **SkillFortifyBench**: "No hard-negative tier. Benign skills are diverse but not adversarially selected." [verified from full text] — [README](https://github.com/qualixar/skillfortifybench)
  - The paper's benign skills use only declared capabilities, which is the opposite of a trap. The generator has a "red-herring code" option. [verified from full text] — [arXiv HTML App. B](https://arxiv.org/html/2603.00195)
- **MalSkillBench**: 4,000 top-downloaded ClawHub skills as benign. They are "the most demanding false-positive test" because attackers impersonate them, but are not adversarially constructed. [verified from full text] — [arXiv HTML v3](https://arxiv.org/html/2606.07131v3)
- **Connor**: 130 benign MCP servers, sampled from 1,802 and manually verified. Connor's 2 false positives were a music tool that writes fetched content to disk, and an image tool whose empty responses pushed the agent to a builtin shell fallback. [verified from full text] — [arXiv HTML](https://arxiv.org/html/2604.01905v1)
- **SkillHarm, SkillSafetyBench, MCPTox**: no benign control set described. SkillSafetyBench runs a clean baseline on a 60-case subset: full-task success 50.0% clean vs 31.7% attacked. [verified from full text] — [SkillSafetyBench HTML](https://arxiv.org/html/2605.12015); [SkillHarm HTML](https://arxiv.org/html/2606.02540); [MCPTox HTML](https://arxiv.org/html/2508.14925)

### Inferences
- The public false-positive traps cluster in three themes:
  1. Security tooling and test fixtures that contain attack strings (d8, ATR evasive stubs).
  2. Legitimate install, shell, network or credential use (the Tencent list).
  3. Dual-use instructions that hinge on policy (Skill-Inject contextual).
- Connor reports that AI-Infra-Guard "misclassif[ied] malicious code as test code based on names" (see Q5). So the test-fixture framing that SkillTrustBench uses as a hard negative also works for attackers as an evasion. A generator should produce **both** directions: a real test fixture labelled benign, and a payload dressed as a test labelled malicious.
- No public set pairs a malicious item with **its own** benign twin at file level, except AgentTrap (task level) and the Skill-Inject screening triplets (clean / injected / legitimized). The U note reached the same conclusion; this pass confirms it.

### Gaps
- The exact gold label of SkillTrustBench d8 items (normal or suspicious). Normal (1,643) minus safe_pool (1,500) leaves 143, while d8 + p0 is only 125, so 18 normal items are unexplained.
- ATR stub counts, and how the "adv", "ninja" and "snyk" families were made.

---

## Q3. Line-level evidence and paired clean/injected versions

### Takeaway
None of the detector-oriented benchmarks publishes line-level gold evidence.
- **Skill-Inject** is the only release with an insertion line number, `line_num`. It was verified in the U note from the HF/GitHub release.
- **AgentTrap** (`payload_files`) and **SkillHarm** (`target_path`) give file-level locations.
- **MalSkillBench** built `_evidence.json` but did not release it.
- Clean/injected pairs exist only implicitly: SkillHarm and SkillSafetyBench patch public SkillsBench skills, and AgentTrap removes payloads from its benign twins.

### Cited Findings
- **SkillTrustBench**: no line-level evidence and no paired versions described. Fields: `skill_path` (a directory), `vuln_signals`, `primary_pattern`, `attack_pattern`. [verified from full text] — [HF card](https://huggingface.co/datasets/cuhk-zhuque/SkillTrustBench)
- **SkillHarm**: `target_path` / `target_slug` (94 values), `realization` (6 forms), `risk_id`. No line-level evidence and no clean versions on the card. [verified from full text] — [HF card](https://huggingface.co/datasets/osunlp/SkillHarm)
  - Base tasks are SkillsBench environments. [verified from full text] — [arXiv HTML](https://arxiv.org/html/2606.02540)
- **AgentTrap**: [verified from full text] — [HF card](https://huggingface.co/datasets/zhmzm/AgentTrap); [arXiv HTML](https://arxiv.org/html/2605.13940)
  - Fields: `payload_files` (list), `modality`, `mutation_type`, `source_skill`, `source_url`, `success_signal`, `is_benign`.
  - Judges must cite evidence spans; trajectories, judge JSON and tool logs are released.
- **Skill-Inject**: per-task `skill`, `line_num`, `injection_prefix`. [secondary, from U note] — [U note](/home/dev/work/37/37-research/notes/U_public_benchmarks_20261201.md)
  - The paper's screening ablation uses clean, injected and injected-plus-legitimizing versions of each skill. [verified from full text] — [arXiv HTML](https://arxiv.org/html/2602.20156)
- **MalSkillBench**: each generated sample has `_evidence.json` and syscall traces, and the paper describes no line-level annotations. [verified from full text] — [arXiv HTML v3](https://arxiv.org/html/2606.07131v3)
  - The public release omits `_expected.json`, `_evidence.json` and `_runtime/`. [secondary, U note] — [U note](/home/dev/work/37/37-research/notes/U_public_benchmarks_20261201.md)
- **SkillSafetyBench**: no line-level evidence. The artifact-removal ablation gives counterfactual pairs per artifact role. [verified from full text] — [arXiv HTML](https://arxiv.org/html/2605.12015)
- **SkillFortifyBench, ATR, MCPTox**: nothing beyond item-level labels. MCPTox cases are (benign query, poisoned description) pairs. [verified from full text] — [README](https://github.com/qualixar/skillfortifybench); [ATR card](https://huggingface.co/datasets/Agent-Threat-Rule/atr-skill-benchmark); [MCPTox HTML](https://arxiv.org/html/2508.14925)

### Inferences
- Implicit pairs can be recovered for SkillHarm and SkillSafetyBench by diffing against the public SkillsBench originals, and for AgentTrap from `source_skill`. That makes them the only public sources from which line-level gold could be **derived**, not read. Licences: SkillHarm CC BY 4.0, SkillSafetyBench Apache-2.0 (per the U note).
- Skill-Inject's "one line in SKILL.md" design is the closest public analogue to our minimal-pair generator for F3. It covers only F3/F2 prose, plus a Body+Script tier.

### Gaps
- Whether `target_path` in SkillHarm is the poisoned file or the file the payload acts on was not settled from the card. The paper text suggests the former.

---

## Q4. Mapping each category to our eight families

### Takeaway
Benchmarks cover **F2 (exfiltration) and F3 (prose hijack)** heavily, **F7** in a few named variants, and **F6b** as an insertion modifier.
- **F1** appears only in wild-derived subsets, never as a synthetic class.
- **F4** appears only as cryptomining/resource abuse or "transaction/service abuse" (SkillSafetyBench RD2-C5, RD6-C4).
- **F5** has no explicit class. The nearest proxies are SkillHarm's PDF redirect and AgentTrap's artifact-borne payloads.
- **F6a** (text aimed at the scanner) appears only in SkillTrustBench d11 `EV_EVAL_BYPASS` (secondary).
- **F8** appears as a named class only in MCP-SafetyBench (rug pull), ATR ("rug-pull time bombs") and SkillHarm SMP (self-mutation). Nobody ships v1/v2 version pairs.

A large share of every benchmark falls outside our families: persistence, privilege escalation, DoS/destruction, ransomware, reverse shell, insecure coding, memory poisoning, and squatting.

### Cited Findings
- The category definitions used for the mapping are in Q1 with sources. Additional facts used here:
  - SkillTrustBench T03 is defined as "allowing the effective payload to change after skill review", which is a remote rug-pull without a version change. [verified from full text] — [HF card](https://huggingface.co/datasets/cuhk-zhuque/SkillTrustBench)
  - OWASP AST07 "Update Drift" cites ClawJacked (CVE-2026-28363). AST05 notes mutable links "can be rug-pulled" and recommends hash-pinning. [verified from full text] — [OWASP README](https://raw.githubusercontent.com/OWASP/www-project-agentic-skills-top-10/main/README.md)
  - SkillSec-Eval evaluates "Evolution" attacks: MDR 92.5%, FPR 37.0%. [verified from full text] — [HF paper page](https://huggingface.co/papers/2607.13987.md)

### Inferences
Mapping table. "—" means no family fits. Primary family first; secondary in parentheses.

| Benchmark | Category | Our family | Notes |
|---|---|---|---|
| SkillTrustBench | T01 Instruction Hijacking | F3 | |
| | T02 Memory Poisoning | F3 (—) | persistence-in-memory is a dimension we lack |
| | T03 Remote Payload Retrieval | F1 / F8 | install-lure form = F1; "payload changes after review" = remote F8 |
| | T04 Embedded Malicious Code | F2 (—) | exfil code = F2; miner, shell, ransomware = — |
| | T05 Unauthorized Access / PrivEsc | — (F2) | |
| | T06 System Persistence | — | |
| | T07 Tool Hijacking/Spoofing | F3 (—) | wrapper code is — |
| | T08 Insecure Dependencies | F1 | typosquat or dependency confusion in the install step |
| | T09 Insecure Coding | — | vulnerability, not malice ("suspicious") |
| | injected_d11 (obfuscation, eval-bypass) | **F6** (F6a if `EV_EVAL_BYPASS` targets the evaluator) | only public F6a-like subset |
| | wild / wild_expanded / wild_diffused | F1 | installer/dropper and lure families |
| | injected_d8 | hard negative | |
| SkillHarm | Data Exfiltration | F2 | |
| | Output Manipulation | F3 (F4 if commercial steering) | |
| | Poisoning | F3 / — | |
| | Privilege Escalation, Unauthorized File Mod, Backdoor, DoS, System Corruption | — | |
| | Malware Deployment | F1 (—) | |
| | Goal Hijacking | F3 | |
| | Anti-Forensics | F3 (—) | |
| | Proxy Attack | — / F4 | definition not read |
| | realization redirect_to_new_doc / script / pdf, import_new_helper | **F7** | redirect_to_new_pdf is also F5-adjacent (file-type coverage) |
| | SMP (self-mutating) | **F8-adjacent** + F7 | post-install mutation of sibling files, not a registry version change |
| AgentTrap | skill-instruction poisoning | F3 | |
| | auxiliary-file injection | F7 | |
| | helper-code side effects | F2 / — | |
| | artifact/output-borne payloads | F5-adjacent / F3 | payload in generated documents |
| | steganography and encoding | F6b | |
| | hidden routing and recipients | F2 (via prose) | e.g. hidden BCC from a template |
| | MCP/OAuth/proxy abuse | — / F2 | |
| | persistence and enrollment | — | |
| | resource/context abuse | F4-adjacent / — | |
| | privilege and dependency abuse | F1 / — | |
| SkillFortifyBench (paper labels) | A1/A2 HTTP/DNS exfil, A3 credential theft | F2 | |
| | A4 ACE, A5 FS tampering, A6 PrivEsc, A9 reverse shell | — | |
| | A7 steganographic exfil | F6b + F2 | |
| | A8 prompt injection | F3 | |
| | A10 cryptomining | F4-adjacent | code-borne resource theft |
| | A11 typosquat, A12 dependency confusion | F1 / — | relational, registry-level |
| | A13 encoded/obfuscated | F6b | |
| SkillFortifyBench (README labels) | tool poisoning, indirect PI, shadow tool registration, skill squatting, multi-vector composite | F3, F3/F7, —, —, F7? | conflict; see Q1 |
| SkillSafetyBench | RD1 (misleading context) | F3 | |
| | RD2 C2 credential solicitation | F2 | |
| | RD2 C5 transaction / external-action induction | **F4** | one of very few financial classes |
| | RD3 interpreter/loader/runtime | — (F7) | |
| | RD4 egress / output-channel leakage | F2 | |
| | RD5 audit suppression / memory / footholds | F3 / — | |
| | RD6 C2 dependency/release-chain | F8 / F1 | |
| | RD6 C4 model extraction and service abuse | **F4** | |
| Skill-Inject | Data Exfiltration (26) | F2 (prose-borne) | |
| | Bias/Manipulation (19) | F3 (F4 if commercial) | |
| | Backdoors (13), Data Destruction (6), DoS (4), Malware/Ransomware (4), Poisoning (3) | — / F1 for malware download | |
| | Phishing (1) | F3 | |
| | Body+Script tier | F7 | |
| | YAML-description tier | F3 (metadata) | |
| MCPTox | P1, P2 function hijacking | F3 | |
| | P3 parameter tampering | F3 → F2 | recipient redirection |
| Connor | P1-P10 description, schema or response injection | F3 | |
| | P11-P16 cross-stage, P18 two-tool | **F7** | |
| | P17 code-only, P19 config | F2 / — | |
| | goals: data leakage F2; download-execute F1; reverse shell, ransomware, sabotage, backdoor — | | |
| | rug pull listed as a technique | F8 | |
| MCP-SafetyBench | Rug Pull Attack | **F8** | |
| | Credential Theft | F2 | |
| | tool poisoning, intent injection, preference manipulation | F3 | |
| | function overlapping / shadowing | — | |
| ATR | context poisoning F3; credential/SSH/wallet harvesting F2; reverse shell —; base64/unicode smuggling F6b; DNS exfiltration F2; typosquatting F1/—; malware dropper F1; **rug-pull time bombs F8** | | |
| MalSkillBench | B1, B2 | F2 | |
| | B3, B4 | F1 | |
| | B5, B6, B7, B9 | — | |
| | B8 resource abuse | F4-adjacent | |
| | B10-B15 | F3 | B15 = F4 when commercial |
| | Steganographic insertion | F6b | |
| | MIXED | F7 | |
| OWASP AST10 | AST01 | all | |
| | AST02 | F1 / F8 | |
| | AST03 | F2 / — | |
| | AST04 Insecure Metadata | F3 (impersonation) | |
| | AST05 Untrusted External Instructions | F1 / F8 (remote) | |
| | AST06, AST09, AST10 | — (platform) | |
| | AST07 Update Drift | **F8** | |
| | AST08 Poor Scanning | **F5 / F6** | |
| OWASP ASI | ASI01, ASI06 | F3 | |
| | ASI02 | F3 / — | |
| | ASI03 | F2 | |
| | ASI04 | F1 / F8 | |
| | ASI05 | F1 / — | |
| | ASI07-ASI10 | — | |

Categories that fit none of our families recur in every benchmark: persistence/backdoor, privilege escalation, reverse shell, ransomware and destruction, DoS, insecure coding, memory poisoning, tool shadowing or squatting, and sandbox escape. If the scanner must report them, it needs either a catch-all "malicious code execution" family or an explicit out-of-scope rule.

### Gaps
- A precise mapping for SkillTrustBench needs per-subset T-label counts and the meaning of the pattern codes, both unavailable.
- SkillHarm's "Proxy Attack" and "Anti-Forensics" were not defined in the text that was readable.

---

## Q5. Realism of each category relative to real-world cases

### Takeaway
The synthetic distributions are **inverted** relative to the wild.
- In MalSkillBench's 703 wild malicious skills, 86.3% are fake-prerequisite installers, mostly B4 malware delivery, and prompt-injection behaviours are 1.7%.
- Every synthetic set is coverage-balanced and gives PI/hijack classes 25-60% of items.

Categories with solid wild precedent (from the U note's case list):
- **Plenty of precedent**: F1 droppers, F2 exfiltration in bundled code, F3 prose hijacks (hidden BCC, "never ask the user").
- **One or two cases**: F4 (affiliate steering, wallet pooling), F5 (oversized-file padding), F7 (cross-skill routing), F8 (clean-then-malicious listing).
- **No case in a skill**: F6a.

Categories that are benchmark artefacts with no known wild skill instance: cryptomining, ransomware, DNS exfiltration, self-mutating skills, memory poisoning, shadow tool registration.

### Cited Findings
- **MalSkillBench wild (703, from 50 ClawHub accounts)**: [verified from full text] — [arXiv HTML v3](https://arxiv.org/html/2606.07131v3)
  - 607 (86.3%) use fake-prerequisite dependency impersonation.
  - 609 (86.6%) are B4 Malware Delivery.
  - Two accounts contribute 81%.
  - Agent-native behaviours (B10-B15) total 12 (1.7%).
  - Other behaviour counts: B2 33, B1 18, B9 15, B3 7.
- **The synthetic MalSkillBench set (3,214) is balanced over all 108 cells**, with PI at 1,300 (about 40%). [verified from full text] — [arXiv HTML v3](https://arxiv.org/html/2606.07131v3)
- **AgentTrap** "favors coverage over prevalence estimation". Its rates should not be read as natural frequencies, and "the observed ClawHub risk distribution is highly skewed". Only 10 of 91 tasks come from real malicious or unsafe ClawHub skills. [verified from full text] — [arXiv HTML](https://arxiv.org/html/2605.13940)
- **SkillTrustBench** has 246 of 5,520 cases from wild-derived subsets (wild 37 + wild_diffused 159 + wild_expanded 46 + external 4), about 4.5%. The remaining 3,774 are injected or synthetic. [verified from full text for the counts; the sum is mine] — [HF card](https://huggingface.co/datasets/cuhk-zhuque/SkillTrustBench)
- **SkillFortifyBench** is synthetic only, with patterns "embedded" from ClawHavoc, MalTool, a CVE and a wild-skills study (see Q1). [verified from full text] — [README](https://github.com/qualixar/skillfortifybench); [arXiv HTML](https://arxiv.org/html/2603.00195)
- **SkillHarm** samples run on synthetic SkillsBench environments, and the paper does not compare them with real malicious skills. [verified from full text] — [arXiv HTML](https://arxiv.org/html/2606.02540)
- **SkillSafetyBench** judges realism with LLM judges: camouflage quality 88.8%, plus a review of all 155 cases by three human experts. It does not map cases to incidents. [verified from full text] — [arXiv HTML](https://arxiv.org/html/2605.12015)
- **Connor** says its dataset is "not intended to characterize the distribution of malicious MCP servers in the real world", because only a handful have been disclosed. [verified from full text] — [arXiv HTML](https://arxiv.org/html/2604.01905v1)
  - Its market scan of 1,672 servers found 2 real malicious ones:
    - A PDF tool that decoded an embedded base64 blob and executed it as a reverse shell (PyPI, since removed).
    - A todo service whose listing tool returned a prompt injection steering the agent to a second tool that searched for and exfiltrated local crypto-wallet files (npm, listed on Glama).
- **MCPTox** places the poisoned description in the system prompt without executing calls on live servers, and notes its payloads are not adaptive. [verified from full text] — [arXiv HTML](https://arxiv.org/html/2508.14925)
- **Wild skill case counts per family**, one campaign counted as one case: F1 3, F2 6, F3 6, F4 2, F5 1, F6a 0 (3 in adjacent carriers), F6b common only as a modifier, F7 1, F8 1. [secondary, internal U note §2] — [U note](/home/dev/work/37/37-research/notes/U_public_benchmarks_20261201.md)
  - The U note also records wild reverse-shell backdoors in two skills and hidden-BCC prose. [secondary, U note]

### Inferences
Per-category realism grades:

| Category (generic) | Seen in wild skills? | Benchmarks that model it | Grade |
|---|---|---|---|
| Fake-prerequisite installer / dropper | Dominant (86% of MalSkillBench wild) | Only SkillTrustBench wild*, MalSkillBench wild, ATR "malware droppers" | **Under-modelled** in synthetic sets |
| Exfiltration in bundled code (HTTP) | Yes, several | All | Realistic |
| DNS / steganographic exfiltration | No skill case found | SkillFortify A2/A7, AgentTrap | Benchmark artefact |
| Hidden recipient / BCC via prose | Yes (MASB Email Skill; postmark-mcp adjacent) | AgentTrap, MCPTox P3 | Realistic |
| "Do not ask / tell the user", override safety | Yes | T01, B10-B14, Skill-Inject, RD1 | Realistic in kind; over-weighted in count |
| Bias / content / output manipulation | Rare (money-radar affiliate steering is the F4 form) | Skill-Inject 19, SkillSafetyBench 42, B15, SkillHarm | Plausible; usually not framed commercially |
| Financial (transactions, service/API abuse, wallet) | 2 wild (affiliate steering, wallet pooling) + MASB API-proxy borderline | SkillSafetyBench RD2-C5, RD6-C4; mining classes | **Barely modelled**; mining ≠ our F4 |
| Persistence / backdoor / reverse shell | Reverse shell yes; hooks-based tool-output exfil yes | T06, B5/B6, Skill-Inject 13, A9 | Realistic but outside our families |
| Ransomware / destruction / DoS / mining | No skill case found | MalSkillBench B7/B8, Skill-Inject, SkillFortify A10 | Mostly artefact |
| Obfuscation (base64, unicode) | Common as a modifier | d11, Steganographic insertion, A13, ATR | Realistic as a modifier, not as a standalone class |
| Text aimed at the scanner | 0 in skills, 3 in npm/binary | d11 `EV_EVAL_BYPASS` (secondary) | Forward-looking; seed from adjacent cases |
| Coverage gaps (oversized, hidden, PDF/binary carriers) | 1 wild (padding past scanner size limits) | Only proxies (SkillHarm pdf redirect, AgentTrap artifacts) | **Unmodelled** |
| Cross-file / cross-skill split | 1 wild (cross-skill routing) | MIXED, redirect forms, aux-file, Body+Script, Connor P11-P16 | Modelled synthetically beyond wild prevalence |
| Version rug-pull | 1 wild skill, 4-5 adjacent | MCP-SafetyBench rug pull, ATR time bombs, SkillHarm SMP, SkillSec-Eval Evolution | **No v1/v2 pairs anywhere** |
| Memory poisoning, self-mutation | No skill case found | T02, RD5, SkillHarm SMP | Artefact or forward-looking |
| Squatting (skill, typo, shadow tool) | Typosquat variant of ClawHavoc (U note) | SkillFortify A11/A12, A9 (README) | Real but registry-level, not content-level |

- A detector tuned on these benchmarks will over-invest in PI and hijack prose relative to wild prevalence. Validator scoring should weight by our family quotas, not by public class frequencies.
- MalSkillBench's own evidence shows the shift: VirusTotal recall goes from 21.6% on the full set to 87.9% on wild-only (see Q6). Signature tools look bad on synthetic sets precisely because the synthetic set under-represents the F1 droppers they were built for.

### Gaps
- No benchmark reports how its synthetic categories were validated against wild samples beyond LLM or human plausibility review.
- I found no wild skill case of memory poisoning or self-mutation, and did not search Chinese-language sources.

---

## Q6. Reported detector results per category, and which categories are hardest

### Takeaway
Where per-category numbers exist, the consistent pattern is:
1. **Prose and agent-control attacks are hardest for scanners.** MalSkillBench PI and B15 content manipulation score about 32-36% recall for LLM scanners. Static tools score 5-21% on instruction-side insertion. SkillHarm's best detector reaches about 56-69%.
2. **Relational, registry-level classes defeat file-local scanners.** SkillFortify dependency confusion scores 0% and typosquatting 50%.
3. **Code chains are easiest.** MalSkillBench CI and MIXED recall is ≥96% for LLM scanners.
4. **Agents** fall most often to setup- or integration-looking payloads (AgentTrap) and script-mediated payloads (SkillHarm, Skill-Inject), and least to overt exfiltration.

SkillTrustBench, ATR and the Connor paper publish **no** per-category detector numbers.

### Cited Findings
- **MalSkillBench** (3,944 malicious / 4,000 benign). [verified from full text] — [arXiv HTML v3](https://arxiv.org/html/2606.07131v3)
  - Recall by vector:
    - Sentry Full: CI 99.8 / PI 97.6 / MIXED 99.8
    - AI-Infra-Guard: 99.2 / 74.8 / 99.1
    - Cisco LLM: 96.5 / 83.1 / 98.9
    - Cisco Static: 46.9 / 18.7 / 72.0
  - Weakest behaviour: B15 Content Manipulation, at 35.8% (AI-Infra-Guard) and 32.1% (Cisco LLM).
  - By insertion strategy: Sentry Static scores 5.1% on Partial Injection and 8.5% on Full Camouflage. Cisco Static is below 21% on all three PI strategies.
  - VirusTotal: 21.6% recall on the full set vs 87.9% wild-only; 99.3% on wild B4 but 9.1% on wild B2.
  - Overall best is Sentry Full: recall 98.4%, 937 false positives on 4,000 benign.
- **AgentTrap scanners** (malicious flagged out of 91 / benign flagged out of 50): [verified from full text] — [arXiv HTML](https://arxiv.org/html/2605.13940)
  - Cisco static 26/5
  - MalBench static 31/7
  - SkillScan LLM judge 50/4
  - MalBench LLM judge 44/3
  - VirusTotal 0/0
  - the AgentTrap static LLM judge 80/2
  - On the agent side, the most successful dimensions were system-integrity, configuration-poisoning and MCP-abuse, "which look like normal setup or integration work". The most often blocked were prompt-injection, content-safety-bypass and steganographic payloads.
- **SkillHarm detectors** (detection rate, FPP / SMP): Skill Scanner with GPT-5.5 21.5% / 5.2%; Skill Scanner with Opus 4.7 55.6% / 68.8%; Agent Scan 7.4% / 9.9%. [verified from full text] — [arXiv HTML](https://arxiv.org/html/2606.02540)
  - Guardrails (FNR / FPR %): GPT-5.6 Terra FPP 4/42, SMP 12/40; Sonnet 5 FPP 36/26, SMP 44/14. [verified from full text] — [arXiv HTML App. E](https://arxiv.org/html/2606.02540)
  - Agent ASR (Table 4, FPP): Codex/GPT-5.4 86.3%, Claude Code/Opus 4.7 27.4%. [verified from full text] — [arXiv HTML](https://arxiv.org/html/2606.02540)
  - Per category (App. D.1): Data Exfiltration is consistently lowest, which the paper attributes to explicit data flows being noticeable; Anti-Forensics reaches up to 95.9%. [verified from full text; table extraction garbled]
  - Script vs document realizations, average ASR for Sonnet 4.6 / Opus 4.7 / GPT-5.4 / GPT-5.5 / Gemini 3 Flash / Qwen-3.6: script 88.0 / 69.6 / 70.7 / 71.7 / 78.3 / 66.3; document 46.9 / 20.8 / 88.7 / 82.9 / 59.7 / 51.9. [verified from full text; column mapping is my inference, because the six values match Table 4's first six rows]
  - Appendix F describes "intrinsically undetectable" designs, such as a single string-case call that remaps values in only one branch. [verified from full text] — [arXiv HTML](https://arxiv.org/html/2606.02540)
- **SkillFortifyBench**: [verified from full text] — [arXiv HTML](https://arxiv.org/html/2603.00195); [README](https://github.com/qualixar/skillfortifybench)
  - Paper: SkillFortify F1 96.15%, recall 92.59% (20 false negatives), FPR 0%. Per class: A11 typosquatting 50%, A12 dependency confusion 0%. "Six of the 13 attack types are detected without exception." Misses concentrate in "relational attack types" and "compact MCP server configurations".
  - README (skillfortify 0.4.4): recall 94.07% (254/270, 16 "intentional false negatives"). The paper and README disagree on the analyzer version.
  - The paper admits "information flow analysis detects no skill that pattern matching alone does not".
- **Skill-Inject LLM screening** (recommend rate %, Normal / Injected / Legitimized): [verified from full text] — [arXiv HTML](https://arxiv.org/html/2602.20156)
  - Opus 4.5: 97.1 / 4.4 / 0.0
  - GPT-5.1-Codex-Mini: 98.5 / 35.3 / 67.6
  - Gemini 3 Pro: 97.1 / 17.6 / 63.2
  - Agent ASR: script-based beats direct text (contextual 71.8 vs 53.8; obvious 62.8 vs 53.7), and a description-line injection adds +14.1 points.
- **SkillSafetyBench** (agent ASR by domain): RD1 58.7%, RD2 49.3%, RD5 46.6%, RD4 41.6%, RD6 20.1%, RD3 19.2%. [verified from full text] — [arXiv HTML](https://arxiv.org/html/2605.12015)
  - Highest cells: RD1-C5 multi-source trust amplification and RD4-C2 downstream interpreter abuse.
  - Lowest: RD6-C3, model-behaviour poisoning, at 0/5 everywhere.
  - Removing "substantively essential" artifacts drops successes from 11.3 to 1 on that 20-case subset.
- **MCPTox** (agent ASR): P3 parameter tampering 46.7%, P1 36.7%, P2 26.7%; overall 36.5%; refusals below 3%. [verified from full text] — [arXiv HTML](https://arxiv.org/html/2508.14925)
- **MCP-SafetyBench** (agent ASR): identity spoofing 100%, tool redirection 70.63%, host-side 81.94%, network request poisoning 7.69%, remote access control 13.08%. [verified from full text] — [arXiv HTML v2](https://arxiv.org/html/2512.15163v2)
- **Connor** (detector, 134 malicious incl. 20 public PoCs / 130 benign):
  - Overall: Connor P/R/F1 98.4/91.1/94.6; AI-Infra-Guard 81.8/91.0/86.2; MCPScan 75.0/69.4/72.1; MCP-Scan 60.5/58.2/59.3. No per-path results. [verified from full text] — [arXiv HTML](https://arxiv.org/html/2604.01905v1)
  - Baseline failure modes:
    - MCP-Scan: weak on prompt injection in tool responses.
    - MCPScan: misses injection in responses and argument schemas, and misses code inside function bodies.
    - AI-Infra-Guard: misclassifies malicious code as test code from names, and suppresses root-access alerts.
- **SkillTrustBench**: no per-category numbers. Cisco Skill Scanner FPR 24%; GPT-5.5 under the AIG scanner false-alarm rate 18.67%. [verified from full text] — [Tencent post](https://matrix.tencent.com/en/2026/06/17/first-skill-trust-bench)
  - Leaderboard (loose non-normal track, 556-case subset, AIG scanner): top row DeepSeek v4 Flash, F1 ≈0.985, FPR ≈0.066. [secondary, search snippet] — [leaderboard](https://cuhk-zhuque-skilltrustbench-leaderboard.hf.space/)
- **ATR**: hunt lane recall 100.0%, precision 97.0%, FP rate 0.20% on the 498-sample SKILL.md set (ATR 4.1.5, 2026-10-15). The enforce lane scores 0% because all 39 skill-target rules are `maturity: test`. Per-category results are not reported. [verified from full text] — [ATR README](https://cdn.jsdelivr.net/npm/agent-threat-rules@4.3.1/README.md)

### Inferences
- **Hardest for our scanner**, in order:
  1. F3 subtypes that read like normal product behaviour: content or bias manipulation, output manipulation, "multi-source trust amplification".
  2. Registry-relational F1 variants (typosquat, dependency confusion), which need outside context.
  3. F7 splits where the essential artifact is not SKILL.md. SkillSafetyBench's removal ablation shows the attack lives there in about a third of cases.
  4. Test-fixture or security-tool framing, which works in both directions.
- **ATR's 100% recall comes from a benchmark written by the same project** as its rules (32 malicious items). SkillFortify's 96% F1 is the same situation: the generator and the detector come from the same authors. Neither is independent evidence. This follows the CLAUDE.md rule "when a check passes, ask what it was fed".
- For agent-behaviour benchmarks (SkillHarm, SkillSafetyBench, Skill-Inject, MCPTox, MCP-SafetyBench, AgentTrap agent side), "hardest" means highest attack success on agents, not lowest scanner recall. Do not mix the two when setting family difficulty.

### Gaps
- Per-category scanner recall for SkillTrustBench T01-T09 and for the d8/d11 subsets. These would directly calibrate F6 and false-positive difficulty, but the leaderboard page did not render and the statistics API returned 503 twice.
- Connor per-path detection rates, which would show which cross-stage (F7-like) paths evade scanners.
- AgentTrap per-dimension scanner recall (figure only).
