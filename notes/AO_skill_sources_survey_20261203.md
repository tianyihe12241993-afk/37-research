# AO. Free agent-skill sources: survey (2026-12-03, 13:06–13:30Z)

A count of free public agent skills (folders with a SKILL.md) and where they live. Nothing was bulk-downloaded: GitHub repos were cloned without file contents (trees only), and directories were read through their public pages, robots.txt and sitemaps. ClawHub was not contacted.

Files:
- `tools/sources/candidates.csv`: one row per candidate repo (400 rows).
- Scripts in `tools/sources/`: `gh_search.py` (repo search), `count_skills.py` (clone + count), `gh_meta_batch.py` (metadata), `count_sitemap.py`, `build_candidates.py` (merge + flags + totals).
- Raw inputs in `tools/sources/`: `search_raw.jsonl` + `search_totals.json`, `counts.jsonl`, `skill_blobs.tsv` (repo, git blob id, path of every SKILL.md), `our22_blobs.tsv`, `skillssh_sitemap_repos.tsv` (10,084 repos), `anthropic_marketplace_repos.tsv` (2,113 + 226 repos), `awesome_links.tsv` (865 repos from 8 awesome lists).
- Tree-only clones: `data/survey/<owner>__<repo>` (119 MB, git-ignored).

## How the 400 candidates were chosen

I stopped at the 400-repo cap, after about 20 minutes. The candidates came from four pools, in this order:

| pool | where it came from | repos taken | SKILL.md found | repos with 0 |
|---|---|---|---|---|
| skills.sh sitemap | every repo with 20 or more skills among the 20,000 skill pages in the sitemap | 242 | 32,993 | 2 (both clones failed: repo gone or private) |
| GitHub search | the 125 highest-starred non-fork repos from the union of 21 searches (4,417 distinct repos), excluding repos already taken; the lowest has 39,555 stars | 125 | 1,931 | 34 |
| awesome lists | repos linked from 2 or more of 8 awesome-list READMEs (143 such repos) and in neither of the first two pools (63); 30 of those 63 taken | 30 | 1,414 | 3 (2 clone failures, including a non-repo `user-attachments/assets` link) |
| Anthropic and OpenAI marketplaces | `anthropics/claude-plugins-community`, `knowledge-work-plugins`, `claude-for-legal`, `claude-code`, `openai/plugins` | 5 | 976 | 1 (`anthropics/claude-code`) |

The GitHub-search pool returned few skills, because very high-starred repos are mostly products that ship a handful of skills. The skills.sh pool is the productive one.

## Totals by tier (out of the 400 candidates)

Tier rules (my judgement, recorded per row in the CSV):
- **A**: an organisation account belonging to the vendor or a well-known company or project, publishing skills for its own product. I curated this list by hand; it is in `VENDOR_A` in `build_candidates.py`.
- **B**: not tier A, not a fork, and 200 or more stars.
- **C**: everything else.

"Real maintainer" was not checked. The 4 clone failures have no tier.

| tier | repos | repos with ≥1 SKILL.md | SKILL.md paths | distinct SKILL.md files (by git blob id) | repos not in our 22 | their SKILL.md paths | their distinct files not already in our corpus |
|---|---|---|---|---|---|---|---|
| A | 109 | 108 | 7,087 | 6,444 | 98 | 5,568 | 4,936 |
| B | 229 | 194 | 25,710 | 17,600 | 223 | 23,927 | 15,834 |
| C | 58 | 58 | 4,114 | 3,179 | 58 | 4,114 | 3,153 |
| failed | 4 | 0 | 0 | 0 | 4 | 0 | 0 |
| **all** | **400** | **360** | **36,911** | **27,012** | **383** | **33,609** | **23,760** |

How to read the totals:
- **Distinct** means byte-identical SKILL.md content, compared by git blob id read from the tree. No file bodies were downloaded.
- **"Not already in our corpus"** subtracts the blob ids of the 3,502 SKILL.md files in our 22 local clones (`data/benign`, hashed with `git hash-object`).
- **Our 22 clones date from 12-01.** A skill edited since then counts as new, so the "new" column is an upper bound on truly new skills.
- **One repo dominates.** `sickn33/agentic-awesome-skills` has 10,291 SKILL.md paths but only 3,538 distinct files: it holds the same skills under `plugins/agentic-awesome-skills` and `plugins/agentic-awesome-skills-claude`. Without it, new distinct files drop from 23,760 to 20,222.
- **Excluding everything flagged** (the next section) leaves 346 repos, 18,702 paths and 17,131 new distinct files.
- **Compared with what we have:** today's corpus is 3,502 folders, or 1,471 after dedup and the per-repo cap. These 400 repos would add roughly 17k–24k distinct SKILL.md files before any per-repo cap.

Repo facts, out of the 400:
- Licenses: 202 MIT, 69 Apache-2.0, 44 with no license file, 26 NOASSERTION, 7 AGPL-3.0, 4 GPL-3.0, 3 BSD-3-Clause, and 1 each of CC-BY-SA-4.0, ISC and MPL-2.0. These cover the 360 repos with skills.
- Owner type: 218 organisations, 178 users, 4 unknown (clone failures).
- 314 repos were pushed in the last 30 days.

## Top 30 repos by SKILL.md count (out of the 400)

| # | repo | SKILL.md | distinct SKILL.md blobs | tier | stars | last push | license | owner type | already in our 22 | flags |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sickn33/agentic-awesome-skills | 10291 | 3538 | B | 50774 | 2026-12-02 | MIT | User | no | aggregator-like_desc |
| 2 | affaan-m/ecc | 1089 | 944 | B | 315616 | 2026-12-01 | MIT | User | no |  |
| 3 | davila7/claude-code-templates | 931 | 922 | B | 34744 | 2026-12-03 | MIT | User | no | names>=50%_seen_in_other_repos |
| 4 | composiohq/awesome-claude-skills | 864 | 864 | B | 80909 | 2026-09-18 | none | Organization | yes | aggregator-like_desc |
| 5 | backtrue/thinkwithblack-skill | 744 | 737 | B | 283 | 2026-12-01 | MIT | User | no |  |
| 6 | nvidia/skills | 702 | 630 | A | 4318 | 2026-12-03 | Apache-2.0 | Organization | yes |  |
| 7 | nexu-io/open-design | 562 | 474 | B | 110842 | 2026-12-03 | Apache-2.0 | Organization | no |  |
| 8 | openai/plugins | 541 | 541 | A | 8539 | 2026-11-18 | none | Organization | no |  |
| 9 | alirezarezvani/claude-skills | 502 | 474 | B | 30857 | 2026-12-03 | MIT | User | yes |  |
| 10 | reason-machines/trending-skills | 496 | 496 | C | 99 | 2026-10-09 | none | Organization | no |  |
| 11 | github/awesome-copilot | 487 | 487 | A | 41806 | 2026-12-03 | MIT | Organization | yes | aggregator-like_desc |
| 12 | forcedotcom/sf-skills | 441 | 275 | A | 1204 | 2026-11-27 | Apache-2.0 | Organization | no | aggregator-like_desc |
| 13 | ruvnet/ruflo | 403 | 375 | B | 82815 | 2026-12-03 | MIT | User | no |  |
| 14 | thedaviddias/Front-End-Checklist | 393 | 392 | B | 74915 | 2026-10-31 | MIT | User | no |  |
| 15 | KalarisLabs/research-agent-skills | 283 | 283 | B | 228 | 2026-11-28 | NOASSERTION | Organization | no | names>=50%_seen_in_other_repos |
| 16 | mindrally/skills | 265 | 265 | B | 325 | 2026-10-08 | Apache-2.0 | Organization | no |  |
| 17 | aladicf/better-web-ui | 264 | 264 | C | 73 | 2026-11-18 | NOASSERTION | User | no |  |
| 18 | aj-geddes/useful-ai-prompts | 259 | 259 | B | 398 | 2026-03-04 | MIT | User | no | aggregator-like_desc |
| 19 | anthropics/knowledge-work-plugins | 252 | 252 | A | 37563 | 2026-12-03 | Apache-2.0 | Organization | no |  |
| 20 | educlopez/ui-craft | 246 | 62 | B | 498 | 2026-12-01 | MIT | User | no |  |
| 21 | mengto/skills | 245 | 245 | B | 9011 | 2026-12-02 | MIT | User | no |  |
| 22 | aws/agent-toolkit-for-aws | 233 | 183 | A | 3753 | 2026-12-03 | Apache-2.0 | Organization | no |  |
| 23 | google/skills | 229 | 222 | A | 25516 | 2026-12-03 | Apache-2.0 | Organization | no |  |
| 24 | deanpeters/product-manager-skills | 215 | 148 | B | 8236 | 2026-11-13 | NOASSERTION | User | no |  |
| 25 | pproenca/dot-skills | 211 | 210 | B | 231 | 2026-08-15 | MIT | User | no |  |
| 26 | huaweicloud/huaweicloud-skills | 209 | 209 | A | 59 | 2026-12-03 | MIT | Organization | no |  |
| 27 | neolabhq/context-engineering-kit | 204 | 110 | B | 1871 | 2026-08-26 | GPL-3.0 | Organization | no |  |
| 28 | wondelai/skills | 199 | 66 | B | 2853 | 2026-11-30 | MIT | Organization | no |  |
| 29 | wanshuiyin/auto-claude-code-research-in-sleep | 197 | 190 | B | 20367 | 2026-12-02 | MIT | User | no |  |
| 30 | scenario-labs/skills | 192 | 192 | B | 4614 | 2026-12-02 | MIT | Organization | no |  |

## Suspected mirrors and aggregators

The `mirror_flags` column in the CSV marks 41 of the 400 repos. The flags are heuristics.

- **Exact copies** (`copies>=50%_of_blobs_from_bigger_repo`): at least half of the repo's SKILL.md blobs also appear in a candidate with more stars. "Bigger" is used only as a proxy for "original". Examples:
  - 10 `*/superpowers` repos with 86–97 skills each: `beltsh`, `qu-skills`, `101-skills`, `bankai-skills`, `its-a-skill-issue`, `magentosh`, `skills-shell`, `whytryharder`, `halt-catch-fire` (two repos, including `mutiny`). They are copies of `obra/superpowers` / `inference-sh/skills`, and all are tier C.
  - `softaworks/agent-toolkit`, `backnotprop/pstack`, `timschoch/mattpocock-skills`, `runcomfy-com/skills`, `doany-ai/skills`, `can1357/oh-my-pi`, `binance/binance-skills-hub`.
- **Forks**: 5 repos are GitHub forks: `bankai-skills/superpowers`, `magentosh/superpowers`, `halt-catch-fire/mutiny`, `skills-101/superpowers` (→ `inference-sh/skills`) and `timschoch/mattpocock-skills`. skills.sh lists forks, so its repo counts are inflated.
- **Already in our corpus** (`blobs>=50%_in_our22`): `microsoft/azure-skills` (93 skills; 100% of its blobs are already in our `microsoft/skills` clone).
- **Name overlap** (`names>=50%_seen_in_other_repos`): repos with 50 or more skills where at least half of the skill folder names also occur in another candidate or in our 22. This is weak evidence, because generic names (`pdf`, `code-review`) collide. Examples:
  - `davila7/claude-code-templates` (931 skills, 0.71)
  - `KalarisLabs/research-agent-skills` (0.75)
  - `inference-sh/skills` (1.0)
  - `elementalsouls/claude-bughunter` (0.96)
  - `michael-denyer/pstack-claude` (0.99)
  - `cursor/plugins` (0.70)
  - `orchestra-research/ai-research-skills` (0.63)
  - `coreyhaines31/marketingskills` (0.70)
  - `ruvnet/RuView`, `yeachan-heo/oh-my-claudecode`
- **Aggregator-like description** (100 or more skills plus "awesome", "curated", "aggregat", "mirror" or "N,NNN+" in the name or description):
  - `sickn33/agentic-awesome-skills`, `aj-geddes/useful-ai-prompts`, `bobmatnyc/claude-mpm-skills`, `claude-office-skills/skills`, `mohitmishra786/low-level-dev-skills`, `yaklang/hack-skills`.
  - The flag also fired on `forcedotcom/sf-skills` ("curated collection") and on our own `ComposioHQ/awesome-claude-skills`, `github/awesome-copilot` and `K-Dense-AI`. Those are false alarms or known cases.
- **Overlap of unflagged big repos with our 22 is low.** By skill folder name, most of the top 30 share under 15% of names with our 22 repos (column `name_overlap_our22`). By blob id they share 0–3%. The large community repos are therefore mostly new material, not copies of what we hold.

## Directories and marketplaces

| directory | URL | what it lists (claimed or measured) | entries point to GitHub? | public listing endpoint | terms / robots on automated access |
|---|---|---|---|---|---|
| skills.sh (Vercel) | https://skills.sh | Leaderboard tab shows "All Time (1,632,862)"; a third-party page reads this as the skill count. The **sitemap** exposes 20,000 skill pages from 2,263 repos and 10,084 owner/repo pages (8,010 owners); I measured these. | Yes: every sitemap repo is an `owner/repo` GitHub path (0 non-GitHub domains in the sitemap). Some entries are "well-known" domains per the API docs. It is a **discovery list**. | `/api/v1/*` returns **401** without a Vercel OIDC token (probed once). `/api/search` answered without auth, but robots.txt disallows `/api/` and `/search`, so I did not use it further. The sitemap is allowed. | Terms: "Programmatic abuse, scraping that bypasses the rate limit ... may result in IP-level blocks"; "Reasonable use, including caching results ..., is encouraged". The API also returns file contents and partner audits (Snyk, Socket and others), but only with auth. |
| Anthropic `claude-plugins-official` | github.com/anthropics/claude-plugins-official | 316 plugins in `marketplace.json`; 226 external GitHub repos (from our local clone) | Mostly yes (162 url + 98 git-subdir sources) | the file itself (git) | GitHub repo; normal git access |
| Anthropic `claude-plugins-community` | github.com/anthropics/claude-plugins-community | **2,280 plugins → 2,113 distinct external GitHub repos**. The repo itself holds only 32 SKILL.md. | Yes (1,876 url + 397 git-subdir). **Discovery list**, a large one, and not yet in our 22. | `.claude-plugin/marketplace.json` via git | GitHub repo |
| Anthropic other repos | `knowledge-work-plugins` (252), `claude-for-legal` (151), `financial-services` (112) | Hosted content (counts are SKILL.md) | No, content is in-repo | git | GitHub |
| claude.com/plugins | https://claude.com/plugins | Page text: "Claude Code 585 plugins" | Plugins come from the marketplaces above | none found | not checked |
| OpenAI `openai/skills` | github.com/openai/skills | 44 SKILL.md (already in our 22) | in-repo | git | GitHub |
| OpenAI `openai/plugins` | github.com/openai/plugins | **541 SKILL.md**, not in our 22 | in-repo | git | GitHub. A web search snippet says `openai/skills` is deprecated in favour of the plugins repo; I did not confirm this. |
| SkillsMP | https://skillsmp.com | Homepage: "4,430,718 Collected SKILL"; llms.txt: "≈4M Agent Skills" | Yes ("creator = GitHub login"); a **discovery index** of GitHub | `/api/v1/skills/search`: anonymous 50 requests/day and 10/min, keyword search only; key needs sign-up | Terms: "You may not scrape or systematically download large portions of the website". robots disallows `/api/` and `/download/`. **Not usable for bulk.** |
| Skills Directory | https://www.skillsdirectory.com | "824,539 indexed skills" (homepage) | Yes: "indexes publicly available agent skills, mostly from public GitHub repositories" | none public (robots disallows `/api/`) | Terms: "Don't scrape the site in bulk" |
| Claude Skills Hub | https://claudeskills.info | "42,828+ Skills collected" | Yes: every item has `source.repo` on GitHub; a discovery list | Read-only JSON `/api/v1/search`, `/items`, `/meta` (documented in llms.txt; CORS \*) | robots disallows `/api` for generic agents and allows `/api/v1` only for named AI search agents. Terms: "Lawful automated access should respect published crawler controls". **Not used.** |
| mdskills.ai | https://www.mdskills.ai | "4,000+ free skill.md files, plugins, and MCP servers"; sitemap has about 750 `/skills/` pages per language | Mixed (not checked per entry) | robots disallows `/api/` | Terms: "Scrape or collect data from the site without permission" is prohibited |
| mcpservers.org Agent Skills | https://mcpservers.org/agent-skills | Per-vendor counts on the page (Anthropic 575, Microsoft 869, OpenAI 450, GitHub 515 ...); no total read | Yes (vendor GitHub repos) | robots disallows `/api/` | terms not read |
| agent-skill.co | https://agent-skill.co | Front end for the `heilcheng/awesome-agent-skills` list (290 repo links parsed) | Yes, a discovery list | the README on GitHub | none needed (GitHub) |
| tessl.io registry | https://tessl.io/registry | "Skills Registry"; no count found on the page | It has `registry/skills/github/<owner>/<repo>` URLs, so it indexes GitHub | not checked | robots allows all except `/sanity-api/` and `/studio/`; `/terms` returned 404 |
| ClawHub | https://clawhub.ai | 87,942 active skills (our 12-01 crawl) | Mostly hosted. About 2.1% are GitHub handoffs (104 of 5,000 selected). | Public list, version, download (see below) | Documented anon limits; `/terms` returned 404 |

Awesome lists parsed (README only, via raw.githubusercontent.com; each count is distinct GitHub repo links):

| list | repo links |
|---|---|
| `VoltAgent/awesome-agent-skills` | 414 |
| `heilcheng/awesome-agent-skills` | 290 |
| `hesreallyhim/awesome-claude-code` | 240 |
| `ComposioHQ/awesome-claude-skills` | 37 |
| `Prat011/awesome-llm-skills` | 28 |
| `travisvn/awesome-claude-skills` | 18 |
| `composio-community/awesome-codex-skills` | 14 |
| `VoltAgent/awesome-openclaw-skills` | 5 (it points to ClawHub, not GitHub) |
| **union** | **865** |

What this means for regular pulls:
- **skills.sh sitemap**: 10,084 repos, allowed by robots.txt.
- **`claude-plugins-community`**: 2,113 repos, plain git.
- **The awesome lists**: 865 repos, plain git.

All three are free discovery feeds for GitHub repos, which are then fetched with git. The commercial indexes (SkillsMP, Skills Directory, mdskills) forbid bulk scraping, and their contents are also GitHub copies.

GitHub search population, for scale. These are search totals, an upper bound on repos and not skills:
- topic:agent-skills 52,697; topic:claude-skills 19,622; topic:claude-code-plugin 18,972; topic:claude-skill 9,164; topic:agent-skill 8,051; topic:codex-skills 3,186; topic:claude-code-skills 3,138; topic:skill-md 2,951; topic:skills-sh 1,405.
- Search returns at most 1,000 per query, and I took at most 300 per query.

## ClawHub remainder (estimate only; nothing fetched)

Inputs: `data/clawhub/SUMMARY.md` and `API_NOTES.md`, plus `tools/clawhub/chttp.py` (`MIN_INTERVAL = 0.55` s).

**Size**, from 4,895 downloaded = 523 MB of skill text (107 KB per skill) or 696 MB all-in (142 KB per skill):

| scope | skills | skill text | all-in |
|---|---|---|---|
| all active | 87,942 | about 9.4 GB | about 12.5 GB |
| not yet held | 83,047 | about 8.9 GB | about 11.8 GB |

- **Caveat:** the sample is 80% newest skills plus 20% random older ones, so per-skill size may not hold for the older bulk.
- 29 files over 2 MB were skipped, and binaries were hashed, not stored; the same rules are assumed.

**Time:**
- Requests: 3 per skill (version detail, skill detail, ZIP) plus 446 list pages, or about 264k requests for all.
- At the crawler's own pace (0.55 s gap, under 2 requests/s): about 40 h for all 87,942, or about 38 h for the remainder.
- The documented anon limits (reads 3,000/min/IP, downloads 1,200/min/IP) allow far faster in theory, about 1–2 h, but nobody has tested that and it would be impolite.

**Daily new:**
- 7,319 first published in 60 days; the mean over 60 full days is 120.1 per day (range 16–338).
- That comes to about 360 requests per day, about 13 MB per day of text and about 3.5 min per day at 0.55 s.
- The rate is a lower bound, because removed or hidden skills are not listed.

**Not on ClawHub:**
- About 2.1% (104 of 5,000) are GitHub handoffs, roughly 1,830 of 87,942, and would need git.
- Malicious-blocked versions return 403 and are not in the list anyway.
- Downloads raise each skill's public download count by at most 1 per day per IP (`API_NOTES.md`).

## What I did not check or could not verify

- **Only 400 repos were counted.** That is out of 10,084 skills.sh repos, 2,113 community-marketplace repos, 865 awesome-list repos and 4,417 search hits; the pools overlap and I did not measure by how much, apart from the cross-counts in the table below.
- **Pools left uncounted:**
  - 9,842 skills.sh repos with fewer than 20 skills in the sitemap;
  - most of the 2,113 `claude-plugins-community` repos;
  - 33 more awesome-list repos with 2 or more mentions that were in no other pool (out of 143 with 2 or more mentions), and 722 with 1 mention;
  - search hits below 39,555 stars.
- **Pool overlap:**

| pool | how many of its repos are also listed on skills.sh |
|---|---|
| community-marketplace repos (2,113) | 198 |
| awesome-list repos (865) | 398 |
| search hits (4,417) | 1,280 |

- **The skills.sh skill count** (1,632,862) is the site's own label. The sitemap caps at 20,000 skills, so per-repo skills.sh counts beyond the top 20k are unknown.
- **Tier A is a hand list**, and "real maintainer" for tier B was not checked. Stars can be bought.
- **Counts are case-sensitive.** They are exact `SKILL.md` matches per the brief. `skill_md_ci` in `counts.jsonl` also counts `skill.md` in any case; the CSV uses only the exact count.
- **Mirror direction is a guess** (more stars = original). Name overlap is noisy.
- **"New vs our corpus"** uses exact blob ids, so near-duplicates and edited copies count as new. Our 22 clones are from 12-01.
- **Licenses** come from the GitHub API at repo level only. Per-skill licenses inside repos were not read; ComposioHQ is a known case with mixed licenses.
- **No skill content was read**, so benign or malicious status is unknown for every count here. Tier C, and B repos with aggregator flags, cannot be assumed benign.
- **Directory figures are as claimed:** SkillsMP 4.4M, Skills Directory 824k, Claude Skills Hub 42.8k and mdskills 4,000+ are each site's own homepage numbers. They were not reconciled or deduplicated, and all of them index GitHub, so they overlap heavily.
- **Terms not read:** claude.com/plugins, mcpservers.org and tessl. The ClawHub terms page returned 404.
- **Failed clones (4 of 400):** `serpdownloaders/skills`, `equinor/fusion-skills` and `jthack/threat-hunting-with-sigma-rules-skill` asked for credentials, so they are gone or private. The fourth, `user-attachments/assets`, is not a repo.
