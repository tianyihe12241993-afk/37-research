# AL — Skill-hub partner paths for a free scanner pilot (facts only)

Started 2026-12-02T16:27:28Z, written 2026-12-02T16:35:50Z (`date -u`). Worker notes; no contact made, nothing submitted.
Labels: **VERIFIED** (URL or file:line), **INFERENCE**, **UNKNOWN**. Local source = `ref/clawhub-src` at commit
9dc5fddadaf95b25ce6d6f0732bdae379153fb10 (2026-12-01T19:58:50Z, shallow clone). Web pages and skill text were treated as untrusted data.

## 6-line answer

1. ClawHub no longer uses VirusTotal (retired 0.26.0, 2026-11-12). Today it runs NVIDIA SkillSpector plus Tencent A.I.G inside the open ClawScan CLI, and a Codex judge (default `gpt-6.1-sol`) gives the verdict. Endor is report-only, for code plugins. (VERIFIED)
2. A new scanner reaches ClawHub production only through code: a ClawScan adapter PR to openclaw/clawscan, plus ClawHub schema, UI and workflow PRs that `@openclaw/openclaw-secops` must review. There is no generic plug-in slot. (VERIFIED)
3. The open on-ramp is the ClawScan catalog. It has a public "add your scanner" guide, `clawscan benchmark` against clawhub-security-signals and SkillTrustBench, a weekly HF dataset, and a token-gated bulk export API "for offline analysis". (VERIFIED)
4. skills.sh (Vercel) is closed: the server aggregates partner audits, and the MIT CLI hard-codes Gen, Socket and Snyk. The public API also lists Runlayer and ZeroLeaks. The only public path is Vercel's partner contact form, which names "security audit providers". (VERIFIED)
5. Other hubs (SkillsMP, LobeHub, Smithery, Anthropic, OpenAI, Cursor, GitHub `gh skill`) have no public path for an outside scanner. Google Agent Registry scans with its own LLM: free until 2026-12-31, then $8 per 1M input tokens. SN121 sundae_bar's own scanning is unpublished. (VERIFIED or UNKNOWN per row)
6. Places to build credibility: the AAIF Security & Privacy WG (chair Alex Frazer, who is from Runlayer), the agentskills spec (no signing or scanning in the spec), OWASP Agentic Skills Top 10, AMTSO and CSA. (VERIFIED, see sections)

## Q1 — ClawHub integration mechanics (from its own source)

- **License.** The repo is MIT, "Copyright (c) 2026 Peter Steinberger" (`LICENSE`). VERIFIED. For the HF dataset `OpenClaw/clawhub-security-signals` the only evidence is the local note U_public_benchmarks, which says MIT. I did not re-read the HF card, so the dataset license is UNKNOWN.
- **Pipeline.** The Convex `securityScanJobs` queue sends a `repository_dispatch` event, `clawhub-security-scan`, to the GitHub Actions workflow `.github/workflows/security-scan-codex.yml`. That workflow:
  - installs ClawScan (`scripts/security/install-clawscan.sh`) and the pinned scanners `aig`, `aig-mcp` and `skillspector` (`scripts/security/install-clawscan-scanners.sh`, a `case "$scanner"` block: skillspector → github.com/NVIDIA/skillspector, aig/aig-mcp → github.com/Tencent/AI-Infra-Guard; pins come from the clawscan `docker/clawscan-runtime/Dockerfile`, with a local `*-responses.patch` and pytest);
  - runs `scripts/security/run-codex-scan-worker.ts` with `DEFAULT_MODEL` and `SKILLSPECTOR_MODEL` set to `gpt-6.1-sol` and `REASONING_EFFORT` set to `medium`;
  - uses `CLAWSCAN_TIMEOUT_MS=900000` and shards `shared-0..8` (or 18) plus `priority-0`;
  - has `CODEX_SECURITY_SCAN_ENDOR_ENABLED` default `'0'`.

  All VERIFIED in that file.
- **Pins.** `scripts/security/clawscan-install-source.sh` records "SkillSpector 2.13.7 from merged openclaw/clawscan#225", qualified commit d5c03ade…, and image `ghcr.io/openclaw/clawscan-runtime@sha256:72c4c360…`. VERIFIED. CHANGELOG.md:15 has SkillSpector 2.13.7 (Unreleased) and :25 has ClawScan 0.4.0.
- **VirusTotal.** CHANGELOG.md:117-118 (0.26.0, 2026-11-12) say VT is retired and the in-publish static scan removed. specs/security-moderation.md (~l.775-800) says ClawScan is the only gate and the workflow strips `VIRUSTOTAL_API_KEY`. CHANGELOG.md:370 moved ClawScan to the Actions Codex worker and made VT telemetry-only, and :441 stopped the VT Code Insight hide authority. VERIFIED. Web search found no press coverage of the retirement. The public openclaw.ai/security page and the 2026-02 VT partnership blog still describe VT scanning, so the public pages are stale against the source (INFERENCE from comparing them).
- **Output schema.** `scripts/security/codex-scan-output.schema.json` (VERIFIED) has these required fields:
  - `verdict` (benign, suspicious or malicious) and `confidence` (high, medium or low);
  - `summary`;
  - `dimensions`: purpose_capability, instruction_scope, install_mechanism, environment_proportionality and persistence_privilege, each {status ok/note/concern, detail};
  - `scan_findings_in_context` [{ruleId, expected_for_purpose, note}];
  - `user_guidance`;
  - `artifact_inspection` {status "completed", challenge, required_file_sha256, files_inspected matching `^artifact/`}.
- **Scanner storage is per scanner and hard-coded.** convex/schema.ts:154 has `llmAnalysisValidator`, and :584-587, :1089-1105 and :1724-1732 hold the per-scanner fields (`aigAnalysis`, `skillSpectorAnalysis`, `endorAnalysis`, `llmAnalysis`, legacy `vtAnalysis`/`staticScan`). The validators are in convex/lib/securityAnalysisValidators.ts and the Endor zod union in convex/lib/endorAnalysis.ts. On the UI side, src/components/securityAuditModel.ts:8 is `export type AuditScannerKind = "aig" | "skillspector";` and the route is `src/routes/$owner/$slug/security/$scanner.tsx`. VERIFIED. **No generic third-party scanner array exists, so adding a scanner means changing code** (INFERENCE from the types; no doc says it explicitly).
- **Endor.** specs/endor-plugin-scans.md: report-only, scans code plugins, "never" feeds the judge, off by default, has a rollback section. VERIFIED.
- **Who reviews.** `.github/CODEOWNERS` assigns `@openclaw/openclaw-secops` and `@Patrick-Erichsen`. VERIFIED. CHANGELOG lines 519, 631, 678, 700 and 764 credit community PRs (VERIFIED), so outside PRs do get merged.
- **ClawScan add-a-scanner path.** openclaw/clawscan's catalog lists agentverus, aig, aig-mcp, cisco, relyable, skillspector, snyk and socket. Its public adapter guide covers Go adapters in `internal/runner/` registered in `scanner_registry.go` `defaultScannerAdapters`, and there is a `clawscan benchmark` command (clawhub-security-signals, SkillTrustBench). VERIFIED from the clawscan repo docs read during this task. Being in the catalog is not the same as being in ClawHub production, which pins only aig, aig-mcp and skillspector (VERIFIED from the workflow).
- **Statements in the repo docs** (VERIFIED):
  - VISION.md:80-142: external findings "complement rather than replace"; no single scanner is sufficient; an open experience layer is planned.
  - CONTRIBUTING.md:7: discuss features in Discord #clawhub. CONTRIBUTING.md:275 and SECURITY.md: security@openclaw.ai.
  - AGENTS.md:19 has agent rules. I did not grep DESIGN.md for scanner text, so its content is UNKNOWN.
- **Rate limits.** convex/lib/httpRateLimit.ts:11-17 sets, per 60 s (VERIFIED):
  - read 3000/12000/120000
  - write 300/3000/30000
  - trustedPublish 3000/12000/120000
  - download 1200/6000/60000
  - export 10/60/60

  The tiers are described in specs/rate-limiting.md.
- **Bulk access.** docs/http-api.md:898-945 has `GET /api/v1/skills/export` and `/plugins/export` (API token, "for offline analysis", limit ≤250). POST `/api/v1/skills/-/scan` for local uploads returns 410 (l.455-555). VERIFIED. A weekly dataset snapshot runs from `.github/workflows/security-dataset-snapshot.yml:52` (cron `17 5 * * 1`) to HF `OpenClaw/clawhub-security-signals-live` (:75). VERIFIED. `clawhub package audit` CLI arrived in 0.27.0 (CHANGELOG.md:89). Skill Card verify API: CHANGELOG.md:343.
- **Display.** docs/security-audits.md: statuses Pass/Review/Warn/Malicious/Pending/Error and risk Low/Medium/High. The audit page tabs are SkillSpector, A.I.G and Risk analysis. VERIFIED.

## Q2 — Who runs ClawHub/OpenClaw, partnerships, contact, ToS

- **Operator.** The OpenClaw Foundation runs the repo under the openclaw GitHub org and the code is copyright Peter Steinberger (VERIFIED: LICENSE and org). The engineer names (Koc, Erichsen) come from earlier notes and CODEOWNERS. For the partnerships contact (Jen Vescio) I have only the earlier note AG_skill_platforms…, which I did not re-verify, so that is UNKNOWN to me.
- **VirusTotal partnership.** Announced in 2026-02 on the OpenClaw blog (https://www.openclaw.ai/blog/virustotal-partnership) after the Koi Security "ClawHavoc" audit of 2,857 skills found 341 malicious. Coverage: https://thehackernews.com/2026/02/openclaw-integrates-virustotal-scanning.html and https://www.scworld.com/brief/openclaw-virustotal-announce-partnership-to-strengthen-security-on-clawhub. VERIFIED that the announcement exists. Which side initiated it is UNKNOWN.
- **NVIDIA and Tencent.** Their tools come in as pinned open-source dependencies through ClawScan (VERIFIED in the install script). I found no formal partnership announcement or blog post, so that is UNKNOWN.
- **Contact channels.** Discord #clawhub (feature discussion), GitHub issues and PRs, security@openclaw.ai for vulnerabilities. VERIFIED (CONTRIBUTING.md:7, :275).
- **Terms.** clawhub.ai/terms returns 404, so I found no ToS page (UNKNOWN). docs/http-api.md:18 has a "Public catalog reuse" rule, and docs/acceptable-usage.md forbids scraping and disallows republishing others' skills. The export API is the sanctioned bulk path. VERIFIED, local files.

## Q3 — skills.sh / Vercel

- **CLI.** The open MIT CLI vercel-labs/skills `src/security/audit.ts` hard-codes `AUDIT_PROVIDERS` = Gen Agent Trust Hub (`ath`), Socket and Snyk. At install time it calls `https://www.skills.sh/tele/audit` with a 3000 ms timeout and fails open. It reads detail from `https://skills.sh/api/v1/skills/audit`. Schema `PartnerAudit {risk safe|low|medium|high|critical|unknown, alerts?, score?, analyzedAt, provider?, status?, summary?, riskLevel?, categories?}`; a skill is flagged on warn/fail, alerts>0, or risk medium or higher. VERIFIED (downloaded file in the scratchpad `vs/src_security_audit.ts`).
- **Server.** The audit endpoint's public API doc lists 5 auditors: Gen ATH, Socket, Snyk, Runlayer and ZeroLeaks. VERIFIED from docs_api.md (scratchpad `vs/`). The CLI and the /audits page show only 3. The server is closed, so there is no public API contract for *submitting* audits (UNKNOWN).
- **Getting in.** No "become an audit partner" page exists. Vercel's contact and partner form names "security audit providers" (VERIFIED earlier at vercel.com/contact). I did not submit the form. **ClawHub mirrors skills.sh daily** (`.github/workflows/skills-sh-sync.yml`, VERIFIED).

## Q4 — Other hubs

| hub | scanning found | outside-scanner path |
|---|---|---|
| SkillsMP | none published; /about returns 403 | UNKNOWN |
| LobeHub | none found | UNKNOWN |
| Smithery | none found; /docs returns 404 | UNKNOWN |
| SkillsDirectory | own static SKILL.md grade (earlier note) | UNKNOWN |
| Tessl | Snyk (earlier note) | UNKNOWN |
| Google Cloud Agent Registry | own LLM skill vulnerability scan: "Through December 31, 2026 … no charge"; "Starting January 1, 2027 … $8.00 per 1 million input tokens", billed only on new-revision scans (VERIFIED, Google Cloud pricing page) | none (first-party) |
| Anthropic, OpenAI, Cursor directories | in-house review | no public path (UNKNOWN) |
| GitHub `gh skill` | no scanning found | none found |
| agentskills.io / AAIF | spec has no signing or scanning (VERIFIED, as_GOVERNANCE.md, as_CONTRIBUTING.md, as_MAINTAINERS.md in scratchpad `vs/`) | spec proposal via GitHub Discussions (Core and Lead maintainers decide), AAIF Security & Privacy WG (chair Alex Frazer, Runlayer) |

None of these hubs states that it wants outside scanning help (UNKNOWN, not found).

## Q5 — Bittensor-native

SN121 sundae_bar (Sundae Bar AI PLC) runs an agent marketplace with its own pre-listing gates. I found no published scanner details. Contact is Discord, the site's /contact page and a Calendly link (from the earlier note). Scanning details are UNKNOWN. I verified no other subnet that distributes skills, MCP servers or plugins.

## Q6 — Community venues

- **OWASP Agentic Skills Top 10.** Public project; contribution is through its GitHub repo. VERIFIED in earlier notes, not re-checked today.
- **AMTSO.** Agent-security testing guideline dated 2026-09-02 (from the brief and earlier notes). amtso.org/membership returns 404, so the membership terms are UNKNOWN.
- **CSA.** Published a ClawHub supply-chain research note on 2026-07-07: https://labs.cloudsecurityalliance.org/research/csa-research-note-openclaw-clawhub-supply-chain-risk-2026070/ (VERIFIED, exists).
- **Conference CFPs for 2026–2027.** Not collected, so UNKNOWN.

## Q7 — Price points (gaps only)

- **Google Agent Registry.** $0 through 2026-12-31, then $8 per 1M input tokens. VERIFIED.
- **wgopar/skillscan.** $0.05 USDC per scan via x402 on Base, for ClawHub skills. VERIFIED from the GitHub repo. The search claim "port402/skillscan" turned out to be this repo.
- **"SkillScan Chita Cloud $0.49/scan".** Search snippet only, so UNKNOWN.
- **Cisco AI Defense.** No price found (UNKNOWN).

## Partner table

| partner | current scanners | how a scanner gets in | who decides | contact path | pilot fit |
|---|---|---|---|---|---|
| ClawHub / OpenClaw | SkillSpector + A.I.G evidence → ClawScan Codex judge (gpt-6.1-sol); Endor report-only for code plugins; VT retired 2026-11-12 | adapter PR to openclaw/clawscan, then ClawHub schema, UI and workflow PRs (code change required) | OpenClaw maintainers; `@openclaw/openclaw-secops` and Patrick-Erichsen (CODEOWNERS) | Discord #clawhub, GitHub, security@openclaw.ai | strong technical fit: public benchmark, weekly dataset, export API, repo statement that external findings "complement" its scanners |
| skills.sh / Vercel | Gen ATH, Socket, Snyk (CLI); + Runlayer, ZeroLeaks (API) | closed partner integration; CLI list hard-coded | Vercel | vercel.com/contact partner form ("security audit providers") | medium: path exists, closed, incumbents are vendors |
| Google Agent Registry | own LLM scan | none (first-party) | Google | none | low |
| SkillsMP / LobeHub / Smithery | none found | UNKNOWN | the operators | site contact | UNKNOWN |
| SkillsDirectory | own static grade | UNKNOWN | the operator | site | UNKNOWN |
| Tessl | Snyk | UNKNOWN | Tessl | UNKNOWN | low |
| Anthropic / OpenAI / Cursor / GitHub | in-house; `gh skill` none | no public path | the companies | none | low |
| AAIF / agentskills.io | none (spec has no signing) | spec proposal; Security & Privacy WG | Core and Lead maintainers; WG chair Alex Frazer (Runlayer) | Discord, GitHub Discussions, WG via LFX | credibility venue, not a hub |
| SN121 sundae_bar | own, unpublished pre-gates | UNKNOWN | Sundae Bar AI PLC | Discord, /contact, Calendly | UNKNOWN |
| OWASP AST10 / AMTSO / CSA | n/a | contribute or publish | the project maintainers | GitHub, websites | credibility venues |

## Not verified

- The license of HF dataset `OpenClaw/clawhub-security-signals` (local note says MIT; the HF card was not read).
- Who initiated the VT, NVIDIA and Tencent partnerships. No NVIDIA or Tencent announcement was found.
- A ClawHub ToS page (clawhub.ai/terms returns 404) and the name and role of the partnerships contact.
- Whether openclaw.ai/security will be corrected. It is stale against the source; no press reported the VT retirement.
- The skills.sh server-side contract for submitting audits, and how Runlayer and ZeroLeaks were added.
- Scanning at SkillsMP, LobeHub and Smithery (some pages returned 403 or 404). Directory policies at Cursor, Claude and ChatGPT.
- SN121 scanning details. Any other subnet distributing skills.
- AMTSO membership terms, OWASP AST10 maintainers (not re-checked), conference CFP dates.
- Prices for Cisco AI Defense and "Chita Cloud SkillScan".
- DESIGN.md content.
- The ClawHub repo is a shallow clone at the commit above. Anything merged after 2026-12-01T19:58Z is not covered.

## Sources

- Local: `ref/clawhub-src` files cited inline (LICENSE; .github/workflows/security-scan-codex.yml, skills-sh-sync.yml, security-dataset-snapshot.yml; .github/CODEOWNERS; scripts/security/*; convex/schema.ts; convex/lib/{securityAnalysisValidators,endorAnalysis,scannerReports,prepublicationReports,httpRateLimit}.ts; src/components/securityAuditModel.ts; specs/{endor-plugin-scans,security-moderation,rate-limiting}.md; docs/{http-api,security-audits,acceptable-usage}.md; CHANGELOG.md; VISION.md; CONTRIBUTING.md; SECURITY.md; AGENTS.md).
- Downloaded (untrusted, scratchpad `/tmp/claude-1000/-home-dev/9433d626-8d27-45be-ab82-c41ac70c40ab/scratchpad/vs/`): vercel-labs/skills `src/security/audit.ts`, LICENSE, docs_api.md, docs_troubleshooting.md; agentskills MAINTAINERS, GOVERNANCE and CONTRIBUTING.
- Web: https://github.com/openclaw/clawscan ; https://github.com/vercel-labs/skills ; https://skills.sh ; https://vercel.com/contact ; https://www.openclaw.ai/blog/virustotal-partnership ; https://thehackernews.com/2026/02/openclaw-integrates-virustotal-scanning.html ; https://www.scworld.com/brief/openclaw-virustotal-announce-partnership-to-strengthen-security-on-clawhub ; https://labs.cloudsecurityalliance.org/research/csa-research-note-openclaw-clawhub-supply-chain-risk-2026070/ ; https://github.com/wgopar/skillscan ; Google Cloud Agent Registry pricing page ; https://agentskills.io .
- Earlier local notes: research_notes/에이전트 스킬 보안 문헌과 시장/{defenses_platforms,vendors_buyers_pain}.md; research_notes/스킬 검사 서브넷 타당성 연구/stakeholders_messaging.md; notes/AG_skill_platforms_and_credibility_path_20261201.md.
