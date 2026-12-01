# Stakeholders, market framing and messaging for a neutral agent-skill scanner benchmark (as of 2026-12-01)

Research date: 2026-12-01. Every claim carries a URL and one of these labels:
- **VERIFIED**: I read the claim on the primary page in this session. Pages were read through a web-fetch tool that returns a model-extracted digest, so a small risk of extraction error remains.
- **CLAIMED**: from a search snippet, a secondary article, or a page that was blocked to me (Gartner returned HTTP 403, so every Gartner figure below is secondary).
- **SIBLING**: verified or claimed by a researcher in the sibling notes folder `research_notes/에이전트 스킬 보안 문헌과 시장/`, earlier on the same day. I did not re-read those pages, and the sibling's own label is given in brackets.

Vendor surveys are marked **[vendor survey: sponsor sells X]**, because each sponsor benefits from the problem looking large.

No curl or wget was used. All reading was done with the web tools.

---

## Q1. Registries and platforms: what they say publicly about skill/plugin security, their review process, its limits, and what help they want

### Takeaway
Every major registry and platform has publicly admitted that its review is incomplete:
- OpenClaw: "not a silver bullet".
- GitHub: skills are "not verified by GitHub".
- Anthropic: Claude Code plugins "can execute arbitrary code".
- Cursor: installation is "at the discretion and risk of the installing user".

The help they have actually sought is scanner partnerships, not money:
- ClawHub took VirusTotal, NVIDIA SkillSpector and Tencent A.I.G as evidence feeds.
- skills.sh took Gen, Socket and Snyk.

The large platform owners (Anthropic, OpenAI) built in-house scans whose internals and error rates they do not publish.

No registry has publicly asked for human-labelled ground truth or a scanner benchmark. Yet ClawHub's own data shows that its scanners barely agree with one another, and that its labels are "silver" (machine-made). That is the gap a neutral benchmark addresses, though it is an unstated need, not a stated one.

### Cited Findings
**OpenClaw / ClawHub**
- **VirusTotal partnership.** VERIFIED — [OpenClaw blog, 2026-02-07](https://openclaw.ai/blog/virustotal-partnership). Post by Peter Steinberger, Jamieson O'Reilly and Bernardo Quintero.
  - Goal: "to bring security scanning to ClawHub".
  - Rationale: agents "can be manipulated through language itself".
- **Limits they admit (same post):**
  - "this is not a silver bullet"
  - "VirusTotal scanning won't catch everything"
  - "A carefully crafted prompt injection payload won't show up in a threat database"
  - "A clean scan doesn't mean a skill is safe"
  - "We expect some false positives initially—security tooling isn't perfect"
- **What they ask of the community:** report suspicious behaviour to security@openclaw.ai, and send appeals for wrongly flagged skills to the same address.
- **Transparency:** "Scan results are displayed on every skill page and in version history."
- **Promises:** a threat model, a public security roadmap, a codebase-audit write-up and a reporting process with SLAs, all "in the coming days". The post closes with "This is the beginning, not the end." The sibling note found no published roadmap.
- **Steinberger's framing:** "Security is defense in depth. This is one layer. More are coming." CLAIMED — [The Hacker News, Feb 2026](https://thehackernews.com/2026/02/openclaw-integrates-virustotal-scanning.html)
- **ClawHub's current pipeline.** SIBLING [VERIFIED] — [arXiv 2606.01494 via HF papers](https://huggingface.co/papers/2606.01494.md); [OpenClaw NVIDIA blog](https://openclaw.ai/blog/openclaw-nvidia-skill-security)
  - Inputs: VirusTotal, ClawHub static analysis, NVIDIA SkillSpector and Tencent A.I.G.
  - These feed ClawScan, an LLM judge on GPT-5.5.
  - Pairwise agreement between scanners is Cohen's κ 0.045–0.082. 81.9% of flagged skills are flagged by only one scanner.
  - The paper calls its labels "silver" (automated, not human ground truth) and says "No scanner observes the runtime layer".
  - SkillSpector findings are advisory only.

**Vercel / skills.sh**
- **Automated audits, since 2026-02-17.** VERIFIED — [Vercel changelog, 2026-02-17](https://vercel.com/changelog/automated-security-audits-now-available-for-skills-sh), by Andrew Qu and Liz Hurder.
  - Stated purpose: to "help developers use skills with confidence".
  - Three independent partners (Gen, Socket, Snyk) audit "over 60,000 skills".
  - Results are public on each skill page and are shown before install in skills@1.4.0. Skills "flagged as malicious are automatically hidden from the leaderboard and search results".
  - The post states **no limits or disclaimers** and does **not** ask for more partners. The only feedback route is vercel.com/feedback.
- **The three auditors disagree on the top 50 skills.** SIBLING [VERIFIED] — [skills.sh/audits](https://www.skills.sh/audits)
  - Snyk: 5 Critical and 1 High.
  - Gen: 32 Safe and 1 Medium.
  - Socket: 33 with zero alerts.

**Anthropic**
- **Agent Skills donated to the Agentic AI Foundation.** VERIFIED — [Anthropic, 2026-10-22](https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation)
  - Size of the attack surface: "More than 70 agent platforms, including ChatGPT, Cursor, GitHub Copilot, and VS Code, have integrated Agent Skills since we published the standard in December 2025." Also: "So far, 1 million skills have been published and nearly 280 million installed."
  - The only security item on the roadmap is "security guidance for people who write and install skills". The post says nothing on verification or trust.
  - Governance language: "open, community-driven, and vendor-neutral".
- **Claude Code trust model.** SIBLING [VERIFIED] — [Claude Code plugin security](https://code.claude.com/docs/en/plugins/security)
  - "A Claude Code plugin you install can execute arbitrary code on your machine with your user privileges."
  - "Anthropic does not control what MCP servers, files, or other software are included in plugins and cannot verify that they will work as intended or that they won't change."
- **Claude plugin directory.** SIBLING [VERIFIED] — [Submit your plugin](https://claude.com/docs/plugins/submit); [pre-submission checklist](https://claude.com/docs/plugins/pre-submission-checklist)
  - Every version gets a security scan. A human reviewer looks at each new listing, and risky constructs are held for review.
  - Explicit carve-out: "A script that `SKILL.md` only tells Claude to run isn't part of this check".
- **Claude Enterprise.** An org-level "Skill and plugin security scanning" switch exists at no extra cost. Its engine and accuracy are undocumented. SIBLING [VERIFIED] — [Claude Help](https://support.claude.com/en/articles/15927065-get-started-with-skill-and-plugin-scanning)

**OpenAI**
- **Directory submission.** SIBLING [VERIFIED] — [Submit plugins](https://developers.openai.com/codex/submit-plugins)
  - Identity verification is required.
  - "required skill scans must finish successfully before you can submit". What these scans check is undisclosed.
  - Human review uses test cases.
  - "OpenAI scans your hosted MCP server daily."
  - Plugins with lifecycle hooks cannot be submitted.

**GitHub**
- **`gh skill`, 2026-04-16.** Skills are "not verified by GitHub" and "may contain prompt injections, hidden instructions, or malicious scripts". SIBLING [VERIFIED] — [GitHub changelog](https://github.blog/changelog/2026-04-16-manage-agent-skills-with-github-cli/)
- **Agent Plugins 1.0, 2026-08-12.** Managed-settings allowlists, but no scanning is mentioned. SIBLING [VERIFIED] — [GitHub changelog](https://github.blog/changelog/2026-08-12-agent-plugins-1-0-in-vs-code-copilot-cli-and-the-copilot-app)

**Cursor**
- **Marketplace review.** SIBLING [VERIFIED] — [Cursor marketplace security](https://cursor.com/help/security-and-privacy/marketplace-security), which now redirects to a "Grok Build Marketplace" page.
  - "Every plugin in the ... Marketplace is manually reviewed before it's listed."
  - "Every plugin update is reviewed manually."
  - Installation is "at the discretion and risk of the installing user".

**Microsoft and Google**
- No primary Microsoft page on scanning skills was found. VS Code relies on consent, a private marketplace and sandboxing. SIBLING [CLAIMED] — [Visual Studio Magazine, 2026-10-15](https://visualstudiomagazine.com/articles/2026/10/15/microsoft-and-github-keep-giving-ai-agents-more-power-and-more-restrictions.aspx)
- Google's Gemini CLI gallery: "Google does not vet, endorse, or guarantee the functionality or security of these extensions." SIBLING [CLAIMED (snippet)] — [geminicli.com/extensions](https://geminicli.com/extensions/)

**Standards bodies (the closest thing to an articulated "help wanted")**
- **OWASP Agentic Skills Top 10 scanner-integration guide.** VERIFIED — [OWASP AST10 scanner integration, last updated March 2026](https://owasp.github.io/www-project-agentic-skills-top-10/skill-scanner-integration.html)
  - What scanners should do: "Implement confidence scoring", "Non-blocking Scans", "Clear Reporting", SARIF output, and a multi-scanner merge keyed on SHA-256 digests.
  - It names NVIDIA SkillSpector as the recommended open-source scanner.
  - It mentions **no benchmarks and no labelled datasets**.
  - "We welcome new contributors and leaders."
- **AAIF.** I found no Agentic AI Foundation working-group output on skill scanning. A CSA note says AAIF has Security and Privacy, and Identity and Trust, working groups. CLAIMED — [CSA research note on AAIF, 2026-10-29 (AI-assisted, not officially reviewed)](https://labs.cloudsecurityalliance.org/wp-content/uploads/2026/10/CSA_research_note_aaif_agent_stack_standards_governance_20261029-csa-styled.pdf)

**The strongest outside critique, read by the platforms**
- **Trail of Bits, "The sorry state of skill distribution".** VERIFIED — [Trail of Bits, 2026-06-03](https://blog.trailofbits.com/2026/06/03/the-sorry-state-of-skill-distribution/), by Samuel Judson and Tjaden Hess.
  - Thesis on the scanners they tested: "we tested them, and they don't work".
  - "No amount of scanning or LLM analysis can reliably detect malicious content in agent skills."
  - "Better scanners will help at the margins, but the trust model is broken at the root."
  - "We strongly discourage the use of skills.sh, ClawHub, and similar marketplaces"
  - "treat public skill repositories as untrusted code"

### Inferences
- **The stated needs, in the platforms' own words, are:** catch what threat databases miss ("prompt injection payload"), keep false positives down and appealable, and show results transparently on each skill page. A neutral benchmark that publishes per-scanner miss and false-alarm rates on prompt-injection-style and evasive skills maps directly onto these admitted limits.
- **Registries have chosen ensembles of free partner scanners.** ClawHub uses four signals plus an LLM judge, and skills.sh uses three. Those scanners disagree (κ about 0.05–0.08; Snyk flags Critical where Gen and Socket flag nothing). An ensemble is only as good as the registry's ability to weight its members, and nobody publishes per-member accuracy against human labels. So the most defensible value claim is **"tell registries which scanner to trust, for which threat"**, not "another scanner".
- **Anthropic and OpenAI run undisclosed in-house scans.** They are unlikely integrators. They are possible participants or benchmark subjects only if a benchmark can test their scans, and today it cannot: their scans are not exposed as APIs.
- **Talking to platforms needs a different tone.** No platform has publicly asked for outside help with ground truth. The pitch therefore cannot be "you asked for this". It has to be "your own published limits imply this".

### Gaps
- I found no public statement from any registry asking for human-labelled data, a benchmark, or scanner accuracy figures.
- I found no OpenClaw public security roadmap, despite the February 2026 promise. The sibling note also found none.
- I found no primary Microsoft or Google page on skill vetting.
- I could not confirm whether Vercel or OpenClaw pays its scanner partners. The sibling note found no disclosure.

---

## Q2. Enterprise security teams and individual developers: stated pain and requirements; analyst categories and market size

### Takeaway
Enterprise surveys from 2026 agree on three things:
- Inventory is the first gap: about 21% keep a real-time agent registry, and 47% cannot reliably inventory their agents.
- Approval and accountability are weak: 9.5% have a named accountable owner.
- Incidents are common: about 52–65% report an incident or an agent acting out of scope.

Respondents name **vendor transparency** (26.8%) and **industry standards** (22.6%) among the top things that would raise their confidence.

None of these surveys asks about skills specifically. All of them are vendor-sponsored.

**Analysts** file the space under three labels:
- Gartner "AI TRiSM": runtime inspection and enforcement.
- Gartner "AI security platforms" and "guardian agents".
- Forrester AEGIS: six domains, with "least agency" and "continuous assurance".

**Market size** estimates for 2026 differ about 15x: from $1.65B (MarketsandMarkets) to $25.9B (Polaris). Gartner frames guardian agents as 10–15% of the agentic AI market by 2030, from under 1% of agentic AI budgets today.

### Cited Findings
**Enterprise practitioner surveys (2026)**
- **Gravitee, third wave.** [vendor survey: Gravitee sells agent/API governance; fieldwork by Opinion Matters] VERIFIED — [Gravitee, State of AI Agent Security](https://www.gravitee.io/state-of-ai-agent-security)
  - Sample: fielded 8–19 October 2026; n=900 senior technology leaders; organisations with 250+ employees in the UK and US.
  - 11.6% fully secure and govern every agent before production, down from 19.7% in April 2026.
  - 9.5% have a named individual formally accountable for agents.
  - 51.7% experienced or suspected an agent security incident in the past 12 months.
  - 12.5% can fully reconstruct what an agent did 30 days earlier.
  - 6.3% can revoke all of an agent's access within an hour.
  - Pre-launch controls: an IT/CISO security review is used by only 31.2%.
  - What would most raise confidence: "greater vendor transparency (26.8%)", internal skills and training (25.6%), real-time visibility into agent behaviour (25.6%), "proven secure deployments at scale (24.8%)", "industry standards or frameworks (22.6%)".
  - There are no statistics on MCP, plugins or skills.
- **Cequence/EMA, "Agents Without Guardrails".** [vendor survey: Cequence sells API/agent security] CLAIMED (secondary, full page read) — [SecureWorld, 2026-08-31](https://www.secureworld.io/industry-news/enterprise-ai-agents-governance); original PDF: [Cequence/EMA](https://www.cequence.ai/wp-content/uploads/2026/08/EMA-Research-Report-Agents-Without-Guardrails.pdf)
  - n=202 IT and security leaders.
  - 47% "cannot reliably inventory all the agents deployed".
  - Roughly 14% "let agents connect to outside tools and data" without restriction.
  - 49% have a dedicated team maintaining and auditing the allowed list.
  - 65% have had an agent act outside its intended scope.
  - 67.8% have had a security or governance review delay or stop a deployment.
  - CIOs and CTOs approve 54.5% of deployments; CISOs approve 15.8%.
  - 30% of pilots have been paused or abandoned. Of those, 48.5% cite security risk.
- **CSA/Strata Identity.** [vendor survey: commissioned by Strata Identity, an identity vendor; run by CSA] VERIFIED — [CSA press release, 2026-02-05](https://cloudsecurityalliance.org/press-releases/2026/02/05/cloud-security-alliance-strata-survey-finds-that-enterprises-are-in-time-to-trust-phase-as-they-build-ai-autonomy-foundations)
  - n=285; fieldwork September–October 2025.
  - "Only 21% of organizations maintain a real-time registry or inventory of their agents."
  - 28% "can reliably trace agent actions to a human or system across all environments".
  - A Strata whitepaper elsewhere gives 18% for the registry figure; CSA's own page says 21%. CLAIMED — [search summary](https://www.strata.io/resources/whitepapers/securing-autonomous-ai-agents-csa-survey-report-2026-strata-identity/)
- **Other surveys.** SIBLING [CLAIMED] — [CSA/Darktrace](https://cloudsecurityalliance.org/blog/2026/05/27/state-of-ai-cybersecurity-2026-92-of-security-professionals-concerned-about-the-impact-of-ai-agents); [Okta](https://www.okta.com/newsroom/articles/enterprise-buyer-survey-ai-agent-security/)
  - Darktrace/CSA: 92% of security professionals are concerned about AI agents.
  - Okta (n=150, January 2026): 83% cite data leakage as a barrier.
  - Salt Security: 32.9% found a shadow or misconfigured MCP server.
- **Akto 2025.** [vendor survey: Akto sells MCP/agent security] CLAIMED (snippet) — [Akto, State of Agentic AI Security 2025](https://www.akto.io/state-of-agentic-ai-security-2025)
  - 21% have a fully maintained inventory of AI agents and MCP connections.
  - 79% have no formal governance policy for agents or MCP.

**What enterprises actually do**
- Practice is provenance-first: allowlist marketplace sources in managed settings (Claude Code `strictKnownMarketplaces`; the same keys in Copilot Business/Enterprise), curate an internal marketplace, and pin versions. SIBLING [VERIFIED] — [Claude Code org doc](https://code.claude.com/docs/en/plugins/org); [GitHub changelog 2026-08-12](https://github.blog/changelog/2026-08-12-agent-plugins-1-0-in-vs-code-copilot-cli-and-the-copilot-app)
- Trail of Bits tells enterprises to "curate skill marketplaces for their employees and agents" and to "know where your dependencies come from, pin to specific versions, control who can introduce or update them". VERIFIED — [Trail of Bits, 2026-06-03](https://blog.trailofbits.com/2026/06/03/the-sorry-state-of-skill-distribution/)
- Private skill registries are appearing:
  - JFrog Agent Skills Registry: AI scan at upload; open beta.
  - Cloudsmith AI Skills Registry: reportedly launched 2026-11-09.

  SIBLING [CLAIMED] — [JFrog](https://jfrog.com/ai-catalog/skills-registry/); [Cloudsmith](https://cloudsmith.com/product/ai-skills-registry)
- No public RFP or named enterprise case study for buying skill scanning was found. SIBLING [gap noted in vendors_buyers_pain.md]

**Individual developers**
- **Stack Overflow 2025 developer survey.** CLAIMED (secondary) — [The New Stack](https://thenewstack.io/23-of-devs-regularly-use-ai-agents-per-stack-overflow-survey/); [Stack Overflow blog](https://stackoverflow.blog/2025/12/29/developers-remain-willing-but-reluctant-to-use-ai-the-2025-developer-survey-results-are-here/)
  - Released 2025-07-29, with more than 49,000 respondents.
  - 81% of developers have "security and data privacy" concerns about AI agents.
  - 87% worry about the accuracy of agent output.
- **Hacker News thread "Top downloaded skill in ClawHub contains malware".** SIBLING [VERIFIED] — [HN 46898615](https://news.ycombinator.com/item?id=46898615)
  - "users should just be careful and vet skills themselves" (CER10TY)
  - "an LLM can never conclusively determine whether a given skill is truly safe" (thethimble)
  - "I ran skill-snitch on itself and ~80% of findings were false positives" (DonHopkins)

**Analyst categories**
- **Gartner, guardian agents.** CLAIMED (Gartner page returned 403) — [Gartner press release, 2025-06-11](https://www.gartner.com/en/newsroom/press-releases/2025-06-11-gartner-predicts-that-guardian-agents-will-capture-10-15-percent-of-the-agentic-ai-market-by-2030); [IT Brew, 2026-03-06](https://www.itbrew.com/stories/2026/03/06/guardian-agents-are-here-and-ready-to-disrupt-the-market)
  - Headline prediction: "Guardian Agents will Capture 10-15% of the Agentic AI Market by 2030".
  - IT Brew reports that businesses spend "less than 1% of their agentic AI budget on guardian agents today", rising to "5%–7% by 2028".
  - IT Brew also reports a February (2026) Gartner Market Guide for guardian agents, and quotes analyst Avivah Litan: "guardian agents also need their own guardians"; "Without such independent safeguards, supervisory agents could inadvertently introduce new errors".
- **Gartner, AI TRiSM.** Gartner's *Market Guide for AI Trust, Risk and Security Management* was published around 2025-02-18 (Avivah Litan et al.). Vendors cite its "AI runtime inspection and enforcement" layer and a "governance and runtime enforcement" segment. CLAIMED (vendor reprints and snippets) — [Gartner abstract](https://gartner.com/en/documents/6185655); [HiddenLayer](https://hiddenlayer.com/news/hiddenlayer-recognized-in-2025-gartner-market-guide-for-ai-trust-risk-and-security-management-ai-trism)
- **Gartner, "AI security platforms".** Named a Top Strategic Technology Trend for 2026 on 2025-10-20, described as a unified way to secure third-party and custom-built AI applications. Prediction: "over 50% of enterprises will use AI security platforms" by 2028. CLAIMED — [Gartner press release, 2025-10-20](https://www.gartner.com/en/newsroom/press-releases/2025-10-20-gartner-identifies-the-top-strategic-technology-trends-for-2026); [Network World](https://networkworld.com/article/4076316/ai-dominates-gartners-top-strategic-technology-trends-for-2026.html)
- **Gartner, 2027 trends.** Published 2026-10-20; one of the three themes is "governing the autonomous agent platform". CLAIMED — [Gartner press release, 2026-10-20](https://www.gartner.com/en/newsroom/press-releases/2026-10-20-gartner-identifies-the-top-strategic-technology-trends-for-2027)
- **Gartner, the skeptic's anchor.** More than 40% of agentic AI projects will be cancelled by the end of 2027, citing cost, unclear value and "inadequate risk controls". Gartner also estimates that only about 130 of thousands of "agentic" vendors are genuine ("agent washing"). CLAIMED — [Gartner press release, 2025-06-25](https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027)
- **Forrester, AEGIS.** VERIFIED — [Forrester blog](https://www.forrester.com/blogs/introducing-aegis-the-guardrails-that-cisos-need-for-the-agentic-enterprise/)
  - Jeff Pollard, "Introducing AEGIS". The fetch tool read the date as **Aug 12 2026**. I could not cross-check it, and the framework may be older.
  - Six domains: GRC; IAM; data security and privacy; application security; threat management; Zero Trust.
  - Principles: "least agency", "continuous assurance", "explainable outcomes".
  - First recommendation: "Establish governance, build inventory systems, and define acceptable use."
  - The post does **not** mention agent supply chain, plugins, skills or approval workflows.
- **AEGIS as a procurement tool.** A CSA note says Forrester mapped AEGIS to NIST AI RMF and ISO/IEC 42001, and reframed it as a procurement tool on 2026-08-21. CLAIMED — [CSA research note, Aug 2026](https://labs.cloudsecurityalliance.org/research/csa-research-note-forrester-aegis-agentic-ai-controls-202608/)

**Market-size estimates (each defines the market differently)**
- **MarketsandMarkets.** VERIFIED (its own press page, dated "05/04/2026") — [MarketsandMarkets](https://www.marketsandmarkets.com/PressReleases/agentic-ai-security.asp)
  - Agentic AI security: "USD 1.65 billion in 2026" to "USD 13.52 billion by 2032", a "42.0%" CAGR.
  - Segments include prompt security tools, guardrail frameworks, and AI pen-testing and red-teaming tools.
  - The 34 named players include Microsoft, Palo Alto, CrowdStrike, Zenity, Noma, Promptfoo and Geordie AI.
- **Polaris.** AI agent security: $18.57B (2025) and $25.88B (2026), a 39.49% CAGR to 2034. The scope covers identity, runtime, governance, data security and threat detection. CLAIMED (snippet) — [Polaris](https://www.polarismarketresearch.com/industry-analysis/ai-agent-security-market)
- **Technavio.** These are incremental growth figures, not market size. CLAIMED (snippet) — [Technavio](https://www.technavio.com/report/cybersecurity-solutions-for-agentic-and-autonomous-ai-systems-market-industry-analysis)
  - Cybersecurity for agentic and autonomous AI systems: +$2.88B over 2025–2030, at a 38.5% CAGR.
  - AI agent security and identity platforms: +$5.96B, at a 19.8% CAGR.

### Inferences
- **What enterprises say they need is upstream of scanning:** inventory, ownership, approval and revocation. Skill scanning would plug in at the **admission gate**: whenever a skill enters the internal catalogue or is bumped to a new version. That gate is where a scanner's false-positive rate decides whether security reviews "delay or stop" deployments (67.8% in the Cequence survey).
- **The demand signal closest to a neutral benchmark** is Gravitee's top confidence lever, "greater vendor transparency" (26.8%), together with "industry standards or frameworks" (22.6%), plus the CSA report that Forrester reframed AEGIS as a procurement tool. Procurement needs comparable numbers. This is my synthesis; no survey asks about scanner benchmarks.
- **The analyst framing fits "independent safeguards".** Gartner's guardian-agent analysts themselves warn that guardians need "their own guardians" and "independent safeguards". A neutral measurement of guardian/scanner accuracy is a natural answer to that line, and it is better framing than claiming a share of the guardian-agent market.
- **Use market-size figures cautiously.** They span about 15x for the same year and none isolates skill scanning. They size the general neighbourhood, not a skill-scanning or benchmark market.

### Gaps
- No survey I found asks about agent skills, SKILL.md, plugin marketplaces or skill allowlisting specifically.
- No analyst category or market estimate covers skill or plugin scanning, or security benchmarking/testing of AI scanners.
- Gartner primary pages were blocked (403). All Gartner numbers are via press and secondary coverage. The guardian-agent Market Guide (February 2026) was not read.
- The Forrester AEGIS publication date is uncertain (the fetch tool reported 2026-08-12).

---

## Q3. Funding and M&A signals in agent security (2025–2026): who bought what, and in which category

### Takeaway
2025–2026 has been an acquisition wave. Platform incumbents are buying agent-security specialists at a reported $150–400M each:
- Palo Alto–Koi (completed 2026-04-14, reportedly about $400M, "Agentic Endpoint Security").
- Snyk–Invariant Labs (2025-06-24).
- OpenAI–Promptfoo (2026-03-09, red-teaming and evals).
- Proofpoint–Acuvity (2026-02).
- Varonis–AllTrue ($150M).
- Upwind–Aegis (2026-09-23; explicitly "AI agents, skills and plugins").

The scanner and evaluation tools are being absorbed into vendor suites and one model lab. That is the neutrality argument: **the evaluators are becoming the vendors**. No company has been funded specifically to scan skills or to benchmark scanners.

### Cited Findings
- **Palo Alto Networks–Koi.** SIBLING [VERIFIED PR; price CLAIMED] — [PANW press release](https://www.paloaltonetworks.com/company/press/2026/palo-alto-networks-completes-acquisition-of-koi-to-secure-the-agentic-endpoint); [SecurityWeek](https://securityweek.com/palo-alto-networks-to-acquire-koi-in-reported-400-million-transaction/)
  - Announced around February 2026 and completed 2026-04-14. Terms were undisclosed; about $400M is reported via Globes.
  - The category name is "Agentic Endpoint Security (AES)", built into Prisma AIRS and Cortex XDR.
  - Koi had raised $48M (seed plus a $38M Series A) in September 2025. SIBLING [CLAIMED]
- **Snyk–Invariant Labs**, 2025-06-24, terms undisclosed. Invariant coined "tool poisoning" and "MCP rug pulls", and is the origin of mcp-scan/agent-scan. SIBLING [VERIFIED] — [Snyk news](https://snyk.io/news/snyk-acquires-invariant-labs-to-accelerate-agentic-ai-security-innovation)
- **OpenAI–Promptfoo.** CLAIMED (secondary, full page read) — [TechCrunch, 2026-03-09](https://www.techcrunch.com/2026/03/09/openai-acquires-promptfoo-to-secure-its-ai-agents/)
  - Announced 2026-03-09; value undisclosed.
  - Promptfoo had raised $23M at an $86M valuation (PitchBook) and is "used by more than 25% of Fortune 500 companies".
  - Its technology goes into "OpenAI Frontier" for automated red-teaming and evaluation of agentic workflows.
  - OpenAI "expects to continue building out Promptfoo's open source offering". The article does not say whether Promptfoo stays multi-vendor.
- **Proofpoint–Acuvity**, around 2026-02-12, terms undisclosed. Acuvity "specializes in visibility and governance for AI applications" and monitors "Model Context Protocol (MCP) servers and locally installed AI tools". The same article: "Varonis acquired AI security firm AllTrue.ai for $150 million" about a week earlier. CLAIMED (secondary, full page read) — [CyberScoop, 2026-02-12](https://cyberscoop.com/proofpoint-acuvity-deal-agentic-ai-security/)
- **Upwind–Aegis**, 2026-09-23, terms undisclosed. Co-founder Omri Limor: "We initially built Aegis as a startup to tackle the missing security layer around AI agents, skills and plugins". The deal forms "Upwind AI Security Labs". The article is a contributed piece, not newsroom reporting. CLAIMED (secondary, full page read) — [TNW](https://thenextweb.com/news/upwind-acquires-aegis-ai-security-labs)
- **Earlier AI-security deals.** Forrester describes an "M&A feeding frenzy". SIBLING [CLAIMED] — [Forrester blog](https://www.forrester.com/blogs/securing-ais-ma-feeding-frenzy-is-on); [BankInfoSecurity](https://www.bankinfosecurity.com/crowdstrike-buys-pangea-for-260m-to-guard-enterprise-ai-use-a-29480); [SecurityWeek](https://www.securityweek.com/check-point-to-acquire-ai-security-firm-lakera/)
  - Check Point–Lakera: about $300M reported.
  - CrowdStrike–Pangea: $260M.
  - SentinelOne–Prompt Security: about $250M, per a Forrester estimate.
- **Other agent-identity deals:** Cisco–Astrix (non-human identity) and SailPoint–Entro. Dates were not established. CLAIMED (snippet) — [SecurityWeek](https://www.securityweek.com/cisco-moves-to-acquire-astrix-security-to-tackle-non-human-identity-risks/amp/); [SC World](https://www.scworld.com/brief/sailpoint-acquires-entro-security-to-enhance-ai-agent-security)
- **Socket**: $60M Series C at a $1B valuation on 2026-05-20 (Thrive Capital), growing from 7,500 to more than 20,000 organisations. Socket is one of the skills.sh auditors. SIBLING [CLAIMED] — [Socket blog](https://socket.dev/blog/socket-raises-60m-series-c-press-release)
- **2026 Series A rounds** for agent runtime and governance. SIBLING [CLAIMED] — see vendors_buyers_pain.md
  - Straiker: $64M.
  - Bay: $37M.
  - Pluto: $34M.
  - Geordie AI: $30M.
  - Rein: $25M.
- **Code4rena is winding down.** It was a crypto-native competitive audit platform. The decision was announced 2026-05-13, and Immunefi takes over its bounty clients. No reason is given beyond "After careful consideration". Code4rena had raised $6M from Paradigm in 2023 and was acquired by Zellic in 2024. CLAIMED (secondary, full page read) — [The Block, 2026-05-13](https://www.theblock.co/post/401179)

### Inferences
- **Buyers pay for agent security as a feature of an existing control point:** endpoint (Koi), AppSec/supply chain (Snyk, Socket), data security (Varonis), email/DLP (Proofpoint), cloud runtime (Upwind), or a model platform (OpenAI). A neutral benchmark does not compete with these. It **scores** them, and its customers would be the people choosing between them.
- **The OpenAI–Promptfoo deal is the clearest neutrality hook.** The most widely used open-source agent red-team and eval tool is now owned by a model vendor. Snyk owns agent-scan, and Palo Alto owns Koi's Clawdex. Measurements produced by interested parties are what a neutral benchmark is defined against.
- **Code4rena's wind-down is a caution for crypto-native security marketplaces.** The reason is unstated, so it cannot be read as proof that the model failed.

### Gaps
- I found no deals dated October–November 2026. My search for that window returned none.
- Most prices are reported, not filed: Koi's about $400M, Lakera, Pangea, Prompt Security. Promptfoo's and Invariant's prices are unknown.
- I found no funding round for a company whose product is benchmarking or testing AI security tools. AMTSO-style test labs for agent security do not appear to exist yet.

---

## Q4. How comparable public-good security projects state their mission and value, and what framing helped adoption

### Takeaway
The durable projects use a short, repeated pattern:
1. A **free/open/public-benefit** claim.
2. An **automation** claim: no manual work, a default.
3. A **transparency** claim: public log, public results.
4. A **cooperative, not-one-vendor** claim: "beyond the control of any one organization".

Measurement bodies (MLCommons, AMTSO) add "fair", "objective" and "standardize measurement to enable informed decisions".

VirusTotal is the key counter-model. It aggregates scanners but **refuses to rank them** ("not designed as a tool to perform antivirus comparative analyses"), and in 2016 it enforced reciprocity ("everyone who benefits from the community also needs to give back"). A scanner benchmark that ranks vendors walks straight into the tension VirusTotal avoided.

### Cited Findings
**Mission statements (verbatim)**
- **Let's Encrypt.** VERIFIED — [letsencrypt.org/about](https://letsencrypt.org/about/)
  - "Let's Encrypt is a free, automated, and open Certificate Authority (CA), run for the public's benefit."
  - Principles: Free, Automatic, Secure, Transparent ("All certificates issued or revoked will be publicly recorded and available for anyone to inspect"), Open, and Cooperative ("a joint effort to benefit the community, beyond the control of any one organization").
  - Run by the nonprofit ISRG.
- **Sigstore.** VERIFIED — [Sigstore overview](https://docs.sigstore.dev/about/overview/)
  - "Sigstore is an open source project for improving software supply chain security."
  - Framing: "free to use for all developers and software providers"; a "public-good, non-profit service"; a "permanent transparency log" (Rekor); "ephemeral signing keys", so "no need to manage keys".
  - Backed by OpenSSF, with contributors from Google, Red Hat, Chainguard, GitHub and Purdue.
- **OpenSSF Scorecard.** VERIFIED — [scorecard.dev](https://scorecard.dev/)
  - Tagline: "Build better security habits, one test at a time". Description: "Quickly assess open source projects for risky practices."
  - "Scorecard assesses open source projects for security risks through a series of automated checks"
  - "Each automated check returns a score out of 10 and a risk level."
  - "created by OSS developers to help improve the health of critical projects that the community depends on"
  - It can "evaluate the security posture of over 1 million of the most used OSS projects".
  - Part of OpenSSF, "a cross-industry collaboration".
- **OpenSSF.** VERIFIED — [openssf.org/about](https://openssf.org/about/)
  - Mission: "to inspire and enable the community to secure the open source software we all depend on."
  - Vision: "a future where OSS is universally trusted, secure, and reliable."
  - Values: "OSS is a digital public good and as an industry, we have an obligation to address the security concerns with the community."
- **VirusTotal.** VERIFIED — [VT docs, How it works](https://docs.virustotal.com/docs/how-it-works); [VT docs, antivirus stats](https://docs.virustotal.com/docs/antivirus-stats); [VT blog "Maintaining a healthy community", 2016-05-04](https://blog.virustotal.com/2016/05/)
  - Self-description: it "simply act[s] as an aggregator of information", which allows "an objective and unbiased service".
  - Sharing: "you are contributing to raise the global IT security level". Results are shared with the submitter and "between the examining partners". The service is "free to end users for non-commercial use", and Premium is commercial.
  - "VirusTotal service was not designed as a tool to perform antivirus comparative analyses" but "as a tool that checks suspicious samples with several antivirus solutions", which also "helps antivirus labs by forwarding them the malware they fail to detect".
  - The 2016 policy required scanners to "integrate their detection scanner in the public VT interface" to keep API access. New scanners "will need to prove a certification and/or independent reviews from security testers", tied to AMTSO practice. Rationale: "everyone who benefits from the community also needs to give back to the community". It also says: "VirusTotal should not be used to generate comparative metrics between different antivirus products."
- **AMTSO (Anti-Malware Testing Standards Organization).** VERIFIED — [amtso.org/about-amtso](https://www.amtso.org/about-amtso/)
  - Founded 2008, with more than 60 members, "mainly security vendors and expert test labs".
  - It addresses "the global need for improvement in the objectivity, quality and relevance" of cybersecurity testing.
  - Its Testing Protocol Standard is "a framework for fair, open, and trustworthy testing", aiming at "useful, fair and above all transparent testing".
- **MLCommons.** VERIFIED — [mlcommons.org/about-us](https://mlcommons.org/about-us/)
  - "Our mission is to standardize AI measurement and enable informed decisions."
  - Comparable measurement needs a "trusted, sustainably operating organization".
  - Better measurement "de-risks and grows the AI market".
  - It describes itself as "global, inclusive, and fair". It does not use the word "neutral".
- **Socket** (a commercial comparator). VERIFIED — [socket.dev/about](https://socket.dev/about)
  - It positions itself as "transforming how organizations protect their applications from the rising threat of software supply chain attacks".
  - It "proactively detects and blocks malicious packages in real time", unlike tools that are "reactive and disrupt developer workflows".
  - It claims to detect "over 100 zero-day attacks every week".
- **OWASP Agentic Skills Top 10** calls itself the first comprehensive security framework for AI agent skills. CLAIMED (snippet) — [OWASP AST10](https://owasp.org/www-project-agentic-skills-top-10/)
- **BitMind GAS (Bittensor SN34)**, the closest crypto-native comparator: a detection subnet. VERIFIED — [GitHub README](https://github.com/BitMind-AI/bitmind-subnet); [arXiv 2607.13234, 2026-07-14](https://arxiv.org/abs/2607.13234)
  - README: "GAS (Generative Adversarial Subnet) is a Bittensor subnet inspired by Generative Adversarial Networks"; tagline "Fake content is evolving fast"; "Detectors and generators compete in a dynamic loop".
  - The preprint frames the mission as: "Deepfake detectors that achieve near-perfect scores on academic benchmarks collapse on real-world content", because "static detectors are trained once against a moving generative frontier". SN34 is "an open adversarial competition that continually refreshes the training distribution".
  - It claims parity with the best commercial detector on Deepfake-Eval-2024 images (0.915 vs 0.90) and better video results (0.822 vs 0.79). The preprint is self-reported and not peer-reviewed.

**Evidence on what drove adoption (thin)**
- **Defaults.** PyPI attestations reportedly became produced by default for Trusted Publishing projects; at GA, "just over 5% of the top 360 projects" were publishing attestations. npm generates provenance automatically for trusted publishers (from July 2025). CLAIMED (snippets) — [Sigstore blog, PyPI GA](https://blog.sigstore.dev/pypi-attestations-ga/); [Sigstore blog, npm GA](https://blog.sigstore.dev/npm-provenance-ga/); [InfoQ 2025-08](https://www.infoq.com/news/2025/08/provenance)
- **Scale.** Scorecard's reach comes from scanning public data without maintainer opt-in: "over 1 million" projects. VERIFIED — [scorecard.dev](https://scorecard.dev/)

### Inferences
- **A mission line in this house style might read:** "A free, open, continuously refreshed measurement of how well skill scanners catch malicious agent skills, run for the public's benefit and beyond the control of any one vendor." It borrows Let's Encrypt's "run for the public's benefit / beyond the control of any one organization", MLCommons' "standardize measurement and enable informed decisions", AMTSO's "fair, open, transparent testing", and BitMind's "continually refreshes" against a moving frontier. This is a drafting suggestion, not a sourced fact.
- **The phrases that recur across the successful projects** are *free*, *automated/by default*, *transparent/public log*, *public good*, and *cross-industry, not one vendor*. "Decentralized", "token" and "network" appear in none of them, not even Sigstore's or Let's Encrypt's.
- **Expect the VirusTotal tension.** VirusTotal refused to publish rankings precisely to keep vendors contributing. A neutral benchmark that ranks named scanners may face what MITRE faced (Q5): vendors withdraw or game the test. One mitigation is to frame results as **per-threat-class coverage plus false-alarm rate** for registry and enterprise decision-making, not a single leaderboard score. Another is to follow AMTSO's "testing protocol" approach of publishing methodology before results.
- **Adoption drivers.** The only adoption evidence found is that defaults and zero-effort integration (Trusted Publishing, GitHub Action, scanning public data without opt-in) drove use. For a benchmark, the analogue would be: scanners evaluated without needing their cooperation, and results consumable as a per-skill or per-scanner API that registries can embed.

### Gaps
- I found no study showing causally which framing helped any of these projects get adopted. The adoption notes above are correlational and thin.
- Current Sigstore, Scorecard and Let's Encrypt adoption numbers were not retrieved from primary statistics pages.
- MLCommons' AILuminate wording was not read.

---

## Q5. The strongest objections, with published arguments on each side

### Takeaway
Each objection has real published support. Each also has a published counter that a benchmark (not a scanner) is well placed to use:
1. **"Scanners are free already"** is true. The counter is that the free scanners disagree with one another, and that nobody publishes their miss and false-alarm rates.
2. **"LLM review is good enough"** has support in-distribution: F1 of about 0.93–0.99 in papers. It collapses on held-out and adversarial samples. Trail of Bits and Simon Willison argue that probabilistic filters cannot be the security boundary.
3. **"Benchmarks get gamed"** is strongly supported:
   - Qihoo 360 (2015).
   - The Leaderboard Illusion (2025).
   - MITRE ATT&CK evaluations as a "PR stunt", with three major vendors withdrawing in 2025.
   - Hugging Face retiring its Open LLM Leaderboard (2025).
   - Bittensor's own weight-copying problem.

   The counters are fresh adversarial samples, protocol standards (AMTSO) and live competitions ("a continuously moving target", NIST CAISI).
4. **"Why crypto"**: the published bear case is subsidy dependence, put at 22–40:1 emissions to revenue for one subnet. Non-crypto competitions (Gray Swan with UK AISI and labs) show that prize-funded evaluation works without a token. The best pro-crypto evidence is payout scale (Immunefi, more than $100M) and BitMind's self-reported continuously refreshed detector.

### Cited Findings
**Objection 1: "Scanners are free already"**
- *For the objection:*
  - Free checkers and CLIs abound: Snyk agent-scan and Skill Inspector, Cisco skill-scanner, NVIDIA SkillSpector, ESET, Gen ATH, Koi Clawdex. Anthropic scans skills in Claude Enterprise at no extra cost. SIBLING [VERIFIED] — [Snyk blog](https://snyk.io/blog/snyk-vercel-securing-agent-skill-ecosystem); [Claude Help](https://support.claude.com/en/articles/15927065-get-started-with-skill-and-plugin-scanning)
  - Registries receive scanning from partners with no disclosed payment (Vercel: Gen, Socket, Snyk). VERIFIED — [Vercel changelog](https://vercel.com/changelog/automated-security-audits-now-available-for-skills-sh)
  - HN: "users should just be careful and vet skills themselves". SIBLING [VERIFIED] — [HN 46898615](https://news.ycombinator.com/item?id=46898615)
- *Against:*
  - ClawHub's scanners agree at κ 0.045–0.082, and 81.9% of flags come from a single scanner. SIBLING [VERIFIED] — [arXiv 2606.01494](https://huggingface.co/papers/2606.01494.md)
  - skills.sh's three auditors give contradictory verdicts on the same top-50 skills. SIBLING [VERIFIED] — [skills.sh/audits](https://www.skills.sh/audits)
  - Free does not mean measured. SkillCloak packing beat 8 scanners more than 90% of the time. Cisco's, "the strongest tested", fell from 99% detection to about 10%. SIBLING [VERIFIED via THN] — [The Hacker News, 2026-07-06](https://thehackernews.com/2026/07/new-skillcloak-technique-lets-malicious.html)

**Objection 2: "LLM review is good enough"**
- *For the objection:*
  - "Mind the Gap" (Ryan et al.) tested 13 LLMs on 4,070 PyPI packages (370 malicious). GPT-4.1 reaches "near-perfect performance" (F1 ≈ 0.99) on binary malicious/benign detection. VERIFIED — [arXiv 2602.16304, v1 2026-02-18](https://arxiv.org/abs/2602.16304v2)
  - Zahan et al. report GPT-4 at 99% precision and 97% F1 on npm. CLAIMED (snippet) — [arXiv 2403.12196](https://arxiv.org/html/2403.12196v2)
  - ClawHub itself issues verdicts with an LLM judge (ClawScan on GPT-5.5). SIBLING [VERIFIED] — [arXiv 2606.01494](https://huggingface.co/papers/2606.01494.md)
- *Against:*
  - The same "Mind the Gap" paper finds a "granularity gap": performance drops by about 41% when models must identify the specific malicious indicators. VERIFIED — [arXiv 2602.16304](https://arxiv.org/abs/2602.16304v2)
  - Held-out and real-malware drops. SIBLING [VERIFIED] — see detection_evasion.md, Q1
    - MaliciousSkillBench: macro-F1 0.93 → 0.665.
    - BIV: real-malware F1 0.68 vs 0.98 on synthetic.
    - SkillSieve's fast path: F1 0.671 under author-grouped splits.
  - Trail of Bits: "No amount of scanning or LLM analysis can reliably detect malicious content in agent skills". Cisco's scanner was bypassed with .pyc files plus an LLM-persuading explanation. "When the attacker can move second in a tight loop, prompt injections quickly become viable." VERIFIED — [Trail of Bits, 2026-06-03](https://blog.trailofbits.com/2026/06/03/the-sorry-state-of-skill-distribution/)
  - Simon Willison: "in security, 99% filtering is a failing grade"; "security based on probability does not work. It's no security at all." VERIFIED — [simonwillison.net, 2023-05-02](https://simonwillison.net/2023/May/2/prompt-injection-explained/)
  - HN: "an LLM can never conclusively determine whether a given skill is truly safe". SIBLING [VERIFIED] — [HN 46898615](https://news.ycombinator.com/item?id=46898615)

**Objection 3: "Benchmarks get gamed"**
- *For the objection:*
  - **Qihoo 360 (2015).** AV-Comparatives, AV-TEST and Virus Bulletin found that Qihoo 360 submitted test builds configured differently from what users got (a different engine configuration). The labs revoked its 2015 certifications and rankings; the joint statement was dated about 2015-04-30. Tencent was later also stripped of 2015 rankings for test-specific optimisations. CLAIMED (press) — [CSO Online](https://www.csoonline.com/article/2917446/chinese-anti-virus-vendor-caught-cheating-on-industry-tests.html); [The Register, 2015-05-01](https://www.theregister.co.uk/2015/05/01/cheater_test_labs_out_av_vendor_for_using_rivals_engine); [PCWorld](https://www.pcworld.com/article/427339/tencent-qihoo-antimalware-firms-are-accused-of-cheating-stripped-of-rankings-in-antivirus-tests.html)
  - **"The Leaderboard Illusion"** (Singh, Hooker et al.; April 2025; NeurIPS 2025). Undisclosed private testing let providers test variants and publish only the best. Meta tested 27 private variants before Llama 4. Top providers received about 19–20% of Arena data each. The result is "overfitting to Arena-specific dynamics rather than general model quality". CLAIMED (snippet of the arXiv abstract) — [arXiv 2504.20879](https://arxiv.org/abs/2504.20879)
  - **MITRE ATT&CK Evaluations 2025.** Microsoft (June) and Palo Alto and SentinelOne (September) withdrew, citing resources. Techzine reports, via Infosecurity Magazine, that "participation was primarily a PR stunt". Vendors marketed "perfect score"/100% claims although MITRE does not score. Vendors tuned products to MITRE's criteria in 2024. MITRE's CTO said MITRE had "gone too far" and "The balance was lost". CLAIMED (secondary, full page read) — [Techzine, 2025-12-12](https://www.techzine.eu/blogs/security/137280/why-did-so-many-security-vendors-abandon-mitres-stresstest); [SC World](https://www.scworld.com/brief/palo-alto-microsoft-sentinelone-skip-2025-mitre-attck-evaluations)
  - **Hugging Face's Open LLM Leaderboard** stopped taking submissions on 2025-03-13. Maintainers cited obsolescence, and earlier noted that benchmarks saturated within about a year. A 2026 study of 60 benchmarks found that nearly half show saturation. CLAIMED (snippets) — [HF post](https://huggingface.co/posts/burtenshaw/596060753193040); [arXiv 2602.16763](https://arxiv.org/html/2602.16763)
  - **Bittensor's own weight-copying problem.** Bittensor's documentation describes validators who copy public weights instead of evaluating; commit-reveal is the mitigation. CLAIMED (snippet of official docs) — [docs.learnbittensor.org](https://docs.learnbittensor.org/concepts/weight-copying-in-bittensor)
  - An opinion piece by a TAO holder calls Goodhart's law the system's core dynamic: weak scoring functions get farmed. CLAIMED — [HackerNoon](https://hackernoon.com/the-scoreboard-is-the-product-what-reading-bittensor-validator-code-taught-me)
- *Against / mitigations:*
  - AMTSO's Testing Protocol Standard exists precisely to make testing "fair, open, and trustworthy". VERIFIED — [AMTSO](https://www.amtso.org/about-amtso/)
  - NIST CAISI (2026-03-23) analysed more than 250,000 attacks from over 400 participants against 13 frontier models in a public red-teaming competition. "at least one successful attack was found against all of the target frontier models". "Red-teaming competitions are a valuable tool for improving and assessing the security of frontier models". "AI security evaluations are a continuously moving target". VERIFIED (quotes via fetch digest) — [NIST CAISI blog](https://www.nist.gov/blogs/caisi-research-blog/insights-ai-agent-security-large-scale-red-teaming-competition)
  - BitMind reports that continuously refreshed exports improved image AUC from 0.842 to 0.902 over time. Self-reported. VERIFIED (abstract) — [arXiv 2607.13234](https://arxiv.org/abs/2607.13234)

**Objection 4: "Why should a crypto network be involved in security?"**
- *For the objection (skeptical):*
  - **Pine Analytics, "The Bear Case for Bittensor"** (2026-03-23). VERIFIED — [Pine Analytics](https://pineanalytics.substack.com/p/the-bear-case-for-bittensor-tao)
    - Network external revenue is estimated at about $3–15M per year, against about $52M of annualised emissions to one subnet (Chutes): "a ratio of roughly 22-40:1".
    - "The pricing, however, does not reflect operational efficiency. It reflects subsidy."
    - "The blockchain records token movements, not API calls."
  - Later estimates are higher but still small next to emissions:
    - $28–35M annualised external revenue across 24 subnets (August–September 2026).
    - About $70M ARR (2026-11-04, SubConnect).

    CLAIMED (crypto press) — [Crypto Briefing](https://cryptobriefing.com/bittensor-subnets-annualized-revenue/); [Crypto Briefing](https://cryptobriefing.com/bittensor-revenue-run-rate-70m/)
  - **Prize-funded, non-crypto evaluation works.** The UK AISI × Gray Swan Agent Red-Teaming Challenge (2025-03-08 to 04-06) had a $171,800 prize pool sponsored by UK AISI, OpenAI, Anthropic and Google DeepMind, and paid 161 winners. CLAIMED (search summary of the Gray Swan post) — [Gray Swan](https://www.grayswan.ai/blog/uk-aisi-x-gray-swan-agent-red-teaming-challenge-results-snapshot). Its analysis was co-published with NIST CAISI. VERIFIED — [NIST CAISI](https://www.nist.gov/blogs/caisi-research-blog/insights-ai-agent-security-large-scale-red-teaming-competition)
  - **A crypto-native security contest platform is closing.** Code4rena announced its wind-down on 2026-05-13. CLAIMED — [The Block](https://www.theblock.co/post/401179)
  - Bittensor weight copying: see Objection 3.
- *Against the objection (supportive):*
  - Crypto has paid security researchers at scale: Immunefi reported $100.21M in cumulative payouts since December 2020, as of 2024-06-20, with more than 45,000 researchers. CLAIMED (secondary, full page read) — [The Block, 2024-06-20](https://www.theblock.co/amp/post/301025/web3-immunefi-ethical-hacker-payouts)
  - Bittensor SN34 (BitMind) presents an open, token-incentivised adversarial competition as the fix for static detectors going stale, and reports commercial-grade results. Self-reported preprint. VERIFIED — [arXiv 2607.13234](https://arxiv.org/abs/2607.13234)
  - Some compute subnets (Lium SN51, Chutes SN64) reportedly earn more from external customers than they receive in emissions. CLAIMED (search summary; unverified) — [Crypto Briefing](https://cryptobriefing.com/bittensor-subnets-annualized-revenue/)

### Inferences
- **"Free scanners" is best answered by agreeing with it.** The proposition is not another scanner; it is the measurement the free scanners lack. Without one, a registry running Gen, Socket and Snyk side by side cannot tell which Critical is real.
- **"LLM review is good enough" is best answered with the field's own numbers:** strong in-distribution, weak held-out and under adaptive attack. The benchmark's job is to keep the held-out, adaptive slice fresh, and that is exactly what a static paper benchmark cannot do. Messaging should avoid claiming the benchmark makes skills "safe". Trail of Bits and Willison would rightly attack that, and even OpenClaw says "A clean scan doesn't mean a skill is safe".
- **"Benchmarks get gamed" is the most dangerous objection** for a crypto-incentivised benchmark, because Bittensor has its own documented gaming history (weight copying) and the AV and LLM-leaderboard precedents are vivid. The credible answer is structural, with each element tied to a precedent:
  - unseen and fresh samples (against Qihoo 360's test-build trick);
  - no private retries (against the Arena's private variants);
  - per-class reporting instead of one "score" (against MITRE "100%" marketing);
  - a published protocol (AMTSO).
- **"Why crypto"** has no published answer specific to security benchmarks that I could find. The available honest framing:
  1. The token funds a continuous adversarial supply (fresh malicious samples and evasions) and a labelling workforce that a one-off prize pool funds only once.
  2. Payouts are public and permissionless (the Immunefi precedent).
  3. Results should be consumable without touching crypto.

  The bear case says subsidies dwarf revenue, so a buyer will reasonably ask what happens when emissions fall. A value chapter should name a non-token consumer, such as a registry or an enterprise procurement team, and avoid "decentralized" as the lead word, since none of the successful public-good security projects in Q4 uses it.

### Gaps
- I found no published argument specifically for or against a crypto network running a security benchmark or skill-scanner evaluation. The crypto evidence above is from adjacent domains: bug bounties, deepfake detection, and Bittensor economics generally.
- I did not read the Qihoo 2015 lab statement or the Leaderboard Illusion full text on primary pages; both are press or abstract snippets.
- I did not verify DARPA AIxCC or HackAPrompt as further non-crypto competition precedents.
- Bittensor revenue figures come from crypto media and analytics blogs with inconsistent methods. No audited figure exists.
