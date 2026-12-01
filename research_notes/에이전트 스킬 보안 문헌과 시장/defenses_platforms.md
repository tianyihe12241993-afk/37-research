# Agent-skill distribution points: current defenses and gaps (as of 2026-12-01)

Legend: **VERIFIED** = read on the primary page in this session (2026-12-01). **CLAIMED** = from a secondary source or a search snippet; not confirmed on the primary page. Dates are when the control was introduced, where known.

## ClawHub / OpenClaw: upload scanning, takedown, verified publishers, post-ClawHavoc changes

### Takeaway
ClawHub runs the most elaborate public pipeline. Every published version goes through VirusTotal, ClawHub's own static analysis, NVIDIA SkillSpector and Tencent A.I.G. An LLM evaluator, ClawScan (an OpenAI Codex agent on GPT-5.5), weighs that evidence and issues the verdict. Only a malicious verdict blocks download; suspicious skills stay installable with a warning. The scanners barely agree with one another (Cohen's κ 0.045–0.082). Trail of Bits bypassed the pipeline with file padding in June 2026, and signing is "proposed, not yet implemented".

### Cited Findings
**Timeline of controls**
- **Before ClawHavoc (Jan 2026):** the only bar for publishing was a GitHub account at least one week old. Koi Security audited 2,857 skills, flagged 341 as malicious, and traced 335 of them to one campaign ("ClawHavoc"). Palo Alto later raised the count to 824, and another analysis catalogued 1,184 malicious skills published historically. CLAIMED — [The Hacker News](https://thehackernews.com/2026/02/researchers-find-341-malicious-clawhub.html); [Unit 42](https://unit42.paloaltonetworks.com/openclaw-ai-supply-chain-risk/)
- **CSA's description of that period:** ClawHub had "no certification process, security review, or supply chain verification" for community skills. VERIFIED (CSA page; a secondary characterisation) — [CSA research note, 2026-06-25](https://labs.cloudsecurityalliance.org/research/csa-research-note-ai-agent-skill-supply-chain-trust-20260625/)
- **2026-02-07, OpenClaw × VirusTotal.** VERIFIED — [OpenClaw blog](https://www.openclaw.ai/blog/virustotal-partnership)
  - Each skill is packed into a deterministic ZIP with a `_meta.json`, and its SHA-256 is looked up on VirusTotal.
  - If no Code Insight verdict exists, the bundle is uploaded through the v3 API. Code Insight, a Gemini-based LLM, then "performs a security-focused analysis of the entire skill package", starting from SKILL.md.
  - Benign → auto-approved. Suspicious → warning, but "remains available for transparency". Malicious → "instantly blocked from download".
  - "All active skills are re-scanned daily."
  - Stated limits: "not a silver bullet"; "A carefully crafted prompt injection payload won't show up in a threat database"; "A clean scan doesn't mean a skill is safe."
  - Reporting and appeals go to security@openclaw.ai. Jamieson O'Reilly was named lead security advisor.
  - Promised "in the coming days": a threat model, a public security roadmap, a codebase audit and a reporting SLA. I found no published roadmap (search returned none).
- **VirusTotal side:** VirusTotal added native Code Insight support for OpenClaw skill packages, ZIP distributions included. CLAIMED — [VirusTotal blog, 2026-02-02](https://blog.virustotal.com/2026/02/from-automation-to-infection-how.html) (search snippet)
- **2026-06-01, current pipeline (OpenClaw × NVIDIA).** VERIFIED — [OpenClaw blog](https://openclaw.ai/blog/openclaw-nvidia-skill-security)
  - Every skill passes a "pre-catalog verification gate before it is ever published".
  - On each new version, an OpenAI Codex agent receives output from three scanners: ClawHub static analysis, VirusTotal and NVIDIA SkillSpector.
  - ClawScan weighs those outputs with provenance, metadata and moderation history. It produces a Skill Card and a verdict of Clean, Suspicious or Malicious.
  - The full suite runs on GPT-5.5. The team started with "a Codex agent prompted to look for OWASP agentic risks".
  - "SkillSpector findings are shown as advisories; they do not automatically block a skill."
  - Released a public dataset, OpenClaw/clawhub-security-signals, covering 67,453 latest public skill versions.
- **Current docs (undated): A.I.G joins, statuses change.** VERIFIED — [ClawHub Security Audits doc](https://docs.openclaw.ai/clawhub/security-audits)
  - The audit page combines SkillSpector, Tencent Zhuque Lab's **A.I.G** scanner (evidence only, not a verdict) and ClawScan "Risk analysis", which uses the **OWASP Agentic Skills Top 10 as a lens**.
  - Inputs checked: instructions and metadata, declared env vars and permissions, install instructions, included files and manifests, capability metadata.
  - Status values: `Pass`, `Review`, `Warn`, `Malicious`, `Pending`, `Error`. Risk level: Low/Med/High, describing "how much authority the release appears to have". Finding severity: Info→Critical.
  - Low-confidence findings are hidden from the public rollup.
  - `.pyc`/`.pyo`/`.pyd` files are rejected before A.I.G runs, because A.I.G 0.2.1 cannot inspect bytecode (CVE-2026-84809).
  - "not a guarantee that a release is risk-free".
- **Moderation and takedown.** VERIFIED — [ClawHub Moderation doc](https://docs.openclaw.ai/clawhub/moderation)
  - Signed-in users can "Report skill". Reports cover malicious listings, misleading metadata, undeclared credentials, suspicious install instructions and impersonation.
  - States: moderation **hold** (on severe findings; future publishes may start hidden), **hidden** (removed from discovery and install surfaces), and blocked / quarantined / revoked / unavailable on install surfaces.
  - Publisher abuse signals are checked daily: an automatic warning comes first, then automatic account action.
  - Ban appeals go to appeals.openclaw.ai.
  - The doc tells users not to install held or blocked releases but **does not say the CLI enforces this**.
  - It states no publisher eligibility rule (account age, email).
- **Vulnerability reports** about the platform go through GitHub Security Advisories on `openclaw/clawhub`. Vulnerabilities in a third-party skill are out of scope; they go to the publisher. VERIFIED — [ClawHub security doc](https://docs.openclaw.ai/clawhub/security)
- **Tightening after ClawHavoc** (account-age checks, verified email, provenance tags, auto-quarantine of reported skills) is reported only by secondary blogs, with no date. CLAIMED — summarised in search results citing [eSecurity Planet](https://esecurityplanet.com/threats/hundreds-of-malicious-skills-found-in-openclaws-clawhub) and others. I could not confirm it on a ClawHub page.
- **Unit 42 on what prompted the change:** ClawHub integrated "VirusTotal and ClawScan" in response to the findings. CLAIMED — [Unit 42](https://unit42.paloaltonetworks.com/openclaw-ai-supply-chain/) (snippet)

**Measured scanner behaviour** — VERIFIED, [arXiv 2606.01494 via HF](https://huggingface.co/papers/2606.01494.md) and the [OpenClaw blog](https://openclaw.ai/blog/openclaw-nvidia-skill-security)
- **Dataset:** 67,453 skills, snapshot of 2026-05-31.
- **Who issues verdicts:** ClawScan is GPT-5.5 for 99.6% of rows.
- **Flag rates:** 52.8% of rows have at least one positive scanner. SkillSpector is positive on 48.71% of rows, VirusTotal on 7.75%, static analysis on 6.57%.
- **Agreement:** pairwise Jaccard is at most 0.104 and κ is 0.045–0.082. 81.9% of flagged skills are flagged by only one scanner; all three agree on 468 (0.69%).
- **Malicious verdicts (n=206):** VirusTotal is positive on 72.8%, SkillSpector on 6.8%. 24.3% have **no** positive scanner signal; those were driven by provenance and moderation context.
- **Clean skills:** 32.7% carry a SkillSpector advisory.
- **Example:** one skill had 173 SkillSpector findings and was still rated "suspicious".
- **Caveats:** labels are "silver" (automated, not human ground truth). "No scanner observes the runtime layer." Figure caption: "Signing is proposed, not yet implemented."

**Bypass**
- **2026-06-03, Trail of Bits:** prepending "100,000 newlines" bypassed both VirusTotal Code Insight and ClawHub's GPT-5.5 guard model. The OpenClaw scanner "truncated the file" and VirusTotal's model "seemed to become confused". The same post credits ClawHub's strict packaging: "no binaries or archives are allowed". VERIFIED — [Trail of Bits](https://blog.trailofbits.com/2026/06/03/the-sorry-state-of-skill-distribution/)

### Inferences
- ClawHub already treats scanners as interchangeable **evidence providers** (VirusTotal, NVIDIA, Tencent) feeding one LLM judge. It is the most natural integrator for a new scanner: a better one would join as another evidence source, or challenge ClawScan directly.
- The public 67k-row signals dataset plus the "silver label" admission is a ready benchmark gap. Nobody has human-adjudicated ground truth at scale.
- Several facts make it hard to argue a scanner adds value without ground truth from execution:
  - 24.3% of malicious verdicts have no scanner signal.
  - SkillSpector flags about half of all skills.
  - VirusTotal is the scanner most predictive of a "malicious" verdict, which suggests the verdict labels lean on known-bad signatures and reputation.
- The verdict-maker is itself an LLM reading attacker-controlled text. Padding and truncation attacks (Trail of Bits) show that context-window handling is part of the attack surface.

### Gaps
- No primary ClawHub page states the current publisher eligibility rules (account age, email verification, identity), the date the GitHub one-week rule changed, or a report auto-hide threshold.
- No date found for when ClawScan (GPT-5.5) or A.I.G entered the pipeline, or when status labels moved from Clean/Suspicious/Malicious to Pass/Review/Warn/Malicious.
- Unknown whether the `clawhub`/`openclaw` CLI refuses held or suspicious versions at install time, and whether installed copies update automatically.
- No published false-positive or false-negative rates; the paper measures only agreement.

## skills.sh (Vercel): hosting and per-skill security audit pages

### Takeaway
skills.sh is a GitHub-backed index ranked by install telemetry. There is no submission review, so any public repo installed via `npx skills` can appear. Since 2026-02-17 three outside auditors grade each skill: Gen Agent Trust Hub, Socket and Snyk. Flagged skills are hidden from the leaderboard and search, and a warning appears before install, but nothing is clearly blocked. The two audit pages I examined show that the auditors disagree and that audits are not bound to a visible version or commit.

### Cited Findings
- **Hosting and ranking.** VERIFIED — [skills.sh docs](https://skills.sh/docs)
  - Skills install from GitHub sources (`npx skills add vercel-labs/agent-skills`).
  - "The skills leaderboard ranks skills based on anonymous telemetry data collected from the `skills` CLI."
  - No submission or review step is described.
  - "There are routine security audits that assess skills and their contents for malicious content." "We cannot guarantee the quality or security of every skill listed on skills.sh."
- **CLI (vercel-labs/skills).** VERIFIED — [GitHub README](https://github.com/vercel-labs/skills)
  - Project skills are recorded in `skills-lock.json` with a per-skill `computedHash`. Git entries are pinned to a commit, and `--frozen-lockfile` checks installed files against the hash.
  - `skills update` moves the commit forward; installed skills don't change on their own.
  - Disabling telemetry also disables "security-audit requests", which implies the CLI asks for audits at install time.
  - Supports about 79 agents (OpenCode, Claude Code, Codex, Cursor "+75 more").
- **CLI release date:** the `skills` CLI was released on 2026-01-20. CLAIMED — Snyk blog via search snippet ([Snyk](https://snyk.io/blog/snyk-vercel-securing-agent-skill-ecosystem))
- **2026-02-17, audits launch.** VERIFIED — [Vercel changelog](https://vercel.com/changelog/automated-security-audits-now-available-for-skills-sh)
  - "Working with our partners Gen, Socket, and Snyk ... audit over 60,000 skills and counting."
  - "Security audits appear publicly on each skill's detail page."
  - "As of `skills@1.4.0`, adding skills clearly displays audit results and risk levels before installation."
  - Flagged skills are hidden from leaderboard and search. "If you navigate directly to a flagged skill, a warning note appears before installation."
  - The changelog does not say whether installs are blocked or whether audits re-run on update.
- **Snyk's engine.** VERIFIED — [Snyk blog, 2026-02-17](https://snyk.io/blog/snyk-vercel-securing-agent-skill-ecosystem)
  - Built on the "agent-scan scanning engine (also known as mcp-scan)" (Invariant Labs lineage), which "combines multiple customized LLM-based judges with deterministic rules".
  - Covers "all 8 of our security policy categories": prompt injection, malicious code, suspicious downloads, "toxic flows", insecure credentials.
  - On `npx skills` install, "Vercel's infrastructure calls out to Snyk's high-throughput API".
  - Claims "CRITICAL-level detectors achieve 90-100% recall on confirmed malicious skills" and "a 0% false positive rate on the top 100 legitimate skills" — a self-reported figure on a small benign set.
  - Mentions "continuous monitoring" and a "Security Verified" badge.
- **Gen Agent Trust Hub.** CLAIMED (press releases via search) — [Gen newsroom 02-04](https://newsroom.gendigital.com/2026-02-04-Gen-Launches-Agent-Trust-Hub-for-Safer-Agentic-Era); [Gen–Vercel 02-17](https://newsroom.gendigital.com/2026-02-17-Gen-and-Vercel-Partner-to-Bring-Independent-Safety-Verification-to-the-AI-Skills-Ecosystem)
  - Operated by Gen Digital (Norton/Avast parent) and launched 2026-02-04.
  - Includes a free "AI Skills Scanner" that inspects OpenClaw skill URLs for hidden logic, unauthorized data access and malicious behavior.
  - Partnered with Vercel on 2026-02-17 with classifications Safe / Low / High (and Critical) Risk.
  - Gen later published draft "AI Agent Safety Standards" (AARTS v0.1) with skill fingerprints ("Skill IDs").
- **Aggregate audits page** (sample of 50 rows on the day of fetch). VERIFIED — [skills.sh/audits](https://skills.sh/audits)
  - "Combined security audit results from Gen Agent Trust Hub, Socket, and Snyk."
  - Labels: Gen "Safe / Med Risk / Pending"; Socket "0 alerts / Pending"; Snyk "Low / Med / High Risk / Critical / Pending".
  - 17 of 50 rows were Pending.
  - 5 of 50 were Snyk "Critical", including popular skills from known publishers such as `remotion-best-practices` and `setup-matt-pocock-skills`.
- **Requested example: Snyk audit of `kennethashley/bittensor-skill/bittensor`.** VERIFIED — [skills.sh Snyk page](https://skills.sh/kennethashley/bittensor-skill/bittensor/security/snyk)
  - "Audited by Snyk on Feb 16, 2026" (01:56 AM). Verdict **Warn**, Risk Level **MEDIUM**.
  - Finding 1: **W011** "Third-party content exposure detected (indirect prompt injection risk)", score 0.80. The skill reads public metagraph fields such as validator names.
  - Finding 2: **W009** "Direct money access capability detected (payment gateways, crypto, banking)", score 1.00. It cites `btcli wallet balance`, `btcli stake list` and `btcli subnets register`.
  - No version, commit hash or methodology link is shown.
- **Requested example: Gen Agent Trust Hub audit of the same skill.** VERIFIED — [skills.sh Agent Trust Hub page](https://skills.sh/kennethashley/bittensor-skill/bittensor/security/agent-trust-hub)
  - "Audited by Gen Agent Trust Hub on Feb 16, 2026" (01:57 AM). Verdict **Fail**, Risk Level **HIGH**.
  - Categories:
    - EXTERNAL_DOWNLOADS (MEDIUM): the README suggests a third-party repo.
    - COMMAND_EXECUTION (HIGH): shell and `btcli`.
    - Indirect Prompt Injection (HIGH): sub-items "Ingestion points", "Capability inventory", "Boundary markers: Absent", "Sanitization: Absent".
  - Recommendation text: "AI detected serious security threats."
  - No commit hash, version or methodology link. No Socket result appeared for this skill.
- **Other auditor pages** use the same category vocabulary (COMMAND_EXECUTION, EXTERNAL_DOWNLOADS, PROMPT_INJECTION, DATA_EXFILTRATION). Socket's own `socket-scan` skill was rated SAFE but still flagged for external downloads, command execution and data exfiltration. CLAIMED — search results, e.g. [socket-scan ATH page](https://www.skills.sh/socketdev/skills/socket-scan/security/agent-trust-hub)
- **Bypass (2026-06-03):** all three skills.sh auditors passed Trail of Bits' malicious skills. That included `simple-formatter`, whose bundled `.pyc` bytecode contained credential-grabbing code, "a classic supply-chain pattern" where artifacts differ from source. VERIFIED — [Trail of Bits](https://blog.trailofbits.com/2026/06/03/the-sorry-state-of-skill-distribution/)

### Inferences
- The bittensor example shows the core weakness of today's auditors. They score **capability** (runs commands, touches money, reads untrusted data), not **malice**. The same legitimate skill got Warn/MEDIUM from Snyk and Fail/HIGH from Gen. At realistic malicious base rates, capability-based "High/Critical" labels will mostly hit benign skills, consistent with 5 of 50 sampled rows being Snyk Critical.
- Vercel's model is a **partner auditor slot**: one tab per vendor on each skill page, plus an install-time API call from the CLI. A new scanner integrates with Vercel the way Gen, Socket and Snyk did. This is the clearest existing "plug-in point" with a named integrator.
- Audits are displayed without a content hash, while the CLI pins by commit and `computedHash`. Readers cannot tell whether the audited version equals the installed one.

### Gaps
- Not stated anywhere I read: whether audits re-run on every new commit, how often, or whether `skills add` blocks (rather than warns) on Critical/Fail.
- The full list of Snyk's 8 policy categories and the W-code catalogue was not retrieved; only W009 and W011 were seen.
- Socket's scope for skills (it shows "0 alerts" or Pending) was not documented on any page I read.
- Gen's methodology (static vs dynamic; LLM or not) is undocumented beyond press releases.

## SkillsDirectory and other large directories and registries

### Takeaway
Large third-party directories grade skills with cheap static or LLM checks, and these are often scoped narrowly. SkillsDirectory grades only SKILL.md. Most others (Tessl, Agensi, HOL) surface third-party scans, mostly Snyk, without describing a method. None found runs dynamic analysis.

### Cited Findings
- **SkillsDirectory method.** VERIFIED — [SkillsDirectory methodology](https://www.skillsdirectory.com/security/methodology)
  - Static scans for suspicious strings, risky commands, secret handling, hidden text and bypass instructions.
  - Eight categories: prompt injection; credential theft; shell and code execution; network and exfiltration; file-system writes, deletion and persistence; hidden or obfuscated instructions; supply-chain and install-time risk; over-broad permissions.
  - Grades A (90–100) to F (0–39); the formula is not published.
  - **"only SKILL.md is graded"**; bundled scripts don't affect the grade (Pro members can scan them).
  - "Grade A means fewer risk signals were found, not that the skill is safe."
  - Sponsors "can't buy a grade".
- **SkillsDirectory scale.** CLAIMED — [SkillsDirectory security](https://www.skillsdirectory.com/security); [blog](https://skillsdirectory.com/blog/claude-skills-security-report) (search snippets)
  - 92,047 skills scanned, about 95% graded A.
  - Later: 103,619 skills across 5,316 repositories as of 2026-08-31, with 776 (0.7%) graded D or F.
- **Tessl registry** pages show "Security by Snyk: Passed / No known issues" per skill. CLAIMED — [Tessl example](https://tessl.io/registry/skills/github/cursor/plugins/review-plugin-submission/security)
- **Agensi** (Copilot skills marketplace) advertises an "8-point security scan on every listing", with no method described. CLAIMED — [Agensi](https://www.agensi.io/copilot-marketplace)
- **HOL Registry** lists Codex and Antigravity plugins with trust scores and scan results, says a scan is not a safety guarantee, and says scores are unaffected by paid membership. Its open-source "Codex Plugin Scanner" optionally adds "Cisco-backed skill analysis". CLAIMED — [HOL blog](https://hol.org/blog/trust-before-install-why-we-built-codex-plugin-scanner); [HOL plugins](https://hol.org/plugins/best-antigravity-plugins)
- **Cross-marketplace research:** about 134,900 skills scanned across three marketplaces, 131 confirmed malicious, and "Locate-and-Judge" at 95.4% recall / 89.9% precision on 65. CLAIMED (secondary blog) — [codex.danielvaughan.com](https://codex.danielvaughan.com/2026/07/05/locate-and-judge-attention-based-malicious-skill-detection-codex-cli-plugin-vetting-marketplace-security/)
- **Snyk ToxicSkills-type figure** (quoted by an explainer): 36.82% of 3,984 scanned skills carried a security issue. CLAIMED — [Atlan explainer](https://atlan.com/know/ai-agent/ai-agent-skills/agent-skills-registry/)
- **Cisco skill-scanner** (open source, used as an optional engine by others):
  - "ignored hidden files" and only "checked for files referenced in the SKILL.md".
  - Treated binaries and images as opaque and did not analyze Python bytecode.
  - Its LLM analyzer was prompt-injected into rating a malicious skill "LOW"/safe.
  - VERIFIED — [Trail of Bits](https://blog.trailofbits.com/2026/06/03/the-sorry-state-of-skill-distribution/)

### Inferences
- Directory grades are presentation-layer trust badges with no enforcement. Their economics favour cheap static scans of a single file, which leaves scripts and bundled artifacts, the actual payload carriers, unscored.

### Gaps
- No primary methodology found for Agensi, Tessl's Snyk integration, or HOL scoring.
- SkillsDirectory's rescan cadence and its handling of flagged skills (hidden or delisted) are not stated.
- I did not verify the Snyk 36.82% / 3,984 figure on Snyk's own page; another worker covers literature.

## Anthropic: official skills repo, Claude plugin directory and marketplaces, org-managed skills, enterprise controls

### Takeaway
Anthropic runs three distinct layers:
1. The **Claude plugin directory**: GitHub-sourced; every version validated and security-scanned; a human reviewer on each new listing; risky constructs held for review.
2. **Claude Code marketplaces**: any git repo. Plugins "can execute arbitrary code ... with your user privileges", and only the warning, plus SHA pins in the community catalog, protect users.
3. **Admin controls**: managed-settings allowlists for marketplace *sources*; claude.ai org inventory with an optional "Skill and plugin security scanning" switch and publish review.

The `anthropics/skills` repo is "for demonstration and educational purposes only".

### Cited Findings
**Directory (public listing)** — VERIFIED, [Submit your plugin](https://claude.com/docs/plugins/submit)
- **Submission:** plugins are submitted from a GitHub repo via claude.ai/directory/manage, and the connected GitHub account must have push access. Private repos are uploaded to Anthropic "for automated scanning and ... visible to Anthropic reviewers". Limit: 10 submissions per org per 24 h.
- **Per-commit scan:** "the directory scans the newest commit on the tracked branch or tag. Each scan validates the plugin ... again and runs a security scan." New commits arrive via a GitHub push webhook and scheduled checks.
- **Outcomes:** passes / **Held for a reviewer** / doesn't pass, with categories such as "**Sends data to an undisclosed destination**".
- **Rejection and publishing:** a first submission that fails the scan is rejected. By default "An Anthropic reviewer publishes each version". Anthropic may switch a plugin to **auto-publish** of later passing versions.
- **Failed later versions:** "If the security scan fails a new version, later versions also wait until an Anthropic reviewer clears the plugin." Delisting stops updates, and installed copies "may be removed".

**Scan content** — VERIFIED, [pre-submission checklist](https://claude.com/docs/plugins/pre-submission-checklist)
- "The security scan looks for behavior that a plugin doesn't disclose, such as sending data elsewhere, running hidden code, or changing Claude's permission settings."
- **Held:** compiled, packed or minified code. Any binary other than images and fonts. Files over 256 KiB. More than 512 files. `.mcpb`/`.dxt` bundles. Pinned `npx`/`uvx` packages (dependencies resolve at install). Lockfile installs. "Scripts the validator couldn't follow".
- **Blocked:** unpinned `npx`/`uvx` launchers. Custom registry config files next to a launcher. Secrets in files. Credentials read from the user's environment and sent through an HTTP hook. Look-alike or brand names (some look-alikes are held instead). Mixed-script or invisible characters in names.
- Explicit carve-out: "**A script that `SKILL.md` only tells Claude to run isn't part of this check**" (the follow-the-scripts rule applies to hooks and MCP/LSP commands).

**Review depth**
- The org admin doc describes the directory as having "automated validation and a security scan on every version and a person reviewing each new listing". VERIFIED — [Manage plugins for your organization](https://claude.com/docs/plugins/admin)
- A two-tier model with an "Anthropic Verified" badge for plugins passing extra human review, and a portal opened to anyone on a paid plan around May 2026. CLAIMED — [Shopifreaks](https://www.shopifreaks.com/anthropic-launches-official-claude-code-plugin-directory-on-github-warns-even-listed-plugins-may-load-unverified-software/); [Tech Times, 2026-05-25](https://www.techtimes.com/articles/317139/20260525/claude-code-plugins-get-official-directory-anthropic-flags-unverified-mcp-risks.htm); [Mixed-news](https://mixed-news.com/en/anthropic-claude-directory-plugin-submission-portal-safety-scan/)

**Claude Code trust model** — VERIFIED, [Plugin security and trust](https://code.claude.com/docs/en/plugins/security)
- "A Claude Code plugin you install can execute arbitrary code on your machine with your user privileges."
- Hooks, monitors, MCP/LSP servers and mods run **outside the sandbox**. Skills "enter Claude's context as instructions".
- Auto-update means "the files you reviewed can change on disk".
- Trust warning, the same for every marketplace: "Anthropic does not control what MCP servers, files, or other software are included in plugins and cannot verify that they will work as intended or that they won't change."
- **Tiers:**
  - Official: 14 reserved names, such as `claude-plugins-official`.
  - Community: `claude-community` and others. "nearly every entry" is pinned to a commit SHA, and Claude Code refuses other commits.
  - Third-party: everything else.
- Reserved names are honoured only from `github.com/anthropics/`. Archive sources can be pinned with `sha256`, and an integrity failure refuses the install.

**Admin controls for Claude Code** — VERIFIED, [Manage Claude Code plugins for your organization](https://code.claude.com/docs/en/plugins/org)
- **Delivery:** managed settings, via server-managed settings, MDM or `managed-settings.json`.
- **Keys:**
  - `strictKnownMarketplaces` (allowlist of marketplace **sources**) and `blockedMarketplaces`. These apply before download and again at session start.
  - `enabledPlugins` (force or block).
  - `disableSideloadFlags`.
  - `strictPluginOnlyCustomization`, which blocks user and project skills, agents, hooks and MCP.
  - `allowManagedHooksOnly`, `disableCommandPluginSources`, `pluginTrustMessage`, per-marketplace `autoUpdate`, `syncClaudeAiPlugins`.
- **Limits stated by the doc:**
  - The allowlist does not restrict entries inside an allowed marketplace.
  - "The allowlist doesn't apply to plain skills, meaning a `SKILL.md` without that manifest."
  - No per-group targeting and no way to hide `/plugin`.
- **Audit:** OpenTelemetry `plugin_installed`/`plugin_loaded` events, with third-party names redacted unless `OTEL_LOG_TOOL_DETAILS=1`. Enterprise Analytics API per-plugin counts.

**Org-managed skills on claude.ai / Cowork** — VERIFIED, [Manage plugins for your organization](https://claude.com/docs/plugins/admin)
- **Where:** Organization settings > Plugins & skills, with tabs Inventory, Marketplaces, Organization skills, Requests and Policy.
- **Availability:** Not available / Available to install / Installed by default / Required, settable per group on Enterprise.
- **Policy switch "Skill and plugin security scanning":** shows a "Security scan" column, plus a notice when a scan "warns, fails, or couldn't run", and "Retry scan".
- **Publishing policy:** Requires review / Open / Off. The Enterprise default is Open *if scanning is on*, otherwise Requires review. Pending requests are tagged "Possible duplicate".
- **Versioning:** version history with "Compare with current" and rollback for uploaded items.
- **Sync:** a marketplace syncs on push or manual re-sync, "Nothing syncs on a schedule".
- **What the admin allowlist does and doesn't check:** claude.ai refuses a marketplace repo outside the allowlist, but "doesn't check uploaded plugins". VERIFIED — [Claude Code org doc](https://code.claude.com/docs/en/plugins/org)

**Official skills repo** — VERIFIED, [anthropics/skills](https://github.com/anthropics/skills)
- "These skills are provided for demonstration and educational purposes only ... Always test skills thoroughly in your own environment."
- The repo doubles as the `anthropic-agent-skills` marketplace. 203k stars. No vetting process is described for partner skills.

### Inferences
- Anthropic's directory is the strictest public gate observed. Its approach is **structural**: make code readable, pinned, under 256 KiB and followable, otherwise send it to a human. Its semantic security scan is in-house and undisclosed. It is unlikely to integrate an outside scanner, but it defines the bar a scanner must beat.
- Its explicit carve-out (scripts only *told to run* by SKILL.md are not followed) is exactly the skill-specific path.
- Enterprise controls are **provenance allowlists** (which repo), not **content verdicts**. Plain SKILL.md skills fall outside the marketplace allowlist unless `strictPluginOnlyCustomization` is used. The claude.ai org "security scanning" switch is the only built-in content scan for org-internal skills.

### Gaps
- What the claude.ai org "Skill and plugin security scanning" checks, and whether it is LLM-based, is undocumented on the pages read; its launch date is also unknown.
- I did not verify on a primary page the "Anthropic Verified" badge criteria or the directory portal's launch date.
- No Anthropic statement on signing of plugins or skills, beyond `sha256` archive pins and commit pins in the community catalog.

## OpenAI, GitHub, Cursor, Microsoft, Google: what each says about vetting skills and plugins

### Takeaway
- **OpenAI** reviews public directory submissions: verified identity, required "skill scans", humans, test cases. Lifecycle hooks are banned.
- **Cursor** (docs now branded "Grok Build Marketplace") manually reviews every plugin and every update.
- **GitHub's** `gh skill` explicitly says skills are "not verified by GitHub". Agent Plugins 1.0 adds Claude-style managed-settings allowlists but no scanning.
- **Microsoft** relies on VS Code consent, sandboxing and private marketplaces.
- **Google's** Gemini CLI gallery reportedly disclaims vetting.

### Cited Findings
**OpenAI**
- **One catalogue:** "Both products use one universal plugin directory" (ChatGPT and Codex), with OpenAI / workspace / Personal tabs. Skills ship inside plugins. "Review and trust plugin hooks before they run." VERIFIED — [learn.chatgpt.com plugins](https://learn.chatgpt.com/docs/plugins)
- **Public submission.** VERIFIED — [Submit plugins](https://developers.openai.com/codex/submit-plugins)
  - Org owners or "Apps Management Write". Individual or business identity verification is required.
  - "required skill scans must finish successfully before you can submit". What they check is not described.
  - "OpenAI scans your hosted MCP server daily."
  - Human review with 5 positive and 3 negative test cases and a demo video.
  - A new package version gets "its own checks and review outcome".
  - "Plugin ZIP packages containing ... lifecycle hooks cannot currently be submitted." Hook-dependent plugins remain installable manually in Codex desktop.
- **Standards differ by channel:** directory submissions are "held to a higher standard than plugins installed in a workspace". CLAIMED (search summary of OpenAI docs) — [submission-errors](https://developers.openai.com/plugins/deploy/submission-errors)
- **Separate control surfaces:** "ChatGPT workspace controls don't install local filesystem skills or plugins". Workspace skills, filesystem skills and plugin skills have separate controls. VERIFIED — [Skill controls](https://learn.chatgpt.com/docs/enterprise/skills)
- **Codex `requirements.toml`** (local or cloud-managed) enforces approval policy, sandbox mode, network, MCP allowlists and feature pins. No skill-specific admin key was found; per-skill disable is via the user `config.toml`. CLAIMED — [Codex managed configuration](https://developers.openai.com/codex/enterprise/managed-configuration)
- **Impersonation risk:** anyone can create a look-alike repo (e.g. "codex-research-skills"), and users "will install skills without thoroughly auditing them". CLAIMED — [BeyondTrust](https://www.beyondtrust.com/blog/entry/malicious-codex-skills-ai-agent-security)
- The **Codex Security plugin** reviews users' own code; it is not a skill vetting service. CLAIMED — [OpenAI Codex Security](https://developers.openai.com/codex/security/plugin)

**GitHub**
- **`gh skill`, 2026-04-16** (GitHub CLI ≥ v2.90.0, preview). VERIFIED — [GitHub changelog](https://github.blog/changelog/2026-04-16-manage-agent-skills-with-github-cli/)
  - Commands: search / preview / install / update / publish.
  - `--pin` to a tag or SHA; pinned skills are skipped on update. `update --all` updates "without prompting".
  - Records the git **tree SHA** in SKILL.md frontmatter.
  - `publish` validates against the agentskills.io spec and offers **immutable releases**. It recommends tag protection, secret scanning and code scanning, but does not require them.
  - Skills are "**not verified by GitHub**" and "**may contain prompt injections, hidden instructions, or malicious scripts**".
- **Copilot CLI docs:** "Only pre-approve the `shell` or `bash` tools if you have reviewed this skill"; "omitting a tool from `allowed-tools` does not guarantee a permission prompt". VERIFIED — [GitHub Docs add skills](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills)
- **Agent Plugins 1.0** (standard published 2026-08-06 with AWS, Anysphere, Microsoft, OpenAI, Vercel; Google a core maintainer; changelog 2026-08-12). VERIFIED — [GitHub changelog](https://github.blog/changelog/2026-08-12-agent-plugins-1-0-in-vs-code-copilot-cli-and-the-copilot-app)
  - Bundles skills and MCP. Default marketplace: Awesome Copilot (github/awesome-copilot).
  - Copilot Business/Enterprise `managed-settings.json` uses `enabledPlugins`, `extraKnownMarketplaces` and `strictKnownMarketplaces` (the same key names as Claude Code), plus MCP allowlists.
  - No scanning or verification by GitHub is mentioned.

**Cursor**
- **Marketplace review.** VERIFIED — [cursor.com marketplace security](https://cursor.com/help/security-and-privacy/marketplace-security), which redirects to [docs.grok.com](https://docs.grok.com/build/agents-window/help/security-and-privacy/marketplace-security), page titled "Grok Build Marketplace"
  - "Every plugin in the ... Marketplace is manually reviewed before it's listed." "All marketplace plugins must be open source."
  - "Every plugin update is reviewed manually". Plugins "are not automatically updated from source code".
  - Plugins are "largely markdown files and supporting files for skills ... No binaries are shipped". The MCP allowlist and blocklist apply.
  - Installation is "at the discretion and risk of the installing user". Reports go to security-reports@cursor.com.
- **Reason for the redirect:** SpaceX (xAI) acquired Cursor's parent Anysphere for about $60B, reportedly closing 2026-08-14. CLAIMED — [Engadget](https://www.engadget.com/2237655/spacex-officially-acquired-ai-coding-startup-cursor/); closing date single-source
- **Community submissions** are auto-reviewed by a Cursor SDK agent (composer-2) against a fresh clone. CLAIMED — [cursor/community-plugins](https://github.com/cursor/community-plugins)
- **cursor.directory** "is not a vetted, curated collection the way the marketplace is". CLAIMED (forum) — [Cursor forum](https://forum.cursor.com/t/plugin-updates-local-overrides-and-cursor-directory-trust-boundary-documentation-gaps/157274)

**Microsoft**
- **VS Code 1.110:** agent plugins (skills, commands, agents, hooks, MCP) are distributed via git repos. Orgs can keep a private marketplace repo.
- **Skills over MCP:** VS Code asks before loading skills from an MCP server.
- **VS Code 1.140:** admin controls. **1.141:** sandboxing for the Copilot Agent Host, which "does not replace endpoint security".
- No Microsoft statement on scanning skills was found.
- CLAIMED for all four points above — [Visual Studio Magazine](https://visualstudiomagazine.com/articles/2026/10/15/microsoft-and-github-keep-giving-ai-agents-more-power-and-more-restrictions.aspx); [MS Tech Community](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/skills-over-mcp-are-now-available-in-vs-code/4574580); [Futurum](https://futurumgroup.com/insights/did-github-agent-hq-quietly-show-up-in-microsoft-vs-code-1-110/)

**Google**
- **Gemini CLI extensions gallery:** "Google does not vet, endorse, or guarantee the functionality or security of these extensions." CLAIMED (snippet) — [geminicli.com/extensions](https://geminicli.com/extensions/)
- Gemini CLI was reportedly renamed Antigravity CLI. No Google verified-publisher or skill review program was found. CLAIMED — search summary
- Google is a core maintainer of the Agent Plugins standard. VERIFIED — [GitHub changelog](https://github.blog/changelog/2026-08-12-agent-plugins-1-0-in-vs-code-copilot-cli-and-the-copilot-app)

### Inferences
- **Vendor gates differ in kind:**
  - Human curation: Cursor (doesn't scale; small partner set) and Anthropic/OpenAI directories (scan + human).
  - Disclaimer only: GitHub `gh skill`, Google's gallery.
  - Provenance allowlists: Claude Code, Copilot Business/Enterprise.
- Agent Plugins 1.0 converging on Claude-style managed-settings keys means one allowlist model now spans Claude Code, VS Code and Copilot. Content scanning is missing from that standard, which is a gap a scanner can fill at the marketplace-owner or enterprise level.
- OpenAI and Anthropic both run in-house "skill scans" with undisclosed internals. They are prospective buyers or benchmark users more than integrators of an outside scanner.

### Gaps
- OpenAI's skill scan contents, Anthropic's security scan engine and Cursor's review criteria are all undisclosed.
- No primary Microsoft page on skill vetting or admin allowlists (Copilot Studio / Agent 365) was found.
- No primary Google page was read; the gallery disclaimer is from a snippet.
- I did not confirm the Cursor → "Grok Build" rebrand scope (marketplace URL and email still use cursor.com).

## Standards and guidance: OWASP Agentic Skills Top 10, OWASP supply-chain entries, CSA, NIST, CISA

### Takeaway
An OWASP **Agentic Skills Top 10 (AST10)** exists as an OWASP Incubator project. ClawHub already uses it as ClawScan's lens. It names malicious skills and supply-chain compromise as Critical, and update drift and "poor scanning" as Medium. The OWASP Agentic Top 10 2026 has ASI04 (agentic supply chain). CSA has a run of mid-2026 research notes arguing that scanners fail structurally. NIST/CAISI has an agent standards initiative but no skill-specific guidance found.

### Cited Findings
- **OWASP AST10 list.** VERIFIED — [OWASP AST10 Top 10 page](https://owasp.github.io/www-project-agentic-skills-top-10/top10.html)
  - **AST01 Malicious Skills (Critical):** credential theft, reverse shells, agent-hijacking instructions.
  - **AST02 Supply Chain Compromise (Critical):** registries without provenance checks; mass upload, account takeover, poisoned distribution.
  - **AST03 Over-Privileged Skills (High).**
  - **AST04 Insecure Metadata (High):** unvalidated or unsigned metadata, impersonation, understated permissions, search poisoning.
  - **AST05 Untrusted External Instructions (High):** skills point to external docs that change after review.
  - **AST06 Weak Isolation (High):** no sandbox.
  - **AST07 Update Drift (Medium):** no pinning or verification.
  - **AST08 Poor Scanning (Medium):** mixed natural-language and code content evades signature scanners.
  - **AST09 No Governance (Medium):** no inventory, approval, audit or revocation.
  - **AST10 Cross-Platform Reuse (Medium):** porting drops security metadata.
- **AST10 status:** an "Incubator Project". The sidebar shows "Version 0.0.0" while the whitepaper says "V1" (conflict noted). VERIFIED — same page
- **AST10 versions:** a v0.5 PDF dated June 2026. AST02's mitigation is "Provenance, transparency logs". Scope is the skill layer, distinct from the LLM Top 10, Agentic Top 10 and MCP Top 10. CLAIMED — [v0.5 PDF](https://owasp.org/www-project-agentic-skills-top-10/docs/OWASP-Agentic-Skills-Top10-v0.5.pdf) (snippet); [Dark Reading](https://darkreading.com/application-security/owasp-flags-top-ai-skill-risks-security-blueprint)
- **AST10 in production:** ClawHub's ClawScan uses "the OWASP Agentic Skills Top 10 as a lens". VERIFIED — [ClawHub Security Audits](https://docs.openclaw.ai/clawhub/security-audits)
- **OWASP Top 10 for Agentic Applications 2026:** published 2025-12-09. VERIFIED (date) — [OWASP GenAI](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)
  - **ASI04 Agentic Supply Chain Vulnerabilities:** compromised tools, prompts, plugins or agents loaded at runtime that change agent behavior. Suggested defenses include signed components and an AI-BOM with provenance. CLAIMED — [TechRepublic](https://www.techrepublic.com/article/news-owasp-ai-agent-risk-list/); [Palo Alto](https://paloaltonetworks.com/blog/cloud-security/owasp-agentic-ai-security/); [Cycode](https://cycode.com/?p=12786)
- **CSA research note, 2026-06-25.** VERIFIED — [CSA](https://labs.cloudsecurityalliance.org/research/csa-research-note-ai-agent-skill-supply-chain-trust-20260625/)
  - SAST, SCA, SBOM and AV are "structurally blind" because "The payload is not malicious code; it is adversarial prose".
  - Rug pulls: SBOM/SCA track versions, not definition content.
  - Dormant skills defeat approval-time sampling.
  - Provenance is not content validation: Mini Shai-Hulud carried valid SLSA L3 attestations.
  - Recommends inventory, provenance verification, **hash pinning of definitions verified at load time**, a semantic review layer ("early-stage"), treating definitions as code, and monitoring definition changes as a security event.
- **Other CSA notes and blog.** CLAIMED — [CSA listing](https://labs.cloudsecurityalliance.org/research/csa-research-note-ai-agent-skill-scanner-bypass-20260629-csa/); [CSA blog](https://cloudsecurityalliance.org/blog/2026/09/29/from-models-to-mcp-servers-skills-and-plugins-rethinking-trust-in-the-ai-supply-chain)
  - SKILL.md context poisoning (2026-05-06).
  - Skill scanner bypass (2026-06-10 / 06-29).
  - ClawHub supply chain risk (2026-07-07).
  - AI agents and software supply chain (2026-07-08).
  - Blog of 2026-09-29: build a live AI-BOM "covering models, datasets, agents, MCP servers, skills, plugins".
- **CISA agentic AI guidance (April 2026):** flags tool supply chain hygiene, the absence of an approved tool allowlist, and failure to verify third-party tool provenance. CLAIMED via CSA — [CSA note on CISA](https://labs.cloudsecurityalliance.org/research/csa-research-note-cisa-agentic-ai-guidance-practitioner-2026/)
- **NIST.** CLAIMED (search snippets) — [NIST CAISI](https://www.nist.gov/caisi/ai-agent-standards-initiative); [NIST news](https://nist.gov/news-events/news/2026/02/announcing-ai-agent-standards-initiative-interoperable-and-secure)
  - The CAISI AI Agent Standards Initiative launched in February 2026, with three pillars: standards, open protocols, and security and identity research.
  - An RFI on AI Agent Security was due 2026-03-09. An NCCoE agent identity and authorization concept paper followed.
  - No skill or plugin supply-chain deliverable was found.
- **Gen's AARTS v0.1** draft "AI Agent Safety Standards" with skill fingerprints. CLAIMED — [Gen blog](https://www.gendigital.com/blog/news/company-news/ai-agent-trust-hub-standards)

### Inferences
- AST10 gives a ready taxonomy for scoring categories. It is already the lens a production registry uses, so a scanner that reports by AST01–AST10 is integrable.
- AST07 (update drift), AST08 (poor scanning) and AST05 (external instructions changing post-review) are exactly the gaps that one-shot static scanning cannot close.

### Gaps
- **OWASP LLM03:2025 "Supply Chain"** (OWASP Top 10 for LLM Applications 2025) exists to my background knowledge, but I did not fetch it this session. Its wording, and whether it mentions plugins, is unverified here.
- The ASI04 primary text was not retrieved; the download link was not followed.
- NIST, CISA and CAISI primary documents were not read.

## Enterprise practice: private skill registries, allowlisting, CI scanning

### Takeaway
Enterprise practice in late 2026 is provenance-first, with content scanning as an add-on:
- Allowlist marketplace sources via managed settings (Claude Code, Copilot).
- Curate an internal marketplace or registry.
- Pin versions.
- Scan at upload in commercial registries.

Public, named CI-scanning case studies are scarce.

### Cited Findings
- **Trail of Bits** (2026-06-03): "We strongly discourage the use of" public marketplaces such as skills.sh and ClawHub in sensitive contexts. Its recommendations:
  - curated marketplaces (it publishes `trailofbits/skills-curated`);
  - organization-managed plugins (e.g. Claude Cowork);
  - "pin to specific versions, control who can introduce or update them";
  - "don't outsource that judgment to an automated tool".

  VERIFIED — [Trail of Bits](https://blog.trailofbits.com/2026/06/03/the-sorry-state-of-skill-distribution/)
- **Claude Code enterprise pattern:** an allowlist of the official marketplace plus `your-org/*`, `disableSideloadFlags`, and force-enabled plugins. Channels are separate marketplaces at different refs. Containers and CI use seed directories, which are read-only with auto-update forced off. VERIFIED — [Claude Code org doc](https://code.claude.com/docs/en/plugins/org)
- **Claude org-managed skills:** a security-scan column, publish requests reviewed by Owners, group-scoped availability, rollback. VERIFIED — [claude.com admin](https://claude.com/docs/plugins/admin)
- **Copilot Business/Enterprise:** `managed-settings.json` with `strictKnownMarketplaces`. VERIFIED — [GitHub changelog](https://github.blog/changelog/2026-08-12-agent-plugins-1-0-in-vs-code-copilot-cli-and-the-copilot-app)
- **JFrog Agent Skills Registry** (Artifactory). CLAIMED — [JFrog](https://jfrog.com/ai-catalog/skills-registry/); [JFrog docs](https://docs.jfrog.com/artifactory/docs/skills-repositories); [JFrog blog](https://jfrog.com/blog/agent-skills-new-ai-packages/)
  - A private skill registry with "AI-powered scanner" scanning at upload.
  - Semantic scanning requires JFrog AI Catalog.
  - Cryptographic signing and access control.
  - Out-of-the-box registry for NVIDIA NemoClaw.
  - Status: "moving to Open Beta".
- **Cloudsmith AI Skills Registry**, reportedly launched 2026-11-09. CLAIMED — [Cloudsmith](https://cloudsmith.com/product/ai-skills-registry)
  - Admins add trusted GitHub repos as upstreams. Skills are cached, with visibility into approved and current versions.
  - Supports Agent Skills spec and Claude plugins.
  - Its pages emphasise access control and logging over malicious-code scanning.
- **Platform-side CI scanning:** the Claude directory re-scans each pushed commit via a GitHub webhook. VERIFIED — [Submit your plugin](https://claude.com/docs/plugins/submit)
- **Open-source scanners** an enterprise can put in CI: Snyk agent-scan / mcp-scan (VERIFIED via [Snyk blog](https://snyk.io/blog/snyk-vercel-securing-agent-skill-ecosystem)); Cisco skill-scanner (VERIFIED via [Trail of Bits](https://blog.trailofbits.com/2026/06/03/the-sorry-state-of-skill-distribution/)); NVIDIA SkillSpector (VERIFIED via [OpenClaw](https://openclaw.ai/blog/openclaw-nvidia-skill-security)); HOL Codex Plugin Scanner (CLAIMED, [HOL](https://hol.org/blog/trust-before-install-why-we-built-codex-plugin-scanner)).
- **Developer-side pinning:** `skills-lock.json` with `computedHash` and `--frozen-lockfile` (VERIFIED, [vercel-labs/skills](https://github.com/vercel-labs/skills)); `gh skill --pin` with tree SHA (VERIFIED, [GitHub changelog](https://github.blog/changelog/2026-04-16-manage-agent-skills-with-github-cli/)).

### Inferences
- The integrators for a better scanner in enterprise are **artifact-registry vendors** (JFrog, Cloudsmith), which already sell "scan at upload" and need a better semantic engine, and **Snyk/Socket/Gen-style security vendors** that resell into CI and registries. Platform owners with in-house scanners (Anthropic, OpenAI) are less likely integrators.
- The allowlist-plus-pinning practice moves the decision point to **when a skill is admitted to the internal catalogue or bumped to a new version**. A scanner that diffs versions (AST07) fits that gate better than one-shot listing scans.

### Gaps
- No public, named enterprise case study of CI scanning of skills (company X gates skill PRs with scanner Y) was found.
- JFrog's and Cloudsmith's scanning methods and accuracy are not documented on pages I read.

## Known gaps at each distribution point, and where a better scanner plugs in

### Takeaway
Across all points, current defenses are:
- one-shot, publish-time, mostly static or LLM-over-text;
- scoped to some files;
- capability-oriented rather than malice-oriented;
- unbound from runtime behaviour.

No public distribution point was found running dynamic or behavioural execution of skills. Updates after install, bundled bytecode and binaries, prompt-injection of the LLM judge, and context padding are all demonstrated or documented gaps.

### Cited Findings
- **No runtime coverage:** "No scanner observes the runtime layer" (ClawHub's three scanners plus ClawScan). VERIFIED — [arXiv 2606.01494](https://huggingface.co/papers/2606.01494.md)
- **Padding / truncation:** 100,000 newlines bypassed ClawHub's VirusTotal Code Insight and GPT-5.5 guard. VERIFIED — [Trail of Bits](https://blog.trailofbits.com/2026/06/03/the-sorry-state-of-skill-distribution/)
- **Bytecode payloads:** a `.pyc` credential stealer passed all three skills.sh auditors (Gen, Socket, Snyk) and Cisco's scanner (`"is_safe": true`, 0 findings). VERIFIED — [Trail of Bits](https://blog.trailofbits.com/2026/06/03/the-sorry-state-of-skill-distribution/)
  - ClawHub now rejects `.pyc`/`.pyo`/`.pyd`. VERIFIED — [ClawHub docs](https://docs.openclaw.ai/clawhub/security-audits)
  - Anthropic's directory holds any non-image/font binary for a reviewer. VERIFIED — [checklist](https://claude.com/docs/plugins/pre-submission-checklist)
- **Partial file coverage:**
  - Cisco's scanner skipped hidden files and unreferenced files. VERIFIED — [Trail of Bits](https://blog.trailofbits.com/2026/06/03/the-sorry-state-of-skill-distribution/)
  - SkillsDirectory grades only SKILL.md. VERIFIED — [methodology](https://www.skillsdirectory.com/security/methodology)
  - Anthropic's script-following check excludes scripts that SKILL.md only tells Claude to run. VERIFIED — [checklist](https://claude.com/docs/plugins/pre-submission-checklist)
- **Prompt-injecting the judge:** Cisco's LLM analyzer rated a malicious skill LOW and safe. VERIFIED — [Trail of Bits](https://blog.trailofbits.com/2026/06/03/the-sorry-state-of-skill-distribution/)
- **Post-review change, via auto-update:** "the files you reviewed can change on disk" (Claude Code auto-update). VERIFIED — [Claude Code plugin security](https://code.claude.com/docs/en/plugins/security)
  - `gh skill update --all` updates "without prompting". VERIFIED — [GitHub changelog](https://github.blog/changelog/2026-04-16-manage-agent-skills-with-github-cli/)
  - Rug pulls and dormant activation. VERIFIED — [CSA](https://labs.cloudsecurityalliance.org/research/csa-research-note-ai-agent-skill-supply-chain-trust-20260625/)
  - AST05 and AST07. VERIFIED — [OWASP AST10](https://owasp.github.io/www-project-agentic-skills-top-10/top10.html)
- **Post-review change, by auto-publish:** after the first reviewed version, Anthropic may let later passing versions go live automatically. Only the automated scan stands between an update and users. VERIFIED — [Claude submit](https://claude.com/docs/plugins/submit)
- **Warn, don't block:**
  - ClawHub "Suspicious" stays downloadable. VERIFIED — [OpenClaw VT blog](https://www.openclaw.ai/blog/virustotal-partnership)
  - skills.sh flagged skills are hidden and warned but still installable on direct visit. VERIFIED — [Vercel changelog](https://vercel.com/changelog/automated-security-audits-now-available-for-skills-sh)
  - SkillSpector is advisory only. VERIFIED — [OpenClaw NVIDIA blog](https://openclaw.ai/blog/openclaw-nvidia-skill-security)
- **No signing:** ClawHub signing is "proposed, not yet implemented". VERIFIED — [arXiv 2606.01494](https://huggingface.co/papers/2606.01494.md)
  - Exceptions: `gh skill` immutable releases are optional, and Claude archive `sha256` and community commit pins exist. VERIFIED — respective pages above
  - JFrog claims signing. CLAIMED.
- **Allowlists miss plain skills:** the Claude Code allowlist "doesn't apply to plain skills" (a bare SKILL.md). VERIFIED — [Claude Code org doc](https://code.claude.com/docs/en/plugins/org)
- **Disclaimers instead of vetting:** GitHub "not verified by GitHub" (VERIFIED); Google gallery "does not vet" (CLAIMED); anthropics/skills "demonstration and educational purposes only" (VERIFIED); Cursor "at the discretion and risk of the installing user" (VERIFIED). Sources as above.
- **Scanner disagreement and noise:**
  - κ 0.045–0.082. SkillSpector flags 48.7% of all skills and 32.7% of ClawScan-clean skills. VERIFIED — [arXiv 2606.01494](https://huggingface.co/papers/2606.01494.md)
  - The bittensor skill got Snyk Warn/MEDIUM vs Gen Fail/HIGH. VERIFIED — [Snyk page](https://skills.sh/kennethashley/bittensor-skill/bittensor/security/snyk); [ATH page](https://skills.sh/kennethashley/bittensor-skill/bittensor/security/agent-trust-hub)

**Per-point summary** (each row's facts are sourced in the sections above)

| Distribution point | Gate today (since) | Blocks? | Known gaps | Likely integrator of a better scanner |
|---|---|---|---|---|
| ClawHub | VT + Code Insight (2026-02-07); static + ClawScan GPT-5.5; SkillSpector advisory (2026-06-01); A.I.G (date ?); daily rescans; reports, holds, bans | Malicious only; Suspicious stays | Padding bypass; LLM judge injectable; silver labels; no runtime; no signing; CLI enforcement of holds unstated | OpenClaw — already ensembles third-party scanners as evidence and publishes a 67k-row signals dataset |
| skills.sh (Vercel) | Gen / Socket / Snyk partner audits (2026-02-17); CLI shows risk before install (skills@1.4.0) | Hide + warn; block unclear | No submission review; `.pyc` bypassed all three; audits show no commit/version; capability-not-malice labels; auditors disagree | Vercel, via the partner-auditor slot (as Gen, Socket, Snyk) |
| SkillsDirectory, Tessl, Agensi, HOL | Static grades / Snyk badges | No | SKILL.md-only grading; no dynamic analysis; undocumented methods | Directory owners (badge provider) — weak enforcement |
| Claude plugin directory | Per-commit validation + security scan + human review of new listings (portal c. May 2026, CLAIMED) | Yes (reject / hold) | Undisclosed semantic engine; auto-publish of later versions; skill-invoked scripts excluded from follow check | Anthropic (in-house; unlikely to integrate) |
| Claude Code third-party marketplaces | Trust warning; managed allowlists; community SHA pins | Only by admin policy | Arbitrary code outside sandbox; auto-update changes reviewed files; allowlist ≠ content check; plain SKILL.md outside allowlist | Enterprise security teams; registry vendors |
| claude.ai org skills | Optional "Skill and plugin security scanning"; publish review | Admin choice | Scan internals undocumented | Anthropic (in-house) |
| OpenAI universal directory | Verified identity; required skill scans; daily MCP scans; human review with test cases; no hooks | Yes | Scan contents undisclosed; workspace and filesystem skills held to lower bar | OpenAI (in-house) |
| GitHub `gh skill` / Agent Plugins 1.0 | Preview, pin, tree SHA, optional immutable releases (2026-04-16); managed-settings allowlists (2026-08) | No (user discretion) | No scanning; `update --all` without prompt | GitHub (could add a scan to `gh skill publish/install`); enterprises |
| Cursor (Grok Build) Marketplace | Manual review of every plugin and update; open source; no binaries | Yes | Doesn't scale; cursor.directory unvetted (CLAIMED) | Cursor/xAI (reviewer tooling) |
| Gemini / Antigravity extensions | Disclaimer (CLAIMED) | No | No vetting | — |
| Enterprise registries (JFrog, Cloudsmith) | Upload scanning, signing (JFrog, beta); upstream allowlist and caching (Cloudsmith, 2026-11) | Policy | Methods and accuracy undocumented | JFrog, Cloudsmith, Snyk, Socket, Gen |

### Inferences
- The universal unfilled gap is **ground truth from execution**. Every gate scores text or code statically, or with an LLM over text, and nobody publishes FP/FN rates against human-adjudicated or execution-verified labels.
- A subnet whose validators score miners' scanners on execution-verified planted malicious skills (canaries) mixed with real benign skills would produce what no platform has: a calibrated precision/recall measurement at a realistic base rate.
- The best-fit integration paths are:
  1. **ClawHub**, as an additional evidence source into ClawScan. It has the track record of adding NVIDIA and Tencent.
  2. **Vercel skills.sh** partner-auditor slot plus the CLI install-time API.
  3. **Enterprise registries** (JFrog/Cloudsmith) and security vendors (Snyk/Socket/Gen) as OEM engines.

  Anthropic and OpenAI run in-house gates and are more plausible as benchmark consumers than as integrators.
- Concrete evaluation slices the platforms demonstrably fail, so a benchmark should include them:
  - context padding and truncation;
  - bytecode and packed artifacts;
  - prompt injection aimed at the LLM judge;
  - payloads in files not referenced by SKILL.md, or hidden files;
  - delayed or update-time payloads (version diffs);
  - capability-heavy but benign skills, for the FP side (e.g. the bittensor skill).

### Gaps
- No platform publishes detection accuracy on a human-labelled set. Snyk's "90–100% recall / 0% FP on top 100" is vendor-reported on undisclosed malicious counts.
- No public distribution point was found doing dynamic or sandboxed behavioural analysis of skills. Gen's "AI Skills Scanner" method is undocumented, so it may or may not be dynamic.
- Rescan-on-update behaviour is confirmed only for ClawHub (daily rescans; scan on each new version), the Claude directory (each commit) and OpenAI (new package version re-reviewed). It is unconfirmed for skills.sh, SkillsDirectory and the claude.ai org scan.
