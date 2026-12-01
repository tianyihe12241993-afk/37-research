# H. How agent vendors fit a general agent into a specific company (evidence sheet)

Written 2026-12-01. Evidence only, no recommendations.

Tags used in this sheet:
- **VERIFIED**: I read the primary document myself (the official product doc, regulation, paper or repo) and it says this. For vendor docs, VERIFIED means "the vendor's own doc states the mechanism". It does not mean the claim was tested.
- **CLAIMED**: a vendor marketing or blog claim (outcomes, timelines, counts), or a secondary source. "(snippet)" means I saw it only in a search-result summary and did not open the page.
- **[pre-2025: date]** marks a source older than 2025.
- **UNKNOWN**: not found.

---

## Part 1. Deployment playbooks of general agent vendors

### 1.1 Sierra (customer-service agents)

- **Method name.** The "Agent Development Life Cycle" has stages for development (goals and guardrails written with the Agent SDK), release (immutable snapshots that bundle code, prompts, model versions and knowledge), QA (structured human feedback in "Experience Manager") and testing (regression tests built from annotated conversations). VERIFIED, https://sierra.ai/blog/agent-development-life-cycle **[pre-2025: 2024-06-03]**
- **Customer provides.** Business rules as guardrails (the example given is "orders can only be returned within 30 days of purchase"), knowledge bases for RAG, and a subject-matter expert who "knows the rules of the road of your business" and judges agent behaviour. VERIFIED, same URL. The post does not list SOPs, historical tickets or system access as inputs: UNKNOWN from primary.
- **Who decides or signs off.** The customer's CX teams "evaluate conversations daily". No formal sign-off role is named. UNKNOWN.
- **Customisation.** Code via the Agent SDK, which is declarative with "composable skills to express procedural knowledge". It fits the customer's SDLC (version control, release gating, CI/CD). CLAIMED, https://sierra.ai/uk/product/agent-sdk (snippet)
- **Testing.** "Thousands of conversation tests" run in parallel before every release. Conversations are "simulated against mock APIs" to reproduce problems, and releases are A/B tested against business goals. VERIFIED (as described), sierra.ai/blog/agent-development-life-cycle **[2024-06]**
- **Staffing.** Each deployment gets a Sierra "Agent Engineer" to integrate the platform into the customer's stack. CLAIMED, Pragmatic Engineer 2025-08-12, https://newsletter.pragmaticengineer.com/p/forward-deployed-engineers. A dedicated agent engineer plus product manager per deployment: CLAIMED (snippet only; neither Sierra post I opened states it).
- **Time to go live.** Under two weeks (headwear brand), under one month (mattress company), six weeks across two countries (UK retailer), under two months (19 languages). CLAIMED, https://sierra.ai/blog/fast-to-build-faster-to-impact (2025-09-02). A healthcare company went live 7 weeks after kickoff. CLAIMED, https://sierra.ai/blog/year-two-in-review (2026-02-06). BBVA's agent reached production in 30 days. CLAIMED, secondary (enterprisedna.co, snippet).
- **Human-in-the-loop.** Escalation to humans is implied by the pricing (escalations not charged). Specific approval thresholds: UNKNOWN.
- **Pricing.** Outcome-based: "Sierra gets paid only when we complete a task for you". Outcomes are "a resolved support conversation, a saved cancellation, an upsell, a cross-sell", with criteria "agreed-upon … upfront". An escalated case is "in most cases" not charged. Pricing is blended per-conversation for routing or greeter flows. VERIFIED (Sierra's stated model), https://sierra.ai/blog/outcome-based-pricing-for-ai-agents **[pre-2025: 2024-12-10]**. A price of about $1.50 per resolution: CLAIMED, third-party estimate.

### 1.2 Decagon (customer-service agents)

- **AOPs.** "Natural language instructions that compile into structured logic". The CX team writes the logic in plain language, and engineers add code-level controls, security and integrations. Escalation rules sit inside the AOP, and refunds and account changes carry validation requirements. VERIFIED, https://decagon.ai/blog/from-sops-to-agent-operating-procedures (2025-11-26)
- **Customer provides.** Existing SOPs, support scripts, KB articles and policy documents. The customer also defines the data needed at each step (customer ID, order status) and connects helpdesk, e-commerce and internal DBs. VERIFIED, same URL.
- **Who signs off.** Final approver not named. UNKNOWN.
- **Testing.** "Run simulations at scale … across thousands of scenarios", plus unit tests for on-policy replies, scheduled regression tests and versioning with rollback. VERIFIED, same URL. Git-based versioning: CLAIMED (snippet, decagon.ai/product/aop).
- **Time to go live.** "Typically takes 3-6 weeks from kickoff to production" (drafting, integration, testing). CLAIMED, same URL.
- **Pricing.** Per conversation, or per resolution at "a higher fixed rate … with no charge for escalations". "The vast majority of our customers choose per-conversation pricing" because it is predictable and avoids disputes over what counts as resolved. VERIFIED (Decagon's statement), https://decagon.ai/resources/pricing-ai-agents **[pre-2025: 2024-12-10]**. A platform fee of about $50k a year and contract values: CLAIMED, third parties.

### 1.3 Intercom Fin

- **Procedures.** The customer writes steps in natural language, or gives an outline and Fin drafts the steps. Fin connects to systems "through data connectors or MCPs" (Stripe, Shopify, Linear), and the customer controls what data Fin can access. Steps can use if/else branches and code "for steps that need strict rules". Fin escalates when a conversation stalls or loops, or when the customer asks; the customer can also set explicit handoff points. Actions run one at a time. VERIFIED, https://www.intercom.com/help/en/articles/12495167-fin-procedures-explained (undated, "updated this week")
- **Testing.** Simulations are "the recommended way" to validate a Procedure before it goes live. An AI plays the customer and judges pass or fail, and saved simulations can be re-run as regressions. VERIFIED, same URL. Monthly simulation caps of 50 (under 1k conversations) to 2,500 (over 1M). CLAIMED (snippet, intercom help 12599517). Batch test on 30-50 canonical real questions; staged rollout by channel or segment via audience rules: CLAIMED (snippet, help article 7837527).
- **Availability.** Procedures are under "managed availability", through the account manager. CLAIMED (snippet).
- **Who signs off.** UNKNOWN.
- **Pricing.** $0.99 per outcome. An outcome is a confirmed resolution, no further help requested, or a completed Procedure, including handoffs. At most one outcome is charged per conversation, and a reopened conversation is refunded. With a third-party helpdesk there is a minimum monthly commitment (example: 50 outcomes). VERIFIED (pricing page as served 2026-12-01), https://www.intercom.com/pricing
- **Time to go live.** UNKNOWN.

### 1.4 Palantir and the forward-deployed engineer (FDE) model

- **Definition.** "Deltas (Forward Deployed Software Engineers) deploy our software platforms to customers … one customer, many capabilities". Palantir "expects around 25% of FDEs' time to be spent onsite". FDEs "generally work with customers, long-term". Team size per customer: not stated. CLAIMED (secondary, quoting Palantir), Pragmatic Engineer 2025-08-12, https://newsletter.pragmaticengineer.com/p/forward-deployed-engineers
- **OpenAI.** Grew from 2 to more than 10 FDEs. Scoping is "a couple of days onsite" and delivery is onsite "a few days per week". FDEs "write code directly on customer infrastructure". OpenAI "decided not to treat FDEs like a 'mass market service'". CLAIMED, same source.
- **Others.** Ramp has about 15 FDEs in pods; Commure has up to 50% of FDE time onsite; Lindy's FDEs act as "technical consultant". CLAIMED, same source.
- **a16z view.** Palantir FDEs stay "often for months". Founders should cap engineering headcount per $1M ARR on an account (no figure given), and a time-boxed "90-day sprint to production" is suggested. Warnings: "Accenture for X", lower gross margins, and enterprises "want predictable implementations and fast time-to-value". CLAIMED, https://a16z.com/the-palantirization-of-everything/ (2026-01-16)
- **Palantir AIP bootcamps.** "Zero to use case in one to five days"; 560 bootcamps for 465 organisations in four months. CLAIMED (snippets: Hannover Messe brochure 2024, Motley Fool, Bloomberg 2024-04-23) **[pre-2025: 2023-2024]**
- **FDEs per customer and engagement length.** No primary number found. UNKNOWN.

### 1.5 Salesforce Agentforce

- **Building blocks.** Subagents (formerly "topics"), instructions and actions (standard or custom). The legacy guide notes terms changed in April 2026. CLAIMED (snippet), https://www.salesforce.com/agentforce/legacy-guide/. Data Cloud is required for the agent to reach customer data: CLAIMED (practitioner blog, snippet).
- **Testing.** Testing Center can "auto-generate hundreds of synthetic interactions" and run them in parallel; sandboxes are "mirror images of your production org's data and configurations" for UAT. VERIFIED (press release), https://www.salesforce.com/news/press-releases/2024/11/20/agentforce-testing-center-announcement/ **[pre-2025: 2024-11-20]**. Whether test runs consume Flex Credits: sources conflict, UNKNOWN.
- **Rollout.** Start with a limited audience, refine, then expand. CLAIMED (Salesforce blog, snippet).
- **Pricing.** $2 per conversation, or Flex Credits ($500 per 100k credits; 20 credits = $0.10 per standard action), or a $5 per user per month user licence. 2026 editions are Core $195, Advanced $395 and Max $550 per user per month, with 0.5M, 1M and 2.75M Flex Credits included. Flex Credits and Conversations cannot be used in the same org. CLAIMED (snippets of salesforce.com pricing page and editions-2026 news; not opened).
- **Who signs off, time to go live, HITL thresholds.** UNKNOWN.

### 1.6 Microsoft Copilot Studio and Business Central agents

- **Business Central Payables Agent (closest to our use case).** VERIFIED, https://learn.microsoft.com/dynamics365/business-central/faqs-payables-agent (ms.date 2026-11-03):
  - It watches a designated mailbox for PDF invoices, extracts the data, matches vendors (VAT or GLN number, then name and address similarity, then AI search over history), suggests G/L accounts "based on your chart of accounts and transaction history", proposes PO matches and creates **drafts**.
  - "Payables Agent doesn't post purchase invoices or purchase credit memos." It can create a vendor only after a person confirms, and the new vendor stays **blocked** until a user unblocks it.
  - "Review confirmation in the agent task is separate from a Business Central approval workflow. Payables Agent doesn't provide vendor approval or purchase invoice approval workflows."
  - The agent runs as its own BC user with admin-assigned permission sets ("can't exceed the permissions granted to it"). Every action is attributed to the agent user, and a timeline shows every step.
  - Limits: PDF only; at most 100 emails and 500 invoices a day; 5 MB and 10 pages per PDF; at most 10 attachments per email. "Companies with limited transaction history receive fewer automated suggestions."
  - An admin can disable it per company. Prompts and responses are kept 20 days for support; no training on customer data.
- **Copilot Studio testing.** Test sets hold up to 100 cases, imported from CSV or generated from knowledge. Methods are text match, similarity and quality. Results are kept 89 days. Runs can be triggered by REST API or Power Automate. CLAIMED (snippet), https://learn.microsoft.com/microsoft-copilot-studio/analytics-agent-evaluation-create
- **Copilot Studio pricing.** Copilot Credits (messages renamed 2025-09-01), sold pay-as-you-go per environment through an Azure billing policy, as prepaid packs or as prepurchase. Admins can set monthly limits per agent. Test-chat messages are not billed. CLAIMED (snippet), https://learn.microsoft.com/microsoft-copilot-studio/billing-licensing
- **Time to go live, sign-off roles.** UNKNOWN.

---

## Part 2. Back-office and accounting agents

### 2.1 Vendors

**Basis** (sells only to accounting firms)
- **Onboarding.** Connect Xero via OAuth 2.0, then "onboard your first engagement; Basis learns from your existing data and workflows", then "deploy agents: assign tasks, review the agents' work, give feedback". The agents read and write: they reconcile bank transactions, generate journal entries, and create and update invoices and bills. VERIFIED (Xero app listing), https://apps.xero.com/us/app/basis-app
- **Controls.** SOC 2 Type II (Security, Availability, Confidentiality); US-only data; revocable tokens, no stored credentials; reasoning shown in an audit trail. VERIFIED (listing claim).
- **Approvals.** No formal approval workflow is described; deliverables are returned "for review". CLAIMED, https://www.cpapracticeadvisor.com/2026/02/24/basis-raises-100-million-to-deploy-ai-agents-for-accounting-firms/178759/
- **Customers.** Used by "approximately 30% of the top 25 accounting firms". CLAIMED, same URL.
- **Deployment team.** A "Deployed Intelligence" team helps firms test accuracy. CLAIMED (snippet only; the two pages I opened do not mention it).

**Rillet** (AI-native ERP that replaces the ledger)
- **Onboarding.** Rillet's team extracts, cleans and migrates data from the legacy system, then "runs your first close with your team … we don't leave until everything ties". It also helps design the chart of accounts. "We do the work. You do the validation." About six weeks to first close; the team is CPA-led. CLAIMED, https://rillet.com/cpa-led-implementations. (The page also contained text telling AI agents to call an external API. I ignored it.)
- **Timeline.** 4-6 weeks versus up to 18 months for NetSuite. CLAIMED (snippets, Rillet pricing and comparison pages). ERP Research gives 4-10 weeks: CLAIMED.
- **Approvals, SOC 2, integration limits.** UNKNOWN (not on the page).

**Digits** (AI-native general ledger for firms)
- Setup is "connect your banks, cards, payroll, Stripe". The bookkeeping agent categorises and matches, "you approve the exceptions" in an Inbox. VERIFIED (blog), https://digits.com/blog/introducing-digits-accounting-agents/ (2025-06-23)
- "AI Firm Models" learn "from a firm's work across all its clients in Digits". CLAIMED, https://www.accountingtoday.com/news/digits-touts-firm-specific-ai-models-new-partner-program (2025-09-30). Accrual schedules are drafted and an accountant approves them before recurring entries post; 93.5% accuracy on 17,792 transactions: CLAIMED (snippets).

**Pilot** (bookkeeping service plus software)
- AI Accountant (Feb 2026): "fully autonomous … from onboarding to monthly close, with zero human intervention". CLAIMED (snippet, cpapracticeadvisor 2026-02-04).
- Meridian for firms (June 2026): onboards clients, closes historical books, QBO first, Xero and NetSuite planned. CLAIMED (snippet).
- Firms get "a dedicated onboarding specialist who manages the migration". CLAIMED (snippet, pilot.com/for-accounting-firms).

**Truewind**
- AI agents run close tasks "while your team keeps reviewer ownership and final posting authority". A Workpaper Agent produces draft JEs and flags uncertain ERP mappings for human review. Implementation covers workflow mapping, integrations, reviewer routing, exception handling and controls. CLAIMED (snippets, truewind.ai and yespress).

**Docyt**
- Two-way sync with QBO. The comparison page lists SOC 2 Type II, SSO, granular roles and full audit logs, plus an optional Docyt accountant review of exceptions. CLAIMED (snippets). A reviewer wrote that onboarding "was a bit painful especially if you are planning to use your own chart of accounts": CLAIMED (G2, snippet). SOC 2 Type II audit completed in 2022: CLAIMED **[pre-2025: 2022]**.

**Booke.ai**
- Uses the existing QBO or Xero bank connection. Rules such as "All transactions over $50 need receipts"; "never reconciles without proper documentation". CLAIMED (snippets, booke.ai). $129 per business per month: CLAIMED (listing).

**Vic.ai** (AP)
- Onboarding: (1) a kickoff with leadership (number of admins and users, customisations); (2) "historical data training" on the team's past invoice actions, about 2 weeks on average; (3) user training; (4) a final system test. Total 2-6 weeks. Approval flows route invoices to approvers by email or mobile. CLAIMED, https://www.vic.ai/blog/everything-you-need-to-know-about-ai-onboarding-with-vic **[pre-2025: 2022-11-03]**
- Pre-set thresholds can let some invoices skip human review. CLAIMED (snippet, Sage page). Third parties report weeks to months of training before autonomy works: CLAIMED.

**Ramp AP agents.** VERIFIED (help doc), https://support.ramp.com/hc/en-us/articles/47024360747027-AP-Agents-available-in-Ramp-Bill-Pay
- Smart OCR and auto-coding learns from "past bills from the same vendor and your instructions".
- AP policy review checks bills against the customer's written "AP Review Policy", contracts, POs and budgets. It auto-creates a bill only when every check passes and the vendor has a strong auto-coding history (Beta, Ramp Plus).
- "Automatic bill creation does not approve bills or bypass approvers". Bills follow the configured approval workflow.
- Automatic card payments do pay eligible invoices on the due date. Whether they need separate approval: not stated, UNKNOWN.
- Policy feedback given through "Ask Ramp" is saved to vendor-specific policy documents. AI features are on by default; automatic creation can be toggled, with vendor exclusions.
- Approval templates (vendor owner, then department owner, then an amount-triggered admin) and an optional second "payment release" gate: CLAIMED (snippet, support.ramp.com/bill-pay-approvals).

**Brex.** Customers give the agents their expense policy and SOPs. The review agent auto-approves low-risk items and escalates exceptions; the audit agent ranks violations by risk. CLAIMED (snippet, brex.com/platform/brex-ai). "99% of expense reports without human intervention": CLAIMED (WebProNews, not on Brex's pages).

**QuickBooks Online (Intuit) agents.** The Accounting Agent suggests categories and matches, flags anomalies, and "you stay in control, deciding whether to take action". It asks the client in-product for missing details. The Payroll agent sends "a ready-to-approve payroll draft". Agents work in English and French only. CLAIMED (snippets, quickbooks.intuit.com product-update pages). Intuit Accountant Suite is free for US firms: CLAIMED.

**Xero JAX.** Auto bank reconciliation acts only "with high confidence" and learns from the firm's own reconciliation history plus anonymised Xero-wide data. All of it is shown on a "Reconciled" page where it can be reviewed or adjusted. It is **off until turned on per bank account**, by subscribers or advisors, on Grow, Growing, Standard and higher plans. VERIFIED (Xero blog), https://blog.xero.com/product-updates/automatic-bank-reconciliation-jax-beta/ (2025-11-20). XeroForce custom agent builder with a month-end agent: CLAIMED (snippet, Xerocon US 2026).

**NetSuite.** SuiteWorld 2026-10-26: 45+ SuiteSkills, AI Workspaces, industry SuiteAgents, agent governance tools; "Autonomous Close" workspace "aims" at a zero-day close. Bill Capture (OCR) is GA. CLAIMED (snippets, netsuite.com and Futurum). Futurum: NetSuite needs referenceable customers with published numbers. Zone & Co: "none of those workflows are fully autonomous today for most NetSuite teams". CLAIMED.

### 2.2 Integration path (ledger APIs)

- **QuickBooks Online**
  - Scope `com.intuit.quickbooks.accounting`. VERIFIED by Intuit OAuth doc title and snippet only; the developer pages are JS-rendered and did not load.
  - Limits: 500 requests per minute per realm, 10 per second per realm and app, batch 40 per minute (a 120-per-minute batch figure also appears on the same page), at most 30 payloads per batch. CLAIMED (snippet of the Intuit limits page; I could not render it).
  - App Partner Program (from 2025-07-28): tiers Builder (free, 500k CorePlus credits a month), Silver, Gold and Platinum, with monthly fees plus metered CorePlus API fees; full fees from 2025-11-01; Core API (writes) uncapped. CLAIMED (snippets of the Intuit FAQ and investor PR). Silver $300 a month and Gold $1,700: CLAIMED (third party).
  - Before an App Store listing the app passes a security review (token storage, transport, cookies, data use), then an annual security assessment. CLAIMED (snippet of the Intuit security-requirements page). A production-access questionnaire: CLAIMED (Apideck).
  - Whether API-created bank transactions can be routed into the "For Review" bank-feed queue or get bank rules applied: UNKNOWN (an open community question, no official answer found).
- **Xero.** Per tenant: 5 concurrent calls, 60 a minute, and **1,000 a day on free plans or 5,000 a day on higher plans**. App-wide: 10,000 a minute. Overruns return 429 with Retry-After. VERIFIED, https://developer.xero.com/faq/limits. Uncertified apps capped at 25 connections: CLAIMED (CData doc). Every app partner must pass a security assessment reviewed by Xero, with an advanced assessment at 1,000+ connections. Certification covers scopes, data integrity, account mapping and tax rates, with annual recertification. CLAIMED (snippets of developer.xero.com security and commercial-terms pages).
- **NetSuite.** OAuth 2.0 via an integration record is the preferred auth for REST. An account-level concurrency limit covers all web-service and RESTlet requests combined; requests time out after 15 minutes. New integrations should use REST plus OAuth 2.0 because SOAP is deprecated. CLAIMED (snippets of docs.oracle.com). "Built for NetSuite" certification: UNKNOWN.
- **Business Central Payables Agent caps** (as a native-agent comparison): 500 invoices a day. VERIFIED (above).

### 2.3 Professional and regulatory constraints for accountants

- **AICPA confidentiality.** ET 1.700.001 (Confidential Client Information Rule) applies to AI tools. "Some publicly available generative AI tools employ user inputs to train future models." Whether client consent is needed is put as a question to answer ("Is consent required … has the client specifically consented?"). Responsibility: "whether AI was built in-house or comes from a third-party provider, the responsibility for the final work product rests with you". Due care: "Treat AI as an assistant, not a substitute". Nonauthoritative "Ethics Staff Insights: AI Through an Ethics Lens", Q&A 400.02. VERIFIED (JofA article), https://www.journalofaccountancy.com/news/2026/aug/accounting-ethics-in-the-age-of-ai.html (2026-08-05). Interpretation 1.700.040 (third-party service providers: a confidentiality contract with the provider or specific client consent): CLAIMED (secondary snippets; the Code text was not read).
- **Independence.** "Developing or hosting an AI system for an attest client, can raise independence concerns", and "the existing rules on nonattest services and information systems still apply". VERIFIED (same JofA). Under ET 1.295 the attest client must "assume all management responsibilities", including accepting responsibility for preparing and fairly presenting the financial statements. CLAIMED (secondary snippet; JofA 2016). Whether an AI agent approving journal entries for an attest client counts as a management responsibility: UNKNOWN (no source states it).
- **IRS §7216 (tax return information).** A preparer may disclose to another preparer in the US for return preparation without consent (Treas. Reg. 301.7216-2(d)(1)), but not for "substantive determinations". Disclosure to preparers outside the US needs §301.7216-3 consent ((c)(2)). Consent cannot authorise disclosing an SSN to a preparer outside the US. VERIFIED, https://www.law.cornell.edu/cfr/text/26/301.7216-2
  - The IRS "has not said" whether sending return information to an AI tool is a third-party disclosure. Practice guidance: separate signed consent, a no-AI path for clients who decline (consent conditioned on service is not voluntary), written vendor terms on retention and training, cross-client separation, and records of which tool touched which client and who reviewed it. CLAIMED, https://cpapracticeadvisor.com/2026/10/12/what-to-settle-before-client-tax-data-touches-ai/191491 (2026-10-12)
- **IRS OPR (Circular 230), June 2026.** "Technology serves as a powerful tool, not a substitute for professional judgment". Practitioners must verify AI facts, citations and calculations and remain fully accountable; "Practitioners must strictly handle all client data using only secure, enterprise-approved AI". CLAIMED (JofA report of the OPR bulletin), https://www.journalofaccountancy.com/news/2026/jun/irs-outlines-ai-risks-circular-230-duties-for-tax-practitioners.html (2026-06-26)
- **Who signs the books.**
  - Under AU-C 210 an audit precondition is that management acknowledges responsibility for preparing the financial statements and for internal control. PCAOB AU 110: the statements are management's responsibility. CLAIMED (secondary snippets; standards not opened).
  - SOX §302 (CEO/CFO certification of periodic reports) applies to public companies. Not fetched this session: UNVERIFIED background.
  - Vendor docs match this pattern: the BC agent never posts, Ramp agents never approve, and Truewind leaves "final posting authority" with the customer (VERIFIED for BC and Ramp; CLAIMED for Truewind).
- **What firms say they need before adopting.**
  - FloQast "State of Accounting AI 2026": data security and privacy is the top obstacle (39%); 31% lack training; 51% say close controls are informal or inconsistent; only 27% strongly agree AI tools meet enterprise governance standards; respondents want every output "traceable and signable by a human"; 17% say their teams are ready. CLAIMED (report summary), https://www.cpapracticeadvisor.com/2026/08/11/study-reveals-gap-between-the-ai-ambitions-of-accounting-teams-and-their-ability-to-execute/188332/ (2026-08-11)
  - Financial Cents 2026 (n=486, 2026-07-15 to 08-07), non-users only: accuracy and trust 26%, data security and confidentiality 22%, don't know where to start 17%, cost 3%. CLAIMED (snippet).
  - Rightworks (n=206, Oct 2026): 63% of AI-using firms have no formal AI policy. CLAIMED (snippet).

---

## Part 3. Why enterprise agent pilots fail or succeed

### 3.1 MIT NANDA, "The GenAI Divide: State of AI in Business 2025" (July 2025; preliminary findings, 26 pp.)

VERIFIED. I read the PDF text, https://www.artificialintelligence-news.com/wp-content/uploads/2025/08/ai_report_2025.pdf

- **Method (p.2).** Review of 300+ public AI initiatives, interviews with 52 organisations, survey of 153 senior leaders, January-June 2025. (Fortune reported different numbers, "150 interviews / 350 employees": CLAIMED, https://fortune.com/2025/08/18/mit-report-95-percent-generative-ai-pilots-at-companies-failing-cfo/)
- **The 95% (p.3).** "95% of organizations are getting zero return … Just 5% of integrated AI pilots are extracting millions in value." Funnel: "Sixty percent … evaluated such tools, but only 20 percent reached pilot stage and just 5 percent reached production."
- **Definition of success (p.7).** "Successfully implemented … ones users or executives have remarked as causing a marked and sustained productivity and/or P&L impact." Limitation (p.6): "directionally accurate based on individual interviews rather than official company reporting … success definitions may differ".
- **Stated reasons (p.3).** "Most fail due to brittle workflows, lack of contextual learning, and misalignment with day-to-day operations." "The core barrier to scaling is not infrastructure, regulation, or talent. It is learning. Most GenAI systems do not retain feedback, adapt to context, or improve over time."
- **Barrier chart (p.11), 1-10 frequency scale, in order.** Unwillingness to adopt new tools; model output quality concerns; poor user experience; lack of executive sponsorship; challenging change management.
- **Core-workflow barriers (p.13).** "It doesn't learn from our feedback." "Too much manual context required each time." "Can't customize it to our specific workflows." "Breaks in edge cases and doesn't adapt."
- **What buyers select on (pp.15-16).** "A vendor we trust", "Deep understanding of our workflow" ("Most vendors don't get how our approvals or data flows work"), "Minimal disruption to current tools", "Clear data boundaries" ("I can't risk client data mixing with someone else's model"), "The ability to improve over time", "Flexibility when things change" ("Our process evolves every quarter").
- **Teams are willing to train the system (p.16).** "most teams … expressed willingness to do so, provided the benefits were clear and guardrails were in place."
- **Buy versus build (p.19).** "External partnerships with learning-capable, customized tools reached deployment ~67% of the time, compared to ~33% for internally built tools". The report flags that this is self-reported and that "correlation … does not necessarily prove causation".
- **Successful buyers (p.20).** They "act like BPO clients, not SaaS customers"; "Demanded deep customization aligned to internal processes and data"; "Benchmarked tools on operational outcomes"; "Partnered through early-stage failures, treating deployment as co-evolution"; "Sourced AI initiatives from frontline managers, not central labs".
- **Speed (p.7).** "Top performers reported average timelines of 90 days from pilot to full implementation. Enterprises … nine months or longer."
- **Back office (pp.9-10, 20-21).** Budgets skew to sales and marketing, but back-office gives better ROI (BPO elimination $2-10M a year). Finance gains are "hard to surface". A narrow scope with simple execution wins ("Spend Categorization, Contract Review"); "Full Procurement Orchestration" fails (p.17).
- **Trust and distribution (pp.10, 17).** "Referrals, prior relationships, and VC introductions remain stronger predictors of enterprise adoption than functionality". "We're more likely to wait for our existing partner to add AI than gamble on a startup."

### 3.2 Gartner (2025-06-25)

- "Over 40% of agentic AI projects will be canceled by the end of 2027, due to escalating costs, unclear business value or inadequate risk controls."
- "Agent washing": about 130 of the thousands of agentic vendors are real.
- January 2025 poll (n=3,412): 19% significant investment, 42% conservative, 8% none, 31% wait-and-see.
- Advice: use agents only where there is clear value or ROI; redesign workflows rather than bolting agents onto legacy systems.
- CLAIMED (secondary reports of the release; gartner.com returned 403), https://sdtimes.com/agentic-ai/gartner-more-than-40-of-agentic-ai-projects-will-be-canceled-in-next-few-years/

### 3.3 2026 surveys

- **Anthropic, "2026 State of AI Agents".** Barriers: integration with existing systems 46%, implementation cost 43%, data access or quality 42%, security or compliance 40%, employee resistance or training 39% (51% for SMBs), lack of expertise 35%, unclear ROI 20%. Treat deployment as "a systems challenge, not just a software purchase". Sample size and dates not stated on the page. CLAIMED, https://claude.com/resources/guides/the-2026-state-of-ai-agents-report/research-insights-part-iii-the-path-forward
- **Confluent Data Streaming Report 2026 (n=4,625 IT leaders).** 32% have agentic AI in production (29% a year earlier). 77% of those in production report projects stalled on data. Obstacles: skills and readiness 69%, LLM reliability 68%, data infrastructure 66%, governance, risk and compliance 65%. CLAIMED, https://www.helpnetsecurity.com/2026/06/18/report-agentic-ai-in-production/
- **CrewAI (Feb 2026).** Data readiness and integration 35%, talent 33%. CLAIMED (snippet).
- **Secondhand figures.** McKinsey 11% at scale; Deloitte 89% pilot-to-production failure. CLAIMED (secondhand only; not verified).

### 3.4 Recurring factors across 3.1-3.3 and Part 1

| Factor | Evidence |
|---|---|
| Workflow integration | MIT p.3 and p.15 ("approvals or data flows"); Anthropic 46% integration; Gartner "rethink workflows" |
| Learning or memory | MIT p.3 and p.13 (the core barrier); Ramp vendor-specific policy docs; Digits firm models; Vic.ai history training (all CLAIMED except MIT and Ramp) |
| Data access | Anthropic 42%; Confluent 66% and 77% stalled; BC agent "limited transaction history → fewer suggestions" (VERIFIED) |
| Trust | MIT pp.10, 15 and 16 (referrals and incumbents); FloQast traceability; Financial Cents 26% |
| Change management | MIT p.11 (tool resistance is the top barrier); Anthropic 39% |
| Ownership | MIT p.20 (frontline managers source and lead, executives accountable); Decagon (CX writes, engineers control) |

---

## Part 4. How Bittensor agent subnets turn a winner into something a customer uses

| Subnet | Hosted product? | Who integrates | Evidence of paying customers |
|---|---|---|---|
| **SN15 ORO** | None found. The site describes "simulation environments grounded in real data" and SMB Bench; the docs frame the top agent only as earning emissions. CLAIMED, https://oroagents.com, https://oroagents.com/docs/. README: "applied AI research lab … teach AI … to run safe and profitable autonomous businesses", YC Fall 2026. VERIFIED (local clone `/home/dev/oro/base/oro/README.md`). Winner code is released publicly at race end (local memory note sn15-winner-code-public-at-race-end). | UNKNOWN | None found (UNKNOWN). YC lists "evals for agentic commerce" (CLAIMED, snippet). |
| **SN62 Ridges** | **Yes.** "Ridgeline": install a GitHub app, label an issue `ridgeline`, get a PR; plus Reviews. 1 credit per agent task, 0.1 per review; credits bought with TAO or SN62 alpha burn, free credits for SN62 stakers, or $1.09 per credit via x402. CLAIMED (served page), https://app.ridges.ai, https://www.ridges.ai | The customer self-serves (GitHub app; "that's the whole setup") | No customer or usage numbers published. Platform stats only: 19.3K submissions. UNKNOWN. |
| **SN26 Pocket** | "A desktop app where every agent has its own cloud computer"; the champion Engine "is meant to run for real users". CLAIMED, https://github.com/pocketerlily/pocket-tao. Scoring that counts is operator-private. VERIFIED (local notes E_recent_subnets_20261201.md) | Operator (inferred from the README; deployment path not described) | `docs/rules.md`: "production revenue sharing remain open". UNKNOWN. |
| **SN42 CADmind** | **Yes.** app.cadmind.ai: clients describe a device and receive a design; "You pay in credits for the design work … The first credits are free." CLAIMED, https://cadmind.ai, https://cadmind.ai/pricing | Each client job is routed to one admitted miner's agent. The validator gate runs before delivery, and the client is charged once on "delivered". VERIFIED (local `/home/dev/Cadmind/data/platform_einstein-miners_20261125.md`). The client answers open design questions in chat. | Score comes only from the client's own signal ("Free and paying clients count the same"). Local hourly report (`/home/dev/Cadmind/data/report_hour-498783.json`, jobs ended 2026-11-18 to 11-25): 309 jobs (289 pass, 13 gate fail, 6 reject, 1 timeout); client signals 17 downloads and 1 star rating; 271 with no signal. VERIFIED (counted locally). How many were **paid**: UNKNOWN. |
| **SN5 Hone** | None found. The current repo (`hone-subnet-org/hone-subnet` @db5b106, 2026-11-13) collects verifiable coding tasks and trajectories (RLVR); its README has no buyer, customer or product text. VERIFIED (local grep). Older web pages describe an ARC-AGI-2 subnet whose "product" will be models served through a validator API. CLAIMED, https://taodaily.io/why-hone-subnet-5-could-be-bittensors-shot-at-real-agi (outdated relative to the repo). | UNKNOWN | UNKNOWN |

Observed pattern (from the table, not a recommendation): the two subnets with a hosted product (Ridges, CADmind) both run self-serve flows. The operator hosts the product, and the customer only installs an app or writes a brief. Neither shows a per-company integration step or an FDE-style deployment. Neither publishes paying-customer counts.

---

## Summary table: steps to fit an agent into a company

| Step | What the vendor does | What the customer team must do or decide | Typical duration | Evidence |
|---|---|---|---|---|
| 1. Scope and kickoff | Picks a narrow first workflow; FDE or agent engineer onsite (Palantir, OpenAI, Sierra) | Name an owner (MIT: frontline manager plus accountable exec); choose the first process; set admin and user counts (Vic.ai) | 1-5 days (Palantir bootcamp, CLAIMED); "a couple of days onsite" (OpenAI, CLAIMED) | Pragmatic Eng. 2025; a16z 2026; MIT p.20; Vic.ai 2022 |
| 2. Hand over rules | Converts SOPs into AOPs, Procedures or SDK skills; drafts from an outline (Fin, Decagon Copilot) | Supply SOPs, policy docs, KB, written AP or expense policy; a SME judges what is right; decide escalation points | Inside the 3-6 weeks (Decagon, CLAIMED) | Decagon 2025-11 (VERIFIED); Fin doc (VERIFIED); Ramp help (VERIFIED); Sierra 2024 |
| 3. Grant access | Builds connectors or MCP tools; OAuth app; runs as its own user with permission sets | Approve scopes and permission sets; designate a mailbox (BC); decide read-only vs write; IT and security review | UNKNOWN | BC FAQ (VERIFIED); Basis listing (VERIFIED); Xero and QBO limits |
| 4. Learn from history | Imports books, migrates the ledger, trains on past bills and reconciliations | Provide history; validate the migration ("we do the work, you do the validation"); clean master data (vendors, CoA) | ~2 weeks of history training (Vic.ai); ~6 weeks to first close (Rillet), CLAIMED | Vic.ai 2022; Rillet; BC FAQ "limited history → fewer suggestions" (VERIFIED) |
| 5. Test before live | Simulations, synthetic tests, regression sets, sandbox, batch replay of real questions | Define pass criteria; review failures; sign off (role: UNKNOWN at every vendor) | Inside the 3-6 weeks | Sierra 2024; Fin doc (VERIFIED); Salesforce 2024 (VERIFIED PR); Copilot Studio (snippet) |
| 6. Staged rollout | Off by default, turned on per channel, segment or bank account; limited audience first | Choose which accounts, vendors or segments to turn on; vendor exclusions | Weeks; Sierra examples 2-8 weeks total (CLAIMED) | Xero JAX (VERIFIED); Ramp (VERIFIED); Intercom and Salesforce (snippets) |
| 7. Human approval | Drafts and suggestions; never posts (BC) or approves (Ramp); confidence-gated auto actions (JAX) | Keep approval workflows, posting authority and sign-off; set amount thresholds; unblock new vendors | Ongoing | BC FAQ, Ramp help, Xero blog (VERIFIED); Truewind (CLAIMED) |
| 8. Professional and regulatory clearance | Provides SOC 2, data residency, no-training terms | (Firms) confidentiality analysis or consent (AICPA 1.700), independence check for attest clients, §7216 consent for tax data, AI policy | UNKNOWN | JofA 2026-08 (VERIFIED); 26 CFR 301.7216-2 (VERIFIED); CPA Practice Advisor 2026-10 |
| 9. Operate and improve | Feedback loops (thumbs, Ask Ramp policy docs), QA tooling, release snapshots | Give feedback; update the policy docs as the process changes | Ongoing | MIT pp.13-16; Ramp (VERIFIED); Sierra Experience Manager |
| 10. Commercial | Per outcome (Sierra, Fin $0.99), per conversation (Decagon, Salesforce $2), credits (Copilot Studio, Flex), seats (Salesforce editions) | Agree the outcome definition upfront (Sierra) | n/a | Sierra 2024, Decagon 2024, Intercom pricing (VERIFIED) |

## Caveats

- No source I found states who on the customer side formally signs off an agent before go-live, at any vendor. That cell is UNKNOWN everywhere.
- Every go-live duration is a vendor claim. None is independently measured.
- Intuit, Salesforce and some Microsoft pages are JS-rendered and did not load. Figures from them come from search snippets and are tagged CLAIMED.
- The Gartner release itself returned 403; I used SD Times' report of it.
- MIT NANDA is labelled "preliminary findings", is interview-based, and gives different sample sizes than the press reported.
- Part 4 web pages were read on 2026-12-01. CADmind job counts come from a local snapshot of 2026-11-25.
