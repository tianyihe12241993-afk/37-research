# AG. 스킬을 쓰는 에이전트, 배포처, "신용 먼저 → 회사 연결" 선례 (2026-12-01)

> 작성 2026-12-01 17:22Z (date -u). 투자자·시니어 개발자 대화용 사실 정리.
> 등급: **[확인]** 내가 페이지를 직접 읽음 · **[검색]** 검색 요약만 봄 · **[추론]** 내 판단 ·
> **[로컬확인]/[로컬2차]** 우리 기존 노트가 확인/2차로 적은 것(이번에 다시 읽지 않음, 노트 경로를 적음).
> 악성 표본·IOC는 열지 않았다.

**한 줄 답.** (1) SKILL.md는 Anthropic이 만들고 2026-10-22에 리눅스재단 산하 AAIF로 넘긴 공개 형식이고, 주요 코딩 에이전트는 거의 다 읽는다. 같은 폴더가 여러 에이전트에서 그대로 돈다. 그래서 검사기 하나가 여러 에이전트를 덮을 수 있다. (2) "연구·벤치마크로 신용 → 회사"는 실제로 된 길이다(LMArena, Vals, Snyk, VirusTotal). 그러나 돈은 거의 언제나 "평가받는 쪽"에서 나오고, 그 이해충돌이 가장 큰 비판 지점이다.

## 1 스킬을 쓰는 에이전트

**스펙 관리 주체.** Anthropic이 2025-10-16 Skills를 내고, 2025-12-18 agentskills.io에 공개 표준으로 냈다 [확인]. 2026-10-22 표준·이름·로고·GitHub 조직·agentskills.io 도메인을 Agentic AI Foundation(AAIF, 리눅스재단 프로젝트)에 기증했다 [확인]. 지금은 Anthropic·Google·OpenAI 등 엔지니어가 개인 자격으로 관리하고, 리드 메인테이너는 David Soria Parra와 Mahesh Murag다 [확인]. Anthropic은 "70개 이상 플랫폼"이 통합했다고 말한다(자체 발표) [확인].

**agentskills.io 공식 채택 목록**(`docs/snippets/clients.jsx`)은 **46개**다 [확인]: Junie, ZeroClaw, Gemini CLI, Autohand, OpenCode, OpenHands, Mux, Cursor, Amp, Letta, Firebender, Goose, GitHub Copilot, VS Code, Claude Code, Claude, ChatGPT & Codex, Piebald, Factory, pi, Databricks Genie Code, Agentman, TRAE, Spring AI, Roo Code, Mistral Vibe, Command Code, Ona, VT Code, Qodo, Laravel Boost, Emdash, Snowflake Cortex Code, Kiro, Workshop, Google AI Edge Gallery, nanobot, fast-agent, bub, Tabnine, Vita, Superconductor, Deep Code, Pulumi Neo, Hermes Agent, OpenClaw. Windsurf는 이 목록에 없다 [확인]. "70+"(Anthropic)와 "46"(쇼케이스)은 세는 방식이 다르다 [추론].

| 에이전트 | 지원 | 언제부터 | 근거·등급 |
|---|---|---|---|
| Claude 앱 / Claude Code / API / Agent SDK | 예 | 2025-10-16 | claude.com/blog/skills [확인] |
| OpenAI Codex (CLI·IDE·앱) | 예. `.agents/skills`, 표준 명시 | 2025-11 말 실험 PR("experimental support for skills.md") | Willison 2025-12-12 [확인]; learn.chatgpt.com/docs/build-skills [확인] |
| ChatGPT | 예. 단독 스킬은 데스크톱 앱, 플러그인 묶음 스킬은 웹·모바일 | 2025-12 `/home/oai/skills` 관찰 | 같은 두 출처 [확인] |
| GitHub Copilot (코딩 에이전트·CLI·VS Code) | 예. `.claude/skills`도 자동으로 읽음 | 2025-12-18 (VS Code 안정판은 2026-01 초 예정) | GitHub changelog [확인] |
| Cursor (에디터·CLI) | 예. `.claude/skills`, `.codex/skills`도 읽음 | 2.4, 2026-01-22 | cursor.com/changelog/2-4 [확인]; 경로는 [검색] |
| Gemini CLI | 예. `.gemini/skills`, `.agents/skills` 별칭 | v0.23.0 프리뷰 2026-01-07, 기본 켜짐 v0.25.0 2026-01-20 | geminicli.com 변경기록 [확인] (검색 요약은 v0.24라 함, 페이지 값 채택) |
| OpenClaw | 예. "follows the AgentSkills spec" | 처음부터(2026-07 전 `metadata.clawdbot` → 지금 `metadata.openclaw`) | docs.openclaw.ai/tools/skills [확인] |
| OpenCode | 예. `.claude/skills`, `.agents/skills`도 읽음 | v1.0.190 내장(출처 하나) | opencode.ai/docs/skills [검색] |
| Amp | 예 | 2025-12-10 | ampcode.com/news/agent-skills [확인] |
| Goose (Block) | 예. "compatible with … agents that support Agent Skills" | 날짜 없음 | goose-docs.ai [확인] |
| Kiro (AWS) | 예. "follow the open Agent Skills standard" | 날짜 없음(문서 2026-11-30 갱신) | kiro.dev/docs/skills [확인] |
| Windsurf | 불분명. 문서가 docs.devin.ai로 옮겨졌고 지금 문서는 "Devin Local" 기준. `.agents/skills`와 옛 경로 `.windsurf/skills` 읽음 | 날짜 없음 | docs.devin.ai [확인]; skills.sh 지원 목록엔 Windsurf 있음 [확인] |
| 기타 | Junie, OpenHands, Roo, TRAE, Factory, Tabnine, Snowflake, Databricks 등 | — | 쇼케이스 목록 [확인] |

## 2 배포처와 규모

| 배포처 | 규모(날짜) | 성격 | 등급·출처 |
|---|---|---|---|
| 생태계 전체 | 100만 개 게시, 설치 약 2.8억 회 (2026-10-22) | Anthropic 자체 발표 | [확인] Anthropic |
| skills.sh (Vercel) | 2026-01 출시 → 7개월에 약 100만 개, 설치 약 2.8억 회 (2026-09-25) | GitHub 기반 색인, 설치 집계 순위. 감사는 첫 설치 뒤 | [확인] Vercel 블로그; 감사 시점은 [로컬확인] N_corrections #12 |
| 〃 오늘 화면 | "All Time (1,595,997)", 지원 에이전트 아이콘 20개 | 무엇을 센 값인지 페이지에 정의 없음 | [확인] skills.sh |
| 〃 2월 | 4,257개, 하루 +147 (2026-02-17) | 같은 날 Vercel은 "6만 개 이상 감사" — 집계 기준 차이 | [로컬확인] vendors_buyers_pain Q6 |
| ClawHub (OpenClaw) | 최신 공개 스킬 67,478개 (2026-05-31 스냅샷) | 게시 전 ClawScan(LLM) 판정 | [로컬확인] vendors_buyers_pain Q6; [로컬확인] N_corrections #6 |
| anthropics/skills | 별 203k, 저장소가 곧 마켓플레이스 | 파트너 스킬 심사 절차 설명 없음. 2025-12-18 파트너 스킬 디렉터리 추가 | [로컬확인] defenses_platforms; 디렉터리는 [확인] claude.com |
| openai/skills | 별 29.3k, `.system/.curated/.experimental` | README가 **폐기(deprecated)** 표시, OpenAI Plugins 저장소로 이동 안내 | [확인] GitHub |
| ChatGPT·Codex 플러그인 디렉터리 | 수 미공개 | 하나의 디렉터리. 제출 시 신원 확인·"skill scans"·사람 검토 | [로컬확인] defenses_platforms |
| GitHub 전체 | SKILL.md 379만 7,117개 / 28만 2,200개 저장소, 50.5%는 원문 복사 | `gh skill`(2026-04-16)은 "not verified by GitHub" | [로컬확인] 02-problem; [로컬확인] defenses_platforms |
| Cursor 마켓플레이스 | 수 미공개 | 모든 플러그인·업데이트 수동 검토 | [로컬확인] defenses_platforms |
| SkillsMP 등 수집 사이트 | 36만–50만+ | GitHub 긁어 모음 | [로컬2차] vendors_buyers_pain Q6 |
| ESET 검사 누계 | 고유 스킬 약 80만 개, 2026-03 이후 | 보안업체 쪽 관측치 | [로컬확인] vendors_buyers_pain Q6 |

**이식성(한 검사기가 여러 에이전트를 덮는 이유).**
- 같은 폴더를 여러 에이전트가 읽는다. Copilot은 `.claude/skills`를 자동으로 읽는다 [확인]. Goose는 `.claude/skills`를 읽고 호환을 명시한다 [확인]. Codex·Kiro CLI·OpenClaw·Gemini CLI는 공통 경로 `.agents/skills`를 읽는다 [확인; Gemini는 검색]. Cursor·OpenCode도 Claude 경로를 읽는다 [검색].
- Vercel: 스킬은 "can be distributed and installed without being rewritten for each agent" [확인]. skills.sh 하나가 20개 에이전트에 설치한다 [확인].
- 단, 에이전트별 확장이 있다. OpenClaw `metadata.openclaw`, Amp의 frontmatter `mcpServers`, Claude `allowed-tools`, 플러그인 훅 [확인/검색 혼합]. 검사기는 공통 핵심 + 확장 필드를 함께 읽어야 한다 [추론].
- 결론: 위협은 "SKILL.md 폴더" 한 형식에 실려 오므로, 검사·벤치마크도 한 형식으로 여러 에이전트·레지스트리에 쓸 수 있다 [추론].

## 3 신용 먼저 → 회사 연결 선례

| 이름 | 시작 형태 | 돈 버는 방식 | 숫자 | 등급·출처 |
|---|---|---|---|---|
| LMArena (Chatbot Arena → Arena) | 2023 UC Berkeley 연구 프로젝트 | 유료 "AI Evaluations"(2025-09 출시). 평가받는 랩들이 고객 | 시드 $100M@$600M(2025-05), 시리즈 A $150M@$1.7B(2026-01-06), 연환산 $30M(2025-12). 2026-06 $100M은 Sacra 추정 | [확인] TechCrunch; Sacra 값은 [검색] |
| SWE-bench | 프린스턴 학술 벤치마크 | 자체 수익 없음. OpenAI가 Verified(500문항, 개발자 93명 주석, 2024-08-13)를 함께 만듦 | — | [검색] OpenAI 페이지 요약 |
| MLCommons (MLPerf) | 업계 컨소시엄 | 회원 회비. 학계·개인 무료 | FY2024 매출 약 $7.8M, 대기업 연 $90k(제3자 자료) | [검색] |
| Epoch AI | 비영리 연구소 | 주로 기부(Coefficient Giving 최대). OpenAI·GDM·xAI와 유료 협업 공개 | Coefficient $22.7M(2026-10) 등 | [확인] epoch.ai/our-funding |
| Artificial Analysis | 창업자 본인 필요(2023) → 회사 | 기업 구독 + 랩 대상 비공개 벤치마크(팟캐스트 요약) | AI Grant $250k 등, 수치 엇갈림 | [검색]; about 페이지에는 수익 모델 없음 [확인] |
| Vals AI | 법률·금융 벤치마크 스타트업 | 기업·랩 대상 평가 플랫폼 | 시드 $5M(2024), 시리즈 A $40M@$400M(2026-08, a16z), 매출 약 $1.3M(Dealroom 추정) | [검색] |
| METR | 비영리 | 기부만. AI 회사 돈 안 받음. 단 랩들이 무료 토큰을 대량 제공 | 6개월간 약 $71M 약정(2026-08-14) | [확인] metr.org |
| AV-Comparatives | 인스브루크 시험소 | 공개 시험 참가 무료. 서비스·로고 라이선스·위탁 시험·공공 보조금 | 금액 비공개 | [로컬확인] test_labs_analogy |
| AV-TEST | 마그데부르크 시험소 | "testing contract", 인증 마크 | 금액 비공개 | [로컬확인] test_labs_analogy |
| SE Labs | 런던 시험소 | 업체 컨설팅으로 비교 시험 재원. 단독 보고서는 업체가 지불 | "All of the tests … funded in some way" | [로컬확인] test_labs_analogy |
| MITRE ATT&CK Evals | 비영리 | 업체 참가비(비공개) | 참가 30(2022)→11(2025) | [로컬확인/2차] test_labs_analogy |
| AMTSO | 업계 표준 단체 | 시험 표준·분쟁 창구. 재원 구조 미확인 | 에이전트 보안 시험 지침 2026-09-02 채택 | [로컬확인] 02-problem |
| Semgrep (r2c) | 오픈소스 정적분석 | 기업용 플랫폼 | 시리즈 D $100M(2025-02-05), 누적 $204M | [검색] |
| Snyk | 무료 오픈소스 취약점 검사 + DB | 기업 구독 | 2022-12 $7.4B(하락 라운드), ARR 약 $326M(2026-02, Sacra 추정), 오픈소스 제품 매출은 감소 중 | [검색] |
| Socket | 무료 공급망 경고 | 기업 구독. skills.sh 감사 파트너 | $60M @ $1B | [로컬확인] 02-problem |
| VirusTotal | 2004 Hispasec의 무료 다중 엔진 검사 | 프리미엄 API·검색. 2012-09 구글 인수, 2018-01 Chronicle 편입 | 엔진 70개 이상 | [검색] 인수; 엔진 수는 [로컬확인] |
| OpenSSF / OSV | 재단·공공재 | 회원사 기금. Alpha-Omega 2025년 $5.8M | TAC $663K(2025) | [로컬확인/2차] test_labs_analogy |

**읽는 법 [추론].**
- 길은 있다. 다만 돈 내는 쪽은 대개 **평가받는 쪽**(랩, 보안업체)이다. LMArena·Vals·AA는 랩에, SE Labs·MITRE는 업체에 돈을 받는다.
- 중립을 지킨 쪽은 **돈과 판정을 구조로 분리**했다. AV-C는 본 시험을 무료로 열고 서비스로만 받는다. METR는 회사 돈을 아예 안 받는다. Epoch은 협업을 공개한다.
- 시간: LMArena는 연구 공개(2023)에서 유료 매출 $30M까지 약 2.5년 걸렸다. 그 사이 시드 $100M이 버팀목이었다.
- 보안 쪽에서는 "무료 데이터·도구로 채택 → 기업 제품으로 매출"(Snyk, Socket, Semgrep) 또는 "무료 공공재 → 인수"(VirusTotal)가 흔한 모양이다. 벤치마크 자체를 팔아 큰 회사가 된 보안 사례는 이번 조사에서 찾지 못했다.

## 4 실패·비판 사례

| 사례 | 무엇이 문제였나 | 등급·출처 |
|---|---|---|
| "The Leaderboard Illusion" (arXiv 2504.20879, 2025-04-29, NeurIPS 2025) | Meta가 Llama-4 전에 비공개 변형 27개 시험. Google 19.2%, OpenAI 20.4%의 Arena 데이터를 받음, 공개 가중치 모델 83개는 합쳐 29.7%. Arena 데이터로 최대 112% 상대 향상 | [확인] 초록 |
| 〃 LMArena 반응 | 일부 수치가 틀렸고 순위 방식을 오해했다고 반박. Meta 사전 시험은 인정 | [검색] TechCrunch |
| Epoch FrontierMath (2024-12 ~ 2025-01) | OpenAI 후원을 늦게 공개. OpenAI가 문제·풀이 접근(50문항 보류 세트 제외). 기여자 다수가 몰랐음 | [검색] TechCrunch 등; Epoch 페이지에 OpenAI 협업 목록 [확인] |
| NSS Labs | 2017 CrowdStrike가 결과 공개 막으려 제소. 2018 NSS가 업체들·AMTSO를 반독점 제소 후 철회. 2020-10-15 폐업(코로나 사유, 내부 재정난 보도) | [로컬2차] test_labs_analogy; 폐업은 [검색] SecurityWeek·TechTarget |
| Cylance vs AV-C/MRG (2017) | "pay-to-play" 공방. Cylance가 돈 내고 함께 설계한 AV-TEST 시험에서 1위 | [로컬확인(언론)] test_labs_analogy |
| Qihoo 360·Tencent (2015) | 시험용 빌드를 따로 내거나 시험 파일을 화이트리스트 → 수상 취소 | [로컬2차] test_labs_analogy |
| MITRE ATT&CK 2025 | 공개 시나리오라 점수 포화(거의 100%). MS·SentinelOne·PANW 불참 | [로컬확인(언론)] test_labs_analogy |
| SWE-bench Verified | OpenAI가 오염 때문에 평가 중단 | [로컬확인] 02-problem |
| OSV 157건 철회 (2026-05-26) | 자동 출처의 악성 보고 157건 철회(FastAPI 포함) | [로컬확인] 10-marketing |

**공통 교훈 [추론].** (a) 돈 내는 쪽이 판정에 닿으면 신용이 깨진다. (b) 시험 셋을 미리 알면 게임이 된다. (c) 특정 참가자에게 비공개 반복 시험을 허용하면 순위가 왜곡된다. Winnow 설계로 옮기면: 숨긴·새 항목, 사전 공개 방법론, 참가자별 동일 제출 한도, 후원 공개.

## 5 비텐서 선례

| 서브넷 | 신용 자산 | 고객·매출 | 등급·출처 |
|---|---|---|---|
| 네트워크 전체 | — | SubConnect 추정 ARR 약 $70M(2026-11-04), 78–82%가 컴퓨트·인프라, 배출의 9–23%. 14개 서브넷이 바이백 | [로컬확인 기사, 수치는 자체 추정] bittensor_fit §3 |
| Templar → Covenant (SN3) | Covenant-72B 논문(arXiv 2603.08163) | 매출 미확인. Covenant가 2026-04 비텐서 이탈, SN3는 지금 Teutonic | [로컬2차] 논문; [로컬확인] 이탈(FalconX) |
| Gradients (SN56) | 자체 논문(arXiv 2506.07940): HF AutoTrain 대비 82.8% 승 등 | 매출·고객·바이백 공개 수치 못 찾음 | [로컬2차] 논문; [검색] 매출 없음 |
| Score (SN44) | 축구 영상 분석(Manako), Reading FC | ARR 약 $3M(고객 7곳), 파이프라인 54곳 — 2차 보도. 매출로 바이백·소각한다고 함 | [검색] CMC AI·Messari 요약 |
| Ridges (SN62) | SWE 에이전트 | 매출을 바이백 대신 사업·컴퓨트에 재투자한다고 함. 금액 없음 | [검색] CMC AI 요약 |
| Chutes (SN64) | 추론 서비스 | "지난 분기" $1,355,176, 하루 $9–20k(팀 발표). 매출 대부분 바이백 | [로컬2차] bittensor_fit §3 |
| Lium (SN51) | GPU 임대 | 2025-11부터 매출만큼 알파 매입·소각, $700k 바이백(2026-04) | [로컬2차] bittensor_fit §3 |
| sundae_bar (SN121) | 같은 SKILL.md 형식, AIM 상장사 | 매출 전, 바이백 "예정" | [로컬확인] bittensor_fit §2 |

**읽는 법 [추론].** 비텐서에서 실제 매출은 컴퓨트·추론 재판매에 몰려 있다. "논문·벤치마크로 신용 → B2B 매출"이 확인된 서브넷은 찾지 못했다. Score가 가장 가까우나 숫자가 2차 보도다. 가장 유명한 논문 사례(Covenant)는 오히려 네트워크를 떠났다. 그러니 Winnow는 "신용 → 고객"을 비텐서 선례가 아니라 LMArena·AV 시험소 같은 바깥 선례로 설명해야 하고, 바이백 구조(Gamma나 Lium식)는 매출이 생긴 다음의 이야기다.

## 6 확인하지 못한 것
- agentskills.io 쇼케이스가 렌더링되지 않아 원본 `clients.jsx`로 셌다. 실제 화면과 같은지는 보지 않았다.
- Windsurf(Cascade)의 현재 지원 여부와 날짜. 문서가 Devin으로 옮겨져 있다. Codex의 정식 출시 버전·날짜(Willison 글로 추정만). Goose·Kiro·OpenCode 지원 날짜.
- skills.sh "All Time 1,595,997"이 무엇을 세는지. 레지스트리별 월별 시계열.
- LMArena 2026년 매출(Sacra 추정뿐). Artificial Analysis 매출·투자 액수(출처끼리 다름). Vals 매출(Dealroom 추정).
- MLCommons 회비, AMTSO 재원, SWE-bench 자금. 모두 검색 요약 또는 미조사.
- Semgrep·Snyk 수치는 검색 요약만. Snyk ARR은 Sacra 추정.
- 비텐서: Macrocosmos(IOTA 등) 미조사. Score·Ridges·Gradients 매출은 1차 출처 없음. Chutes·Lium 수치도 팀 발표·2차.
- "Leaderboard Illusion"의 저자 소속(Cohere 등)은 초록 페이지에 없어 확인 안 함.

## 출처
- agentskills.io 개요 https://agentskills.io · 쇼케이스 원본 https://raw.githubusercontent.com/agentskills/agentskills/main/docs/snippets/clients.jsx
- Anthropic AAIF 기증 (2026-10-22) https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation
- Claude Skills (2025-10-16, 갱신 12-18) https://claude.com/blog/skills
- GitHub Copilot skills (2025-12-18) https://github.blog/changelog/2025-12-18-github-copilot-now-supports-agent-skills/
- Codex skills https://learn.chatgpt.com/docs/build-skills · Willison (2025-12-12) https://simonwillison.net/2025/Dec/12/openai-skills/ · openai/skills https://github.com/openai/skills
- Cursor 2.4 https://cursor.com/changelog/2-4 · Gemini CLI 변경기록 https://geminicli.com/docs/changelogs/
- OpenClaw https://docs.openclaw.ai/tools/skills · OpenCode https://opencode.ai/docs/skills · Amp https://ampcode.com/news/agent-skills
- Goose https://goose-docs.ai/docs/guides/context-engineering/using-skills · Kiro https://kiro.dev/docs/skills/ · Windsurf→Devin https://docs.devin.ai/desktop/cascade/skills
- skills.sh https://skills.sh/ · Vercel (2026-09-25) https://vercel.com/blog/state-of-agent-skills
- LMArena https://techcrunch.com/2026/01/06/lmarena-lands-1-7b-valuation-four-months-after-launching-its-product/ · Sacra https://sacra.com/c/lmarena
- Leaderboard Illusion https://arxiv.org/abs/2504.20879 · TechCrunch https://techcrunch.com/2025/04/30/study-accuses-lm-arena-of-helping-top-ai-labs-game-its-benchmark
- Epoch 자금 https://epoch.ai/our-funding · FrontierMath 논란 https://techcrunch.com/2025/01/19/ai-benchmarking-organization-criticized-for-waiting-to-disclose-funding-from-openai
- METR (2026-08-14) https://metr.org/blog/2026-08-14-funding-update/
- Artificial Analysis https://artificialanalysis.ai/about · https://latent.space/wiki/artificial-analysis-28355378/
- Vals AI https://theaiinsider.tech/2026/08/25/vals-ai-raises-40m-series-a-at-400m-valuation-to-expand-ai-evaluation-platform/ · https://dealroom.co/companies/vals-ai/
- SWE-bench Verified https://openai.com/index/introducing-swe-bench-verified/ · MLCommons https://mlcommons.org/our-members/
- Semgrep https://www.securityweek.com/semgrep-raises-100m-for-ai-powered-code-security-platform/ · Snyk https://sacra.com/research/snyk-at-326m-arr-growing-7-yoy/
- VirusTotal 인수 https://techcrunch.com/2012/09/07/google-acquires-online-virus-malware-and-url-scanner-virustotal/ · Chronicle https://blog.virustotal.com/2018/01/virustotal-and-chronicle.html
- NSS Labs 폐업 https://www.securityweek.com/security-testing-company-nss-labs-ceases-operations · https://www.techtarget.com/cybersecurity/news/252490829/NSS-Labs-ceases-operations-amid-financial-turmoil
- Score https://coinmarketcap.com/cmc-ai/score/what-is · https://messari.io/asset/score-subnet · Ridges https://coinmarketcap.com/cmc-ai/ridges-ai/latest-updates/
- 로컬: `bundle/02-problem.md`, `notes/N_corrections_20261201.md`, `research_notes/에이전트 스킬 보안 문헌과 시장/{vendors_buyers_pain,defenses_platforms}.md`, `research_notes/스킬 검사 서브넷 타당성 연구/{test_labs_analogy,bittensor_fit}.md`, `bundle/10-marketing.md`
