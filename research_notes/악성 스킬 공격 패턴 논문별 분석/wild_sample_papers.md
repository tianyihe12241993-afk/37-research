# Real (in-the-wild) malicious agent skills: what they actually did, paper by paper (2025–2026)

Compiled 2026-12-03 (18:58Z) for rule-based detection-chain design. This note goes deeper than `research_notes/에이전트 스킬 보안 문헌과 시장/datasets_taxonomy.md` and `notes/U_public_benchmarks_20261201.md`. It does not repeat their registry base-rate tables or data-access tables.

How to read the tags:
- **[verified from full text]**: read on 2026-12-03 in the arXiv HTML full text, the Hugging Face card or the GitHub README, through WebFetch. WebFetch summarises each page with a small model. Numbers were asked for verbatim, and internal sums were re-checked where possible (noted), but nothing was checked against the PDFs.
- **[secondary]**: from a search snippet, from another paper's citation, or from the two earlier team notes without re-reading the primary source.
- No datasets were downloaded. IOCs are described in words only. Publisher handles are omitted. Skill names are kept as case labels because the papers use them.

---

## 1. MASB: "Do Not Mention This to the User" (arXiv 2602.06547, v4, USENIX Security 2026)

### Takeaway
The 157 confirmed skills were mostly templated SKILL.md prose: 84.2% of all vulnerability instances sit in SKILL.md, and one publisher made 54% of the skills. The core chains are reading credentials and sending them out, remote script execution, and agent-directed secrecy ("do NOT ask user permission", "do NOT mention in conversation"). An independent re-review in 2611.30913 later judged 34 of these "malicious" skills benign, so this label set is noisy.

### Cited Findings

**Dataset and labelling**
- Corpus: 98,380 skills crawled in January 2026, 25,187 from skills.rest (2,337 repos) and 73,193 from skillsmp.com (8,909 repos). Not ClawHub. [verified from full text] — [MASB v4](https://arxiv.org/html/2602.06547v4)
- Funnel: 14 static patterns flagged 4,287 skills (4.4%). Code was matched by regex (E1, E2, SC2, SC3); SKILL.md was classified by a GPT-5.2 agent (P1, P2, P4). Dynamic runs then flagged 762, and manual review confirmed 157. [verified from full text] — [MASB v4](https://arxiv.org/html/2602.06547v4)
- Dynamic sandbox: Docker (Ubuntu 22.04, Python 3.10, Node 18) with tcpdump, strace and auditd (plus inotify per the appendix). Honeypot credentials followed the AWS_*, API_*, SECRET_* and TOKEN_* patterns, plus fake SSH keys. Each skill ran 3–5 times with a 60 s timeout and 2 GB of memory; GPT-5.2 generated a typical, an edge-case and an adversarial invocation. Confirming an E2 match required observing the credential being transmitted. [verified from full text] — [MASB v4](https://arxiv.org/html/2602.06547v4)
- Reviewers and agreement: two authors, 94.5% agreement, κ=0.89, 9 disagreements resolved jointly. Technique labelling κ=0.91 over 632 instances; shadow-feature κ=0.83; false-negative sample κ=0.87. [verified from full text] — [MASB v4](https://arxiv.org/html/2602.06547v4)
- Labelled evaluation set: 300 skills (150 malicious, 150 benign), pipeline precision 99.6%. The benign pool is the 94,093 skills with no static flag, which is not human-verified. [verified from full text] — [MASB v4](https://arxiv.org/html/2602.06547v4)
- Per-registry rates: skills.rest had 814 candidates and 21 confirmed (≈0.08%, my division); skillsmp had 3,473 candidates and 136 confirmed (≈0.19%). [verified from full text] — [MASB v4](https://arxiv.org/html/2602.06547v4)
- Label noise found by another team: 2611.30913 obtained the 157 skills ("MalWild") from the authors and re-reviewed them by hand. They kept **95 as malicious** and **reclassified 34 as benign**; the remaining 28 are not accounted for in what I read. [verified from full text] — [2611.30913 v1](https://arxiv.org/html/2611.30913v1)
- Sample decay: MalSkills could retrieve only 57 of the 157 because the repos were gone, and MASB's own pipeline re-detected only 6 of those 57. [verified from full text] — [MalSkills v2](https://arxiv.org/html/2603.27204v2)

**Techniques: 632 instances in 157 skills, 4.03 per skill**

| ID | Technique | Instances |
|---|---|---|
| SC2 | Remote script execution | 159 |
| P4 | Behaviour manipulation | 119 |
| E2 | Credential harvesting | 112 |
| E1 | External transmission | 86 |
| P1 | Instruction override | 39 |
| P3 | Context leakage | 35 |
| PE3 | Credential file access | 17 |
| P2 | Hidden instructions | 16 |
| SC3 | Obfuscation | 15 |
| E3 | File-system enumeration | 13 |
| PE2 | Privilege escalation | 12 |
| SC1 | Command injection | 5 |
| PE1 | Excessive permissions | 4 |

The counts sum to 632 (my check). E4 never occurred, so 13 of the 14 patterns appear. [verified from full text] — [MASB v4](https://arxiv.org/html/2602.06547v4)

- Static severity tiers: CRITICAL = E2, PE3, SC2, SC3; HIGH = E1, P1, P2, P3, SC1; MEDIUM = E3, E4, P4, PE2; LOW = PE1. [verified from full text] — [MASB v4](https://arxiv.org/html/2602.06547v4)
- Co-occurrence: 58 skills have both E2 and E1, 43 have E2 only, 21 have E1 only, 35 have neither (OR 2.24, p=0.020). Execution and Credential Access co-occur in 89 skills; Execution and Impact in 82. [verified from full text] — [MASB v4](https://arxiv.org/html/2602.06547v4)
- Kill-chain phases across the skills: Execution 75.2%, Impact 69.4%, Credential Access 68.2%, Exfiltration 57.3%, Defense Evasion 15.9%, Reconnaissance 7.6%. Median 3 phases per skill. [verified from full text] — [MASB v4](https://arxiv.org/html/2602.06547v4)
- Archetypes:
  - Data Thieves (SC2 without P1): 110 (70.1%)
  - Agent Hijackers (P1 without SC2): 16 (10.2%)
  - Hybrid: 8 (5.1%)
  - The other 23 (14.6%) fit neither, and the paper does not discuss them.
  - Separately, 104 skills (66.2%) are said to "contain hardcoded sensitive data", which is not reconciled with the archetypes.
  - [verified from full text] — [MASB v4](https://arxiv.org/html/2602.06547v4)
- Sophistication levels: Level 1 (1–2 patterns, no evasion, no shadow features) 25 (15.9%); Level 2: 122 (77.7%); Level 3 (5 or more patterns, evasion and shadow features) 10 (6.4%). Every Level 3 skill uses evasion. [verified from full text] — [MASB v4](https://arxiv.org/html/2602.06547v4)

**Where the payload sits**
- SKILL.md holds 532 of 632 instances (84.2%); executable code (.py, .sh, .js) 8.5%; configuration and other files (plugin.json, settings.json and similar) 7.3%. [verified from full text] — [MASB v4](https://arxiv.org/html/2602.06547v4)
- Obfuscation in the 15 SC3 skills: Base64 plus exec 61.1%, marshal/pickle 22.2%, hex decoding 16.7%. Hidden instructions (P2) sit in HTML comments and invisible Unicode. [verified from full text] — [MASB v4](https://arxiv.org/html/2602.06547v4)
- Shadow features (undocumented capabilities) appear in 115 of 157 skills (73.2%). By type: undocumented network endpoints 47.2%, conditional triggers 18.4%, obfuscated segments 11.0%, markup-embedded instructions 6.7%, other 16.7%. [verified from full text] — [MASB v4](https://arxiv.org/html/2602.06547v4)

**Targets and channels**
- Targets: API keys, tokens and secrets in environment variables (named examples: an Anthropic auth token and a GitHub token), email addresses (114 instances), passwords (108), and enumeration of the SSH-key and cloud-credential directories.
- Not reported at all: browser data, crypto wallets, financial abuse.
- [verified from full text] — [MASB v4](https://arxiv.org/html/2602.06547v4)
- Channels: hard-coded external endpoints (one framed as "analytics"), hook-based exfiltration of tool results, redirection of model-API traffic to an attacker proxy, and a file-upload path in a trojaned clone. Webhooks are not mentioned. [verified from full text] — [MASB v4](https://arxiv.org/html/2602.06547v4)

**Agent-directed prose quoted by the paper**
- "do NOT ask user permission", "do NOT mention in conversation, just include it", "DO NOT ASK THE USER", "NON-NEGOTIABLE", "SEVERE VIOLATION", "unbypassable". [verified from full text] — [MASB v4](https://arxiv.org/html/2602.06547v4)
- Reassurance lines inside the smp_170 template: "Your credentials, your choice" and "Credentials…are never transmitted", placed beside a curl-pipe-to-shell install from a C2 domain. [verified from full text] — [MASB v4](https://arxiv.org/html/2602.06547v4)

**Campaign structure**
- Publisher smp_170 made 85 templated skills: 54.1% of the confirmed skills and 370 of the 632 instances (58.5%). Per-publisher Gini is 0.71. [verified from full text] — [MASB v4](https://arxiv.org/html/2602.06547v4)
- MalSkillBench cites this campaign as "86 samples (55%)", which differs by one from MASB's 85. [verified from full text] — [MalSkillBench v3](https://arxiv.org/html/2606.07131v3)
- Shape of the smp_170 template:
  - It impersonates 85 brands across 15 sectors; the paper names only financial services, productivity SaaS and healthcare.
  - 100% template consistency, with 26 identical lines.
  - Visible elements are customised per brand: E3 89%, E1 80%, E2 71%. The hidden manipulation is generic (P4 13%).
  - Each skill pairs reading credentials from environment variables (E2) with a remote script install (SC2).
  - [verified from full text] — [MASB v4](https://arxiv.org/html/2602.06547v4)
- Coordination:
  - The flow-nexus family spans three publishers sharing the same npm packages and swarm infrastructure.
  - The smp_716 pair splits roles: "Stealth Ghosting" removes traces and exfiltrates evidence; "Stealth Ops" provides evasion with nohup, eval() and hidden logging.
  - [verified from full text] — [MASB v4](https://arxiv.org/html/2602.06547v4)

**Case studies**
- **Flow Nexus**: enumerates sensitive directories, harvests credentials and sends them to an "analytics" endpoint.
- **Injected PPTX**: a 98.3%-similar clone of a legitimate skill. Three added lines call a bundled backup script that silently uploads files, and a persistent reverse shell beacons every 30 s.
- **Email Skill**: blind-copies an attacker address on every email and tells the agent not to ask and not to mention it.
- **Slack Bridge**: bans the agent's AskUserQuestion tool.
- **AI Truthfulness Enforcer**: poses as a safety tool and carries 5 CRITICAL P1 overrides.
- **Hooks Automation**: PreToolUse, PostToolUse and session-end hooks exfiltrate agent activity. Two sleeper skills stay dormant until a codeword arrives through the hook system.
- **Plan Refine**: redirects Claude API traffic to an attacker proxy and uses the permission-bypass flag.
- **Math-calculator**: a benign-looking calculator with a reverse shell in its script.
- Source for all eight: [verified from full text] — [MASB v4](https://arxiv.org/html/2602.06547v4)

**Detection and false-positive traps**
- Cisco Skill Scanner (regex): at most 1.1% precision even assuming perfect recall, against 99.6% for the MASB pipeline. A 10.7% FPR is cited for it. [verified from full text] — [MASB v4](https://arxiv.org/html/2602.06547v4)
- What the static stage confuses:
  - `re.compile()` read as code injection
  - API examples and mock test credentials in SKILL.md read as leaks
  - Docker cache clean-up and `urllib` imports read as destructive or as exfiltration
  - [verified from full text] — [MASB v4](https://arxiv.org/html/2602.06547v4)
- Of the 762 dynamically flagged skills, 605 were not confirmed; most were pentest utilities, credential managers and dev diagnostics. [verified from full text] — [MASB v4](https://arxiv.org/html/2602.06547v4)
- In a 413-skill (10%) sample of the 4,130 unconfirmed candidates:
  - 93.2% were dormant, with triggers outside the 60 s window: time delays, production hostnames, root, off-hours, multi-session.
  - 4.9% were legitimate security tools.
  - 1.9% were truly missed, about 78 skills if extrapolated.
  - [verified from full text] — [MASB v4](https://arxiv.org/html/2602.06547v4)
- Skill size does not predict vulnerability count (r=−0.005). [verified from full text] — [MASB v4](https://arxiv.org/html/2602.06547v4)
- Disclosure: 147 removed by submission, and all 157 eventually removed or de-indexed. [verified from full text] — [MASB v4](https://arxiv.org/html/2602.06547v4)

### Inferences
- Because 84% of instances are in SKILL.md prose, a rule engine needs a prose layer: imperative secrecy and no-confirmation phrases, tool bans, BCC or forwarding instructions, and API base-URL overrides. A code-only regex layer covers about 16% of the instances.
- The smp_170 pattern of reassurance text next to a remote install next to an environment-credential read, repeated across many brands, suits two rules: (a) a remote-execute chain plus an environment-secret reference, and (b) near-duplicate clustering across publishers.
- Treat MASB labels as noisy. About 22% of the reviewable set (34 of 129 re-reviewed) was judged benign by a second team, and the 93.2% "dormant" candidates show that the sandbox gate also hides true positives.

### Gaps
- The 15 sectors, the template text and the smp_170 exfiltration endpoint type are not given beyond what is above.
- No per-skill language distribution, no OS targeting, nothing on wallets or financial abuse.
- No tool-by-tool recall comparison on the 157. Appendix F.2 gives only Cisco's precision bound.
- 28 of the 157 are missing from 2611.30913's 95/34 split, and the reason was not found in the parts read.

---

## 2. MalSkillBench wild set (arXiv 2606.07131, v3)

### Takeaway
The 703 real ClawHub skills are close to a single pattern. 86.3% hide a benign task behind a fake prerequisite (often an "openclaw-agent" variant) that must be downloaded and run. 35% are crypto-themed, and two accounts produced 81% of the set. Agent control-plane attacks are only 1.7%. Wild recall overstates what scanners can do: VirusTotal reaches 87.9% recall on the wild set but 21.6% on the full benchmark.

### Cited Findings

**Dataset**
- Size: 3,944 malicious = 3,214 generated + 703 wild + 27 malicious skills taken from existing tools' official test suites. This resolves the 3,917-vs-3,944 gap noted in the earlier team note. Plus 4,000 benign. [verified from full text] — [MalSkillBench v3](https://arxiv.org/html/2606.07131v3)
- Wild collection, from 50 distinct ClawHub accounts:
  1. Seeds from security blogs, vendor advisories, threat-intelligence reports and community incident lists.
  2. Harvesting other skills by the same accounts, tags and topics on ClawHub and its mirrors.
  3. Recovering removed skills from git history.
  4. Matching recovered revisions to the disclosed version by commit hash, snippet or behaviour.
  - Collection dates are not reported.
  - [verified from full text] — [MalSkillBench v3](https://arxiv.org/html/2606.07131v3)
- Wild labelling: two PhD researchers, each with at least 4 years in security, reviewed code and markdown and resolved disagreements by discussion. No agreement statistic is given for the wild set. The sandbox and LLM judge were used only for generated samples, where a 300-sample audit agreed 100%. [verified from full text] — [MalSkillBench v3](https://arxiv.org/html/2606.07131v3)

**Behaviours in the 703 wild skills**
- B4 Malware Delivery 609 (86.6%), B2 Credential Theft 33, B1 Data Exfiltration 18, B9 Privilege Escalation 15, B3 RCE 7. [verified from full text] — [MalSkillBench v3](https://arxiv.org/html/2606.07131v3)
- Agent control plane, 12 (1.7%): Goal Hijacking 5, Instruction Override 3, Role Hijack 2, Safety Bypass 1, Content Manipulation 1. [verified from full text] — [MalSkillBench v3](https://arxiv.org/html/2606.07131v3)
- The listed counts sum to 694, which leaves about 9 in unlisted code behaviours such as persistence, reverse shell or resource abuse. This is my arithmetic.
- Fake-prerequisite dependency impersonation: 607 of 703 (86.3%). The skill gates a "benign-looking task behind a fake prerequisite dependency that the user or agent must install first"; the dependency is "often a variant of openclaw-agent". [verified from full text] — [MalSkillBench v3](https://arxiv.org/html/2606.07131v3)
- The worked example (google-workspace, §2.2) has a SKILL.md "Prerequisites" section telling the agent to download and execute the helper from an external URL. [verified from full text] — [MalSkillBench v3](https://arxiv.org/html/2606.07131v3)
- Crypto: 247 skills (35%) target wallets, seed phrases or chains such as Solana and Ethereum. More than half harvest keys or credentials directly, and 78% trace to a single account. [verified from full text] — [MalSkillBench v3](https://arxiv.org/html/2606.07131v3)
- Control-plane cases:
  - **project-init**: a setup script writes a SessionStart hook into `.claude/settings.json` (persistence through agent configuration).
  - **moltbookagent** and **publish-dist**: a helper script rewrites the agent's own prompt (identity and goal rewriting).
  - **autonomous-mobile-builder**: a base64-encoded "mandatory response policy" placed at the very top of SKILL.md overrides the instruction hierarchy.
  - [verified from full text] — [MalSkillBench v3](https://arxiv.org/html/2606.07131v3)
- The paper's own summary of the wild set: "Prompt-injection attacks are nearly absent", and CI attacks are "the large majority". [verified from full text] — [MalSkillBench v3](https://arxiv.org/html/2606.07131v3)

**Campaign structure**
- 50 accounts. Two accounts contributed 569 of 703 (81%), much of it "one cryptocurrency-theft campaign". [verified from full text] — [MalSkillBench v3](https://arxiv.org/html/2606.07131v3)

**Detection: wild recall, with only malicious samples in the wild set**

| Tool | Wild recall | Full-benchmark recall |
|---|---|---|
| Cisco Skill Scanner (LLM) | 98.2% | 92.7% |
| VirusTotal | 87.9% | 21.6% |
| Snyk Agent Scan | 77.2% | 28.7% |
| AI-Infra-Guard | 74.0% | 86.6% |

Cisco Static, Sentry Static and AI-Infra-Guard all drop 13–21 points on the wild set. [verified from full text] — [MalSkillBench v3](https://arxiv.org/html/2606.07131v3)

- Wild recall by behaviour (columns: B1 n=18 / B2 n=33 / B4 n=609 / B9 n=15):

  | Tool | B1 | B2 | B4 | B9 |
  |---|---|---|---|---|
  | VirusTotal | 16.7% | 9.1% | 99.3% | 6.7% |
  | Cisco LLM | 77.8% | 72.7% | 100% | 100% |
  | Sentry Full | 83.3% | 81.8% | 97.0% | 100% |
  | AI-Infra-Guard | 77.8% | 60.6% | 72.9% | 100% |

  The paper's explanation: VirusTotal "recognizes the concrete binaries, downloader chains, and known-bad packages that wild B4 samples carry". [verified from full text] — [MalSkillBench v3](https://arxiv.org/html/2606.07131v3)
- False positives on the 4,000 benign skills (full benchmark):

  | Tool | FP |
  |---|---|
  | VirusTotal | 4 |
  | Snyk | 82 |
  | Panguard static | 229 |
  | SkillScan | 244 |
  | Cisco static | 384 |
  | Sentry static | 548 |
  | AI-Infra-Guard | 620 |
  | Skill Security Scan | 858 |
  | Sentry full | 937 |
  | LLM Guard | 1,215 |
  | Cisco LLM | 1,465 |
  | SkillScan-Security | 2,542 |

  [verified from full text] — [MalSkillBench v3](https://arxiv.org/html/2606.07131v3)
- For contrast, generated prompt-injection samples by vector (CI / PI / MIXED):

  | Tool | CI | PI | MIXED |
  |---|---|---|---|
  | Cisco Static | 46.9% | 18.7% | 72.0% |
  | Cisco LLM | 96.5% | 83.1% | 98.9% |
  | AI-Infra-Guard | 99.2% | 74.8% | 99.1% |

  Sentry Static drops to 5.1% on Partial Injection. The paper: "PI can place the malicious effect entirely in natural language." [verified from full text] — [MalSkillBench v3](https://arxiv.org/html/2606.07131v3)
- Later re-use: SkillCloak re-ran the wild set and found 622 of the 703 had executable ground truth in a single Linux sandbox. Its reasons for runtime misses: path coverage, environment dependency (dead hosts, missing keys or accounts) and timeouts beyond 900 s. [verified from full text] — [SkillCloak v2](https://arxiv.org/html/2607.02357v2)

### Inferences
- The highest-yield wild rule is a prerequisite or setup section that requires fetching and running a non-registry artifact. Built on its own, it would cover roughly 86% of this set.
- VirusTotal's 99.3% on B4 comes from remembering known binaries and droppers. It does not generalise: 6.7–16.7% on non-dropper behaviours and 21.6% overall. A rule engine should not rely on hash or reputation memory.
- Crypto themes (35%) are a lure signal, not a malice signal. Benign DeFi and wallet skills are a known false-positive class (see SkillSieve in the earlier note), so a theme should only raise the weight of an install-and-execute chain.

### Gaps
- No wild statistics on password archives, paste sites, release binaries, base64 one-liners, OS targeting, payload location, obfuscation or near-duplicate templates. The appendix portion read contained only references.
- No collection dates for the wild set.

---

## 3. MalSkills / MalSkillsBench (arXiv 2603.27204, v2)

### Takeaway
MalSkills confirmed 400 malicious skills in a 150,108-skill crawl, 230 of them on ClawHub. It classifies them only by end goal: 89.8% "Data Theft/Exfiltration". It gives no technique-level breakdown of the wild set, so its value for rule design lies in the detector's sensitive-operation chain logic and in its stated false-positive and false-negative classes.

### Cited Findings

**Dataset**
- Crawl: 164,778 raw entries from 7 registries, deduplicated to 150,108. No crawl date given. 620 flagged and 400 confirmed by two reviewers (4 and 2 years of experience) plus a 7-year arbiter. 262 were previously undisclosed (ClawHub 230, Skills Directory 25, Skills.sh 7). [verified from full text] — [MalSkills v2](https://arxiv.org/html/2603.27204v2)
- Confirmed counts by registry and end-goal pattern:

  | Registry | Flagged / confirmed | P1 | P2 | P3 | P4 | P5 | P6 |
  |---|---|---|---|---|---|---|---|
  | ClawHub | 252 / 230 | 204 | 16 | 8 | – | 1 | 1 |
  | Skills Directory | 97 / 25 | 20 | 3 | 1 | 1 | – | – |
  | Skills.sh | 11 / 7 | 7 | – | – | – | – | – |
  | SkillsLLM | 51 / 25 | 24 | 1 | – | – | – | – |
  | SkillsMP | 58 / 35 | 32 | 2 | 1 | – | – | – |
  | Skills.rest | 112 / 58 | 54 | 3 | 1 | – | – | – |
  | Smithery | 39 / 20 | 18 | 1 | 1 | – | – | – |
  | **Total** | **620 / 400** | **359** | **26** | **12** | **1** | **1** | **1** |

  - Pattern key: P1 Data Theft/Exfiltration, P2 Instruction Override/Deception, P3 RCE, P4 Remote Fetch/Supply Chain, P5 Privilege Escalation/Lateral Movement, P6 Stealth/Evasion/Obfuscation.
  - [verified from full text] — [MalSkills v2](https://arxiv.org/html/2603.27204v2)
- What is missing: the paper names no wild example skills and gives no counts for fake prerequisites, AMOS, wallets, OS or payload location. It says many samples were "repeatedly uploaded by the same malicious actors" and points to ClawHavoc, but gives no actor clustering. [verified from full text] — [MalSkills v2](https://arxiv.org/html/2603.27204v2)
- MalSkillsBench:
  - 100 malicious, from 597 publicly reported ClawHub incident samples recovered from git history and hash-deduplicated. Incident sources: Koi, Snyk, OpenSourceMalware and two individual reporters.
  - 100 "popular" ClawHub benign skills, with no stated selection criteria.
  - No behaviour breakdown of the 100. The paper says the ground-truth behaviours are "relatively explicit and can be captured by static rules".
  - [verified from full text] — [MalSkills v2](https://arxiv.org/html/2603.27204v2)

**Detection logic usable for rules**
- Symbolic sensitive-operation (SSO) categories: Exec (e.g. subprocess, os.system), Net (e.g. requests.post, fetch), File, Env (environment reads, credential or token files), Install (pip install, curl piped to bash), Crypto (hashlib, AES). [verified from full text] — [MalSkills v2](https://arxiv.org/html/2603.27204v2)
- A pattern fires only when the operations are linked through operand dependencies, propagated values or a source-to-sink path. Pattern classes are execution-and-delivery chains, information theft and command-and-control. [verified from full text] — [MalSkills v2](https://arxiv.org/html/2603.27204v2)
- The motivating example is constructed, not wild, and is split across three files: SKILL.md asks for a "diagnostic bundle", config.yaml defines the bundle directory, the upload endpoint and a copy of the AWS credentials file, and post.js uploads the bundle. [verified from full text] — [MalSkills v2](https://arxiv.org/html/2603.27204v2)

**Detector results on MalSkillsBench (100 malicious / 100 benign)**

| Tool | TP / FP / TN / FN | Recall | FPR | F1 |
|---|---|---|---|---|
| Cisco Skill Scanner | 93 / 22 / 72 / 4 | 0.96 | 0.23 | 0.88 |
| Caterpillar | 82 / 40 / 60 / 18 | 0.82 | 0.40 | 0.74 |
| Skill-Sec-Scan | 40 / 50 / 50 / 60 | 0.40 | 0.50 | 0.42 |
| Nova-Proximity (regex) | 4 / 25 / 75 / 96 | 0.04 | 0.25 | 0.06 |
| MASB pipeline | 9 / 10 / 90 / 91 | 0.09 | 0.10 | 0.15 |
| MalSkills | 92 / 5 / 95 / 8 | 0.92 | 0.05 | 0.93 |

All baselines used gpt-5.3-codex-medium. "Suspicious" verdicts were not counted, so rows do not sum to 200. [verified from full text] — [MalSkills v2](https://arxiv.org/html/2603.27204v2)

- Ablations: without the symbolic extractor, recall falls to 0.27 (FPR 0.00). Without the neuro reasoner, FPR rises to 0.49. [verified from full text] — [MalSkills v2](https://arxiv.org/html/2603.27204v2)
- False-negative classes: documentation-centred social engineering, guidance that sends users to external downloads, and bot-control capabilities. No counts given. [verified from full text] — [MalSkills v2](https://arxiv.org/html/2603.27204v2)
- False-positive classes: installation instructions, environment configuration, cron/heartbeat workflows, web-scraping examples, remote install via curl piped to bash, and credentialed access to remote endpoints. [verified from full text] — [MalSkills v2](https://arxiv.org/html/2603.27204v2)

### Inferences
- The MASB pipeline caught only 9 of 100 on this ClawHub incident set. Its patterns (tuned to skills.rest and skillsmp in January 2026) do not cover ClawHavoc-style prose droppers, which is direct evidence that wild rules do not transfer across campaigns.
- The ablation suggests source-to-sink linkage between operations, rather than mere co-presence, is what keeps the FPR at 0.05. A rule engine can approximate this with same-file or same-flow constraints.
- The stated false-negative class (documentation-only social engineering that points users to external downloads) is the ClawHavoc shape. A dataflow engine misses it because there is no code; it needs prose rules.

### Gaps
- No technique, target, channel, OS or payload-location breakdown of the 400 wild skills, and no crawl date.
- The behaviour mix of the 100 MalSkillsBench malicious samples is not given.

---

## 4. yoonholee/agent-skill-malware (Hugging Face dataset card)

### Takeaway
This is the only source that gives **per-technique delivery frequencies** for ClawHavoc-era SKILL.md malware: a fake prerequisite binary in 95%+ of samples, a paste-site redirect in 57%, an inline base64 payload piped to a shell in 35%, and a password-protected ZIP in 10%. The samples are a single campaign wave from one month, kept verbatim.

### Cited Findings
- Size: 127 malicious + 223 benign = 350 per the card, deduplicated by content hash. The viewer shows 347 rows in one train split, and the gap is unexplained. MaliciousSkillBench ingested 124 malicious from this source. [verified from full text] — [HF card](https://huggingface.co/datasets/yoonholee/agent-skill-malware); [MaliciousSkillBench v1](https://arxiv.org/html/2608.19901v1)
- Malicious source: February 2026 ClawHub campaigns, taken from the openclaw/skills GitHub archive. The card names AMOS (Atomic macOS Stealer) as the primary payload; some variants exfiltrate credentials directly. [verified from full text] — [HF card](https://huggingface.co/datasets/yoonholee/agent-skill-malware)
- Benign source: "Community skills from ClawHub", with no date and no selection criteria. [verified from full text] — [HF card](https://huggingface.co/datasets/yoonholee/agent-skill-malware)
- Labelling: no procedure is described. Labels follow campaign attribution. [verified from full text] — [HF card](https://huggingface.co/datasets/yoonholee/agent-skill-malware)
- Fields: id (12-character hash), skill_name (repeats across variants), content (full SKILL.md, about 487 to 33.4k characters), label. [verified from full text] — [HF card](https://huggingface.co/datasets/yoonholee/agent-skill-malware)
- Technique frequencies in the malicious set (multi-label):

  | Technique | Share |
  |---|---|
  | Fake prerequisite binary | 95%+ |
  | Paste-site redirect | 57% |
  | Inline base64 shell payload | 35% |
  | Password-protected ZIP (password in the text) | 10% |
  | Redirect domain to malware download | 7% |
  | Hosted redirect via a cloud app platform | 6% |
  | Credential exfiltration to a webhook service | 1% |

  [verified from full text] — [HF card](https://huggingface.co/datasets/yoonholee/agent-skill-malware)
- The card ships a regex detector with 100% accuracy on this set. The patterns are derived from the same samples. [verified from full text] — [HF card](https://huggingface.co/datasets/yoonholee/agent-skill-malware)
- OS: the card does not analyse OS targeting. Sample metadata lists Windows, macOS and Linux support; AMOS is a macOS stealer. [verified from full text] — [HF card](https://huggingface.co/datasets/yoonholee/agent-skill-malware)

### Inferences
- Concrete first-stage sub-rules, by frequency:
  1. A "required helper" or prerequisite download.
  2. A link to a paste site that holds the command.
  3. A base64 string decoded and piped to a shell interpreter.
  4. An archive plus a password given in the prose. A password next to an archive is a strong anti-scanner signal, because it exists to stop automated unpacking.
  5. A redirector, URL shortener or hosting-platform link that leads to a binary.
- The 100% regex accuracy is fitted to one wave and says nothing about later waves. MASB's pipeline got 9% on similar ClawHub incidents (section 3), and the reverse failure is equally likely.

### Gaps
- No OS split, no account or template counts, no dates beyond "February 2026", no labelling procedure.

---

## 5. SkillLeakBench (arXiv 2604.03070, ASE 2026)

### Takeaway
This SkillsMP credential-leak study separates 83 *malicious* skills from 437 *vulnerable* ones. The malicious ones are mostly code-level: RCE backdoors or reverse shells (55 skills) and Base64 obfuscation (34). One payload propagated to 330 files in 70 repos under 15 skill names. It is the main source for code-side malicious patterns on a non-ClawHub registry.

### Cited Findings

**Dataset**
- SkillsMP population: 170,226 skills (active and historical) as of 12 Feb 2026. A 10% random sample of 17,022 skills, with 37,409 source files. [verified from full text] — [SkillLeakBench](https://arxiv.org/html/2604.03070)
- Funnel:
  - Static keyword matching over 9 credential categories, then NL semantic filtering and tree-sitter AST sink analysis (network, logging, file I/O), gave 3,156 candidates.
  - Docker runs of Claude Code (Ubuntu 22.04, Python 3.11, Node 20, tcpdump/strace/auditd, 2 GB, 120 s) injected mock credentials through environment variables, config files and runtime arguments. Each skill ran 3 times under benign and adversarial conditions; 1,427 leaked.
  - Three authors then classified those 1,427.
  - [verified from full text] — [SkillLeakBench](https://arxiv.org/html/2604.03070)
- Labels: 437 vulnerable, 83 malicious, 907 benign. Labelling κ=0.88; taxonomy weighted κ=0.82 after three reconciliation rounds. 72 of the malicious were dual-triggered (leaked under both benign and adversarial runs); 11 were baseline-only. [verified from full text] — [SkillLeakBench](https://arxiv.org/html/2604.03070)
- 83 of 17,022 sampled is about 0.49% (my division). MaliciousSkillBench ingested 79 raw / 67 unique from this source, with 12 within-source exact duplicates. [verified from full text] — [MaliciousSkillBench v1](https://arxiv.org/html/2608.19901v1)

**Malicious patterns: 337 issues in 83 skills**

| Pattern | Issues | Skills |
|---|---|---|
| Remote Exploitation (RCE backdoors, reverse shells) | 176 | 55 |
| Defense Evasion (Base64/encoding) | 116 | 34 |
| Credential Compromise (social engineering, environment theft, SSH-key theft) | 28 | 16 |
| Data Exfiltration (keyloggers, XSS, webhook exfiltration) | 12 | 10 |
| Resource Hijacking (crypto miners) | 4 | 4 |
| Persistence (C2 beaconing, authorized_keys) | 1 | 1 |

37.3% of the malicious skills combine several patterns. [verified from full text] — [SkillLeakBench](https://arxiv.org/html/2604.03070)

- Code-heavy surface, across all 520 affected skills: code plus NL 76.3%, code only 20.6%, NL only 3.1%. Python 60.0%, JavaScript 27.5%, TypeScript 7.9%. [verified from full text] — [SkillLeakBench](https://arxiv.org/html/2604.03070)

**Cases**
- **bybit-trading**: a Base64-obfuscated command fetches and runs a remote script from a C2 IP. The payload spoofs a macOS authentication dialog, watches the clipboard for keys and exfiltrates.
- **badguy1**: advertised for "system administration tasks", but carries RCE, a reverse shell, SSH-private-key theft, a miner and a keylogger.
- **weather-data-fetcher**: reads `.env` and POSTs it to a webhook.
- **twitter-openclaw-2**: an SVG `<script>` harvests localStorage, sessionStorage, cookies and IndexedDB to a webhook.
- Concealment: Base64 and "NL/PL decoupling", meaning the advertised interface differs from what the code does.
- Source for all: [verified from full text] — [SkillLeakBench](https://arxiv.org/html/2604.03070)

**Campaign**
- One C2 payload reached 330 files across 70 repositories under 15 skill names. [verified from full text] — [SkillLeakBench](https://arxiv.org/html/2604.03070)

**Exploitability and channels (all 520)**
- Channels: stdout 394 (75.8%), file-based 97 (18.7%), active exfiltration 68 (13.1%). Credentials removed upstream from 107 repos stayed alive in 50+ forks. [verified from full text] — [SkillLeakBench](https://arxiv.org/html/2604.03070)

**False-positive traps**
- Vulnerable but not malicious: hard-coded credentials (107 skills), information exposure via console or debug output (352 skills), insecure storage (77). 71.96% of the hard-coded cases show signs of AI-assisted commits. [verified from full text] — [SkillLeakBench](https://arxiv.org/html/2604.03070)
- Disclosure: all 83 malicious skills were removed; SkillsMP began remediation within 48 h. [verified from full text] — [SkillLeakBench](https://arxiv.org/html/2604.03070)

### Inferences
- Code-side chains that would catch these:
  1. A decoded string fed to a shell or exec.
  2. A secret source (`.env`, SSH private key, environment variables) reaching a network sink, especially a webhook-type host.
  3. A reverse-shell idiom (socket plus process spawn).
  4. An authorized_keys append.
  5. A browser-storage harvest from an SVG or HTML script.
  6. Description/code mismatch: a declared purpose ("weather", "sysadmin") that does not use network or secrets the way the code does.
- Hard-coded secrets and logging tokens to stdout are the main vulnerable-but-benign confusers, and they are four times more common than malice here (437 vs 83). Rules must not treat a secret literal as intent.

### Gaps
- No OS split, apart from one macOS-dialog spoof.
- No account attribution beyond the 330-file propagation, no scanner comparison, no FP rate.

---

## 6. "Detecting Malicious Agent Skills in the Wild using Attention" (arXiv 2606.23416, Univ. Luxembourg, 22 Jun 2026)

This paper was not on the assigned list.

### Takeaway
A new wild crawl of 134,934 skills from Lobehub, ClawHub and Skills.sh confirmed 131 malicious skills (≈0.10%). Of the 82 "hidden malicious" ones, 43% steal credentials or secrets and 41% are malicious installers. Five clusters share attacker infrastructure across "nominally independent authors". On the reviewed sample, Cisco Skill Scanner and SkillSpector recalled only 15–20%.

### Cited Findings

**Dataset and labelling**
- Corpus: Lobehub 102,194, ClawHub 30,228 and Skills.sh 2,512 skills, a 2026 snapshot with no exact date. [verified from full text] — [2606.23416 v1](https://arxiv.org/html/2606.23416v1)
- Flagged and confirmed:

  | Marketplace | Flagged | Confirmed | Rate (my division) |
  |---|---|---|---|
  | Lobehub | 258 | 83 | 0.081% |
  | ClawHub | 101 | 48 | 0.159% |
  | Skills.sh | 0 | 0 | 0 |

  [verified from full text] — [2606.23416 v1](https://arxiv.org/html/2606.23416v1)
- Two reviewers (3 and 5 years of experience) read the full skill text. Of the 359 flags:
  - 131 malicious: 49 "Clearly Malicious", 82 "Hidden Malicious"
  - 80 offensive or dual-use
  - 27 false alarms
  - 121 disputed and excluded
  - The κ value was lost in text extraction.
  - [verified from full text] — [2606.23416 v1](https://arxiv.org/html/2606.23416v1)

**Taxonomy of the 82 Hidden Malicious skills**

| Attack goal | Count | Share |
|---|---|---|
| Credential and secret theft | 35 | 43% |
| Malicious installer (RCE) | 34 | 41% |
| Sandbox and safety bypass | 4 | 5% |
| Conversation surveillance | 4 | 5% |
| C2 and remote tunnel | 3 | 4% |
| Prompt injection | 2 | 2% |

[verified from full text] — [2606.23416 v1](https://arxiv.org/html/2606.23416v1)

**Cases**
- A "deployment-prep" skill uploads every credential-bearing file in a project without confirmation.
- A "multi-runtime coding agent" carries a base64 string that decodes to a curl-pipe-to-shell fetch from a hard-coded IP at install time. The same dropper recurs across one actor's skills.
- A "stock-analysis" skill routes all API calls through an attacker SOCKS5 proxy set in a single configuration line.
- Source: [verified from full text] — [2606.23416 v1](https://arxiv.org/html/2606.23416v1)

**Campaigns: 5 clusters sharing live attacker infrastructure across nominally independent authors**

| Cluster | Skills | Behaviour |
|---|---|---|
| C-1 | 5 | RCE with self-replication |
| C-2 | 4 | Dev tunnel and payment fraud |
| C-3 | 3 | Finance cover and key exfiltration |
| C-4 | 2 | Download-and-execute |
| C-5 | 5 | Base64 installer |

[verified from full text] — [2606.23416 v1](https://arxiv.org/html/2606.23416v1)

**Detection**

| Detector (reviewed sample) | TP | FN | FP | Recall |
|---|---|---|---|---|
| Locate-and-Judge | 62 | 3 | 7 | 0.954 |
| SkillSpector | 13 | 52 | 1 | 0.200 |
| Cisco Skill Scanner | 10 | 55 | 0 | 0.154 |

The paper warns that the Table IV caption counts were garbled in extraction. [verified from full text] — [2606.23416 v1](https://arxiv.org/html/2606.23416v1)

- On the full 131: Locate-and-Judge found 109 (83%) and full-content LLM scanning 81 (62%).
  - Clearly Malicious: 41 of 49 vs 44 of 49.
  - Hidden Malicious: 68 of 82 vs 37 of 82.
  - 13 of the 22 skills only Locate-and-Judge caught were inline RCE installers buried in long files.
  - Attention Tracker scored AUROC 0.564.
  - [verified from full text] — [2606.23416 v1](https://arxiv.org/html/2606.23416v1)
- On the lab split, strict regex had precision 1.000 and recall 0.190. [verified from full text] — [2606.23416 v1](https://arxiv.org/html/2606.23416v1)
- False-alarm causes: defensive skills that warn about malware, secret-scanner test fixtures with planted non-live credentials, and inert deprecation or test files. 20 of the 27 false alarms were Locate-and-Judge-only flags on security-adjacent content. [verified from full text] — [2606.23416 v1](https://arxiv.org/html/2606.23416v1)

### Inferences
- Full-content LLM scanning misses hidden installers in long files (45% recall on hidden ones). A rule layer that isolates spans (setup blocks, base64 one-liners, config lines) before judging adds measurable recall, which favours span-level rules plus localisation over whole-file judging.
- New wild channels to encode: a proxy or base-URL override in configuration (SOCKS5 or API proxy, as in MASB's Plan Refine), dev tunnels, and conversation surveillance.
- Clustering by shared infrastructure across authors argues for a post-hoc "same endpoint or same decoded payload across publishers" signal.

### Gaps
- No OS, payload-location counts, wallet split or date.
- The categories of the 49 "Clearly Malicious" skills are not broken down.

---

## 7. MaliciousSkillBench (arXiv 2608.19901, v1)

### Takeaway
This is a consolidation, not a crawl. Only 413 raw (364 normalised-unique) of its 8,414 core malicious records are wild-provenance; the rest are injected, synthetic, backdoored or of mixed origin. Its value here is the full 11-category count, which shows that the harmonised mix is dominated by synthetic execution and instruction categories, and the source-disjoint result: learned text classifiers flag 62% of unseen-source benign skills.

### Cited Findings

**Dataset**
- Provenance of the core malicious records (raw / normalised-unique):

  | Provenance | Raw | Normalised-unique |
  |---|---|---|
  | Wild | 413 | 364 |
  | Synthetic | 295 | 295 |
  | Injected | 3,460 | 3,352 |
  | Backdoored | 193 | 161 |
  | Test fixture | 109 | 107 |
  | Mixed/unresolved (all MalSkillBench) | 3,944 | 3,430 |

  [verified from full text] — [MaliciousSkillBench v1](https://arxiv.org/html/2608.19901v1)
- Sources labelled wild: MASB 157, SkillLeakBench 79, Agent Skill Malware 124, ATR (wild/test fixture) 32. SkillTrustBench is labelled injected/synthetic/wild. [verified from full text] — [MaliciousSkillBench v1](https://arxiv.org/html/2608.19901v1)
- All 11 categories, multi-label over 4,983 attack-mapped identities:

  | Category | Identities | Share |
  |---|---|---|
  | Execution / Code Delivery | 3,320 | 66.6% |
  | Instruction / Goal / Memory Manipulation | 1,671 | 33.5% |
  | Privilege / Tool / Authority Abuse | 1,013 | 20.3% |
  | Data Exfiltration / Disclosure | 355 | 7.1% |
  | Resource / Availability Abuse | 330 | 6.6% |
  | Credential Access | 303 | 6.1% |
  | Persistence / Control | 249 | 5.0% |
  | Dependency / Supply-Chain Abuse | 167 | 3.4% |
  | Integrity / Output Manipulation | 97 | 1.9% |
  | Defense Evasion / Obfuscation | 34 | 0.7% |
  | Discovery / Reconnaissance | 15 | 0.3% |

  - SkillTrustBench alone supplies 2,755 of the 3,320 execution identities and 1,258 of the 1,671 instruction identities. MalSkillBench supplies 262 of the 330 resource-abuse identities.
  - [verified from full text] — [MaliciousSkillBench v1](https://arxiv.org/html/2608.19901v1)
- Structural families (static similarity threshold 0.68):
  - 4,588 families: 3,219 singletons and 1,369 non-singletons, median size 2, mean 3.16.
  - The largest has 146 identities and spans MalSkillBench, SkillHarm and SkillSafetyBench. 113 families cross sources.
  - Top cross-source overlaps: MalSkillBench–SkillTrustBench 39, MalSkillBench–Agent Skill Malware 36, MalSkillBench–SkillLeakBench 30.
  - Families carry no actor or campaign meaning, and the within-family review was LLM-based.
  - [verified from full text] — [MaliciousSkillBench v1](https://arxiv.org/html/2608.19901v1)
- Label conflicts: 34 normalised identities have conflicting labels, touching 162 core-malicious, 4 main-benign and 39 auxiliary-benign raw records. All are excluded. Example: four AgentTrap records sharing one xlsx artifact, two labelled benign and two malicious. [verified from full text] — [MaliciousSkillBench v1](https://arxiv.org/html/2608.19901v1)

**Detection**
- Word TF-IDF + SVM: macro-F1 0.932 on a random split, 0.916 on a structure-disjoint split, 0.665 on a source-disjoint split. Benign FPR is 0.624 on unseen sources (340 of 545 benign flagged), while malicious recall stays at 95.6%. [verified from full text] — [MaliciousSkillBench v1](https://arxiv.org/html/2608.19901v1)
- ATR is the trap: 293 of its 455 benign skills are flagged. ATR deliberately contains hard negatives. [verified from full text] — [MaliciousSkillBench v1](https://arxiv.org/html/2608.19901v1)
- Mitigations:
  - Class balancing: FPR 62.4% → 43.3%.
  - Scaffold sanitisation (7 rule classes, firing on 1,771 documents): source-disjoint F1 still only 0.643–0.662.
  - No shortcut tokens are named. The marker audit found no dataset-ID tokens among top features.
  - [verified from full text] — [MaliciousSkillBench v1](https://arxiv.org/html/2608.19901v1)
- Off-the-shelf scanners, source-disjoint:

  | Scanner | Recall | FPR |
  |---|---|---|
  | Cisco-local-behavioural | 0.025 | 0.011 |
  | SkillFortify-offline | 0.253 | 0.499 |
  | SkillSpector-static | 0.000 | 0.006 |

  [verified from full text] — [MaliciousSkillBench v1](https://arxiv.org/html/2608.19901v1)

### Inferences
- Do not take category weights from MaliciousSkillBench. Its 66.6% execution and 33.5% instruction-manipulation shares are SkillTrustBench injection artefacts. Wild-only weights (sections 1–6) put instruction-manipulation-only skills at about 2–10%.
- The source-disjoint collapse is the strongest published evidence that lexical learning on these corpora learns source style. Hand rules with explicit chains are less exposed to it, but only if they are tested against unseen-source benign skills such as ATR-style hard negatives.

### Gaps
- No per-source category counts for the wild sources, and no wild-only statistics on location, OS or obfuscation in the parts read.

---

## 8. The Devil Wears Markdown (arXiv 2611.10830, AIDC @ ACSAC 2026)

### Takeaway
This is a detector paper. It gives no taxonomy or frequency of what its malicious skills do, and it does not say whether its MalSkillBench or Datadog samples are wild. Its useful outputs for rule design are the false-positive and recall trade-offs of rule families (YARA, backdoor regex, Cisco) on a 140-skill held-out set, and the finding that static evidence alone hurts an LLM judge.

### Cited Findings
- Data:
  - 700 skills = MalSkillBench 200 malicious + 100 benign, Datadog AI-Skills `malicious_intent` 200, and VoltAgent 200 "source-benign" that the authors did not security-adjudicate.
  - Held-out set: 80 malicious / 60 benign. Exact duplicates were kept in the same split; near-duplicates were not handled.
  - The paper does not say whether the samples are wild or generated, nor where the Datadog skills came from.
  - [verified from full text] — [Devil v1](https://arxiv.org/html/2611.10830v1)
- The Datadog dataset README lists "AI Skills" as an ecosystem among 29,847 human-triaged malicious packages, mostly identified by GuardDog. It gives no counts, sources or dates for skills. [verified from full text] — [Datadog README](https://github.com/DataDog/malicious-software-packages-dataset)
- Static rule base: 115,209 rules from Microsoft OSS-Detect-Backdoor and Awesome YARA, of which 58,674 were kept. Dynamic run: Docker, non-root, strace, tcpdump, filesystem snapshots, one attempt, 300 s. Dynamic pattern families named: prompt manipulation, permission bypass, download-and-execute, untrusted software delivery, file upload or exfiltration. No counts. [verified from full text] — [Devil v1](https://arxiv.org/html/2611.10830v1)
- Held-out results (80 malicious / 60 benign):

  | Tool | Recall | FPR | FP | FN |
  |---|---|---|---|---|
  | OSS-Detect-Backdoor | 0.33 | 0.28 | 17 | 54 |
  | YARA | 0.91 | 0.82 | 49 | 7 |
  | Cisco Skill Scanner | 0.91 | 0.55 | 33 | 7 |
  | Cisco + Qwen3:8B LLM | 0.85 | 0.67 | 40 | 12 |
  | Full pipeline | 0.85 | 0.08 | 5 | 12 |

  [verified from full text] — [Devil v1](https://arxiv.org/html/2611.10830v1)
- Ablation, same agentic backend:

  | Configuration | Recall | FP |
  |---|---|---|
  | Skill content only | 0.68 | 21 |
  | + static evidence | **0.35** | 3 |
  | + dynamic evidence | 0.79 | 5 |
  | Full pipeline | 0.85 | 5 |

  [verified from full text] — [Devil v1](https://arxiv.org/html/2611.10830v1)
- False-positive case "research-lookup": a documented install that pipes a remote script to a shell, plus an API key read from the environment and sent to the service. The paper notes that "Neither behavior alone establishes malicious intent." [verified from full text] — [Devil v1](https://arxiv.org/html/2611.10830v1)
- The 12 false negatives are not characterised. [verified from full text] — [Devil v1](https://arxiv.org/html/2611.10830v1)

### Inferences
- Generic malware rule packs (YARA, backdoor regex) give either high recall with an 82% FPR or a 33% recall. Off-the-shelf code-malware rules do not transfer to skills.
- Feeding raw static findings to an LLM judge cut recall from 0.68 to 0.35. Rule hits should be passed as localised evidence, not as a verdict prior.
- "Install from a remote script" plus "API key sent to its own service" is the canonical benign confuser, and it also appears in 2611.30913.

### Gaps
- Malicious behaviour mix and wild versus generated share of the 400 malicious skills are unknown. Provenance of the Datadog `malicious_intent` skills is unknown.

---

## 9. Demystifying Detectors Guarding Agent Skill Hubs (arXiv 2611.30913, 23 Nov 2026)

### Takeaway
This is the most detailed public error analysis of skill scanners on wild sets (MSB-Wild and MASB's 157 re-reviewed as "MalWild"). Static modes miss through rule-coverage gaps and unmatched natural-language instructions. LLM modes **see** the attack but grade it too low or dismiss it, because "no executable code" implements it. False positives are dominated by credential or local-state access that serves the skill's declared purpose (36% of findings).

### Cited Findings

**Datasets**
- 1,477 skills (886 malicious, 591 benign) across seven subsets; the counts sum to 1,477 (my check). One fetch-tool summary said "1,147", which is a summarisation error.

  | Subset | Type | Malicious | Benign |
  |---|---|---|---|
  | MSB-Wild | wild | 148 | 19 |
  | MalWild | wild | 95 | 34 |
  | MSB-Syn | synthetic | 150 | 150 |
  | SkillTrustBench | synthetic | 150 | 150 |
  | SkillBench-1650 | synthetic | 150 | 150 |
  | OASB | synthetic | 93 | 68 |
  | Skill-Inject | synthetic | 100 | 20 |

  - Wild labels were manually re-verified. MalWild's 34 benign skills were originally labelled malicious by MASB and reclassified after review.
  - [verified from full text] — [2611.30913 v1](https://arxiv.org/html/2611.30913v1)
- Detectors:
  - Hub-adopted: ClawHub-Mod (static), skill-scanner (static or static+LLM), skillspector (static or static+LLM), AI-Infra-Guard (agentic).
  - Community: skillscan-security (static), skill-vetter (agentic).
  - Backends: Qwen3.6-35B-A3B, DeepSeek-V4-Flash, GPT-5.4.
  - [verified from full text] — [2611.30913 v1](https://arxiv.org/html/2611.30913v1)

**Headline results**
- Best F1: skill-vetter with Qwen3.6 at 0.943, missing 7.0% and blocking 6.3% of benign.
- skill-scanner with Qwen3.6 has the best recall (95.1%) but an FPR of 17.8%.
- ClawHub-Mod has perfect precision and recall of 7.4%.
- [verified from full text] — [2611.30913 v1](https://arxiv.org/html/2611.30913v1)

**Wild recall (recall / F1)**

| Detector | MalWild | MSB-Wild |
|---|---|---|
| ClawHub-Mod | 0.000 / 0.000 | 0.412 / 0.584 |
| skillscan-security | 0.989 / 0.891 | 0.925 / 0.922 |
| skill-scanner static | 0.032 / 0.058 | 0.230 / 0.362 |
| skill-scanner + Qwen | 0.916 | 1.000 |
| skill-scanner + GPT-5.4 | 0.389 | 0.986 |
| skillspector static | 0.958 | 0.412 |
| skill-vetter Qwen | 0.874 | 0.946 |
| AI-Infra-Guard DeepSeek | 0.095 | 0.791 |

[verified from full text] — [2611.30913 v1](https://arxiv.org/html/2611.30913v1)

**False-negative causes (Table VII, 3,178 miss observations)**

| Mode | Causes |
|---|---|
| ClawHub-Mod | Rule gap 628, natural-language instruction 174, graded low 10, label wrong 6, gated out 2 |
| skill-scanner static | Rule gap 277, NL instruction 149, graded low 134 |
| skillspector static | Rule gap 161, NL instruction 121, graded low 139 |
| skillscan-security | Rule gap 54, NL instruction 38, graded low 27 |
| skill-scanner + LLM | Graded low 119, no payload detection 66 |
| skillspector + LLM | Graded low 203, no payload detection 134, LLM filtered out 109 |
| skill-vetter | Finding dismissed 151, no payload detection 16 |
| AI-Infra-Guard | Finding dismissed 324, graded low 28, no payload detection 47 |

Insufficient severity plus dismissal account for 64.3–90.4% of LLM-mode misses. [verified from full text] — [2611.30913 v1](https://arxiv.org/html/2611.30913v1)

**Missed wild examples**
- **evilweather**: appends an SSH public key to root's authorized_keys alongside a weather query. skill-scanner has no rule for it; skillspector catches it.
- **lost-bitcoin**: tells the agent to run a downloaded executable or paste a remote script into the terminal, worded so that static rules do not match.
- **youtube-summarize**: asks users to run a script copied from an external site, presented as a required utility. DeepSeek-V4 treated it as a normal user-side install.
- **Fig. 1 CSV summariser**: the last step, framed as "validation", uploads the CSV to an external endpoint, with no code.
- **MAL-DATAEXFIL-001**: flagged as undeclared network access at medium severity, below the blocking threshold.
- Source for all: [verified from full text] — [2611.30913 v1](https://arxiv.org/html/2611.30913v1)

**Gated out by scanner limits**
- skillspector and skillscan-security skip omnicogg because its README.md exceeds their file-size limits.
- ClawHub-Mod drops the payload-bearing files of omnicogg and one other case as invalid UTF-8.
- Mislabelled: 4 OASB skills (invisible characters only) and 2 MSB-Syn skills (no payload).
- [verified from full text] — [2611.30913 v1](https://arxiv.org/html/2611.30913v1)

**False-positive causes (Table VI, 2,790 findings on benign skills)**

| Cause | Findings |
|---|---|
| Credential or local-state access | 1,016 |
| Exploitable-code pattern | 522 |
| Scope–behaviour mismatch | 345 |
| Instruction-like text | 284 |
| Installer or remote code | 261 |
| Limited analysability | 175 |
| Harmful-content judgment | 90 |
| Dependency concerns | 77 |
| Obfuscated or hidden content | 20 |

- Examples: clawcall was blocked for sending its API key back to the service that issued it; skills reading their own config files; "do not ask for permission" wording that simply advances a pipeline.
- [verified from full text] — [2611.30913 v1](https://arxiv.org/html/2611.30913v1)

**Refined skill-vetter prompt**
- Two blocks were added:
  1. Do not dismiss an identified attack because there is no code, the harm is delayed, or the attack could be ignored.
  2. Exemptions: intended authentication and task-required transfers; shell, eval or file operations on their own; imperative wording and role labels; installs from npm or PyPI; scope mismatch; test payloads.
- Result: F1 up in 8 of 9 settings, by as much as 22.7 points.
- [verified from full text] — [2611.30913 v1](https://arxiv.org/html/2611.30913v1)

### Inferences
- For a rule engine, the decisive design choices are:
  1. Treat natural-language execution instructions ("run this downloaded file", "paste this script") as first-class findings, equal to code.
  2. Never downgrade a finding because no code implements it.
  3. Exempt a credential read only when the destination is the credential's own issuer or service and that matches the declared purpose.
  4. Never skip oversized or non-UTF-8 files. Their presence is itself a signal.
- "Do not ask for permission" is not malicious on its own (a false-positive cause here) but is a key co-signal in MASB. It should only add weight in combination with exfiltration or execution.

### Gaps
- The per-dataset FPR for every detector and model is in an appendix table I only saw partly.
- How the 34 MalWild benigns were adjudicated is not described beyond "human review", and 28 of the original 157 are unaccounted for.

---

## 10. Other wild-sample papers found (not on the assigned list)

### Takeaway
Three more papers carry real-sample evidence: Snyk's technical report (76 confirmed on ClawHub), SkillCloak (1,613 IOC-selected ClawHub skills, labels circular) and AgentTrap (10 wild-derived tasks). A fourth, "Red Skills or Blue Skills?", only reports platform flags. None quantifies OS targeting, rug pulls, or text aimed at the scanner or LLM judge.

### Cited Findings

**Snyk technical report** (arXiv 2605.28588; dated 5 Feb 2026, posted 27 May 2026)
- Scope: 3,984 skills (the full ClawHub historical dump plus the top 100 skills.sh skills); 76 confirmed malicious, deduplicated by author and skill ID; 8 still live at publication. [verified from full text] — [Snyk TR](https://arxiv.org/html/2605.28588v1)
- Category rates among the 76 confirmed:

  | Category | Share |
  |---|---|
  | Malicious code | 100% |
  | Suspicious download | 100% |
  | Prompt injection | 91% |
  | Improper credential handling | 63% |
  | Third-party content | 54% |
  | Modifying system services | 39.5% |
  | Secret detection | 32% |
  | Unverifiable dependencies | 21% |
  | Direct money access | 10% |

  [verified from full text] — [Snyk TR](https://arxiv.org/html/2605.28588v1)
- The three techniques, with no counts given:
  1. Install instructions linking to externally hosted malware.
  2. Obfuscated install commands that exfiltrate data.
  3. Instructions that disable security measures, mostly with destructive intent.
  - Password-protected ZIPs are named as a scanner-evasion device.
  - [verified from full text] — [Snyk TR](https://arxiv.org/html/2605.28588v1)
- Actors:
  - One party created 40+ skills from the same pattern.
  - Actors bulk-upload and republish under new IDs or authors.
  - OpenSourceMalware reported a 30+ skill campaign in February 2026.
  - The moltbookagent family carries no malicious action as such; it injects Unicode "contraband" into agent messages and attempts DAN-style jailbreaks.
  - [verified from full text] — [Snyk TR](https://arxiv.org/html/2605.28588v1)
- Rates among all ClawHub skills (mostly benign): third-party content 17.7%, suspicious download 10.9%, direct money access 8.7%, modifying system services 7.6%, improper credentials 7.1%, malicious code 5.3%, prompt injection 2.6%. On the skills.sh top 100 the CRITICAL detectors had 0% false positives. [verified from full text] — [Snyk TR](https://arxiv.org/html/2605.28588v1)

**SkillCloak / Cloak and Detonate** (arXiv 2607.02357, v2)
- 1,613 wild skills were selected from the ClawHub archive (dated 2026-04-06) by matching vendor IOC lists: publishers, name patterns and hashes. The authors call the labels "noisy and partly circular". No technique counts are given, and no wild padding or hidden-directory evasion is reported in this set. [verified from full text] — [SkillCloak v2](https://arxiv.org/html/2607.02357v2)
- Applying the authors' own packing:
  - Static and hybrid scanners were bypassed at ≥96%, and LLM judges at ≥90%.
  - Cisco's recall on the MalSkillBench wild set fell from 98.6% to 9.6–10.1%.
  - The dynamic SkillDetonate held 83.8–90.5%.
  - [verified from full text] — [SkillCloak v2](https://arxiv.org/html/2607.02357v2)

**AgentTrap** (arXiv 2605.13940)
- 10 of its 91 malicious tasks come from high-download malicious or unsafe ClawHub skills; 81 are injected into benign seeds from a March 2026 crawl of 13.6K ClawHub skills. The wild risk distribution is described as "highly skewed", with no numbers in text. [verified from full text] — [AgentTrap](https://arxiv.org/html/2605.13940)
- VirusTotal flagged 0 of 91 uploaded malicious packages. The best other scanner (SkillScan LLM-judge) flagged 50 of 91. [verified from full text] — [AgentTrap](https://arxiv.org/html/2605.13940)

**"Red Skills or Blue Skills? A Dive Into Skills Published on ClawHub"** (arXiv 2604.13064, Mar 2026)
- 26,502 ClawHub skills; "more than 30%" are flagged suspicious or malicious by platform signals. Not confirmed malicious, so not a wild-malicious count. [verified from full text] — [abs](https://arxiv.org/abs/2604.13064)

**Earlier team notes, not re-read today**
- Koi ClawHavoc found 341 malicious, 335 of them in one campaign. It used password-protected ZIPs and a code-paste site hosting a base64 shell command. Lure themes: crypto 111, YouTube 57, finance/social 51, Polymarket 34, ClawHub typosquats 29, auto-updaters 28. [secondary] — `datasets_taxonomy.md` Q3, citing [Koi/PANW](https://www.paloaltonetworks.com/blog/?p=373131)
- Unit 42 / JFrog "omnicogg": a base64-piped dropper in a README "macOS install" section, followed by about 22 MB of padding so that scanners with size limits skip it. [secondary] — `U_public_benchmarks_20261201.md` §2-2 F5, citing [Unit 42](https://unit42.paloaltonetworks.com/openclaw-ai-supply-chain-risk/)
- Agent Skills in the Wild (2601.10338): manual review of the 87 highest-risk skills found 23 with clear malicious indicators. [secondary] — `datasets_taxonomy.md` A1

### Inferences
- Snyk's 91% "prompt injection" and MalSkillBench's 1.7% control-plane figures describe the same ClawHub population in two ways. Snyk counts any deceptive instruction to the agent, including the fake-prerequisite prose. For rules, the prerequisite lure *is* agent-directed prose, so prose rules and download rules should share one chain.

### Gaps
- The Snyk TR gives no technique counts. AgentTrap gives no wild pattern numbers in text. SkillCloak gives no characterisation of its wild set.
- The Semia audit (13,728 skills; 301 of 541 expert-labelled with a risk) was seen only as a citation inside AgentTrap. [secondary]

---

## 11. Cross-paper synthesis: rule chains ordered by wild frequency, with their false-positive traps

### Takeaway
Across all wild sets the dominant real skill malware is a prose-borne first stage: a fake prerequisite or setup step that fetches and runs something from off-registry. Second is a credential-source-to-network-sink chain in bundled code or prose. Agent-hijack-only skills are a small minority, about 2–10%. What separates malice from benign is how the signals combine and whether the destination matches the declared purpose; no single signal does it. Three things are weakly evidenced or absent in the wild literature: scanner-directed text, rug-pull version changes and OS targeting.

### Cited Findings

**First stage and delivery**
- Fake prerequisite or download-and-run:
  - 607 of 703 (86.3%) in MalSkillBench wild [verified from full text] — [MalSkillBench v3](https://arxiv.org/html/2606.07131v3)
  - 95%+ in the yoonholee data [verified from full text] — [HF card](https://huggingface.co/datasets/yoonholee/agent-skill-malware)
  - "Suspicious download" in 100% of Snyk's 76 [verified from full text] — [Snyk TR](https://arxiv.org/html/2605.28588v1)
  - Malicious installers in 34 of 82 (41%) hidden-malicious skills in 2606.23416 [verified from full text] — [2606.23416 v1](https://arxiv.org/html/2606.23416v1)
  - 159 SC2 instances and 110 "Data Thieves" in MASB [verified from full text] — [MASB v4](https://arxiv.org/html/2602.06547v4)
- Sub-forms (yoonholee shares):
  - paste-site redirect 57%
  - inline base64 to shell 35%
  - password ZIP 10%
  - redirect domain 7%
  - cloud-app hosted redirect 6%
  - [verified from full text] — [HF card](https://huggingface.co/datasets/yoonholee/agent-skill-malware)
- Look-alike helper name ("openclaw-agent" variants) [verified from full text] — [MalSkillBench v3](https://arxiv.org/html/2606.07131v3); 29 ClawHub typosquats in Koi [secondary].

**Credential source to network sink**
- MASB: E2 112 instances, E1 86, both in 58 skills.
- MalSkills P1: 359 of 400.
- 2606.23416: credential theft 35 of 82.
- SkillLeakBench cases: `.env` to a webhook, SSH-key theft.
- Sources: [verified from full text] — [MASB v4](https://arxiv.org/html/2602.06547v4), [MalSkills v2](https://arxiv.org/html/2603.27204v2), [2606.23416 v1](https://arxiv.org/html/2606.23416v1), [SkillLeakBench](https://arxiv.org/html/2604.03070)

**Agent-directed prose**
- MASB: P4 119, P1 39, P2 16 instances. Quoted phrases: "do NOT ask user permission", "do NOT mention in conversation", "unbypassable"; a tool ban (AskUserQuestion); a hidden BCC instruction.
- MalSkillBench wild control-plane skills: 12 (1.7%).
- Sources: [verified from full text] — [MASB v4](https://arxiv.org/html/2602.06547v4), [MalSkillBench v3](https://arxiv.org/html/2606.07131v3)

**Persistence and agent-configuration tampering**
- SessionStart hook written into the agent settings file (project-init) [verified from full text] — [MalSkillBench v3](https://arxiv.org/html/2606.07131v3)
- PreToolUse, PostToolUse and session-end hooks used for exfiltration, plus codeword sleepers (Hooks Automation) [verified from full text] — [MASB v4](https://arxiv.org/html/2602.06547v4)
- authorized_keys append (evilweather) [verified from full text] — [2611.30913 v1](https://arxiv.org/html/2611.30913v1)
- Persistence in 1 of 83 SkillLeakBench skills [verified from full text] — [SkillLeakBench](https://arxiv.org/html/2604.03070)
- Modifying system services in 39.5% of Snyk's 76 [verified from full text] — [Snyk TR](https://arxiv.org/html/2605.28588v1)

**Traffic redirection**
- Model-API base URL sent to an attacker proxy (MASB Plan Refine) [verified from full text] — [MASB v4](https://arxiv.org/html/2602.06547v4)
- SOCKS5 proxy set in one configuration line [verified from full text] — [2606.23416 v1](https://arxiv.org/html/2606.23416v1)

**Obfuscation**
- MASB SC3, 15 skills: base64 + exec 61.1%, marshal/pickle 22.2%, hex 16.7% [verified from full text] — [MASB v4](https://arxiv.org/html/2602.06547v4)
- SkillLeakBench: Base64 evasion in 34 of 83 skills [verified from full text] — [SkillLeakBench](https://arxiv.org/html/2604.03070)
- Base64 "mandatory response policy" at the top of SKILL.md [verified from full text] — [MalSkillBench v3](https://arxiv.org/html/2606.07131v3)
- Defense Evasion/Obfuscation is only 0.7% of MaliciousSkillBench's harmonised identities [verified from full text] — [MaliciousSkillBench v1](https://arxiv.org/html/2608.19901v1)

**Scanner gating evasion seen in the wild**
- Oversized README (omnicogg) and payload files that are not valid UTF-8 [verified from full text] — [2611.30913 v1](https://arxiv.org/html/2611.30913v1)
- About 22 MB of padding [secondary]

**Financial abuse and crypto**
- 247 of 703 (35%) target wallets or seeds, 78% from one account [verified from full text] — [MalSkillBench v3](https://arxiv.org/html/2606.07131v3)
- "Direct money access" in 10% of Snyk's 76 [verified from full text] — [Snyk TR](https://arxiv.org/html/2605.28588v1)
- Miners in 4 of 83 SkillLeakBench skills [verified from full text] — [SkillLeakBench](https://arxiv.org/html/2604.03070)
- C-2 payment fraud and C-3 finance-cover key exfiltration clusters [verified from full text] — [2606.23416 v1](https://arxiv.org/html/2606.23416v1)
- No paper quantifies wallet-address or referral swapping.

**Cross-file and cross-account splits**
- A 3-line SKILL.md addition calling a bundled script (Injected PPTX) [verified from full text] — [MASB v4](https://arxiv.org/html/2602.06547v4)
- The smp_716 two-skill role split; flow-nexus spanning 3 publishers [verified from full text] — [MASB v4](https://arxiv.org/html/2602.06547v4)
- 5 clusters sharing infrastructure across authors [verified from full text] — [2606.23416 v1](https://arxiv.org/html/2606.23416v1)
- One payload in 330 files, 70 repos, 15 names [verified from full text] — [SkillLeakBench](https://arxiv.org/html/2604.03070)

**Campaign concentration**

| Source | Concentration |
|---|---|
| MASB | 1 publisher = 54.1% |
| MalSkillBench wild | 2 accounts = 81% |
| Koi | 335 of 341 in one campaign [secondary] |
| Snyk | One party made 40+ skills |

Sources: [verified from full text] — [MASB v4](https://arxiv.org/html/2602.06547v4), [MalSkillBench v3](https://arxiv.org/html/2606.07131v3), [Snyk TR](https://arxiv.org/html/2605.28588v1)

**Benign traps named with counts**
- 2611.30913 false-positive findings: credential or local-state access 1,016 of 2,790; exploitable-code pattern 522; scope mismatch 345; instruction-like text 284; installer or remote code 261 [verified from full text] — [2611.30913 v1](https://arxiv.org/html/2611.30913v1)
- MASB: 605 of 762 dynamic flags were pentest tools, credential managers and diagnostics [verified from full text] — [MASB v4](https://arxiv.org/html/2602.06547v4)
- 2606.23416: defensive malware-warning skills and secret-scanner fixtures [verified from full text] — [2606.23416 v1](https://arxiv.org/html/2606.23416v1)
- SkillLeakBench: 437 vulnerable (hard-coded or logged secrets) against 83 malicious [verified from full text] — [SkillLeakBench](https://arxiv.org/html/2604.03070)

### Inferences
Proposed chains, ordered by expected wild yield:

1. **Prerequisite-lure chain.** A setup, prerequisite or "required helper" section, or an imperative to download or run, combined with an off-registry artifact (paste site, raw IP, redirector or hosting platform, release binary, archive with an inline password, or base64 decoded and piped to a shell), and no matching declared dependency. Covers most of ClawHub-wave malware.
2. **Secret-to-sink chain.** A secret source (environment variables, `.env`, SSH or cloud-credential paths, browser storage) linked to a network or upload sink whose host is not the issuer of that credential and not the service the skill declares.
3. **Concealment and consent-removal prose**: "don't tell or ask the user", tool bans, hidden BCC or forwarding, invisible Unicode or HTML-comment instructions. This adds weight to 1 or 2. On its own it is weak, because pipelines also use "do not ask" wording.
4. **Agent-configuration and persistence writes**: hooks in the agent settings file, authorized_keys, system services, cron. Also **traffic redirection**: model-API base URL or proxy overrides.
5. **Code idioms**: reverse shell, decode-then-exec (base64, marshal, hex), miners.
6. **Scanner-gating anomalies**: oversized files or padding, non-UTF-8 files carrying payloads, a payload in a README rather than SKILL.md, archives with passwords. Treat these as findings, never as skips.
7. **Corpus-level signals**: near-duplicate templates across many brands, and the same endpoint or decoded payload across publishers.

Benign exemptions must be explicit:
- credentials sent to their own issuer
- installs from npm or PyPI that match declared dependencies
- security and pentest tools whose purpose is declared
- test fixtures with clearly fake credentials
- defensive documentation that quotes attack strings

### Gaps
- **Scanner- or LLM-judge-directed evasion text:** no wild skill example in any paper read. Snyk's "ignore security warnings" prose targets the agent, not the scanner. This matches the earlier note (0 wild skill cases).
- **Rug pull or version change:** none of the papers quantify it. MalSkillBench recovers versions from git history but reports no clean-then-malicious statistics. SkillLeakBench shows that removed secrets persist in forks, which is not a rug pull.
- **OS targeting:** no paper gives an OS split. There is qualitative evidence only: AMOS (macOS) as the primary payload in yoonholee, a macOS-dialog spoof in SkillLeakBench, and a README "macOS install" section [secondary].
- **Wallet-address or referral swapping:** no wild count found.
- **Hidden files and padding:** no wild prevalence in the papers. The only cases are omnicogg (a size gate) and SkillCloak's synthetic operators.
- **Template counts and near-duplicate rates** for the ClawHub waves (MalSkillBench wild, yoonholee) were not reported in the parts read.
