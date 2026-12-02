# AN. Entity, trust signals and legal risk for a skill-scanner subnet (2026-12-02)

> Written 2026-12-02 16:36Z (`date -u`). Fact-gathering only. **Not legal advice.** Options are listed neutrally; nothing here assumes the founder's nationality or residence.
> Method: WebSearch/WebFetch only. No curl/wget, no sign-ups, no forms, nothing paid.
> Labels: **VERIFIED** = I fetched the page and saw the fact (the fetch tool summarises pages with a small model, so this means "seen on that page"). **CLAIMED** = search-result summary only; I did not open the page. **INFERENCE** = my reading. **UNKNOWN** = not found.
> Builds on notes/AG §3-5 (LMArena, Vals, Snyk, Socket, VirusTotal, AV labs, NSS Labs), notes/AE §3 (VirusTotal terms, oracle risk), and the disclosure table in research_notes/스킬 검사 서브넷 타당성 연구/marketing_playbook_deep.md (Socket/Unit 42 naming practice, OSV 157 withdrawals). This note does not repeat them.

## Answer in six lines

1. Bittensor teams that sell to businesses run through named companies: Chutes Global Corp. (Delaware), Manifold Labs, Inc., Macrocosmos Ltd (England), Sundae Bar Plc (AIM-listed) and Manako Labs. Teams focused on the token side often use Cayman or Saint Kitts entities: BitMind Holdings Limited (Cayman), Latent Holdings for Ridges (Cayman law), Datura AI Corp for Lium (Saint Kitts and Nevis). VERIFIED from each team's terms page or the company registry.
2. A remote non-resident founder can form a company alone in four places: Delaware via Stripe Atlas ($500, about a day), the UK (£100, within 24 h, needs a UK registered office plus ID verification), Hong Kong (HK$1,545, but the company secretary must live in HK) and Estonia (€265 plus a €150 e-Residency card plus a €200–400/yr contact person). Singapore and Swiss companies need a locally resident director. A Cayman foundation needs a licensed local secretary and law-firm fees.
3. Banking is the real bottleneck for anything crypto-related. Mercury takes crypto startups but not MSBs or exchanges. Stripe's restricted-business list (2026-09-22) **prohibits "cryptocurrency mining and staking" and ICOs**. UK lobby surveys report widespread debanking. Every route ends in KYC of the real beneficial owners.
4. For the skill-scanner partners in place today (VirusTotal/Google, NVIDIA, Tencent, Gen, Socket, Snyk), no public selection criteria exist. All of them are large incumbents. The small entrants that did break in, Invariant Labs (about 10 people, acquired by Snyk) and Koi (ClawHavoc), got in through **named, public research plus a free open tool**, not through certifications. Cheap signals to have on day one: a disclosure policy, security.txt, reproducible results and named people. SOC 2 (Type I about $12–40k over 3–8 months) usually comes when enterprise buyers ask for it.
5. The main legal exposure is the **verdict label** itself. In Enigma v. Malwarebytes, the Ninth Circuit (2019) held that §230(c)(2) does not protect allegedly anticompetitive blocking. In 2023 it held that "malicious" and "threat" labels can be factual statements actionable under the Lanham Act, and the claims survived again in June 2024. Wording in terms of evidence and risk, notifying the registry first, and a publisher appeal path are the norms in place.
6. For the token: the SEC's 2026-03-17 interpretation treats protocol mining and staking as non-securities. Issuer statements that promise managerial efforts and profits still create investment-contract risk. MiCA exempts tokens "automatically created as a reward" from the white-paper rule unless the offeror seeks trading admission. The UK FCA promotion rules reach overseas firms. This is the general state of the law, not an analysis of alpha tokens. No counsel-authored analysis of subnet owners' exposure was found.

---

## 1. Legal entities used by Bittensor subnet teams

| Team (subnet) | Operating entity as stated | Jurisdiction / governing law | Team public? | Label and source |
|---|---|---|---|---|
| Opentensor Foundation | Opentensor Foundation, corp. no. 1302653-1, incorporated 2021-05-18, Canada Not-for-profit Corporations Act, registered office in Toronto | Canada (federal NFP). Directors: Westley Tan, Etienne Leroy, Ramsay Newton | Co-founders Jacob Steeves and Ala Shaabana are public figures (Manifold investor list) | VERIFIED Corporations Canada (ised-isde.canada.ca); founders VERIFIED manifold.inc |
| Yuma | DCG subsidiary launched 2024-11-20, Barry Silbert CEO; runs an accelerator and an incubator | Legal form and state UNKNOWN | Public | CLAIMED (Business Wire / The Block via search) |
| Macrocosmos (SN1, 9, 13, 25…) | MACROCOSMOS LTD, no. 15583737, incorporated 2024-03-22, SIC 62012, 22 Chancery Lane, London | England and Wales | Will Squires (CEO), Steffen Cruz (CTO; ex-OTF CTO) | VERIFIED Companies House; names CLAIMED (macrocosmos.ai/about via search) |
| Manifold Labs (SN4 Targon) | Manifold Labs, Inc. Series A $10.5M led by OSS Capital with DCG, Tobi Lutke, Ram Shriram, Jacob Steeves, Ala Shaabana and others | US "Inc."; state UNKNOWN; Austin HQ CLAIMED | Public | VERIFIED manifold.inc/releases/series-a-announcement (the page gives no date; DefiLlama says 2025-07-28, CLAIMED) |
| Rayon Labs → Chutes (SN64) | **Chutes Global Corp., a Delaware corporation**. Notices go to Wilmington, DE; Delaware law; arbitration | US-Delaware | The founders page says "decentralized collective … no CEO or central decision maker" and lists contributors mostly by handle (Jon Durbin by name) | VERIFIED chutes.ai/terms; chutes.ai/news/who-are-the-founders-of-chutes-ai (2025-11-12) |
| Gradients (SN56) | **Grads LLC**; Paddle is merchant of record | State and governing law not on the page | Mixed | VERIFIED gradients.io/terms |
| Rayon (analyst view) | "Chutes is owned by Chutes Global Corp, Gradients is owned by Grads LLC". Some members public, "others prefer to remain anonymous", which "sometimes raises questions" | — | Partly pseudonymous | VERIFIED oakresearch.io (2025-04-29, updated 2025-12-05) |
| Score / Manako (SN44) | Site footer "©2026 Manako Labs", offices LDN / PAR / NYC; no entity suffix | UNKNOWN | CEO Max Sebti named in coverage | VERIFIED manako.ai; CEO and the PwC France co-selling deal (2026-04) CLAIMED (taodaily, coinacademy) |
| Ridges (SN62) | Products "offered by **Latent Holdings**" | **Cayman Islands law and courts** | Founder Shakeel Hussein named | VERIFIED ridges.ai/legal; founder CLAIMED (iq.wiki) |
| Lium / Datura (SN51) | **Datura AI Corp**, incorporated in Saint Kitts and Nevis | Saint Kitts and Nevis law and courts | — | VERIFIED lium.io/terms |
| Templar / Covenant (ex-SN3) | tplr.ai names no entity (only the handle "one-covenant") | UNKNOWN | Founder Sam Dare public; exited Bittensor 2026-04-09 | VERIFIED tplr.ai, theblock.co |
| BitMind (SN34) | **BitMind Holdings Limited, Cayman exempted company** | Cayman law; Cayman courts exclusive | — | VERIFIED bitmind.ai/terms |
| sundae_bar (SN121) | Sundae Bar Plc (AIM: SBAR), listed June 2025 raising £2M; about US$10k revenue reported 2026-04 | England / LSE AIM | CEO Jill Kenney named | CLAIMED (RNS reposts, taodaily via search) |
| Innerworks (SN61 RedTeam, security) | London cybersecurity company; CEO Oliver Quie; seed of about $4M (2025-08; AlbionVC lead, DCG in) | UK (CLAIMED) | Public | CLAIMED (newsfilecorp, businesscloud via search) |

**Patterns** (INFERENCE from the table):
- Teams that sell a product to businesses (Chutes, Manifold, Macrocosmos, Manako, Innerworks, sundae_bar) contract through an onshore company in the US or UK, or a listed company, and mostly name their people.
- Teams whose terms only cover use of a token-adjacent service often pick Cayman (BitMind, Ridges) or Saint Kitts (Datura).
- Several teams run a two-layer setup: a collective or brand on top of a separate contracting company (Rayon over Chutes Global Corp and Grads LLC; Score over Manako Labs).

**Anonymity and partnerships.** The only documented effect I found was analyst caution: Oak Research said anonymity "sometimes raises questions", and a Substack due-diligence guide says to "look for experienced and public teams" (CLAIMED). I found no case of a partnership refused or lost because a team was anonymous. UNKNOWN.

## 2. Company-formation options (late 2026)

Every option below needs the real identity of directors and owners, at the registry, the bank, or both. Fees are government fees unless marked as vendor fees.

| Option | Setup cost and time | Non-resident, fully remote? | Local officer required | Annual minimum | Crypto and banking notes | Label |
|---|---|---|---|---|---|---|
| **US Delaware C-corp** | Stripe Atlas **$500** (includes DE filing and first-year registered agent), then $100/yr agent. Most companies incorporated within 1 business day. EIN 1–2 days with SSN + US address + US phone, "several weeks" without. Clerky $427 pay-per-use or $819 lifetime. Firstbase $99 + state fee (agent $299/yr) | Yes: "Founders from anywhere in the world" | Registered agent only | DE franchise tax min **$175** (authorized-shares method) or **$400** (assumed-par method) + $50 annual report, due Mar 1 | US-formed entities **exempt from FinCEN BOI** since 2025-03-26. Mercury supports "crypto and web3 startups, DAOs, and funds" but **not MSBs or exchanges**, and holds fiat only. Stripe: crypto mining and staking and ICOs **prohibited**; exchanges and wallets restricted (2026-09-22) | VERIFIED stripe.com/atlas, clerky, firstbase, corp.delaware.gov, mercury.com/crypto, stripe restricted list; BOI VERIFIED-adjacent (govinfo FR 2025-03-26, CLAIMED summary) |
| **US LLC (Delaware / Wyoming)** | DE via Atlas as above. WY articles **$100** | Yes | Registered agent | DE LLC tax **$400**, due Jun 1. WY license tax min **$60** | Foreign-owned single-member LLC tax filing: Firstbase prices it at $899/yr. Venture investors usually expect a C-corp (INFERENCE) | DE VERIFIED; WY CLAIMED (sos.wyo.gov PDF unreadable to me) |
| **Singapore Pte Ltd** | **S$315** (S$15 name + S$300 registration) | Incorporation via agent, yes; but see next column | **≥1 director ordinarily resident** (Companies Act s.145). Secretary, resident, within **6 months** (fine up to S$1,000) | Nominee director S$1,200–5,000/yr (vendor quotes) | Since **2025-06-30**, Singapore-incorporated firms that provide *digital token services* only to overseas customers need a DTSP licence (FSMA Part 9). A scanner API is not a token service (INFERENCE), but token-handling activities by the entity would need checking | Fees CLAIMED (ACRA pages via search); secretary rules VERIFIED acra.gov.sg; DTSP CLAIMED (MAS release, A&G) |
| **Hong Kong Ltd** | **HK$1,545** e-filing (HK$1,720 paper); certificate "normally … within 1 hour". Business Registration fee is separate (about HK$2,350, vendor) | Yes | No director residency. **Secretary must ordinarily reside in HK** (or be an HK body corporate). **Registered office in HK** | Annual return fee not checked | HK crypto licensing not checked | VERIFIED cr.gov.hk FAQ; BR fee CLAIMED |
| **UK Ltd** | **£100** online, "usually … within 24 hours" | Yes; "Directors do not have to live in the UK" | **UK registered office address** required | Confirmation statement **£50** online (from 2026-02-01) | **Identity verification mandatory** for directors and PSCs since 2025-11-18. UK debanking: UKCBC survey (2026-01) says about 40% of payments to exchanges are blocked or delayed; a 2025 survey found about half of ~80 firms refused or closed. **FCA crypto promotion rules** reach overseas firms | Fee, time, residency VERIFIED gov.uk; IDV, fee change and debanking CLAIMED |
| **Estonia OÜ (e-Residency)** | Registration **€265**; e-Residency card **€150** in 2026 (**€165** from 2027-01-01); contact person or legal address **€200–400/yr**; minimum share capital **€0.01** | Yes, fully online once the card is issued | A contact person / legal address in Estonia | Contact-person fee; accounting | Crypto (VCSP) authorisation route **closed 2024-12-30**; now MiCA CASP via Finantsinspektsioon. The programme "cannot intervene" in bank KYC. Citizens of some countries are not accepted | Registration and contact-person fees VERIFIED e-resident.gov.ee/start-a-company; the rest CLAIMED |
| **Switzerland GmbH** | Capital **CHF 20,000** (Art. 773 CO), notary + commercial register | Not alone | **≥1 person resident in Switzerland** who can represent (Art. 814(3) CO) | Accounting and audit-dependent | Zug "Crypto Valley" ecosystem; banks accustomed to crypto (INFERENCE) | CLAIMED (kmu.admin.ch via search, law-firm pages) |
| **Swiss Verein (association)** | No capital, no notary; register only if it runs a commercial business | Board composition rules not checked | Not checked | Low | Used by industry bodies (Crypto Valley Association) and some protocol DAOs | CLAIMED |
| **Swiss Stiftung (foundation)** | No statutory minimum; about CHF 50k is a market convention | Not checked | Not checked | Supervised by a foundation authority | Ethereum Foundation is a Stiftung | CLAIMED |
| **Cayman foundation company** | Vendor quotes from ~**$6k** to five figures; **4–6 weeks**; bank onboarding is the critical path | Yes, via a Cayman provider | Licensed local secretary (registered office) | Four-to-five figures/yr (vendor) | Memberless, so it can hold IP and treasury without tokenholders becoming partners. Formations **>1,300 by end-2024, +70% YoY**. Pushed partly by *Samuels v. Lido DAO* treating a DAO as a general partnership | Growth and rationale VERIFIED cryptoslate (2025-12-04); costs CLAIMED (vendors) |
| **BVI business company** | Fees not found | Yes, via a registered agent | Registered agent | Not found | Common token-issuer vehicle, often paired under a Cayman foundation. The **VASP Act 2022 does not regulate primary token issuance**, but SIBA 2010 may apply if the token is an investment. Ogier cites lower cost than Cayman/Bermuda | CLAIMED (Ogier, Carey Olsen via search) |

**Why crypto projects use Cayman, BVI or Swiss foundations** (CLAIMED/VERIFIED as marked above): a memberless or ownerless holder for the protocol treasury and IP, tokenholders not treated as partners, a familiar format for exchanges and law firms, and no tax at entity level (tax point INFERENCE, not checked). Bittensor teams already show both models: an onshore operating company (Chutes, Macrocosmos, Manifold) and an offshore holding company (BitMind, Ridges, Datura). Whether one team uses both layers is not visible from the terms pages.

**Banking, general** (INFERENCE from the rows above): it is not the incorporation that is hard. It is the bank and the payment processor. Their questions are about the business model: holding or selling tokens, custody, staking. A "security API for businesses, paid in fiat" description is the low-friction case. Revenue in alpha/TAO, or the entity running validators or staking, triggers the restricted categories (Stripe lists staking as prohibited).

## 3. Trust signals for a young security vendor

| Signal | What it costs | Facts | Label |
|---|---|---|---|
| security.txt (RFC 9116) | Free | RFC 9116, April 2022, Informational. `/.well-known/security.txt` over HTTPS. **Contact** and **Expires** are required. Policy and Acknowledgments optional. OpenPGP signing recommended | VERIFIED rfc-editor.org |
| Vulnerability disclosure policy with safe harbor | Free | disclose.io open-source safe-harbor terms (maturity levels up to "Full with CVD"); CISA VDP template (written for federal agencies) | CLAIMED |
| Disclosure track record | Time | GitHub malware advisories come from the npm security team and, now, OpenSSF malicious-packages data. GitHub does not accept community edits to them. Academic precedent: arXiv 2602.06547 (USENIX Sec 2026) reported 157 malicious skills, and registries removed "all 157 (100%)" | CLAIMED (GitHub docs/blog); local notes `datasets_taxonomy.md` A2 |
| Published research | Time | Invariant Labs (ETH Zurich spin-off, 2024, about 10 people, no disclosed outside funding) **named "tool poisoning" and "MCP rug pulls"**, shipped open MCP-Scan, and was acquired by Snyk on 2025-06-24. Koi (founded 2024, Unit 8200 alumni) started from a white-hat extension experiment and the free "ExtensionTotal", then ClawHavoc (341 malicious ClawHub skills) and the free Clawdex scanner; $48M seed + A (2025-09). A workshop exists: "AgentSkills '26" (Best Paper to arXiv 2603.16572) | Snyk deal CLAIMED (snyk.io, SiliconANGLE via search); Koi CLAIMED; workshop from local notes |
| Open code + reproducible results | Engineering time | Tencent's AIG and Cisco's skill-scanner are open source and sit inside other registries' pipelines. OpenClaw **shares anonymised scanner-disagreement cases with Tencent** to improve rules (a data-sharing loop any scanner partner could join) | OpenClaw blog CLAIMED via search; Cisco from local `defenses_platforms.md` |
| Named team with verifiable history | — | Every partner found (Google/VirusTotal, NVIDIA, Tencent, Gen Digital, Socket, Snyk, Cisco) is a known company with named staff. OpenClaw's NVIDIA post thanks three named NVIDIA engineers | VERIFIED openclaw.ai blog |
| SOC 2 | Type I: about **$12–40k**, 3–8 months. Type II: about $15–75k+, 6–20 months (3–12-month observation window) | Vendor consensus: enterprise and regulated buyers expect Type II; startups often do Type I first to unblock deals | CLAIMED (Drata, Scrut, vendor blogs) |
| ISO 27001 | First year about $8–50k; 6–18 months; surveillance audits yearly, recertification every 3 years | More common with EU buyers (INFERENCE) | CLAIMED |
| Pentest letter | Not priced here | — | UNKNOWN |
| Tech E&O + cyber insurance | About **$2.5–6k/yr** for $1M/$2M limits at a small software firm (broker ranges) | — | CLAIMED |

**What existing skill-registry partners had to show.** Nothing is public.
- OpenClaw's NVIDIA post (2026-06-01) and Vercel's audit changelog (2026-02-17) describe no selection process, no criteria and no open call. VERIFIED.
- OpenClaw's Tencent post (2026-10-02) reports a measured result: 86.9% label agreement and 98.6% malicious recall on a 556-case SkillTrustBench subset. CLAIMED. A benchmark number on a shared set was part of the announcement.
- INFERENCE: these partners were selected for brand and reach, not checked against a checklist.

**What small security startups usually have at their first partnership** (INFERENCE from Invariant, Koi and Socket):
- A public, credited finding that the partner cares about.
- A free tool the partner can try without a contract.
- Named founders with a security track record.
- Customers who are themselves known. Socket's early customers included Brave, Figma and Vercel; its seed came from angels such as Nat Friedman (CLAIMED, TechCrunch 2022).

SOC 2 typically arrives with the first paid enterprise contract, not the first integration. That is vendor-blog consensus, CLAIMED.

## 4. Legal risks specific to this business (general information, not legal advice)

### 4a. Calling a named skill or publisher "malicious"

| Case or norm | What happened | Label |
|---|---|---|
| *Zango v. Kaspersky* (9th Cir. 2009) | A blocking-software vendor that classified adware as malware was immune under **47 U.S.C. §230(c)(2)(B)**. The concurrence flagged a possible good-faith limit | CLAIMED (Justia / FindLaw via search) |
| *Enigma v. Malwarebytes* (9th Cir. 2019; cert. denied 2020-10-13) | §230(c)(2) does **not** protect blocking alleged to be **anticompetitive**. The parties were competitors | CLAIMED (ca9 opinion, SCOTUS docket via search) |
| *Enigma v. Malwarebytes* (9th Cir. 2023) | "Malicious" and "threat" labels held **not mere opinion**; they can support a Lanham Act false-advertising claim. Goldman: vendors may stop labelling competitors' software | VERIFIED blog.ericgoldman.org (2023-06) |
| Same case on remand (N.D. Cal. 2024-06-06) | Lanham Act, NY false-advertising and tortious-interference claims **survived**. The labels were plausibly "commercial advertising" because they appeared next to "Upgrade Now" in a free trial. Final outcome not found | VERIFIED blog.ericgoldman.org/?p=26457 (2024-06-23). A search summary claimed a dismissal, which the primary blog contradicts |
| Freemium v. Avira (LG Berlin, 2015) | First-instance court upheld Avira's right to warn about potentially unwanted bundled software; the claimant paid the costs. Competition-law claim, not defamation | CLAIMED (Computerworld, Avira blog via search) |
| Registry wording | ClawHub uses `Pass / Review / Warn / Malicious` + risk level. Banned accounts can appeal at appeals.openclaw.ai; a hold can be lifted once a false positive is confirmed. Code bugs in third-party skills go to the publisher; ClawHub's own bugs go to GHSA. skills.sh partners use risk levels (Safe / Low / Med / High / Critical) | VERIFIED docs.openclaw.ai/clawhub/moderation; skills.sh labels from local `defenses_platforms.md` |
| Disclosure norms for malicious packages | Vendors report to the registry (takedown and account-suspension requests) and publish without a 90-day embargo. Some redact publisher handles (Unit 42), others hedge attribution (Socket, "align with"). The 90-day norm is for scanner *vulnerabilities* | Local `marketing_playbook_deep.md` (VERIFIED there) |

INFERENCE on what this means for wording:
- Risk sits highest when (i) the label is a bare factual claim ("malicious") about a **named** publisher, (ii) the labeller sells a competing product or upsell next to it (the Enigma facts), and (iii) the label is wrong. All three are under the operator's control.
- Evidence-based wording, version-pinned verdicts, registry-first notification, an appeal path and corrections are the practices already in use.
- §230(c)(2) is US law. Other jurisdictions have their own defamation and trade-libel rules: UK malicious falsehood, German competition law. These were not researched.

### 4b. Bulk download, analysis, and republishing excerpts or verdicts

- **ClawHub.**
  - Public read APIs may be used to "build a third-party catalog, directory, or search surface". You must "Link back to the canonical ClawHub skill URL" and must not imply ClawHub endorses you or "mirror hidden, private, or moderation-blocked content". Read limits are 3,000/min per IP and 12,000/min per key; respect 429/Retry-After. VERIFIED docs.openclaw.ai/clawhub/api.
  - The acceptable-use page prohibits "Republishing someone else's skill … without permission", "violating license terms" and "rate-limit abuse". It allows defensive tooling "framed for authorized review". VERIFIED docs.openclaw.ai/clawhub/acceptable-usage.
  - All ClawHub skills are **MIT-0**, with no per-skill override. CLAIMED (documentation.openclaw.ai via search). This makes copying text legally permissive, but the acceptable-use rule against republishing still applies on-platform (INFERENCE).
- **GitHub.** Researchers may scrape public, non-personal data, but publications must be "open access". Spam use and selling personal data are prohibited, as is "automated excessive bulk activity". API collection is not "scraping" under their definition. VERIFIED docs.github.com AUP §7, §4, §9. Each repo's own licence governs reuse of the SKILL.md text (INFERENCE).
- **EU text-and-data-mining.** Commercial TDM (DSM Directive Art. 4) is allowed unless the rightsholder reserved it in machine-readable form. Kneschke v. LAION: LG Hamburg (2024-09) and OLG Hamburg (5 U 104/24) both dismissed the claim; the appeal court found the natural-language opt-out was not shown to be machine-readable at download time. A Danish court in 2025-10 took a broader view. CLAIMED (Bird & Bird, Taylor Wessing via search).
- **skills.sh terms**: not read. UNKNOWN.
- **Publishing verdicts** about third-party content is the 4a risk, not a copyright one (INFERENCE).

### 4c. Running a subnet as a company: token questions (general, not legal advice)

- **US SEC.** Staff statements say protocol mining (2025-03) and protocol staking (2025-05-29) are not securities offerings. On **2026-03-17** the SEC, joined by the CFTC, issued an interpretive release with five categories: digital commodities, digital collectibles, digital tools, stablecoins, digital securities. It confirmed mining and staking that fit the description "do not involve the offer and sale of securities". **Issuer statements** that are "explicit and unambiguous as to the essential managerial efforts", show the team's ability, and explain how those efforts will generate profit for buyers make an investment contract more likely. An investment contract can end once promises are fulfilled. VERIFIED orrick.com (2026-04-03 summary of the release; SEC text not read).
- **Bittensor-specific.** No law-firm memo or regulator statement on alpha tokens or subnet owners was found. Commentary says each subnet token would need its own Howey analysis, and a personal blog argues the 18% owner emission is an unregistered offering. Opinion only, CLAIMED.
- **EU MiCA Art. 4(3)(b).** No white paper is required for crypto-assets "automatically created as a reward for the maintenance of the distributed ledger or the validation of transactions". **Art. 4(4)** removes the exemption if the offeror "makes known in any communication … its intention to seek admission to trading". VERIFIED esma.europa.eu rulebook. ESMA Q&A: no white paper is required where there is no identifiable issuer. CLAIMED.
- **UK.** The FCA's crypto financial promotions regime (from 2023-10-08) applies to firms marketing cryptoassets to UK consumers "whether the firm is based overseas". Promotions must be "clear, fair and not misleading" and carry risk warnings. CLAIMED (fca.org.uk via search).
- **What lawyers and the SEC focus on** (INFERENCE from the above): what the owner *says* to stakers (roadmaps, buyback promises, "price will rise") and the owner's own sales of alpha, more than the emission mechanics. An entity that keeps product revenue (fiat) separate from token statements has a simpler story. This is a pattern, not advice.

### 4d. Sanctions and KYC (general)

- OFAC's October 2021 guidance for the virtual-currency industry describes a risk-based programme: screening at onboarding, wallet/IP screening, re-screening, **geolocation / IP blocking**. CLAIMED (law-firm summaries; ofac.treasury.gov PDF not opened).
- Banks and processors run KYC on beneficial owners. Stripe and Mercury eligibility pages and the restricted lists were read for crypto categories only. US-formed companies no longer file FinCEN BOI, but foreign companies registered in a US state still do. CLAIMED (FinCEN, Federal Register).
- UK: director and PSC identity verification is mandatory. CLAIMED.
- INFERENCE: a subnet pays emissions to anonymous hotkeys, while the company's fiat side screens customers. These are two different compliance surfaces, and a bank will ask about both.

## 5. Minimum team at launch

| Comparable | What it launched with | Label |
|---|---|---|
| Invariant Labs | About 10 people, ETH Zurich research spin-off, no disclosed outside funding; research + open tool → acquired | CLAIMED (BankInfoSecurity via search) |
| Koi | 3 founders (CEO, CTO, CPO; Unit 8200, Sygnia, Zscaler backgrounds); about 40 staff at its 2025-09 raise | CLAIMED |
| Innerworks (SN61 RedTeam, security subnet) | "Trio of founders", CEO named; seed about $4M after launch | CLAIMED |
| Macrocosmos | 2 co-founders (CEO + CTO), grew to about 24–35 people | CLAIMED |
| Chutes / Rayon | About 11 listed core contributors, mostly by handle | VERIFIED chutes.ai |
| Ridges | Solo-named founder; $300k DSV investment (single secondary source) | CLAIMED |

**Roles** (INFERENCE, matched to the work these teams show):
1. Founder/PM who owns the entity, the partners and the token communications.
2. Security researcher(s) who label, write disclosures and run appeals. This is the credibility role in §3.
3. ML/backend engineer for the scanner API, eval harness and validator code.
4. Validator/infra ops: chain, hosting, uptime. Often the same person as 3 at the start.
5. BD/community: miners, stakers, registry contacts.

All the comparables started with 2–3 named founders covering roles 1–3.

**Part-time options.**
- Contract malware-analysis rates (UK postings, 6 months to 2026-01): median about £25–40/h, upper quartile about £65/h. US reverse-engineer employee median $72/h (Salary.com, 2026-03). CLAIMED, thin data.
- Academic collaborators: the authors of the skill-security papers in local `datasets_taxonomy.md` (arXiv 2601.10338, 2602.06547 USENIX Sec '26, 2603.16572 AgentSkills '26 Best Paper, 2603.27204, 2604.06550, 2608.19901) are the obvious pool. Affiliations were not checked. INFERENCE.
- Advisors: none researched.

## Not verified

- Official text of: the SEC 2026-03-17 release (law-firm summary only), the OFAC 2021 guidance PDF, ESMA Q&A 2552/2671 answers, and the MiCA English text beyond the rulebook summary.
- Yuma's legal entity; Manifold's and Grads LLC's state; Latent Holdings' entity type; Manako Labs' entity and jurisdiction; Covenant's entity; Innerworks' Companies House record; sundae_bar figures (RNS not opened).
- Wyoming fee schedule (PDF unreadable); Singapore fees (search only); HK annual return and BR fee; UK ID-verification rules for overseas directors in practice; Swiss and Cayman/BVI costs (vendor quotes only); Estonian card fee and share capital (search only).
- Mercury's full eligibility page (403); bank-account outcomes for crypto firms outside the UK; Singapore debanking data.
- Final outcome of Enigma v. Malwarebytes after June 2024. Any non-US defamation case about a malware label. skills.sh terms of service.
- Whether any registry has written scanner-partner criteria. Pentest-letter cost. Advisors.
- Bittensor-specific counsel analysis of alpha tokens: none found. The 18% owner-emission figure comes from local notes and commentary.

## Sources (accessed 2026-12-02)

**Q1**
- https://ised-isde.canada.ca/cc/lgcy/fdrlCrpDtls.html?corpId=13026531
- https://find-and-update.company-information.service.gov.uk/company/15583737
- https://manifold.inc/releases/series-a-announcement
- https://chutes.ai/terms
- https://chutes.ai/news/who-are-the-founders-of-chutes-ai
- https://gradients.io/terms
- https://oakresearch.io/en/analyses/innovations/rayon-labs-subnet-leader-bittensor-tao
- https://www.manako.ai/
- https://www.ridges.ai/legal
- https://lium.io/terms
- https://bitmind.ai/terms
- https://www.tplr.ai/
- https://www.theblock.co/news/ecosystems/2026-04-09-covenant-ai-exits-bittensor-tao-396959
- Yuma: https://www.businesswire.com/news/home/20241120332472/en (search)
- sundae_bar: https://taodaily.io/sundae_bar-secures-1m-equity-raise-to-boost-ai-agent-platform (search)
- Innerworks: https://www.newsfilecorp.com/release/234979/ (search)

**Q2**
- https://stripe.com/atlas
- https://www.clerky.com/pricing
- https://www.firstbase.io/pricing
- https://corp.delaware.gov/frtax/
- https://stripe.com/legal/restricted-businesses (2026-09-22)
- https://mercury.com/crypto
- https://www.govinfo.gov/content/pkg/FR-2025-03-26/html/2025-05199.htm (search)
- https://sos.wyo.gov/forms/business/llc/llc-articlesorganization.pdf (search)
- https://www.acra.gov.sg/register/business/registering-different-business-structures/local-company/appointing-company-directors-other-key-officers/
- https://www.acra.gov.sg/how-to-guides/company-related-fees (search)
- https://www.mas.gov.sg/news/media-releases/2025/mas-clarifies-regulatory-regime-for-digital-token-service-providers (search)
- https://www.cr.gov.hk/en/faq/local-company/incorporation.htm
- https://www.gov.uk/limited-company-formation/register-your-company
- https://www.gov.uk/limited-company-formation/appoint-directors-and-company-secretaries
- https://www.gov.uk/guidance/verifying-your-identity-for-companies-house (search)
- https://www.gov.uk/government/news/companies-house-fees-are-changing-from-1-february-2026 (search)
- https://www.theblock.co/news/markets/2026-01-26-uk-banks-block-delay-payments-to-crypto-platforms-exchange-survey-finds-387022 (search)
- https://www.e-resident.gov.ee/start-a-company/
- https://www.e-resident.gov.ee/en/blog/posts/changes-to-e-residency-in-2025-and-beyond (search)
- https://cms.law/en/int/expert-guides/cms-expert-guide-to-crypto-regulation/estonia (search)
- https://www.kmu.admin.ch/en/llc-responsibility-share-capital-establishment (search)
- https://cryptoslate.com/crypto-cayman-foundations-surge-70-as-a-new-court-ruling-exposes-tokenholders-to-devastating-personal-liability-risks/ (2025-12-04)
- https://www.meow.com/blog/cayman-foundation-playbook (search)
- https://www.ogier.com/news-and-insights/insights/cryptocurrency-and-token-offerings-in-the-british-virgin-islands (search)
- https://www.careyolsen.com/briefing/pdf_generate/1575 (search)

**Q3**
- https://www.rfc-editor.org/rfc/rfc9116.html
- https://github.com/disclose/dioterms (search)
- https://www.cisa.gov/vulnerability-disclosure-policy-template (search)
- https://openclaw.ai/blog/openclaw-nvidia-skill-security
- https://openclaw.ai/blog/tencent-aig-joins-clawscan/ (search)
- https://vercel.com/changelog/automated-security-audits-now-available-for-skills-sh
- https://snyk.io/news/snyk-acquires-invariant-labs-to-accelerate-agentic-ai-security-innovation (search)
- https://www.bankinfosecurity.com/agentic-ai-security-gets-fuel-snyks-invariant-labs-buy-a-28789 (search)
- https://www.bankinfosecurity.com/koi-raises-48m-to-safeguard-ai-models-code-extensions-a-29412 (search)
- https://thehackernews.com/2026/02/researchers-find-341-malicious-clawhub.html (search)
- https://techcrunch.com/2022/05/11/socket-audit-open-source-code (search)
- https://github.blog/security/supply-chain-security/how-we-took-malware-advisories-beyond-npm/ (search)
- https://drata.com/grc-central/soc-2/type-1-vs-type-2 (search)
- https://www.scrut.io/post/cost-of-soc-2-audit (search)
- https://www.moneygeek.com/insurance/business/tech-it/errors-and-omissions/ (search)

**Q4**
- https://blog.ericgoldman.org/archives/2023/06/the-9th-circuit-keeps-trying-to-ruin-cybersecurity-enigma-v-malwarebytes.htm
- https://blog.ericgoldman.org/?p=26457
- https://cdn.ca9.uscourts.gov/datastore/opinions/2019/12/31/17-17351.pdf (search)
- https://www.supremecourt.gov/docket/docketfiles/html/public/19-1284.html (search)
- https://law.justia.com/cases/federal/appellate-courts/ca9/07-35800/07-35800-2011-02-25.html (search)
- https://www.computerworld.com/article/1636988/avira-wins-german-case-over-adware-blocking.html (search)
- https://docs.openclaw.ai/clawhub/moderation
- https://docs.openclaw.ai/clawhub/api
- https://docs.openclaw.ai/clawhub/acceptable-usage
- https://docs.github.com/en/site-policy/acceptable-use-policies/github-acceptable-use-policies
- https://cm.twobirds.com/en/insights/2025/germany/higher-regional-court-hamburg-confirms-ai-training-was-permitted-(kneschke-v,-d-,-laion) (search)
- https://www.orrick.com/en/insights/2026/04/SEC-Issues-Interpretive-Guidance-on-Crypto-Asset-Classification
- https://www.esma.europa.eu/publications-and-data/interactive-single-rulebook/mica/article-4-offers-public-crypto-assets-other
- https://www.esma.europa.eu/publications-data/questions-answers/2552 (search)
- https://www.fca.org.uk/firms/cryptoassets/marketing-uk-consumers (search)
- https://ofac.treasury.gov/media/913571/download (search; not opened)
- https://www.fincen.gov/news/news-releases/fincen-removes-beneficial-ownership-reporting-requirements-us-companies-and-us (search)

**Q5**
- https://www.itjobswatch.co.uk/contracts/uk/malware%20analysis.do (search)
- https://www.salary.com/research/salary/posting/malware-reverse-engineer-hourly-wages (search)

**Local**
- `notes/AG_skill_platforms_and_credibility_path_20261201.md`
- `notes/AE_product_security_precedents_20261201.md`
- `research_notes/스킬 검사 서브넷 타당성 연구/{test_labs_analogy,marketing_playbook_deep}.md`
- `research_notes/에이전트 스킬 보안 문헌과 시장/{datasets_taxonomy,defenses_platforms}.md`
