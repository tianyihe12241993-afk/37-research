# C — Market facts: hosting/compute layer vs outcome/service layer

Compiled 2026-11-23 (UTC). Web research only; no accounts, no sign-ups.

**How to read the evidence tags**
- **[P]** = I fetched the vendor's / filer's own page on 2026-11-23 and read the number there.
- **[S]** = the number came from a web-search result summary that cites the URL. I did not open the page myself. Treat it as one step weaker than [P].
- **[EST]** = a third-party estimate (Sacra, aggregators, competitor pages) or a company's own claim with no audit. It is **not** a reported financial.
- "src date" = publication or as-of date of the source. Every number was accessed 2026-11-23.

---

## 0. Summary price table (per business / per site / per unit)

| Layer | Offer | Price | Tag | Source (src date) |
|---|---|---|---|---|
| Outcome: DFY local marketing | Scorpion (legal / home services) | $1.5k–$10k+/mo mgmt + ad spend; setup $5k–$50k; 12-mo contract for SEO/web | [EST] competitor + review sites | rebolthq.com/alternatives/scorpion-alternatives; 12amagency.com/?p=22631 (2026); scorpion.co FAQ (12-mo) |
| Outcome: DFY local marketing | Hibu One | $449/mo listed; older: ~$99/mo website + $99–$399 setup (up to $499), 12-mo term | [S]/[EST] | capterra.com/p/207701/Hibu/ (2026); top10.com/website-builders/reviews/hibu; tech.co |
| Outcome: SMB SaaS + DFY | Thryv | Starter $99/mo, Signature $399/mo; older bundles $244–$646/mo; website add-on $19/mo | [S] | capterra.com/p/156926/Thryv/pricing/ (2026); pricingsaas.com/companies/thryv |
| Outcome: reviews/messaging | Podium | Core $399/mo, Pro $599/mo (2025 public list); real bills $500–$800/mo | [S]/[EST] | quo.com/blog/podium-pricing/; socialpilot.co/reviews/podium-pricing |
| Outcome: reviews/messaging | Birdeye | $299–$449 per location/mo, annual | [EST] | costbench.com/compare/birdeye-vs-podium/; searchatlas.com/birdeye-vs-podium |
| Outcome: contractor-niche sites | Managed contractor site services | $97–$197/mo (small shops); B12 $199/$399/mo; agency-managed (Blue Corona etc.) $500–$2,500/mo; Footbridge contractor program $249/mo | [EST] vendor pages | b12.io/contractor-website-design/website-cost; footbridgemedia.com/buymax/ |
| Outcome: one-time builds | GoDaddy Website Design Service | ~$499+ one-time + annual hosting | [S] | godaddy.com/resources/skills/how-much-does-a-website-cost |
| Outcome: agency avg fee | Agencies/freelancers, local SEO | avg $1,779 per client per month (2019 survey) | [S] dated | brightlocal.com/research/local-search-industry-survey-2019/ |
| DIY builder | Wix Premium | Light $17.77, Core $29.77, Business $39.77, Business Elite $159.77 /mo (annual; page showed GST, likely non-US locale) | [P] caveat locale | wix.com/plans (fetched 2026-11-23) |
| DIY builder | GoDaddy Website Builder | from $10.99–$11.99/mo | [S] | godaddy.com/websites/website-builder/plans-and-pricing |
| DIY builder | Web.com | intro $2–$4 first month, renews ~$19.99–$32.95/mo | [S] | websitebuilderexpert.com/website-builders/web-com-pricing/ |
| AI site builder | Durable | Free; Launch $25/mo ($22 annual); Grow $49/mo ($41 annual); hosted on Cloudflare | [P] | durable.com/pricing (fetched 2026-11-23) |
| AI site builder | Hostinger AI builder | $2.99/mo on 48-mo term, $11.99 month-to-month, renews $7.99–$10.99; Horizons (app builder) $6.99–$9.99/mo | [S] | tech.co/website-builders/hostinger-website-builder-pricing |
| AI site builder | 10Web | ~$10–$14/mo entry; agency from $42.50/mo for 10 sites; hosting on Google Cloud (review sites) | [S] | 10web.io/ai-website-builder/pricing; techradar.com/computing/software/10web |
| AI app builder | Lovable Pro | $25/mo, 100 credits + 5/day; extra 50 credits $15 | [S] | lovable.dev/pricing; docs.lovable.dev/introduction/plans-and-credits |
| AI app builder | Bolt.new Pro | $25/mo, ~10M tokens; Teams $30/member | [S] | bolt.new/pricing |
| AI app builder | v0 | $0 / $20 / $30 per user / $100 per user tiers (credit-based); $20 tier reportedly being retired | [S] | v0.app/docs/pricing; vercel.com/blog/updated-v0-pricing |
| AI app builder hosting | Replit deployments | Autoscale from $1/mo (Core); Reserved VM from $20/mo | [S] | docs.replit.com/billing/deployment-pricing |
| Commodity static | Cloudflare Pages / Workers static assets | $0; static-asset requests "free and unlimited"; Pages free: 500 builds/mo, 100 projects, 20k files/site | [P] | developers.cloudflare.com/pages/platform/limits/; developers.cloudflare.com/workers/platform/pricing/ |
| Commodity static | Netlify | Free 300 credits; Personal $9; Pro $20 (3,000 credits); bandwidth ≈ $0.13/GB | [P] | netlify.com/pricing |
| Commodity static | Vercel | Hobby $0 (100 GB transfer, 200 projects); Pro $20/mo (1 TB, $0.15/GB over) | [P] | vercel.com/pricing; vercel.com/docs/plans/hobby (updated 2026-11-12) |
| Commodity static | GitHub Pages | $0; 1 GB site, 100 GB/mo soft bandwidth; **not allowed for running an online business / commercial SaaS** | [P] | docs.github.com/.../github-pages-limits |
| Commodity VPS | Hetzner Cloud | Regular Performance from €5.49/mo; Cost-Optimized from €5.99 ("currently not available"). CX23 went €2.99 → €3.99 (1 Apr 2026) → €5.49 (15 Jun 2026, new orders) | [P] page; [S] history | hetzner.com/cloud; tomshardware.com (Apr 2026); docs.hetzner.com/general/infrastructure-and-availability/price-adjustment/ |
| Commodity VPS | DigitalOcean Basic | $4/mo (512 MiB, 1 vCPU, 10 GiB); $6/mo (1 GiB) | [P] | digitalocean.com/pricing/droplets |
| Commodity VPS | Vultr | $2.50/mo (0.5 GB, IPv6-only), $3.50 with IPv4, $5/mo (1 vCPU/1 GB) | [S] (vultr.com returned 403) | g2.com/products/vultr/pricing; getdeploying.com/vultr (checked Jul 2026) |
| Commodity VPS | Contabo Cloud VPS 4 | 4 vCPU / 8 GB / 100 GB for ~€4.40–€5.50/mo (24-mo effective vs headline); setup fee on monthly term | [P] page hard to parse | contabo.com/en/vps/ |
| Commodity container | Fly Machines | shared-cpu-1x 256 MB $2.19/mo; 1 GB $6.70/mo; stopped = $0.15/GB rootfs | [P] | docs.fly.io/about/pricing |
| Agent sandbox | E2B | $0.0504/vCPU-h + $0.0162/GiB-h; Pro $150/mo + usage; Enterprise min $3,000/mo | [P] | e2b.dev/pricing |
| Agent sandbox | Daytona | $0.0504/vCPU-h, $0.0162/GiB-h RAM, $0.000108/GiB-h disk; $200 free | [P] | daytona.io/pricing |
| Agent sandbox | Modal Sandboxes | $0.1419/physical-core-h (=2 vCPU) and $0.0240/GiB-h (3x non-preemptible list); Team plan $250/mo | [P] | modal.com/pricing |
| Agent sandbox | Vercel Sandbox | $0.128/h **active** CPU, $0.0212/GB-h provisioned memory, $0.60 per 1M creations; Hobby 5 CPU-h free | [P] | vercel.com/docs/sandbox/pricing (updated 2026-09-10) |
| Agent sandbox | Cloudflare Containers/Sandbox | $0.000020/vCPU-s active (=$0.072/vCPU-h), $0.0000025/GiB-s (=$0.009/GiB-h), $5/mo Workers Paid base | [P] | developers.cloudflare.com/containers/pricing/ |
| Agent sandbox | CodeSandbox SDK (Together AI) | ~$0.1486/h on-demand credit-hour; Pico VM 5 credits/h = $0.0743/h | [S] | codesandbox.io/docs/sdk/pricing |

**Per-site cost of a small static brochure site on commodity infrastructure:** $0 at Cloudflare Pages / Workers static assets (unlimited static requests, 100 projects per account), $0 at Netlify / Vercel Hobby within caps. If you pack sites onto a paid plan, the marginal cost is about $0. On a $4–$6/mo VPS holding dozens of static sites it is cents per site per month. *(My arithmetic from the [P] rows above, not a quoted figure.)* Domain registration (~$10–$20/yr) is usually the largest real per-site cost. [EST, not sourced here]

Commodity price ratios (my arithmetic from the table): a contractor paying $99–$449/mo for a done-for-you site and presence package pays about 20–100x what a $4–$6 VPS costs, and effectively infinitely more than the $0 static hosting cost.

---

## 1. Done-for-you web presence for local service businesses

### Prices and models
- **Scorpion** does not publish prices. Third-party figures: legal clients pay $3k–$10k+/mo in management retainers (12amagency.com/?p=22631, 2026, [EST]). Home-services clients pay $1.5k–$10k+/mo in management plus ad spend, and setup runs $5k–$50k. The home-services figures come from a competitor's comparison page and are unverified (rebolthq.com/alternatives/scorpion-alternatives, [EST]). Scorpion's own FAQ says marketing technology and SEO "typically requires a 12-month contract" and ads are month-to-month (scorpion.co, via search, [S]).
- **Hibu**: Capterra and Software Advice list "Hibu One" at **$449/mo** (capterra.com/p/207701/Hibu/, 2026, [S]). Older reviews give "Smart Sites from $99/mo plus set-up fees", with design fees of $99–$399 (top10.com/website-builders/reviews/hibu; tech.co, undated, [S]). A competitor claims up to a $499 design fee plus $99+/mo on a 12-month commitment ([EST]).
- **Thryv**: Starter $99/mo, Signature $399/mo ([S], capterra.com/p/156926/Thryv/pricing/, 2026). Older bundles ran $244–$646/mo, with a website add-on at $19/mo (pricingsaas.com/companies/thryv, [S]).
- **Web.com (absorbed Yodle in 2016, smallbiztrends.com 2016-03)**: DIY plans have intro prices of $2–$4 for the first month, renewing at roughly $19.99–$32.95/mo. Local listings cost $15–$20/mo and PPC starts at $300 (websitebuilderexpert.com/website-builders/web-com-pricing/, [S]). I found no current Yodle-branded DFY price.
- **Yodle (historic, S-1 filed 2014-07-07)**: about 45,000 local businesses served. 2013 revenue was $162M, up from $132M in 2012 (foxbusiness.com coverage, [S]). Monthly average revenue retention was **97.5%** for "tenured" direct customers, i.e. those kept past year 1 (sec.gov/Archives/edgar/data/1382605/000119312514262256/d721498ds1.htm, [S]). Implied ≈ 26% annual revenue loss *even among survivors of year 1*. *(My arithmetic: 0.975^12 = 0.74.)*
- **ReachLocal (now Gannett LocaliQ)**: active advertisers were 11.6k (2008), 14.7k (2009), 16.9k (2010), 19.1k (2011), 22.0k (2012), 23.9k (2013) and 20.8k (2014) (10-K FY2012 and FY2014, sec.gov, [S]). **Gannett Digital Marketing Solutions (LocaliQ)** core platform revenue was **$114.0M in Q3 2025** (GCI Q3 2025 release, s202.q4cdn.com/.../GCI-Q3-2025-EX-99-1..., [S]).
- **Podium**: Core $399/mo, Pro $599/mo (2025 public list), with real bills of $500–$800/mo (quo.com/blog/podium-pricing/, socialpilot.co, [S]/[EST]). Podium claims **$150M "AI agent ARR"** (Oct 2026, company-reported, AI products only; dealroom.co/news/165152..., runtimewire.com, [S]). Sacra estimated total revenue at $389M in 2023 ([EST], sacra.com/research/podium).
- **Birdeye**: $299–$449 per location per month on annual billing (costbench.com, [EST]). The company claims **>$100M ARR** (birdeye.com press / blog "celebrating-100m-arr-milestone", date not captured, [S]).
- **Duda (agency white-label platform)**: Agency plan ~$52/mo annual or $59–$69 monthly, including 4 sites. Additional sites cost ~$17–$19/mo each, and White Label is $149/mo plus per-site fees (duda.co/plans; usagepricing.com/blueprint/duda, [S]). I found no public revenue or ARR figure. This sets the wholesale per-site cost an agency pays: **~$17/site/month**.
- **Contractor-niche vendors**: managed contractor-site services cost $97–$197/mo. B12 lists Professional at $199/mo and Advanced at $399/mo plus optional setup. Agency-managed sites (Service Direct, Blue Corona, Contractor 20/20) cost $500–$2,500/mo (b12.io/contractor-website-design/website-cost, [EST] vendor pages). Footbridge Media's contractor marketing program is $249/mo (footbridgemedia.com/buymax/, [S]).
- **GoDaddy design service**: about **$499+ one-time** plus annual hosting (godaddy.com/resources/skills/how-much-does-a-website-cost, [S]). GoDaddy Pro freelancer listings run $695–$3,500 per build ([S]).
- **Agency average fee**: agencies and freelancers are paid an **average $1,779 per client per month** (BrightLocal Local Search Industry Survey **2019**, [S], dated).

### Public-company scale and churn signals (outcome layer)
- **Thryv FY2025**: SaaS revenue **$461.0M (+34.2%)**. Marketing Services (legacy print and DFY) **$324.0M (−32.6%)**. SaaS clients ~100k at end-2025, down from 106k at end-Q2 2025. Seasoned NRR **94%** at end-2025, after 103% in Q2 2025. Thryv plans to exit Marketing Services fully by end-2028. Management says churn is "higher among micro-businesses and smaller-spend customers." 2026 guide: SaaS $461–471M, Marketing Services $150–160M. Sources: businesswire.com/news/home/20260226660000/en (2026-02-26); fool.com Q2 2025 (2025-07-31); aol.com Q4 call summary. [S]
- **Yelp FY2025**: revenue **$1.46B (+4%)**. Services advertising (home and local services) **$948M (+8%)**. Restaurants/Retail/Other $444M (−6%). Paying advertising locations fell 3%, while average revenue per location hit a record. CPC rose 10%. Source: yelp-ir.com release (2026-02-12) and Q4 2025 shareholder letter. [S]
- **GoDaddy FY2025**: revenue **$4.951B (+8.3%)**. Applications & Commerce **$1.889B (+14.3%)**, Core Platform $3.062B (+4.9%). **20.42M customers (−0.4%)**, ARPU **$242** (vs $220). Customers spending >$500/yr are ~10% of the base, and that cohort is tied to >85% retention. Airo has 25 agents in production. Source: GDDY Q4 2025 earnings release, s23.q4cdn.com/406380394/files/doc_financials/2025/q4/GDDY-Q4-2025-Earnings-Release.pdf (2026-02-24). [S]
- **Wix FY2025**: revenue **$1.993B**, bookings $2.07B (both +13%), ARR $1.836B (+14%). Creative Subscriptions $1.41B, Business Solutions $583.3M. Base44 (AI app builder) had ~$59M ARR at end-2025 and "recently reached $100M ARR". Source: sec.gov 6-K FY2025 (sec.gov/Archives/edgar/data/1576789/000162828026014406/...), wix.com press room (2026 Q1). [S]
- **Squarespace**: taken private by Permira (~$7.2B, closed Oct 2024). Last public figures: FY2023 revenue $1.01B, Q2 2024 ARRR $1.18B. LSEG estimates 2025 EBITDA at $340M. No 2025 revenue reported. (techcrunch.com 2024-05-13; stockopedia, [S]/[EST])
- **Vendasta churn study (2015, >275k SMB marketing customers across providers)**: annualized churn ~**28%** for digital products under $100/mo and ~**50%** for products above $100/mo. A separate ~100k-SMB study found 78% of SMBs buying 4 products were retained at 2 years, vs 30% buying 1 product (localogy.com 2015-04; vendasta.com/blog/vendasta-client-churn-study/, [S], **dated and vendor-sourced**).

### Market size (all estimates; scope differs wildly)
- US Web Design Services (IBISWorld): **$18.9B in 2026**, 0.6% CAGR 2021–26, ~161k businesses, highly fragmented with no firm above 5% share. An older IBISWorld page listed **$43.5B for 2024**, a definitional conflict I could not resolve (ibisworld.com/united-states/market-size/web-design-services/4586/, [EST]).
- Global "website builder" market estimates run **$2.8B–$11.6B for 2025** depending on the firm: Custom Market Insights 2.8, Grand View 4.7, TBRC 5.82, Next Move 11.57 ([EST], grandviewresearch.com/industry-analysis/website-builder-market-report etc.). Sanity check: Wix alone reported $1.99B revenue and GoDaddy A&C $1.89B in FY2025, so the low-end estimates look too low. *(My observation.)*
- US local advertising (BIA Advisory): 2026 forecast **$184.5B** (April 2026), revised to **$186.1B** including $9.7B political. Digital is $104.1B vs traditional $80.4B, and BIA projects ~$220B by 2030 (tvtechnology.com; bia.com press release, 2026, [S]). This is total local ad spend, not websites.
- Messari / Escape Velocity "State of DePIN 2025" (for contrast with section 5): ~**$72M** on-chain revenue for the entire DePIN sector in 2025 (cointelegraph.com, Jan 2026, [S]).

---

## 2. AI website / app builders

| Builder | Price | Hosting of generated sites | Revenue / usage (date, tag) |
|---|---|---|---|
| Durable | Free; Launch $25/mo ($22 annual); Grow $49/mo ($41 annual) [P] | "All Durable domains are hosted on ... Cloudflare" [P] durable.com/pricing | No official revenue figure. StartupHub models ~$3.7M ([EST], low confidence). Company claimed 1M sites generated in its first 4 months (durable.com blog, 2023, [S]). |
| 10Web | ~$10–$14/mo entry; agency from $42.50/mo for 10 sites [S] | Managed 10Web cloud hosting, reported to run on Google Cloud [S] | none found |
| Hostinger AI builder / Horizons | $2.99/mo (48-mo) to $11.99 month-to-month; Horizons $6.99–$9.99/mo [S] | Hostinger's own infrastructure (own hosting company) | Hostinger 2025 revenue **€275.4M (+51%)**, 4.6M customers. Horizons had **>800k customers** by end-2025 (hostinger.com blog; webhosting.today 2026-02-18, [S]) |
| Wix (AI builder; Base44) | Premium $17.77–$159.77/mo [P, locale caveat] | Wix's own infrastructure | Wix FY2025 $1.993B. Base44 $59M ARR at end-2025, then $100M ARR (early 2026) [S] |
| Lovable | Pro $25/mo [S] | **Lovable Cloud**: Lovable-managed hosting at `<project>.lovable.app`, with a backend built on Supabase managed by Lovable. Projects can migrate to managed or self-hosted Supabase (docs.lovable.dev/features/cloud; supabase.com/kb, [S]) | $100M ARR Jul 2025, $200M Nov 2025, $400M Feb 2026 (confirmed to TechCrunch), ~$500M Jun 2026, reportedly tracking to $600M by Aug 2026 (aimagazine.com). Later figures are [EST]. |
| Bolt.new (StackBlitz) | Pro $25/mo (~10M tokens), Teams $30/member [S] | Originally Netlify: **>1M AI-generated sites deployed to Netlify Nov 2024–Mar 2025** (netlify.com press 2025-03-26, [P]). Now **Bolt Cloud / Bolt hosting** is the default for new projects, Netlify optional (support.bolt.new/cloud/hosting, [S]) | $40M ARR Mar 2025 (Sacra / company). No confirmed 2026 figure [S]. |
| v0 (Vercel) | $0 / $20 / $30 per user / $100 per user, credit-based [S] | Vercel | v0 ~$42M ARR Feb 2025 (Sacra [EST]); >4M users as of Feb 2026 (Sacra). Vercel total ARR ~$340M Feb 2026 (Forbes via TechCrunch 2026-04-13, [S]); ~$500M Jul 2026 and ~$600M Oct 2026 are **anonymous-source [EST]** (valueaddvc.com 2026-11-06). |
| Replit | Core plan + deployments: Autoscale from $1/mo, Reserved VM from $20/mo [S] | Replit's own deployments (underlying cloud not confirmed) | Sacra estimates ~$300M end-2025 and **~$525M annualized Apr 2026**. $9B valuation in Mar 2026; target $1B ARR by end-2026 ([EST], sacra.com/research/replit-passes-500m-year/) |

**Agents as deployers:** Vercel says coding agents initiate **>30%** of deployments, rising to **>50%** by mid/Sept 2026, up from <3% six months earlier (vercel.com/blog/agentic-infrastructure; digitalapplied.com 2026-06-19, [S]). About 60% by Oct 2026 per a CEO interview ([S] secondary). Sacra estimates Claude Code accounted for 75% of agent-initiated deploys in Apr 2026 ([EST]).

Pattern (my observation from the table, not a quoted claim): AI builders either own their hosting (Wix, Hostinger, Lovable Cloud, Bolt Cloud, Replit, v0→Vercel) or sit on a commodity CDN (Durable→Cloudflare). Bolt **moved off** Netlify-by-default onto its own hosting. Hosting is bundled into the builder subscription and is not sold separately.

---

## 3. Commodity hosting price floor
(See the table in section 0. All [P] rows were fetched 2026-11-23.)

- **Cloudflare**: Workers Free gives 100k requests/day. Workers Paid has a $5/mo minimum, includes 10M requests and 30M CPU-ms, then $0.30/M requests and $0.02/M CPU-ms. **"Requests to static assets are free and unlimited."** Pages Free: 500 builds/mo, 100 projects/account, 20,000 files/site.
- **Netlify**: Free (300 credits), Personal $9 (1,000), Pro $20 (3,000). Rates: 20 credits/GB bandwidth (≈$0.13/GB), 2 credits per 10k requests, 15 credits per production deploy.
- **Vercel**: Hobby $0 with 100 GB transfer, 1M function invocations, 4 active CPU-h and 200 projects; once caps are exceeded usage pauses and no extra usage can be bought. Pro $20/mo + $20 credit, 1 TB transfer then from $0.15/GB.
- **GitHub Pages**: $0, 1 GB site, 100 GB/mo soft bandwidth, 10 builds/h. Explicitly "not intended for or allowed to be used as a free web-hosting service to run your online business".
- **VPS**: DigitalOcean $4/mo (512 MiB) and $6/mo (1 GiB). Vultr $2.50–$5/mo [S]. Hetzner from €5.49/mo after **two 2026 price rises**: CX23 €2.99→€3.99 on 2026-04-01 (all customers) and →€5.49 on 2026-06-15 (new orders/rescales). Larger CPX/CCX tiers rose +107% to +204% in the June round, attributed by press to the AI-driven memory crunch (tomshardware.com; docs.hetzner.com; webhosting.today 2026-06-18, [S]). Contabo: 4 vCPU / 8 GB for ~€4.40–€5.50/mo [P]. Fly.io: 256 MB machine $2.19/mo [P].
- **Floor conclusion (my arithmetic):** a static small-business site costs **$0** in hosting at three major providers. A dynamic site on its own VPS costs **$2–$7/mo**.

---

## 4. Agent sandboxes / code-execution market

Normalized per vCPU-hour and per GiB-hour (computed from [P] per-second rates on 2026-11-23):

| Provider | vCPU-h | GiB-h RAM | Notes |
|---|---|---|---|
| E2B | $0.0504 | $0.0162 | Pro $150/mo + usage, 100 concurrent, 24 h sessions; Enterprise $3k/mo minimum |
| Daytona | $0.0504 | $0.0162 | + $0.000108/GiB-h disk; $200 free credit |
| Modal Sandboxes | $0.071 (=$0.1419 per physical core of 2 vCPU) | $0.0240 | 3x list price for non-preemptible capacity |
| Vercel Sandbox | $0.128 **active-CPU** only (I/O wait not billed) | $0.0212 provisioned | $0.60 per 1M creations; Pro 10k concurrent |
| Cloudflare Containers / Sandbox | $0.072 active | $0.009 provisioned | GA 2026-04-13; instance sizes from lite (1/16 vCPU, 256 MiB) to standard-4 (4 vCPU, 12 GiB) |
| CodeSandbox SDK (Together AI) | ~$0.0743/h for the smallest "Pico" VM; $0.1486 per credit-hour on-demand [S] | — | acquired by Together AI Dec 2024 |
| Fly Machines (general) | shared-cpu-1x 1 GB = $6.70/mo ≈ $0.0093/h | — | not sandbox-specific |

Comparison (my arithmetic): a Hetzner/DO VPS at ~$4–$6/mo for 1 vCPU is roughly $0.006–$0.008/h, so sandbox vendors charge about **6–10x commodity VPS** per vCPU-hour. Customers pay for fast start, isolation, SDK and concurrency, not for raw CPU.

**Public usage / revenue:**
- **E2B**: **>$100M ARR**, announced as its first revenue disclosure on 2026-11-05, up from ~$8M a year earlier. One headline says $120M, but the body text says $100M. It projects >$150M net new revenue this year. ~200k teams. **1B cumulative sandboxes by Jun 2026, 2B by Oct 2026**. 94 of the Fortune 100 have "signed up" (sign-up, not paid). $21M Series A Jul 2025, $38M raised total. (webull.com/news/15871750432908288; e2b.dev/customers; e2b.dev/blog/series-a, [S], company-reported)
- **Daytona**: $24M Series A (Feb 2026), then **$60M Series B at $1B** (Oct 2026). Claims revenue up ~25x Jan→Sep 2026 and monthly NRR ~135%. **Absolute revenue is not disclosed.** It earlier claimed a $1M forward run-rate within 3 months of launch (valueaddvc.com; alleywatch.com 2026-02, [S], company-reported).
- **Vercel**: >50% of deployments are agent-initiated (see section 2).
- **Modal / Cloudflare / CodeSandbox**: I found no sandbox-specific revenue.

---

## 5. Decentralized hosting / compute — real paying demand

- **Akash** (Messari via TokenPost, 2026-05-22, [S]; numbers below were read from the fetched TokenPost page [P-secondary]):
  - **Q1 2026 lease revenue $253,250 (−45% QoQ from $460,510)**. Total network fees $257,580 (−44%).
  - New leases 43,540 (+27.1%). **Average active leases 583** (−4.4% from 610). GPU utilization 33.7%.
  - Q4 2025 total network revenue **$463k**, down from $801k in Q4 2024 in USD terms (−42%), while AKT-denominated revenue rose 229% as AKT price fell ~87% ($2.79→$0.35) (tokenpost.kr/research/1231, [S]).
  - Akash's own Q1 2026 report claims "an all-time high of **$5 million in compute spend**" in the first 90 days of 2026 (akash.network/blog/akash-network-q1-2026-report/, 2026-04-01, [P]). The page does not define the metric, and its stats link is named "total-usd-spent", which suggests a cumulative figure. **This conflicts by ~20x with Messari's on-chain $253k.** One source reconciles it as on-chain lease fees vs total compute spend.
  - Burn-mint equilibrium went live 2026-03-23 (53,520 AKT burned by 2026-03-31).
  - Provider incentive programs returned 3,370,484 unused AKT to the community pool in 2025 (akash.network/blog/q4-2025-report/, [S]).
  - Prop 322 (May 2026) cut max inflation from 8% to 4% and raised the community-pool tax from 50% to 70% ([S]). I did not compute the USD value of emissions vs lease revenue (not verified).
  - No Q2 or Q3 2026 Messari Akash report was found.
- **Fleek**: **Fleek hosting was discontinued 2026-01-31** as Fleek pivoted to AI. Hosted sites went offline (docs.ipfs.tech/case-studies/fleek/; blog.ipfs.tech/2026-fleek-migration/; discuss.ipfs.tech, [S]). This is the closest prior to "decentralized static-site hosting as a product", and it shut down.
- **Flux**: no audited revenue found. Its app registry grew from 1,195 apps (2026-09-03) to 1,913 (2026-10-02), per a secondary article citing CoinGecko; how many of those apps pay is unknown ([S]). Flux's own 2026 post says DePIN compute revenues and tokens fell sharply in 2025 (runonflux.com/flux-against-the-world-state-of-compute-networks-2026/, [S]).
- **Fluence**: CPU marketplace claimed **>$1M ARR** with an $8M pipeline (Oct 2025, company PR). Total network revenue reached $1M on 2025-12-26, FLT and USD combined. Fluence says the CPU sales cycle was "longer than we expected" and GPU demand came faster (fluence.network/blog/fluence-2025-year-end-recap/, [S], company-reported).
- **ICP**: a tracker shows ~$946k gross revenue in 2026 (date range inconsistent, [EST], app.tokenomics.com). DFINITY proposed in Feb 2026 that 80% of cloud-engine revenue go to node providers ([S]).
- **Spheron**: claimed **$10M ARR** (Jul 2025), later >$13M at its TGE. Unaudited, company-reported ([S], coinfomania.com; mexc.com).
- **Aethir** (GPU, mostly AI and gaming, enterprise-sold): Messari put Dec 2024 ARR at ~$90.7M. The company reports 2025 revenue of **$127.8M** and $166M ARR by Q3 2025 (aethir.com/blog-posts/aethirs-2025-wrap-up..., [S], company-reported). A secondary article says $156M ARR in May 2026 ([EST]). This is enterprise GPU leasing, not web hosting.
- **io.net**: >$20M cumulative verifiable on-chain revenue since launch (blockeden.xyz, 2026-04-03, [S]). Market cap ~$53.5M per Messari profile (2026-10-29, [S]).
- **Sector**: Messari "State of DePIN 2025" put **total sector on-chain revenue at ~$72M for 2025** (cointelegraph.com, Jan 2026, [S]).
- **Comparison (my arithmetic)**: E2B's single-company ARR (>$100M, Nov 2026) is larger than the entire DePIN sector's 2025 on-chain revenue (~$72M). Akash's quarterly on-chain lease revenue ($253k) is about 1% of one quarter of E2B's ARR (~$25M), i.e. roughly 1/100.

---

## 6. Local-business willingness to pay / churn drivers

- **Clutch "State of Small Business Websites 2025"** (406 US SMB owners, survey 2025-08-05, clutch.co/resources/state-of-small-business-websites-2025, [P]):
  - 83% have a website (64% in 2018) and 17% don't.
  - Among those without one, 34% say a website is "not relevant to my industry". Cost is the main reason for only **16% (26% in 2018)**.
  - Build type: 41% no-code builders, 34% WordPress/Shopify-type platforms, 12% custom code.
  - Who built it: **45% outsourced to an agency**, 37% in-house, 9% owner, 9% freelancer.
  - 90% plan to invest in the site in the next 12 months. No dollar figures are given.
- **BrightLocal**: the 2025 SMB marketing report (778 SMBs) did not show spend figures in snippets. Older waves found an average **$400/mo** marketing spend in 2013, with 32% spending <$100/mo, and "70% spend <$500/mo" in 2014 (brightlocal.com/research/..., [S], dated). LocalIQ 2026: businesses with ≤10 employees were 55% more likely to have a marketing budget under $500/mo (localiq.com/blog/small-business-marketing-trends-report-2026/, [S]).
- **Churn evidence (dated / vendor)**:
  - Vendasta 2015: annualized churn ~28% (<$100/mo products) vs ~50% (>$100/mo). Product count drives retention: 78% vs 30% at 2 years.
  - Yodle 2014: 97.5% monthly revenue retention among year-1 survivors.
  - Thryv 2025: NRR 94%, with churn concentrated in micro and low-spend clients.
  - GoDaddy 2025: >85% retention in its >$500/yr cohort.
  - All [S] as cited in section 1.
- I found no current (2025–26) survey that isolates *why* local service businesses cancel a DFY website contract. The only explicit driver data found is Vendasta's (price point, number of products) and Thryv's (smallest-spend clients churn most).

---

## What I did not verify
- Most rows tagged [S] came from search-result summaries. I did not open those pages. The [P] rows were fetched directly.
- Vultr's own pricing page returned 403, so the Vultr numbers are secondary.
- The Wix plan page rendered with GST, so the prices may be a non-US locale or promotion.
- No Messari Akash report for Q2 or Q3 2026 was found. I did not open stats.akash.network.
- I did not compute AKT emission value in USD.
- Private-company ARR figures (Lovable after Feb 2026, Replit, Vercel after Feb 2026, Durable, Podium, Birdeye, E2B, Daytona) are company claims or third-party estimates with no audit.
- I found no current published churn rate for Hibu, Scorpion, Podium or Birdeye.
