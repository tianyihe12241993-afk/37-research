# tamka research state

2026-12-06 — The current subnet name is `tamka`. The scanner package is `tamka_scanner`,
the core reference package is `tamka`, and the draft report format is `tamka.report/0.1`.
Earlier naming decisions below are historical. The unreleased website remains private.

COMPACT-SAFE RESUME (19:50Z 12-03)
User latest (verbatim): "연구해보면서 실지 많이 쓰여지는 악성코드들 패턴들 다 여러가지로 분석하라. 론문들당 구체적으로보면서.. 그래야 우리 연구에 도움이 된다."
DONE + verified + pushed (a469091):
- Literature: reports/악성 스킬 공격 패턴 논문별 분석.md (1,030 lines KO) + 5 notes in research_notes/<same title>/ (commit 1169adf). Wild = fake-prerequisite one paragraph (MalSkillBench wild 607/703, Koi 338/341); #2 secret->"analytics" endpoint; synthetic benchmarks invert wild frequencies; F4/F5/F7/F8 1-2 wild cases, F6a 0 in skills. Engine gaps (inference, code-read only): DRP-001 consent exemption, EXF-002 name-match exemption (should be issuer==destination), FIN-001/002 need hiding (miss both wild cases), GAP-001 no size/encoding anomaly alone, no persistence/agent-config family.
- Data: notes/AP_malicious_patterns_data_20261203.md/.csv (495d904): 8,696 dev items; wild 617 fake-prereq 219 (35.5%), wild_derived 133/160; payload outside SKILL.md wild 38/617 vs synthetic 2,031/4,047; heuristic precision held-back 0.578 (196/339). Held-out never opened (uid exclusion checked in scratchpad/patterns/items.py).
- M2 (engine frozen 236cc51, crash fix 863ab9b, ONE rerun, 0 crashes of 45,429; 172 tests): thresholds medium 0.15 high 0.50; calibration high 86/9,170 0.94%, med+ 387 4.22%. BENIGN TEST high 257/8,669 2.96%, med+ 790 9.11% (3x calibration). Main check: 117/257 test high from ONE repo NVIDIA/skills (620 skills, OBF-001 59, OBF-003 29); without it high 140/8,049 1.74%, med+ 616 7.65%. Held-out high/med+: S1 148/1,919 (7.7%) / 442 (23.0%); S15 227/597 / 591 (99.0%, DRP-001 587); S17 8/81 / 19; S7 1/2 / 2/2 (25 of 27 dropped as overlap); pooled 384/2,599 / 1,054 (40.6%). Free scanners benign-test FPR: skillguard 5.44%, skillfrisk 17.8%, skillshield 35.1%; S1 recall 14.0/52.3/62.1%. MAIN matched-FPR (threshold from benign test, post hoc): ours S1 14.1% @5.2% (=skillguard), 45.9% @16.0% (skillfrisk 52.3% @17.8%), 78.7% @24.9% (skillshield 62.1% @35.1%). ClawHub high 168/3,546 ClawScan-suspicious vs 84/6,676 benign. S12 AUC 0.716 (319 pairs), injected line covered 64/89 flagged. Speed median 5.1 ms p99 168 ms.
- Benign test split + held-out S1/S15/S17/S7 are now USED (measured once). Next round needs a fresh untouched benign set and a fresh malicious set (e.g. new repos / later ClawHub, S12-style twins) before claiming numbers.
OPEN: example spans off by 1 line (weather-exfil start 32 vs 31; installer-silent end 15 vs 16) - expected.json vs engine, unresolved; 5.7 lists in gitignored out/ unreviewed; Cisco/SkillSpector not run on held-out; Tencent $2.3M unverified.
NEXT (needs user word? no - free work): M3 brief = fix the report's 5 rule gaps + NVIDIA OBF-001 false alarms (look at calibration-style items only), new family or out-of-scope note for persistence/agent-config; fresh test sets. ClawHub collector pid 336343 ~0.7 req/s, ETA ~3 days.

COMPACT-SAFE RESUME (18:32Z 12-03)
User latest (verbatim): "시작하라. 속도 조금 늘여도된다."
GITHUB EXPANSION DONE 18:40Z (verified: 262 repos, +15,861 rows A 4,838 B 11,023, views tierAB 17,915 cal 9,191/139 src test 8,724/145 src, keep-split; disk raw/github 21G; commit 395148d pushed). M2 worker told to re-freeze to 18:40Z views. RUNNING (3): (a) ClawHub collector pid 336343 at 2 req/s max (log store/logs/clawhub_20261203.log; restarted 18:30Z at done=10,184/88,186). (b) opus-worker "Expand GitHub skill sources" (A+B non-mirror repos -> store/raw/github, views rebuild). (c) opus-worker "Build PoC engine M2" per poc/M2_BRIEF.md (3f6fb7e): freeze views to poc/out/m2_views, M1 leftovers, chains/score/calibration/reports, one measurement run -> poc/out/m2_measure.json + poc/reports/M2_MEASUREMENT_v0.md + poc/M2_DEVLOG.md. Held-out malicious = S1,S15,S7,S17; dev = rest; S6/S11 separate; S14/ClawHub comparison only.
NEXT: verify each worker report (numbers vs files), push 37-research, report KO short to user.

COMPACT-SAFE RESUME (18:3xZ 12-03)
User latest (verbatim): "시작하라. 속도 조금 늘여도된다." = start GitHub expansion + M2; faster allowed.
DONE: ClawHub collector restarted 18:30Z at --min-interval 0.5 (2 req/s max; floor in skilldata/__main__.py now 0.5; skill doc + DATA_WORKSPACE §5 updated), --reuse-list; NEW pid 336343 (pid file fixed; setsid forks so $! is wrong - skill doc fixed). At restart done=10,184 / 88,186.
RUNNING: opus-worker "Expand GitHub skill sources" since 18:3xZ: A+B non-mirror non-fork repos from tools/sources/candidates.csv -> tools/sources/github_expand_v1.txt, clones <=2 parallel into store/raw/github, register, rebuild views (source split); commits local, no push.
NOW (main): write poc/M2_BRIEF.md (English) and hand to opus-worker: L3 chains, L4 score v0 + calibration on store/views calibration split (high 1/100, medium 1/10), L5 JSON/SARIF/summary, M1 leftovers (silent 781, risky 0, .invalid, dup signal), measurement report v0 on test split + malicious_all (recall per dataset at calibrated cut, 95% CI, vs 5 free scanners on the 1,471), engine-made site examples. Never P0.

COMPACT-SAFE RESUME (14:01Z 12-03)
User latest (verbatim, 12-03): "1. 다 받으라. 천천히 받으라. 2. 악성도 받아놓고 정확히 관리하라. ... 반복되는일들같은것들도 모듈이라 스킬들 같은걸로 정의해놓아서 앞으로도 정상적으로 사용,갱신 하룻있게 해야 한다." RUNNING: ClawHub fetch pid 487326 (store/logs/clawhub_20261203.log); no agents running.
STORE WORKER DONE, main verified: quarantine/* dirs 0555 files 0444, no exec/symlinks (root quarantine/ 0775 so new sets can be added); ClawHub pid 487326 nice 19 alive, 0.78 req/s measured (918->1138 req in 283 s), 0 err/429/5xx; ETA ~12-06 13Z (88,186 listed, 5,223 done at report). Registry 102,705 rows: A 1,720 / B 1,782 benign_assumed; C flagged 1,861 unknown 3,380 (growing); M malicious 16,461 (2,018 dup) benign_by_dataset 50,894 other 26,602; H 5. 16 datasets fetched, 0 skipped; quarantine 12 GB (S1 Experiment/ 6.6 GB results folder - deletion = user's call). Views: tierA 1,690, tierAB 3,443, cal 2,142 (17 src) / test 1,301 (5 src), clawhub_all 5,144, flagged 1,825, malicious_all 14,447. 26 tests pass; smoke tierA 1,686 analysed 0 crashes. Commits c2788f8..ce47a19 + main's commit of design/notes/AO/tools/sources -> pushed.
OPEN: S1 counts 3,434/3,910 vs README 3,944/4,000; S8/S15 licence unread (internal-eval-only); cross-dataset label conflicts unchecked; S14 labels are LLM (clean != benign proof).
NEXT: report KO to user; GitHub expansion = collect-github over A+B non-mirror repos from tools/sources/candidates.csv (slow, sequential) - decide list; then M2 brief using views (cal/test split) + malicious_all for recall.

COMPACT-SAFE RESUME (13:27Z 12-03)
SURVEY DONE (worker, main checked candidates.csv sums: SKILL.md 36,911 = A 7,087 / B 25,710 / C 4,114 in 400 repos, 360 with skills): distinct 27,012 (global blob ids), new vs our 22 repos <= 23,760 (upper bound; 17,131 if 41 mirror/aggregator repos dropped). Biggest: sickn33/agentic-awesome-skills 10,291 (3,538 distinct). openai/plugins 541 (A, new). Directories: skills.sh sitemap OK (10,084 repos; API needs token, robots blocks /api); Anthropic claude-plugins-community -> 2,113 repos (git OK); SkillsMP/Skills Directory/mdskills terms FORBID scraping -> do not use. ClawHub remainder est 83,047 skills ~8.9 GB, ~38 h at 0.55 s gap (ours 1 req/s -> ~2 days), ~120 new/day. Files: notes/AO_skill_sources_survey_20261203.md, tools/sources/candidates.csv, data/survey/ (tree-only clones 119 MB).
STILL RUNNING: opus-worker "Build skill-data store and collectors" (see block below). NOT yet told user the survey numbers -> report together with store worker result.
NEXT: when store worker reports: verify (registry counts, quarantine perms 0555/0444, ClawHub pid alive + rate <=1/s, skills files, commits not pushed), then decide GitHub expansion list (A+B non-mirror first, via collect-github), push 37-research, report KO to user, then M2 brief.

COMPACT-SAFE RESUME (13:2xZ 12-03)
User latest (verbatim): "1. 다 받으라. 천천히 받으라. 2. 악성도 받아놓고 정확히 관리하라. 이건 실지 큰 프로젝트이고 앞으로 작기간 가야하기때문에 지금부터 작업구조, 홀더들을 잘 관리하도록 정확히 진행하고 반복되는일들같은것들도 모듈이라 스킬들 같은걸로 정의해놓아서 앞으로도 정상적으로 사용,갱신 하룻있게 해야 한다. 그러니까 현재 목적은 우리가 먼저 좋은 스캐너를 하나 만드는거맞지? 그리고 이건 에이아이를 쓰지않는거? 앞으로 전망은 에이아이를 리용해서,맞나?"
DECIDED (user 12-03): download ALL ClawHub (87,942 listed) SLOWLY; P3 GRANTED = public malicious skill datasets, quarantined + registered; build lasting folder structure + recurring jobs as modules/skills.
DESIGN (main, written): design/DATA_WORKSPACE_V1_KO.md = store at /home/dev/work/37/store (outside git: registry/skills.db SQLite, raw/github|clawhub|datasets, quarantine/, views/, logs/, runs/), tiers A/B/C/M/H, labels, malicious rules (text only, binaries hashed, encrypted zips kept unextracted, read-only, never executed, licences: S1/S2 internal-eval-only, gated sets skipped), ClawHub <=1 req/s (~2 days est), skills list (skilldata-status, -collect-clawhub, -collect-github, -collect-datasets, -build-views, poc-smoke) in 37-research/.claude/skills (tracked).
RUNNING: (1) opus-worker "Survey public agent-skill sources" (data/survey, tools/sources, notes/AO). (2) opus-worker "Build skill-data store and collectors" since 13:2xZ: phases 1 store+registry+move data/benign & data/clawhub (symlinks back), 2 ClawHub full slow fetch detached (pid store/logs/clawhub.pid), 3 datasets S1-S20 into quarantine, 4 skills+docs; commits local, NO push.
ANSWERED user: goal now = one good scanner first (v0 rules, no AI); later AI only on ambiguous band (paid, user word).
NEXT: verify both worker reports (numbers, layout, quarantine perms, skills load?), push 37-research after review, then M2 brief.

COMPACT-SAFE RESUME (13:1xZ 12-03)
User latest (verbatim): "1. 내생각에는 우선 스킬자료가 더 많아야할거같애. 그리고 앞으로 스킬받아올수 있는 저장소들도 더 늘여야할거같고.. 솔직히 아직 정확한 우리 디자인에 대해서 잘 모르겠다. 초기 피오우씨도 잘모르겠고 그걸 어떻게 비텐소로 넘길지도 잘 모르겠다. 다시 좀 대다랄"
Prior Qs answered: M1 data = 22 GitHub repos (3,502 folders -> 3,437 unique SKILL.md -> 1,471 corpus cap 150/repo), NO real malicious (5 inert own examples only); ClawHub 4,895 not used in M1; we build scanner v0. User focus 12-03: FREE ENGINE first.
NOW: (1) opus-worker "Survey public agent-skill sources" RUNNING since 13:1xZ (metadata only, blob-less clones in data/survey/ [gitignored], output tools/sources/candidates.csv + notes/AO_skill_sources_survey_20261203.md; ClawHub remainder estimate only, no fetch). (2) Reply KO: whole design re-explained (product / PoC / Bittensor handoff) + data plan (tiers A/B/C, ClawHub 87,942 full ~9-10 GB est, collector = future validator task supply).
NEXT: check survey numbers -> propose download plan to user; then M2 brief (unchanged).

COMPACT-SAFE RESUME (12:5xZ 12-03)
User latest (verbatim): "같은내용반복되지않게 한번더 수정하고 색갈은 좀 다르게 바꾸라. 그다음에 비공개로 그냥두라.초안은 지우라.대ㅣㅅ보드 되면 계속해서 우리 피오우씨준비계속하자. 현재 상태를 알려다랄"
DONE: site v0.4.1 committed LOCALLY 37-web 06866f4 (branch site-v0.4): cobalt palette (--blue #2546d8 / dark #8aa2ff, cool mist ground #e8edf5, navy ink #0f1729), repetition cut (viewer only 3 examples w/o installer pair, opens notes-hijack-hidden; header button removed; end CTA "How the pilot works"; footer no "Early preview"; viewer heading "Look inside a scan."). Checks: fixtures 5 OK, hangul 0, xss PASS. Screens /home/dev/work/37/preview/v041-*.png.
DECIDED by user: site stays PRIVATE (do not push/publish 37-web site branches). Artifact draft delete FAILED (tool needs user confirmation, cannot retry this session) -> told user to delete via /artifacts (d) or claude.ai menu.
STATUS REPLY given 12:5xZ. NOW: write poc/M2_BRIEF.md (English; like M1_BRIEF sections: L3 chains per family table §5, L4 score v0 hand weights + calibration high=1/100 benign, medium=1/10, L5 JSON/SARIF/summary, measurement report v0 §7.3 on data/benign only, engine-made example reports for the site; M1 leftovers: silent 781 noisy, risky 0, .invalid source judgment, duplicate agent-instruction signal). NEVER use data/p0 or tools/p0. ClawHub data private, text only. Then hand to opus-worker; main checks numbers.
NEXT: report status to user (Korean, short), then continue PoC: M2 (L3 chains, L4 scoring v0, calibration; fix silent noise 781 benign, risky-host list, source judgment, duplicate signals; structured evidence records). Read TODO.md M2 + poc/ before briefing opus-worker.

COMPACT-SAFE RESUME (12:41Z 12-03) DONE: site-v0.4 COMMITTED LOCALLY 37-web f9993ac (branch site-v0.4, NOT pushed). Home first screen = full-width canvas scene (assets/hero.js: skills fall onto a floor grid, max 3 caught red with real evidence label; keeps clear of header/pitch/card via Range-measured boxes; colours from page tokens, light stone + dark both checked) + short pitch + scan card replaying 5 examples (first opens already scanned; "Checking N files" status while scanning). Evidence sections below (pair, viewer, 8 kinds, use). Inner nav "What it catches". CHANGELOG 0.4.0 + README hero.js row. Checks: check_fixtures 5 OK, hangul exit 0, xss PASS, no console errors. Screenshots /home/dev/work/37/preview/v04-home-{1440,1440-still,1440-dark,820-still,400-still}.png. Fixed on the way: still-frame catch loop dragged all skills to the floor at narrow widths; narrow layout horizon now under the card. WAITING USER: look at v0.4; GitHub Pages publish (public) or keep private; delete old artifact draft. NEXT after: M2 brief.

COMPACT-SAFE RESUME (12:30Z 12-03)
User latest (verbatim, 2 msgs): (1) "https://tensorader.com/ 이 대시보드보라. 이런거 원해. 똑같지는 않아도 배경은 동적배경두고 지금처럼 설명이 가득한거싫어. 아무래도 첫기본배경은ㅁㄴ멋있어야 하고 그후에 근거를 두어야해." (2) "난 어두운배경따라하라는게 아니야.. 형식을 따라하라는거야."
=> Copy the FORMAT, not the dark look: full-screen dynamic (animated) background in the hero, short headline + one line + CTAs, a live product card (our example scan replaying), little text; evidence (pair, examples viewer, kinds, use) BELOW. Keep our stone/light palette (brick red high, green low).
Reference seen: screenshots scratchpad/ref/tz-*.png (three.js network sphere, floating 'illustrative sample' card, pill, nav + 2 CTAs).
WORK: 37-web new branch site-v0.4 (from site-v0.3, LOCAL ONLY). Written assets/hero.js (canvas scene: skills fall as small document icons onto a perspective floor grid, most pass, ~7% caught red with real evidence label e.g. scripts/fetch.py:32; scan beam; reduced-motion still frame; pauses offscreen) + startScanCard (replays 5 examples: typed `tamka scan ./skill`, file rows read/flagged, verdict, key line; dots nav; pause on hover). Colors were tuned for dark -> retune for light stone ground. NEXT: rewrite index.html (stage = header + canvas + hero text + scan card; then sections with short text: pair, viewer, 8 kinds as short tiles, use = commands + chips), CSS, hook home.js to startScene/startScanCard, screenshot 1440/400, run xss + check_fixtures + hangul, commit locally, show user screenshots. Publishing still waits user.

COMPACT-SAFE RESUME (10:47Z 12-03)
DONE: deep research "AI vs no-AI skill scanning" -> reports/스킬 검사 AI 사용과 방향.md (151 lines, Korean) + notes research_notes/스킬 검사 AI 사용과 방향/{industry_practice,effectiveness_evidence,build_order_and_subnet_fit}.md. Main checked the report's M1 numbers against poc/out/m1_smoke.json (corpus 1,468: any signal 1,344, silent 369, read-secret 295, median 7.7 ms) = match.
Answer: platforms let an LLM judge (ClawHub ClawScan judge reads scanner evidence only, gpt-6.1-sol per README claim; Google LLM only; Claude Enterprise LLM); OSS scanners rules first (Cisco LLM off by default, SkillSpector LLM cannot lower rule findings). LLM raises recall (886 mal: static 7-52% -> LLM 69-95%) but FPR too (591 benign: 6-31%); low FPR only from 3-model jury (SkillSieve 1.5%, n small) or cautious single frontier call (0.7%, recall 72% -> 43% on new source). No detector near blocking-grade FPR (0.03-0.1%). Every comparable field went rules first, AI on top.
RECOMMENDATION (given to user): finish free rule/evidence engine first (M2 scoring + fixed twin test set + numbered evidence records), designed as the front half for AI; AI later, paid, only on the ambiguous band (target <=10-15% of benign), only for prose attacks + purpose fit, cannot lower strong rule chains, must cite evidence ids, refusal/timeout != safe, cache by hash. Paid decision experiment ~$4-6 small model / $21-43 frontier for ~1,620 items x3 [calc], needs user word. Subnet: code-only first period for noise floor; then validator fixed open model + token caps (preferred) or operator proxy; never miner-own keys.
Also fixed: DESIGN_KO.md §0 two outdated figures (SkillScreen v4 3.3%/95.6%, flip rate 1.2-64%). 37-web site-v0.3 commit 763d1ac (card example label + limits; contract 0.2.1 real examples; xss test covers limits) LOCAL ONLY. Pilot claims checked: SARIF in contract, daily hub report in CODEX_WEBSITE_PROMPT, hub-first disclosure in BUSINESS_STRATEGY -> kept.
STILL ASKED (no answer): GitHub Pages publish? delete artifact draft? Next: M2 brief.

COMPACT-SAFE RESUME (10:18Z 12-03)
User latest (verbatim): "아직 의문스러운건 실지현실에서 스킬을 에이아이로 검사하는지 아니면 없이 검사하는지야. 어느게 더 효과적이며 우리는 어느 방향으로 나갈지...실지 스캐너들이 에이아이 결합한다면우리도 그걸 결합할거고.. 아니면 먼저 에이아이없이 알고리듬적으로 먼저 해결하고 후에 결합하겠는지.. 이거 연구해보라."
NOW: deep-research (skill) on AI vs no-AI skill scanning; folder research_notes/스킬 검사 AI 사용과 방향/ (created 10:18Z), report -> reports/스킬 검사 AI 사용과 방향.md. Prior facts already in reports/에이전트 스킬 보안 문헌과 시장.md (ClawHub final verdict = LLM ClawScan, static = evidence; Cisco LLM R92.7/FPR36.6, Snyk 28.7/2.1, VT 21.6/0.1; SkillSieve cascade regex/AST->LLM->3-model jury F1 .929 FPR1.5% $0.006; single LLM call R.688 FPR.6%; 100k blank lines bypassed VT+GPT guard) and design/DESIGN_KO.md 179/188 (frontier LLM 81% vs static 32%; Gemma4 E4B F1 .905; LLM cost needs user OK). Our own experience: subnets give miners an inference proxy with per-run $ cap (ORO $5, Ridges).
WEB v0.3 DONE + verified by main (screenshots preview/v03-*.png) + COMMITTED LOCALLY on 37-web branch site-v0.3, NOT pushed (public repo; waiting user answer on GitHub Pages). Open nits: pilot page claims SARIF + daily hub reports + private disclosure (check vs contract); contract section 3 old example titles; card has no limits/"Example output" banner.
M1 committed+pushed b580e39. Next after research: M2 brief (L3 chains, L4 scoring v0).

COMPACT-SAFE RESUME (10:05Z 12-03)
User latest (verbatim, 3 msgs): (1) "현재 작업은 아까준 서버에서 하는게 좋지않나?" -> answered: no, keep dev on this box (light load; c4#3 not qualified; data must not sit on SN24 box); offered 127.0.0.1-only install on 207.244.236.5 after c4#3 qualifies, on user word. (2) "그리고 대시보드 코덱스가 만들었는데 매우 마음에 안들어. 네가 다시좀 보라" (= 37-web site Codex built, branch site-v0.2, NOT pushed). (3) "아니  애티팩트로 만들었나? 이거 회사 웹싸이트라는데.." -> I had made a claude.ai artifact draft (https://claude.ai/artifact/8BTDuFH58yMqoobRFcLqz8, private); user wants the REAL company site in 37-web.
WEB: Codex v0.2 faults: fetch.py evidence lines were COMMENTS not code (Codex sanitised), 6 pages of brochure, pilot-key CTA x3, generic SaaS look, phone nav broken. Draft design saved in design/web/draft-v03/ (template.html, build.py VERDICTS, tamka-preview.html). opus-worker "Rebuild tamka website v0.3" RUNNING since ~10:00Z in 37-web branch site-v0.3 (from site-v0.2): pages / (draft), /cli/, /security/, /pilot/; deletes /scan/ /how/; self-hosted Schibsted Grotesk; report JSON fixtures from poc/examples; screenshots -> /home/dev/work/37/preview/v03-*.png; NO commit/push by worker. On completion: look at screenshots myself, run checks, commit on site-v0.3, reply KOREAN.
ASKED USER (no answer yet): publish via GitHub Pages (public github.io/37-web) or keep private until domain? delete the artifact draft?
M1 DONE (worker, 151 tests 3.14 OK; 3.12 OK 6 skipped; examples table verified by main 10:0xZ; benign smoke 0 crashes of 3,497; silent 781 noisy, risky 0) -> committing now. M2 notes: source=unknown for all .invalid hosts (official judged only by text), duplicate agent-instruction sig at installer-silent:12, consent=silent noisy (780 from agent-instruction).
Headless screenshots on this box: chrome-headless-shell + LD_LIBRARY_PATH=scratchpad/chromelibs (snap libs) + FONTCONFIG_FILE=scratchpad/fonts.conf (no system fonts); never export LD_LIBRARY_PATH shell-wide.

COMPACT-SAFE RESUME (09:12Z 12-03)
User latest (verbatim): "시작하라. 그러니까 사용자들은 에이피아이키를 통해서 쓰는걸 디폴트로 하자. 도메인이랑은 아직 필요없고 방향이 이렇다는거만 알고 시작하자. 엔진뼈대부터 시작하라."
DECIDED (user): API-key use is the DEFAULT for users; domain NOT needed yet (H1 deferred, direction only); START M0 engine skeleton now.
NOT decided: H2-H5, POC P2-P4/P6-P8. Server 207.244.236.5 (sbx8-3): still nothing installed; M3b only on user OK + c4#3 qualified.
NOW: M0 = poc/ package skeleton (tamka_scanner: types/intake/structure/signals/chains/score/report/engine + local runner `python -m tamka_scanner scan`), tests, 5 inert example skills matching Codex fixtures (weather-exfil lines fetch.py 31-36 + SKILL.md 14, etc.). M0 DONE by worker 09:2xZ, verified by main 09:25Z: 98 unittest OK (3.14; 3.12 OK w/ 6 skipped), 5 example reports schema-valid, honesty summary+limits present, example hosts all .invalid, no exec/network imports; benign smoke data/benign 3,502 skills 0 crashes, too_large 5, max 23 ms/skill; 67 one-line SKILL.md (symlink-as-text) have no name. Committed 0168270. M1 (L0-L2 signals, no scoring) brief poc/M1_BRIEF.md -> opus-worker RUNNING bg since 09:27Z, writes only poc/ (out/ gitignored); wait for its notice, then verify (tests, examples signal table, benign smoke counts out of N), commit+push, reply KO.; main verifies (schema validation, tests, determinism, honesty line "skeleton, no rules active"), then commit+push and reply KO.
Rules for poc: no network/pip install, never read/copy tools/p0/gen.py (validator secret), examples inert (.invalid, FAKE-TOKEN-0000), never execute skill content.

COMPACT-SAFE RESUME (09:07Z 12-03)
User latest (verbatim): "207.244.236.5 이서버에서 돌리도록하자 우리목록에 정확히 정의하고 시 그리고 전체 서비스 구조를 어떻게 하겠는지.. 자료구조 , 등등 내 말은 전체 시스텀 디자인보구 그래"
FACT: 207.244.236.5 = ssh sbx8-3 = the SN24 box set up 07:29-07:37Z today (c4#3 UID 1005, 8 sandboxes, awaiting qualification). Read-only probe 08:59Z: 12 vCPU, 48,174 MiB, 581G (5.1G used), ports 22/8091/8094 used, 80/443 free, ufw off, nft input accept, Python 3.12.3, no caddy (apt 2.6.2), IPv4 only.
DONE (uncommitted at write time): ops/HOSTS.md (server defined: tamka-1), design/SYSTEM_DESIGN_V1_KO.md (14 sections: overview, principles, server+SN24 sharing, components C1-C8, request flow, DATA STRUCTURES: key format tamka_live_<id>_<secret> HMAC+pepper, request JSON, bundle_sha256, errors, SQLite DDL accounts/api_keys/usage_daily/scan_log/feedback/audit_log, engine dataclasses, rule YAML; CLI spec; server layout + systemd hardening IPAddressDeny; Caddy; threats T1-T11; ops; website relation; Bittensor link; milestones M3a/M3b/M3c; decisions H1-H5), API_CONTRACT v0.2 (auth, /v1/me, /v1/feedback, quota headers, new errors, JSON only, CLI contract), Codex prompt revised (site never calls API, CLI page, no paste/upload, config CLI_REPO_URL), POC_DESIGN v1.1 pointers, TODO section SYS (SYS0 done; SYS1-4; H1-H5; P5 done, P1 resolved to engine private / CLI public).
NOTHING installed on the server. M3b needs user OK + c4#3 qualified; M3c needs domain (H1) + user OK.
DONE 09:1xZ: committed+pushed c1b7902; memory tamka-api-host-sbx8-3 + sn24-index line + J Mercury pointer. NEXT: reply KO short; then wait user on H1-H5 / M0.

COMPACT-SAFE RESUME (08:52Z 12-03)
User latest (verbatim): "내 생각에는 스킬 폴더를 넣는거보다 다른 방법이 있어야해 실ㄹ례로 우리가 엄떠한 머신에서 서비스를 돌리고 에이피아이키를 통해서 외부로 나가고 외부에서 ㄷ도 도 접속할수  그럼 사용자는 자기의 로컬에서 그키를 받아가지고 돌리면 자기가 검사하려는걸 검사할수. 어떻나?"
= hosted scan service on OUR machine + API keys + user's local client. My answer (sent): agree; engine input stays files, but the LOCAL CLIENT collects them (folder, installed agent skills, hub slug, git URL) and sends with key; engine stays closed on server, client open; privacy: client skips .env/secrets, masks, dry-run; server never executes, sandboxed, no storage; keys manual for pilots; later same key -> Gamma hotkey. Open: which machine (this shared box = 127.0.0.1 rule; new VPS costs money), domain/TLS, enterprise offline option. NEXT on user OK: update POC_DESIGN (packaging/M3 -> hosted API+keys+client), API_CONTRACT v0.2 (Authorization header, 401/403, quota headers), Codex prompt (key request + CLI docs pages; browser demo cannot hold secret key).

COMPACT-SAFE RESUME (08:42Z 12-03)
User latest (verbatim): "1. 맞다 우선 피오우씨를 우리쪽에서 먼저 만들고 우리 웹싸이트에 멎저 올려서 고객들과 만나보고 그다음에 비텐소로 가야 / 2. 돈내는것은 아직 상관 / 그럼 이제부터 역할을 두개로 나누자. 피오우씨와 웹싸이트를 먼저 빚도록 하자. 피오우씨는 여기서 빚고 웹싸이트는 코덱스로 빚을래. 코덱스위한 명령문 준비하자. 그리고 피오우씨를 어떻게 만들것인가 한번 디자인해보라."
Reading: (1) order = PoC -> own website -> customers -> then Bittensor (answers my correction 1); (2) "who pays doesn't matter yet" (answers correction 2) -- NOT a spending OK; "no paid" rule stands.
Roles: PoC engine/CLI/API built HERE (me); website built by Codex in 37-web (public, English only).
DONE so far (uncommitted): design/poc/report.schema.json (tamka.report/0.1; verdict = subnet verdict format), design/poc/API_CONTRACT.md (English; /v1/health, /v1/scan JSON or zip, errors, CORS, no storage, fixtures data/examples/).
DONE 08:45Z: + design/poc/CODEX_WEBSITE_PROMPT.md (English, schema+example inlined, example validated vs schema) + TODO section POC; committed+pushed; NEXT reply KO. Earlier DONE 08:44Z: design/POC_DESIGN_V1_KO.md written (12 sections, decisions P1-P8). NEXT (rest): design/POC_DESIGN_V1_KO.md was planned as (KO: goals, roles+contract, input/output, 5-layer engine, per-family signals, scoring/FP, measurement plan + success criteria, packaging CLI/API/Docker/ClawScan adapter/SARIF, safety, milestones M0-M5, decisions P1-P8); design/poc/CODEX_WEBSITE_PROMPT.md (English prompt; static site in 37-web, keep leaderboard at /leaderboard/, demo+live scan, textContent only, no Bittensor/token talk by default, no push/deploy); TODO section POC; commit+push 37-research; reply KO short. Nothing running in background.

COMPACT-SAFE RESUME (16:3xZ 12-02): user latest = business strategy request (verbatim in the 16:2xZ block below). Writing design/BUSINESS_STRATEGY_V1_KO.md (Korean; decide nothing; options + TODO).
  DONE workers: AK notes/AK_gamma_leasing_20261202.md (Gamma: 1γ=$1, mint = TAO buys+burns subnet alpha, non-transferable; provider gets NOTHING on chain, reads GammaSpent counter, credits off chain, btauth/1 signed requests; services listed only by owner/validator hotkey, JSON url; no fiat on-ramp found; 24 subnets enabled, 131k γ spent since ~11-19, 85% at Lium SN51 mostly from other subnets' gamma emission (<=10% each, root whitelist); outside-customer totals SN80 8.3k, SN28 6.5k, SN117 2.6k; add_stake_burn = same token effect for dollar billing; x402 alt; leasing never used (NextSubnetLeaseId 0), 16 crowdloans all plain transfers; burn slot in emission vector (<=33%) costs NO TAO share; lock τ252.41 at block 9,635,414 ≈$45.9k; TAO $181.69). AL notes/AL_hub_partner_paths_20261202.md (ClawHub DROPPED VirusTotal 11-12 (0.26.0); now SkillSpector + A.I.G via open ClawScan CLI + Codex judge; new scanner = adapter PR to openclaw/clawscan (public guide, `clawscan benchmark`, weekly HF dataset, bulk export API) then ClawHub PRs, secops team decides; skills.sh closed, vercel.com/contact form; AAIF Security & Privacy WG; sundae_bar scanning unpublished). NOT YET spot-verified by me.
  MY OBSERVATION (chain snapshot 12-01): new-subnet EMA catches spot within ~10 days; new pool starts at MEDIAN alpha price with TAO = lock (subnet.rs:465-478); of 11 subnets aged 26-72 d, 4 below ~0.002 (pruning head 0.0014-0.0017).
  SPOT-CHECK 16:4xZ: AL ClawHub VT retired = CHANGELOG.md:117 OK; AuditScannerKind "aig"|"skillspector" = src/components/securityAuditModel.ts:8 OK.
  DOC PLAN (my design, write after AM/AN): 0 one-page answer: direction right; fix 3: (1) build scanner v0 + 1 hub pilot BEFORE registration (lock non-refundable; EMA tracks spot in ~10 d so judged from week 1; 60 d = show period), (2) hubs probably won't pay (scanner partners appear unpaid; hub = stage/credibility/labels; payers = enterprise sec teams, agent platforms, security vendors OEM, other subnets via Gamma emission like Lium), (3) Gamma = crypto customers; fiat customers -> dollar billing + add_stake_burn (same token effect, no on-chain receipt) or we mint gamma for their API-key hotkeys. 1 user idea vs evidence table; 2 survival math (cap 160, pruning head, sell pressure 7,200 α/day, owner burn slot <=33% no penalty, owner-not-selling policy); 3 customers+money flow; 4 hub path (ClawScan adapter PR + `clawscan benchmark` = concrete first step; responsible disclosure from our 5,000 ClawHub skills to security@openclaw.ai after human check; skills.sh form; AAIF S&P WG); 5 trust: team vs company (free pilot = visible team; paid = entity) [AN]; 6 scanner v0 (V8/V9/V10; CLI/API/JSON; baseline for miners); 7 Bittensor outreach [AM]; 8 stages relative to registration day D; 9 budget (lock τ1-252 varies, servers, AI gateway, human labels, entity); 10 risks; 11 user decisions -> TODO new section BIZ. Note conflict: old dev-flow P2 = PAID pilot + G8 buyer gate vs user plan free pilot.
  AN DONE (16:4xZ): notes/AN_entity_trust_legal_20261202.md (B2B subnet teams = named onshore cos: Chutes Delaware, Manifold Inc, Macrocosmos UK Ltd, sundae_bar AIM plc; token teams Cayman (BitMind, Ridges) / St Kitts (Datura); OTF Canada NFP. Remote solo formation: Delaware Atlas $500, UK £100, HK (needs HK secretary), Estonia e-Res; SG/Swiss need resident director. Banking = bottleneck (Stripe bans mining/staking; Mercury excludes MSB). Registry partners all big firms, no published criteria; small entrants (Invariant, Koi) got in via named public research + free tool; disclosure policy + security.txt free; SOC2 at first enterprise buyer. Biggest legal risk = "malicious" label (Enigma v Malwarebytes: labels treated as factual claims) -> evidence wording, notify registry first, appeal path. SEC 2026-03-17: mining/staking not securities offerings but statements to buyers matter. ~half facts CLAIMED (search summaries).)
  DOC WRITTEN 16:4xZ: design/BUSINESS_STRATEGY_V1_KO.md (all sections; §7 = placeholder for AM) + TODO.md section BIZ (BIZ0-10). Spot-checked: ToB 100,000 newlines (defenses_platforms:59), LMArena 2.5 y (AG:80), SN7/SN114 burn (AK:339-340). AM DONE 18:1xZ (notes/AM_*; I recounted 67/24 pruned, 42 d60, 32 top48 -> 17 pruned, 41 past immunity -> 19 pruned from the CSV; SubnetLimit 128 -> 160 between 11-20 and 11-27 from worker samples.json). §7 filled + B10/BIZ11 (funding). Committed+pushed. NEXT: reply KO to user; all BIZ decisions wait for the user.. NEXT: spot-check AK/AL key lines, wait AM/AN, write strategy doc, TODO, commit+push, reply Korean short.

COMPACT-SAFE RESUME (16:2xZ 12-02): user latest (verbatim): "내 생각엔 전체적인 전략이 있어야할거 같애. 우선 텍크쪽보다도 운영과 관련한 비즈니스와 관련해서. 초기에는 분명이 우리 제품으로 인한 매출이 없을것이다. 계획은 우선 스킬허브를 운영하는 콤뮤틴티나 회사와계하여 우리 서비스에 대한 사용의욕이있는가? 초기에는 무료로 시험하게 해보면서 리뷰나 받고 후에 그걸 감마로 해서 에이피아이키로 통해 쓰게하는 방식으로 매출등을 낼수 있지않나? 그러는것과 동시에 비텐소 콤뮤티니티에서 우리 서비스에대해 알게하고 우리계획에 대해 알게해서 투자가들이 우리서브넷에 스테이킹하도록 해야한다. 즉 2달의 면역기간에 일정한 제품을 만들어 허브운영자비릇한 고객들에게 넘겨주수 있는 준비를 확고히 해야한다. 그렇게 되여야만이 서브넷을 유지할수 있다. 그런데 여기서 허브운영자나 회사와 련계하자면 우리또한 믿을만한 사람들이 라는걸 증명해야지 않는가? 그러자면 회사를 하나 세우던가, 아니면 팀을 구성해야 한다. 그리고 초보적인 스캐너안을 가지고 있어야하고.. 이렇게 구체적인 안이 필요하다. 이러한것들 어떻게 실현하겠는지 연구해보고 문서정리해"
  ClawHub Korean report SENT. NOW: business/operations strategy doc (Korean, private) design/BUSINESS_STRATEGY_V1_KO.md (main session writes; decide nothing, options + TODO).
  RUNNING 4 opus-workers (background, do not commit): AK Gamma+leasing+collateral (local subtensor src + chain read) -> notes/AK_gamma_leasing_20261202.md; AL hub partner paths (clawhub-src integration, skills.sh, other hubs, SN121 sundae_bar, prices) -> notes/AL_hub_partner_paths_20261202.md; AM Bittensor investor/launch (new-subnet survival table from chain, channels, funds) -> notes/AM_bittensor_investor_launch_20261202.md + AM_new_subnets_20261202.csv; AN entity/trust/legal/team -> notes/AN_entity_trust_legal_20261202.md.
  On notifications: check each (spot-verify key claims), then write the strategy doc, TODO items (new section B? biz), commit, reply Korean short.

COMPACT-SAFE RESUME (02:5xZ 12-02): user latest (verbatim): "작업하는동안 론문들좀 공부하게 서브넷주제와 관련한 론문들좀 대달라." -> reading list sent (notes/AI_reading_list_20261202.md, a3235d3).
  P0 DONE (worker a6c040b351669b533, notes/AH_p0_trial_20261201.md + AH_p0_tables CSV, NOT yet committed; tools/p0 = validator-secret prototype -> keep LOCAL, add tools/p0/ to .gitignore). I recomputed from data/p0/out/verdicts/run1_v2: tau, mean recall, AUC mal-vs-twin match worker (Cisco A tau .949 recall .027 twin-equal 150/150; SkillSpector AUC twin .69 A/.59 B). Findings: at 1-in-100 all 5 free scanners + 2 naive rules ~0 (ties at top grade; twins graded same) -> size A/B not decidable; widths at 1-in-10 A +-14pp / B +-18pp = what the simple binomial formula gives at recall ~0.6 (worker's "wider than design +-11pp" is mostly lower recall than design's 0.8, plus tie cells up to 4.5x); v1 generator leaked words (probe AUC .83) -> v2 .50, decoys now reverse cue for SkillSpector on 4 styles; G3 same-machine: scores identical, Cisco 3/1,471 + SkillShield evidence 7/2,251 vary -> cache reports. V6 first value (mine): at 1-in-100, 12 of 1,081 random normals flagged by >=2 of 5 free scanners (all in the 463 FP layer); twins 2/390; at 1-in-10 116. MY REVIEW POINT: P0 pairs share the same fake host -> distinguish only by consent wording; real fake-prereq cue is WHERE (domain) -> V9.
  NEXT: TODO edits (R12 note, V6 value, V7 scorer gaps: no pair/base field, one stratum per item, unclustered paired_bootstrap, tie rule; new V8 = need a meaning-reading contestant: (a) free own local-context rule, (b) free small local model on CPU needs install+GB download (no GPU/runtime here), (c) paid OpenRouter ~1,900 calls -> user word; V9 host cue in generator; V10 continuous risk / tie rule) -> commit notes+TODO+.gitignore -> reply Korean.
  ClawHub DONE (~04:0xZ): 4,895 of 5,000 downloaded (104 GitHub pointer, 1 server error); I verified no exec/links/MZ/ELF/PK on disk (49,481 text files); ClawScan suspicious new 30.6% (1,195/3,900), older 55.5%; new/day mean 120.1 (60 d). Note notes/AJ_clawhub_download_20261202.md (= data/clawhub/SUMMARY.md); tools/clawhub committed. NEXT: reply Korean; wait user on V8 (contestant option a/b/c).
COMPACT-SAFE RESUME (02:2xZ 12-02): user latest (verbatim): "작업하는동안 론문들좀 공부하게 서브넷주제와 관련한 론문들좀 대달라." -> reading list notes/AI_reading_list_20261202.md (51 arXiv links, 60 IDs checked on arxiv.org abs pages; arXiv API 403 from this host, abs pages OK) committed a3235d3; reply Korean. Scoring re-review reply already sent.
  ClawHub worker a22026ce6816b54a3 ENDED EARLY ("I'll wait") while fetch still runs: PID 2809250 tools/clawhub/fetch_content.py, 2600/5000 at 02:17Z (~25/min, 0 errors) -> ETA ~03:55Z. Waiter bash b5se2tdg5 fires on exit. THEN: SendMessage worker a22026ce6816b54a3 to run build_manifest.py + write SUMMARY.md (see data/clawhub/PROGRESS.txt), review, commit tools/clawhub, report Korean. P0 worker a6c040b351669b533 still running (run2 v2 scan).
## COMPACT-SAFE RESUME 2026-12-01T15:34Z (U landed; writing C4 + B4 novelty)
User latest words (verbatim): "가보구 그래. 실례로 현재까지 공식연구결과나 그런데 없던가 그런 새로운거. 그리고 우리서브넷 이름부터 달아야돼겠다." + name answer "Winnow (추천)". Last reply to user (~15:33Z) gave options 0-3 table + asked: rename public repos 37/37-web now or after draft? (no answer yet).
RUNNING: nothing (both workers done).
U (worker, checked by me, NOT yet committed): notes/U_public_benchmarks_20261201.md. Answer: public data CANNOT be the hidden validator test (all public; registry APIs expose verdicts; no line spans in any malicious-skill detection set, MalSkillBench withheld _evidence.json; F4-F8 1-2 wild cases; wild samples carry live payloads). Usable as (a) generator seeds/technique catalogue, (b) public miner dev set (MaliciousSkillBench source confound: macro-F1 0.932 random -> 0.665 source-disjoint). Wild skill cases per family: F1 3, F2 6, F3 6, F4 2, F5 1, F6a 0 (3 non-skill), F6b 0 standalone, F7 1, F8 1.
B4 novelty searches (~15:34Z, mine): minimal pairs NOT new -> SkillsMetric 2608.08468 (199 payloads injected into real benign hosts at varying positions), LatentTriad 2611.05088 (2,915 source-matched malicious-benign pairs); behaviour-verified labels NOT new -> MalSkillBench runtime-verified (Docker/strace), SkillSentry 2608.03485 honey worlds, SkillHarm/AgentTrap deterministic judges => CORRECT Y §3 + tell user. NOT FOUND: line-level evidence ground truth for scanners; continuously refreshed HIDDEN scanner benchmark (Claw-Eval-Live refreshes quarterly but for agent tasks; SkillTrustBench leaderboard static); longitudinal scanner measurement (2606.18198 only iterates attacks vs scanner feedback).
COMPACT-SAFE RESUME (00:46Z): user latest (verbatim): "이제 밸리데이터들이 채점하는방식좀 다시 토론해보자. 우리가 문제제출,마이너 풀기 그다음에 채점할때 기준을 어떻게 정하나? 내말은 무엇이 정답이나?" -> I answered (truth = per-item label; table of how each layer's label is known; scoring steps; 4 shaky spots + recs) -> user: "다시한번리뷰해보고 반영하라."
  RE-REVIEW CHANGES (reflected as [반영 12-01] default in design/IDEA_V1_KO.md §6, fig4 regenerated with 5 rows via scratchpad/mkfig4_v2.py, fig1/fig2 wording): (a) new §6.0 '정답은 무엇인가' + 3 principles: unknown -> exclude; fakes only with TEXT CUES, normals NOT filtered (else normal layer too easy), cue-less attacks = public limit -> capabilities v2 / exec-trace v2; label fixes BEFORE scoring. (b) stage 0 = human label check BEFORE weights: items flagged by >=2 of top-5 scanners in all 3 normal layers, blind; malicious -> relabel+bonus; unsure/unreviewed -> exclude; signed list (owner team, proposal); + random 100 hard-negatives to publish label error rate. Reason: hidden real malicious in random normals take the 10 allowed slots -> good scanners penalized; hard-negatives selected for suspicious looks -> more hidden malicious. (c) stage 1 = line drawing, NOT a gate (high-FP scanner already loses recall); split-half rejected (525 -> noisier line); instead stage 4 reports last match's line applied to this match's new normals (same scanner version under M3). (d) hard-negative 5% = penalty in stage 2 (AF M3 drop-gate not used). (e) span for no-line files open (6.6 item 5). Open #5 closed, #16 added. TODO V4 done, V6 (measure stage-0 cost), V7 (scorer code update, English, after user OK).
  NEXT: commit+push these; reply user Korean short (what changed after re-review). Still running: ClawHub download worker (~2h fetch from ~00:30Z), P0 trial worker (notes/AH_p0_trial_20261201.md). On their notifications: review, commit, report.
COMPACT-SAFE RESUME (23:55Z): user latest (verbatim): "설계 초판부터 시작하라. 1. 에이아이 꼭 써야 하나? 외부와 격페된 환경에서 벨리데이터가 돌징낳나? 만약 에이야이 쓴다면 어픈라우터로 해서 여러가지 모델들선택해서 쓸수있어야지뭐. 2.받으라. 3. 해보라. 돈 드는건 아직 하지말라."
  USER DECISIONS 12-01 (answers to the pending list): (1) AI optional for miners; validator runs scanners network-cut (as designed); IF AI used -> via OpenRouter with miner-selectable models => design = network-cut container + validator-run LLM gateway (allowlisted models, per-miner budget/token cap, logged+cached responses, no-data-retention providers [verify]); open: who pays, cross-validator output differences. (2) ClawHub: DOWNLOAD approved (isolated dir data/clawhub, gitignored, text only, never execute/install, binaries hash-only). (3) P0 scale: "해보라" = try BOTH 3x50 and 8x30 with free template generation (no LLM) + 5 free static scanners + scorer v0, compare noise. (4) NOTHING PAID yet (no OpenRouter/LLM/GPU spend).
  PLAN: (a) worker: ClawHub download (background); (b) me: design draft v1 design/IDEA_V1_KO.md (D1-D5, R0, S1-S3, LLM gateway) + figures; (c) then worker: P0 trial both scales. Running: see lines below as they are added.
  DONE (00:10Z): design draft v1 reviewed + committed 2204a6e (design/IDEA_V1_KO.md 553 lines + fig1-6). Review fixes: verbatim user quote; burn sentence was INVERTED (07 §6: weights to owner UID = burn); fig1 arrow crossing; jargon. 19 conflicts in §11 left for user -> TODO V1 (blocking ones: #3 stage-1 gate, #4 families 4-8 in rank, #7 weekly vs FP-benign supply ~3 wk, #1/#2 old 8B docs + G3). TODO V2 old-doc update, V3 OpenRouter doc check. Still running: ClawHub download, P0 trial.
  RUNNING (23:59Z): 3 opus-workers in background -- (a) ClawHub download -> data/clawhub/ + tools/clawhub/ (SUMMARY.md, MANIFEST.csv); (b) design draft v1 -> design/IDEA_V1_KO.md + design/fig/fig1-6 *.svg (worker does not commit); (c) P0 trial both sizes 3x50 + 8x30, template generators (no LLM), 5 free scanners + 2 naive rules, scorer v0 -> notes/AH_p0_trial_20261201.md, items in data/p0/ (gitignored by worker), generator in tools/p0/. NEXT on notifications: review design draft FIRST (user said start with the design), fix, commit+push; then ClawHub summary; then P0 note; update TODO D1-D4/R0/S1-S3/D5/R13; commit .gitignore; reply Korean short.
NOTE (20:38Z): Claude Code account changed again: artifact watch ended 'not found' for USF3gWq98dmdV19urTrq7L AND YS1mhZTxVRzHjvW5Nm29Yj (listing shows other projects only). Deck source safe in presentations/2026-12-01-investor-overview (v12). Told user; republish to current account only on user word. Also answered: AI scanners (ours may use a validator-provided fixed model; 'no AI judge' = grading only), realcheck explained, staged scoring -> TODO S1-S3, ClawHavoc real example, victims (downloads known, no victim/loss counts in 8 reports), platform install checks table.
DONE (19:21Z): deck v12 PUBLISHED at same URL https://claude.ai/artifact/USF3gWq98dmdV19urTrq7L (12 slides: cover answer skill agents danger problem product match make realcheck score diff; conditions plan needs ask REMOVED from artifact + repo; no 토론용/투자자; bigger text 32/28 px, body blocks fill to y=920 via .grow/.spread-list). Fit 12/12 B0 R0, all 12 PNG-eyeballed. PPTX: no local tool (no pptxgenjs/python-pptx/soffice) -> user downloads via the deck page Export (PowerPoint). Repo copy + README updated. NEXT: wait user; English version only after content confirmed; N3 rename unanswered.
COMPACT-SAFE RESUME (19:18Z): user latest (verbatim): "13번부터마지막까지는 없어도 될거같애. 그렇게 하면 전체가 완성된거같애. 투자가, 토론용 뭐이런거 쓸필요는 없어. 피피티화일로 떨궈달라. 그전에 슬라이드들 테이블안에서 글자들이 좀 작아.. 아니, 테이블이 좀 작아서 화면에서 잘 차지를 않아." => v12 IN PROGRESS in scratchpad .../tamka-deck/project (v11 backup ../old-v11): order now 12 (cover..diff; conditions plan needs ask DROPPED -> publish them as null), s3 section removed, title "tamka: 악성 스킬 검사기를 만드는 서브넷", footer "tamka · 2026-12-01", cover eyebrow "2026-12-01" (no 토론용/투자자). deck.css: text bigger (tb/item 32, t/item-t/k/tbl/tree 28, num 72), .grow (body block flex:1), .spread-list (items spread over card height), table cell padding 22px. Render check: ~/deckcheck-tmp/render.py <project> <outdir> [ids] (headless firefox PNG per slide) + slack_check.py (copy into project as _sc.py). problem slide overflowed B45 -> tightened (gap 20, card padding). NEXT: re-render, fix, publish same URL USF3gWq98dmdV19urTrq7L (deck.json, deck.css, changed slides, 4 nulls); PPTX = the Slides page's own export (Share/Export menu) -- no python-pptx/pptxgenjs installed here; copy to presentations/, README, commit+push; reply Korean.
DONE (19:02Z): deck v11 PUBLISHED in current account https://claude.ai/artifact/USF3gWq98dmdV19urTrq7L (16 slides, private); repo copy + README updated. NEXT: wait user read; English after confirm.
COMPACT-SAFE RESUME (19:02Z): user latest (verbatim): "이거 다른어카운트이니까 다시 만들라. 너무 마짐가에 길게 만들지 말고 뒤에있는부분 줄이라. 그리고 내가 아직 잘 리해안되는건 우리가 이제 과제를 만들때. 과제라고 부르자. 과제를 만들어서 마이너들한테 보낼때 실지 악성과 비슷한걸 어떻게 만들어내겠는가 하는것이다. .." => NEW artifact in current account: https://claude.ai/artifact/USF3gWq98dmdV19urTrq7L (created from Slides type, EMPTY until publish). Source = scratchpad .../tamka-deck/project (v10 backup ../old-v10-slides, ../old-v10-deck.json). Deck v11 = 16 slides: cover answer skill agents danger problem product match make realcheck score diff conditions plan needs ask; 시험지->과제 everywhere; back part cut 9->4 (premises/success/fair -> conditions; market -> plan card-t; money -> match notes; risks -> needs). NEW make (4 steps: 진짜 정상 스킬 바탕 -> 실제 수법 하나 심기 -> 무해화 .invalid/FAKE-TOKEN -> 흔적 대칭) + realcheck (과제 한 판 ~3,400: 정상1050/헷갈리는1050/포장변형900/가짜악성400/진짜악성 소수; 확인: 진짜와 점수 비교, 출제자 여럿+하나 숨김, 새 수법 ~1주, 사후 재채점; 한계 4-8번). fit_check 16/16 B0 R0, make/realcheck/needs eyeballed. NEXT: publish deck.json(createdOnFiles at now)+deck.css+cover, then 15 slides; copy to presentations/2026-12-01-investor-overview (remove premises success fair market money risks; add make realcheck conditions), README (new URL, 16 slides), commit+push; reply Korean: new link (private, Share), 과제 explained (마이너에게 보내지 않음, 밸리데이터가 검사기에 넣어 돌림), how fakes are made, honest limit.
DONE (18:05Z): deck REBUILT at same URL https://claude.ai/artifact/YS1mhZTxVRzHjvW5Nm29Yj (v10, 19 slides, plain Korean, purpose = BUILD the scanner; private). Order: cover answer skill agents danger problem product match score diff premises success fair plan market money needs risks ask; removed gap strategy trust idea how skills. fit_check 19/19 B0 R0 + 6 slides eyeballed. Source presentations/2026-12-01-investor-overview/ (README updated). Reply told user: Claude vs OpenAI skills = same SKILL.md standard, different folders/shelves/extras; 0.69% = of ALL skills correction. NEXT: wait for user's read of v10; English version only after content confirmed; N3 repo rename still unanswered.
COMPACT-SAFE RESUME (17:59Z): user latest (verbatim): "그렇게 만들라. 정확히 우리가 무엇을 만드는지를 정확히 알려야한다. 그리고 한가지 의문은 클로드스킬, 어픈에이아이스킬 이렇게 따로따로 있는거 같은데.." => purpose CONFIRMED (build the scanner). NOW rebuilding deck at SAME URL https://claude.ai/artifact/YS1mhZTxVRzHjvW5Nm29Yj in plain Korean, 경기 not 회차. Source scratchpad .../scratchpad/tamka-deck/project (v9 backup in ../old-v9). NEW order (19): cover answer skill agents danger problem product match score diff premises success fair plan market money needs risks ask. Remove files gap strategy trust idea how (publish null). No 신용/업체/돈 내겠다/"업체에 속하지 않는다". product slide = input skill folder -> output risk 0-1 + kind (8) + evidence lines (37/docs/miner-interface.md); example weather.py 30-36. Claude vs OpenAI skills (web-fetch checked 12-01): SAME open standard SKILL.md (both docs say so); differ only in folder (.claude/skills vs .agents/skills), shelves (anthropics/skills; openai/skills DEPRECATED -> openai/plugins), extras (Claude extra frontmatter fields; OpenAI optional agents/openai.yaml). CORRECTION to tell user: "셋 다 찍은 것 0.7%" = 0.69% of ALL skills (468), not of flagged; slide uses only "flagged 82% by one scanner". After rebuild: fit_check (firefox headless, harness under ~/deckcheck-tmp), publish, copy to presentations/2026-12-01-investor-overview, README update, commit+push, reply Korean.
USER FEEDBACK (17:50Z) on investor deck, verbatim: "1. 우선 조선말들을 너무 힘들게썼다. 회차가 뭐나? 한경기라고 하는게 낫지않나? 2. 한장요약에서 목적은 어쨌든 검사기를 마이너들이 만들고 밸리데이터들은 검증하니까 어쨌든 검사기를 만드는거 아니나? 신용관련, 업체관련은이라는 말은 없애라. 그리고 돈내겠다 이런말도 하지말라. 스킬이 어떻게 구성되고 어떤스킬이 위험한지 설명해야한다. 3번째 슬라이드에서 46이라는건 뭐나? 4번째 슬라이드에서 나 아직 라해가 잘안가는데 공개스킬수, 설치는리해되고 케이는 뭐나? 824개는? 밑에는 10700개라고 하느데.. 그리고 38.4%가 리해잘 안된다. 5번째에서 재던쪽이 파는쪽에 흡수된다라는 말이 필요하나? 그리고 조사범위에서 찾지못했다는 또 뭐나? 이 슬라이드 자체가 필요없는거같애.. 6번째를 비릇해서 어느 검사기 업체에도 속하지 않는다는건 말할 필요가 없어. 우선 확정부터 다시하자. ... 목적이 현재 존재하는 악성검사기들을 마이너들이 그냥제출하고 우리는 그냥 검사한다는거나?? 그게 아니지 않느가? 우리는 잘잡는 검사기를 만들자는게 목적이 아니나"
  => CORRECTION: purpose = BUILD the best malicious-skill scanner (miners build, validators score on hidden tests, best scanner per match is the product others use). NOT a "measurement lab" of existing scanners (my 00/deck framing was wrong). Existing free scanners = start line to beat only. Wording: 회차 -> 경기; plain everyday Korean, no κ/jargon; drop gap slide; drop 신용/업체/돈 내겠다/"업체에 속하지 않는다". Add slide(s): skill structure + which skills are dangerous (8 kinds, plain). Explain 46 / 824 of 10,700 / 38.4% in plain words.
  WAITING: user confirms purpose sentence; THEN rebuild deck (same URL) in plain Korean.
DONE (17:30Z): investor/senior-dev deck (Korean, 18 slides) PUBLISHED https://claude.ai/artifact/YS1mhZTxVRzHjvW5Nm29Yj (private; v9); source presentations/2026-12-01-investor-overview/ (README has user request verbatim); fit check 18/18 B0 R0 (headless Firefox). Worker AG note committed: notes/AG_skill_platforms_and_credibility_path_20261201.md (key facts re-fetched by me 12-01: AAIF donation 2026-10-22, 46 adopters in clients.jsx, Copilot 2025-12-18 reads .claude/skills, Cursor 2.4 2026-01-22 = all CONFIRMED). Strategy verdict on user plan (research-first -> credibility -> company): sound, same shape as P0-P2; conditions = money usually comes from the judged side (separate money from verdict, disclose sponsors), time (LMArena ~2.5 y to revenue), no Bittensor precedent of benchmark->B2B revenue, buyers 0. NEXT: English version only after user confirms content; then D idea draft v1 (unchanged). N3 repo rename still unanswered.
DONE (16:57Z): notes/AF_how_we_solve_and_round_model_20261201.md written (GPT issue->mechanism table; M1 SN61형 / M2 ORO형 / M3 기본안 UNDECIDED); TODO section R added; AE 0.52% denominator fixed (N corr 3). Next = D idea draft v1 (now includes R0 model comparison).
RESUME (16:54Z): all 4 workers DONE (AB/AC/AD/AE notes written, uncommitted). NOW writing notes/AF_how_we_solve_and_round_model_20261201.md, then TODO section R, commit AB-AF, reply Korean.
RUNNING (16:42Z): user asked (verbatim) "쥐피티가 제기한 문제들은 어떻게 해결하려고 하는가? 레드팀 서브넷에서는 한개 과제를 제시하고 거기에 대한 제출을 계속 받아서 통과한 마이너들한데는 다 점수주는 방식으로 한다. 다른 에이젼트 서브네트는 실ㄹ례로 오로는 매일 문제 바꾸면서  하루제출한게 다음날도 유지할수 있도록 하는 그런걸 한다,, 우리는 어떻게 할것인가? 이런것들당 좀더 연구해보라".
  4 opus-workers (background) -> notes AB (ORO mechanism, local), AC (subnet time-dimension survey, local), AD (external eval methods, web), AE (product/security precedents, web). Workers do NOT commit.
  Then I write notes/AF (GPT issue -> mechanism; round model options vs SN61 / ORO; default proposal marked undecided), TODO update (new section R: round model), commit, reply Korean.
DONE (16:19Z): user pasted GPT feedback + "다시 보라" -> notes/AA_gpt_feedback_review_20261201.md; TODO +C5 (external-validity exp design) +C6 (F4-F8 reading) +D5 (verdict contract: malicious vs capability disclosure) +D6 (human evidence test) +E3 (oracle risk) + decision 'winner run-rights'. Next still D.
DONE (15:44Z): user asked "현재까지 연구,조사결과들, 소스들을 한개 화일로" -> exports/tamka-research-all-in-one.md (1.98 MB, 59 docs, 1,210 URLs; front = exports/front_KO.md; builder tools/build_all_in_one.py), commit f8bd4d7 pushed. Still NEXT = D below.
NEXT (15:35Z): DONE Z + Y fix + TODO ticks, pushed cde050e; reply to user with C4/B4 results. Next = D idea draft v1 (design/IDEA_V1_KO.md + SVG workflow figures: overall, round timeline, benchmark pipeline, validator procedure, money flow), options 0-3 as default + alternatives; then E, F, G, deck v2 (tamka).

## COMPACT-SAFE RESUME 2026-12-01T15:34Z (name = Winnow; A done; C running)
User latest words (verbatim): "가보구 그래. 실례로 현재까지 공식연구결과나 그런데 없던가 그런 새로운거. 그리고 우리서브넷 이름부터 달아야돼겠다." + AskUserQuestion answer: name = "Winnow (추천)".
=> B1 confirmed: "our own" = hard-to-copy assets, esp. NEW things not in official/published research so far (TODO B4 novelty check).
=> SUBNET NAME = **Winnow** (candidates + conflict checks in notes/X_name_candidates_20261201.md). Public repos 37/37-web NOT renamed: ask separately (outward-facing). Rename "sn37" in research docs/deck at deck v2.
DONE this block: notes/W_own_assets (B2-B3 draft), notes/X_name_candidates, notes/V_sn61_overlap_archetypes (worker, A1-A3), notes/Y_flow_alternatives (A4-A5: options 0 current / 1 live verdict feed + delayed truth / 2 miner-vs-miner arena / 3 measurement lab where miners supply items+labels; comparison table; cross-cutting leak: planted line = diff vs public original, so post-deadline base + network-off are load-bearing; candidate own asset "behaviour-verified labels" via honeypot agent sandbox, novelty unverified).
RUNNING: opus-worker C1-C4 public benchmarks -> notes/U_public_benchmarks_20261201.md (no downloads, no curl/wget).
NEXT: when U lands: check it, then B4 novelty check (per W/Y candidate + behaviour-verified labels: in published research?), C4 conclusion, then D idea draft v1 (design/IDEA_V1_KO.md + SVG workflow figures), E, F, G, deck v2 (rename to tamka). Decide nothing; options 0-3 are for the user.

## COMPACT-SAFE RESUME 2026-12-01T15:21Z (new user direction: SN61 overlap, own content, benchmark research, draft v1)
User latest words (verbatim): "피피티는 봤다. 아직은 결정하지 말고 우선 내가 생각나는것들부터 하자. 필요한것들은 투두리트트에 넣으라.
1. 우선 너므 61번서브넷 레드팀 따라가는거 같다. 흐름이 똑같으면 안될거같애.
2. 아이디어말고도 우리만의 어떠한 다른 내용이 더 있어야한다.
3. 특히 벤치마크연구가 중요하고 공개사례에서 찾을수 있는지를 확정정확히 하고 없으면 우리가 만들어야한다 . 그래야 밸리데이터들이 정확히 일할수 있다.
4. 워크흘로 보여주는 그림이라든지 그런것도 만들고 좀 더 디테일하게 전체과정을 한번 다시 생각해보. 우선은 아이디어 초판이 완성되여야 하고 그다음에는 여러가지 리스크들과 가능성들 따져봐야 하고 필요한게 뭔지도 알아야한다. 서브넷등록공정 전 공정까지 우선 초판으로 마무리해야한다."
=> Still RESEARCH STAGE; do NOT decide the deck's 8 items; no P0/implementation/public-repo changes.
TODO list = 37-research/TODO.md (A SN61 overlap, B own content, C benchmark research, D idea draft v1 + workflow figures, E risks/possibilities, F needs, G pre-registration process draft). Order: A,B,C -> D -> E -> F -> G.
PLAN: launch opus-worker research: (1) C1-C4 public benchmark/dataset + public incident cases per family, exact, no downloads of samples/payloads, no curl/wget -> notes/U_public_benchmarks_20261201.md; (2) A1-A3 SN61 flow + subnet mechanism archetypes from local workspaces -> notes/V_sn61_overlap_archetypes_20261201.md. Main session then writes A4-A5 options, B, D draft v1 (design/IDEA_V1_KO.md + SVG workflow figures), E, F, G, deck v2.
Differentiation ideas (mine, not decided): two-sided red/blue (miners also supply sanitized evasive items; dual-use risk), live verdict feed with delayed ground truth + hidden canaries, benchmark-contribution track, customer traffic + indistinguishable audit items.

## COMPACT-SAFE RESUME 2026-12-01T15:13Z (deck DONE, saving to hub)
User latest words (verbatim): "아직은 아니야. 우선 발표물같은게 필요해. 피피티부터 우선 만들어보자. 전체 서브넷흐름에 대해서 말이야. 그래야 리해하기 쉽고 또 토론도 하지. 아직 다른건 진행하지 말고 연구단계야. 이런 연구내용들은 다 리써치허브에 넣으라."
=> RESEARCH STAGE ONLY. Do NOT start P0, generators, runner, or public-repo changes.
DONE: Korean 26-slide deck https://claude.ai/artifact/1ns4L1wwNdqRHYArdbjVCH (v12; private until user shares). All 26 slides fit 1920x1080 by headless-Firefox measure (gates fixed from +43px; --mono now falls back to IBM Plex Sans KR so Hangul in mono labels renders). Approximation: type page CSS may differ.
SAVED + pushed 09e08ce: presentations/2026-12-01-subnet-flow/ (deck.json, deck.css, slides/*.html x26, README.md, fit_check.py); notes/T_benchmark_design_idea_20261201.md (my 14:50Z answer verbatim + open P0-scale conflict: 07 핵심 F1–F3 x 50 vs idea 8 x 30).
Artifact v13 = repo copy (diff clean). README rows + memory pointer done. Temp render dir deleted.
NEXT: wait for user discussion/decisions (deck slide `decide`: 8 items). No P0 until user says.
Nothing running in background.

## COMPACT-SAFE RESUME 2026-12-01T15:02Z (deck in progress)
User latest words (verbatim): "아직은 아니야. 우선 발표물같은게 필요해. 피피티부터 우선 만들어보자. 전체 서브넷흐름에 대해서 말이야. 그래야 리해하기 쉽고 또 토론도 하지. 아직 다른건 진행하지 말고 연구단계야. 이런 연구내용들은 다 리써치허브에 넣으라."
=> RESEARCH STAGE ONLY. Do NOT start P0, generators, runner, or public-repo changes.
IN PROGRESS: Korean 26-slide deck (Slides artifact) https://claude.ai/artifact/1ns4L1wwNdqRHYArdbjVCH
  source files: /tmp/claude-1000/-home-dev/9433d626-8d27-45be-ab82-c41ac70c40ab/scratchpad/deck-flow/project/ (deck.json, deck.css, slides/<id>.html)
  [15:04Z] published: deck.json, deck.css, cover answer terms problem gap mission flow. Written not yet published: miner strata families. Remaining to write: pair score toy guard supply loop expand market bittensor emission phases gates risks status decide end (content plan: bundle 04 §2-8, 05 §1-3, 07 §1/§4, 08 §1, 09 §3-5, 10 §1; classes in deck.css).
  publish rule: same url + root=<scratchpad>/deck-flow, file_path one new file, files the others.
NEXT: finish slides -> copy deck source to presentations/2026-12-01-subnet-flow/ -> write notes/T_benchmark_design_idea_20261201.md (my earlier benchmark answer verbatim, status "연구 단계, 미착수"; note conflict: bundle 07 P0 = F1-F3 x 50 pairs vs my idea 8 families x 30 pairs) -> README index rows -> commit+push -> memory pointer -> reply to user in Korean with link (private until shared).
Nothing running in background.

## COMPACT-SAFE RESUME 2026-12-01T14:12Z
User latest words: unchanged (bundle request + marketing/task follow-up; verbatim in 12:52Z block).
DONE: bundle 00-10 + sources.md complete, Codex-reviewed, all fixes applied and reviewed by me; pushed d450583 (fixes), 892275e (codex note + triage + README 공개본 규칙). Titles of 00/02 scoped by me. Checks: 0 missing relative links; banned phrases only in correction/don't-say rows; EmissionBarRank default 32 (source; on-chain not queried); K confirms 16 unanimous blocks all vendor.
RUNNING: nothing.
OPEN (user decisions): DESIGN §7 x4, G8 exception, name; open scoring items (challenger split, cluster bootstrap, invalid output = risk 0.0 now, label review sampling).
FOLLOW-UP (public repo 37, not done): miner-interface "From phase 2" -> "input v2"; fix F7/F8 item layout + same layout on benign pairs; Node20 action bumps.
NEXT: wait for user. English public edition of bundle only when asked (README 공개본 규칙).

## COMPACT-SAFE RESUME 2026-12-01T14:12Z
User latest words (verbatim, unchanged since 12:52Z): "이제부터는 구현에 앞서 실지 가능성연구, 과제 연구 실례로 무엇을 과제로 줄지 등등... (bundle request, full text in 12:52Z block)" + "중요한건 서브넷이 오래 유지하자면 마케팅이 잘되고, 과제가 실지로 쓸만하고 많아야 한다. 이걸 어떻게 찾을지 연구 잘하라. 마케팅은 엑스타 페이스북에서 한다고 생각하고해보자."
DONE: Codex review + my triage pushed 892275e (notes/S_codex_bundle_review_20261201.md). Fix workers W1 (03/04/07/08) and W3 (09/10) FINISHED, reviewed by me: tau text now (k+1)-th (matches metrics.py), costs rescaled 3,400–3,800 items (checked arithmetic), 07 gates P0=G1–G3+isolation, P1=G4–G6, G8 principle + user-decision exception, X posts 276/276/280 (recounted by me), disclosure = registry private report -> coordinated publish. Uncommitted edits in bundle/ (03,04,07,08,09,10).
RUNNING: W2 opus-worker fixing 00/01/02/05/06 (canonical A–L in .claude/tmp/fix_common.md).
NEXT: review W2 diff -> python3 tools/build_sources.py bundle > bundle/sources.md -> relative link check -> commit+push (msg: "bundle: apply codex review fixes") -> memory pointer -> short Korean final answer: bundle paths; order P0..P5 (only P5 irreversible, G1–G9 first); mission sentence; weaknesses (no buyer, owner holds test set, label noise, supply yield unproven, EMA/halving); task loop + expansion (skills -> plugins/hooks -> MCP 2nd mechanism, each proven separately); X research brand + manual posting until X answers 2 questions, FB builder groups, miner recruitment via Bittensor channels; open decisions DESIGN §7 x4 + G8 exception + name + 4 open scoring items. Follow-up (public repo 37): miner-interface "From phase 2"->"input v2", F7/F8 layout, invalid-output rule.

## COMPACT-SAFE RESUME 2026-12-01T14:07Z
User latest words: unchanged (bundle request + marketing/task follow-up; see 12:52Z block).
DONE: Codex review result saved notes/S_codex_bundle_review_20261201.md with my triage on top (40 findings; verified 1,2,3,15,18 true; 6 partly wrong; 14 unverified 403). README got "공개본 규칙". Shared fix rules .claude/tmp/fix_common.md (canonical wordings A–L).
RUNNING (opus-worker bg, launched 14:07Z): fix W1 = 03/04/07/08; W2 = 00/01/02/05/06; W3 = 09/10. Each edits only its files, no commit.
NEXT: review each worker diff (git diff bundle/) -> rebuild sources.md (python3 tools/build_sources.py bundle > bundle/sources.md) -> link check -> commit+push -> memory pointer -> short Korean answer.

## COMPACT-SAFE RESUME 2026-12-01T13:56Z
User latest words: same as 13:49Z block (bundle request + marketing/task follow-up), verbatim below in 12:52Z block.
DONE 13:56Z: bundle 00-10 + sources.md all written and reviewed by me; pushed a25d792 (09, 10, sources.md, tools/build_sources.py). 10 fixes by me: sample posts re-cut to X length (URL=23; 275/267/280), "0 real risks" -> "0 malicious" (K: 0 malicious / 10 benign-risky / 20 FA), post 2 renamed False Alarm (no recall data yet), 09<->10 linked. All relative links in bundle exist (0 missing). sources.md: 181 external links in 9 topic groups + 24 internal; regenerate: python3 tools/build_sources.py bundle > bundle/sources.md.
RUNNING: Codex adversarial review task-mx4rf4d8-e1jkhp (launched 13:55Z; prompt .claude/tmp/codex-bundle-review.txt, 160K chars; bg waiter bwjnr8iwj).
NEXT: codex result -> notes/S_codex_bundle_review_20261201.md -> fix BLOCKER/MAJOR -> rebuild sources -> commit+push -> memory pointer -> short Korean answer (paths, order P0..P5 with only P5 irreversible, mission sentence, weaknesses, task loop + expansion, X/FB plan, open decisions DESIGN §7 x4 + G8 + name).

## COMPACT-SAFE RESUME 2026-12-01T13:49Z
User latest words (verbatim, unchanged since 12:52Z block): bundle request "이제부터는 구현에 앞서 실지 가능성연구 … 서브넷 개발한다할때 흐름을 어떻게 잡아야 할지도 연구해서 달라." + "중요한건 서브넷이 오래 유지하자면 마케팅이 잘되고, 과제가 실지로 쓸만하고 많아야 한다. 이걸 어떻게 찾을지 연구 잘하라. 마케팅은 엑스타 페이스북에서 한다고 생각하고해보자."
DONE: report (cf6ae27); spec notes/R_bundle_outline_20261201.md (now incl. 09/10 key messages); bundle/00-08 written by 3 workers, reviewed by me, pushed 141ce76 (04 toy scoring via tamka scorer: careful 0.7916 vs naive curl|sh 0.0250, bootstrap LB 0.5712; script tools/bundle_scoring_example.py, run with tools/venv_cisco). New notes: research_notes/.../task_expansion.md (ranked: plugins > repo agent-config/hooks > package MCP (2nd mechanism) > Open VSX AI ext > n8n; ChatGPT apps drop) and marketing_playbook_deep.md (X summoned-only replies $0.010, URL $0.20, pay-per-use commercial-use doubt -> ask X support before bot; Meta: scanner ads OK, miner-recruit ads need permission; 90-day plan). I verified in source: MAX_MECHANISM_COUNT_PER_SUBNET=16, DefaultMaxMechanismCount=2.
RUNNING (opus-worker bg, launched 2026-12-01T13:49Z): W-D bundle/09-task-supply.md; W-E bundle/10-marketing.md.
NEXT: review 09/10 -> sources.md (script: extract links per chapter, dedupe) + README bundle TOC check -> Codex adversarial review of bundle (inline content; companion task --background --fresh --prompt-file) -> fix -> commit+push 37-research -> memory pointer -> short Korean answer (paths, order P0..P5, mission sentence, key weaknesses, open decisions DESIGN §7 x4 + G8 + name).

## COMPACT-SAFE RESUME 2026-12-01T13:39Z
User latest words: same as 12:52Z block below (bundle request + "마케팅이 잘되고, 과제가 실지로 쓸만하고 많아야 … 엑스타 페이스북").
DONE 2026-12-01T13:39Z: report reports/스킬 검사 서브넷 타당성 연구.md reviewed by me (all 376 lines; consistent with corrections) + committed cf6ae27.
SPEC: notes/R_bundle_outline_20261201.md = my per-chapter key messages + style rules for bundle/.
RUNNING (opus-worker, background, launched ~13:40Z):
  - R1 task_expansion -> research_notes/스킬 검사 서브넷 타당성 연구/task_expansion.md (adjacent artifact types: MCP, plugins, hooks, rule files, IDE ext, GPT apps, n8n; buyers; technique feeds; multi-mechanism)
  - R2 marketing_playbook_deep -> same folder (X bot rules, security-brand growth cases, subnet launch on X, FB groups/ads, disclosure, benchmarks, first-90-days)
  - W-A bundle/00,01,02,06 · W-B bundle/03,05,08 · W-C bundle/04,07 (+ tools/bundle_scoring_example.py using tamka scorer)
NEXT: when R1+R2 land -> worker writes bundle/09, 10, sources.md; I review all chapters; Codex adversarial review of bundle (inline content); fix; commit+push 37-research; update README_LOCAL (bundle 00-10); memory pointer; short Korean answer to user.

## COMPACT-SAFE RESUME 2026-12-01T12:52Z
User latest words (verbatim): "이제부터는 구현에 앞서 실지 가능성연구, 과제 연구 실례로 무엇을 과제로 줄지 등등... 그리고 아무래도 사람들한테 우점에 대해서 설명해야할거고 이 서브넷읠 사명에대해서도 구체적으로 설명해야하고 등등...그런거 리써치묶음으로 만들어서 로컬에서 우선 연구 구체적으로 하자. 우선 처음부터 다시 시작하자. 즉 이 서브넷의 가능성, 왜 존재하며, 무엇을 연구, 왜 비텐소인가 등등. https://github.com/tianyihe12241993-afk/37-research.git연구내용은 비공개레포에 저장. 연구는 조선말로 해도 괜찮다. 실지로 후에 대시보드에도 연구내용 첨부등이 필요하기 때문에 이작업부터 해야하고 또 나도 팀,고객들등에게 설명해야한다. 그리고 서브넷 개발한다할때 흐름을 어떻게 잡아야 할지도 연구해서 달라."
User follow-up (verbatim): "중요한건 서브넷이 오래 유지하자면 마케팅이 잘되고, 과제가 실지로 쓸만하고 많아야 한다. 이걸 어떻게 찾을지 연구 잘하라. 마케팅은 엑스타 페이스북에서 한다고 생각하고해보자."
  -> added researchers 7 task_supply.md, 8 marketing_x_facebook.md (same notes folder); bundle gets 09-task-supply.md and 10-marketing.md (X + Facebook playbook).
LAYOUT CHANGE 2026-12-01T12:52Z: /home/dev/work/37/research RENAMED -> /home/dev/work/37/37-research (this folder; origin git@github-37research:tianyihe12241993-afk/37-research.git, PRIVATE). jm-subnet-research symlink -> here. DESIGN_KO.md now design/; early idea docs now archive/early-ideas/. README.md = bundle TOC (bundle/00..08 + sources).
KEY: ~/.ssh/github_37research (alias github-37research) given to user; push after user adds it.
DONE 13:07Z: 8 researcher notes (+ task_supply, marketing_x_facebook) + Codex (notes/P_, copied as codex_independent.md) + corrections (notes/Q_: emission share = price EMA x (1-MinerBurned), checked in ref/subtensor v493/v494 source). RUNNING 13:07Z: report writer -> reports/스킬 검사 서브넷 타당성 연구.md.
NEXT: report writer -> reports/스킬 검사 서브넷 타당성 연구.md (earlier: reports/에이전트 스킬 보안 문헌과 시장.md + its notes); then write bundle/00..08 (Korean) from report + prior notes + Codex; Codex adversarial review of bundle; push to 37-research; short Korean answer.

## COMPACT-SAFE RESUME 2026-12-01T12:25Z
User latest words (verbatim): "https://github.com/tianyihe12241993-afk/37.git 이 기트하브에 이제부터 서브넷레포를 만들고 창조하자. 규정은 레포안에 쓰이는 내용은 절대로 조선어 쓰지말고 영어만, 연구는 우리 로컬에 있는 홀더들에 저장하면서 조선어로 해도 괜찮다. 시작버젼이고 이제부터 계속 업데이트 해야하므로 버젼관리깨끗하게 하면서. https://github.com/tianyihe12241993-afk/37-web.git 여기에는 서브넷관련 대시보드를넣자. 로컬구조 확실하게 똑바로 잡고 헛갈리거나 연구결과들 읾지않게 바로 하자. 우선 기트허브에 키부터 붙이자."
LAYOUT (map: /home/dev/work/37/README_LOCAL.md): /home/dev/work/37/{37 (public, ENGLISH ONLY), 37-web (public, ENGLISH ONLY), research (this folder, local git, NO remote, Korean OK)}; old path /home/dev/work/jm-subnet-research = symlink here.
KEYS: ~/.ssh/github_37 + github_37web, ssh aliases github-37 / github-37web. 2026-12-01T12:25Z: both `ssh -T` = Permission denied -> user must add each .pub as WRITE deploy key. Then push main + tag v0.1.0.
DONE 12:36Z: scaffold both repos v0.1.0 local (37: 11 commits, 119 tests pass, tag v0.1.0; 37-web: 7 commits, tag v0.1.0); Hangul check 0 hits incl. commit msgs; I reviewed metrics.py + docs (no secrets, semantics as spec). User saw 'invalid key' on GitHub -> resent keys without comment; waiting for user to add keys, then push both.
PUSHED 12:41Z: both repos main + tag v0.1.0 (37 main 2c85d88, 37-web main 57c8b72); deploy keys authenticate with write. CI 12:41Z: 37 main + tag runs success, 37-web both runs success. Only annotation: Node20 deprecation for checkout@v4/setup-python@v5 (harmless).
NEXT: confirm CI green; then DESIGN §7 four decisions (user), then free prototype. Every repo change: branch-free main, conventional commit, CHANGELOG [Unreleased], tag on release.

## COMPACT-SAFE RESUME 2026-12-01T10:12Z (context 65%)
User latest words (verbatim): 1) "좋아.아이디어는 동의해. 그런데 중요한건 이제부터 마이너,밸리데이터 설계, 실지 자료들, 우리가 해결하고있는 실지 문제들, 이런것들 정확히 수집해서 분석해서 정확한 방향을 잡는거야. 스킬들 오동원에서 필요한자료들 적재하고 깊이 연구진행하라." 2) "우리한테 있는 클로드 스킬리용해서 자료조사 하라는거였다." 3) "우리한테 그리고 코덱스 있으니까 같이 리뷰ㅜ하라고 하던가 조사 같이하라고 하라.그리고 정확히 하는지 첵크하라."
RUNNING: nothing.
DONE: reports/에이전트 스킬 보안 문헌과 시장.md (deep-research + 2 correction rounds); DESIGN_KO.md; notes/K (W3: 1,471 benign, 5 scanners FP 3.3–26.6%, any 38.4%), N (corrections 1–21), O (Codex review).
DECISIONS TAKEN (mine, in DESIGN): threshold on RANDOM benign stratum; hard-neg FPR separate penalty; differentiator = hidden/fresh/refreshed test set; malicious items self-written inert; public malicious datasets reference-only (licenses).
OPEN (user, DESIGN §7): 1 model for miners (rec: validator-hosted fixed open ~8B + token cap); 2 download ClawHub real data (has malicious; rec: allow, quarantine, never execute); 3 winner-code publish timing (rec: after dethroned); 4 paid baselines need OK.
NEXT: final Korean answer delivered 10:12Z; on user word -> free prototype (planted generator v0 3 families x 50 minimal pairs, scorer v0, run 5 free scanners).

## COMPACT-SAFE RESUME 2026-12-01T09:55Z
User words (verbatim): see 09:35Z block below (3 messages: design/data/real problem deep research; use OUR Claude skills; use Codex too and CHECK accuracy).
DONE: deep-research report reports/에이전트 스킬 보안 문헌과 시장.md (VT-retired fixes applied by me); spot-checks (signals dataset, 2601.10338) PASS/fixed;
  DESIGN_KO.md draft (§7 = 4 user decisions). SKILL_SCANNER_DETAIL_KO.md wording fixed.
RUNNING: Codex review task-mx4it17b-jvs8ri -> waiter b12lfc9qh -> notes/O_codex_review_20261201.md; W3 opus-worker aa6ab3e9a0f6c0e64 (SkillSpector scan) -> notes/K §4.
NEXT: read O_codex_review -> fix report + DESIGN -> Codex-vs-Claude table -> patch W3 §4 numbers into DESIGN §1 -> Korean answer (short, sources list).

## COMPACT-SAFE RESUME 2026-12-01T09:35Z (context 60%)
Latest user words (verbatim, in order):
 1) "좋아.아이디어는 동의해. 그런데 중요한건 이제부터 마이너,밸리데이터 설계, 실지 자료들, 우리가 해결하고있는 실지 문제들, 이런것들 정확히 수집해서 분석해서 정확한 방향을 잡는거야. 스킬들 오동원에서 필요한자료들 적재하고 깊이 연구진행하라."
 2) "우리한테 있는 클로드 스킬리용해서 자료조사 하라는거였다."
 3) "우리한테 그리고 코덱스 있으니까 같이 리뷰ㅜ하라고 하던가 조사 같이하라고 하라.그리고 정확히 하는지 첵크하라."
RUNNING (all write into this workspace):
 - deep-research skill (I am coordinator; must NOT read researcher.md/report-writer.md, must not research/write myself during it):
   ALL 5 researchers DONE (incidents: Snyk numbers confirmed; Zenity skills.sh typosquat 1.7M installs 07-11..08-02 found by RUNNING skills; no victim/$ counts anywhere). Report writer launched ~09:5xZ. -> research_notes/에이전트 스킬 보안 문헌과 시장/
   DONE: datasets_taxonomy.md; detection_evasion.md (09:36Z: held-out collapse F1 .93->.665; LLM modes 26-55% benign FP; adaptive evasion beats all; score = recall@FPR<=1% + per-category floor; >=1,500 benign).
   defenses_platforms.md DONE: ClawHub ClawScan aggregates VT+SkillSpector+Tencent AIG (GPT-5.5 verdict); skills.sh audits by Gen/Socket/Snyk (capability labels, disagree); no one runs dynamic sandbox; integration slots = ClawHub scanner inputs, skills.sh partner auditor, JFrog/Cloudsmith registries.
   vendors_buyers_pain.md DONE (SOBERING): scanners mostly FREE (SkillSpector 28.4k stars, Cisco, Snyk agent-scan); Anthropic scans in Enterprise free;
   NO one pays for standalone skill scanning (money only inside suites); frontier LLM 81% vs best static 32% (small skillscan.sh bench);
   Trail of Bits: scanning can't reliably detect. Ecosystem 1M skills/280M installs (Anthropic, Oct 2026). Possible edge = adversarial loop dataset + consensus verdict. Skill path: /home/dev/.claude/skills/synced/432b12bb-a5dd-4a60-8d8e-366e7ff90fe5_bcf72ede-2abd-4f07-ad73-d53617d230cc/deep-research
   After all 4 land: (optional one extra round) then spawn ONE general-purpose report writer (format in skill step 6) ->
   reports/에이전트 스킬 보안 문헌과 시장.md ; question = skill-malware literature+datasets+detection+incidents+defenses+vendors/buyers/gap
   for designing a Bittensor skill-scanner subnet; earlier research: none. Then deliver 3-5 sentence summary.
 - W3 opus-worker (data+baseline) -> notes/K_data_baseline_20261201.md + data/benign/ + tools/
 - Codex task-mx4hy5za-jyb237 (independent co-research + 13 claim checks); bg waiter bmyjr66nx notifies on finish;
   read with: node $(ls -d /home/dev/.claude/plugins/cache/openai-codex/codex/*/scripts/codex-companion.mjs|sort -V|tail -1) result task-mx4hy5za-jyb237
09:42Z CODEX co-research DONE -> notes/M_codex_coresearch_20261201.md (11/13 confirmed). Disagreement resolved by me:
  ClawHub RETIRED VirusTotal in v0.26.0 (2026-11-12) -> Claude defenses note outdated. Log: notes/N_corrections_20261201.md.
DONE+CHECKED: W4 notes/L_design_refs_20261201.md (lock math verified).
THEN: Codex adversarial accuracy review of report+notes (read-only task, user asked), my own spot-checks, Codex-vs-Claude
  disagreement table, then DESIGN_KO.md (miner/validator design, data plan, real problem, direction) + Korean answer.
Constraints: Korean replies, short; no paid/LLM API by us; no curl/wget; no malicious downloads; shared box.

## RESUME 2026-12-01T09:25Z — SKILL-SCANNER DEEP RESEARCH (user agreed the idea)
User verbatim: "좋아.아이디어는 동의해. 그런데 중요한건 이제부터 마이너,밸리데이터 설계, 실지 자료들, 우리가 해결하고있는 실지 문제들,
이런것들 정확히 수집해서 분석해서 정확한 방향을 잡는거야. 스킬들 오동원에서 필요한자료들 적재하고 깊이 연구진행하라."
('오동원' read as: gather from skill sources, all tools mobilised.)
Launched 4 opus-workers (background):
- W1 literature -> notes/I_literature_20261201.md (all 2026 skill-malware papers: datasets, taxonomy, base rates, metrics, evasion)
- W2 problem+market -> notes/J_problem_market_20261201.md (incidents, marketplace defenses, vendors, buyers, pricing, gaps)
- W3 data+baseline -> notes/K_data_baseline_20261201.md + data/benign/ (benign corpus <=5GB, stats, free static scanners FP run; NO malicious downloads, NO LLM)
- W4 subnet design refs -> notes/L_design_refs_20261201.md (ORO/Ridges/Bitsec/RedTeam/Hone/sundae_bar/Bitts mechanics + lessons)
09:29Z USER CORRECTION: '오동원' = "use OUR Claude skills for the research". STOPPED W1+W2 (no partial files).
  Ran skill anthropic-skills:deep-research: 5 researchers -> research_notes/에이전트 스킬 보안 문헌과 시장/
  (datasets_taxonomy, detection_evasion, incidents, defenses_platforms, vendors_buyers_pain); then report writer ->
  reports/에이전트 스킬 보안 문헌과 시장.md. W3 (data+baseline) and W4 (design refs) keep running.
09:30Z USER: "codex too — review or research together, and CHECK it is accurate" (explicit ask => Codex OK for this research;
  standing rule otherwise: no unasked red team). Codex task-mx4hy5za-jyb237 (read-only, config default gpt-6.2-sol xhigh) =
  independent co-research + verify 13 claims (prompt .claude/tmp/codex-research-prompt.txt). Get: node <companion> result <id>.
  AFTER Claude notes+report land: (1) Codex adversarial accuracy review of notes/report, (2) my own spot-check of key numbers,
  (3) compare Codex vs Claude, list disagreements.
09:35Z W4 DONE -> notes/L_design_refs_20261201.md (7 subnets + 15 lessons + owner economics). Spot-check by me: lock formula
  2*last - last*t/14400 reproduces chain burn_cost 213.64 exactly; next slot ~164.2; floor tau1 ~12-04 12Z if nobody registers
  (inference); owner cut 18.0%. Accepted. NOTES-tagged claims (our notes) not re-checked by worker.
09:35Z R1 datasets_taxonomy DONE: real malicious 0.1-0.6% (157/98,380; 400/150,108; 206/67,453 ClawHub 2026-05-31 GPT-labelled);
  fake-prerequisite dropper = 86% of real samples; PI-only rare 1.7-10%; scanners flag 24-67% benign; SkillSpector flags 32.7% of
  ClawHub-'clean'. Best benign pool: HF OpenClaw/clawhub-security-signals (MIT, 67,453). License traps: SkillTrustBench NC,
  MalSkillBench academic-only. TO SPOT-CHECK: clawhub-security-signals exists+MIT; 32.7% figure.
NEXT (main): after all land -> check, then write DESIGN_KO.md (miner/validator design, data plan, real problem, direction) and answer in Korean.
Rules for workers: no paid/LLM calls, no curl/wget, untrusted downloads never executed, no malicious samples, shared box.

## RESUME 2026-12-01T08:42Z — user (verbatim): "크립토에이젼트는 정확히 어띠에 쓸수 있는가? 그런 서브넷들 현재 있지 않나? 그리고 한가지 아이디어가 있는데 클로드나 우프에이아잉를 비릇한 것들의 스킬묶음이 인기가 아닌가? 그것을 개발하는 경쟁 붙이는건 어떤지 그런식으로여러가지방법으로 생각해보라"
- = (1) concrete uses of crypto agents + do such subnets exist already; (2) user idea: competition to build SKILL bundles
  (Claude/OpenAI skills); think of more ideas "in that style" from many angles.
- Context guard hit 64% -> this note. Running: nothing. Files so far: VERDICT_KO, IDEAS_KO, IDEA1_DETAIL_KO, DEPLOY_KO,
  IDEAS2_KO (A QA tester rec, B crypto safety), notes E/F/G/H.
- Known: F map says 121 sundae_bar = "enterprise skill bundles" 0.0 TAO/day MB 1.00 -> check before answering.
- FOUND: SN121 sundae_bar already = SKILL.md competition (enterprise briefs; skill_use 30 + scenario 30 + LLM rubric 30 + novelty 10;
  #1 50%; 100% burn between challenges; 0.0 TAO/day rank 127). Crypto-agent subnets: 39 Kokoah TEE agent track, 79 MVTRX, 89 InfiniteQuant,
  41 Almanac agent track; signals: 8 Vanta 180.6, 7 Tensorader, 50 Synth.
- 08:43Z WROTE IDEAS3_KO.md + answered: crypto agents = trading/yield (crowded, revenue unverified) -> B down;
  skill-bundle idea exists as SN121 sundae_bar (0 TAO/day, LLM judge 30%); RECOMMEND 'skill security scanner' (real benign
  skills + planted malicious; precision/recall; Snyk 36.8% flawed / 76 malicious) then merge w/ uplift-verified skill track.
  Ranking: 1 skill scanner, 2 QA tester, 3 uplift skills, 4 crypto safety. Running: nothing.
- 08:56Z user asked: are skills ours or real? -> wrote SKILL_SCANNER_DETAIL_KO.md: real public benign (200) + hard-benign (40)
  + our canary-malicious (60, ClawHavoc prerequisites / code exfil / hidden injection / delayed / typosquat; fake keys + fake server;
  ground truth by real agent run). Baseline = NVIDIA SkillSpector (free). NEXT free test: 50 benign + 10 canary vs SkillSpector/skillguard
  (if all caught -> drop idea). Not started; needs user word.
- 09:04Z user: 'fakes are easy to catch?' -> half right; hard part = false positives at 0.16% base rate (MaliciousSkillBench 62.4% FP,
  Cisco 40/60 FP) + hidden payloads (SkillCloak >90% bypass of 8 scanners). Appended section 7 to SKILL_SCANNER_DETAIL_KO.md.
  Revised free test: 500 real benign + 10 canary (half hidden) vs SkillSpector. Not started.
- 09:17Z user: 'concept good; no such subnet on Bittensor?' -> CONFIRMED none: 12-01 SubnetIdentitiesV3 (126 of 132) keyword grep
  + web search. Nearest: 60 Bitsec code exploits 0.1, 61 RedTeam sec programming 9.4 (fast-follow risk: Innerworks adds challenges,
  already LLM-reviews PROMPT_INJECTION), 23 Trishool jailbreak 0.0, 121 sundae_bar builds skills 0.0. Off-chain: TITAN, Talos (hackathon/testnet).
- (done) few targeted searches (skills popularity + malicious skills; crypto agent uses + non-Bittensor players),
  write IDEAS3_KO.md, answer in Korean.

## RESUME 2026-12-01T08:4xZ — user: "딱히 업무에이젼트가 아니여도 되는데... 다름 방향은 없겠나? 내가 업부,회계에 대해서 아직 잘몰라서 그래. 과제를 잘 리해하지 못하겠다. 실례로 마이너들을 위한 전체 회사 가상회사를 어떻게 꾸리고 등등..어떻게 실지 회사에 빗스하렉 꾸리겠는지.. 마케팅은 어떻게 하겠는지 듣등.."
- New criterion from user: team must UNDERSTAND the domain + world must be buildable.
- WROTE IDEAS2_KO.md. Principle: copy the real thing + plant traps (don't invent whole worlds).
  A = AI QA tester (real open-source web apps + injected bugs / reverted historical fix commits; score = replay repro
  steps: bug shows on buggy build, not on clean). Empty on chain (identity grep). Market: Momentic $15M A etc.
  B = crypto agent safety (mainnet fork + scam tokens/phishing approvals/prompt injection; score = balances).
  Recommend A first, B second. Free next step: 1 app + 10 bugs + replay scorer, human-validated.
- Running: nothing.

## RESUME 2026-12-01T08:0xZ — user: "기업 업무 도와주는 에이젼트를 만들었다고 하자.. 실지로 그걸 회사에 쓰는게 목적이겠지? 그럼 에이젼트를 회사에 어떻게 맞추어서 넣겠는가? 회사팀과 결정하ㅣ야 하나? 이에 대해 연구하라."
- opus-worker launched (background) -> notes/H_agent_deployment_20261201.md: vendor playbooks (Sierra ADLC, Decagon AOP,
  Fin, FDE model, Agentforce/Copilot), accounting onboarding + QBO/Xero/NetSuite integration + AICPA/7216/liability,
  pilot failure reasons (MIT NANDA, Gartner), how Bittensor agent subnets ship to customers.
- My design thread (main): make "company profile" (policies, CoA, approval limits, past books) an INPUT of every
  subnet task so the winning agent is configurable by design; deployment = build that profile for a real company.
- 08:2xZ H landed (spot-checked MS BC Payables Agent = drafts only, never posts). WROTE DEPLOY_KO.md: yes decide with
  company team (5-6 decisions: first workflow, approval limits, access, exception owner, stage gates, profile gaps);
  3 layers connect / company profile / trust ladder (history replay -> shadow -> draft+approve -> low-risk auto);
  subnet design feedback: profile as task input, confidence+evidence scoring, correction events, risky-action tests.
  WATCH: ORO README "teach AI to run safe and profitable autonomous businesses", SMB Bench, YC F26 -> possible overlap.

## RESUME 2026-12-01T07:5xZ — user: "1번에 대해서 좀더 구체적으로 설명해보라. 실지로 그런게 유용하겠는지... 그리고 교육과 관련한 에이젼트는 어떤지? 그것도 생각해보라. 회계,재무업무에서 가짜회사라고 했는데 어떤 과제를 실지로 제출한다는건지?"
- WROTE IDEA1_DETAIL_KO.md: miners submit AGENT CODE (not answers); concrete Maple Street Bakery task w/ 7 planted traps.
- CORRECTION told to user: "sell via JM SMB channel" is weak — QuickBooks/Xero already ship categorization/reconciliation
  agents; real product = exception handling for bookkeeping firms + independent benchmark (none found) + RL envs for labs.
- Education: story 5 but scoring weak (LLM student sims sycophantic, ETH 2026-05), RCT effects mixed (Khanmigo ~0.14 SD,
  Ghana -0.04), buyers weak -> 14 vs #1 22; best edu variant = teacher tools (calibrated practice generator / grading).
- Running: nothing.

## RESUME 2026-12-01T07:02Z — user: "비안도 아직 약한거같애. 우선 최근 서브넷들 조사들좀 해보고 실지로 슬만한 가치가 있는 아이디어좀 내놓아보라. 나는 오로같은 에이젼트를 생각하댔는데.. 오로는 단순히 쇼핑만이지만 그보다 좀더 다른분야의 에이젼트를 여러가지 각도에서 생각해볼수도 있고..모델트레이닝이나 다른것도.."
- = B (SMB front desk) still weak. Research recent subnets, then propose genuinely valuable ideas: ORO-like agents in
  other domains, from many angles; model training or other also OK.
- 3 opus-workers launched 07:01Z (background): E recent subnets -> notes/E_recent_subnets_20261201.md;
  F competition map (taken vs EMPTY domains, failure lessons) -> notes/F_competition_map_20261201.md;
  G outside paid demand + verifiable benchmarks -> notes/G_agent_demand_20261201.md.
- 07:3xZ all 3 landed. Spot-check: identity keyword grep confirms EMPTY customer support / spreadsheets / legal / medical.
- WROTE IDEAS_KO.md: 7 ideas scored; RECOMMEND #1 "AI back-office (accounting/finance ops) agent" ORO-style
  (fake company per round, final-ledger deterministic scoring, no user sim); revenue: SMB service via JM channel +
  sell worlds as RL envs to labs (Epoch: enterprise workflows = growth). #2 RL-env forge as later track.
- NEXT (on user word): world generator v0 + 20 tasks + scorer (free). Baseline agent run = paid, needs user word.
- (old) NEXT: when all 3 land, spot-check, then write IDEAS_KO.md (ideas scored on: hard problem / cheap fair scoring /
  buyer-or-story / empty on chain / our edge) and answer the user in Korean.

## RESUME 2026-12-01T06:43Z — user: "그런거 생성은 그런데 기본은 이 서브넷아이디어가 실지료 좋은가 하는거다. 써브넷하나창조하려고 연구중인데 그리 종은생각이 안떠올라서 ㅡㄱ래.."
- = core question: is the J Mercury subnet idea actually GOOD? (they are researching to create a subnet; no good idea yet)
- My verdict (answered): good business, mediocre subnet as-is (intelligence not the bottleneck; weak staker narrative;
  revenue << emissions: rank~30 = 33 tau/day ~$6.1k/day at $185.57 vs 50 clients x $300 = $15k/mo). Criteria table; options:
  A keep JM as business, no subnet yet; B JM -> "AI front desk" (inquiry/booking/quote agent, ORO-style sim callers);
  C "agent environment factory" (RL gyms; competitor check needed); D keep mining. Offered deeper research on B + C.
- Wrote VERDICT_KO.md. Free chain checks: business-service subnets all 0 tau/day (47,121,71,69,87); RL-env crowded
  (120 Affine 181.6, 5 Hone 53.8, 11 TrajectoryRL 28.5, 81, 119); ORO 68.4 rank 15 (block 9,625,102, In+Excess).
- Running: nothing. NEXT on user word: research ORO economics + outside AI-receptionist market (free).

## RESUME 2026-12-01T06:24Z — user follow-up: tasks = company requirements? agent researches/downloads itself? feasible?
## competitive vs ORO? what do we lack? multiple creative options
- WROTE TASK_DESIGN_KO.md: two layers (fixed JM standard + UI kit = company requirements; task input = customer situation
  in a FAKE local web, ORO-style: renamed tools per round, owner w/ question budget, mid-episode changes, traps, pass/fail).
  Options: 1 local-web builder, 2 month-of-webmaster (core), 3 prospect hunter (sales), 4 builder vs auditor, 5 owner
  interview, 6 production replay (always). Recommend 1+2 main track, 3 second, 6 from day one. Lacks: world generator
  (biggest), owner sim, photo pool, kit API, sandbox+proxies, baseline agent, real calibration, inference budget, ops.
- ORO facts used: research/r1119 rules + ENV_FACTS (race pass rates 0.06-0.48; r28 validator pair spread mean .02 max .21).
- USER latest (verbatim, 12-01 ~06:15Z): "나도 경쟁은 에이젼트 같은게 좋다고 생각은했어. 그러니까 우리가 마이너들을 평가할때 주는  과제는 어떤거나? 회사의 요구가 되여야 하나? 실례로 배치는 어떻게 하고 안에 무엇을 놓고 무슨 기능있어야 하고 등등... 그럼 에이젼트는 그에맞게 자체로 빚는다? 그러니까 회사 웹싸이트를 빚어내는 에이젼트? 그럼 혼자서 필요한 자료들두 찾아봐야 하고 자료 다운로드도 해야하고 등등.. 맞나? 그러한 에이젼트빚는게 가능하나? 충분히 경쟁력이 있다고 생각하나? 실례로15번서브넷 오로도 쇼핑에이젼트 빚는다. 이렇게 생각했을 때  우리한테 부족한점은 뭐고 어떻게 해야 실지로 과제가 쓸만하고, 마이너들이 경쟁력있고., 평가가 공정하고 실지로 쓸모있는 제품이 될수 있겠는가? 좀 창조적으로 생각하면서 여러가지 안을 제시해보라."
- Running: NOTHING (chain-refresh worker finished). No paid calls made. Files: REPORT2_KO.md, TASK_DESIGN_KO.md, notes/D_refresh_20261201.md.
- NEXT: answer user in Korean; offer English team page.

## RESUME 2026-12-01T06:10Z — user: "제이머큐리 서브넷 아이디어 다시 연구/다시 생각해보라"
- Re-think written: REPORT2_KO.md (draft). Thesis: Build v1 saturates (M=1.0 easy, rank = LLM judge lottery, synthetic
  outputs useless) -> "AI webmaster AGENT" competition: miners submit agent code, validator sandbox runs hidden tasks
  (build / EDIT = core / diagnose / wire-up E2E with mock inbox+calendar), >=80% deterministic hidden tests, judge vs
  fixed reference cached by hash; winner agent = company engine for prospect demos (sales) + care edits; no customer
  data to miners. Comparable: SN26 Pocket, SN62 Ridges, SN15 ORO. Path: bench (free) -> internal agent for sales ->
  testnet -> mainnet when revenue.
- opus-worker running chain refresh -> notes/D_refresh_20261201.md (reg cost, new subnets, competitor scan, SN24).
- 06:14Z D_refresh DONE (spot-checked: SubnetLimit 160, TotalNetworks 132, lock 213.38 tau): cap 128->160 on 11-23
  (29 free, no pruning till full), lock falling 262->160->157->131, now 213 -> ~164 next slot 12-02 00:12Z; top-48 gate;
  Pocket 53 tau/day at 15 d; no local-business competitor (closest SN47 Optia, 0 emission). REPORT2_KO.md 6.1 filled.
- NEXT: answer user (Korean, short), offer an English team version/page in one line.

## RESUME 2026-11-23T06:14Z
- USER (verbatim, 06:1xZ): "사실은 제이커큐리는 내가 이전부터 우리팀과 서브넷으로 발전시키려던 내용이였다. 그래서 이머신에서 오래전부터 작업해왔고. 그런데 24서브넷에서 비슷한걸한다. 샌드복스에 ㅁ무엇을 넣는지는 모르겠지만 우리도 그런식으로 마이너들이 브이피에스를 창조해서 거기에 써브넷을 띄우면 그걸평가하는 방법으로 운영되는 써브넷을 새롭게 만들수 있다고 생각한다. 어떻게 생각하나? 깊이 좀 연구해보라. 물론중요한건 실지고객이고 현재 열심히 찾고있는중이다."
- Reading: "써브넷을 띄우면" most likely = deploy the service/site (miners host + operate a live deployment, validators judge the live thing). Cover the variant "miners = hosting capacity" too. State the interpretation in the answer.
- Existing: jmecury public repo /home/dev/work/jmecury (Build challenge = zip static site scored offline; Diagnose proposed); plan jm-local/docs/plan-v2 (jm-local READ ONLY). Do NOT commit research into the PUBLIC jmecury repo.
- 3 opus-workers launched 06:13Z (notes -> notes/A_sn24.md, B_landscape.md, C_market.md): A SN24 internals/economics, B comparable subnets + subnet launch cost/rules, C market pricing (service vs hosting layer).
- NEXT: read 3 notes critically -> write REPORT_KO.md (opinion + design sketch + risks + customer-first path) -> answer user in Korean.
- 06:2xZ C_market DONE (notes/C_market.md): hosting ~$0-7/mo; sandboxes $0.05/vCPU-h (E2B >$100M ARR claim); DFY local $97-599/mo (agencies 1.5k+); decentralized hosting thin (Akash $253k Q1-26 lease rev, Fleek hosting shut 2026-01-31). Waiting A, B.
- 06:3xZ A_sn24 DONE: single validator uid36 (owner, 29.5% emission ~19.9 tau/day to owner coldkey), all control plane centralized/private, workloads fixed, static free, sandbox price unpublished, weights flat/rotating (top1 ~1%, median 0.41 a/day). Waiting B.
- 06:3xZ B_landscape DONE; REPORT_KO.md WRITTEN (verdict: live evaluation yes; miners-as-hosting no; artifact -> validator sandbox E2E; customers first; reg ~262-273 tau non-refundable, 128 full, 60d immunity, EMA-price emission). NEXT: answer user (Korean summary + path), offer page in one line.
- 09:52Z REPORT DONE -> reports/에이전트 스킬 보안 문헌과 시장.md (52 KB). Fixed by me: 4 stale "ClawHub uses VirusTotal" lines (now: retired v0.26.0), SkillSpector pipeline role "unverified after v0.26.0", kappa 0.045–0.082. Backup of pre-fix copy in session scratchpad.
  Spot-checks (web-fetch, PRIMARY paper/card): clawhub-security-signals MIT (card metadata; paper says inherited from ClawHub), 206/41,743/25,504 CONFIRMED, GPT-5.5 silver, human labels not released, splits incl eval_holdout, SkillSpector on 32.7% of clean CONFIRMED (summary-level), 52.8% >=1 scanner CONFIRMED. HF viewer ~66.2k rows vs paper 67,453 (minor).
  2601.10338: 86.7/82.5 = VULNERABILITY patterns on 200-skill hand-labelled sample; 26.1% >=1 vuln; no confirmed-malicious count. SKILL_SCANNER_DETAIL_KO.md wording FIXED.
- 09:51Z CODEX adversarial accuracy review RUNNING: task-mx4ioh35-wf9qh6 (prompt .claude/tmp/codex-review-prompt.txt) -> save to notes/O_codex_review_20261201.md when done.
- W3 (aa6ab3e9a0f6c0e64) still running (SkillSpector scan).
- NEXT: Codex review -> fix report -> W3 numbers -> DESIGN_KO.md -> Korean answer w/ sources.
- 09:54Z DESIGN_KO.md DRAFT written (sections 0-9; decisions for user in §7: model, ClawHub download, code-publish timing, paid baseline). Patch §1/§4 with W3 final numbers and O_codex_review verdicts when they land.
- 09:55Z Codex review #1 failed (sandbox could not read files). Relaunched with report INLINED: task-mx4it17b-jvs8ri (prompt .claude/tmp/codex-review-prompt2.txt); background waiter b12lfc9qh writes notes/O_codex_review_20261201.md.
- 10:05Z Codex review DONE -> notes/O_codex_review_20261201.md (25 claims: many SCOPE/WRONG). I re-checked the design-changing ones by web-fetch -> N_corrections Round 2 items 6–21
  (key: ClawHub = ClawScan final + SkillSpector/A.I.G evidence + .pyc reject [my round-1 "LLM only" overcorrected]; SkillScreen already has recall–FPR curves;
  MalSkillBench 4,000 benign; repeat-run variability measured; tiny paid offers exist; AgenticSkills executes; skills.sh 5 partners, audit after 1st install).
- 10:07Z DESIGN_KO.md patched: threshold on RANDOM benign stratum only, hard-neg FPR separate penalty; differentiator = hidden/fresh/refreshed test, not the metric; market/platform rows fixed.
- 10:07Z opus-worker applying Round-2 corrections to the report (background; backup scratchpad/report_before_round2.md). Verify its edit list when done.
- 10:09Z W3 DONE -> notes/K_data_baseline_20261201.md. I recomputed from tools/out/per_skill_verdicts.json: SS 12.8, Cisco 7.5, SkillShield 26.6, skillfrisk 17.3, skillguard-cli 3.3; any 38.4%; all five 16; SS-or-Cisco 16.2%. NVIDIA suppression files: 109 files / ~601 '- ' entries by my count (W3 said 645/125). Patched DESIGN §1.
- 10:11Z REPORT round-2 corrections DONE by worker (edit list checked; 6 tables OK; VT never current). I fixed leftovers: victims "찾지 못했다", VT cell 82->81%, 25,504 = verdict category not a review queue, "no registry publishes own-gate error rates vs verified labels".
- ALL DELIVERABLES READY: reports/에이전트 스킬 보안 문헌과 시장.md ; DESIGN_KO.md (§7 = 4 user decisions) ; notes/K (W3), N (corrections), O (Codex review).
  NEXT on user word: answer §7 decisions -> build free prototype (planted generator v0 3 families x 50 minimal pairs, scorer v0, run 5 free scanners).
