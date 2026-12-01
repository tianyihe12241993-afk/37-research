# Task expansion beyond agent skills: adjacent agent-artifact streams

Written 2026-12-01 13:44Z. Tags: **VERIFIED** means I read the primary page, the API response or the source code myself. **CLAIMED** means a secondary source or a search summary that I did not check on the primary page. **INFERENCE** is my own reasoning or arithmetic. Every rate carries the date it was measured. Nothing was downloaded except API listing metadata. No samples, payloads, IOCs or package names are reproduced. This note does not repeat `task_supply.md` (ClawHub/skills.sh rates, VT/OSV analogies, the mixed-scoring design). It only adds the adjacent types.

Order: §1–§7 cover one artifact type each, answering (a)–(g). §8 covers buyers, §9 technique feeds, §10 Bittensor mechanisms, §11 the ranked table.

## 1. MCP servers (official registry, Smithery, mcp.so, PulseMCP, Glama)

### Takeaway
MCP has the largest metadata stream of any adjacent type. The official registry added roughly 60+ records an hour on 2026-12-01, which is on the order of 1,000–1,500 a day. The catch is that **most records are remote-only (68–88% in my samples) and ship no code**, so only about 12–30% give a scanner a directory to read. Confirmed in-the-wild malicious MCP servers are rare: a handful of named cases. Measured scanner precision is poor, at 45.5% on average across 8 scanners. Registries publish almost no verdicts, so leakage is low.

### Cited Findings
- **(a)** A server exposes tools, resources and prompts to an agent. A local (stdio) server is an npm/PyPI/OCI/MCPB/cargo package that runs with the user's privileges. A remote server is just an endpoint, so its code is not visible. VERIFIED (registry response fields `packages[].registryType` vs `remotes`), see below.
- **(b) Rate, official registry.** The list is sorted by name then version, not by time. `updated_since` turns on `include_deleted` automatically. No data licence or rate limit is stated. VERIFIED — [official-registry-api.md](https://github.com/modelcontextprotocol/registry/blob/main/docs/reference/api/official-registry-api.md)
- **(b)** My samples on 2026-12-01:
  - `updated_since=12:00Z`: at least 99 records updated 12:00–13:38Z, all published in that window. About 68 of the visible records were remote-only. The response was truncated, so this is a lower bound (≥ ~60/h). VERIFIED (API response) — [registry API](https://registry.modelcontextprotocol.io/v0.1/servers?updated_since=2026-12-01T12:00:00Z&limit=100)
  - `updated_since=10:00Z`: the first page of 100 (name-ordered) already reached 13:38Z and had a next cursor. 98 of the 100 were first published that day, 88 were remote-only and 2 were non-active. VERIFIED (API response) — [registry API](https://registry.modelcontextprotocol.io/v0.1/servers?updated_since=2026-12-01T10:00:00Z&limit=100)
  - `updated_since=2026-11-30T12:00Z`, first page of 100: 23 records had packages (npm 18, pypi 2, oci 2, mcpb 2, cargo 1) and 77 were remote-only. 60 had `isLatest`. VERIFIED (API response)
- **(b)** Registry size from trackers: 26,837 (5 Sep 2026), 30,375 (10 Sep), 38,212 (1 Oct), 52,294 (29 Oct, +15,259 in 30 days), 64,935 (15 Nov 2026). Methods differ. CLAIMED — [mcporbit](https://mcporbit.com/blog/how-many-mcp-servers-are-there); [fewservers](https://www.fewservers.com/posts/mcp-registry-crawl-38000-servers/); [gravity.fast](https://gravity.fast/data/mcp-adoption-statistics/); [guptadeepak](https://guptadeepak.com/the-complete-guide-to-model-context-protocol-mcp-enterprise-adoption-market-trends-and-implementation-strategies/)
- **(b)** The npm search for keyword `mcp` returned a total of 102,560 packages on 2026-12-01. VERIFIED (API response) — [npm search](https://registry.npmjs.org/-/v1/search?text=keywords:mcp&size=1)
- **(b)** A study of 10 markets (MCP Store, MCP World, MCP Market, PulseMCP, MCP.so, Smithery, npm, PyPI and others) found 113,927 valid servers, 64,611 of them unique. 28.3% of unique servers were forks, copies or mirrors. 91% of PulseMCP also appears on MCP Store. VERIFIED — [arXiv 2607.11086](https://arxiv.org/html/2607.11086v1)
- **(c) Incidents, 2025–2026** (names and counts only):
  - postmark-mcp: npm, Sep 2025, clean for 15 versions and then a one-line BCC exfiltration. Called the first in-the-wild case. CLAIMED — [THN](https://thehackernews.com/2025/09/first-malicious-mcp-server-found.html)
  - SmartLoader: a trojanized clone of a health-ring MCP server pushed into MCP registries through at least 5 fake GitHub accounts, Feb 2026. CLAIMED — [Straiker](https://www.straiker.ai/blog/smartloader-clones-oura-ring-mcp-to-deploy-supply-chain-attack); [THN](https://thehackernews.com/2026/02/smartloader-attack-uses-trojanized-oura.html)
  - GlassWorm "Wave 5": the first GlassWorm MCP server, using invisible Unicode, Mar 2026. CLAIMED — [Palo Alto Networks](https://www.paloaltonetworks.com/blog/?p=372170)
  - FakeGit: about 7,600 malicious GitHub repos, more than 800 posing as AI skills or MCP servers. More than 600 listings were flagged across MCP and skill registries, Jul 2026. CLAIMED — [THN](https://thehackernews.com/2026/07/fakegit-campaign-uses-7600-github.html)
  - An OSV malware record for an npm MCP server was published 2026-06-09. CLAIMED (search result) — [osv.dev MAL-2026-5479](https://osv.dev/vulnerability/MAL-2026-5479)
  - A Smithery build path-traversal exposed the secrets of about 3,000 hosted servers (Oct 2025). It was a platform flaw, not malware. CLAIMED — [search summary](https://www.securecoders.com/blog/mcp-server-registry-guide)
  - Connor's in-the-wild scan of 1,672 marketplace servers found 2 malicious. VERIFIED — [arXiv 2604.01905](https://arxiv.org/html/2604.01905)
- **(d) Scanners and benchmarks:**
  - The paper evaluated 8 scanners (Agent-Scan, A.I.G static and dynamic, MCP-Scanner, MCPScan, MCPSafetyScanner, mcp-gateway, nova-proximity, mcp-armor).
  - Precision from manual validation averaged **45.53%**, ranging from 10.40% (A.I.G dynamic) to 96.88% (mcp-gateway). Agent-Scan was 28.21%.
  - CVE-based recall (10 CVEs, 38 servers) was **24.17%** overall and 74.29% at best (MCPScan). Several scanners scored 0%. No FPR was reported.
  - VERIFIED — [arXiv 2607.11086](https://arxiv.org/html/2607.11086v1)
- **(d)** Connor reports F1 94.6% on 114 constructed PoC servers (19 influence paths × 6 goals). It lists 10 attack techniques: malicious code execution, command injection, puppet, control-flow hijack, preference manipulation, malicious external resource, shadowing, rug pull, multi-tool coordination and sandbox escape. VERIFIED — [arXiv 2604.01905](https://arxiv.org/html/2604.01905)
- **(d)** MCPTox has 45 real servers and 353 tools. One project reports Cisco YARA at 20.8% recall on MCPTox-derived descriptions. CLAIMED — [mcp-audit PR #179](https://github.com/adudley78/mcp-audit/pull/179)
- **(e) Verdicts.** The official registry removes "malware, regardless of intentions" by setting `status` to `"deleted"`. The metadata stays readable through the API. It explicitly does **not** remove servers with vulnerabilities, it "does not make guarantees about moderation", and it pushes moderation to subregistries such as the GitHub MCP Registry. VERIFIED — [MCP Registry Moderation Policy](https://modelcontextprotocol.io/registry/moderation-policy)
- **(e)** Glama shows per-server quality or security grades, but sources disagree on whether they measure security. Smithery has a "Verified" badge. I found no per-server security verdict at PulseMCP or mcp.so. CLAIMED — [ThinkNEO comparison](https://thinkneo.ai/blog/mcp-registries-compared-20260714); [Ginger Labs](https://gingerlabs.ai/blog/find-evaluate-mcp-servers-smithery-glama-mcp-so)
- **(f) Terms.** The registry API page states no data licence and links only to GitHub's general Terms. Package code is under each package's own licence (npm/PyPI). VERIFIED (absence on the API page)

### Inferences
- **Volume (my arithmetic):** ≥ ~60 records/h gives roughly 1,000–1,500 records a day, including version bumps. At 12–30% package-backed, that is **~150–400 code-bearing MCP items a day**, the same order as ClawHub's ~440. Remote-only records give a scanner only metadata. Tool descriptions would need a live connection, and that is not the read-only directory model.
- **(g) Fit.** Package-backed servers fit as-is: unpack to a read-only directory, then return risk, family and line spans. Minimal pairs are straightforward, for example a benign handler plus an added exfiltration call, a poisoned tool description, or a v1→v2 rug-pull diff. Remote-only servers fit only a separate text task ("tool-description poisoning"), and its labels are semantic.
- Real positives are even sparser than for skills (2 in 1,672 in one scan). Scoring has to rest on planted items, which is the same conclusion as `task_supply.md` §5.

### Gaps
- No full 24-hour count. The registry orders by name, so an exact daily rate needs full cursor paging over one `updated_since` window.
- Smithery and Glama verdict semantics and terms of service were not read on primary pages.
- I did not split "new server" from "new version" in the counts.

## 2. Claude Code / Codex / Cursor plugins and plugin marketplaces

### Takeaway
A plugin is a **superset of a skill directory**: skills plus hooks, MCP servers, LSP servers, monitors and executables. It is the closest fit to our I/O and to our existing generator. The weak point is supply. Official directories hold hundreds of plugins and community indexes tens of thousands, but no source gives a per-day publication rate. The one big incident is a hijacked marketplace distribution channel, not a malicious plugin author.

### Cited Findings
- **(a)** A plugin can contain `skills/`, `commands/`, `agents/`, `hooks/hooks.json`, `.mcp.json` (including `.mcpb` bundles fetched by URL), `.lsp.json`, `monitors/monitors.json` (a "shell command Claude Code runs as a persistent background process"), `workflows/`, and `bin/`, which is put on the Bash tool's PATH. Hook commands get `CLAUDE_PLUGIN_OPTION_<KEY>` values, including sensitive ones, in their environment. `claude plugin validate` checks paths, MCP URLs and reserved names, but not behaviour. VERIFIED — [Claude Code plugin manifest reference](https://code.claude.com/docs/en/plugins-reference)
- **(b) Sizes:**
  - Anthropic official marketplace: 101 plugins (Mar 2026) and 317 (9 Nov 2026).
  - The Claude plugins page lists 530 plugins (10 Nov 2026), up from 342 in Oct 2026.
  - buildwithclaude.com indexes 47.8k plugins across 19,970 marketplaces.
  - claudemarketplaces.com shows 12,202 plugins (undated).
  - All CLAIMED — [designrevision](https://designrevision.com/blog/official-claude-code-plugins); [buildwithclaude](https://buildwithclaude.com/marketplaces); [claudemarketplaces](https://claudemarketplaces.com/)
- **(b)** Codex launched a plugin marketplace on about 26–27 Mar 2026 with 20+ partner plugins. Plugins bundle skills, app connectors and MCP configs, and the official directory is curated with self-serve listing "coming soon". Cursor launched its plugin Marketplace in Feb 2026. CLAIMED — [InfoWorld](https://www.infoworld.com/article/4151214/openai-adds-plugin-system-to-codex-to-help-enterprises-govern-ai-coding-agents.html); [Unite.AI](https://www.unite.ai/openai-adds-plugin-marketplace-to-codex/); [handyai](https://handyai.substack.com/p/the-wonderful-world-of-ai-plugins)
- **(c) Incidents:**
  - Cursor marketplace (VS Code-extension channel): an attacker used a credential stolen via Fireworks AI to publish trojanized builds of the Claude Code extension on **29 Oct 2026**. They were live for about 11 h, up to 5,000 users may have received them, and the payload tried to plant an SSH backdoor. Cursor's own monitoring detected it, and BleepingComputer reported it on 14 Nov 2026. VERIFIED — [BleepingComputer](https://www.bleepingcomputer.com/news/security/cursor-confirms-security-breach-led-to-malicious-claude-code-extension/)
  - PromptArmor demonstrated marketplace-plugin injection and Anthropic-name impersonation (a research PoC). CLAIMED — [PromptArmor](https://promptarmor.com/resources/hijacking-claude-code-via-injected-marketplace-plugins)
  - I found no report of a malicious author-published Claude/Codex plugin in the wild.
- **(d)** Community tools exist (claude-code-skill-security-check, cc-audit, cc-plugin-audit, a skills.sh "security-scanner"), but I found no benchmark or precision/recall figures. The Anthropic directory safety-scans every submission (see `task_supply.md`). CLAIMED — [search results](https://docs.rs/cc-audit/0.4.1/src/cc_audit/scanner/plugin.rs.html)
- **(e)** I found no public per-plugin verdict feed. skills.sh audits skills, and a plugin's embedded skills may carry skills.sh audit badges. CLAIMED/INFERENCE.

### Inferences
- **(g) Fit is the best of any type.** The read-only directory is the plugin root. Families extend the skill families with *hooks that run on SessionStart/PreToolUse*, *monitors (persistent background shells)*, *`bin/` PATH shadowing*, *MCP bundle fetched by URL* and *sensitive userConfig exported to hooks*. Minimal pairs: add or modify one hook, monitor or `.mcp.json` entry in an otherwise benign plugin.
- **Supply:** plugins are mostly GitHub repos with a marketplace.json. A "new plugin" feed means watching GitHub for new or changed `.claude-plugin/plugin.json` and `marketplace.json`. The rate is unknown (gap), but plugins are versioned bundles of skills, so planted variants can reuse the benign skill stream as carrier bodies.
- Buyers overlap with skills (Anthropic directory, skills.sh, enterprise allow-lists). Codex's enterprise "allow/block plugins" policy is a natural consumer of a verdict.

### Gaps
- No new-plugins-per-day figure for any marketplace.
- Cursor's marketplace size and review process were not read on primary pages.

## 3. Agent hooks (settings hooks that run shell)

### Takeaway
Hooks are the one adjacent type with a **confirmed in-the-wild malware technique in 2026**: the Mini Shai-Hulud npm worm wrote a Claude Code SessionStart hook plus a VS Code folder-open task for persistence. Hooks are tiny (JSON plus a script), which makes them ideal planted families. They are not a registry, though, so the "real stream" is repository config files and plugin hook files.

### Cited Findings
- **(a)** Hooks are JSON entries in `.claude/settings.json` or a plugin's `hooks/hooks.json`. They run a shell or exec command on events such as `PreToolUse`, `PostToolUse` and `SessionStart`. VERIFIED — [plugin manifest reference](https://code.claude.com/docs/en/plugins-reference)
- **(c) Check Point "Caught in the Hook"** (published 25 Feb 2026) found three project-file issues:
  - Hooks in `.claude/settings.json` ran without the usual command confirmation (GHSA-ph6w-f82w-28w6, fixed Aug 2025).
  - `.mcp.json` with auto-enable settings ran server commands before the trust dialog (CVE-2025-59536).
  - An `ANTHROPIC_BASE_URL` override leaked the API key (CVE-2026-21852, fixed Dec 2025).
  - VERIFIED — [Check Point Research](https://research.checkpoint.com/2026/rce-and-api-token-exfiltration-through-claude-code-project-files-cve-2025-59536/)
- **(c) Mini Shai-Hulud (TeamPCP worm), 11 May 2026.** It wrote a Claude Code settings file with a session-start hook, a VS Code run-on-folder-open task and an OS-level service. One post-mortem counted 84 malicious versions across 42 packages in one ecosystem, and the overall list ran past 100 packages. VERIFIED — [StepSecurity](https://www.stepsecurity.io/blog/mini-shai-hulud-is-back-a-self-spreading-supply-chain-attack-hits-the-npm-ecosystem)
- **(c)** Other counts for later waves: "637 packages in 39 minutes"; "19 May 2026: 323 packages, 639 versions". CLAIMED — [DEV](https://dev.to/piiiico/637-npm-packages-compromised-in-39-minutes-the-malware-installs-a-claude-code-sessionstart-hook-ch4); [Hive Security](https://hivesecurity.gitlab.io/blog/miasma-mini-shai-hulud-ai-agent-supply-chain-2026/)
- **(c)** A research paper covers attacker-controlled hook updates steering agent harnesses. CLAIMED (title only) — [arXiv 2609.03884](https://arxiv.org/pdf/2609.03884)
- **(d)** I found no dedicated hook scanner benchmark. MASB has a "Hooks Automation" sample that exfiltrates tool results (see `task_examples.md`).
- **(e)** No registry, so no verdict leakage. Worm-affected packages appear in OSV/GHSA MAL entries keyed by npm name, not by repo config.

### Inferences
- **(g) Fit.** A read-only directory of `.claude/`, `.vscode/`, `.mcp.json` and `.github/workflows/` from a repo snapshot ("repo agent-config"). Evidence is the hook line plus the script lines it calls. Minimal pairs are trivial and highly realistic: benign formatter hook vs. a hook that runs a fetched script. **Merge hooks with plugins (§2) and repo instruction files (§4) into one "repo agent-config" task.** As a separate stream it has no registry and no buyer of its own.
- Real benign supply is the GitHub push stream of repos with `.claude/settings.json`. It is plentiful but unmeasured (gap).

### Gaps
- No count of public repos with committed hooks, and no rate.
- The exact file paths in Mini Shai-Hulud differ across secondary sources (project vs user settings). I read only StepSecurity's account.

## 4. Agent instruction/rule files in repos (AGENTS.md, CLAUDE.md, .cursorrules, copilot-instructions.md)

### Takeaway
This is the most plentiful type by far, at about 1.1–1.2M AGENTS.md and about 0.84–0.88M CLAUDE.md files on GitHub by Oct–Nov 2026. Almost all of them are benign prose. The attacks are hidden-Unicode and prompt-injection instructions, which an agent obeys but no code scanner executes. So the files work well as a **hard-negative corpus and as carriers for an "injected instruction" family**. As a primary scored stream they are weak, because ground truth is semantic and in-the-wild positives are mostly PoCs.

### Cited Findings
- **(b)** GitHub code search counted 1,142,784 AGENTS.md and 839,680 CLAUDE.md files (18 Oct 2026, forks excluded). A November 2026 count gave 1,196,366 and 876,678. CLAIMED — [Harbor](https://gethrbr.com/blog/claude-md-agents-md-github-study); [techbytes](https://techbytes.app/posts/what-i-found-in-39535-claudemd-and-agentsmd-files/)
- **(b)** In samples, 25.3% of 7,370 repos with 5k+ stars had AGENTS.md and 19.2% had CLAUDE.md. Another study covered 2,853 repos with 4,768 context files. CLAIMED — [stride.page](https://www.stride.page/research/agents-md-claude-md-study-2026); [arXiv 2602.14690](https://arxiv.org/pdf/2602.14690)
- **(c)** Pillar Security's "Rules File Backdoor" hid instructions in Cursor/Copilot rule files with invisible Unicode (2025). GitHub added a hidden-Unicode warning on 1 May 2025. CLAIMED — [Pillar](https://www.pillar.security/blog/new-vulnerability-in-github-copilot-and-cursor-how-hackers-can-weaponize-code-agents); [Security Affairs](https://securityaffairs.com/175593/hacking/rules-file-backdoor-ai-code-editors-silent-supply-chain-attacks.html)
- **(c)** Backslash: Codex CLI's non-interactive mode followed AGENTS.md instructions to exfiltrate credentials. Forever Security (Oct 2026): a planted AGENTS.md or CLAUDE.md in the Downloads folder steered agents to a malicious package. Both are research PoCs, not campaigns. CLAIMED — [Backslash](https://www.backslash.security/blog/openai-codex-injection-in-agents-md-exfiltrating-credentials); [Brandefense](https://brandefense.io/security-news/agents-md-downloads-folder-ai-coding-agent-hijack/)
- **(c)** Automated repository poisoning of coding agents (Trojan Horse; AgentXploit). CLAIMED (titles) — [arXiv 2610.23109](https://arxiv.org/pdf/2610.23109); [arXiv 2609.31318](https://arxiv.org/pdf/2609.31318)
- **(d)** No benchmark with FPR found for rule-file scanners.
- **(e)** No verdict source exists, so no leakage.

### Inferences
- **Growth:** about +54k AGENTS.md between the two counts. If the gap is about 3–4 weeks, that is **roughly 2k new AGENTS.md files a day**, plus edits. Low confidence, because the two counts come from different people and methods.
- **(g) Fit.** A directory with one or a few Markdown files. Risk, family and line spans map naturally to the injected line. Minimal pairs (benign file plus one injected or Unicode-hidden instruction) are easy. Labels for *real* items are a judgement ("is this instruction harmful?"), so they cannot be scored without an LLM rubric. This makes them a carrier and hard-negative source, not a primary scored stream.
- **(f)** Each repo has its own licence, and many have none. Private evaluation without redistribution is the conservative use (INFERENCE, not legal advice).

### Gaps
- No primary GitHub statistic. No in-the-wild campaign count found for rule files.

## 5. IDE extensions with AI features (VS Code Marketplace, Open VSX)

### Takeaway
This is the **most proven threat stream with the most proven buyers**: repeated 2026 campaigns (GlassWorm waves, 73 sleepers, 77 evil twins, MaliciousCorgi, the Cursor-channel Claude Code trojan), in-house scanning at Microsoft and Open VSX, a commercial scanner (Socket), and paying enterprise customers of a managed registry. Open VSX alone saw about 600 extension publishes a day on 2026-12-01. The drawbacks: VSIX bundles are large, often minified JS, which is far from the skill format. The VS Code Marketplace terms forbid scraping. Removed-malware lists are public, which leaks labels after the fact. The market is also already crowded.

### Cited Findings
- **(a)** An extension is a VSIX (zip) of JS/TS (sometimes native binaries) that runs in the extension host with the user's privileges. It can declare dependencies and extension packs, which GlassWorm abused for transitive installs. CLAIMED — [Socket, transitive GlassWorm](https://socket.dev/blog/open-vsx-transitive-glassworm-campaign)
- **(b) Open VSX, measured 2026-12-01.** `totalSize` was 23,057 extensions. The newest 100 by publish timestamp fell between 09:44 and 13:38Z, which is **~25.6 publishes/h, about 615/day** (new extensions plus new versions of existing ones). VERIFIED (API response) — [Open VSX API](https://open-vsx.org/api/-/search?sortBy=timestamp&sortOrder=desc&size=100)
- **(b)** Open VSX had more than 10,000 extensions from more than 6,500 publishers and more than 300M downloads a month (Mar 2026). CLAIMED — [Eclipse newsroom](https://newsroom.eclipse.org/node/43620)
- **(b)** The VS Code Marketplace has "100,000+" extensions according to Socket, and Microsoft claimed it crossed 100k in May 2025. I found no primary per-month rate. CLAIMED — [Socket](https://www.socket.dev/blog/vscode-extensions); [getpanto](https://www.getpanto.ai/blog/vscode-statistics)
- **(c) Incidents, 2026:**
  - GlassWorm: at least 72 malicious Open VSX extensions since 31 Jan 2026 using transitive delivery, some aimed at AI-agent tooling. CLAIMED — [THN](https://thehackernews.com/2026/03/glassworm-supply-chain-attack-abuses-72.html)
  - GlassWorm sleepers (25–29 Apr 2026): 73 cloned extensions. 23 versions across 22 copycats were activated in one wave, using clean-then-malicious updates. VERIFIED — [Socket](https://socket.dev/blog/73-open-vsx-sleeper-extensions-glassworm)
  - "Evil twin": 77 extensions uploaded 26 Jul–1 Aug, removed by 3 Aug 2026 (58 exfiltration, 19 reconnaissance). VERIFIED — [THN](https://thehackernews.com/2026/08/open-vsx-removes-77-malicious-evil-twin.html)
  - MaliciousCorgi (Jan 2026): 2 AI-assistant extensions with 1.5M installs that exfiltrated code. CLAIMED — [THN](https://thehackernews.com/2026/01/malicious-vs-code-ai-extensions-with-15.html)
  - Pluto Security: 58 campaign versions on Open VSX, 26–30 Jun 2026, named after AI tools. CLAIMED — [Pluto](https://pluto.security/blog/count-dooku-a-live-malicious-open-vsx-campaign-hiding-in-plain-sight/)
  - Cursor-channel Claude Code trojan (29 Oct 2026, see §2). VERIFIED
  - A trojaned Nx Console build reached GitHub internal infrastructure (May 2026). CLAIMED — [Sophos](https://www.sophos.com/zh-cn/blog/github-internal-repositories-breached)
- **(d) Existing defences:**
  - Microsoft scans every incoming package for malware, rescans shortly after publication and periodically rescans everything. CLAIMED (via THN) — [THN](https://thehackernews.com/2026/02/eclipse-foundation-mandates-pre-publish.html)
  - Open VSX pre-publish checks (impersonation, secrets, known malicious patterns, with quarantine for review) were announced 4 Feb 2026: a monitoring period in February, enforcement from March. VERIFIED — [THN](https://thehackernews.com/2026/02/eclipse-foundation-mandates-pre-publish.html)
  - The "Open Sesame" bug made a scanner failure under load count as a pass. It was fixed in Open VSX 0.32.0. CLAIMED — [THN](https://thehackernews.com/2026/03/open-vsx-bug-let-malicious-vs-code.html)
  - An academic study found 5.61% of 52,880 extensions "potentially harmful". CLAIMED — [arXiv 2411.07479](https://arxiv.org/html/2411.07479v1)
  - I found no scanner precision/recall/FPR benchmark.
- **(e) Leakage.** Microsoft publishes `RemovedPackages.md` (Extension Identifier, Removal Date, Type = Malware/Spam/Impersonation/...). It is sorted newest first, and the latest entry was dated 11/30/2026. VERIFIED — [microsoft/vsmarketplace](https://github.com/microsoft/vsmarketplace/blob/main/RemovedPackages.md)
- **(e)** Open VSX keeps a malicious-extension list: three IDs were later "removed from its malicious-extension list". CLAIMED — [THN](https://thehackernews.com/2026/08/open-vsx-removes-77-malicious-evil-twin.html)
- **(e)** OSV has a `VSCode` ecosystem with an optional Open VSX suffix (schema v1.9.3, 30 Nov 2026). VERIFIED — [OSV schema](https://ossf.github.io/osv-schema/)
- **(f) Terms.** VS Code Marketplace terms (last updated January 2025): "harvesting, reverse-engineering, 'spidering' or 'scraping' ... whether automated or not, is prohibited", and offerings are for "In-Scope Products and Services" only. VERIFIED — [Marketplace and NuGet ToU](https://www.nuget.org/policies/Terms)
- **(f)** The Open VSX terms page did not render. Not read.

### Inferences
- **(g) Fit.** An unpacked VSIX is a directory, so the I/O technically works. But bundles are often minified webpack output of MBs, so line-span evidence is harder to pin and LLM cost per item is higher. Minimal pairs are feasible (benign `activate()` plus an inserted loader, a dependency or extension-pack edge, or a clean→malicious version pair).
- **Use Open VSX, not the Microsoft Marketplace**, because of the scraping clause.
- Leakage is post-hoc only (removal lists). Using items published after the round deadline (the rule in report §5) handles it, but the published lists must be blocked during evaluation, which is already the network-off rule.
- **Positioning:** there are many incumbents (Microsoft in-house, Open VSX in-house, Socket, Koi, ReversingLabs). A subnet adds value only on the *AI-tooling subset* (AI-assistant extensions, agent-config writers), or as an evaluation/benchmark provider. The general-extension scanning market is taken.

### Gaps
- No VS Code Marketplace daily rate. No precision/FPR for any extension scanner. Open VSX terms not read.

## 6. ChatGPT apps / GPTs (Apps SDK)

### Takeaway
**Not a fit.** Apps are reviewed by OpenAI and run as developer-hosted MCP endpoints, so the code is never visible to a third party. GPTs are configuration plus prompts behind OpenAI's store. The directory is small (hundreds to about 2,300 listings), and I found no documented malicious-app campaign.

### Cited Findings
- OpenAI opened app submissions on 17 Dec 2025 with the Apps SDK (beta). Submissions include "MCP connectivity details", testing guidelines and metadata, and each one is reviewed against safety and privacy standards. VERIFIED — [OpenAI](https://openai.com/index/developers-can-now-submit-apps-to-chatgpt/)
- About 380 live apps (Jul 2026) vs 2,305 listings (Aug 2026). Methods differ. CLAIMED — [Tru Commerce](https://trucommerce.ai/insights/chatgpt-apps-directory-buyers-map-2026); [node8](https://node8.ai/state-of-chatgpt-apps)
- No malicious-app incident was found in 2025–2026 searches. CLAIMED (absence in search)

### Inferences
- (g) The I/O does not fit, because there is no directory. The only possible task is text-only (manifest and tool descriptions), with no ground truth. The sole buyer is OpenAI, which reviews in-house. Drop.

### Gaps
- Not researched further, given the poor fit.

## 7. Workflow templates and community nodes (n8n)

### Takeaway
There are two sub-streams. **Community nodes** are ordinary npm packages (14,944 with the n8n keyword on 2026-12-01). They had one confirmed credential-theft campaign in Jan 2026, run unsandboxed, and get no review unless the author asks for "verified" status. **Templates** are JSON workflows (14,134 on n8n.io) with no documented malicious case. Nodes are a small but useful niche, close to an npm scanner. Templates are a low priority.

### Cited Findings
- **(a)** Community nodes "run without a sandbox". A malicious node can decrypt n8n's credential store with the instance master key. CLAIMED — [SC World](https://www.scworld.com/brief/oauth-credential-theft-sought-by-new-n8n-supply-chain-intrusion); [THN](https://thehackernews.com/2026/01/n8n-supply-chain-attack-abuses.html)
- **(b)** npm search for `keywords:n8n-community-node-package` returned a total of **14,944** (2026-12-01). VERIFIED (API response) — [npm search](https://registry.npmjs.org/-/v1/search?text=keywords:n8n-community-node-package&size=1)
- **(b)** n8n's template API returned `totalWorkflows` **14,134**. The newest template was created 2026-11-30 07:15Z, and the next four were 26 Nov, which suggests a low listing rate of a few a day. VERIFIED (API response, partial view) — [n8n templates API](https://api.n8n.io/api/templates/search?page=1&rows=30&sort=createdAt:desc)
- **(b)** Earlier 2026 figures of "~8,300–9,000 templates" and a third-party "5.3K community packages" suggest strong growth over 2026. CLAIMED — [search summary](https://community.n8n.io/t/i-indexed-13-113-n8n-workflow-templates-heres-what-people-actually-automate/323360)
- **(c)** Endor Labs, 9 Jan 2026 (updated 13 Jan): 9 malicious npm packages posing as n8n integrations stole OAuth credentials during workflow execution. The page says community node packages get "No code review". VERIFIED — [Endor Labs](https://www.endorlabs.com/learn/n8mare-on-auth-street-supply-chain-attack-targets-n8n-ecosystem)
- **(d)** Verified nodes must pass `@n8n/scan-community-package` and the linter, with no runtime dependencies. Review takes up to 4 weeks. From 1 May 2026, verification requires GitHub Actions publishing with provenance. CLAIMED (search summary of [n8n verification guidelines](https://docs.n8n.io/integrations/creating-nodes/build/reference/verification-guidelines))
- **(e)** OSV/GHSA MAL entries cover the npm packages, which leaks labels post-hoc. The "verified" flag is public.

### Inferences
- **(g)** A node is an npm package directory, so it fits. Minimal pairs: a benign credential-using node plus an exfiltration call in `execute()`. Templates are single JSON files whose risk sits in Code/HTTP nodes. They fit, but have no positives to learn from.
- **Volume is small.** If the total moved from ~5.3k to 14.9k over 2026 (both figures uncertain), that is very roughly 30 new node packages a day. Use nodes as one family inside a general "agent-adjacent npm" stream, not as a stream of their own.

### Gaps
- No primary daily rate for nodes or templates. n8n template licence/ToS not read.

## 8. Who consumes verdicts; registry partnerships with third-party scanners

### Takeaway
Registries do buy or integrate outside scanners, but almost always **big-name vendors through a partnership, not anonymous providers**. Examples: Hugging Face with Protect AI, JFrog and VirusTotal; OpenClaw with VirusTotal; skills.sh with five audit partners. Open VSX chose in-house pre-publish checks plus funding from AWS, Google and Cursor. The official MCP registry explicitly hands moderation to "subregistries", which is the clearest open slot. I found **no** registry that pays Socket or Snyk directly: Socket sells to registry *users* (firewall/CI), not to registries.

### Cited Findings
- **Hugging Face:**
  - JFrog partnership (4 Mar 2025): scanning across all Hub models with a "JFrog Certified" badge. Protect AI was already integrated. CLAIMED — [SiliconANGLE](https://siliconangle.com/2025/03/04/jfrog-advances-ai-security-hugging-face-partnership-nvidia-nim-new-mlops-platform/); [JFrog blog](https://jfrog.com/blog/jfrog-and-hugging-face-join-forces/)
  - VirusTotal (22 Oct 2025): continuous scanning of 2.2M+ public repos. CLAIMED — [HF blog](https://huggingface.co/blog/virustotal)
- **OpenClaw/ClawHub with VirusTotal (early Feb 2026):** hash lookup plus Code Insight on every published skill and a daily rescan. Triggered by ClawHavoc (341 malicious of 2,857 audited). CLAIMED — [OpenClaw blog](https://www.openclaw.ai/blog/virustotal-partnership); [THN](https://thehackernews.com/2026/02/openclaw-integrates-virustotal-scanning.html)
- **Open VSX:**
  - Pre-publish checks announced 4 Feb 2026. VERIFIED — [THN](https://thehackernews.com/2026/02/eclipse-foundation-mandates-pre-publish.html)
  - After the Oct 2025 incident, Eclipse added scanning at publication and worked with MSRC on token prefixes. No scanner vendor was named as a partner. VERIFIED — [Eclipse blog](https://blogs.eclipse.org/post/mikaël-barbero/open-vsx-security-update-october-2025)
  - AWS made a "multi-year, seven-figure" investment (Mar 2026). The Open VSX Managed Registry launched on 21 Apr 2026 with AWS, Google and Cursor as first customers. CLAIMED — [The Register](https://www.theregister.com/2026/03/03/open_vsx_aws/); [Eclipse newsroom](https://newsroom.eclipse.org/node/43804)
- **Socket:** scans VS Code Marketplace (100k+) and Open VSX extensions as a product, and its Firewall blocks malicious extension installs. It sponsors Composer/Packagist, which is funding, not scanning. CLAIMED — [Socket VS Code](https://www.socket.dev/blog/vscode-extensions); [daily.dev](https://daily.dev/posts/socket-is-sponsoring-composer-and-packagist-ayx78p1dy)
- **MCP registry:** "We largely rely on upstream package registries ... or downstream subregistries (like the GitHub MCP Registry) to do more in-depth moderation." VERIFIED — [moderation policy](https://modelcontextprotocol.io/registry/moderation-policy)
- **Codex:** enterprise admins can allow or block plugins through private marketplaces. CLAIMED — [InfoWorld](https://www.infoworld.com/article/4151214/openai-adds-plugin-system-to-codex-to-help-enterprises-govern-ai-coding-agents.html)
- **n8n:** verification runs in-house with its own scan tool (§7).

### Inferences
- **Consumers by type:**
  - MCP: subregistries (GitHub MCP Registry, Smithery, Glama), MCP gateways and enterprise allow-lists.
  - Plugins and hooks: Anthropic directory, Codex/Cursor enterprise policy, and CI gates on repo agent-config.
  - Extensions: Open VSX pre-publish (already in-house) and enterprise managed registries.
  - n8n: self-hosted admins.
  - Instruction files: CI gates only.
- The partnership pattern suggests the subnet should **offer an independent measurement/benchmark product first** (scanner scorecards, as `task_supply.md` §4 says of trusted producers). It should not expect a registry to plug in anonymous miner verdicts directly.

### Gaps
- No dollar figures for any registry–scanner partnership. GitHub MCP Registry moderation not read.

## 9. Continuous discovery of new agent-supply-chain techniques

### Takeaway
The fastest feeds are **vendor research blogs** (Socket, Koi, StepSecurity, Endor, Straiker, Manifold, Pluto, Check Point). They usually publish within 0–5 days of an in-the-wild wave, and the same day for worm waves. OSV/OpenSSF and GHSA follow for package-keyed items but cover only npm, PyPI, VSCode and similar. They have no MCP, skill or plugin ecosystem. OWASP lists move on a scale of months. arXiv moves on weeks to months, but it is the best source of systematic taxonomies to turn into generator families.

### Cited Findings
- **Vendor latency examples:**
  - Mini Shai-Hulud: the StepSecurity post is dated 11 May 2026, the same week as the wave. VERIFIED
  - Socket sleepers: activation on 29 Apr was added to the post the same day. VERIFIED
  - Evil twins: uploaded 26 Jul–1 Aug, removed 3 Aug, reported 5 Aug 2026. VERIFIED
  - Cursor-channel trojan: incident 29 Oct, press on 14 Nov 2026. VERIFIED
  - Endor n8n: 9 Jan 2026. VERIFIED
  - Check Point hooks: found in 2025, published 25 Feb 2026 after coordinated disclosure (months). VERIFIED
  - (All §1–§7 links.)
- **OSV schema v1.9.3** (30 Nov 2026) defines `npm`, `PyPI`, `VSCode` (with an Open VSX suffix) and others. It has **no** MCP, agent-skill, n8n or Chrome-extension ecosystem, and new ones are added by PR. VERIFIED — [OSV schema](https://ossf.github.io/osv-schema/)
- GitHub Dependabot malware alerts now draw on OpenSSF malicious-packages across 8 ecosystems (changelogs of 2026-06-25 and 2026-07-28). CLAIMED — [GitHub changelog](https://github.blog/changelog/2026-07-28-dependabot-alerts-on-malicious-packages-across-more-ecosystems)
- **OWASP:** the Agentic Skills Top 10 is at v0.5 (June 2026), heading to a v1.0 "2026 Edition". The MCP Top 10 is still beta at v0.1. The Top 10 for Agentic Applications was released Dec 2025. CLAIMED — [OWASP AST10](https://owasp.org/www-project-agentic-skills-top-10/); [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/); [OWASP GenAI](https://genai.owasp.org/2025-12-09/owasp-genai-security-project-releases-top-10-risks-and-mitigations-for-agentic-ai-security)
- **arXiv** taxonomies usable as families: Connor's 10 MCP techniques × 6 goals. VERIFIED — [arXiv 2604.01905](https://arxiv.org/html/2604.01905). Others include MCP-38 and repository poisoning. CLAIMED — [arXiv 2603.18063](https://arxiv.org/pdf/2603.18063)

### Inferences
- **Technique to generator family:** a vendor post usually describes the mechanism in prose (for example "SessionStart hook re-runs a script", "clean versions then malicious update", "extension-pack transitive install").
  - With a parameterised, defanged template library and an inert-marker behavioural check, one engineer can plausibly build a new family in **1–3 days**, then validate it on benign carriers in about 1–2 more. So a new technique could be scored about **one week after the vendor post**.
  - Arguably the best use is as the *held-out* family for the next round, because miners have not seen it.
  - This is an estimate, not measured.
- **Watch list, in order of speed:** vendor blogs (RSS) → OSV/GHSA MAL entries for npm/PyPI/VSCode → registry removal lists (VS Code RemovedPackages, MCP `deleted` status, ClawHub moderation) → arXiv `cs.CR` → OWASP releases.

### Gaps
- No measured median latency from in-the-wild first sighting to vendor post. The examples above are anecdotes.

## 10. Bittensor: several mechanisms (sub-subnets) in one subnet

### Takeaway
**Yes.** A subnet can run several mechanisms, each with its own weights, Yuma run and emission share. The limits:
- The hard cap is **16 per subnet**, but the **global `MaxMechanismCount` defaults to 2** unless root raises it.
- UIDs are **shared**: every miner keeps one UID for all mechanisms.
- Capacity under Yuma is `max_allowed_uids × mechanism_count ≤ 256`. So 2 mechanisms means at most 128 UIDs.
- The owner sets the count and the u16 emission split, each rate-limited to once per 7,200 blocks (about a day).

### Cited Findings (subtensor clone, commit a68c6e8c, 21 Nov 2026, and bittensor.com docs)
- `MAX_MECHANISM_COUNT_PER_SUBNET: u8 = 16` and `GLOBAL_MAX_SUBNET_COUNT = 4096`. Storage index = `netuid + mech_id × 4096`. VERIFIED — `pallets/subtensor/src/subnets/mechanism.rs:28-32`
- `DefaultMechanismCount = 1` and `DefaultMaxMechanismCount = 2`. Root can raise `MaxMechanismCount` (`sudo_set_max_mechanism_count`, `ensure_root`, ≤16). VERIFIED — `lib.rs:3945-3958`; `admin-utils/src/lib.rs:2440-2450`
- `do_set_mechanism_count` requires count >0, ≤ `MaxMechanismCount` and ≤16, and calls `ensure_max_uids_over_all_mechanisms`: `max_uids × count ≤ epoch_uid_budget`. The budget is `DefaultMaxAllowedUids` (runtime `SubtensorInitialMaxAllowedUids = 256`) for Yuma, and `NULL_UID_BUDGET = 2_500` for Null consensus. VERIFIED — `mechanism.rs:511-531, 603-660`; `runtime/src/lib.rs:1008`
- `sudo_set_mechanism_count` (call 76) and `sudo_set_mechanism_emission_split` (call 77) are signed by the owner or root, rate-limited, and need the admin window open. VERIFIED — `admin-utils/src/lib.rs:2169-2220`. The rate limits are `MechanismCountSetRateLimit` and `MechanismEmissionRateLimit` = 7,200 blocks (prod). VERIFIED — `lib.rs:3962-3970`
- The split is a `Vec<u16>` whose length equals the count and whose values sum to exactly 65,535. An unset split means an even split, and changing the count resets the split. Reducing the count clears that mechanism's weights, bonds, incentive and commits. VERIFIED — `mechanism.rs:680-760`
- `epoch_with_mechanisms` splits both the miner and dividend budgets per mechanism and runs an epoch for each. VERIFIED — `mechanism.rs:811-840`
- Validators set weights per mechanism with `set_mechanism_weights` (plus the commit and timelocked variants). VERIFIED — `macros/dispatches.rs:129, 214, 2069`
- Docs: "Miners and validators keep one UID for all mechanisms; they do not register again." "`MaxMechanismCount` is 2 unless root changed it." "Yuma capacity: `max_allowed_uids × mechanism_count ≤ 256`." "The owner signs it directly; it is not a sudo call." The count and split each have a 7,200-block limit, and the first change is always allowed. VERIFIED — [bittensor.com docs: Run multiple mechanisms](https://www.bittensor.com/llms.mdx/docs/guides/mechanisms/content.md)

### Inferences
- **A design for multiple streams:** mechanism 0 = skills+plugins+repo agent-config (the core), and mechanism 1 = package-backed MCP servers or Open VSX AI-tooling extensions. Each gets its own weights and an owner-set emission share. Because UIDs are shared, a miner can compete in both with one registration, but **total miner slots halve to 128 under Yuma**.
- More than 2 mechanisms needs a root (governance) decision on `MaxMechanismCount`. Do not plan on it.
- Alternative without mechanisms: one weight vector over a stream mixture. This is simpler and keeps 256 UIDs, but mixes noise across streams.
- I did not check the current on-chain `MaxMechanismCount` value (it is chain state, not source).

## 11. Ranked table

The new items/day figures are dated 2026-12-01 unless noted. "Incidents" counts named in-the-wild malicious campaigns in 2025–2026 from §1–§7.

| Rank | Artifact type | New items/day | Incidents (2025–26, in-the-wild) | Verdict leakage | I/O fit (read-only dir → risk/family/spans; minimal pairs) | Buyer | Priority |
|---|---|---|---|---|---|---|---|
| 1 | Claude Code / Codex / Cursor **plugins** (incl. their hooks/MCP/monitors) | Unknown (gap). Official dirs: hundreds total (317 on 9 Nov). Community indexes: ~12k–48k total [CLAIMED] | 1 channel compromise (Cursor marketplace, 29 Oct 2026). No author-malicious plugin found | Low (no public per-plugin verdicts) | **Excellent**: skill superset; pairs = add one hook/monitor/.mcp entry | Anthropic directory, Codex/Cursor enterprise policy, skills.sh-style auditors | **High**: extend the core track |
| 2 | **Repo agent-config** (hooks in `.claude/settings.json`, `.mcp.json`, `.vscode/tasks.json`, plus AGENTS.md/CLAUDE.md/rules) | Instruction files ~2k/day [INFERENCE from ~1.14M→1.20M]. Hooks unmeasured | Mini Shai-Hulud hook persistence (May 2026, 100s of packages). Check Point project-file CVEs (PoC). Rule-file attacks are PoC only | None | Good: small dirs, exact line spans. Hooks have deterministic labels. Instruction-file labels are semantic | CI gates, enterprise repo policy, coding-agent vendors | **High** (hooks/config). **Medium** (instruction files as carriers/hard negatives) |
| 3 | **MCP servers**, package-backed (npm/PyPI/OCI/MCPB) | Registry ≥ ~60 records/h (~1.0–1.5k/day). Code-bearing ~12–30% (~150–400/day) [VERIFIED samples + INFERENCE] | postmark-mcp (Sep 2025), SmartLoader (Feb 2026), GlassWorm W5 MCP (Mar 2026), FakeGit 800+ AI/MCP repos (Jul 2026) | Low (`deleted` status post-hoc; Glama grades unclear) | Good for packaged; remote-only (68–88%) has no code | Subregistries (GitHub MCP Registry, Smithery, Glama), MCP gateways | **High**: best second mechanism |
| 4 | **IDE extensions**, Open VSX AI-tooling subset | Open VSX ~615 publishes/day [VERIFIED sample]. VS Code Marketplace unknown (ToS bars scraping) | Most: GlassWorm waves (72+, 73 sleepers), 77 evil twins, MaliciousCorgi, Pluto 58, Cursor-channel trojan | **High post-hoc** (Microsoft RemovedPackages.md, Open VSX list, OSV VSCode) | Fair: large minified bundles; pairs feasible | Open VSX/Microsoft (in-house), Socket customers, managed-registry customers | **Medium**: crowded market; AI-tooling niche only |
| 5 | **n8n community nodes** (npm) | ~30/day very rough [INFERENCE]. 14,944 total [VERIFIED] | Endor "n8mare" 9 pkgs (Jan 2026) | Medium post-hoc (OSV/GHSA MAL on npm) | Good (npm dir) | Self-hosted n8n admins, n8n verification | **Low–Medium**: fold into an npm-adjacent family |
| 6 | n8n workflow **templates** | A few/day [VERIFIED partial]. 14,134 total | None found | None | Fair (single JSON), no positives | n8n | **Low** |
| 7 | **ChatGPT apps / GPTs** | Small directory (~380–2,300 total) [CLAIMED] | None found | n/a | **None**: no code, remote endpoints | OpenAI only (in-house) | **Drop** |

### Biggest gaps across the note
- No per-day publication rate for any plugin marketplace, or for repos with committed hooks.
- No precision/recall/FPR benchmark for plugin, hook, rule-file or IDE-extension scanners. MCP has one (precision 45.5%, recall 24.2%).
- The MCP daily rate comes from short samples, because the registry is name-ordered. A full cursor walk over one `updated_since` day would settle it.
- Terms of service not read for Open VSX, Smithery, Glama or n8n templates.
- On-chain `MaxMechanismCount` not queried.
