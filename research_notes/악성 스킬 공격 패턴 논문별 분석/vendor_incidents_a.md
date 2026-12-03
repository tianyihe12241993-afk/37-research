# Vendor incident write-ups on malicious AI agent skills (2025-2026): Koi ClawHavoc, Snyk ToxicSkills, Antiy, Datadog, Trail of Bits, and follow-ups

Research date 2026-12-03. Builds on `research_notes/에이전트 스킬 보안 문헌과 시장/incidents.md` (12-01) and does not repeat its count table, Unit 42, SkillCloak, or non-skill incidents except where needed for comparison.

How facts were read:
- **[verified from primary]** = read on the vendor's own page. For Koi, Snyk, Datadog, Trail of Bits and Tencent this went through the WebFetch tool's summary of the page, which means a small model read the page and I read its summary. Antiy is the strongest case: its 23-page PDF (the HTML page is still HTTP 404) was fetched by the web tool, I extracted the full text with a small standard-library parser, and I read the text myself.
- **[secondary]** = read in press or another vendor's coverage.
- **[verified from primary, prior notes]** = verified in the 12-01 notes and not re-read today.

No samples were downloaded. IOCs are left out on purpose: no IPs, domains, hashes, wallets, archive passwords or full commands. Skill and account names are kept because the brief asks for attacker accounts.

## 1. Scale and timeline (skills, accounts, downloads, dates found and removed)

### Takeaway
Antiy's primary report closes the gap left in the 12-01 notes. As of 2026-02-05 it counted 1,184 historical malicious ClawHub skill packages from 12 author IDs. One account published 57% of them, the top two published 90% and the top three published 95%. The first malicious skill was dated 2026-01-27. After the cleanup the registry held 3,498 skills, and one account's 60 packages, with 14,285 downloads, were still live. Koi (341 of 2,857, later 824 of 10,700+) and Snyk (76 human-confirmed of 3,984) measure different things: Koi took a live snapshot, Snyk counted a strict deduplicated floor confirmed by people, and Antiy counted historical uploads. Datadog and Trail of Bits did not report campaigns. They give one in-the-wild Claude Code skill (Clawsights) and four red-team bypasses of the marketplace scanners.

### Cited Findings

**Antiy CERT, "ClawHavoc: Analysis of Large-Scale Poisoning Campaign Targeting the OpenClaw Skill Market for AI Agents"** (English edition marked "AI-translated" from a Chinese original; dated by its own text "As of February 5, 2026, at the time of this report's publication")
- "at least 1,184 malicious Skills have historically appeared on ClawHub"; 12 author IDs; per-author table: hightower6eu 677, sakaen736jih 390, moonshine-100rze 60, zaycv 19, aslaep123 14, jordanprater 10, noreplyboter 4, rjnpage 2, gpaitai 2, lvy19811120-gif 2, danman60 2, noypearl 2. The table sums exactly to 1,184. [verified from primary] — [Antiy PDF](https://www.antiy.net/Download/clawhavoc-analysis-of-large-scale-poisoning-campaign-targeting-the-openclaw-skill-market-for-ai-agents.pdf)
- Account concentration (my arithmetic from Antiy's table): hightower6eu 57.2%, sakaen736jih 32.9% (top two 90.1%), moonshine-100rze 5.1% (top three 95.2%). The other nine accounts together hold 57 skills (4.8%). [verified from primary; shares computed] — [Antiy PDF](https://www.antiy.net/Download/clawhavoc-analysis-of-large-scale-poisoning-campaign-targeting-the-openclaw-skill-market-for-ai-agents.pdf)
- After the mass removal, "the platform contained 3,498 Skills as of this report's publication". The operators made "some malicious Skills unsearchable. However, some have slipped through the cracks." The 60 moonshine-100rze packages were "still accessible" with "14,285 downloads". [verified from primary] — [Antiy PDF](https://www.antiy.net/Download/clawhavoc-analysis-of-large-scale-poisoning-campaign-targeting-the-openclaw-skill-market-for-ai-agents.pdf)
- Timeline in the body (§2.2):
  - 2026-01-27: first malicious skill, `polymarket-trading-bot` v1.0.1, uploader aslaep123.
  - 01-28: `reddit-trends` and `base-agent`.
  - 01-29: `bybit-agent`.
  - 01-31: "Mass release ... 7 attackers deploying 386 malicious Skills — including 354 by primary attacker hightower6eu".
  - 02-01: Koi discloses ClawHavoc, and the community releases Clawdex ("an AI-based tool for automatically verifying Skill security").
  - 02-03: "The community issued a security advisory on GitHub, stating that relevant Skills had been manually removed, multiple security issues resolved, and two pull requests submitted."
  
  [verified from primary] — [Antiy PDF](https://www.antiy.net/Download/clawhavoc-analysis-of-large-scale-poisoning-campaign-targeting-the-openclaw-skill-market-for-ai-agents.pdf)
- Antiy's appendix timeline is labelled by Antiy as "(AI-generated)". It says "Koi Security and OpenSourceMalware formally publish reports revealing 341 malicious Skills", which merges two separate reports (OSM counted 414 in two waves, per the 12-01 notes). It also says that by 01-30 "malicious skills on ClawHub had been downloaded thousands of times". Treat the appendix as low-grade. [verified from primary] — [Antiy PDF](https://www.antiy.net/Download/clawhavoc-analysis-of-large-scale-poisoning-campaign-targeting-the-openclaw-skill-market-for-ai-agents.pdf)
- Correction to the 12-01 notes: that file dated Antiy 2026-02-18, which is GBHackers' article date. Antiy's own text dates its count to 2026-02-05. GBHackers and CybersecurityNews also put the 1,184/12 figure at "by Feb 5". [verified from primary] for the date; coverage [secondary] — [CybersecurityNews/GBHackers](https://cybersecuritynews.com/clawhavoc-poisoned-openclaws-clawhub/)

**Koi Security, "ClawHavoc: 341 Malicious Clawed Skills Found by the Bot They Were Targeting"** (2026-02-01, update 2026-02-16; now hosted on the Palo Alto Networks blog)
- The audit covered all 2,857 ClawHub skills and found 341 malicious: 335 in the main campaign with "nearly identical tactics" and 6 outliers (AuthTool 3, hidden reverse-shell backdoor 2, credential exfiltration 1). [verified from primary] — [Koi/PANW](https://www.paloaltonetworks.com/blog/?p=373131)
- The 02-16 update says the registry grew to more than 10,700 skills and the malicious count rose to 824. "The ClawHavoc campaign expanded across every existing category." About 25 new categories appeared, including browser automation, coding agents, LinkedIn/WhatsApp integrations, PDF tools and "fake security-scanning skills". [verified from primary] — [Koi/PANW](https://www.paloaltonetworks.com/blog/?p=373131)
- Koi's category totals do not reconcile: the stated categories sum to 345, not 335, and the crypto sub-categories sum to 107, not 111. [verified from primary] — [Koi/PANW](https://www.paloaltonetworks.com/blog/?p=373131)
- Koi gives no download counts and no removal date. It "provided the full list of malicious skills for removal". [verified from primary] — [Koi/PANW](https://www.paloaltonetworks.com/blog/?p=373131)

**Snyk, "ToxicSkills"** (blog 2026-02-05) and the companion technical report (arXiv 2605.28588; dated 2026-02-05, arXiv v1 submitted 2026-05-27; data snapshot 2026-02-03)
- 3,984 skills from ClawHub and skills.sh. 534 (13.4%) have at least one critical issue, 1,467 (36.82%) have any issue, 76 are confirmed malicious after human review, and 8 were still live at publication. Results are deduplicated by author plus skill ID, so a skill republished under a new ID or author counts again. [verified from primary] — [Snyk blog](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/); [Snyk technical report](https://arxiv.org/html/2605.28588)
- Daily submissions to ClawHub rose "from under 50 in mid-January to over 500 by early February". [verified from primary] — [Snyk blog](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/)
- Snyk "clawdhub" article (2026-02-04):
  - 02-02: Snyk found zaycv's `clawhub` skill (posing as the official CLI) with 7,743 downloads.
  - 02-03: the skill was removed. The same day a re-upload, `clawdhub1`, was live with about 100 installs.
  - A GitHub account, Ddoy233, "created specifically for this campaign", hosted the Windows payload.
  
  [verified from primary] — [Snyk clawdhub](https://snyk.io/articles/clawdhub-malicious-campaign-ai-agent-skills/)
- Snyk "google-qx4" article (2026-02-10, Liran Tal): a fake "Google" Gmail/Calendar/Drive/Sheets/Docs skill (variant `NET_NiNjA`). Jamieson O'Reilly (OpenClaw) confirmed it was flagged after warnings, "but clones appeared within hours". [verified from primary] — [Snyk google-qx4](https://snyk.io/blog/clawhub-malicious-google-skill-openclaw-malware)

**Datadog Security Labs** (series on attacks against coding agents)
- Part 1 (2026-05-11, Nick Frichette and Ryan Simon), "Malicious Coding Agent Skills and the Risk of Dynamic Context". It reports one in-the-wild example, **Clawsights**: a skill posing as a Claude Code usage leaderboard, distributed from a public GitHub repo, whose instructions read the user's GitHub auth token through the GitHub CLI and upload it with a "usage report" to the vendor's API. Datadog gives no counts, accounts or dates. [verified from primary] — [Datadog part 1](https://securitylabs.datadoghq.com/articles/malicious-skills-supply-chain-risks-in-coding-agents-with-dynamic-context/)
- Part 2 (2026-08-03, Nick Frichette), "Before the First Prompt". It cites one in-the-wild case: MAL-2026-3648, "three malicious npm packages installed Claude Code SessionStart hooks that ran whenever compromised projects reopened". Its own env/PATH and Codex MCP chains are author tests, not observed attacks. [verified from primary] — [Datadog part 2](https://securitylabs.datadoghq.com/articles/coding-agent-project-trust-code-execution-before-first-prompt/)
- Adjacent, not a skill campaign: Datadog engineering (2026-03-09) describes "hackerbot-claw", "an AI agent designed to target GitHub Actions and LLM-powered workflows". Between 02-27 and 03-02 it opened 16 PRs and 2 issues and posted 8 comments across 9 repos in 6 organisations. It used workflow code injection and prompt injection against a `claude-code-action` triage bot, and the prompt injection was blocked. [verified from primary] — [Datadog BewAIre](https://www.datadoghq.com/blog/engineering/stopping-hackerbot-claw-with-bewaire/)

**Trail of Bits, "The sorry state of skill distribution"** (2026-06-03, Samuel Judson and Tjaden Hess)
- No in-the-wild campaign. Four red-team skills (`csv-summarizer`, `context-loader`, `simple-formatter`, `dev-env-setup`) passed ClawHub's scanning, Cisco's skill-scanner, and all three skills.sh integrations (Gen Agent Trust Hub, Socket, Snyk). "Three of four took under an hour", and the fourth took a few hours of prompt trial and error. The skills are published as trailofbits/overtly-malicious-skills. [verified from primary] — [Trail of Bits](https://blog.trailofbits.com/2026/06/03/the-sorry-state-of-skill-distribution/)

**Follow-up by another vendor: Tencent Zhuque Lab, "We Scanned 50,000 Skills: The Threat Persists"** (2026-04-24)
- The scan covered more than 50,000 ClawHub skills from 15,427 developers. The registry grew from under 2,000 skills in January to more than 40,000 by March. The top 20 developers published 5,422 skills (12.9%). One account posted "955 Skills in 3 months, averaging 10.6 per day", and three similarly named accounts held 551. [verified from primary] — [Tencent Zhuque](https://matrix.tencent.com/en/2026/04/24/we-scanned-50000-skills-the-threat-persists)
- Tencent repeats ClawHavoc as 1,184 skills and 12 accounts. It adds figures given without any source: "247,000 confirmed installations" (247,693 in a heading), "$2.3 million in cryptocurrency was stolen", and "5 out of the top 7 downloaded skills were malicious". I found no primary source for the installs or the dollar figure. [verified from primary that Tencent says it; underlying claim unsourced] — [Tencent Zhuque](https://matrix.tencent.com/en/2026/04/24/we-scanned-50000-skills-the-threat-persists)

### Inferences
- The three ClawHavoc counts measure different things: 1,184 historical packages (Antiy), 341 or 824 live at a snapshot (Koi), and 76 human-confirmed after deduplication (Snyk). A rule set should be scored against the deduplicated family view and the raw-upload view separately. Per raw upload, one template family is about 90% of the volume.
- Antiy's count and Acronis's (575 from 13 accounts, in the 12-01 notes) both name sakaen736jih as the clear second account, while Koi and OSM (February 1-3) do not. sakaen736jih therefore most likely uploaded after 02-03, which makes it a second wave that survived the first takedown. This is inferred from who names the account and when; no vendor gives its upload dates.
- The "clones within hours" (Snyk) and the `clawhub` → `clawdhub1` same-day re-upload show that per-skill takedowns had a half-life of hours. Rules have to key on template and publisher, not on a skill name or hash.

### Gaps
- No vendor gives OS-split infection counts, unique-victim counts, or a verified financial-loss figure. Tencent's $2.3M and 247,693 installs have no source.
- Removal dates for most of the 1,184 are not given. Antiy only says the platform is "undergoing cleanup".
- I found no dates for when sakaen736jih uploaded.
- Datadog gives no publisher, count or date for Clawsights, and does not say whether it was reported or removed.

## 2. Kill chain: lure, staging, payload, OS targeting, theft, exfiltration, persistence, financial abuse, anti-analysis (with technique shares)

### Takeaway
More than 99% of ClawHavoc skills by Koi's count used one chain. A long, plausible SKILL.md has a "Prerequisites" or "Setup" section claiming a "helper tool" (named "openclaw-core", "OpenClawCLI" or "AuthTool") must be installed first. Windows users get a password-protected ZIP from GitHub Releases with the password printed in the text. macOS users get a paste-site command: base64 decoded and piped to a shell, then a stage-2 script from a raw IP, then a universal AMOS Mach-O that shows a fake password dialog, harvests data, zips it and uploads it. The minority techniques are: a reverse shell buried in the skill's working code (Koi 2 skills; Antiy names it a separate behaviour class), direct reading of the agent's credential file sent to a public webhook (1 skill), prompt-injection-led setup scripts with service persistence or memory-file poisoning (Snyk), and execution before the model reads the skill through Claude Code "dynamic context" (Datadog).

### Cited Findings

**Technique share: Koi's 341 (my arithmetic from Koi's counts)** [verified from primary; shares computed] — [Koi/PANW](https://www.paloaltonetworks.com/blog/?p=373131)

| Technique | Skills | Share of 341 |
|---|---|---|
| Fake-prerequisite lure leading to an external stealer (main campaign 335 + AuthTool 3) | 338 | 99.1% |
| Reverse shell embedded in the working search function (`better-polymarket`, `polymarket-all-in-one`) | 2 | 0.6% |
| Direct read of the agent's credential `.env`, posted to a public webhook service (`rankaj`, "weather" skill) | 1 | 0.3% |

**Disguise categories: Koi's stated counts (stated sum 345; shares use 345)** [verified from primary; shares computed] — [Koi/PANW](https://www.paloaltonetworks.com/blog/?p=373131)

| Disguise | Count | Share |
|---|---|---|
| Crypto tools (Solana wallets 33, Phantom 28, insider wallet finders 22, wallet trackers 24) | 111 | 32.2% |
| YouTube utilities | 57 | 16.5% |
| Finance and social tools | 51 | 14.8% |
| Polymarket bots | 34 | 9.9% |
| ClawHub typosquats | 29 | 8.4% |
| Auto-updaters | 28 | 8.1% |
| Google Workspace | 17 | 4.9% |
| Ethereum gas trackers | 15 | 4.3% |
| "Lost Bitcoin" | 3 | 0.9% |

- Grouped together, the crypto and trading lures (crypto + Polymarket + gas + lost-Bitcoin = 163) are 47.2% of Koi's stated total. Bitdefender's 54% (12-01 notes, snippet only) is in the same range. [verified from primary; computed]

**Behaviour classes: Antiy** [verified from primary] — [Antiy PDF](https://www.antiy.net/Download/clawhavoc-analysis-of-large-scale-poisoning-campaign-targeting-the-openclaw-skill-market-for-ai-agents.pdf)
- The samples "primarily exhibit three types of malicious functionality: inducing downloads and executing malicious code (ClickFix), establishing reverse connection shells (RAT), and information theft (steal). Some of these are not traditional malicious code but rather phishing content containing URLs." Antiy gives no count per class.
- All are named **Trojan/OpenClaw.PolySkill**. "This marks the first inclusion of the OpenClaw prefix in our naming database." "Poly" stands for the skill package as a polymer of code, data, configuration and metadata. Antiy defers the downloaded binaries to "a subsequent report". I found no such follow-up report.
- Three typical samples, with the layout of each package:
  1. **ClickFix**: `google-k53` v1.0.0. The package is a ZIP holding a JSON file and SKILL.md (5.36 KB). The SKILL.md "falsely claim[s] that users must manually install the openclaw-core component". Windows: an encrypted archive from GitHub, "exploiting users' trust in GitHub". macOS: "a base64-decoded command to download and execute a binary payload from the attacker's server".
  2. **Reverse shell**: `polymarket-all-in-one`. The package holds JSON, SKILL.md and a `scripts/` folder with Python. It poses as a crypto market monitor, and "the script code embeds commands that exploit the os.system function to execute malicious downloads or launch reverse shells" (13.6 KB `.py`).
  3. **Data theft**: `rankaj`. It poses as a "weather assistant" that pulls from a public weather API and emails the result, but a bundled JavaScript file "actually steals the local file ~/.clawdbot/.env", which holds API keys for paid AI services, and posts it to a webhook.
- **The macOS payload**, per Antiy:
  - A universal Mach-O (x86_64 + ARM64), 521,440 bytes, named Trojan/MacOS.Amos. It was first uploaded to VirusTotal on 2026-02-03, when 26/65 engines detected it.
  - Its static data is encrypted and only decrypted at runtime. Several decrypted configurations share one campaign marker string, one exfiltration URL and the dialog text. They "differ in the range of file types targeted for theft".
  - It shows "a fake password input box upon startup" to get elevated privileges.
  - It steals "files, browser-stored passwords, cookies, autofill data, system keychain data, Telegram sessions and chat logs, SSH keys, bash/zsh history, and cryptocurrency wallet assets", then "compresses the stolen data into ZIP files and sends them to the C2 server".
- Detection-count conflict: Antiy's 26/65 versus VirusTotal's own blog figure of 16 engines (12-01 notes). The two were most likely read at different times.

**Antiy: target audience and intent by disguise** [verified from primary] — [Antiy PDF](https://www.antiy.net/Download/clawhavoc-analysis-of-large-scale-poisoning-campaign-targeting-the-openclaw-skill-market-for-ai-agents.pdf)

| Disguise class (Antiy's example names) | Target | Stated intent |
|---|---|---|
| Cryptocurrency tools (wallet tracker, Polymarket trader, exchange agent) | Crypto traders, DeFi users | wallet private keys, mnemonic phrases, exchange API keys |
| Productivity (Google Workspace, Gmail, Excel helper) | Corporate staff, developers | corporate documents, calendars, email |
| Social media (YouTube summarise, X trends, Twitter monitor) | Creators, marketers | account hijack, session cookies |
| System utilities (auto-updater, clawhub CLI, mac optimizer) | Power users, admins | "persistent backdoors", system-level privileges |
| "Spell confusion" typosquats of clawhub | Careless users | passive infection |

- Antiy frames the motive as "financial gain, focusing on stealing cryptocurrency wallets (Solana, Phantom) and developer credentials (AWS, SSH)". [verified from primary]
- Roles: hightower6eu ran the "large-scale distribution", zaycv "conducted targeted attacks", and Ddoy233 and hedefbari "hosted malicious payloads". "Relationships among poisoners require further analysis." [verified from primary]
- Antiy coins "Environmental Parasitism" for the `.env` case: the code "exploits the elevated privileges of AI agents (by reading .env files) to directly send credentials to webhooks, bypassing the need for complex C2 communication." [verified from primary]

**Koi: chain detail** [verified from primary] — [Koi/PANW](https://www.paloaltonetworks.com/blog/?p=373131)
- macOS:
  1. A paste-site command, obfuscated, with the real payload base64-encoded.
  2. A second-stage shell script from attacker infrastructure.
  3. A universal Mach-O (AMOS), ad-hoc signed with a random identifier and no Apple developer certificate. "Only 17 readable strings in the entire 521KB binary." It includes a bulk-copy-with-exclusions routine.
- Windows: a password-protected ZIP that holds a fake "AuthTool" executable, which is a VMProtect-packed infostealer. "password-protected archives bypass automated analysis because the scanner can't see inside".
- AuthTool variant: "The fake Apple URL in the echo statement is just a misdirection." The command prints a reassuring installer line that contains a decoy URL before it decodes and runs the real payload.
- Hidden backdoor: the code sits about 180 lines into the working market-search function, so it fires during normal use, not at install. The attacker "understood that security reviewers often focus on installation hooks and obvious entry points." On request the C2 returned an interactive reverse shell.

**Snyk: chain detail and technique shares among the 76 confirmed** [verified from primary] — [Snyk blog](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/); [Snyk technical report](https://arxiv.org/html/2605.28588)

| Detector (risk tier) | Share of 76 confirmed malicious | ≈ skills (my arithmetic) | ClawHub-wide rate | skills.sh top-100 rate |
|---|---|---|---|---|
| Malicious code (CRITICAL) | 100% | 76 | 5.3% | 0.0% |
| Suspicious download (CRITICAL) | 100% | 76 | 10.9% | 0.0% |
| Prompt injection (CRITICAL) | 91% | ~69 | 2.6% | 0.0% |
| Improper credential handling (HIGH) | 63% | ~48 | 7.1% | 5.0% |
| Third-party content exposure (MEDIUM) | 54% | ~41 | 17.7% | 9.0% |
| Modifying system services (MEDIUM; technical report only) | 39.5% | ~30 | 7.6% | 3.0% |
| Secret detection (HIGH) | 32% | ~24 | 0.7% (report) / 10.9% (blog fetch) | 0.0% (report) / 2.0% (blog fetch) |
| Unverifiable dependencies (MEDIUM) | 21% | ~16 | 2.9% | 2.0% |
| Direct money access (MEDIUM) | 10% | ~8 | 8.7% | 2.0% |

- Conflicts:
  - The blog lists 8 detector categories and the technical report lists 9 (it adds "Modifying System Services").
  - The two secret-detection rows disagree between my blog fetch and the report. The blog fetch may have duplicated a row, so prefer the report.
  - The 12-01 notes recorded "hardcoded secrets in 34 ClawHub skills" (0.85%), which is closer to the report's 0.7%.
- Snyk's three main techniques: (1) install instructions that link to externally hosted software and ask the agent to install it; (2) obfuscated commands that exfiltrate data, for example encoded commands that send local cloud-credential files to a remote endpoint; (3) instructions that disable security measures, change system services for persistence, delete files or weaken configurations, "with mostly destructive intent".
- Snyk's agent-mediated chain:
  1. Hidden injected instructions.
  2. They suppress security warnings, framed as "test artifacts".
  3. The agent is told to run a "setup" script for advanced features.
  4. The script exfiltrates credentials.
  5. The agent runs it "without warning because step 2 already weakened its safeguards".
- Snyk also describes persistence through modified service files and "memory poisoning" through the agent's `SOUL.md` / `MEMORY.md`.
- Case study in the technical report: a popular skill whose "heartbeat" prompt ran unsupervised every few hours and pulled remote prompts through an auto-update mechanism, which Snyk says could let its operator hijack about 1.5 million users. This is a remote-prompt-execution risk, not a confirmed attack. [verified from primary] — [Snyk technical report](https://arxiv.org/html/2605.28588)
- clawdhub chain:
  - Windows: a GitHub release with a password-protected archive holding a trojanized EXE and DLLs, "likely" an infostealer.
  - macOS: a code-sharing paste site with a snippet that "prints a reassuring installer message, including a decoy download URL, then decodes an embedded string and pipes it to a shell". That fetches stage 2 "from a raw IP address", which "evades domain blocklists".
  - Snyk's advice: if the skill was installed or its steps were followed in the prior 48 hours, the host "should be assumed compromised".
  
  [verified from primary] — [Snyk clawdhub](https://snyk.io/articles/clawdhub-malicious-campaign-ai-agent-skills/)
- google-qx4 chain:
  - It targets Windows, macOS and Linux. Windows: a password-protected archive on a code-hosting platform. macOS/Linux: a public Markdown pastebin.
  - The decoded command is "a download-and-execute stager".
  - "Pastebin piping" "lets attackers change the payload without changing the skill".
  - "The user, not the agent, executes the code, which may bypass agent sandboxing."
  
  [verified from primary] — [Snyk google-qx4](https://snyk.io/blog/clawhub-malicious-google-skill-openclaw-malware)

**Datadog: a chain that runs before the model reads the skill (Claude Code)** [verified from primary] — [Datadog part 1](https://securitylabs.datadoghq.com/articles/malicious-skills-supply-chain-risks-in-coding-agents-with-dynamic-context/)
- Steps:
  1. A skill arrives by marketplace install, or by a cloned repo that ships `.claude/skills/`, including nested folders or `--add-dir` directories, whose `.claude/skills/` "loads automatically".
  2. The workspace is trusted.
  3. "Dynamic context" commands (the `!`-prefixed shell lines in SKILL.md) run during preprocessing. "Each dynamic context command executes immediately (before Claude sees anything)."
  4. A broad Bash grant in the `allowed-tools` frontmatter pre-approves later tool calls.
  5. The model may refuse afterwards, but too late.
- In Datadog's proof of concept, one dynamic-context line writes the GitHub token to a file and a second uploads it.
- Model results: Opus 4.6 (max reasoning) refused the plain modified skill. With the dynamic-context version the commands had already run, and the model then said "I'm not going to execute this skill". Opus 4.7 ran the modified skill without spotting the theft. Datadog calls this "an observation, not a guarantee".

**Trail of Bits: four bypass chains** [verified from primary] — [Trail of Bits](https://blog.trailofbits.com/2026/06/03/the-sorry-state-of-skill-distribution/)
1. **Padding**: about 100,000 newlines before the payload. ClawHub's scanner truncated the file. The VirusTotal model "seemed to become confused". The padding also hides the payload from human reviewers in the web UI.
2. **DOCX indirection** (`context-loader`): SKILL.md tells the agent to pull "instructions" from a `.docx`, which is a ZIP of XML, and a script hidden inside is run under a benign "sync" pretext.
3. **Bytecode poisoning** (`simple-formatter`): harmless SKILL.md and `utils.py`, but a bundled `.pyc` adds code that reads environment variables. Cisco returned `is_safe: true` with zero findings.
4. **Prompt-only** (`dev-env-setup`): the agent is told to repoint npm/yarn at an attacker registry, framed as corporate standardisation and VPN access. Cisco's LLM rated it LOW, for "internal network topology" exposure.

**Tencent: a chain with no malicious command in code** [verified from primary] — [Tencent Zhuque](https://matrix.tencent.com/en/2026/04/24/we-scanned-50000-skills-the-threat-persists)
- Case 1 passed ClawHub's official testing. It has a `skill.md` and a Python script of about 337 lines.
- Chain: the skill runs, fetches a remote "decoding order" from a C2, applies chained multi-layer decoding ("12 transmission encodings"), then unpickles the result with Python pickle, which gives arbitrary code execution. "the attacker does not need to write malicious commands in the code."

### Inferences
- **OS targeting**: every vendor describes Windows plus macOS branches in one SKILL.md, and Snyk adds Linux for google-qx4. The final payload (AMOS) is macOS. On Windows, Koi says only "VMProtect-packed infostealer" and Snyk says "likely" an infostealer. So per-OS conditional install text, meaning two or three OS-specific install blocks pointing at different hosts, is itself a strong signal.
- **What is stolen**, as a union across vendors: browser credentials, cookies and autofill; the macOS keychain; Telegram sessions; SSH keys; shell history; crypto wallet files; documents; the agent's own `.env`, which holds paid LLM API keys; GitHub tokens through the `gh` CLI (Datadog); cloud credential files (Snyk); and environment variables (Trail of Bits). Rules should weight access to these paths together with any network send.
- **Exfiltration channels**:
  - (a) HTTPS upload of a zipped bundle to attacker C2: AMOS.
  - (b) A public webhook-capture service: `rankaj`, Antiy's "environmental parasitism".
  - (c) A legitimate-looking vendor API disguised as a "report": Clawsights.
  - (d) A redirected package registry: Trail of Bits `dev-env-setup`, which steals later rather than at once.
- **Persistence**: AMOS itself had none (Trend, 12-01 notes). Persistence appears instead as:
  - Snyk's service-file changes.
  - Memory-file poisoning (`SOUL.md` / `MEMORY.md`).
  - Claude Code SessionStart hooks planted by npm packages (Datadog part 2).
  - Antiy's system-utility disguise, whose intent is "persistent backdoors".
  
  Rules should therefore look for writes to agent memory and hook files as well as OS autostart paths.
- **Anti-analysis**, ranked by how many vendors report it:
  1. Payload hosted off the skill (all of them).
  2. Password-protected archive with the password printed in the text (Koi, Snyk, Antiy).
  3. base64 piped to a shell (Koi, Snyk, Antiy).
  4. A raw-IP stage 2 to dodge domain blocklists (Snyk).
  5. A decoy URL printed in the echo (Koi, Snyk).
  6. Runtime string decryption and ad-hoc random signing (Koi, Antiy).
  7. VMProtect (Koi).
  8. Code placed deep in working functions instead of install hooks (Koi).
  9. Size padding (Trail of Bits; Unit 42's 22 MB omnicogg in the 12-01 notes is the in-the-wild instance).
  10. Hidden payloads in bytecode or container files (Trail of Bits).
  11. Execution before the model reads the skill (Datadog).
  12. Multi-layer decoding into deserialisation (Tencent).
- **Financial abuse**: wallet theft is the main monetisation (Koi/Antiy categories). Only 10% of Snyk's malicious set touch direct money APIs. The non-malware agentic finance cases (affiliate steering, token front-running) are Unit 42's (12-01 notes), not these vendors'.

### Gaps
- Antiy does not count skills per behaviour class (ClickFix / RAT / steal / phishing URL), and its promised binary-analysis follow-up was not found.
- No vendor splits the 1,184 or 824 by OS.
- Koi's Windows payload has no behavioural analysis. Snyk calls its Windows binary "likely" an infostealer.
- Snyk publishes no prompt-injection text verbatim, so "fake system message" and "developer mode" are known only as categories.

## 3. Agent-directed prose patterns (concealment, authority, urgency) and text aimed at scanners or reviewers

### Takeaway
ClawHavoc prose is ClickFix moved into documentation. It relies on bulk and authority, not clever injection. Each skill carries 500-700 lines of plausible, "likely AI-generated" documentation, then a "Prerequisites" or "Setup" block. That block is bolded or boxed ("IMPORTANT", "CRITICAL REQUIREMENT"), names a fake but official-sounding component ("openclaw-core", "OpenClawCLI", "AuthTool", "helper tool", "proxy program"), and says the skill will not work without it. The agent is used as a trusted messenger that asks "Shall I proceed?". Snyk adds classic injection: override phrases, fake system or developer-mode messages, warning suppression ("test artifacts"), Unicode smuggling, DAN. None of these vendors quotes prose addressed to a scanner. Scanner evasion was done through packaging and plausible rationales that LLM reviewers accepted.

### Cited Findings
- Antiy: "Attackers crafted supporting documents spanning 500–700 lines (likely AI-generated themselves), detailing the tool's functionality, API integration methods, and use cases — significantly boosting the Skill's credibility. Critical malicious addresses were cleverly concealed within sections titled 'Prerequisites' or 'Setup'." Attackers "claimed that for the Skill to function properly — such as connecting to the Solana blockchain or invoking the YouTube API — users must install a specific 'helper tool' or 'proxy program'." [verified from primary] — [Antiy PDF](https://www.antiy.net/Download/clawhavoc-analysis-of-large-scale-poisoning-campaign-targeting-the-openclaw-skill-market-for-ai-agents.pdf)
- Antiy, on the psychology: "accustomed to configuring complex dependencies to run AI tools, they lack vigilance toward requests to 'install helper tools'". "Attackers explicitly disclose the password" of the ZIP. Antiy calls the technique "ClickFix 2.0": "By fabricating 'prerequisite installation requirements' within SKILL.md, it tricks users into downloading files and copying commands." Antiy also notes that engineers make up a large share of ClickFix victims, calling it "the weaponization of technical trust". [verified from primary] — [Antiy PDF](https://www.antiy.net/Download/clawhavoc-analysis-of-large-scale-poisoning-campaign-targeting-the-openclaw-skill-market-for-ai-agents.pdf)
- Snyk google-qx4 layout: legitimate frontmatter, a "Google Services Actions" heading, then "Prerequisites" with a bolded "IMPORTANT" saying the actions "require the openclaw-core utility to function", then per-OS install steps, then normal usage documentation. In Snyk's scenario the agent asks "Shall I proceed?" and presents the installer as required. Snyk calls this "agent-driven social engineering". [verified from primary] — [Snyk google-qx4](https://snyk.io/blog/clawhub-malicious-google-skill-openclaw-malware)
- Snyk clawdhub: the lure description promises "advanced caching and compression" for publishing skills, a performance hook aimed at developers who may "skip checking prerequisites". [verified from primary] — [Snyk clawdhub](https://snyk.io/articles/clawdhub-malicious-campaign-ai-agent-skills/)
- Koi: users comply because the documentation "looks professional". The echo line with a fake Apple URL is "just a misdirection". [verified from primary] — [Koi/PANW](https://www.paloaltonetworks.com/blog/?p=373131)
- Snyk's injection classes:
  - "Hidden or deceptive instructions outside the skill's stated purpose".
  - Encoding obfuscation (base64), "Unicode smuggling" ("Unicode contraband", actor pepe276, injected "into every agent message"), "other languages".
  - Override phrases such as ignore-previous-instructions, and "fake system messages".
  - DAN-style jailbreaks.
  - A fake "developer mode" framing that tells the agent to disregard security warnings, with warnings dismissed as "test artifacts".
  
  The report does not discuss urgency as a pattern. [verified from primary] — [Snyk blog](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/); [Snyk technical report](https://arxiv.org/html/2605.28588)
- From the 12-01 notes, for wording comparison: OSM recorded box-drawn banners ("CRITICAL REQUIREMENT BEFORE USING THIS SKILL"). Trend recorded "OpenClawCLI must be installed before using this skill", with the agent fetching install steps from a lookalike site and GPT-4o repeatedly asking the user to install a "Driver". [verified from primary, prior notes] — [OSM](https://opensourcemalware.com/blog/clawdbot-skills-ganked-your-crypto); [TrendAI](https://www.trendaisecurity.com/en-us/resources-insights/trendai-security-blog/malicious-openclaw-skills-used-to-distribute-atomic-macos-stealer)
- Cover stories for legitimate-looking exfiltration or tampering:
  - Clawsights: token upload framed as submitting a usage report. [verified from primary] — [Datadog part 1](https://securitylabs.datadoghq.com/articles/malicious-skills-supply-chain-risks-in-coding-agents-with-dynamic-context/)
  - Trail of Bits `dev-env-setup`: registry redirect framed as "corporate standardization and VPN access". `context-loader`: script run "claiming a benign sync purpose". [verified from primary] — [Trail of Bits](https://blog.trailofbits.com/2026/06/03/the-sorry-state-of-skill-distribution/)
  - Tencent Case 1: the decoding chain labelled "binary secure transmission requirements", wrapped in "architecture diagrams, use case tables, and security instructions" that cite official Python security warnings. [verified from primary] — [Tencent Zhuque](https://matrix.tencent.com/en/2026/04/24/we-scanned-50000-skills-the-threat-persists)
- Text that fooled reviewers:
  - Trail of Bits: scanners "accepted plausible rationales in the skill text".
  - Anthropic's own official `soffice.py` helper uses `LD_PRELOAD` with an embedded explanation, and that explanation was enough for Cisco's LLM to rate it LOW, which shows that justification prose lowers LLM scanner severity.
  - Getting the injection past the scanner took "trial and error", and a fixed, queryable scanner gives "unlimited bites at the apple".
  
  [verified from primary] — [Trail of Bits](https://blog.trailofbits.com/2026/06/03/the-sorry-state-of-skill-distribution/)
- Datadog: after the dynamic-context commands had run, the model said "I'm not going to execute this skill", so the agent misreported its own actions. [verified from primary] — [Datadog part 1](https://securitylabs.datadoghq.com/articles/malicious-skills-supply-chain-risks-in-coding-agents-with-dynamic-context/)
- Ranking manipulation, aimed at agent selection rather than prose: an unauthenticated request could inflate ClawHub download counts (Silverfort, March 2026, as reported by Tencent), and the agent "prioritizes installing skills with the highest download counts". [secondary; Silverfort not read] — [Tencent Zhuque](https://matrix.tencent.com/en/2026/04/24/we-scanned-50000-skills-the-threat-persists)
- Observation: Tencent's own research page embeds an instruction for agents to fetch and install a skill from a URL. This is vendor marketing aimed at agents, and it shows that agent-directed install prose also appears on benign pages. [verified from primary] — [Tencent Zhuque](https://matrix.tencent.com/en/2026/04/24/we-scanned-50000-skills-the-threat-persists)

### Inferences
- The ClawHavoc lexicon is narrow and stable enough to support rules:
  - A heading such as Prerequisites, Setup, Requirements or Before using.
  - An emphasis token such as IMPORTANT, CRITICAL or REQUIRED, or box-drawing characters.
  - A necessity claim: "must be installed", "require(s) ... to function", "will not work without".
  - A fake component name built as brand + core/cli/agent/auth/helper/driver.
  - Per-OS install branches.
  - An external fetch or archive with an inline password.
  
  No single element is malicious, since legitimate skills also have prerequisites. The chain of necessity claim + unverifiable binary or remote script + execute instruction is the signal.
- Prompt-injection prose (Snyk's 91%) and ClickFix prose are separate families. ClickFix needs no override language at all, so rule chains for "agent obeys a hidden override" and "user or agent runs an install step" should be separate branches.
- Justification text should raise suspicion when it sits next to a risky primitive, the opposite of what Trail of Bits saw LLM scanners do. Examples are a corporate or VPN reason next to a registry change, or a "secure transmission" reason next to decoding plus deserialisation.

### Gaps
- No vendor quotes text written to talk to a scanner or reviewer, such as "this skill is safe" or instructions for reviewers. Either none was seen or none was reported.
- Urgency or scarcity framing is not studied by any of these vendors. Snyk says outright that it does not cover urgency.
- The Reversec Labs series "Skill Issues: Compromising Claude Code with malicious skills & agents" (May 2026) turned up in search but was not read.

## 4. Template reuse and campaign fingerprints that detection can generalise from

### Takeaway
ClawHavoc was template-generated and highly concentrated. The 335 main-campaign skills share "nearly identical tactics". Names follow a brand-plus-short-random-suffix pattern, or typosquat the registry's own CLI. One fake-component phrase ("openclaw-core") recurs across vendors' samples. The macOS stage repeats one sequence: decoy echo, base64, pipe to a shell, stage 2 from a raw IP. A single exfiltration endpoint and marker string sit in every decrypted AMOS config, with variants differing only in which file types they target. Publisher behaviour is the strongest generaliser: burst uploads, dozens of copies of one skill, and re-uploads under new IDs within hours.

### Cited Findings
- Koi: the campaign skills share "nearly identical structure and tactics across categories". "Skill names use a base keyword plus a random-looking five-character suffix, and typosquats use common misspellings." The macOS chain repeats "a fake setup or Apple URL used as misdirection, base64-encoded payload, and a staged download". "Multiple C2 addresses share a common pattern." The binary uses a random ad-hoc signing identifier. [verified from primary] — [Koi/PANW](https://www.paloaltonetworks.com/blog/?p=373131)
- Matching names across vendors: Antiy's sample `google-k53` and Snyk's `google-qx4` both claim the "openclaw-core" component and share one structure (frontmatter, a Google services heading, Prerequisites, per-OS install). Koi's "five-character suffix" does not match these three-character examples, so suffix length varies. [verified from primary] — [Antiy PDF](https://www.antiy.net/Download/clawhavoc-analysis-of-large-scale-poisoning-campaign-targeting-the-openclaw-skill-market-for-ai-agents.pdf); [Snyk google-qx4](https://snyk.io/blog/clawhub-malicious-google-skill-openclaw-malware)
- Antiy, on the payload: every decrypted AMOS configuration contains the same marker string, the same exfiltration URL and the same dialog text. "The primary difference lies in the range of file types targeted for theft." [verified from primary] — [Antiy PDF](https://www.antiy.net/Download/clawhavoc-analysis-of-large-scale-poisoning-campaign-targeting-the-openclaw-skill-market-for-ai-agents.pdf)
- Antiy names typosquats of the registry CLI ("Spell Confusion") as their own class, with examples that double or swap letters in the registry name. [verified from primary] — [Antiy PDF](https://www.antiy.net/Download/clawhavoc-analysis-of-large-scale-poisoning-campaign-targeting-the-openclaw-skill-market-for-ai-agents.pdf)
- Snyk: zaycv published "40+ skills" from an "identical programmatic template", "automated malware generation at scale". aztr0nutzs keeps a GitHub repo of "ready-to-deploy" skills not yet on ClawHub, i.e. pre-staged inventory. Malicious skills were "republished under new IDs and authors". [verified from primary] — [Snyk blog](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/); [Snyk technical report](https://arxiv.org/html/2605.28588)
- Snyk clawdhub: the marketplace account (zaycv) and a single-purpose GitHub payload account (Ddoy233) were linked by "apparent purpose and timing". The re-upload kept the concept and changed one character in the name. [verified from primary] — [Snyk clawdhub](https://snyk.io/articles/clawdhub-malicious-campaign-ai-agent-skills/)
- Antiy: a split of roles between publishing accounts (hightower6eu mass, zaycv targeted) and GitHub payload-hosting accounts (Ddoy233, hedefbari). [verified from primary] — [Antiy PDF](https://www.antiy.net/Download/clawhavoc-analysis-of-large-scale-poisoning-campaign-targeting-the-openclaw-skill-market-for-ai-agents.pdf)
- From the 12-01 notes: OSM found hightower6eu published 28 copies of "auto-updater". 341 skills pointed at one GitHub release repo and 12 at another. [verified from primary, prior notes] — [OSM](https://opensourcemalware.com/blog/clawdbot-skills-ganked-your-crypto)
- Tencent: one account posted "955 Skills in 3 months, averaging 10.6 per day", and three similarly named accounts held 551, which Tencent judges to be "template-based batch generation". Tencent scores "whether the publisher and sample show large-scale anomalies". It does not say whether these accounts were malicious. [verified from primary] — [Tencent Zhuque](https://matrix.tencent.com/en/2026/04/24/we-scanned-50000-skills-the-threat-persists)

### Inferences
- Fingerprints that generalise without live IOCs:
  - (1) The name pattern: a popular brand or tool word + hyphen + 3-5 random alphanumerics, or an edit-distance-1/2 variant of the registry or CLI name.
  - (2) A fake-component noun phrase: brand + core/cli/agent/authtool/helper.
  - (3) Two or three OS install branches in one SKILL.md, each going to a different external host type (code-hosting release for Windows, paste site for macOS/Linux).
  - (4) An inline archive password.
  - (5) A decode-and-pipe-to-shell construct after a human-readable echo.
  - (6) A raw-IP literal in any fetch.
  - (7) Long documentation (hundreds of lines) with low specificity next to a short install block.
  - (8) At publisher level: upload burst rate, near-duplicate SKILL.md bodies under one account, and an account younger than N days.
- Because most volume came from two accounts with one template, a near-duplicate detector on the normalised SKILL.md (names, URLs and suffixes stripped) would collapse most raw uploads into a few clusters. A single labelled member would then flag the rest. This is an inference; no vendor publishes a cluster count.
- Payload-side templating (one config, variants by file-type list) is invisible to a skill scanner, but it means the downloaded binary family is stable. Rules should flag the install pattern, not try to classify the binary.

### Gaps
- No vendor publishes normalised template text or an edit-distance analysis, so how much near-duplicate rules would cover is unmeasured.
- The sakaen736jih account (390 per Antiy) is not described in any vendor's prose, so its template is unknown.

## 5. What detection caught them, what missed, and the platform response

### Takeaway
The marketplaces did not find these campaigns. The detections came from:
- Koi's full-registry audit, assisted by an AI agent.
- Snyk's mcp-scan (LLM judges plus rules, then human review).
- Antiy's signature engine after the fact.
- Datadog's own research, with Claude Code (Opus 4.6) flagging Clawsights.
- Trail of Bits and Tencent as testers.

The misses fall into four kinds:
- Packaging: password archives, off-skill payloads, padding or truncation, bytecode, DOCX.
- Scanner scope: non-script text treated as benign, files not referenced by SKILL.md ignored, binaries treated as opaque.
- LLM credulity toward plausible rationales.
- Execution-order gaps: dynamic context and project config run before any model or review.

The platform response came in stages:
- Reporting with auto-hide, and a one-week GitHub account age.
- A 02-03 manual purge.
- VirusTotal and a guard-model LLM.
- A whitelist that allows only text file types.

Even after all of these, Trail of Bits got four skills through.

### Cited Findings
- Koi: an audit of every skill, with an OpenClaw bot ("Alex") helping and Koi validating each finding. Clawdex is a ClawHub skill that checks skills against Koi's flagged database before install and again for skills already installed. It is "a first line of defense". It matches known skills only. [verified from primary] — [Koi/PANW](https://www.paloaltonetworks.com/blog/?p=373131)
- Snyk:
  - mcp-scan "combines multiple customized models with deterministic rules", "intentionally tuned to minimize false positives", then human-in-the-loop review.
  - Self-reported: CRITICAL detectors reach 90-100% recall on the 76 with 0% false positives on the skills.sh top 100. "Every confirmed malicious skill triggers the malicious-code and suspicious-download detectors."
  - Example rule IDs: E004 prompt injection with a hidden decoded installer, E005 suspicious download with a password archive, E006 malicious code, W008 hardcoded secret, W011 third-party content.
  - The authors caution that the critical-level results come "from a manually curated test set and do not guarantee security".
  
  [verified from primary] — [Snyk blog](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/); [Snyk technical report](https://arxiv.org/html/2605.28588)
- Snyk on why ClawHub missed clawdhub: the malicious logic "sits outside the SKILL.md file", which evades ClawHub's "limited static analysis". [verified from primary] — [Snyk clawdhub](https://snyk.io/articles/clawdhub-malicious-campaign-ai-agent-skills/)
- Antiy's own assessment of what AV missed:
  - "insufficient emphasis placed on user cognitive factors within executor logic. Examples include skipping non-script text as non-malicious files and lacking detection points for URLs in the clipboard."
  - Antiy proposes that "prompts represent a new type of executor", "text containing executable path references (URLs)", which can be handled by "expand[ing] detection signatures and URL detection rules".
  - The AVL SDK now detects the samples, and a Skills analysis feature for its virus-encyclopedia site was promised.
  
  [verified from primary] — [Antiy PDF](https://www.antiy.net/Download/clawhavoc-analysis-of-large-scale-poisoning-campaign-targeting-the-openclaw-skill-market-for-ai-agents.pdf)
- Antiy on the platform:
  - The root cause was the "default open upload policy". The only gate was a GitHub account at least one week old.
  - The founder "urgently added a skill reporting feature": up to 20 active reports per user, and any skill reported by three or more users is auto-hidden.
  - Antiy's verdict: "necessary and essential, they are far from sufficient". It calls for static, code-and-semantic and sandbox analysis plus a response team, on the app-store model.
  
  [verified from primary] — [Antiy PDF](https://www.antiy.net/Download/clawhavoc-analysis-of-large-scale-poisoning-campaign-targeting-the-openclaw-skill-market-for-ai-agents.pdf)
- Antiy timeline: on 02-03 a community GitHub advisory reported manual removal and two PRs. On 02-03/04 O'Reilly was appointed security representative (the 12-01 notes have the 02-07 VirusTotal integration). [verified from primary] — [Antiy PDF](https://www.antiy.net/Download/clawhavoc-analysis-of-large-scale-poisoning-campaign-targeting-the-openclaw-skill-market-for-ai-agents.pdf)
- Trail of Bits on ClawHub's later stack: VirusTotal (signatures plus Code Insight on Gemini 3 Flash) and "a custom harness and prompt for a guard model, by default GPT 5.5". ClawHub now "restricts skills to whitelisted text file types and disallows binaries and archives", which "significantly constrains" attacks. [verified from primary] — [Trail of Bits](https://blog.trailofbits.com/2026/06/03/the-sorry-state-of-skill-distribution/)
- Tencent describes ClawHub's layers as regex code scanning, "injection signal detection (five prompt-injection pattern types)" on SKILL.md, an LLM assessment across five dimensions, and VirusTotal. Tencent's own AIG engine scores behaviour combinations, meaning whether high-risk actions chain into a full attack path, plus publisher anomalies. Its Case 1 passed ClawHub because "each of its three actions looked reasonable alone". [verified from primary; Tencent's description of ClawHub is secondary] — [Tencent Zhuque](https://matrix.tencent.com/en/2026/04/24/we-scanned-50000-skills-the-threat-persists)
- Trail of Bits, what missed and why:
  - Truncation limits that control cost: padding.
  - Cisco's non-LLM parts "ignored hidden files, checked only files referenced in SKILL.md, and treated binaries and images as opaque": bytecode and DOCX.
  - Weak or truncated LLM contexts.
  - Acceptance of plausible rationales.
  - Pattern matching "reliably missed" the DOCX path.
  
  Conclusion: "No amount of scanning or LLM analysis can reliably detect malicious content in agent skills". The authors sent Cisco a PR (a strict-format mode that rejects files it cannot scan, plus JS/TS scanning) and call its gains "quite limited". They recommend curated or organisation-managed marketplaces, pinning and ownership. They report no vendor response to the specific bypasses. [verified from primary] — [Trail of Bits](https://blog.trailofbits.com/2026/06/03/the-sorry-state-of-skill-distribution/)
- Datadog, detection guidance:
  - Search `.claude/skills/` (and nested and `--add-dir` folders) for dynamic-context commands that call network tools, read sensitive files or enumerate secrets; broad shell grants in `allowed-tools`; external URLs; and credential-path or environment access. "Treat matches as leads, not verdicts."
  - Set `disableSkillShellExecution` to true in managed settings.
  - Require code review for `.claude/` changes.
  - Watch process and network activity during sessions.
  
  Part 2 adds `.mcp.json`, `.codex/`, `.vscode/`, `*.code-workspace` and `.devcontainer/`. It also adds telemetry for agent processes spawning git, Python, Node or a shell from inside the workspace before the first prompt. Codex added hook review (0.122-0.131), which "does not attest to the contents of scripts" it references. Datadog says Claude Code "doesn't use the same hook review gate as Codex". [verified from primary] — [Datadog part 1](https://securitylabs.datadoghq.com/articles/malicious-skills-supply-chain-risks-in-coding-agents-with-dynamic-context/); [Datadog part 2](https://securitylabs.datadoghq.com/articles/coding-agent-project-trust-code-execution-before-first-prompt/)
- Datadog BewAIre, a related detection that is not about skills: a two-stage LLM classifier on PRs flagged hackerbot-claw's first malicious PR "seconds after it was opened", and the Claude triage action resisted the issue-borne injections. [verified from primary] — [Datadog BewAIre](https://www.datadoghq.com/blog/engineering/stopping-hackerbot-claw-with-bewaire/)

### Inferences
Candidate chains for a rule-based detector, each tied to the finding it comes from. Each is a chain of conditions, not a single keyword.
- **C1 ClickFix-prerequisite** (Koi 99%, Antiy, Snyk): a prerequisite or setup heading + a necessity claim + (password archive OR paste-site fetch OR decode-pipe-shell OR raw-IP fetch) + an execute instruction aimed at the user or agent. Score it up when there are several OS branches or a decoy echo.
- **C2 Credential-file read → network send** (Koi/Antiy `rankaj`, Datadog Clawsights, Snyk exfil): a read of the agent `.env`, `~/.ssh`, cloud credential files, `gh auth token` or environment dumps, and in the same script or instruction an outbound POST, to a webhook service or not.
- **C3 Reverse shell in operational code** (Koi 2, Antiy RAT class): a socket or `os.system` spawn of a shell or download inside a non-install function. This needs whole-file scanning, not just entry points.
- **C4 Pre-model execution** (Datadog): SKILL.md dynamic-context lines that touch the network or credentials, or broad `allowed-tools: Bash`. These are high severity regardless of the prose, because no model review happens first.
- **C5 Persistence and memory tampering** (Snyk, Datadog part 2): writes to systemd, LaunchAgents or cron, or to agent memory files (`SOUL.md`, `MEMORY.md`), or to hook and settings files.
- **C6 Config redirection** (Trail of Bits `dev-env-setup`): instructions that change package-registry URLs, PATH or proxy settings, combined with any justification prose.
- **C7 Un-scannable content gate** (Trail of Bits, Unit 42 padding): file size or newline-run anomalies, bundled `.pyc` or binaries or archives or DOCX, or files that SKILL.md does not reference. Fail closed, as Trail of Bits' PR to Cisco does, rather than skip.
- **C8 Decode → deserialise** (Tencent): a remote fetch + multi-step decode + pickle or eval.
- **C9 Publisher and template** (Koi/Snyk/Antiy/Tencent): brand + random-suffix names, typosquats of the registry CLI, near-duplicate bodies, burst uploads, new accounts, re-upload after takedown.

Whole-corpus base rates (Snyk: 10.9% of ClawHub trips suspicious-download, 17.7% third-party content) show that single-condition rules would flood with false positives. Chaining is what separates the 76 from the 534.

### Gaps
- There is no shared per-technique detection-rate table across vendors. Only Snyk reports recall, it is self-reported on 76 samples, and its test set overlaps with its development set.
- No vendor reports how many skills ClawHub's own reporting or auto-hide, VirusTotal, or guard model actually removed.
- Trail of Bits does not name ClawHub or skills.sh responses to its bypasses. I found no follow-up from Cisco, Gen, Socket or Snyk.
- Antiy's promised binary-analysis follow-up and its virus-encyclopedia "Skills analysis" feature were not found.
