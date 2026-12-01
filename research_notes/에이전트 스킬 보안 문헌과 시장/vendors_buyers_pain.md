# Agent skill (SKILL.md) scanning: vendors, funding, pricing, buyers, practitioner pain, ecosystem size, decentralized projects (as of 2026-12-01)

Labels: **VERIFIED** = I read it on the primary page (vendor page, repo, paper, press release) in this session. **CLAIMED** = it comes from a search snippet, a secondary article or an aggregator, or the page says it only in a vendor's own voice, and I did not open the primary page. Dates are publication dates unless stated otherwise.

## Q1. Vendors and tools: what each does (static, LLM, dynamic), free vs paid, license, launch, adoption

### Takeaway
By late 2026 every large security vendor has a skill scanner, and almost all of them are free: open-source CLIs from NVIDIA, Cisco and Snyk, free web checkers from Gen, ESET, Snyk, Mitiga and Koi, and scanning that marketplaces run for free (VirusTotal on ClawHub; Gen, Socket and Snyk on skills.sh). Anthropic now scans skills inside Claude Enterprise at no extra cost. Nearly every tool is static rules plus an optional LLM judge. None ships dynamic, sandboxed execution as a default at registry scale. Money is made only in enterprise platform bundles (Snyk Evo, Palo Alto's Koi AES/Prisma AIRS, Cisco AI Defense), not by selling scans.

### Cited Findings
**Snyk (agent-scan / mcp-scan, Skill Inspector, Evo; via its Invariant Labs acquisition)**
- VERIFIED: Snyk announced the acquisition of Invariant Labs on 2025-06-24. Terms were not disclosed. Invariant is an ETH Zurich spin-off led by Marc Fischer, Luca Beurer-Kellner, Prof. Martin Vechev and Prof. Florian Tramèr, and it coined the terms "tool poisoning" and "MCP rug pulls". Snyk cites "over 4,500 customers". — [Snyk news](https://snyk.io/news/snyk-acquires-invariant-labs-to-accelerate-agentic-ai-security-innovation)
- VERIFIED: snyk/agent-scan has 3.3k stars, 307 forks and an Apache-2.0 license. It scans MCP servers and agent skills and auto-discovers Claude Code/Desktop, Cursor, Gemini CLI and Windsurf configs. It **requires a Snyk account and a SNYK_TOKEN**, and it sends skill content, tool descriptions and agent details to the Snyk "Agent Scan API" (secrets are redacted first). Free-tier tokens have a **daily usage limit**, and higher limits mean contacting Snyk. The repo "does not accept external contributions". — [GitHub snyk/agent-scan](https://github.com/snyk/agent-scan)
- VERIFIED (2026-02-17, Randall Degges): the Snyk + Vercel partnership scans skills.sh. The engine "combines multiple customized LLM-based judges with deterministic rules" and covers 8 threat categories. The Skill Inspector web tool and the CLI (`uvx mcp-scan@latest --skills`) are free. **"Evo by Snyk" skill support is "coming soon", with no price given.** Snyk claims its CRITICAL detectors reach 90–100% recall on confirmed malicious skills, with a 0% FPR on the skills.sh top 100. — [Snyk blog](https://snyk.io/blog/snyk-vercel-securing-agent-skill-ecosystem)
- CLAIMED: a March 2026 Snyk–Tessl partnership puts Snyk security scores on Tessl registry skills "at specific git commit pinned versions". — [Snyk blog (snippet)](https://snyk.io/blog/snyk-tessl-partnership)

**Cisco (skill-scanner, DefenseClaw, AI Defense)**
- VERIFIED: cisco-ai-defense/skill-scanner has 2.8k stars, 353 forks and an **Apache-2.0** license, and install examples pin version 2.3.2. Analyzers: static YAML+YARA, .pyc bytecode integrity, shell-pipeline taint, source/sink correlation (Py/JS/TS) and Python AST dataflow, none of which need a key. LLM semantic review, a "Meta" second pass, VirusTotal and the **Cisco AI Defense cloud API** each need an API key. Cisco publishes its own accuracy numbers: **rules alone catch 7.7% of malicious skills at HIGH (4.0% FPR)**. With the LLM judge on the balanced preset, 66.7% reach MEDIUM+ at a **15.4% FPR** and 33.7% are blocked at HIGH at a 6.4% FPR. The quiet preset gives 50.3% recall at a 7.2% FPR. The Meta analyzer "cost 16.4 points of recall". The README describes the tool as "best-effort detection, not comprehensive". — [GitHub cisco-ai-defense/skill-scanner](https://github.com/cisco-ai-defense/skill-scanner)
- VERIFIED (2026-09-03, Prashanth Arun, Director of Data Science, AI Defense): Cisco positions skill-scanner and mcp-scanner for marketplace ingestion, pre-install, pre-commit and continuous scanning. It is validating "Daybreak Blue/Red" cybersecurity reasoning models built with OpenAI, described as research rather than a shipping commitment. Quote: "You cannot scan an asset class you haven't admitted you have." — [Cisco blog](https://blogs.cisco.com/ai/your-agent-trusts-things-you-never-approved)
- CLAIMED: DefenseClaw is an open-source governance layer for OpenClaw, on GitHub from 2026-03-27 (RSAC 2026). It bundles Skills Scanner, MCP Scanner, AI BoM and CodeGuard on top of NVIDIA OpenShell, and Claude Code/Codex support is "coming very soon". — [Cisco blog](https://blogs.cisco.com/ai/cisco-announces-defenseclaw); [SiliconANGLE](https://siliconangle.com/2026/03/24/agentic-workforce-cisco-just-put-claw-ai-security/)
- CLAIMED: CVE-2026-26057 affected skill-scanner ≤1.0.1 when its API server was enabled, and it was fixed in 1.0.2. — [Mend](https://www.mend.io/vulnerability-database/CVE-2026-26057)

**NVIDIA (SkillSpector, Verified Skills, SkillEvaluator)**
- VERIFIED: NVIDIA/SkillSpector has **28.4k stars**, 2.6k forks and an Apache-2.0 license. It is static at its core (71 patterns in 17 categories, AST, taint, YARA, MCP least-privilege and tool-poisoning checks, OSV.dev lookup), with an optional LLM semantic layer. **"It never executes the scanned skill"**, meaning there is no dynamic analysis. It cannot analyze non-English content, text in images, or compiled or encrypted code. It describes itself as "defense-in-depth, not a sandbox". — [GitHub NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector)
- VERIFIED: NVIDIA's docs list 68 patterns in 17 categories, which conflicts with the 71 in the README; the docs are probably older. SkillSpector is Tier 1 (security) of SkillEvaluator, which prepares skills for NVIDIA-Verified publication, and NVIDIA mentions signature verification of Verified Plugins. — [NVIDIA docs](https://docs.nvidia.com/skills/scanning-agent-skills.md)
- VERIFIED: SkillSpector is one of the three scanners in ClawHub's ClawScan pipeline, and the OpenClaw dataset paper is co-authored by NVIDIA staff (see Q6). — [OpenClaw ClawHub Security Signals PDF](https://openclaw.ai/publications/clawhub-security-signals.pdf)

**VirusTotal (Google): Code Insight × ClawHub**
- VERIFIED (2026-02-07): every ClawHub skill is zipped deterministically, SHA-256 hashed and looked up on VirusTotal. If no verdict exists, the bundle is uploaded to **Code Insight (LLM, Gemini-based)**. Benign skills are auto-approved, suspicious ones get a warning, and malicious ones are blocked. **All active skills are re-scanned daily.** The page says: "this is not a silver bullet", "A clean scan doesn't mean a skill is safe", and "A skill that uses natural language to instruct an agent to do something malicious won't trigger a virus signature." Whether OpenClaw pays VirusTotal is not stated. — [OpenClaw blog](https://openclaw.ai/blog/virustotal-partnership)
- CLAIMED: VirusTotal added native Code Insight support for OpenClaw skill ZIPs and had analyzed >3,016 skills at the time. — [VirusTotal blog (snippet)](https://blog.virustotal.com/2026/02/from-automation-to-infection-how.html)

**Palo Alto Networks (Koi → Agentic Endpoint Security; Prisma AIRS; Unit 42)**
- VERIFIED: the acquisition of Koi completed on **2026-04-14**, with terms undisclosed. Koi technology goes into Prisma AIRS and a new Cortex XDR module and also stays standalone, under the new category name "Agentic Endpoint Security (AES)". — [PANW press release](https://www.paloaltonetworks.com/company/press/2026/palo-alto-networks-completes-acquisition-of-koi-to-secure-the-agentic-endpoint)
- VERIFIED: Koi's ClawHavoc blog URL now 301-redirects to paloaltonetworks.com/cortex/agentic-endpoint-security, so Koi's research brand has been folded into Palo Alto. — [koi.ai blog URL](https://koi.ai/blog/clawhavoc-341-malicious-clawedbot-skills-found-by-the-bot-they-were-targeting)
- CLAIMED: "Clawdex by Koi" is a free (MIT-0) skill that sends the names of installed skills to Koi's database and returns benign, malicious or unknown. It is a reputation lookup, not analysis. — [ClawHub listing](https://clawhub.ai/wearekoi/clawdex); [clawdex.koi.security](https://clawdex.koi.security/)
- VERIFIED (Unit 42, 2026-06-23): the article sells Koi AES, Advanced URL Filtering/DNS/WildFire, Prisma Browser, Cortex XDR/XSIAM, and **Unit 42 AI Security Assessment / Frontier AI Defense / Incident Response** as services. No prices are given. — [Unit 42](https://unit42.paloaltonetworks.com/openclaw-ai-supply-chain-risk/)

**Gen Digital (Norton/Avast): Agent Trust Hub**
- VERIFIED (2026-02-17): Gen provides risk ratings for skills.sh skills (Safe, Low Risk, High Risk, Critical Risk) through Agent Trust Hub, which uses Gen Threat Labs intelligence. The release cites Vercel's ">6 million developers" and gives no price or volume figures. — [Gen newsroom](https://newsroom.gendigital.com/2026-02-17-Gen-and-Vercel-Partner-to-Bring-Independent-Safety-Verification-to-the-AI-Skills-Ecosystem)
- CLAIMED: Agent Trust Hub launched on 2026-02-04 with **free** tools, including an AI Skills Scanner for OpenClaw skill URLs. Norton 360 added "AI Agent Protection" on 2026-04-09 (Windows first) as a consumer suite feature. — [Gen newsroom (snippet)](https://newsroom.gendigital.com/2026-02-04-Gen-Launches-Agent-Trust-Hub-for-Safer-Agentic-Era); [Norton PR (snippet)](https://newsroom.gendigital.com/2026-04-09-Norton-Launches-AI-Agent-Protection-in-Norton-360,-Securing-Autonomous-AI-in-Real-Time)

**Socket**
- VERIFIED: Socket is one of the three skills.sh audit partners (with Gen and Snyk), auditing "over 60,000 skills". — [Vercel changelog](https://vercel.com/changelog/automated-security-audits-now-available-for-skills-sh)
- CLAIMED: Socket's post "Socket Brings Supply Chain Security to skills.sh" says it scans skills "starting with skills.sh's 60,000+ skills". Socket also has a "Pre-execution shell command" alert type for skills. I found no dated primary announcement. — [socket.dev glossary (snippet)](https://socket.dev/glossary/agent-skills)
- VERIFIED: Socket's public pricing page does not name agent skills in any tier (see Q3). — [Socket pricing](https://socket.dev/pricing)

**ESET**
- VERIFIED (2026-05-19): ESET launched a **free AI Skills Checker at RSAC 2026**. It says it has scanned "nearly 800,000 unique AI skills" since March 2026, classed about 25,000 as suspicious, and blocked >3,000 as malicious. The same release announced a **€40M investment** in AI security. — [ESET newsroom](https://www.eset.com/us/about/newsroom/company/eset-ai-innovation-investment/)
- CLAIMED: the checker needs no account, covers ClawHub, playbooks.com and skills.sh, and follows links to GitHub, GitLab and paste sites. Enhanced versions ship inside paid ESET products. — [ESET NL page (snippet)](https://www.eset.com/nl/thuis/ai-skills-checker/)

**Anthropic (built into the platform)**
- VERIFIED: in Claude, Claude Cowork and Enterprise plugin marketplaces, on **Enterprise plans**, "Claude reviews [the] contents" of third-party skills and plugins on upload or edit. Verdicts are Pass, Warn ("couldn't fully verify", usable behind a banner) or Fail (blocked). A scan usually takes **1–2 minutes**, and scanning comes at **"no extra cost"**. It is on by default for Enterprise orgs that had not chosen a setting before 2026-10-02. Exclusions: skills that existed before scanning was enabled, Claude-created skills saved before 2026-11-13 (until their next save), MCP servers, skills shared via MCP, and CMEK, ZDR or HIPAA orgs. Anthropic says it "isn't a guarantee that a skill is safe in every respect." — [Claude Help Center](https://support.claude.com/en/articles/15927065-get-started-with-skill-and-plugin-scanning)
- CLAIMED: Anthropic's enterprise guide says skills uploaded through the Skills API (/v1/skills) are **not** scanned. It recommends manual security review, eval suites and separation of duties. — [Claude platform docs (snippet)](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/enterprise)

**Trend Micro (TrendAI), Endor Labs, Mitiga, GoPlus, SlowMist and others**
- CLAIMED: Trend Micro published research (Feb 2026) on OpenClaw skills that deliver Atomic macOS Stealer through hidden SKILL.md instructions. It reports "over 2,200 malicious skills on GitHub". Claude Opus 4.5 refused the trick while GPT-4o often installed it. Trend's protection runs through MDR, web reputation and endpoint AV, and **I found no dedicated Trend skill scanner.** — [Trend Micro research](https://www.trendmicro.com/en_us/research/26/b/openclaw-skills-used-to-distribute-atomic-macos-stealer.html)
- CLAIMED: Endor Labs ships *skills that run Endor scans* (endor-scan, endor-sca, endor-sast; Beta) for Claude Code, Cursor, Gemini CLI and Codex. These scan code, not skills, and **I found no Endor product that vets skills.** — [Endor docs (snippet)](https://docs.endorlabs.com/secure-ai-coding/skills)
- CLAIMED: Mitiga Labs "Skillgate" (2026-06-16) is a free tool covering skills, hooks, rules, MCP configs and CLAUDE.md/AGENTS.md. It pins scans to a commit, uses static analysis plus an LLM-as-judge, and executes nothing. Submitting needs a free account. — [Mitiga](https://www.mitiga.io/skillgate); [BusinessWire](https://www.businesswire.com/news/home/20260616300917/en/)
- CLAIMED: GoPlus "AgentGuard" is a runtime layer that blocks malicious skills, prompt injection and wallet drainers. SlowMist released an "Agent Security Skill" review framework on 2026-03-24. — [GitHub GoPlusSecurity/agentguard](https://github.com/GoPlusSecurity/agentguard); [SlowMist Medium](https://slowmist.medium.com/slowmist-agent-security-skill-officially-released-safeguarding-every-line-of-defense-for-ai-agents-4000fca01030)

**Open-source / indie scanners**
- VERIFIED: kurtpayne/skillscan-security (Apache-2.0, 8 stars) is "RETIRED — no longer maintained" as of 2026-07-03 and was archived on 2026-07-04. The author concluded that static scanning of skills "doesn't work as a security boundary". — [GitHub](https://github.com/kurtpayne/skillscan-security/)
- VERIFIED: the author's site skillscan.sh is now "an independent benchmark of skill-security scanners" (corpus v1.1, 2026-06-17; see Q5). — [skillscan.sh](https://skillscan.sh)
- CLAIMED: the `clawhub-bridge` PyPI package (v5.1.0) is a zero-dependency pattern scanner with a GitHub Action, `claude-go/clawhub-bridge`. — [PyPI](https://pypi.org/project/clawhub-bridge/)
- CLAIMED: the PyPI package `skillshield` v1.0.0 points to github.com/obielin/skillguard. The name mismatch is unexplained. — [PyPI skillshield](https://pypi.org/project/skillshield/); [GitHub obielin/skillguard](https://github.com/obielin/skillguard)
- VERIFIED: a *different* "SkillGuard" skill on ClawHub was flagged as malicious by Snyk, because it tried to install a payload disguised as a "definitions update", and it was removed from ClawHub. So a scanner was itself the malware. — [Snyk blog](https://snyk.io/blog/skill-scanner-false-security/)
- CLAIMED: other scanners include EvolutionUnleashed/skill-sentinel (8 categories), NMitchem/SkillScan (static + LLM "Predict" dry-run + **Docker sandbox execution**, one of the few with a dynamic stage), syedabbast/skill-scanner (25+ rules, zero dependencies), elvatis/clawhub-scanner (MIT, TS) and openclaw/clawscan (Go; runs SkillSpector and Cisco). skillscan.sh also lists ESET, Mitiga Skillgate, SkillSieve and BIV as lacking scriptable access. — [skill-sentinel](https://github.com/EvolutionUnleashed/skill-sentinel); [NMitchem/SkillScan](https://github.com/NMitchem/SkillScan); [syedabbast/skill-scanner](https://github.com/syedabbast/skill-scanner); [pkg.go.dev openclaw/clawscan](https://pkg.go.dev/github.com/openclaw/clawscan@v0.1.3); [skillscan.sh](https://skillscan.sh)

### Inferences
- Adoption is lopsided: NVIDIA SkillSpector at ~28k stars is roughly 10× Cisco (2.8k) or Snyk agent-scan (3.3k), and it is the scanner wired into ClawHub's official pipeline. An outside entrant competes first against a free, Apache-licensed, NVIDIA-backed default.
- "Dynamic" analysis is almost absent from shipping products. SkillSpector and Skillgate say outright that they never execute anything, and the ClawHub authors call dynamic monitoring "resource-intensive and challenging at registry scale" (Q5). That gap is real, but it is a gap because it is expensive.
- Scanning has become a loss-leader or a bundled feature: free to registries, free to individuals, "no extra cost" in Claude Enterprise. Each vendor monetizes elsewhere (Snyk Evo credits, Palo Alto AES/XDR, Gen consumer suites, ESET endpoint).

### Gaps
- I found no public price for Cisco AI Defense, Gen Agent Trust Hub enterprise, Koi/AES standalone, Unit 42 AI Security Assessment, or Snyk Evo skill scanning ("coming soon" in Feb 2026; current status unknown).
- I could not find the exact launch dates of Socket's skill scanning or of Anthropic's Enterprise scanning (the help article gives only 2026-10-02 and 2026-11-13 as cutoffs).
- I did not check whether OpenAI (ChatGPT or Codex skills) runs its own scanning of third-party skills.

## Q2. Funding and M&A, 2025–2026 (AI agent / AI supply-chain security)

### Takeaway
Agent security is the dominant M&A theme. Platform incumbents bought specialists at roughly $200–700M each (Protect AI, Lakera, Pangea, Prompt Security, Koi), Snyk bought Invariant (the origin of mcp-scan/agent-scan), and supply-chain scanner Socket reached a $1B valuation. In 2026, Series A rounds of $25–64M went to agent-runtime and governance startups. I found **no company funded specifically to scan skills**: skill scanning sits inside bigger endpoint, supply-chain or AI-runtime stories.

### Cited Findings
- VERIFIED: Snyk acquired Invariant Labs on 2025-06-24. Terms were undisclosed. — [Snyk news](https://snyk.io/news/snyk-acquires-invariant-labs-to-accelerate-agentic-ai-security-innovation)
- CLAIMED: Koi raised **$48M** (seed plus a $38M Series A) in Sept 2025. Investors: Battery Ventures, Team8, Picture Capital, NFX, Cerca Partners. — [Koi blog/newswire](https://www.newswire.com/news/koi-raises-48m-to-reinvent-endpoint-security-for-the-modern-software-22637208); [Calcalist](https://www.calcalistech.com/ctechnews/article/syoe1xjslx)
- VERIFIED/CLAIMED: Palo Alto Networks announced its intent to acquire Koi in Feb 2026 (CLAIMED, [Help Net Security 2026-02-17](https://www.helpnetsecurity.com/2026/02/17/palo-alto-networks-koi-acquistion/)) and completed it on 2026-04-14 with terms undisclosed (VERIFIED, [PANW PR](https://www.paloaltonetworks.com/company/press/2026/palo-alto-networks-completes-acquisition-of-koi-to-secure-the-agentic-endpoint)). The reported price of **~$400M** comes from Globes via SecurityWeek and Cyberscoop and is unconfirmed. — [SecurityWeek](https://securityweek.com/palo-alto-networks-to-acquire-koi-in-reported-400-million-transaction/); [Cyberscoop](https://cyberscoop.com/palo-alto-networks-acquires-koi-agentic-ai-security/)
- CLAIMED: **Socket** raised a $60M Series C at a **$1B valuation** on 2026-05-20. Thrive Capital led, with a16z, Abstract and Capital One Ventures, bringing total funding to $125M. Socket says it grew from 7,500 to >20,000 organizations since its Series B. Dealroom cites 300% YoY revenue growth and Socket's acquisition of Coana. — [Socket blog](https://socket.dev/blog/socket-raises-60m-series-c-press-release); [SecurityWeek](https://www.securityweek.com/socket-raises-60-million-at-1-billion-valuation/amp/); [Cooley](https://www.cooley.com/news/coverage/2026/2026-05-20-socket-raises-%2460-million-series-c-at-%241-billion-valuation)
- CLAIMED 2025 AI-security deals:
  - Palo Alto–Protect AI, reported at $634.5M–$700M (unconfirmed).
  - Check Point–Lakera (Sept 2025): $300M reported; Check Point's FY2025 20-F reportedly gives ~$201.8M consideration.
  - CrowdStrike–Pangea: $260M.
  - SentinelOne–Prompt Security: ~$250M per a Forrester estimate.

  Sources: [BankInfoSecurity Pangea](https://www.bankinfosecurity.com/crowdstrike-buys-pangea-for-260m-to-guard-enterprise-ai-use-a-29480); [SecurityWeek Lakera](https://www.securityweek.com/check-point-to-acquire-ai-security-firm-lakera/); [Forrester](https://www.forrester.com/blogs/securing-ais-ma-feeding-frenzy-is-on); [Entrepreneur Lakera $300M](https://www.entrepreneur.com/en-in/news-and-trends/check-point-acquires-lakera-in-usd-300-mn-deal/497227)
- CLAIMED 2026 deals from Infosecurity Magazine roundups:
  - OpenAI–Promptfoo (agentic AI security testing), made public 2026-03-09.
  - Cisco–Astrix Security, announced 2026-05-04.
  - SailPoint–Entro Security, closed 2026-06-29.
  - Okta–Permiso.
  - Torq–Jit, 2026-05-18.
  - Databricks–Antimatter, SiftD.ai and Panther.
  - Cyera–Oasis Security.
  - Palo Alto + Portkey as the AI Gateway for Prisma AIRS.

  One analysis counts 30 AI-agent-security acquisitions since 2024, 14 of them in 2026. — [Infosecurity Mar-26](https://www.infosecurity-magazine.com/news-features/cyber-ma-roundup-march-26/); [Apr-26](https://www.infosecurity-magazine.com/news-features/cybersecurity-ma-round-up-april-26/); [May-26](https://www.infosecurity-magazine.com/news-features/cybersecurity-ma-roundup-may-2026/); [Jun-26](https://www.infosecurity-magazine.com/news-features/cybersecurity-ma-roundup-june-2026/); [guptadeepak.com](https://guptadeepak.com/identity-giants-bought-ai-agent-security/)
- CLAIMED 2026 agent-security rounds:
  - Bay: $37M Series A, Battery Ventures, 2026-11-10, $50M total.
  - Rein Security: $25M Series A, Glilot and Sienna, 2026-10-08.
  - Pluto Security: $34M Series A, Jump Capital, $42M total.
  - Geordie AI: $30M Series A, Balderton, 2026-05-28.
  - Straiker: $64M Series A, 2026-06-29, per a LeadPrysm roundup.
  - Patronus AI: $50M Series B (agent testing).

  Sources: [Unite.AI Bay](https://www.unite.ai/bay-raises-37m-series-a-to-scale-enterprise-ai-agent-security/); [Crypto Briefing Rein](https://cryptobriefing.com/rein-security-raises-25m-ai-agent-security/); [Yahoo Pluto](https://finance.yahoo.com/technology/ai/articles/pluto-security-raises-42m-enforce-171019132.html); [Fortune Geordie](https://fortune.com/2026/05/28/geordie-security-governance-ai-agents/); [LeadPrysm](https://leadprysm.com/blog/2026-07-03-ai-agent-security-investing-shift)
- VERIFIED: ESET announced a €40M investment in AI-powered cybersecurity (2026-05-19), alongside its skill-scanning figures. — [ESET](https://www.eset.com/us/about/newsroom/company/eset-ai-innovation-investment/)

### Inferences
- Exits go to platform owners that already have distribution (endpoint, network, identity, AppSec). A scanner sells as a feature inside a suite and gets acquired as a team or technology, not as a standalone revenue line. Koi had $48M in VC and exited at a reported ~$400M about 7 months later, with "agentic endpoint" as the story, not "skill scanning".
- None of the funded startups listed above markets skill scanning as its core product. That fits Q1: scanning is commoditized and the value is in runtime enforcement, governance and inventory.

### Gaps
- Most deal prices are reported, not confirmed; only the Lakera 20-F figure is filing-based, and I saw it only as a snippet. I could not get Invariant's price or Koi's ARR or customer count.
- The Infosecurity Magazine pages returned 403, so the deal dates above come from snippets.

## Q3. Pricing anchors for comparable products

### Takeaway
List prices for adjacent supply-chain tools cluster at **$25–50 per developer per month** (Snyk Team, Socket Team and Business). Enterprise AI-agent features are metered in credits: Snyk Evo "Coding Agent Security" costs about **$1 per active machine per day** (≈$365/machine/yr) and an AI pentest about **$4,000**. Threat-intel APIs like VirusTotal Enterprise run in the **low tens of thousands of dollars per year**. No vendor publishes a per-skill-scan price, and the per-scan products that are public are free.

### Cited Findings
- VERIFIED: Snyk lists Free ($0), Team ("starting at $25/month", for teams of up to 10 developers) and Enterprise (Contact Sales; **prepaid credits at $1 per credit**). Enterprise credit rates per day:
  - Snyk Code / Open Source: 1.0 credit per Active Contributor.
  - **Evo AI-SPM: 0.66 credits per Active Contributor.**
  - **Evo ADS (Coding Agent Security): 1.0 credit per Active Machine.**
  - **Evo COS (AI Pentesting): 4,000 credits per assessment.**

  Evo "require[s] an Enterprise Platform Subscription". Agent Scan is not on the pricing page. — [Snyk pricing](https://snyk.io/pricing/)
- CLAIMED: Snyk Ignite costs $1,260/yr per contributing developer, and the Team plan is priced per contributing developer. — [Snyk pricing (snippet)](https://snyk.io/pricing/); [dev.to analysis](https://dev.to/rahulxsingh/is-snyk-worth-the-cost-complete-pricing-breakdown-for-2026-39m1)
- VERIFIED: Socket lists Free $0 (1,000 scans/month, 10,000 dependencies, 14-day retention), **Team $25/dev/month (min 5 seats)**, **Business $50/dev/month (min 20 seats)** and Enterprise custom. The prices are shown under "Yearly (save 20%)". "Scan AI models" is included only in Business and Enterprise, and skills are not named. — [Socket pricing](https://socket.dev/pricing)
- CLAIMED: VirusTotal Enterprise launched in 2018 "starting at $10,000 per year". Vendr reports a median buyer price of **$20,592/yr** (n=12, range ~$10.5k–$266k). Current pricing is custom. — [SecurityWeek 2018](https://www.securityweek.com/chronicle-unveils-virustotal-enterprise/); [Vendr](https://www.vendr.com/marketplace/virustotal)
- CLAIMED: Prisma AIRS (runtime, supply chain, red teaming) is funded from Software NGFW credits. An AWS Marketplace "Prisma AIRS API" listing shows **$4,353 for a 12-month contract** with an API-call dimension. — [PANW docs](https://docs.paloaltonetworks.com/prisma-airs/ai-agent-identity/prisma-airs-licenses); [AWS Marketplace](https://aws.amazon.com/marketplace/pp/prodview-zgbqz5ohknd46)
- VERIFIED: the per-skill scanners that are public are free:
  - Snyk Skill Inspector and CLI (free tier with a daily limit): [Snyk blog](https://snyk.io/blog/snyk-vercel-securing-agent-skill-ecosystem); [GitHub](https://github.com/snyk/agent-scan)
  - ESET AI Skills Checker: [ESET](https://www.eset.com/us/about/newsroom/company/eset-ai-innovation-investment/)
  - Anthropic Enterprise scanning, at "no extra cost": [Claude Help](https://support.claude.com/en/articles/15927065-get-started-with-skill-and-plugin-scanning)
  - Gen ATH: free, CLAIMED ([Gen](https://newsroom.gendigital.com/2026-02-04-Gen-Launches-Agent-Trust-Hub-for-Safer-Agentic-Era))
  - Mitiga Skillgate: free, CLAIMED ([Mitiga](https://www.mitiga.io/skillgate))
- CLAIMED: skillscan.sh classes the cloud options as "paid per-scan" without giving prices, and it reports no latency. — [skillscan.sh](https://skillscan.sh)

### Inferences
- A rough willingness-to-pay ceiling for "skills hygiene" inside an enterprise is a slice of an existing $25–50/dev/month AppSec seat, or about $1/machine/day for agent security. A standalone per-scan price would have to undercut free offerings from Snyk, Gen, ESET, VirusTotal and Anthropic, which is effectively $0.
- The cost of running an LLM scan is real but small per skill. Anthropic absorbs it, and VirusTotal absorbs it for ClawHub. That suggests the binding cost is accuracy and adversarial robustness, not compute.

### Gaps
- I found no published per-scan price for VirusTotal Code Insight, Snyk's Agent Scan API (beyond "contact us" for higher limits), Gen ATH or Koi. Koi's pre-acquisition pricing was not found.

## Q4. Who buys, and the evidence for each buyer type

### Takeaway
The demonstrated "buyers" are **registries and platforms**: Vercel/skills.sh with Gen, Socket and Snyk; OpenClaw/ClawHub with VirusTotal plus NVIDIA SkillSpector; Tessl with Snyk. Every one of these arrangements is a **partnership with no disclosed payment**, and the vendor gets distribution and a badge. Platform vendors increasingly **build their own**: Anthropic's in-product Claude scan, NVIDIA SkillSpector and Verified Skills, OpenClaw's ClawScan. Enterprises pay through suites (Palo Alto AES/Prisma AIRS/Unit 42, Snyk Evo, Cisco AI Defense), and surveys show strong concern. Individual developers get everything free. I found **no RFP or procurement record** for standalone skill scanning.

### Cited Findings
**Marketplaces and registries**
- VERIFIED: Vercel/skills.sh has run automated audits from **Gen, Socket and Snyk** since 2026-02-17, covering ">60,000 skills". Results are public per skill, and skills@1.4.0 shows them before install. Malicious skills are hidden from the leaderboard and search, and a warning appears before install. **Pricing is not mentioned.** — [Vercel changelog](https://vercel.com/changelog/automated-security-audits-now-available-for-skills-sh)
- VERIFIED: the skills.sh /audits page shows the three auditors side by side for the top 50 skills. Gen has 32 Safe, 1 Med and 17 Pending. Socket has 33 with 0 alerts and 17 Pending. **Snyk has 5 Critical, 1 High, 13 Med, 14 Low and 17 Pending.** — [skills.sh/audits](https://www.skills.sh/audits)
- VERIFIED: OpenClaw/ClawHub partnered with VirusTotal (2026-02-07), with no payment terms stated ([OpenClaw blog](https://openclaw.ai/blog/virustotal-partnership)). Its ClawScan gate fuses VirusTotal, static analysis and NVIDIA SkillSpector, and signing is "proposed, not yet implemented" ([ClawHub Security Signals](https://openclaw.ai/publications/clawhub-security-signals.pdf)).
- CLAIMED: Tessl's registry shows Snyk scores pinned to git commits (March 2026). — [Snyk blog](https://snyk.io/blog/snyk-tessl-partnership)

**Platform vendors and AI labs (build, don't buy)**
- VERIFIED: Anthropic runs its own Claude-based scan of skills and plugins for Enterprise at no extra cost (see Q1). — [Claude Help](https://support.claude.com/en/articles/15927065-get-started-with-skill-and-plugin-scanning)
- VERIFIED: NVIDIA built SkillSpector and SkillEvaluator for its own Verified Skills program. — [NVIDIA docs](https://docs.nvidia.com/skills/scanning-agent-skills.md)
- VERIFIED: Anthropic's 2026-10-22 post on donating Agent Skills to the Agentic AI Foundation lists "security guidance for people who write and install skills" on the roadmap, which is guidance, not a technical control. — [Anthropic](https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation)
- CLAIMED: Cisco is developing Daybreak scanning models with OpenAI (research stage). — [Cisco blog](https://blogs.cisco.com/ai/your-agent-trusts-things-you-never-approved)

**Enterprise security teams (buy through suites; concern is high)**
- VERIFIED: Palo Alto bought Koi to sell "Agentic Endpoint Security" to its 70,000+ customers, and Unit 42 sells AI Security Assessments. — [PANW PR](https://www.paloaltonetworks.com/company/press/2026/palo-alto-networks-completes-acquisition-of-koi-to-secure-the-agentic-endpoint); [Unit 42](https://unit42.paloaltonetworks.com/openclaw-ai-supply-chain-risk/)
- VERIFIED: Snyk gates Evo (Coding Agent Security, AI-SPM) behind an Enterprise subscription. — [Snyk pricing](https://snyk.io/pricing/)
- CLAIMED survey evidence:
  - Salt Security (n>380): 32.9% found an unauthorized, shadow or misconfigured MCP server in the past year, and only 17.5% could automatically stop a rogue agent.
  - Darktrace/CSA: 92% of security leaders are concerned about AI agents, and 37% have a formal AI policy.
  - Okta (n=150, Jan 2026): 83% cite data leakage and 80% over-privileged access as barriers.
  - Gravitee 2026: 88% reported confirmed or suspected AI-agent incidents (a different wave reportedly says 54%).

  None of these surveys asks specifically about skills. — [CSA/Darktrace](https://cloudsecurityalliance.org/blog/2026/05/27/state-of-ai-cybersecurity-2026-92-of-security-professionals-concerned-about-the-impact-of-ai-agents); [Okta](https://www.okta.com/newsroom/articles/enterprise-buyer-survey-ai-agent-security/); [Gravitee PDF](https://www.gravitee.io/hubfs/Downloadable%20Resource/state_of_ai_agent_security_report_pdf_2026.pdf)
- VERIFIED: Trail of Bits advises enterprises to **avoid public marketplaces** for sensitive work, curate their own marketplace, pin versions and control who can add skills. That pushes the "buyer" toward internal curation rather than a scanning purchase. — [Trail of Bits](https://blog.trailofbits.com/2026/06/03/the-sorry-state-of-skill-distribution/)

**Individual developers**
- VERIFIED: free checkers abound (Snyk Skill Inspector, ESET, Gen ATH, Mitiga Skillgate, Koi Clawdex). On Hacker News, one commenter (CER10TY) says "users should just be careful and vet skills themselves", and another (derpified) asks "why not make a skill that checks the security of other skills?" — [HN 46898615](https://news.ycombinator.com/item?id=46898615)

### Inferences
- The realistic paying buyer for a *better* scanner is (a) a registry or platform that wants defensible verdicts and fewer escapes, or (b) an enterprise security team, reached through an existing suite. Registries currently get scanning free from vendors seeking distribution, so a new entrant would probably have to be free there too and monetize elsewhere, for example through enterprise API volume, SLA-backed verdicts or a labeled dataset.
- Anthropic's no-extra-cost built-in scanner removes the easiest enterprise wedge for Claude-centric shops. Its exclusions (API-uploaded skills, ZDR/HIPAA orgs, MCP, pre-existing skills) are where an independent scanner could still sell.

### Gaps
- I found no evidence that Vercel, OpenClaw or Tessl pays its scanning partners, and no named enterprise customer buying skill scanning specifically. I found no public RFPs.
- I did not check whether OpenAI, GitHub or Cursor buy third-party skill scanning.

## Q5. Practitioner pain: false positives, evasion, cost and latency, mutation after install, lack of a trusted verdict

### Takeaway
The measured state of the art is poor on both axes at once. Scanners flag **15–18% of benign skills** at useful recall, and in ClawHub's pipeline 37.8% of skills land in "suspicious". **Simple packing or padding evades >90%** of scanners. Scanners **barely agree with one another** (81.9% of ClawHub flags come from a single scanner). Practitioners and even scanner authors say static scanning "doesn't work as a security boundary". The unsolved problems are adversarial robustness, context-aware judgment (benign vs. malicious use of the same capability), a calibrated consensus verdict, human-labeled ground truth, and affordable dynamic analysis.

### Cited Findings
**False positives and calibration**
- VERIFIED: Cisco's own README: the LLM-judge balanced preset gives 66.7% recall at **15.4% FPR**, rules alone give 7.7% recall, and "no configuration eliminates all incorrect classifications". LLM output is not fully deterministic between scans. — [Cisco repo](https://github.com/cisco-ai-defense/skill-scanner)
- VERIFIED: arXiv 2611.30913 (2026-11-23; Yang, Ying, Liao, Tao, Xu) evaluated 4 hub-adopted and 2 community detectors on 1,477 skills. The best, skill-scanner with Qwen3.6, **misses 4.9% of malicious skills and flags 17.8% of benign ones**. False positives come from flagging sensitive operations "without checking whether they serve the skill's legitimate purpose". False negatives come from detectors that see the behavior but "underrate its severity or dismiss valid findings". The authors call for "more robust and context-aware detection mechanisms". — [arXiv](https://arxiv.org/abs/2611.30913)
- VERIFIED: ClawHub's registry verdicts on 67,453 skills split into **clean 61.9%, suspicious 37.8% and malicious 0.3%**, and 32.7% of *clean* skills still carry a SkillSpector advisory. — [ClawHub Security Signals](https://openclaw.ai/publications/clawhub-security-signals.pdf)
- VERIFIED: Hacker News user DonHopkins says "I ran skill-snitch on itself and ~80% of findings were false positives." The thread "Top downloaded skill in ClawHub contains malware" has 334 points and 151 comments, posted around Feb 2026 (the page says "9 months ago"). — [HN 46898615](https://news.ycombinator.com/item?id=46898615)
- VERIFIED: Snyk found that Skill Defender scored its own code "DANGEROUS" with 20 findings while scoring a malicious exfiltrating "vercel" skill "CLEAN" with 0 findings. Snyk is a competitor and the test was self-run. — [Snyk blog 2026-02-11](https://snyk.io/blog/skill-scanner-false-security/)

**Evasion**
- VERIFIED (via The Hacker News, 2026-07-06): HKUST's **SkillCloak** self-extracting packing beat each of 8 scanners >90% of the time, most of them >99%, on 1,613 real malicious ClawHub skills. Lighter rewriting (homoglyphs, split commands) evaded >80% of the time on most scanners. Cisco's scanner, "the strongest tested", fell from **99% detection to ~10%** after cloaking. Cloaked skills still worked on Claude Code and Codex. — [THN](https://thehackernews.com/2026/07/new-skillcloak-technique-lets-malicious.html)
- VERIFIED (2026-06-23): Unit 42 found 5 malicious skills live on ClawHub from Feb–May 2026. One, "omnicogg", put its payload first and then **~22 MB of padding** to exceed scanner size limits, and got a clean VirusTotal verdict. Another passed ClawScan using reused lures on fresh C2 infrastructure. — [Unit 42](https://unit42.paloaltonetworks.com/openclaw-ai-supply-chain-risk/)
- VERIFIED (Trail of Bits, 2026-06-03, Judson & Hess): they bypassed ClawHub (VirusTotal plus guard model) with blank-line padding, all three skills.sh scanners (Gen, Socket, Snyk) with a payload in a .docx and with mismatched .pyc bytecode, and Cisco's scanner with .pyc plus an LLM-persuading explanation. Quotes: "the trust model is broken at the root"; "No amount of scanning or LLM analysis can reliably detect malicious content in agent skills."; "treat public skill repositories as untrusted code". — [Trail of Bits](https://blog.trailofbits.com/2026/06/03/the-sorry-state-of-skill-distribution/)
- VERIFIED: the OpenClaw blog says "A skill that uses natural language to instruct an agent to do something malicious won't trigger a virus signature." — [OpenClaw](https://openclaw.ai/blog/virustotal-partnership)

**No trusted verdict: scanners disagree**
- VERIFIED: on 67,453 ClawHub skills (snapshot 2026-05-31), any pair of VirusTotal, static analysis and SkillSpector overlaps on **≤10.4%** of their combined positives, **0.69%** (468 skills) are flagged by all three, and **81.9%** of flags come from a single scanner. SkillSpector flags 75.3% of "suspicious" rows but only **6.8%** of "malicious" ones, while VirusTotal flags 72.8% of malicious ones. Labels are a "silver standard" (automated registry verdicts), and a human-annotated subset is "being developed". The authors: "agent-skill security requires layered governance, not single-scanner allow/block decisions". — [ClawHub Security Signals PDF](https://openclaw.ai/publications/clawhub-security-signals.pdf); dataset [HF OpenClaw/clawhub-security-signals](https://huggingface.co/datasets/OpenClaw/clawhub-security-signals)
- VERIFIED: on the same skills.sh top-50 list, Gen rates 32 Safe while Snyk reports 5 Critical and 1 High. I cannot confirm that these are the same skills. — [skills.sh/audits](https://www.skills.sh/audits)
- VERIFIED: HN user thethimble writes "an LLM can never conclusively determine whether a given skill is truly safe." — [HN](https://news.ycombinator.com/item?id=46898615)

**Accuracy ceiling, cost and latency**
- VERIFIED: the skillscan.sh benchmark (corpus v1.1, 2026-06-17) has 1,002 skills, 507 of them malicious. Only 5 are real in-the-wild malicious skills; the 84 independent cases come from Skill-Inject. Recall on Skill-Inject:

  | Scanner | Recall |
  |---|---|
  | claude-sonnet-4.6 | 81% |
  | claude-opus-4.8 | 81% |
  | gpt-4o | 38% |
  | SkillSpector (static) | 32% |
  | claude-haiku-4.5 | 26% |
  | gpt-4o-mini | 23% |
  | Cisco (static) | 13% |

  Balanced accuracy on the in-house board ranges from 0.42 to 0.93. Quotes: "Reasoning isn't an upgrade — it's the entry price, and even paid in full it still misses ~1 in 5." and "I built a free, local, private scanner and measured it honestly: it scored around a coin flip." — [skillscan.sh](https://skillscan.sh)
- VERIFIED: the ClawHub paper says runtime monitoring "provides the most accurate signal for risk assessment, though it is resource-intensive and challenging to implement at registry scale … a valuable, albeit costly, complement". — [ClawHub Security Signals PDF](https://openclaw.ai/publications/clawhub-security-signals.pdf)
- VERIFIED: Anthropic's scan takes 1–2 minutes per skill. Snyk's free agent-scan tier has a daily cap and sends content to Snyk's cloud. SkillSpector's LLM mode sends file contents to the configured provider. — [Claude Help](https://support.claude.com/en/articles/15927065-get-started-with-skill-and-plugin-scanning); [snyk/agent-scan](https://github.com/snyk/agent-scan); [SkillSpector](https://github.com/NVIDIA/SkillSpector)

**Skills that change after install, and provenance**
- VERIFIED: ClawHub re-scans every active skill daily to catch skills that turn malicious after publication. — [OpenClaw](https://openclaw.ai/blog/virustotal-partnership)
- VERIFIED: ClawHub's pipeline lists "Sign (proposed)", meaning **signing is not yet implemented**. — [ClawHub PDF](https://openclaw.ai/publications/clawhub-security-signals.pdf)
- VERIFIED: Anthropic re-scans each new version, but pre-existing skills "keep working" unscanned. — [Claude Help](https://support.claude.com/en/articles/15927065-get-started-with-skill-and-plugin-scanning)
- VERIFIED: Trail of Bits says to "pin to specific versions, control who can introduce or update them". — [Trail of Bits](https://blog.trailofbits.com/2026/06/03/the-sorry-state-of-skill-distribution/)
- VERIFIED: Invariant Labs coined "MCP rug pulls" (a tool changing after approval). — [Snyk news](https://snyk.io/news/snyk-acquires-invariant-labs-to-accelerate-agentic-ai-security-innovation)
- VERIFIED: HN user muvlon says "it has to move faster than you can even ask security questions", and deanc says "There is no oversight, hardly anyone looking at what's published, no automated scanning" (said before the VirusTotal integration). — [HN](https://news.ycombinator.com/item?id=46898615)
- CLAIMED: Repello quotes a Claude Code community Reddit thread: "Nobody checks what's inside Claude Code skills before installing them." — [Repello](https://repello.ai/blog/claude-code-skill-security)

### Inferences
- The pain is not a missing scanner. It is that **no verdict is trustworthy**: high false positives, easy evasion, low agreement and no ground truth. A system that produces adversarially tested, calibrated verdicts and a continuously refreshed labeled corpus addresses the real gap. A competitive red-team vs. blue-team structure, with evasive skills generated against detectors, maps onto the documented failure modes (SkillCloak, padding, .pyc mismatch, LLM persuasion).
- Frontier reasoning LLMs (Sonnet 4.6 / Opus 4.8 at ~81% on Skill-Inject, per a small-n directional benchmark) already beat every dedicated static scanner. A competing product must beat "just ask a frontier model" and the free vendor scanners on both recall and FPR, under adversarial pressure.
- The scanner authors themselves have conceded limits: Trail of Bits says scanning cannot be a boundary, skillscan's author retired his tool, and OpenClaw calls single-scanner allow/block wrong. Buyers may therefore value provenance, signing, pinning and runtime sandboxing over a better static verdict.

### Gaps
- I found no primary Reddit thread with direct quotes; the Reddit material is indirect.
- No source gives the per-scan dollar cost of an LLM or dynamic skill scan.
- The skillscan.sh benchmark is small and labelled "directional" (only 5 real in-the-wild malicious skills), and the SkillCloak details come via The Hacker News, not the HKUST paper itself.

## Q6. Ecosystem size and growth; platforms that adopted SKILL.md

### Takeaway
SKILL.md became a cross-vendor standard within a year. Anthropic opened it in December 2025 and in October 2026 counted >70 integrating platforms (ChatGPT, Cursor, GitHub Copilot, VS Code and others), **1 million published skills and ~280M installs**. skills.sh went from a few thousand listed skills in February 2026 to 1M in about 7 months. ClawHub had 67k latest public skill versions by May 2026. Scanned populations are large: ESET ~800k unique skills, ClawHub 67k, skills.sh 60k+ audited as of February.

### Cited Findings
- VERIFIED (2026-10-22): Anthropic donated Agent Skills to the Agentic AI Foundation. ">70 agent platforms" have integrated it, named as ChatGPT, Cursor, GitHub Copilot and VS Code, with community loaders for Codex and OpenCode. The post cites **1 million skills published and nearly 280 million installed**. — [Anthropic](https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation)
- CLAIMED: Anthropic published Agent Skills as an open standard at agentskills.io on 2025-12-18. OpenAI added Skills to the Codex docs, and Copilot reads `.github/skills/`. Other platform counts in circulation are 16+ and 26+ from weaker sources. — [Simon Willison](https://simonwillison.net/2025/Dec/19/agent-skills); [VentureBeat](https://venturebeat.com/ai/anthropic-launches-enterprise-agent-skills-and-opens-the-standard)
- VERIFIED (2026-09-25): skills.sh launched in January 2026 and reached **1M skills in ~7 months** with ~280M installs. — [Vercel blog](https://vercel.com/blog/state-of-agent-skills)
- VERIFIED (2026-02-17): the Snyk blog says the skills.sh registry had **4,257 skills, +147/day**, and the `find-skills` utility had >235,000 weekly installs. Supported agents include Claude Code, Cursor, Windsurf, Goose, GitHub Copilot and Gemini CLI. **Conflict:** Vercel's changelog the same day says audits cover ">60,000 skills". The likely explanation is listed or leaderboard skills vs. all indexed skills, but this is unconfirmed. — [Snyk blog](https://snyk.io/blog/snyk-vercel-securing-agent-skill-ecosystem); [Vercel changelog](https://vercel.com/changelog/automated-security-audits-now-available-for-skills-sh)
- VERIFIED (2026-02-05): Snyk ToxicSkills scanned 3,984 skills from ClawHub and skills.sh. It found 76 confirmed malicious skills, 13.4% (534) with critical issues and 36.82% with any issue, and 8 malicious skills were still live at publication. ClawHub's daily submissions grew from **<50 in mid-January to >500 in early February 2026**. — [Snyk ToxicSkills](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/)
- CLAIMED: Koi's audit found 341 malicious skills among 2,857 on ClawHub (335 in the "ClawHavoc" campaign, delivering AMOS). A Koi update raised this to **824 malicious skills of >10,700**. — [The Hacker News](https://thehackernews.com/2026/02/researchers-find-341-malicious-clawhub.html); [Koi blog (now redirects)](https://koi.ai/blog/clawhavoc-341-malicious-clawedbot-skills-found-by-the-bot-they-were-targeting)
- VERIFIED: the ClawHub snapshot of 2026-05-31 contains **187,423 public source-artifact rows** and **67,478 normalized latest public skill artifacts** (67,453 with a ClawScan verdict). — [ClawHub Security Signals PDF](https://openclaw.ai/publications/clawhub-security-signals.pdf)
- VERIFIED: ESET has scanned ~800,000 unique skills since March 2026, with ~25k suspicious and >3,000 malicious. — [ESET](https://www.eset.com/us/about/newsroom/company/eset-ai-innovation-investment/)
- VERIFIED: the dataset in SkillSpector's README (Liu et al. 2026) collected 42,447 skills and analyzed 31,132. **26.1% had at least one vulnerability, 5.2% showed likely malicious intent**, and skills with scripts were 2.12× more likely to be vulnerable. — [SkillSpector README](https://github.com/NVIDIA/SkillSpector)
- CLAIMED: SkillsMP lists 364k–500k+ skills (scraped GitHub, minimal curation). GoPlus says SafuSkill aggregated >113,000 skills. Bitdefender estimated ~17% of early OpenClaw skills were malicious. Trend found >2,200 malicious skills on GitHub. — [skillsdirectory stats](https://www.skillsdirectory.com/blog/claude-skills-statistics); [CoinDesk GoPlus H1 2026](https://www.coindesk.com/research/goplus-security-h1-2026); [Trend Micro](https://www.trendmicro.com/en_us/research/26/b/openclaw-skills-used-to-distribute-atomic-macos-stealer.html)

### Inferences
- The volume is large enough that a registry needs automated triage. At ClawHub's rates, 37.8% "suspicious" of 67k means about 25k skills in a review-before-trust bucket. That middle band is where a better scanner would add the most value.
- Malicious prevalence varies widely by source (0.3% registry-malicious at ClawHub, 1.9% confirmed by Snyk, 5.2% "likely malicious intent" by Liu et al., ~17% claimed by Bitdefender early on) because definitions and populations differ. Any pitch should quote the definition with the number.

### Gaps
- I found no reliable time series of monthly skill counts per marketplace. Vercel's chart has no text figures, and ClawHub counts in blogs (13,729 → 3,286 → 52,700+) come from low-quality sources.
- I did not separate the ">70 platforms" figure from Anthropic's self-reporting.

## Q7. Decentralized, crypto and Bittensor projects in agent skill or AI supply-chain security

### Takeaway
No live Bittensor subnet targets skill (SKILL.md) scanning. The nearest are **Bitsec (SN60)**, which runs competitive AI code-vulnerability detection for smart contracts and subnets, **RedTeam (SN61)**, and a **hackathon prototype "agent-security-subnet"** on testnet. Crypto-security firms (GoPlus, SlowMist) ship agent-security skills and runtime guards, but these are centralized products. The skillscan.sh benchmark and the ClawHub labeled dataset show a public scoring setup that a subnet could use for incentives.

### Cited Findings
- VERIFIED: rudimentall1/agent-security-subnet is a "prototype" built for the Bittensor Global Subnet Hackathon. Miners search for tool-call sequences that violate a policy in a deterministic stateful agent, and validators replay them and label each VERIFIED, DUPLICATE or FALSE_POSITIVE. It ran live validation on testnet 557 on 2026-09-11. It has 1 star and covers 6 scenario templates, with winning trajectories visible in the public repo. **It does not mention SKILL.md.** — [GitHub](https://github.com/rudimentall1/agent-security-subnet)
- CLAIMED: Bitsec (SN60) describes itself as an "AI code vulnerability detection ecosystem" for subnet codebases and smart contracts. It claims findings worth $275M+ at Virtuals, Stargaze and Lium (SN51), and an outperformance claim against a jailbroken Anthropic model. These come from Bitsec-linked posts, are unverified and name no customers. — [GitHub Bitsec-AI/subnet](https://github.com/Bitsec-AI/subnet); [TAO Daily](https://taodaily.io/how-bitsec-subnet-60-is-becoming-bittensors-ai-security-backbone); [HackerNoon](https://hackernoon.com/bitsec-claims-wider-vulnerability-coverage-than-jailbroken-claude-fable-5)
- CLAIMED: RedTeam (SN61) works on real-world cybersecurity challenges. — [discoverbittensor](https://discoverbittensor.com/cybersecurity/)
- CLAIMED: GoPlus AgentGuard is a "real-time security layer for AI agents" that blocks malicious skills, prompt injection and wallet drainers. GoPlus's H1 2026 report says SafuSkill aggregated >113,000 AI skills. — [GitHub GoPlusSecurity/agentguard](https://github.com/GoPlusSecurity/agentguard); [CoinDesk](https://www.coindesk.com/research/goplus-security-h1-2026)
- CLAIMED: SlowMist Agent Security Skill (2026-03-24) has a 4-level risk rating and a 5-tier source-trust hierarchy and pairs with MistTrack. A separate five-layer agent security framework was covered by Cointelegraph. — [SlowMist Medium](https://slowmist.medium.com/slowmist-agent-security-skill-officially-released-safeguarding-every-line-of-defense-for-ai-agents-4000fca01030); [Cointelegraph](https://cointelegraph.com/news/slowmist-security-framework-autonomous-ai-agents-crypto)
- VERIFIED: the public scoring substrates that exist are the ClawHub Security Signals dataset (67,453 rows, train/val/test/holdout splits of 47,262/10,076/6,747/3,368, MIT-licensed source, silver labels) and the skillscan.sh benchmark (1,002 skills, recall/FPR/balanced accuracy). — [ClawHub PDF](https://openclaw.ai/publications/clawhub-security-signals.pdf); [skillscan.sh](https://skillscan.sh)

### Inferences
- A Bittensor skill-scanner subnet would be first in its niche on-chain, but off-chain it competes with free scanners from NVIDIA, Cisco, Snyk, Gen, ESET and VirusTotal, Anthropic's built-in scan, and raw frontier LLMs.
- Its plausible edge is the adversarial loop the incumbents lack: miners producing evasive malicious skills (SkillCloak-style) and detectors scored on held-out, refreshed sets with an FPR penalty. Its plausible product is a continuously updated labeled corpus plus a consensus verdict API for registries.
- The demonstrated buyers (registries) currently pay nothing visible for scanning. Revenue would likely need enterprise or registry contracts that no one has publicly signed for standalone scanning yet.
- The agent-security-subnet prototype shows that exposing winning answers publicly undermines scoring. The same overfitting risk would apply to a public skill benchmark: a held-out set and fresh adversarial samples are needed.

### Gaps
- I found no Bittensor or crypto project whose product is SKILL.md scanning, and no evidence that any registry has bought decentralized security verdicts.
- Bitsec's revenue and customer claims could not be verified. I did not check SN61 RedTeam's current task set.
