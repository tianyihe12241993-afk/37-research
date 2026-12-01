# Marketing a skill-security-scanner Bittensor subnet on X and Facebook

Research date: 2026-12-01. Tags: **VERIFIED** = I read the primary or full page myself. **CLAIMED** = from a search snippet, a secondary outlet, or a page I could not open. Dates are given for anything older than about 6 months. X profile pages need a login and could not be read, so no follower count here comes from X itself.

## Q1. How successful Bittensor subnets market on X, who amplifies them, and whether marketing moves alpha price, stake or miner count

### Takeaway
Since Taoflow (November 2025), a subnet's emission share follows its smoothed net TAO staking inflow, not its token price. That makes stake inflow the one marketing outcome that directly pays. The subnets with the most attention on X post concrete proof: benchmark wins, usage and revenue numbers, user counts and product launches. The ecosystem's amplifiers are a small set: Ventura Labs (podcast plus TAO Daily), the Bittensor Guru podcast, Revenue Search, and analyst/aggregator accounts. I found no study that isolates marketing's effect on alpha price.

### Cited Findings
**Mechanism linking attention to money**
- Taoflow went live in November 2025. Emissions now track net TAO flows over a roughly 87-day EMA, which the article says rewards inflows rather than current price — [FalconX, 2026-05-13](https://falconx.io/newsroom/state-of-bittensor-subnet-adoption-trends-network-mechanics-and-covenants-departure) VERIFIED
- Official docs: an EMA with a 30-day half-life (about 86.8-day effective window) is applied to each subnet's net flow (stake added minus stake removed), and emission is proportional to the offset flow share — [learnbittensor docs](https://docs.learnbittensor.org/navigating-subtensor/emissions-coinbase) CLAIMED (the page now redirects to bittensor.com/docs; I read only the snippet). Flow data is queryable at [bittensor.com subnet-tao-flows](https://www.bittensor.com/docs/query/subnet-tao-flows) CLAIMED
- Subnets with net outflow can get 0% emissions regardless of token price — [Bankless](https://www.bankless.com/read/is-bittensors-halving-bullish.md) CLAIMED; [Crypto Briefing](https://cryptobriefing.com/bittensor-dynamic-tao-emission-model/) CLAIMED
- Chutes and Lium put most of their revenue into buying back their own tokens to improve flows — [FalconX, 2026-05-13](https://falconx.io/newsroom/state-of-bittensor-subnet-adoption-trends-network-mechanics-and-covenants-departure) VERIFIED

**Ecosystem scale and concentration (context for audience size), all FalconX 2026-05-13, VERIFIED**
- 128 subnets, about $17M+ annualized network revenue (Artemis), TAO market cap $2.4B. 21.3% of TAO staked to subnets versus 49.6% to root (as of 2026-05-01) — [FalconX](https://falconx.io/newsroom/state-of-bittensor-subnet-adoption-trends-network-mechanics-and-covenants-departure)
- Only 9 subnets had more than 1,000 traders. Over a third of subnets have volume driven mostly by their top 20 holders. Only 4 subnets had $1M+ of 2% AMM depth — [FalconX](https://falconx.io/newsroom/state-of-bittensor-subnet-adoption-trends-network-mechanics-and-covenants-departure)
- As of 2026-04-16, 67 of 128 subnets burned 99%+ of miner incentives and 20 burned none — [FalconX](https://falconx.io/newsroom/state-of-bittensor-subnet-adoption-trends-network-mechanics-and-covenants-departure)
- Conflict of interest: the FalconX piece was co-written with SubnetStats, whose founder benefits from interest in the ecosystem (disclosed on the page) — VERIFIED

**What the top-attention subnets post (snapshot dated 2025-09-05, about 15 months old)**
- "Top subnets by mindshare": Ridges SN62 2.43%, Chutes SN64 2.36%, Bitcast SN93 2.26%, Dippy SN11 2.07%, VoidAI SN106 2.01%, Zeus SN18 1.92%, Quantum SN63 1.87%, Gradients SN56 1.78%, Lium SN51 1.61%. The data source is not named; the figures come from an embedded post by @Shogun__base dated 2025-08-29 — [Altcoinbuzz](https://www.altcoinbuzz.io/cryptocurrency-news/top-10-bittensor-subnets-by-mindshare/) VERIFIED
- The achievements cited for each are all concrete proof points:
  - Ridges: its models solved all 50 benchmark engineering questions, and it paid Chutes $42k in TAO for inference.
  - Chutes: over 100,000 API users, 30B tokens per day, and powers 99.7% of Ridges' inference.
  - Dippy: 8M+ app users and 600k monthly users.
  - Lium: $1M+ revenue in five months and 73 B200 GPUs rented.
  - Gradients: miners producing models for Affine.
  — [Altcoinbuzz](https://www.altcoinbuzz.io/cryptocurrency-news/top-10-bittensor-subnets-by-mindshare/) VERIFIED
- Chutes processes 100–120B tokens per day, 20–25% of it through OpenRouter — [Crypto Briefing](https://cryptobriefing.com/bittensor-confidential-routing-openrouter/) CLAIMED. A blog that used OpenRouter's own weekly series found only 72.6B per week (about 10.4B per day) for 1–7 September — [Own Your Mind](https://buttondown.com/ownyourmind/archive/the-loudest-token-count-was-the-smallest/) CLAIMED. So the usage numbers subnets publicise do not always survive checking.
- "Chutes Breaks $1 Million Revenue Barrier" ran as a milestone headline — [TAO Daily](https://taodaily.io/chutes-breaks-1-million-revenue-barrier) CLAIMED

**Evidence that announcements and news move price**
- Templar rose to the 3rd-largest subnet after its decentralized 72B-parameter training run — [FalconX](https://falconx.io/newsroom/state-of-bittensor-subnet-adoption-trends-network-mechanics-and-covenants-departure) VERIFIED. A news flash said the token rose 194% in 7 days to $19.30 around the Covenant-72B announcement (March 2026) — [KuCoin flash](https://www.kucoin.com/news/flash/bittensor-subnet-completes-largest-decentralized-llm-pre-training-with-covenant-72b) CLAIMED. The model card shows 420B of a 1.2T-token target, so "completed" was overstated — [Hugging Face](https://huggingface.co/1Covenant/Covenant72B/blob/main/README.md) CLAIMED
- In April 2026 Covenant left Bittensor (Templar, Grail, Basilica) citing governance concerns and sold all its subnet tokens. Those subnets fell up to 40% almost immediately and TAO fell 24% within hours — [FalconX](https://falconx.io/newsroom/state-of-bittensor-subnet-adoption-trends-network-mechanics-and-covenants-departure) VERIFIED
- A February 2025 X post said subnets were "marketing, acquiring their own tokens, and driving real demand into $TAO" — [@beingivish on X](https://x.com/beingivish/status/1892740353515782282) CLAIMED (opinion)

**Amplifiers: podcasts, newsletters, accounts**
- Ventura Labs podcast: subnet founders appear regularly, for example episode 75 with Trishool SN23 and episode 71 with Bitstarter (a subnet accelerator). TAO Daily articles are credited to Ventura Labs and promote the episodes — [TAO Daily on Ventura Labs/Trishool](https://taodaily.io/ventura-labs-hosts-nav-kumar-discusses-trishool-ai-alignment-subnet-23-mechanistic-interpretability-and-rogue-llms) CLAIMED; [TAO Daily on Bitstarter](https://taodaily.io/chris-zacharia-discusses-bitstarter-crowdfunding-dtao-and-taoflow-on-ventura-labs) CLAIMED; [TAO Daily on MIID SN54](https://taodaily.io/yanez-miid-subnet-54-on-ventura-labs-podcast) CLAIMED
- Bittensor Guru podcast, hosted by Keith Singery (a validator operator and Discord moderator) — [Apple Podcasts](https://podcasts.apple.com/jo/podcast/bittensor-guru/id1715552186) CLAIMED
- "Revenue Search: Inside Bittensor" podcast — [Apple Podcasts](https://podcasts.apple.com/podcast/id1826308613) CLAIMED
- Crossover to mainstream: The James Altucher Show ran "From Deep Blue to Bittensor — Why Subnets Are the Next Internet Boom" — [James Altucher Show](https://jamesaltuchershow.com/episode/from-deep-blue-to-bittensor-why-subnets-are-the-next-internet-boom) CLAIMED
- Analyst and aggregator accounts that post subnet roundups:
  - Mark Jeffrey's thread with an elevator pitch for every subnet — [X](https://x.com/markjeffrey/status/1915188581167227368) CLAIMED
  - 0xJeff on subnet lending (for example, Score's alpha usable as collateral on Mentat/Forge) — [X](https://x.com/0xJeff/status/2086034521829617789) CLAIMED
  - @Shogun__base's mindshare charts — [Altcoinbuzz embed](https://www.altcoinbuzz.io/cryptocurrency-news/top-10-bittensor-subnets-by-mindshare/) VERIFIED
  - Mentat Minds' "Bittensor Weekly Insights" — [Medium](https://medium.com/@mentatminds/bittensor-weekly-insights-1-c3ec1d8f7c52) CLAIMED
  - τaofu — [X](https://x.com/taofuxyz) CLAIMED
- Mindshare tools named by analysts: Kaito, whose OpenKaito subnet ingests X and Discord data — [Oak Research](https://oakresearch.io/en/analyses/innovations/bittensor-subnets-best-opportunities-investing-tao) CLAIMED; Swordscan — same source, CLAIMED

### Inferences
- Under Taoflow, the funnel is: X attention → staker conviction → net TAO inflow → emissions. A security subnet's marketing KPIs should end in net TAO flow, not likes.
- The pattern among high-mindshare subnets is "external proof plus a number": a benchmark solved, tokens served, users, revenue, GPUs rented. For our subnet the equivalents are: malicious skills caught before the registry took them down, false-positive rate against a public set, enterprise or registry integrations, and the number of skills scanned.
- Price moves on news happen fast in both directions (Templar up, Covenant down 40%). A credibility hit such as a wrong accusation or a governance spat may cost more than a good report earns.
- Small audience: only 9 subnets had more than 1,000 traders. The staker audience on X is narrow and concentrated, so winning a few analyst accounts and podcasts likely matters more than broad reach.

### Gaps
- X follower counts for Chutes, Ridges, Templar, Targon, Gradients, Score and Dippy: x.com needs a login and no reliable third-party mirror turned up. Check by hand.
- No 2026 mindshare ranking was found. The only one is dated 2025-09 and names no data source.
- No study isolates marketing (posts, spaces, podcasts) from fundamentals as a driver of alpha price or stake. The Templar and Covenant episodes are event-level correlations.
- No data on miner participation responding to marketing. Miner counts per subnet were not collected.
- Targon SN4 and Score: no marketing-specific material found.
- Bittensor events (summits, meetups): not researched within budget.

## Q2. How security research brands grew through X and the press (Snyk ToxicSkills, Koi ClawHavoc, Socket, Unit 42, VirusTotal)

### Takeaway
The skill-security reports that spread in early 2026 shared a formula. They timed a release to a hot ecosystem (OpenClaw/ClawHub). They led with an exact ratio ("341 of 2,857", "76 confirmed, 8 still live"). They had a memorable campaign name (ClawHavoc, ToxicSkills), a free tool to act on (mcp-scan, Clawdex), and an IOC list. Koi announced its sale to Palo Alto Networks about two weeks after ClawHavoc. Socket's steady stream of malicious-package research coincided with growth to 20,000+ organizations and a $1B valuation in May 2026. That is correlation; no source attributes growth to the posts.

### Cited Findings
**Snyk "ToxicSkills" (2026-02-05) — [Snyk blog](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/) VERIFIED**
- Scanned 3,984 skills from ClawHub and skills.sh. 534 (13.4%) had at least one critical issue, 1,467 (36.82%) had at least one flaw, 76 malicious payloads were confirmed by human review, and 8 were still live on clawhub.ai at publication.
- All confirmed-malicious skills contained malicious code patterns, and 91% also used prompt injection.
- Released a free open-source scanner (`uvx mcp-scan@latest --skills`) and a technical report PDF with the "complete dataset" on GitHub. Also promoted paid products (AI-BOM, Evo).
- Credited OpenSourceMalware.com for documenting the first coordinated campaign (30+ skills).
- Named author handles and skill URLs in an IOC table, and asked the community to "voice the imminent risk".
- Published in multiple languages (es, de, pt-BR, fr, jp URLs appear in search results) — [Snyk es](https://snyk.io/es/blog/toxicskills-malicious-ai-agent-skills-clawhub) CLAIMED
- Downstream reuse: a daily.dev post — [daily.dev](https://app.daily.dev/posts/snyk-finds-prompt-injection-in-36-1467-malicious-payloads-in-a-toxicskills-study-of-agent-skills-s-0bdgmynfg) CLAIMED; a dev.to explainer ("Are Claude skills safe in 2026") — [dev.to](https://dev.to/ventureio/are-claude-skills-safe-in-2026-what-the-snyk-toxicskills-audit-actually-found-1315) CLAIMED; and a Cloud Security Alliance research note and CISO briefing on SKILL.md context poisoning (2026-05-06) — [CSA](https://labs.cloudsecurityalliance.org/research/csa-research-note-skill-md-agent-context-poisoning-20260506) CLAIMED
- The headline number was distorted downstream: the daily.dev title says "1467 malicious payloads", but 1,467 is the count of flawed skills — [daily.dev](https://app.daily.dev/posts/snyk-finds-prompt-injection-in-36-1467-malicious-payloads-in-a-toxicskills-study-of-agent-skills-s-0bdgmynfg) CLAIMED

**Koi Security "ClawHavoc" (2026-02-02)**
- Audited all 2,857 ClawHub skills and found 341 malicious. 335 used fake prerequisites to install the Atomic Stealer (AMOS) macOS infostealer; Windows victims got a password-protected keylogger archive. Researcher Oren Yomtov worked with an OpenClaw bot named "Alex" (the post was written from the bot's point of view). The campaign was codenamed ClawHavoc. OpenSourceMalware separately flagged the same campaign. — [The Hacker News](https://thehackernews.com/2026/02/researchers-find-341-malicious-clawhub.html) VERIFIED
- Koi released Clawdex, a pre-install scanner against its malicious-skill database, and reported the skills to ClawHub for removal — [Koi blog via search](https://koi.ai/blog/clawhavoc-341-malicious-clawedbot-skills-found-by-the-bot-they-were-targeting) CLAIMED. The original Koi URL now 301-redirects to paloaltonetworks.com/cortex/agentic-endpoint-security (I observed this when fetching it) — VERIFIED
- Press pickup: SC World, Dark Reading, eSecurity Planet (in several languages), SlowMist and Unit 42 follow-ups — [SC World](https://www.scworld.com/news/openclaw-agents-targeted-with-341-malicious-clawhub-skills), [Dark Reading](https://www.darkreading.com/cyber-risk/malicious-openclaw-skills-clawhub-threaten-ai-supply-chain), [eSecurity Planet](https://esecurityplanet.com/threats/hundreds-of-malicious-skills-found-in-openclaws-clawhub), [SlowMist](https://slowmist.medium.com/threat-intelligence-analysis-of-clawhub-malicious-skills-poisoning-0448ffd49c80) — all CLAIMED (search listing)
- Palo Alto Networks announced its intent to acquire Koi on 2026-02-17 and completed the deal on 2026-04-14. Globes reported about $400M, which is not officially confirmed — [PANW press](https://www.paloaltonetworks.com/company/press/2026/palo-alto-networks-completes-acquisition-of-koi-to-secure-the-agentic-endpoint) CLAIMED; [Help Net Security](https://www.helpnetsecurity.com/2026/02/17/palo-alto-networks-koi-acquistion/) CLAIMED
- Unit 42 later reported that ClawHub integrated VirusTotal and "ClawScan" screening, and found five skills that bypassed automated scanning — [Unit 42](https://unit42.paloaltonetworks.com/openclaw-ai-supply-chain-risk/) CLAIMED

**Socket**
- Steady research cadence from a named "Socket Threat Research Team". Examples: the North Korean "Contagious Interview" campaign at 338+ malicious npm packages and about 50,000 downloads (October 2025), framed as weekly tracking; 10 typosquats with credential harvesters (October 2025); destructive React/Vue/Vite packages undetected for 2+ years with 6,200+ downloads (May 2025) — [Socket blog](https://socket.dev/blog/north-korea-contagious-interview-campaign-338-malicious-npm-packages) CLAIMED; [Socket research index](https://socket.dev/blog/category/research) CLAIMED
- Series C: $60M at a $1B valuation, announced 2026-05-20. Grew from 7,500 to 20,000+ organizations since its Series B in October 2024 — [Socket press release](https://socket.dev/blog/socket-raises-60m-series-c-press-release) CLAIMED; [SecurityWeek](https://www.securityweek.com/socket-raises-60-million-at-1-billion-valuation/) CLAIMED

### Inferences
- What these reports share:
  1. A named campaign or brand.
  2. A precise "X of Y" ratio plus a "still live right now" hook.
  3. A one-line free command or tool.
  4. An IOC table that reporters can quote.
  5. Release within days of a platform's hype peak.
  
  Our weekly report should copy this shape: name the week's campaign, give an "N of M scanned" figure, and finish with "check yours" via the bot.
- Reporters reused numbers carelessly ("1467 malicious"). Publish a short headline-stat box with definitions so downstream copies stay correct. A miscopied number tied to a crypto-funded brand would be read uncharitably.
- The space is now crowded with well-funded incumbents (Snyk, Socket, Palo Alto/Koi, VirusTotal integration in ClawHub). A decentralized subnet's distinctive claim has to be something they cannot easily say. Candidates: an open, adversarial competition with published per-scanner false-positive and miss rates, and detection speed measured from skill publish time.

### Gaps
- No X engagement figures (likes, reposts, impressions) for the ToxicSkills or ClawHavoc launch posts: X needs a login and no secondary source quoted them.
- VirusTotal's growth via X and Unit 42's social reach: not researched within budget.
- No source states the causal share of research content in Socket's or Koi's commercial growth.

## Q3. Is Facebook useful for these audiences? Ad costs on Meta and X, and crypto-ad rules

### Takeaway
Facebook has broad reach (about 71% of US adults) but is not where developers or security practitioners gather. The only sizable relevant community found is a 350k+ "vibe coding" group of AI-agent builders. Use Facebook as a secondary channel for AI-agent hobbyists and builders, not for security or enterprise audiences. Paid reach is cheap on both platforms (CPMs in the low single dollars for generic traffic; about $15.50 for B2B on Facebook). Meta's crypto rules (VERIFIED, version of 2026-04-15) let you promote a free security tool or education without permission. Anything that promotes buying, staking or trading the alpha token needs written permission plus a financial licence. X's crypto-ad rules could not be read from the primary page.

### Cited Findings
**Audience fit**
- 71% of US adults use Facebook (survey of 5,022 adults, Feb–Jun 2025); about 21% use X. 52% use Facebook daily versus 10% for X. One Pew page says 68%, so the figures conflict. — [Pew Research, 2025-11-20](https://www.pewresearch.org/internet/2025/11/20/americans-social-media-use/) CLAIMED; [Engadget summary](https://www.engadget.com/social-media/the-most-popular-social-media-platform-among-us-adults-isnt-instagram-or-tiktok-195823871.html) CLAIMED
- Developers' community platforms (2025 was the first year the survey asked): Stack Overflow 84.2%, GitHub 66.9%, YouTube 60.5%, Reddit 53.7%, Stack Exchange 46.5%. Facebook and X were not among the top five — [Stack Overflow Developer Survey 2025](https://survey.stackoverflow.co/2025/stack-overflow/) CLAIMED
- Facebook groups:
  - "Vibe Coding is Life", 350,000+ members, AI-agent builders using Claude Code, Codex, Cursor and Lovable — [Hive Index](https://thehiveindex.com/communities/vibe-coding-is-life/) CLAIMED (directory figure)
  - "AI Assistants & Agents Community", about 25K members — [Hive Index AI assistants](https://thehiveindex.com/topics/ai-assistants/) CLAIMED
  - Claude Code communities are mostly on Discord (about 4,050 and 3,444 members on two servers) — [Discord listing](https://discord.com/servers/r-claudecode-1530578814713856011) CLAIMED
- Facebook organic reach is falling: average views per post dropped from 1,100 to 913 (about −17%) while X views rose from 1,430 to 2,979 — [Socialinsider benchmarks](https://www.socialinsider.io/social-media-benchmarks) VERIFIED (the page's own dates conflict: it says 2025 data presented as 2026)

**Ad costs (all third-party estimates; neither platform publishes averages)**
- Hootsuite's own 2025 campaigns: X CPM $2.09 and CPC $0.74, versus Meta CPM $2.53 and CPC $1.41. EnrichLabs (7,000 agencies, 2025) for X: CPC $0.18, CPE $0.13, CPA $21.55, engagement 0.59%, conversion 0.02% — [Hootsuite, 2025-09-19](https://blog.hootsuite.com/twitter-ads) VERIFIED
- Other X CPM estimates: $5.00 (Brafton) and $6.46 (WebFX / SocialRails, Feb 2026) — [WebFX](https://www.webfx.com/blog/social-media/x-twitter-marketing-benchmarks/) CLAIMED
- WordStream 2025 Facebook, all industries: traffic CPC $0.70, leads CPC $1.92, cost per lead $27.66 — [WordStream](https://www.wordstream.com/blog/facebook-ads-benchmarks-2025) CLAIMED
- B2B on Facebook (2025, 71 Facebook advertisers): CPC $1.95, CPM $15.50, click-to-lead 2.6%, cost per lead $145 — [Metadata.io](https://metadata.io/b2b-advertising-benchmarks) CLAIMED
- Technology/Electronics average CPC on Facebook: $1.47 (aggregated, 2026) — [Digital Applied](https://www.digitalapplied.com/blog/facebook-ads-benchmarks-2026-cpc-cpm-ctr-industry) CLAIMED

**Meta crypto-ad policy — [Meta Transparency Center](https://transparency.meta.com/policies/ad-standards/restricted-goods-services/cryptocurrency-products-and-services) VERIFIED (current version dated 2026-04-15; earlier versions 2025-11-12, 2024-07-18, 2023-03-24)**
- **Written permission needed for:** crypto trading platforms; lending or borrowing; wallets with buy, swap or staking services; mining hardware or software that enables mining; and soliciting investment, including affiliate and aggregator sites. Applicants must hold a licence from one of about 30 listed jurisdictions (for example a US FinCEN MSB registration or NYDFS BitLicense, or a UK licence).
- **No permission needed for:**
  - crypto events, education or news that do not offer crypto products
  - "services and products based on blockchain technology that are not a virtual currency"
  - store-only wallets
  - crypto tax services
- Earlier change: Meta expanded crypto-ad eligibility from 3 to 27 recognized licences — [Cointelegraph](https://cointelegraph.com/news/breaking-meta-expands-crypto-advertisement-eligibility-on-facebook) CLAIMED (date unclear)

**X crypto-ad policy**
- Financial products, crypto and NFTs are "allowed but restricted" by product type and country. They need certification, with a new request for each category. Not available in Belgium, Greece, Qatar, Russia, Singapore, Slovenia or Ukraine — [X business help](https://business.x.com/en/help/ads-policies/ads-content-policies/financial-services) CLAIMED (page returned 403; snippet only); [X Ads policy update log](https://business.x.com/en/help/ads-policies/ads-policy-update-log) CLAIMED
- Around March 2026, X reportedly reopened paid crypto partnerships and sponsored posts with disclosure rules, with the EU, UK and Australia reportedly excluded. Reports conflict on scope — [Invezz, 2026-03-02](https://invezz.com/sg/news/2026/03/02/x-reopens-platform-to-sponsored-crypto-posts-after-policy-update/) CLAIMED (page returned 403); [BeInCrypto](https://beincrypto.com/x-lifts-crypto-gambling-ban-paid-promotions) CLAIMED; [KuCoin flash](https://www.kucoin.com/news/flash/x-lifts-global-ban-on-paid-crypto-promotions-with-strict-disclosure-rules) CLAIMED

### Inferences
- Split the paid creative by policy class. Track A promotes the free scanner, the weekly report and the leaderboard. This is education/tool content that likely needs no Meta permission; the policy does not address a tool run by a token-incentivized network, so confirm with Meta support. Track B is anything mentioning alpha staking, APY or buying the token. On Meta that means written permission plus a licence we probably do not have; on X it means certification. Keep all token talk in organic posts and community channels, not ads.
- Facebook's best use is reaching the AI-agent builder crowd (vibe-coding groups) with "is this skill safe?" utility posts. Do not expect enterprise or security buyers there.
- At roughly $2–6 X CPM, a $1,000 test buys roughly 170k–500k impressions (my arithmetic from the cited CPMs, not a quote). That is cheap enough for one boosted weekly report as an experiment, but paid reach does not create staker conviction.

### Gaps
- The X ads financial-services policy page and the March 2026 reports could not be read (403). The current exact rule for "token-incentivized network" ads is unverified.
- No CPM or CPC benchmarks specific to cybersecurity, crypto or developer targeting on X.
- No active Facebook groups or pages for Bittensor or TAO were found. Their absence from search does not prove they do not exist.
- Facebook usage among security practitioners specifically: no source found.

## Q4. Content strategy precedents: weekly malicious-skill report, public scanner leaderboard with false-positive rates, a "reply with a link, get a verdict" bot, incident threads, miner stories

### Takeaway
Each planned format has a precedent:
- **Weekly report:** Socket's continuous named-campaign posts; Snyk/Koi's one-off reports with free tools.
- **Leaderboard and benchmark wins:** Ridges' "solved 50/50" (Ridges was the top subnet by mindshare in September 2025).
- **Tag-to-act bots on X:** Bankrbot and AIXBT grew fast through replies.

The X API is now pay-per-use. A plain-text reply costs $0.015, but a reply containing a URL costs $0.20, about 13 times more. X has also at times penalized link posts. The bot should answer in text and keep links out of the first reply.

### Cited Findings
- **X API pricing:** post create $0.015; post create with URL $0.200; post read $0.005 per resource; user read $0.010. Pay-per-use credits bought upfront; capped at 3M post reads per monthly cycle; $20 promo credit plus a first-recharge match up to $50 — [X API docs pricing](https://docs.x.com/x-api/getting-started/pricing) VERIFIED (no effective date on the page). Third parties date these rates to an April 2026 update and say the $200 Basic tier was retired, with auto-migration from 2026-06-01 — [Postproxy](https://postproxy.dev/blog/x-api-pricing-2026) CLAIMED. X began testing pay-per-use in October 2025 — [TechCrunch, 2025-10-21](https://techcrunch.com/2025/10/21/x-is-testing-a-pay-per-use-pricing-model-for-its-api/) CLAIMED
- **Bankrbot (tag-to-act bot):** users act on crypto by tagging @bankrbot in X posts, and token deployment by tag drove a viral surge. Its X account was suspended in October 2025 and restored within hours after community backlash — [The Block](https://www.theblock.co/post/374119/bankr-back-live-x) CLAIMED; [Bankless "The Bankr boom"](https://www.bankless.com/the-bankr-boom.md) CLAIMED. It had to stop responding to Grok after Grok kept triggering token creation — [The Block](https://www.theblock.co/post/346027/bankrbot-ends-groks-unintentional-token-creation-spree-by-disabling-interactions-on-x) CLAIMED. In May 2026 an attacker hid an instruction in Morse code in an X reply; Grok decoded it and Bankr executed it — [Startup Fortune](https://startupfortune.com/bankr-bots-return-to-x-after-suspension-exposes-how-fragile-cryptos-social-layer-really-is/) CLAIMED
- **AIXBT (reply-driven AI account):** over 240,000 followers within about two months of creation (November–December 2024) — [CoinDesk, 2024-12-30](https://hotfix.coindesk.com/markets/2024/12/30/ai-agents-capture-attention-as-ai-xbt-ai16z-and-virtuals-surge) CLAIMED; [Decrypt](https://decrypt.co/299393/what-is-aixbt-ai-crypto-influencer) CLAIMED
- **Link reach on X:** Musk said in November 2024 that link posts get less attention because the algorithm optimizes time on X, and suggested putting links in replies — [Mediaite](https://www.mediaite.com/media/news/elon-musk-admits-x-is-throttling-links-effectively-limiting-people-from-reading-news/) CLAIMED. X's product head later said there had been no link penalty for over a year — [ppc.land](https://ppc.land/x-drops-year-old-link-penalty-musk-tells-zuckerberg-on-platform/) CLAIMED. A Nieman Lab analysis (reported April 2026) still found lower reach for link posts — [JournalismPakistan](https://www.journalismpakistan.com/x-algorithm-penalizes-links-nieman-lab-analysis-finds) CLAIMED. In October 2025 X was testing an in-app link view that keeps engagement buttons visible — [TechSpot](https://www.techspot.com/community/topics/x-tests-new-way-to-keep-users-engaged-when-clicking-links.295143/) CLAIMED
- **Leaderboard and benchmark posts as the top mindshare driver:** Ridges, number 1 by mindshare (Sep 2025), was cited for solving all 50 benchmark engineering questions — [Altcoinbuzz](https://www.altcoinbuzz.io/cryptocurrency-news/top-10-bittensor-subnets-by-mindshare/) VERIFIED
- **Incident threads:** Snyk's "8 still live" call to action and Koi's bot-narrated disclosure are both incident-style hooks — [Snyk](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/) VERIFIED; [THN](https://thehackernews.com/2026/02/researchers-find-341-malicious-clawhub.html) VERIFIED
- **Bittensor's own supply-chain history (an audience that has been hurt by malicious packages):**
  - A malicious bittensor 6.12.2 on PyPI led to about $8M of TAO drained in July 2024 — [The Block, 2024-07-04](https://www.theblock.co/post/303547/bittensor-exploit) CLAIMED
  - GitLab found typosquatted PyPI packages hijacking Bittensor staking (August 2025) — [GitLab](https://about.gitlab.com/blog/gitlab-uncovers-bittensor-theft-campaign-via-pypi) CLAIMED
  - bittensor-wallet 4.0.2 was compromised on PyPI on 2026-03-17 — [StepSecurity](https://www.stepsecurity.io/blog/bittensor-wallet-4-0-2-compromised-on-pypi---backdoor-exfiltrates-private-keys) CLAIMED

### Inferences
- **Reply bot design:** answer in text (verdict, top finding, confidence, report ID), not a link; put the dashboard link in a pinned post or profile.
  - At $0.015 per reply plus about $0.005–0.010 in reads, 1,000 verdicts cost about $20–25. With a link in every reply, the same 1,000 cost about $200 or more. This is my arithmetic from VERIFIED unit prices.
  - Rate-limit replies per user and require the skill URL to come from a known registry.
- **Treat the bot as attack surface.** The Bankr/Grok Morse-code incident shows that a bot reading arbitrary X replies can be prompt-injected, and skill files are themselves the injection vector we are scanning for. The bot must never act on instructions found in a skill or a reply, and should never be agent-to-agent triggerable. A public red-team of our own bot is itself content.
- **Leaderboard:** publish per-scanner (per-miner) precision, recall and false-positive rate on a fixed public set plus a rolling live set. This converts the subnet's competition into the "benchmark win" post type that drove Ridges' mindshare. It also answers the security community's first question: what is the false-positive rate?
- **Miner success stories** suit the Bittensor audience (podcasts like Ventura Labs feature builders), but they are noise to security buyers. Keep them on the subnet or community account, separate from the research brand account.
- **Two-account split:** a research brand (reports, leaderboard, bot), written in neutral security language with no token talk, plus a subnet or community account (emissions, miners, staking). This follows the "keep token talk out of ads" rule in Q3 and limits shill perception (Q6). This is a suggestion from the evidence, not a sourced precedent.

### Gaps
- No precedent was found of a security-scanning reply bot on X, or of growth metrics for any security bot. Only crypto bots (Bankr, AIXBT) were documented.
- No engagement data comparing leaderboard posts with report threads for security brands.
- Whether X's automation rules restrict unsolicited bot replies, as opposed to replies to an explicit tag, was not checked.

## Q5. Metrics and cadence: KPIs and benchmarks

### Takeaway
Benchmarks are per follower and very low:
- **X median:** about 0.03% per post in 2025 (Rival IQ/Quid).
- **X average:** about 0.12% (Socialinsider 2025).
- **Facebook average:** about 0.15% (Socialinsider 2025).

Median brands post about 2–3 times a week. For a subnet, the KPIs that matter sit below social: net TAO flow (which drives emissions), number of alpha holders and traders, active miners, verdicts served by the bot, and GitHub stars and installs of the free scanner.

### Cited Findings
- **Rival IQ/Quid 2026 report, median engagement rate per post:** X 0.03% in 2025, double 0.015% in 2024. Facebook flat (value in a chart I could not read). Median posts per week: Facebook 3.0, X 2.24 (X is inferred from placement on the page). Sample: 150 random companies per industry from a 200k database, organic and paid posts, engagement = interactions ÷ followers — [Quid 2026 report](https://www.quid.com/knowledge-hub/resource-library/blog/2026-social-media-industry-benchmark-report) VERIFIED
- **Rival IQ 2025 report (posted 2025-02-25):** X engagement fell 48% year over year and X posting fell 33%. In Financial Services, X engagement doubled and posting nearly doubled. Tech & Software engagement dipped on all channels. Companies were chosen with 25k–1M Facebook fans — [Rival IQ](https://rivaliq.com/blog/social-media-industry-benchmark-report/) VERIFIED
- **Socialinsider, average engagement rate by followers (organic only):**
  - Facebook: 0.15% in 2024 and 2025; 0.13% in Q3 2026.
  - X: 0.15% in 2024, 0.12% in 2025, 0.10% quarterly.
  - Average posts per month in 2025: Facebook 24 (down from 47), X 70 (up from 50).
  - Sample: 71.9M Facebook posts and 10.3M X posts.
  - The page's own date range and follower-tier limits are internally inconsistent.
  — [Socialinsider](https://www.socialinsider.io/social-media-benchmarks) VERIFIED
- **Buffer:** median Facebook engagement rate 3.6% on its own method (52M+ posts), which is not comparable with per-follower rates. Median posting across platforms is 1.97 posts per week — [Buffer Facebook benchmarks](https://buffer.com/resources/facebook-benchmarks/) CLAIMED; [Buffer stats](https://buffer.com/resources/social-media-marketing-statistics/) CLAIMED
- **Paid benchmarks for KPI targets:** X engagement 0.59% and conversion 0.02% (EnrichLabs 2025) — [Hootsuite](https://blog.hootsuite.com/twitter-ads) VERIFIED
- **Bittensor-native KPIs and their reference points, from [FalconX](https://falconx.io/newsroom/state-of-bittensor-subnet-adoption-trends-network-mechanics-and-covenants-departure), VERIFIED:**
  - net TAO flow (EMA)
  - number of traders: only 9 subnets exceed 1,000
  - top-20-holder concentration
  - AMM 2% depth: only 4 subnets exceed $1M
  - miner incentive burn: 67 of 128 subnets burn 99%+
- **Product KPIs used publicly by top subnets:** API users, tokens per day, revenue, GPUs rented, app users — [Altcoinbuzz](https://www.altcoinbuzz.io/cryptocurrency-news/top-10-bittensor-subnets-by-mindshare/) VERIFIED
- **Security-brand KPIs used publicly:** organizations protected (7,500 → 20,000+), attacks blocked per week — [Socket press release](https://socket.dev/blog/socket-raises-60m-series-c-press-release) CLAIMED

### Inferences
- **Suggested KPI tree:** north star = net TAO flow (30-day EMA) plus registered-miner count. Leading indicators, in this order:
  1. bot verdicts per week
  2. unique skill URLs scanned
  3. dashboard clicks from X
  4. scanner GitHub stars and installs
  5. report-post bookmarks and reposts (bookmarks signal security-practitioner intent better than likes)
  6. press pickups per report
  7. mentions by the analyst accounts and podcasts from Q1
- **Targets:** expect about 0.03–0.12% per-follower engagement on X as normal. Beating the 0.12% Socialinsider average on report posts is a reasonable bar.
- **Cadence that fits the benchmarks:**
  - X: 1 flagship weekly report thread, 2–4 shorter posts a week (leaderboard deltas, incident alerts), plus the bot running continuously. This is above the 2–3 per week brand median but below Socialinsider's 70-per-month average.
  - Facebook: 1–3 posts a week of repurposed "is this skill safe" content in builder groups.
- Report numbers with definitions and a fixed denominator (skills scanned this week), as Snyk did. Otherwise the KPI becomes the next misquoted headline.

### Gaps
- No engagement benchmarks specific to crypto, Bittensor or security accounts. Third-party benchmarks are brand-wide medians and are not comparable across vendors.
- The exact 2025 Rival IQ Facebook median could not be read (the PDF exceeds the fetch size limit).
- No public data on typical click-through from X posts to dashboards for dev-tool brands.

## Q6. Risks: crypto-shill perception, platform reach changes, disclosure ethics

### Takeaway
The biggest risks:
- **Credibility with security people.** Bittensor's own history of malicious-package wallet drains (2024 and 2026) and governance fights (the April 2026 Covenant exit) will be visible to skeptics. A token-flavoured voice will read as shilling.
- **Platform dependence.** Link throttling on X, falling Facebook organic reach, and bot suspensions (Bankr in October 2025) are all out of our control.
- **Disclosure norms vary.** Snyk published author handles and skill URLs in an IOC table; The Hacker News named skills but not publishers; ClawHub added user reporting with auto-hide. A wrong public accusation from a scanner with a non-zero false-positive rate would be the most damaging single event.

### Cited Findings
- **Bittensor security incidents a security audience will know:**
  - The July 2024 malicious PyPI release (about $8M drained) — [The Block](https://www.theblock.co/post/303547/bittensor-exploit) CLAIMED; also catalogued by a crypto-skeptic tracker — [Web3 is Going Great](https://www.web3isgoinggreat.com/single/bittensor-wallet-drain) CLAIMED
  - August 2025 typosquats — [GitLab](https://about.gitlab.com/blog/gitlab-uncovers-bittensor-theft-campaign-via-pypi) CLAIMED
  - bittensor-wallet 4.0.2 compromise in March 2026 — [StepSecurity](https://www.stepsecurity.io/blog/bittensor-wallet-4-0-2-compromised-on-pypi---backdoor-exfiltrates-private-keys) CLAIMED
- **Governance and centralization narrative:** in April 2026 Covenant cited too much control by co-founder Jacob Steeves when it left. Steeves disputed this, and a third party reportedly found the Covenant post was entirely AI-written — [FalconX](https://falconx.io/newsroom/state-of-bittensor-subnet-adoption-trends-network-mechanics-and-covenants-departure) VERIFIED
- **Critics' framing of crypto AI agents:** "chatbots with meme coins attached" — [Decrypt on AIXBT](https://decrypt.co/299393/what-is-aixbt-ai-crypto-influencer) CLAIMED
- **Platform risk:**
  - Bankrbot's X suspension in October 2025 (restored after backlash) — [The Block](https://www.theblock.co/post/374119/bankr-back-live-x) CLAIMED
  - link reach on X (see Q4) — [Mediaite](https://www.mediaite.com/media/news/elon-musk-admits-x-is-throttling-links-effectively-limiting-people-from-reading-news/) CLAIMED
  - Facebook views per post down about 17% — [Socialinsider](https://www.socialinsider.io/social-media-benchmarks) VERIFIED
  - X API prices changed twice in about 6 months (pay-per-use test in October 2025; reported April 2026 rate change) — [TechCrunch](https://techcrunch.com/2025/10/21/x-is-testing-a-pay-per-use-pricing-model-for-its-api/) CLAIMED; [X docs](https://docs.x.com/x-api/getting-started/pricing) VERIFIED ("Prices are subject to change")
- **Disclosure practices:**
  - Snyk named author handles (for example zaycv, Aslaep123, pepe276, moonshine-100rze), a GitHub user hosting unreleased malicious skills, and full skill URLs. It also noted that malicious skills are often republished under new IDs or authors — [Snyk](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/) VERIFIED
  - The Hacker News named skills and themes but not publishers — [THN](https://thehackernews.com/2026/02/researchers-find-341-malicious-clawhub.html) VERIFIED
  - Koi reported the skills to ClawHub for removal — [Koi via search](https://koi.ai/blog/clawhavoc-341-malicious-clawedbot-skills-found-by-the-bot-they-were-targeting) CLAIMED
  - ClawHub's response: signed-in users can flag skills (up to 20 active reports each); skills with more than 3 unique reports are auto-hidden; publishing requires a GitHub account at least one week old — [THN](https://thehackernews.com/2026/02/researchers-find-341-malicious-clawhub.html) VERIFIED
  - The OpenSSF Malicious Packages repository collects reports in OSV format and has a GitHub-issue path for packages wrongly flagged. Registries usually remove packages without a public record, which is the gap the repository fills — [OpenSSF malicious-packages README](https://raw.githubusercontent.com/ossf/malicious-packages/main/README.md) CLAIMED; [OpenSSF intro, 2023-10-12](https://openssfv2.lfprojects.linuxfoundation.org/blog/2023/10/12/introducing-openssfs-malicious-packages-repository/) CLAIMED
- **Detection limits are public knowledge:**
  - Koi warned that Clawdex will not catch every malicious skill — [Koi via search](https://koi.ai/blog/clawhavoc-341-malicious-clawedbot-skills-found-by-the-bot-they-were-targeting) CLAIMED
  - Unit 42 found five skills that bypassed ClawHub's automated scanning — [Unit 42](https://unit42.paloaltonetworks.com/openclaw-ai-supply-chain-risk/) CLAIMED

### Inferences
- **Disclosure policy to publish before the first report (derived from the practices above):**
  1. Report to the registry first (ClawHub flagging, the registry's security contact) and submit OSV records to OpenSSF.
  2. Publicly name only skills confirmed malicious by human review, and say so (as Snyk did with "confirmed through human review").
  3. Label scanner-only verdicts "suspicious", never "malicious".
  4. Name publisher handles as IOCs, never real-world identities.
  5. Offer a visible appeal or false-positive channel.
  6. Delay naming until takedown, or a fixed short window, unless users are actively being harmed (the "still live" case).
- **Anti-shill measures:**
  - The research brand never mentions price, APY or staking.
  - Methodology and datasets are open (Snyk released its dataset).
  - The false-positive rate sits next to every headline number.
  - Acknowledge Bittensor's own PyPI incidents openly. They are a credible origin story ("our ecosystem got hit; we built the scanner") rather than something to hide.
- **Platform hedges:** keep an owned channel (email list, RSS of weekly reports, GitHub), and mirror the bot on Farcaster or Discord. Budget for X API price changes.

### Gaps
- No survey or dataset measuring how security practitioners view crypto-funded security tools. The shill-perception risk is inferred, not measured.
- No documented case of a scanner vendor being harmed by a public false-positive accusation about an agent skill. No legal analysis of naming publishers (defamation and jurisdiction) was found.
- ClawHub's or skills.sh's current published vulnerability-disclosure policy was not found or read.
