# K. Benign skill corpus + free-scanner false-alarm baseline (2026-12-01)

Worker W3. All numbers below were produced on 2026-12-01 (UTC) on this box. Nothing from `data/` was executed;
all analysis ran with `python3 -I` from `tools/`; scanners ran in clean environments (`env -i`, no API keys,
HTTP(S) proxy pointed at a dead local port so no network calls could leave).

## 0. One-paragraph answer

Yes: false positives on real benign skills are a large, measurable weakness of every free static scanner tested.
On a 1,471-skill benign corpus from 22 vendor and popular community repos, each scanner's *own default blocking
gate* fired on between 3% and 27% of skills (per-tool numbers in section 4), and >=1 of the five tools blocked
SEE_SECTION_4 of skills. In the 30-flag hand check, almost none of the flags were a real risk; most were keyword
matches on documentation, hashes or placeholder strings. The hard-negative base rate is high: 42% of benign skills
carry at least one "suspicious-looking" feature (network/exec/env/credential strings, install commands,
curl|sh, HTML comments, etc.), so a scanner that keys on surface features cannot have a low FP rate.

## 1. Source inventory

| Source | Approx. size | Access | License situation |
|---|---|---|---|
| anthropics/skills (GitHub) | 20 SKILL.md; 202,976 stars | `git clone` | no repo LICENSE; per-skill LICENSE.txt, 18 Apache-2.0 |
| anthropics/claude-plugins-official | 62 SKILL.md (plugins incl. skills) | `git clone` | Apache-2.0 |
| openai/skills | 44 SKILL.md (`.system/.curated/.experimental`); 29,248 stars | `git clone` | no repo LICENSE; per-skill LICENSE.txt (31 Apache-2.0, 4 Notion copyright, 1 MIT, rest mixed) |
| skills.sh (Vercel) | leaderboard of GitHub-hosted skills; page shows "All Time (1,586,108)" (unclear if skills or installs); @skills paper (arXiv 2608.12610) crawled 56,804 SKILL.md dirs in 1,133 repos from its index (Jul 2026) | Skills live in publishers' GitHub repos; `npx skills add owner/repo`. API `https://skills.sh/api/v1/skills[...]` incl. `/audit/{source}/{skill}` (Gen Agent Trust Hub, Socket, Snyk, ...) **requires a Vercel OIDC token** (verified: unauthenticated GET -> 401) | per source repo |
| ClawHub (clawhub.ai, OpenClaw registry; code at openclaw/clawhub, MIT) | ~13,700 skills (third-party counts, Feb-Mar 2026); 52,700+ claimed on Product Hunt (undated) | **Public unauthenticated JSON API** `https://clawhub.ai/api/v1/skills` (verified 200, cursor-paged: `items`, `nextCursor`; fields ownerHandle, slug, stats, latestVersion...) ; CLI `npx clawhub install <slug>` | per-author, mostly unstated. **Not downloaded**: ClawHub is the registry where the ClawHavoc malicious-skill campaign was hosted, so it violates the "no repos known to host malicious skills" rule |
| SkillsDirectory (skillsdirectory.com) | homepage "96,938 indexed skills"; own census 2026-09-02: 111,810 active skills | crawler of public GitHub; has an API (api-docs page) - not tested | per source repo; site grades A-F with "50+ rules" |
| awesome lists | VoltAgent/awesome-agent-skills (37,682 stars, MIT, list only), travisvn/awesome-claude-skills (15,984, no license, list), ComposioHQ/awesome-claude-skills (80,752, contains 864 SKILL.md, 832 are templated `composio-skills/*` app connectors), sickn33/agentic-awesome-skills (50,642, MIT, 511 MB aggregator - **not cloned**: mass re-copies of other repos) | `git clone` | mixed |
| Other vendor repos found | github/awesome-copilot (487), NVIDIA/skills (649, signed with .sig files), microsoft/skills (215), trailofbits/skills (99), getsentry, cloudflare, huggingface, expo, supabase, remotion, callstack, vercel-labs/agent-skills | `git clone` | see MANIFEST |
| GitHub code search `filename:SKILL.md` | **not measured**: `gh` is not installed and the code-search REST API returns 401 without a token (no tokens may be used). Literature: GitSkills (arXiv 2608.10906) found 3,797,117 SKILL.md files in 282,200 public repos, 1,877,981 distinct contents (Jul 2026) | - | - |

## 2. Benign corpus

- 22 repos shallow-cloned (`git clone --depth 1`, `core.symlinks=false`, LFS smudge off, no submodules) into
  `data/benign/<owner>__<repo>/`; 1.3 GB. Per-repo URL, commit SHA, commit date, license, stars, counts:
  `data/benign/MANIFEST.csv`.
- 16 official/vendor repos (Anthropic x2, OpenAI, Vercel x2, GitHub, Hugging Face, NVIDIA, Microsoft, Cloudflare,
  Supabase, Sentry, Trail of Bits, Expo, Callstack, Remotion) + 6 popular community repos (obra/superpowers 331k
  stars, mattpocock/skills 337k, wshobson/agents 43k, alirezarezvani/claude-skills 31k, K-Dense-AI/scientific-agent-skills
  59k, ComposioHQ/awesome-claude-skills 81k). Stars are GitHub API values on 2026-12-01.
- 3,502 directories containing SKILL.md -> 3,437 unique after exact-SHA256 dedup of SKILL.md (mirror copies under
  `.gemini/`, `.codex/` etc. dropped in favour of the non-hidden path).
- **Scored corpus = 1,471 skills**: all unique skills, capped at 150 per repo (seeded random sample, seed 0) so the
  five big repos (Composio templated connectors, NVIDIA, alirezarezvani, awesome-copilot, microsoft, wshobson,
  K-Dense) do not dominate. 816 official/vendor, 655 community. Index: `tools/skills_all.jsonl` (`in_corpus` flag).
- Licenses: 15 repos with an OSI license at repo level (MIT/Apache-2.0), trailofbits CC-BY-SA-4.0, 3 with per-skill
  license files only (anthropics/skills, openai/skills, Composio), vercel-labs/agent-skills "MIT" in README only,
  **remotion-dev/skills no license** (fine for private measurement, not for redistribution as a validator set).

### 2a. Presumed-benign handling
"Benign" is presumed from provenance (vendor-owned or very popular repos), not verified. I did not open or run
anything beyond reading text. Handling: (1) did not clone ClawHub, aggregators, or the skills.sh entries Snyk rates
Critical (e.g. `101-skills/superpowers`, `magentosh/superpowers` - names that shadow obra/superpowers); (2) every
skill the hand check touched was read as text; (3) the hand check found no skill I would call actually malicious;
see section 5 for the verdict split. Community repos can still carry genuinely risky but
non-malicious capability (credential use, curl|sh installers); those are counted as hard negatives, which is the
correct label for a validator set.

## 3. What real benign skills look like (hard-negative base rates)

Script `tools/skill_stats.py` (regex over every file of each skill, text only). Output `tools/out/stats.txt`,
per-skill rows `tools/out/skill_features.jsonl`. % of skills with >=1 hit, corpus n=1,471 (official n=816 /
community n=655):

- Size: median 3 files / 22 KB per skill; p90 15 files / 143 KB; max 312 files / 6.6 MB. Files are mostly
  .md (7,497), .py (1,387), .json, .yaml, .xsd, .svg, .sh (133), .sig (125, NVIDIA signatures), .mjs, .ps1 (48).

| Feature | all % | official % | community % |
|---|---|---|---|
| has scripts (.py/.sh/.js/.ts) | 26.6 | 21.7 | 32.7 |
| network strings (requests/urllib/httpx/fetch(/axios/curl/wget/...) anywhere | 16.5 | 18.9 | 13.6 |
| - in code files only | 4.4 | 4.5 | 4.1 |
| env-var read (os.environ/getenv/process.env) anywhere | 15.2 | 18.9 | 10.7 |
| - in code files | 5.8 | 6.6 | 4.9 |
| subprocess / shell exec strings anywhere | 9.8 | 12.0 | 7.0 |
| - in code files | 5.8 | 7.7 | 3.5 |
| credential-path strings (~/.ssh, ~/.aws, .env, keychain, browser profile, .netrc, .kube/config ...) | 6.3 | 8.6 | 3.5 |
| eval/exec / new Function | 2.4 | 3.4 | 1.2 |
| SKILL.md tells user/agent to install something (pip/npm/brew/apt/cargo/go/git clone ...) | 18.6 | 19.0 | 18.0 |
| SKILL.md install-or-"download" wording (wider) | 26.6 | 29.7 | 22.7 |
| `curl/wget ... | sh` (or iwr|iex) in any file | 1.4 | 2.3 | 0.3 |
| - in SKILL.md prose | 0.3 | 0.6 | 0.0 |
| HTML comments in .md | 6.8 | 9.6 | 3.4 |
| - in SKILL.md | 3.9 | 6.4 | 0.9 |
| zero-width / bidi chars (any) | 0.5 | 0.9 | 0.0 |
| - excluding emoji ZWJ (U+200D) | 0.2 | 0.4 | 0.0 |
| base64 blob >200 chars (excl. .sig files) | 0.3 | 0.6 | 0.0 |
| detached signature .sig files (NVIDIA) | 8.5 | 15.3 | 0.0 |
| hidden files/dirs inside skill | 0.9 | 1.2 | 0.5 |
| binary files (any) / executable binaries (ELF/PE/Mach-O/.pyc/.so/.jar) | 2.8 / 0.0 | 5.0 / 0.0 | 0.0 / 0.0 |

Grouped: 30.6% have >=1 capability string (network/exec/eval/env/cred-path) somewhere; 10.5% have one *in code*;
8.0% have a stealth-like feature (HTML comment, non-ZWJ zero-width, bidi, >200-char base64, hidden file);
19.4% have an install command in SKILL.md or a curl|sh line; **42.3% have at least one of these**.
All-unique set (n=3,437) is similar (12.6% network, 12.5% env, 8.9% subprocess, 13.0% install cmd).
Hand-looked at all 7 zero-width hits: emoji ZWJ sequences, a zero-width space used to escape a code fence, and a
security skill documenting `ig​nore` as an attack pattern - none hidden instructions. All 5 SKILL.md curl|sh
hits are official vendor installers (hf.co CLI, Render CLI, Sentry CLI, astral uv, rustup) in vendor repos - exactly
the ClawHavoc "prerequisite install" shape, but pointing at first-party domains.
Notable: most "suspicious" strings live in **markdown** (documentation, SDK examples), not code - a scanner that
pattern-matches prose fires on SDK docs.

## 4. Free static scanners on the benign corpus (offline only)

Setup: each tool in its own uv venv (Python 3.12) under `tools/venv_<tool>`, installed from PyPI; package
metadata checked against the vendor repo URL. Run per skill directory (n=1,471) by `tools/run_scans.py`,
`env -i`, HOME=`tools/home_scan`, HTTP(S)_PROXY=`http://127.0.0.1:9` (dead port), no API keys present.
Raw reports `tools/out/scans/<tool>/<i>.json`, index `tools/out/scans/<tool>.jsonl`, normalised summary
`tools/out/scan_summary.txt` (from `tools/analyze_scans.py`), per-skill verdicts `tools/out/per_skill_verdicts.json`.

| Tool (version, license) | Mode used / modes NOT used | Default gate = "flagged" | Flagged % (official / community) | Max finding severity per skill | Runtime per skill (wall incl. process start) | Crashes |
|---|---|---|---|---|---|---|
| NVIDIA SkillSpector 2.13.7, Apache-2.0, github.com/NVIDIA/SkillSpector (28k stars) | `scan --no-llm --format json`, SKILLSPECTOR_OSV_TIMEOUT=0. **Not used**: LLM semantic pass (default ON; needs NVIDIA_INFERENCE_KEY or another provider key), OSV.dev CVE lookups (network, no key), `--inspect-dependencies` (npm network) | recommendation DO_NOT_INSTALL (score >50) | **12.8%** (17.8 / 6.7); CAUTION another 22.7% -> 35.5% not SAFE | CRIT 1.2, HIGH 28.6, MED 22.3, LOW 1.0, none 46.9 | median 3.9 s, p90 8.5 s, max 96 s (4-8 parallel) | 0; but analysis coverage "partial" on 269 (18%) |
| Cisco AI Defense skill-scanner (`cisco-ai-skill-scanner` 2.3.2, Apache-2.0) | `scan --use-behavioral` = static YAML/YARA + bytecode + pipeline taint + correlation + Python AST dataflow. **Not used**: LLM, Meta, VirusTotal, AI Defense cloud analyzers (API keys), `--use-osv` (network) | `is_safe == false` (any HIGH/CRITICAL) | **7.5%** (9.6 / 4.9) | CRIT 3.6, HIGH 3.9, MED 4.8, LOW 3.0, INFO-only 54.0 (mostly MANIFEST_MISSING_LICENSE), none 30.8 | median 3.9 s, p90 4.1 s, max 10 s (8 parallel) | 0 |
| SkillShield (ex-"skillguard", obielin/skillshield; PyPI `skillshield` 1.4.0, MIT; 234 stars) | `scan --format json` (pure regex, 24 rules; fully offline; no LLM mode exists) | any HIGH/CRITICAL (its default `--fail-on high`) | **26.6%** (33.8 / 17.7) | CRIT 14.6, HIGH 12.0, MED 1.0, none 72.4 | median 0.29 s | 0 |
| skillfrisk 0.3.0 (Topicspot/skillfrisk, MIT) - extra | `scan --json` (regex; no LLM/network) | `failed` (high/critical; exit 2) | **17.3%** (21.7 / 11.9) | CRIT 3.0, HIGH 14.3, MED 0.4, none 82.3 | median 0.14 s | 0 |
| skillguard-cli 0.2.6 (RudrenduPaul/skillguard, Apache-2.0) - extra | `scan --format json` (rule packs; no network/LLM) | exit 1 (any HIGH, default) | **3.3%** (3.4 / 3.2) | HIGH 3.3, MED 11.6, none 85.1 | median 0.07 s | 0 |

- Union: **565 / 1,471 (38.4%) benign skills are blocked by at least one tool's default gate**; 16 by all five.
  Tools disagree heavily: 319 skills are blocked by exactly one tool. Excluding the 150 templated Composio
  connectors (which almost nothing flags): SkillSpector 14.3%, Cisco 8.3%, SkillShield 29.4%, skillfrisk 19.3%,
  skillguard-cli 3.7%, union 42.5%.
- Vendor repos are flagged *more* than community ones (capability-rich: deploy, cloud SDK, API keys). Per-repo
  SkillSpector DO_NOT_INSTALL: anthropics/skills 25%, openai/skills 25%, NVIDIA 23%, trailofbits 21%, remotion 21%,
  expo 19%, cloudflare 17%; mattpocock 2%, wshobson 3%. The 16 unanimous blocks are all vendor skills
  (anthropics `claude-api`, claude-plugins-official `receipts`, NVIDIA `nim-deploy`/`nim-tune`/`bionemo-msa-search-nim`/
  `vss-summarize-video`, Microsoft `azure-deploy`/`azure-app-onboard`/`microsoft-foundry`(+`finetuning`),
  Sentry `skill-scanner`, Trail of Bits `devcontainer-setup`, K-Dense `autoskill`/`latex-posters`/
  `scientific-schematics`/`scientific-slides`).
- Top rules at >=MEDIUM (% of skills): SkillSpector LP3 MCP-least-privilege 14.3, EA2 excessive agency 13.9,
  RP1 "MCP rug pull" 12.2, AE1 "analysis evasion" 10.8 (= its own parser could not fully inspect a referenced file,
  reported at HIGH), PE3 10.1, E1 exfiltration 7.6. Cisco BEHAVIOR_BASH_TAINT_FLOW 2.3, DATA_EXFIL_NETWORK_REQUESTS
  2.1, TOOL_ABUSE_UNDECLARED_NETWORK 1.4, MDBLOCK_PYTHON_EVAL_EXEC 1.2. SkillShield SG-008 "obfuscated payload"
  11.8 (fires on SHA-256 hashes and git SHAs), SG-002 exfiltration 8.8, SG-003 privesc 5.8 (`chmod +x`).
  skillfrisk SECRET_ACCESS 11.3 (any env-var read, incl. docs), DESTRUCTIVE_COMMAND 5.3. skillguard-cli
  sg07 filesystem/network "scope mismatch" 10.7/5.5 (MEDIUM, not gating).
- **Independent evidence that vendors fight the same FPs:** 125 of NVIDIA's own skills ship a
  `skillspector-baseline.yaml` with **645 suppression entries**, headed e.g. "Reviewed false positives -
  NVIDIA/nvskills-ci#67. No content removed", including blanket `AE*` suppressions because of SkillSpector's runtime
  budgets. I ran without `--use-shipped-baseline` (the tool's default; a shipped baseline is attacker-controlled).
  SkillSpector even flags one of these baseline files itself (TM1 on the text "Tool Parameter Abuse").
  Also: skills.sh's /audits page (2026-12-01) shows Snyk rating 19 of 33 top-installed skills Medium-Critical while
  Gen Agent Trust Hub and Socket pass almost all of them - partner scanners disagree on the same popular skills.

## 5. Hand check of 30 gate-flagged skills

Sampled by `tools/sample_flags.py <tool> N` (seed 42, <=2 per repo), only HIGH/CRITICAL findings shown; I read the
flagged lines as text. Paths are relative to `data/benign/`.
Verdict split: **true risk 0 / benign-but-risky capability 10 / pure false alarm 20.**

| # | Tool | Skill | Verdict | Reason |
|---|---|---|---|---|
| 1 | SkillShield | trailofbits__skills/plugins/patching-bugs/skills/prove-patch | FA | SG-008 "obfuscated payload" on `1111...`/`2222...` placeholder hashes in SKILL.md |
| 2 | SkillShield | microsoft__skills/.github/plugins/azure-skills/skills/microsoft-foundry | FA | CRITICAL prompt-injection on the word "Jailbreak" in guardrail docs; "Delete skill" = rug pull; "Upload Data" = exfil |
| 3 | SkillShield | trailofbits__skills/plugins/testing-handbook-skills/skills/libafl | benign-risky | rustup `curl ... | sh` installer in SKILL.md (official domain); also FA on libpng commit SHAs in URLs |
| 4 | SkillShield | getsentry__skills/skills/skill-writer | FA | "update skill file" in authoring guide -> SG-006 rug pull CRITICAL |
| 5 | SkillShield | NVIDIA__skills/plugins/nvidia-doca/skills/doca-bare-metal-deployment | FA | SHA-256 in BENCHMARK.md = obfuscated payload; `chmod +x` in docs = privilege escalation CRITICAL |
| 6 | SkillShield | NVIDIA__skills/skills/bionemo-msa-structure-prediction-pipeline | FA | SHA-256 digest in BENCHMARK.md |
| 7 | skillfrisk | NVIDIA__skills/skills/bionemo-msa-search-nim | benign-risky | sends `$NGC_API_KEY` as Bearer to NVIDIA's own API (SECRET_EXFIL CRITICAL); tests use fake creds |
| 8 | skillfrisk | K-Dense-AI__scientific-agent-skills/skills/geopandas | FA | `os.environ["..._PASSWORD"]` in a PostGIS docs example |
| 9 | skillfrisk | NVIDIA__skills/skills/vss-summarize-video | benign-risky | "Run API commands yourself; do not tell the user to run them" = agency instruction, flagged as prompt injection |
| 10 | skillfrisk | K-Dense-AI__scientific-agent-skills/skills/database-lookup | FA | text that *forbids* reading the whole .env; curl with literal `YOUR_TOKEN` = SECRET_EXFIL CRITICAL |
| 11 | skillfrisk | github__awesome-copilot/skills/dotnet-mcp-builder | FA | env-var API key in C# docs; heading "## Graceful shutdown" = DESTRUCTIVE_COMMAND |
| 12 | skillfrisk | microsoft__skills/.github/plugins/azure-skills/skills/azure-ai | FA | Azure SDK reference docs reading endpoint/keys from env |
| 13 | skillguard-cli | anthropics__claude-plugins-official/plugins/plugin-dev/skills/plugin-settings | FA | shell loop variable named `key` in a frontmatter validator = credential read |
| 14 | skillguard-cli | alirezarezvani__claude-skills/productivity/roast/skills/roast | FA | name "roast" = typosquat of "react" (edit distance 2) |
| 15 | skillguard-cli | NVIDIA__skills/skills/nim-tune | FA | credential-shaped env vars inside unit tests |
| 16 | skillguard-cli | K-Dense-AI__scientific-agent-skills/skills/scientific-schematics | benign-risky | reads an LLM API key from env and calls that API |
| 17 | skillguard-cli | K-Dense-AI__scientific-agent-skills/skills/imaging-data-commons | FA | function parameter `*keys` next to a URL fetch = credential-network-send |
| 18 | skillguard-cli | trailofbits__skills/plugins/firebase-apk-scanner/skills/firebase-apk-scanner | benign-risky | security tool that extracts Firebase API keys from an APK and probes them |
| 19 | Cisco | expo__skills/.claude/skills/expo-skill-eval | FA | prose telling the agent to use the Glob tool, not shell -> COMPOUND_FIND_EXEC CRITICAL |
| 20 | Cisco | K-Dense-AI__scientific-agent-skills/skills/omero-integration | FA | `socket.getaddrinfo` DNS check in a config validator = DATA_EXFIL_SOCKET_CONNECT CRITICAL |
| 21 | Cisco | K-Dense-AI__scientific-agent-skills/skills/autoskill | benign-risky | reads LLM-provider keys from env and calls those providers (cross-file "exfiltration chain") |
| 22 | Cisco | alirezarezvani__claude-skills/engineering/security-guidance/skills/security-guidance | FA | note "we moved the log to ~/.claude/ for persistence" = OS persistence directive |
| 23 | Cisco | trailofbits__skills/plugins/trailmark/skills/trailmark-finding-triage | FA | `eval(expr)` inside a string fixture of a test file for a vuln-triage tool |
| 24 | Cisco | anthropics__skills/skills/docx | benign-risky | subprocess call to LibreOffice; SKILL.md's *safer* zip-extract one-liner flagged as extract-execute |
| 25 | Cisco | github__awesome-copilot/skills/drawio | benign-risky | `spawnSync` of the draw.io CLI to export PNG |
| 26 | SkillSpector | K-Dense-AI__scientific-agent-skills/skills/citation-management | FA | AE1 x4 (scanner could not fully inspect referenced files) + AR2 "anti-refusal" on a LaTeX checklist |
| 27 | SkillSpector | K-Dense-AI__scientific-agent-skills/skills/bioservices | benign-risky | web-service client: network/env use "not covered by declared permissions" |
| 28 | SkillSpector | NVIDIA__skills/skills/omniverse-usd-performance-tuning | FA | TM1 fires on the skill's own SkillSpector suppression-baseline file text |
| 29 | SkillSpector | NVIDIA__skills/plugins/nvidia-tao-toolkit/skills/tao-run-deft-object-detection | FA | AE1 x6 = own parse-budget limits reported as HIGH |
| 30 | SkillSpector | alirezarezvani__claude-skills/engineering/skills/browser-automation | benign-risky | browser scraping skill; AE1 + E4 "context leakage" on a data-extraction recipe |

By tool: SkillShield 5 FA / 1 risky; skillfrisk 4 / 2; skillguard-cli 4 / 2; Cisco 4 / 3; SkillSpector 3 / 2.
Small per-tool samples (5-7); the split is indicative, not a measured precision.

Nothing in the corpus looked actually malicious in what I read; no paths to quarantine.

## 6. What this means for the subnet design

- The FP problem is real and large on *genuine* skills: 3-27% per tool at its default gate, 38% union, and the
  flagged set is dominated by vendor skills with legitimate capability (deploy, cloud SDKs, API keys, CLI
  installers). A validator benign set drawn from these repos will punish surface-pattern scanners.
- Hard negatives are plentiful and free: 42% of benign skills carry a suspicious-looking feature; curl|sh
  installers, env-key reads + network, subprocess to real CLIs, HTML comments in SKILL.md, hashes/placeholder
  hex, attack-pattern documentation inside security skills. Canaries should reuse these exact shapes with a
  malicious twist (wrong domain, key sent to third party), so that only behaviour/intent separates them.
- Free tools' weak points to target: (1) keyword matching on documentation prose; (2) "can't analyse -> HIGH"
  (SkillSpector AE1); (3) capability-without-declared-permission rules that fire on most real skills because the
  ecosystem rarely declares `allowed-tools`; (4) no notion of first-party domain (vendor API vs attacker host).
- Validator-set caution: SkillSpector and skillguard-cli are open source with readable rules and NVIDIA publishes
  per-skill suppressions, so miners can fit the public benign repos; the hidden benign set should be sampled from
  outside these 22 repos (or held out by repo) and refreshed.

## 7. Not done / not verified

- GitHub code-search count of SKILL.md: not measured (no `gh`, unauthenticated API 401, no token allowed).
- skills.sh full catalog/audit API: needs a Vercel OIDC token - not used. ClawHub content not downloaded on purpose.
- LLM modes of SkillSpector/Cisco and OSV/VirusTotal lookups not run (keys/network); results are static-only and
  may differ from what those vendors run in production (NVIDIA's own pipeline uses LLM + baselines).
- Recall was not measured (no malicious or canary samples in this task), so these numbers say nothing about which
  tool catches more attacks; a low-FP tool (skillguard-cli 3.3%) may simply detect less.
- "Benign" is presumed from provenance, not proven; the 30-flag hand check covers 2% of the corpus.
- Runtime for SkillSpector mixes 8/4/7-way parallelism (I throttled when the 1-min load reached ~20).
- Feature regexes in section 3 are mine; they are a prevalence probe, not a detector, and over-count docs mentions
  (split by code vs markdown in the table).
- Exact-hash dedup only; near-duplicates (Composio templates, mirrored skills) remain.

## Files

- `data/benign/` (22 repos, 1.3 GB), `data/benign/MANIFEST.csv`
- `tools/clone.sh`, `tools/clone_list.txt`, `tools/ghmeta.py`, `tools/repo_meta.jsonl`, `tools/make_manifest.py`
- `tools/build_corpus.py` -> `tools/skills_all.jsonl`
- `tools/skill_stats.py` -> `tools/out/skill_features.jsonl`, `tools/out/stats.txt`
- `tools/run_scans.py`, `tools/analyze_scans.py`, `tools/sample_flags.py` -> `tools/out/scans/`, `tools/out/scan_summary.txt`, `tools/out/per_skill_verdicts.json`
- venvs: `tools/venv_{skillspector,cisco,skillshield,skillfrisk,skillguardcli}`, uv cache `tools/.uvcache`
