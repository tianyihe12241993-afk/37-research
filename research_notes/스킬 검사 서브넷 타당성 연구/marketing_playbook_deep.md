# Marketing playbook, deep pass: filling the gaps for X and Facebook

Research date: 2026-12-01. This note follows `marketing_x_facebook.md` and does not repeat it. Read that note first.

Tags:
- **VERIFIED**: I read the primary page myself.
- **CLAIMED**: from a search snippet, a secondary outlet, or a page I could not open.
- **INFERENCE**: my own reasoning.

Pages that refused automated fetches (HTTP 403): help.x.com (automation rules, X limits, automated-account labels), business.x.com (ads policy), and developer.x.com (402). Where they matter I used docs.x.com, which X maintains and which mirrors the same rules, and I say so.

**Emission mechanism (correction carried forward).** Emissions follow the subnet's alpha price EMA share × (1 − MinerBurned), then a gate (`corrections_main_session.md`, source read). Taoflow / net-flow is not the rule. Marketing reaches emissions through one path only: people buy and stake alpha, which lifts the price EMA. Nothing below relies on the flow rule.

---

## Q1. X rules for a verdict reply bot

### Takeaway
The bot must be **summoned-only**, and since February 2026 the API enforces this itself:
- **The reply gate.** On self-serve pay-per-use access, the API rejects a reply unless the original post's author @mentioned the bot or quoted one of its posts.
- **Cost.** Replies to a summons are billed at $0.010, cheaper than an ordinary post ($0.015). Any post carrying a URL costs $0.20.
- **Labels.** The "Automated" profile label, an operator disclosure in the bio, and a link to a human-managed account are all mandatory.
- **What is forbidden.** Keyword-search replies and unsolicited @mentions.
- **Licensing risk.** Pay-per-use is licensed for "hobbyists, commercial prototyping, initial development, early-stage X product integrations". Use beyond that, or Commercial Use (by or for a business, or as part of a monetized product), requires an Enterprise plan. A bot run by a token-incentivized network could fall on the wrong side of that line.

### Cited Findings
**Replies and mentions**
- Pay-per-use API replies are gated: "Replies via the API are only permitted if the replying account has been explicitly summoned by the original post's author." This is met when the author @mentions the replying account or quotes one of its posts. Otherwise "the reply request will be rejected." The rule applies to self-serve (pay-per-use) customers, not Enterprise. — [docs.x.com Manage Posts integration guide](https://docs.x.com/x-api/posts/manage-tweets/integrate.md) VERIFIED (undated page)
- The rule reportedly took effect on 2026-02-23 — [OpenTweet, updated 2026-08-31](https://opentweet.io/how-to/fix-x-api-reply-restriction) CLAIMED. A second third party describes the same rule — [Vorp Labs](https://vorplabs.com/agent-tools/x-api) CLAIMED
- X's developer guidelines, Replies & Mentions table:
  - "App responds to @mentions asking for help": user-initiated request.
  - "App auto-replies to anyone mentioning a keyword": unsolicited interaction.
  - "App auto-replies to users who reply to your post": user engaged first, limit 1 reply.
  - "Utility app that unrolls threads when mentioned": user-initiated utility.
  - Reply rule in the automated-actions table: "Only if user engaged first. Max 1 reply per interaction." Post rule: "No unsolicited @mentions. No identical cross-posting."
  — [docs.x.com developer guidelines](https://docs.x.com/developer-guidelines.md) VERIFIED (undated)
- AI-generated replies: "AI-powered app generates and posts replies — No written approval needed—must follow all automation rules." Also: "Deploying AI-generated replies that break these rules is a violation, even if the content itself is helpful." and "X does not make policy exceptions for self-serve customers." — [docs.x.com developer guidelines](https://docs.x.com/developer-guidelines.md) VERIFIED. A search-engine summary of an older version said AI reply apps "require prior approval from X". The current page says the opposite — CLAIMED (older text)
- Developer Policy: "Always get a user's explicit consent before sending them automated replies or messages" and "Immediately respect user requests to opt-out of being contacted by you." — [docs.x.com developer policy](https://docs.x.com/developer-terms/policy) VERIFIED. The Help Center says keyword-search-only auto-replies are not permitted — [help.x.com automation rules](https://help.x.com/en/rules-and-policies/x-automation) CLAIMED (403; snippet)

**Labels for automated accounts**
- "All automated accounts using the X API must meet these requirements":
  - "Enable 'Automated' profile label"
  - "Disclose operator in bio" (example: "Automated account managed by Example Inc.")
  - "Wait for users to initiate interaction"
  - "Provide easy opt-out"
  - "Keep AI-generated replies within the automation rules"
  - "your bot must be associated with a human-managed account"
  - Don'ts: "Hide automated nature", "Send unsolicited DMs, replies, or @mentions", "Ignore 'stop' requests", "Post identical content across accounts", "Auto-like, bulk-like…"
  — [docs.x.com developer guidelines](https://docs.x.com/developer-guidelines.md) VERIFIED
- The Help Center calls automated-account labels a feature "in testing". Accounts reach it by invitation, and the label links the bot to its human-run manager account — [help.x.com automated account labels](https://help.x.com/en/using-x/automated-account-labels) CLAIMED (403; snippet)

**Rate limits**
- Rate-limits table:

  | Endpoint | Per app | Per user |
  |---|---|---|
  | POST /2/tweets | 10,000 / 24 h | 100 / 15 min |
  | GET /2/users/:id/mentions | 450 / 15 min | 300 / 15 min |
  | GET /2/tweets/search/recent | 450 / 15 min | 300 / 15 min |

  "Rate limits and billing are separate." — [docs.x.com rate limits](https://docs.x.com/x-api/fundamentals/rate-limits) VERIFIED
- The Manage Posts guide gives different figures: "200 requests per 15 minutes for the POST method" and "300 requests per 3 hours, including Posts created with either manage Posts or manage Retweets". — [docs.x.com integration guide](https://docs.x.com/x-api/posts/manage-tweets/integrate.md) VERIFIED. **The two official pages disagree.** Plan for the stricter combination: 100 per 15 min and 300 per 3 h per bot account, which is about 2,400 posts a day at most.
- Account-level limit: the English Help Center reportedly says "50 original posts and 200 replies per day for unverified accounts", down from 2,400 a day — [Engadget, 2026-05-18](https://www.engadget.com/2175771/x-accounts-are-limited-to-50-posts-and-200-replies-a-day/) VERIFIED (article read; the help page itself returned 403). Whether API replies count against the 200 is not stated.

**Pricing** — [docs.x.com pricing](https://docs.x.com/x-api/getting-started/pricing.md) VERIFIED (no effective date; "Prices are subject to change")

| Item | Price |
|---|---|
| Post create | $0.015 |
| **Post create (summoned)** | **$0.010** (the term is not defined on the page) |
| Post create with URL | $0.200 |
| Post read | $0.005 per resource |
| User read | $0.010 per resource |
| Owned reads (your own mentions, posts, followers) | $0.001 per resource |

- 3M post reads per monthly cycle cap.
- Everything is deduplicated within a 24-hour UTC window.
- New-user promo credits.
- Webhook events `post.reply.create` and `post.mention.create` cost $0.005 per event — [docs.x.com event pricing](https://docs.x.com/x-api/activity/event-pricing.md) CLAIMED (snippet)
- A reply that contains a URL reportedly bills at the $0.20 URL rate, and a self-reply is billed as a normal post — [OpenTweet](https://opentweet.io/how-to/fix-x-api-reply-restriction) CLAIMED

**License scope (new and material)**
- Pay-per-use agreement §III.L: plans "designed for hobbyists, commercial prototyping, initial development, early-stage X product integrations". Beyond that "you must apply (or already subscribe to) an Enterprise plan". §III.M applies the same requirement to use beyond those cases "or applications with a limited number of end-users". "Commercial Use" means use "(a) by or for a business (i.e. an entity whose primary purpose is to earn revenue through a product or service), or (b) as part of a product or service that is monetized (e.g., website advertising, licensing fees, in-app promotions, and sponsorships)". — [docs.x.com PPU agreement](https://docs.x.com/developer-terms/ppu-agreement.md) VERIFIED (undated)
- X replaced its $200 Basic plan with pay-per-use; "commercial uses still require the existing Enterprise plan" — [Open Terms Archive memo, 2026-04-28](https://opentermsarchive.org/en/memos/x-replaces-its-dollar200-entry-level-api-plan-with-a-pay-per-use-model/) VERIFIED (memo read)

### Inferences
- **Bot design that fits every rule above:**
  1. Trigger only on an @mention or quote, which is also the cheaper "summoned" rate.
  2. Send one reply per summons.
  3. Answer in text only: verdict, top finding, confidence, report ID. No URL, so no $0.20.
  4. Read mentions via owned reads at $0.001.
  5. Honour "stop".
  6. Set the Automated label, put "Automated account run by @<research-brand>" in the bio, and link it to the human-run research account.
- **Cost:** 1,000 verdicts ≈ 1,000 × $0.010, plus about 1,000 × $0.001–0.005 in reads, ≈ $11–15. That is lower than the $20–25 in the previous note, which used the non-summoned rate.
- **Volume ceiling:** about 300 replies per 3 hours per bot account (the stricter official figure). If the 200-replies-a-day account limit applies to API posts, an unverified bot is capped at 200 a day. Verifying the bot account probably lifts that; untested.
- **Biggest Q1 risk is licensing, not behaviour.** A free bot run by the research brand, with no ads or fees, plausibly fits "early-stage X product integration" with limited users. Two things could turn it into Commercial Use: an operator that is a business, or a bot that is "part of" a token-monetized product. Ask X developer support in writing before the bot launches. Keep the bot free, ad-free and token-free. Do not make it the subnet's product page.
- **Posting reports through the API costs $0.20 each** because they carry links. Post the weekly report by hand in the app (no API charge) and reserve the API for the bot.

### Gaps
- help.x.com automation rules, X limits and label pages returned 403. Their exact current wording comes from docs.x.com mirrors and snippets.
- Whether "Post create (summoned)" with a URL costs $0.010 or $0.20 is not stated on the pricing page.
- Whether API replies count toward the 200-replies-a-day account limit is not stated.
- Enterprise pricing and the threshold for "limited number of end-users" are not published.
- The automated-label test program's current eligibility (invite-only?) is unconfirmed.

## Q2. Growth case studies of security-research brands on X, 2024–2026

### Takeaway
No source publishes X metrics (views, follower deltas) for Socket, Koi, Aikido, Snyk, Wiz Research, Trail of Bits or vx-underground launch posts. The measurable outcome in every case is **press pickup and fundraising**, not X numbers. Five formats recur:
1. **The live incident page or post.** First to name an active compromise; Koi and Socket do this, and the trigger was often an X post.
2. **The named campaign with an "N of M" stat.** Covered in the previous note.
3. **The daily disclosure series.** Johann Rehberger's "Month of AI Bugs": one disclosure per day for a month.
4. **Original enumeration of an exposed system.** Wiz's DeepSeek leak; O'Reilly's Shodan scan and ClawdHub proof of concept.
5. **An amplifier link.** Simon Willison's blog and newsletter (35k+ subscribers) links novel agent-security research and names patterns ("lethal trifecta").

Short video demos are not documented as a growth driver for any of these brands.

### Cited Findings
**Wiz Research**
- On 2025-01-29 Wiz disclosed an unauthenticated DeepSeek ClickHouse database. Wiz said it informed DeepSeek, which locked the database down, and that it limited itself to enumeration. Coverage included Fortune, TechTarget, CyberScoop, SiliconANGLE, InfoQ, Engadget, CSO Online, TechRadar and Computer Weekly. Engadget embedded the Wiz X post naming it "DeepLeak". — [Fortune](https://fortune.com/2025/01/31/deepseek-sensitive-information-exposed-wiz-researchers/), [TechTarget](https://www.techtarget.com/cybersecurity/news/366618594/Wiz-reveals-DeepSeek-database-exposed-API-keys-chat-history), [Engadget](https://www.engadget.com/ai/security-researchers-found-a-big-hole-in-deepseeks-security-163536961.html) — CLAIMED (search listing; no view counts found)
- Analysts credit Wiz's threat-research PR, especially pickup by The Hacker News, as a cornerstone of its SEO and brand advantage — [Venture in Security](https://ventureinsecurity.net/p/the-wizard-of-cyber-what-is-behind), [gracker.ai case study](https://gracker.ai/case-studies/wiz) CLAIMED (third-party analysis)
- Simon Willison links Wiz Research work: a 2026-10-21 PHP security release with a Wiz disclosure timeline — [simonwillison.net ai-security-research tag](https://simonwillison.net/tags/ai-security-research/) VERIFIED

**Socket**
- The labs page says the threat team "publishes threat research every week" — [socket.dev/labs](https://www.socket.dev/labs) CLAIMED (snippet). A blog indexer counted 785 posts since 2022 — [plushcap](https://www.plushcap.com/companies/socket/blog) CLAIMED
- Site-wide "Active Supply Chain Attack" banners (for example, the node-ipc compromise) turn every blog page into a live-incident entry point — seen in socket.dev page titles in search results, CLAIMED
- At its Series C, Socket cited 500%+ ARR growth, alongside its research cadence — [Socket blog, Feross on TBPN](https://socket.dev/blog/feross-on-tbpn-socket-series-c) CLAIMED

**Koi**
- GlassWorm (first self-propagating VS Code/OpenVSX worm, October 2025) and "Sha1-Hulud: The Second Coming" (800+ npm packages) were run as live-update incident pages at koi.ai/incident/live-updates-…, which now 301 to paloaltonetworks.com — [Koi URL in search results](https://www.koi.ai/incident/live-updates-sha1-hulud-the-second-coming-hundred-npm-packages-compromised) (redirect VERIFIED by fetch; content CLAIMED); [Veracode on GlassWorm](https://www.veracode.com/blog/glassworm-vs-code-extension) CLAIMED

**Aikido**
- During the 2025-09-08 chalk/debug npm compromise, Aikido published details of a second compromised account (duckdb) — [Semgrep](https://semgrep.dev/blog/2025/chalk-debug-and-color-on-npm-compromised-in-new-supply-chain-attack) CLAIMED
- Aikido raised a $60M Series B at $1B in January 2026, citing 100,000+ teams, 5× revenue and nearly 3× customers year on year — [SiliconANGLE](https://siliconangle.com/2026/01/14/aikido-security-raises-60m-series-b-1b-valuation-unify-application-security/), [SecurityWeek](https://www.securityweek.com/aikido-security-raises-60-million-at-1-billion-valuation/) CLAIMED. No source attributes this growth to research posts.

**Snyk, Trail of Bits, vx-underground**
- Snyk: see the previous note (ToxicSkills).
- Trail of Bits: no data on its social strategy or audience was found.
- vx-underground: the only follower figure is 50.4k, from a third-party tracker dated October 2021 — [SpeakRJ](https://www.speakrj.com/audit/report/vxunderground/twitter) CLAIMED (stale). A mirror of its Telegram lists a May 2024 post with 114k likes — CLAIMED

**Formats that worked for independent researchers**
- **Daily series.** Johann Rehberger's "Month of AI Bugs" (August 2025) published one prompt-injection disclosure a day across ChatGPT/Codex, Claude Code, Anthropic's filesystem MCP, Cursor, Amp, Devin, OpenHands, Copilot and Jules. He published after vendors failed to fix within "a 90 or 120 day period". Willison amplified it as "The Summer of Johann". — [simonwillison.net, 2025-08-15](https://simonwillison.net/2025/Aug/15/the-summer-of-johann/) VERIFIED
- **Live disclosure during a hype peak.** Within about 48 hours of Clawdbot (later OpenClaw) going viral, SlowMist posted exposed gateways on X (2026-01-26). Jamieson O'Reilly scanned Shodan, then ran a benign ClawdHub supply-chain proof of concept that reached 16 developers in 7 countries within 8 hours, with downloads inflated past 4,000. VentureBeat rolled it up on 2026-01-29. — [VentureBeat](https://venturebeat.com/security/clawdbot-exploits-48-hours-what-broke) VERIFIED (no view counts in the article)
- An aggregator claims one Clawdbot security thread reached 1.4M views. The author and the post are unconfirmed — [webmatrices comment](https://webmatrices.com/comment/cmkwfvqox002ll504vylky8md) CLAIMED (weak)

**Simon Willison as amplifier**
- He coined or popularised "the lethal trifecta" (2025-06-16) and repeatedly links third-party agent-security research under it (Supabase MCP by General Analysis, Zenity on Cursor/Jira) — [lethal trifecta post](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/), [tag](https://simonwillison.net/tags/lethal-trifecta) CLAIMED (snippets)
- Recent "ai-security-research" links (September–November 2026) are mostly AI labs and security vendors (Anthropic Frontier Red Team, Wiz, Calif Research) plus independent researchers (Matthew Green) — [tag page](https://simonwillison.net/tags/ai-security-research/) VERIFIED
- His newsletter has over 35,000 subscribers — [simonw.substack.com](https://simonw.substack.com) CLAIMED (snippet). It had 640 subscribers in March 2023 — [weeknotes](https://simonwillison.net/2023/Mar/22/weeknotes/) CLAIMED

### Inferences
- **The live-incident format fits a weekly measurement subnet poorly.** We are not first to find malware, because registries and Koi/Socket are. Our proprietary asset is the **measurement**: per-family detection at 1% FPR, and which scanners missed what. The format to copy is Rehberger's **series**. For example, a "Scanner Miss of the Week" with one reproducible miss per post, each traceable to the public benchmark, appealing to Willison-type amplifiers who reward named patterns plus reproducible evidence.
- **Name a pattern, not just a number.** The lethal trifecta spread because it gave people a word. One coined term per attack family, defined on the methodology page, travels further than raw tables.
- **Enumeration posts drive press but carry legal and ethical risk.** Wiz and O'Reilly limited themselves to enumeration and notified the operator first. Copy that restraint.
- **Short video:** no evidence either way. Do not budget for it until text formats are tested.

### Gaps
- No impressions, follower-delta or click data for any named brand's X posts; X analytics are private.
- vx-underground, Trail of Bits and Aikido on X: current follower counts were not obtainable without login.
- Whether Socket's or Koi's live pages were driven by X or by press is unknown.

## Q3. How new Bittensor subnets launched on X, 2025–2026

### Takeaway
The observable launch sequence is:
1. Publish code or a bench miners can practise on (open-source mining stack, whitepaper) a week or two before on-chain mining goes live.
2. Announce on the team's X account, picked up by The TAO Daily.
3. Appear on ecosystem shows: OTF's Novelty Search (revived February 2026, reached E097 by late November), Revenue Search (Mark Creaser and Siam Kidd of DSV Fund), Ventura Labs.
4. Set the on-chain subnet identity, which Taostats renders.

Two amplifiers are not neutral:
- Ventura Labs has owned subnets since November 2025.
- Bitcast (SN93) pays X accounts in the top 150 of the Bittensor conversation to tweet.

I found **no data linking launch marketing to early stake or miner counts**. Registration now costs about 1,500 TAO (June 2026), so a P5 launch is a large, discrete bet.

### Cited Findings
**Launch sequence examples**
- Ditto SN118 (2026-06-18/19) open-sourced its agent and memory harness plus "DittoBench", a starter kit that runs the validator's scoring loop locally. It was announced from @heydittoai on X, with a target of "mining live by end of month". The TAO Daily covered it the next day. — [TAO Daily](https://taodaily.io/ditto-sn118-open-sources-its-mining-stack-ahead-of-launch/) VERIFIED
- Nodexo SN106 published a whitepaper on 2026-06-21 ahead of a 2026-06-23 mainnet — [TAO Daily listing](https://taodaily.io/category/tao-news/) CLAIMED

**Shows and podcasts**
- OTF's Novelty Search resumed with E067 (Chutes, SN64) announced around 2026-02-02 — [TAO Daily Novelty Search category / search snippet](https://taodaily.io/category/podcasts/novelty-search/) CLAIMED. The category page lists E097 (2026-11-28) and features on OpenRoboto (SN80), Cathedral (SN94), Zils (SN127) and 404-Gen (SN17) — [TAO Daily](https://taodaily.io/category/podcasts/novelty-search/) VERIFIED
- Revenue Search: Inside Bittensor, hosted by Mark Creaser and Siam Kidd (DSV Fund). Its "Subnet Session" episodes feature one subnet each (for example SN78 Vocence, SN91 Tensorprox, SN44 Score, SN65 TPN, SN113 Taonado). About 68 episodes. — [Apple Podcasts](https://podcasts.apple.com/us/podcast/revenue-search-inside-bittensor/id1826308613), [Audible](https://www.audible.com/podcast/Revenue-Search-Inside-Bittensor/B0FH8ZYF6Q) CLAIMED (directory snippets)
- Ventura Labs acquired SN7 and SN74 (Gittensor) and became a subnet owner. Its podcast continues. — [TAO Daily, 2025-11-27](https://taodaily.io/ventura-labs-steps-into-the-builders-arena-acquires-two-bittensor-subnets) CLAIMED. **Conflict of interest:** a subnet-owning host covering other subnets.

**Paid amplification inside Bittensor**
- Bitcast X: brands post briefs. Creators who meet a brief share its reward pool, weighted by an influence score. Only the top 150 accounts in the "Bittensor conversation" can mine (refreshed weekly). Quotes and retweets from influential accounts weigh most. Launched 2025-11-11/12. No disclosure rules are mentioned. — [Bitcast Substack](https://bitcast.substack.com/p/introducing-the-bitcast-x-subnet) VERIFIED
- X lifted its ban on paid crypto promotions by creators in February/March 2026, with a mandatory "Paid Partnership" label — [Dataconomy, 2026-03-02](https://dataconomy.com/2026/03/02/x-lifts-cryptocurrency-and-gambling-bans-for-paid-promotions/) VERIFIED (article). The UK, EU and Australia are reportedly excluded — [BeInCrypto](https://beincrypto.com/x-lifts-crypto-gambling-ban-paid-promotions) CLAIMED

**Listings and identity**
- `set_subnet_identity` fields: name, GitHub repo, contact, subnet URL, Discord, description, logo URL, additional. Only the owner coldkey can sign it. Each call overwrites the whole record. The identity is public, permanent and "purely cosmetic". The ticker is set with `update_symbol`. — [bittensor.com docs](https://www.bittensor.com/llms.mdx/docs/tx/set-subnet-identity/content.md) CLAIMED (snippet)
- Taostats uses the identity "to show your name, logo, and links". "The `logo_url` **must** be the URL of the raw image." Last reviewed 2026-09-15. — [Taostats subnet owner startup guide](https://taostats.io/docs/concepts/subnets/subnet-owner-startup-guide) VERIFIED

**Discord**
- A 2024 launch guide advises using testnet first and finding testnet miners "through the Bittensor Discord server" to expose exploits — [Sami Kassab & Gui Bibeau, 2024-06-14](https://samikassab.substack.com/p/launching-a-bittensor-subnet-the) VERIFIED
- Subnet Discord invites "are generally pinned in the Bittensor channel for the subnet" — [Taostats learning resources](https://docs.taostats.io/docs/learning-resources) CLAIMED. Many subnets also run their own servers — [unofficial guide](https://nurax-training.pages.dev/docs/discord.html) CLAIMED

**Cost and timing context**
- Registration cost rose from 230 to 1,500 TAO (about $470k) around 2026-05-12. The price doubles per registration and decays otherwise. — [Crypto Briefing, 2026-06-13](https://cryptobriefing.com/bittensor-subnet-registration-cost-rises/) VERIFIED
- New subnets reportedly get a 4-month grace period before deregistration eligibility — search summary of a March 2026 analysis, CLAIMED
- Alpha prices of new subnets are volatile because pools are thin. They rise on "bullish hype, partnerships, new product launches". Investors check owner-coldkey selling on Taostats and X/Discord. — [0xJeff, 2026-03-19](https://defi0xjeff.substack.com/p/survive-and-thrive-in-bittensor-ecosystem) VERIFIED (free portion)

**Onboarding programmes**
- Bittensor × HackQuest Subnet Ideathon, round I: 2025-12-23 to 2026-02-25 — [The Defiant](https://thedefiant.io/news/press-releases/bittensor-teams-up-with-hackquest-to-launch-global-subnet-ideathon-and-learning-path) CLAIMED

### Inferences
- **The miner-facing launch asset is the practice bench, not a thread.** Ditto shipped a local scorer before mining went live. Our P0 benchmark v0 is exactly that asset. At P4, publish a miner kit that runs the same scorer on the public split, and announce it in the subnet's Bittensor Discord channel and on the community account.
- **Mainnet-only channels have a cost.** Revenue Search and Novelty Search feature live subnets, so pitch them only after P5 registration. Before that, the research brand pitches security media, not Bittensor media.
- **Do not use Bitcast-style paid creator rewards, or paid KOL posts, for the research brand.** Undisclosed paid amplification is exactly the shill signal a security audience punishes. If the community account ever uses paid partnerships, they must carry X's "Paid Partnership" label and respect the regional exclusions.
- **Owner-wallet transparency is a marketing asset.** Stakers check owner-coldkey sales. Publishing an owner-sell policy at P5 costs nothing and answers the first diligence question.

### Gaps
- No dataset links launch-week posts, Spaces or podcast appearances to stake or miner counts for any subnet. Collecting this would need Taostats history plus X archives for 5–10 recent launches.
- Official Bittensor Discord rules for subnet channels and miner-recruitment posts were not found.
- Follower counts and engagement for TAO Daily, Ventura Labs, Revenue Search and Novelty Search audiences were not found.
- Whether X Spaces are still a common launch format in 2026 was not established; no 2026 examples were found.

## Q4. Facebook in 2026

### Takeaway
- **Builder audience:** only two sizeable Facebook groups for AI-agent builders turned up: "Vibe Coding is Life" (about 350k) and "AI Assistants & Agents Community" (about 25k). Claude Code, OpenClaw and n8n communities live mostly on Discord, Reddit, Skool and Meetup.
- **Reach:** Page organic reach is about 1–2% of followers. Groups "significantly outperform" Pages, but nobody publishes a number.
- **Ads:** Meta's crypto policy (version of 2026-04-15) governs ad **content**, not advertiser identity. So the research brand can advertise a free scanner without permission. Ads recruiting miners plausibly fall under "Cryptocurrency mining software", which needs written permission and a licence.
- **LinkedIn:** for enterprise security buyers, research reports rank as the most influential asset type. No source gives a LinkedIn-specific share, but LinkedIn is the obvious missing channel for P2 pilot buyers (flag only).

### Cited Findings
**Groups and communities**

| Community | Platform | Size | Source |
|---|---|---|---|
| Vibe Coding is Life | Facebook (via vibecodingislife.com/community) | ~350K, "approximate" | [Hive Index, added 2026-10-14](https://thehiveindex.com/communities/vibe-coding-is-life/) VERIFIED (directory page) |
| AI Assistants & Agents Community | Facebook | ~25K | [Hive Index](https://thehiveindex.com/communities/facebook-ai-assistants/) CLAIMED |
| AI Tools Tips and Tricks | Facebook | ~9K | [Hive Index](https://thehiveindex.com/communities/ai-tools-tips-and-tricks/) CLAIMED |
| All About AI Tools & AI News | Facebook | ~6K | [Hive Index](https://thehiveindex.com/communities/all-about-ai-tools-and-ai-news/) CLAIMED |
| r/openclaw | Reddit | ~38K | [Hive Index](https://thehiveindex.com/communities/r-openclaw/) CLAIMED |
| OpenClaw official Discord | Discord | 15,000+ | [Hive Index OpenClaw](https://thehiveindex.com/topics/openclaw/) CLAIMED |
| Claude Code servers | Discord | ~4,050 and ~3,290 | [Discord listing](https://discord.com/servers/claudecode-1530578814713856011) CLAIMED |
| AI Automation Society (n8n-heavy) | Skool, not Facebook | n/a | [Hive Index](https://thehiveindex.com/communities/ai-automation-society/) CLAIMED |

- The Vibe Coding listing does not state self-promotion rules. Rules are set per group.
- No official OpenClaw/ClawHub, n8n or Cursor Facebook group was found.
- Pages can join Groups (since 2019), but admins can block Pages, and some 2026 group guides do — [Jon Loomer](https://www.jonloomer.com/pages-join-facebook-groups/), [HeyOrca 2026](https://www.heyorca.com/blog/how-to-build-an-engaged-facebook-group-in-2026) CLAIMED

**Organic reach**
- Facebook Page organic reach is about 1.25% overall (SocialInsider, 872k posts, per summary). Reach by page size: 4.35% (1–5k followers), 2.70% (10–50k), 0.50% (100k–1M). Groups "significantly outperform" Pages, with no figure. — [Edgar](https://meetedgar.com/blog/social-media-organic-reach-benchmarks), [Smash Balloon](https://smashballoon.com/organic-social-media-reach-is-dead-heres-what-to-do/) CLAIMED (vendor blogs)

**Meta ad policy** — [Meta Transparency Center, cryptocurrency products and services](https://transparency.meta.com/policies/ad-standards/restricted-goods-services/cryptocurrency-products-and-services) VERIFIED (latest dated version 2026-04-15)
- "Advertisers need written permission to run ads that promote":
  - exchanges or trading platforms
  - borrowing or lending
  - wallets with additional services
  - "Cryptocurrency mining software"
  - "Cryptocurrency investment: asking to invest, join or support in order to solicit customers"
- No permission is needed for:
  - "Events, education or news related to cryptocurrency or blockchain technology"
  - "Services and products based on blockchain technology that are not a virtual currency"
  - "Cryptocurrency products and services that cannot be used for the purposes of buying, selling or trading"
  - "Cryptocurrency mining hardware…"
  - store-only wallets
  - crypto tax services
- The page contains no rule about advertisers associated with crypto whose ad promotes a non-crypto product.

**X ads** — the policy page returned 403 again. Crypto is "allowed but restricted" with certification per category (previous note, CLAIMED).

**LinkedIn (flag only)**
- "Research and survey reports have the strongest direct impact at 46%" on cybersecurity buyers' vendor selection — [Ponemon-Sullivan, 2026](https://ponemonsullivanreport.com/2026/06/the-state-of-cybersecurity-marketing-influence-2026-from-awareness-to-selection-how-buyers-evaluate-vendors/) CLAIMED. No LinkedIn-specific share was found; Forrester's breakdown is paywalled — [Forrester](https://www.forrester.com/report/2026-buyer-insights-social-media-preferences/RES186870) CLAIMED

### Inferences
- **Ad content (policy reading, not legal advice):**
  - "Free skill scanner", "weekly report" and "check a skill before you install it" ads by the research brand promote neither a virtual currency nor an investment, so no permission is needed.
  - Any ad saying "mine our subnet" or "earn TAO" promotes mining software and solicits participation, so it needs permission.
  - Any ad about alpha, staking or APY counts as investment solicitation.
  - Keep the research brand's ads and landing pages free of subnet, TAO and staking links. Meta reviews the landing page too, which is a standard review practice but not stated on this policy page.
- **Facebook role:** one group (Vibe Coding is Life) is the only proven-size target. Treat Facebook as an experiment:
  - 1 utility post a week in 2–3 groups, after reading each group's rules and asking an admin.
  - A Page only as an ad identity.
  - Stop if the UTM-tagged scanner link draws under about 50 clicks in 4 weeks (threshold is my choice).
- **LinkedIn:** the owner chose X+FB. Flag only that P2 paid-pilot buyers (enterprise security) are more reachable on LinkedIn, and that research reports are their top-rated asset.

### Gaps
- Facebook group pages need login, so member counts and self-promotion rules for specific groups are unverified.
- No n8n, Cursor or OpenClaw Facebook group with a verified size was found.
- No Meta statement on Groups' organic reach.
- The X ads crypto policy is still unread (403).
- Meta's review practice for a landing page that links to a token is not stated on the policy page.

## Q5. Disclosure and naming practice when publishing malicious-package reports

### Takeaway
Malicious-package research does **not** use the 90-day coordinated window used for vulnerabilities: there is no maintainer to protect. What the vendors do:

| Vendor | Report to registry | Publish | How publishers are named |
|---|---|---|---|
| Socket | Takedown requests and account-suspension petitions to npm | Immediately, often while packages are still live ("25 … remain live … at the time of writing") | npm aliases and defanged emails; hedged attribution ("align with") |
| Unit 42 | Reported to ClawHub | After takedown | Publisher handles **redacted** ("[redacted]/money-radar") |
| Snyk | — | — | Handles and URLs (previous note) |

The 90-day norm applies to *scanner* weaknesses: Snyk's policy, Rehberger's 90/120 days.

Two 2025–26 incidents show the defamation-like risk sits with **automated malicious labels**:
- OSV withdrew 157 false malware reports from Amazon Inspector, including FastAPI (May 2026).
- A GitHub advisory wrongly marked `stylus` as malware, breaking builds for about 12 hours (July 2025).

No legal analysis of defamation was found.

### Cited Findings
**Socket** — [Contagious Interview, 338 packages, 2025-10-10](https://socket.dev/blog/north-korea-contagious-interview-campaign-338-malicious-npm-packages) VERIFIED
- "We have submitted takedown requests to the npm security team" and "petitioned for suspension of the associated publisher accounts." No dates are given for the submissions.
- "25 of these packages remain live on the npm registry at the time of writing."
- Publishers are named by npm alias and defanged email in the IOCs. No real names. Attribution is hedged ("Over 335 malicious packages in this wave align with…"). "There is no vetted dollar total for this specific campaign."
- npm replaces confirmed-malicious packages with a `0.0.1-security` holding package; Socket reports when an account was *not* suspended.

**Unit 42** — [OpenClaw AI supply-chain risk, published 2026-06-23](https://unit42.paloaltonetworks.com/openclaw-ai-supply-chain-risk/) VERIFIED
- "We reported all five to ClawHub for takedown." OpenClaw "banned the accounts mentioned and deleted all of the skills" before the post. Publishers appear as "[redacted]/skill-name" in the text and IOCs.
- Palo Alto Networks' PSIRT follows coordinated disclosure and FIRST multiparty guidance for third-party vulnerabilities — [PANW security disclosure](https://www.paloaltonetworks.com/security-disclosure) CLAIMED

**Snyk**
- For open-source *vulnerabilities*, Snyk runs a 90-day disclosure and fix timeline with escalation at 40 (older pages: 50) business days of maintainer silence, and is a CNA — [Snyk docs](https://docs.snyk.io/snyk-data-and-governance/disclosure-of-a-vulnerability-in-an-open-source-package) CLAIMED (snippet)
- For malicious skills, ToxicSkills named handles and URLs and noted 8 still live (previous note, VERIFIED there).

**Koi**
- Reported ClawHavoc skills to ClawHub for removal (previous note, CLAIMED).

**Independent researcher precedent**
- Rehberger published unfixed AI-tool flaws after vendors missed "a 90 or 120 day period" — [Willison, 2025-08-15](https://simonwillison.net/2025/Aug/15/the-summer-of-johann/) VERIFIED
- Wiz notified DeepSeek and limited itself to enumeration — [TechTarget](https://www.techtarget.com/cybersecurity/news/366618594/Wiz-reveals-DeepSeek-database-exposed-API-keys-chat-history) CLAIMED

**False-positive incidents (the real naming risk)**
- **OSV, 2026-05-26.** OSV withdrew 157 malicious-package reports after Amazon Inspector (an automated source since October 2025) flagged trusted packages: FastAPI 0.136.3, Strawberry GraphQL, @tanstack/start-storage-context, rdflib, many MCP servers. "The record did not identify a malicious payload in FastAPI." "A false malware report can block builds or deployments." OpenSSF "paused our automation". — [Socket, 2026-05-27](https://socket.dev/blog/osv-withdraws-157-malware-reports) VERIFIED
- **stylus, 2025-07-23.** A GitHub advisory marked `stylus` malicious because a linked maintainer account had published an unrelated malicious package. npm swapped in a holding package and builds broke for about 12 hours until the maintainers proved it clean. Lesson: reports "must be verified for accuracy and correct scope before being filed". — [Checkmarx Zero, 2025-07-29](https://checkmarx.com/zero-post/npm-stylus-outage-review-2025-07/) VERIFIED
- OpenSSF malicious-packages: false positives are moved to `osv/withdrawn/` with a withdrawn timestamp; "reports … will not be removed"; "support for handling false positives is TBC" — [README](https://raw.githubusercontent.com/ossf/malicious-packages/main/README.md) VERIFIED

### Inferences
- **The disclosure policy (refines the six-point list in the previous note):**
  1. **Confirmed-malicious skills.** Report to the registry first, then publish within 24–72 hours whether or not the skill is removed. A live skill is a reason to publish sooner ("still live" is Socket's standard line), not to wait.
  2. **Publisher naming.** Follow Unit 42 by default ("[redacted]/skill"). Name a handle only when it is a throwaway attacker account with several confirmed-malicious skills. Never real names. Hedge attribution.
  3. **Scanner weaknesses** (our benchmark's core output) are vulnerability-like. Give tool authors a fixed window before naming them, 14 days for a benchmark result (my choice; shorter than 90 days because no user-exploitable flaw is disclosed). Then name results, not people.
  4. **OSV-style feed.** No automated verdict enters a "malicious" record without human confirmation. Miner-consensus verdicts publish as "suspicious" with a score. The OSV/Amazon Inspector withdrawal shows what happens otherwise, and our feed would be the next cautionary tale.
  5. **Withdrawals.** Keep a public withdrawn/ folder with timestamps, mirroring OpenSSF.
- **Legal shape:** vendors avoid personal naming and hedge attribution, which suggests their counsel sees naming handles of confirmed malware as acceptable and naming people as not. This is inference; no legal source was read.

### Gaps
- No defamation case law or legal analysis for naming skill publishers was found.
- Koi's and Snyk's internal wait times (report → publish) are not stated anywhere I could read.
- ClawHub's and skills.sh's published vulnerability-disclosure policies are still not found.
- Whether ClawHub accepts bulk third-party reports (as npm does from Socket) is unknown.

## Q6. Realistic benchmarks

### Takeaway
- **Follower growth:** no published benchmark exists for a new security-research account on X. Proxies point to roughly 1,000–1,500 followers in 6 months for a diligent new account without a breakout (indie anecdotes). A breakout report can add far more in a day, but nobody publishes those deltas.
- **Threads vs single posts:** no 2025–26 study compares them on X. One older, unsourced figure says threads draw 2.7× more replies per post.
- **Paid acquisition:** X follower campaigns cost about $1–5 per follower (vendor estimates); Meta "cost per like" is $0.01–1.08 (one agency, no method). Cheap paid followers engage poorly.
- **Conclusion:** set targets on leading indicators (bot summons, scanner installs, report citations), not followers.

### Cited Findings
- **Small accounts:** a founder account grew from 0 to 1,500 X followers in 6 months — [Indie Hackers](https://www.indiehackers.com/post/sometimes-one-follower-on-x-takes-60-minutes-how-we-grew-our-x-account-from-0-to-1-500-followers-in-6-months-d5070ad208) CLAIMED (403; title only). Across 4,965 startups with verified revenue, an X account beats none only past about 1,000 followers — [Indie Hackers](https://www.indiehackers.com/post/i-assumed-a-small-x-following-was-better-than-none-in-4-965-startups-with-verified-revenue-it-wasnt-FkLboWNuDwAxrubLVU0r) CLAIMED (snippet)
- **Newsletter amplifier growth:** Willison's newsletter went from 640 subscribers (March 2023) to over 35,000 (2026) — CLAIMED (see Q2)
- **Threads vs single posts:** "threads receive, on average, 2.7x more replies per tweet than standalone posts" (attributed to Union Metrics, undated) — [Alibaba product-insights page](https://www.alibaba.com/product-insights/twitter-threads-vs-single-tweets-which-drives-more-conversation.html) CLAIMED (weak). Buffer's 1.7M-post study (March 2025) found most posts get 4 or fewer engagements, with extreme virality in the tail — [Buffer](https://buffer.com/resources/x-threads-bluesky-data/) CLAIMED
- **Engagement-rate medians and averages** (X 0.03% median, 0.12% average; Facebook 0.15%): previous note Q5, VERIFIED there.
- **X paid follower cost:** most advertisers pay $1.01–4 per follow (WebFX survey of 270 marketers). Several 2026 guides give $1–5. Cheap follower campaigns bring low-engagement accounts. — [WebFX](https://www.webfx.com/blog/social-media/x-twitter-marketing-benchmarks/), [AutoTweet, 2026-05-17](https://www.autotweet.io/questions/how-much-do-x-ads-cost) CLAIMED
- **Meta paid follower cost:** "CPL (cost per like) $0.01 – $1.08" (agency page, no method) — [LYFE Marketing](https://www.lyfemarketing.com/services/social-media-advertising/) CLAIMED (weak). Engagement-objective CPC is $9.62, covering post interactions and page likes — [Digital Applied](https://www.digitalapplied.com/blog/facebook-ads-benchmarks-2026-cpc-cpm-ctr-industry) CLAIMED

### Inferences
- **Planning targets for the research brand on X** (my estimates from the above, to be replaced by our own data after 4 weeks):

  | Day | No breakout | One report picked up by press or an amplifier |
  |---|---|---|
  | 30 | 150–400 followers | — |
  | 90 | 800–1,500 followers | 3,000–10,000 (highly uncertain) |

- **Do not buy followers.** At $1–5 each, 1,000 followers cost $1–5k, and low-quality followers depress per-follower engagement, which is the rate the algorithm and benchmarks use. If spending, boost the weekly report to a security-interest audience and measure scanner installs, not follows.
- **Format test:** run a 4-week A/B on the weekly report:
  - (a) a 5–7-post thread
  - (b) a single post with one chart image ("N of M missed at 1% FPR") and the link in the first reply

  Compare replies, bookmarks and link clicks from X analytics, not likes.

### Gaps
- No X follower-growth benchmark by account age, category or industry; Buffer's X benchmark page returned 404.
- No reliable thread-vs-single-post study for 2025–26.
- No security- or developer-targeted cost-per-follower figures on X or Meta.
- Statista's 2024–25 "growth of small accounts by platform" is paywalled (403).

---

## First 90 days: draft plan

Principles:
- Research brand first; no token talk there, ever.
- The community account stays dormant until P4 testnet exists.
- Days are indicative: each block is **gated on the phase**, not the calendar. If a phase slips, the block waits.
- Anything touching P5 assumes registration may never happen.

### Days 0–14: set up (gate: none)
- **Research brand on X:** handle, bio with methodology link, and the human-run account that owns the bot.
- **Methodology page:** what "detection at 1% FPR per attack family" means, with fixed denominators.
- **Disclosure policy page:** Q5 inference list, including the withdrawn folder and the 14-day scanner-author window.
- **Owned channels:** GitHub repo, RSS, email list.
- **Facebook:** read the rules of Vibe Coding is Life and 1–2 other groups, and ask their admins whether a weekly utility post is allowed. Create a Page only as an ad identity.
- **Bot paperwork:** write to X developer support asking whether a free, ad-free, summoned-only verdict bot operated by [research brand] fits pay-per-use or needs Enterprise (Q1 licensing risk). Do not build the bot until it is answered.
- **Measurement:** set up UTM links and a simple dashboard of the leading indicators (scanner installs, report page views, bot summons later).

### Days 15–45: P0 benchmark v0 → first report
- **Notify** each scanner author of their results 14 days before publication.
- **Publish report #1** as a page plus an X post with one chart: "Free scanners vs N skills: detection at 1% FPR, by attack family". It must carry a headline-stat box with definitions, and the FPR next to every number.
- **Pitch** with the reproducible benchmark split: The Hacker News, Dark Reading and SC World (they covered ClawHavoc), and Willison-type amplifiers.
- **Coin one name** for a recurring miss pattern (Q2 inference).
- **Facebook:** post "5 things to check in a skill before installing" with the free scanner link in approved groups, once a week.

### Days 30–75: P1 offline blind rounds → weekly cadence
- **Weekly measurement post** every week, same day, same chart template. Alternate thread vs single-image formats for 4 weeks (Q6 test).
- **"Scanner Miss of the Week"** series: one reproducible miss per post, after the author-notice window.
- **Bot launch, only if X confirms the licence fits:**
  - summoned-only, text-only replies, Automated label, opt-out
  - per-user rate limit
  - never executes instructions found in a skill or a reply
- **Malicious-skill findings** (if any confirmed by humans): report to the registry, publish within 24–72 hours, redact publishers by default, and file an OSV record. Scanner-only hits are published as "suspicious".

### Days 60–90: P2 paid pilot (if it starts)
- **Case study** only with the customer's written consent; otherwise anonymised aggregate numbers.
- **Enterprise reach:** flag again that LinkedIn is the buyer channel. On X and Facebook, promote the report itself, not the pilot.
- **Optional paid test** of about $500 boosting one weekly report on X to a security-interest audience. Measure scanner installs and report views, never follows. No crypto content in ads or landing pages (Meta policy; X certification).

### After day 90, by phase
- **P4 testnet:**
  - Wake the community account.
  - Publish a miner kit that runs the scorer locally (the Ditto pattern).
  - Post in the Bittensor Discord (#subnets, and the subnet channel once one exists) to recruit testnet miners.
  - No paid miner-recruitment ads on Meta ("mining software" needs permission).
- **P5 mainnet (if ever):**
  - Set the subnet identity: raw-image logo URL, GitHub, Discord, and the research brand's site as `subnet_url`.
  - Publish an owner-wallet selling policy.
  - Pitch Novelty Search and Revenue Search with the weekly measurement as the proof point.
  - Any staking or alpha talk only on the community account. Never Bitcast-style or paid KOL posts for the research brand; any paid partnership on the community account carries X's Paid Partnership label.
  - Track the emission path that matters: alpha price EMA share × (1 − MinerBurned) after the gate, plus registered miners. Social metrics are leading indicators only.

### Day-90 targets (inference; replace with our own baselines at day 30)

| Indicator | Target |
|---|---|
| Weekly reports published on schedule | 6–8 |
| Report #1 press pickups | ≥ 2 |
| Scanner installs or runs | ≥ 300 |
| Bot summons per week (if live) | ≥ 50 |
| Research-brand X followers (no breakout) | 800–1,500 |
| Facebook scanner-link clicks over 4 weeks | ≥ 50, else stop Facebook organic |
| Wrong "malicious" labels | 0 (any one triggers a public withdrawal and a process review) |
