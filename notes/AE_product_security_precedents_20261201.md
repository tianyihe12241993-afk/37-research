# AE. 제품·보안 지적 4개의 선례 조사 (2026-12-01)

**상태: 연구 단계, 결정 없음.** 외부 검토자가 낸 네 지적 (a) 기능 설명, (b) 근거 줄의 쓸모, (c) 검사 서비스가 회피 시험대가 될 위험, (d) 1위가 떠나도 운영자가 우승 검사기를 돌릴 권리에 대해 1차 출처를 찾았다.
방법: WebSearch/WebFetch만 썼다. curl/wget은 쓰지 않았고 악성 표본·IOC는 받지 않았다.
등급: **[확인]** = 1차 페이지(또는 초록)를 직접 읽음, **[검색]** = 검색 결과 요약만 봄, **[추론]** = 내 판단.
직접 못 읽은 곳: socket.dev 문서(403), darpa.mil(DNS 실패), justice.gov(본문 비어 옴), Kaggle 규칙(JS라 본문 없음), USENIX·CACM PDF(압축 스트림이라 해독 불가, 초록 페이지로 대체).

---

## 1. 기능·권한 공개의 선례 → 지적 (a)

### 1.1 패키지·확장·앱 생태계의 "기능" 표기

| 선례 | 무엇을 표기하나 | 핵심 사실 | 등급 |
|---|---|---|---|
| Socket.dev (npm/PyPI) | 기능별 경고: Network access, Shell access, Filesystem access, Environment variable access, Uses eval, Install scripts | 경고 문구: Network "This module accesses the network." / Env "may be a sign of credential stuffing or data theft." / Filesystem "could potentially read sensitive data." | [확인] socket.dev/alerts |
| 〃 | 심각도와 탐지 방식 | Network·Shell = Medium, Env·Filesystem = Low. npm에서는 정적 분석으로 `fetch()`, `net`, `dgram`, `dns`, `http(s)` 사용 여부를 본다. `socket package` 명령이 기능 목록(env, eval, fs, shell, unsafe, url)을 보여 준다 | [검색] |
| Chrome 확장 | 설치할 때 권한 경고 문구 | "Permission warnings describe the capabilities an API grants". 업데이트로 경고 대상 권한이 새로 생기면 사용자가 수락할 때까지 확장이 꺼진다 | [확인] |
| 〃 | 경고 문구 예 | `tabs` → "Read your browsing history", `debugger` → "Read and change all your data on all websites", `clipboardRead` → "Read data you copy and paste" | [확인] permissions-list |
| Google Play Data safety | 개발자가 직접 신고: 수집·공유하는 데이터 종류, 목적, 보안 관행. SDK가 하는 일도 포함 | "Collect" = 기기 밖으로 전송. 서비스 제공자에게 보내는 것은 "공유"가 아니다. Google 심사는 "is not designed to verify the accuracy"이고, 불일치를 발견하면 수정을 요구하거나 업데이트를 막는다 | [확인] |
| Apple App Privacy | 개발자가 직접 신고. 제3자 SDK의 관행도 포함 | "You're responsible for keeping your responses accurate". Apple이 정확성을 검증한다는 문장은 페이지에 없다 | [확인] |
| Android 권한 (Felt 외, SOUPS 2012) | 설치 화면의 권한 목록 | 설문 308명 + 실험실 25명. 설치할 때 권한을 본 사람은 약 17%, 이해 문항 3개를 모두 맞힌 사람은 3% | [검색] |

### 1.2 에이전트 도구·스킬의 자기 신고 메타데이터

| 선례 | 필드 | 신뢰 수준 | 등급 |
|---|---|---|---|
| MCP 스펙 `ToolAnnotations` | `readOnlyHint`(기본 false), `destructiveHint`(기본 true), `idempotentHint`(기본 false), `openWorldHint`(기본 true, "web search는 open, memory는 closed") | "all properties in ToolAnnotations are **hints**… not guaranteed to provide a faithful description… Clients should never make tool use decisions based on ToolAnnotations received from untrusted servers." 클라이언트에게는 "Show tool inputs to the user… to avoid malicious or accidental data exfiltration"을 권한다 | [확인] 2025-06-18 schema, tools |
| Claude Code skills `allowed-tools` | 사전 허가할 도구 목록 | **제한이 아니라 사전 허가다**: "It does not restrict which tools are available". 문서 경고: 스킬이 자기에게 넓은 권한을 줄 수 있으니 저장소의 스킬은 `allowed-tools`를 먼저 검토하라. 제한은 `disallowed-tools`가 맡는다 | [확인] code.claude.com/docs/en/skills |
| Agent Skills 공개 표준 | `allowed-tools`는 선택 필드이고 "experimental"이다 | 구현마다 지원이 다르다 | [검색] agentskills.io |
| ClawHub (OpenClaw) `metadata.openclaw` | `requires.env`, `requires.bins`, `requires.anyBins`, `requires.config`, `primaryEnv`, `envVars[]`, `install[]` | **"ClawHub's security analysis checks that what your skill declares matches what it actually does."** 코드가 신고하지 않은 환경변수를 쓰면 "metadata mismatch"로 걸린다 | [확인] docs.openclaw.ai/clawhub/skill-format |

### 1.3 신고가 실제 동작과 맞는지 잰 연구 (= 공개 정확도는 채점할 수 있다)

| 연구 | 방법 | 수치 | 등급 |
|---|---|---|---|
| Koch 외, "Keeping Privacy Labels Honest", PoPETs 2022 | iOS 앱 1,687개의 트래픽을 꾸민 데이터(honey data) 18개로 추적 | 최소 276개 앱(16%)이 신고하지 않은 데이터를 전송했다. "correctness was not validated during the app approval process" | [확인] 초록 |
| Arkalakis·Diamantaris, USENIX Security 2024 | Android 앱 약 5천 개를 동적으로, 기간을 두고 분석 | 81%가 Data safety 신고와 다르게 수집·공유한다. 불일치의 41%는 앱 자체 코드에서 나오고, 나머지는 주로 제3자 라이브러리에서 나온다 | [확인] 초록 |
| Lalaine, USENIX Security 2023 | 앱 6,332개를 동적으로 실행해 데이터 흐름과 라벨을 대조 | 불일치의 근본 원인을 분류했다 | [검색] |
| Mozilla Foundation (Play Data safety) | 앱 40개의 개인정보 정책과 신고를 대조 | 약 80%에 불일치가 있었고, 16개(40%)는 중대했다 | [검색] |

### 1.4 스킬·MCP 쪽에서 이미 기능이나 데이터 흐름을 설명하는 것

- **skills.sh (Vercel)**: Gen Agent Trust Hub, Socket, Snyk의 감사 결과를 스킬 페이지마다 공개한다. 6만 개 이상의 스킬이 대상이고, `skills@1.4.0`부터는 설치 전에 보여 준다(2026-02-17) [확인]. 예: socket-scan 스킬 페이지는 **Pass/SAFE**이면서 COMMAND_EXECUTION, EXTERNAL_DOWNLOADS, INDIRECT_PROMPT_INJECTION 항목을 함께 단다. 기능은 "셸 실행, 로컬 파일 읽기, Socket API와 통신" 수준으로 설명한다. **파일·줄 근거는 없고, 무엇을 어디로 보내는지도 적지 않는다** [확인]. 결국 "안전 판정 + 기능 목록"을 나란히 보이는 형태가 이미 있다.
- **ClawHub + VirusTotal Code Insight**: Gemini 기반 LLM이 SKILL.md와 거기서 참조하는 스크립트를 읽는다. 외부 다운로드, 민감 데이터 접근, 네트워크 동작, 위험한 지시를 본다. 판정: benign이면 자동 승인, suspicious면 경고, malicious면 다운로드 차단. 결과와 VT 보고서 링크를 스킬 페이지와 버전 이력에 공개하고 매일 다시 검사한다 [확인 openclaw.ai 블로그]. 오탐 이의 제기는 이메일로 받는다 [확인].
- **Invariant/Snyk mcp-scan "toxic flow analysis"**: 도구마다 신뢰 수준, 민감도, 유출 출구 가능성을 붙이고 위험한 도구 순서를 찾는다(lethal trifecta = 신뢰할 수 없는 지시 + 민감 데이터 + 유출 경로) [확인]. 기능 속성으로 위험을 조합하는 방식이고, 악성인지 아닌지를 가르는 이분법이 아니다.
- **"Context Matters" (Holzbauer 외, arXiv 2603.16572)**: 스킬 238,180개를 모았다. 마켓 검사기는 **최대 46.8%를 악성으로** 분류했다. 스킬이 속한 GitHub 저장소와 맞는지 보고 나니 **0.52%만 의심으로 남았다**. (정정, 메인 세션 16:5xZ: 0.52%는 검사기가 걸러낸 2,887개 중 15개다. 238,180개 전체 대비가 아니므로 46.8%와 분모가 다르다 [N 정정 3].) "existing scanners can substantially overestimate maliciousness when repository context is ignored" [확인 초록]. 우리 손 검사의 "벤더 키를 벤더 API로 보냈는데 SECRET_EXFIL CRITICAL" 사례가 바로 이 유형이다 [추론].
- 참고 규모: "Agent Skills in the Wild"(arXiv 2601.10338)는 31,132개를 분석했다. 스크립트가 든 스킬은 지시만 있는 스킬보다 취약 확률이 2.12배다(OR) [검색]. "Malicious Agent Skills in the Wild"(2602.06547)는 98,380개 중 157개를 행동으로 악성 확인했다 [검색].

**Winnow가 빌릴 것** [추론]
- 판정 계약에 `capabilities[]`를 따로 둔다. 각 항목은 {종류: net/fs/shell/env/secret/install/exec-remote, 대상(예: 호스트), 전송 데이터, 근거 줄}이다. 기능 목록은 Socket·Chrome 분류를 출발점으로 삼는다.
- "악성 여부"와 "기능 공개"를 따로 채점한다. 신고와 실제가 맞는지는 PoPETs 2022처럼 꾸민 비밀값을 넣은 샌드박스에서 관측해 채점할 수 있다. ClawHub의 "declared vs actual"이 바로 이 축이다.
- 스킬의 `requires.env`/`primaryEnv` 신고와 저장소 맥락을 오탐 판정의 입력으로 쓴다. 예: 신고된 primaryEnv를 그 벤더 도메인으로 보내면 CRITICAL 대신 "기능: 벤더 API 인증"으로 내린다.

---

## 2. 경고·설명이 실제로 쓸모 있는가 → 지적 (b)

| 출처 | 핵심 | 등급 |
|---|---|---|
| Sadowski 외, Tricorder / 『Software Engineering at Google』 20장 | **"An issue is an 'effective false positive' if developers did not take some positive action after seeing the issue."** 새 검사기 기준은 effective FP 10% 미만이고, 전체 실제 값은 5% 바로 아래다. "Not useful" 클릭은 하루 250회다. 리뷰어는 "Please fix" 버튼을 누를 수 있다. not-useful 비율이 개선되지 않는 분석기는 끈다. 결과는 "easy… to understand", "actionable and easy to fix"여야 하고 고치는 방법도 안내해야 한다 | [확인] abseil.io 20장 (CACM 2018 PDF는 해독 실패) |
| Johnson 외, ICSE 2013 | 개발자 20명 인터뷰. 모두 도구가 유익하다고 봤지만 **오탐과 경고 제시 방식**이 도입을 막았다. 고치는 과정을 돕는 상호작용이 필요하다고 했다 | [확인] 초록 (Google Research 페이지) |
| Smith·Nguyen Quang Do·Murphy-Hill, SOUPS 2020 | 보안 정적 분석 도구 4종을 휴리스틱 평가하고 사용자 연구를 했다. 인터페이스 문제 때문에 도구를 버린다 | [검색] |
| SAFE (arXiv 2511.04179) | GPT-4o로 SAST 결과를 설명. 보안 교육자 **4명**이 정확성·가독성·유용성을 평정했다. 약 90%가 정확했다. 저자들도 **오탐이 설명을 망친다**고 짚었다 | [검색] |
| DeepVulGuard (arXiv 2412.14306, Microsoft) | 전문 엔지니어 **17명**이 자기 코드로 썼다. 59%가 계속 쓸 의향을 보였다. 수동 실행보다 배경 경고를 선호했다 | [검색] |
| Vul-RAG (arXiv 2406.11147) | LLM이 만든 취약점 지식을 주자 사용자 식별 정확도가 77%였고, 없을 때는 60%였다 | [검색] |
| Code-grounded explanations (arXiv 2611.13041) | Qodana와 비교한 피험자 내 설계. BLEU/ROUGE 같은 지표는 사용자 필요를 반영하지 못한다며 사용자 연구를 택했다 | [검색] |
| Felt 외 2012 (위 1.1) | 경고를 보는 사람은 17%, 이해하는 사람은 3%. **설명을 붙여도 읽힌다는 보장이 없다** | [검색] |

**값싼 측정 방법** [추론, 위 선례를 조합]
1. **행동 기준 정의를 그대로 쓴다.** 경고 하나가 쓸모 있었는지는 "본 사람이 옳은 행동(설치 거부·버전 고정·무시)을 했는가"로 잰다. 근거 줄의 위치 F1이 아니다.
2. **소규모 패널 A/B**: 4~8명(SAFE·DeepVulGuard 규모)에게 실제 경고 20~30건을 보여 준다. 조건 A는 판정만, 조건 B는 판정 + 기능 설명 + 근거 줄이다. 측정은 결정 정확도(정답 = 우리 손 검사 라벨), 걸린 시간, 확신도다. 피험자 내 교차 배치로 두 조건을 모두 겪게 한다. Vul-RAG의 60→77%가 효과 크기의 참고점이다.
3. **운영 중 피드백**: 판정 피드에 "Not useful" 버튼을 둔다. 10% 기준선은 Tricorder에서 빌린다.
4. 우리 손 검사(30건: 진짜 위험 0, 정상이지만 위험한 기능 10, 순수 오탐 20)를 Tricorder 정의로 다시 읽는다. 30건 모두 "행동할 필요 없음"이니 effective FP는 30/30이다. 기능 설명으로 바꾸면 10건은 "정보로서 유용"으로 옮겨 갈 수 있다 [추론].

**Winnow가 빌릴 것**: 근거 줄의 채점 기준을 "위치가 맞나"에서 "읽은 사람이 옳게 행동하나"로 바꾸는 소규모 패널, 그리고 운영 중 not-useful 비율.

---

## 3. 검사기가 공격자의 시험대(oracle)가 될 위험 → 지적 (c)

### 3.1 실제로 일어난 일

| 사례 | 사실 | 등급 |
|---|---|---|
| Scan4You (Ruslans Bondars) | 2009~2016년 운영. 유료로 "악성코드가 백신에 걸리는지" 알려 주는 counter-AV 서비스였다. 업로드를 백신사와 공유하지 않는다고 광고했지만 실제로는 공유했다. 2018-05 버지니아 동부에서 배심 유죄(CFAA 공모, 전신사기 공모, 컴퓨터 침입). DOJ 제목 기준 징역 14년 | [검색] (DOJ 페이지 본문 미수신) |
| AMDHunter (Huang·Zhu 외, Penn State) | VirusTotal 제출 1.53억 건(102일)을 분석해 악성코드 저자가 VT에 고쳐 가며 다시 올리는 "개발 중" 사례 1,623건을 찾았다 | [검색] |
| SentinelOne 블로그 | 공격자가 자기 표본을 VT에 올려 탐지 회피가 되는지 확인한다. 2015년 연구에서는 캠페인 전에 VT 등에 미리 올라온 표본이 1,500개를 넘었다 | [검색] |

### 3.2 탐지기 피드백만으로 회피가 되는가

| 연구 | 핵심 | 등급 |
|---|---|---|
| EvadeML (Xu·Qi·Evans, NDSS 2016) | 유전 탐색으로 PDF 악성코드 분류기 PDFrate와 Hidost를 공격했다. **씨앗 500개 전부**에서 회피 변형을 찾았다. 회피 저항을 목표로 설계된 Hidost도 뚫렸다 | [확인] 초록 |
| 〃 슬라이드 | PDFrate 약 6일, Hidost 약 2일. Hidost용 회피 변형이 PDFrate도 387/500(77.4%) 통과했다 | [검색] |
| Ilyas 외, ICML 2018 | 점수 없이 **라벨만** 보이는 설정, 그리고 1위 라벨만 보이는 설정에서도 공격이 된다. Google Cloud Vision을 대상으로 시연했다 | [검색] |
| Chen·Carlini·Wagner (arXiv 1907.05587) | 방어 측이 과거 질의 이력을 보관하면, 적대적 예제를 만드는 비슷한 질의의 연속을 탐지할 수 있다(stateful detection). 이를 우회하는 "query blinding"도 함께 제시했다 | [확인] 초록 |

→ 점수나 근거를 숨기면 질의 비용은 늘지만 **회피 자체를 막지는 못한다**. 라벨만 줘도 공격이 된다 [추론, Ilyas 근거].

### 3.3 운영자들의 완화책

| 완화 | 출처 | 등급 |
|---|---|---|
| **비공개 검사에서는 엔진 판정을 빼고 준다**: "private analyses won't contain antivirus verdicts". 비공개 업로드는 공유하지 않고 기본 24시간 뒤 삭제한다. 유료이고 권한이 필요하다 | VirusTotal Private Scanning | [확인] |
| 공개 업로드는 엔진 파트너·커뮤니티와 공유한다(공격자가 시험한 표본이 방어자 손에 들어간다) | VT 문서 | [검색] |
| 이용약관: 개념을 증명·반증하거나 백신 업계를 떠보는 용도를 금지한다. 2021 이전 약관은 AV 테스트 자체를 금지했다 | VT ToS | [검색] |
| 해시를 먼저 조회하고, 없으면 업로드한다. 게시된 스킬만 검사하고 매일 다시 검사한다 | ClawHub | [확인] |
| 질의 이력으로 비슷한 질의 연속을 탐지한다 | Chen 외 | [확인] |

### 3.4 스킬 레지스트리의 현재 공개 수준

- **ClawHub**: 스킬마다 판정과 **VT 보고서 전문 링크**를 공개한다 [확인]. 다만 검사는 *게시된* 스킬에만 한다. 공격자가 피드백을 받으려면 먼저 게시해야 하고, 게시하면 노출되고 매일 다시 검사된다 [추론].
- **skills.sh**: 감사사 3곳의 Pass/Warn/Fail, 위험 수준, 항목 이름을 공개한다. **파일·줄 근거는 공개하지 않는다** [확인, 한 페이지 표본].
- 즉 레지스트리 두 곳 모두 "게시 후 공개 판정"이고 줄 단위 근거는 주지 않는다. Winnow가 줄 근거까지 공개하면 현존 레지스트리보다 공격자에게 정보를 더 많이 준다 [추론].

**Winnow가 빌릴 것** [추론]
- 공개 피드는 **이미 게시된 버전(해시)만** 검사한다. 게시하지 않은 업로드를 받는 공개 창구는 두지 않는다.
- 근거 줄과 기능 설명은 게시된 버전에만 붙인다. 게시하지 않은 것을 검사하는 경로(파트너용)는 VT Private처럼 판정만 주거나, 판정을 지연시키고 이력을 보관해 비슷한 질의 연속을 탐지한다.
- 근거를 숨겨도 라벨만으로 회피가 되므로(Ilyas), 핵심 방어는 정보 은닉이 아니다. **게시 비용 + 재검사 + 회차마다 바뀌는 챔피언**이 핵심이다.

---

## 4. 우승 코드를 돌리고 보관할 권리 → 지적 (d)

| 대회 | 조항 / 사실 | 운영자가 얻는 것 | 등급 |
|---|---|---|---|
| DARPA AIxCC | 상금을 받고 결선에 나가려면 결선 뒤 CRS를 **OSI 승인 라이선스**로 공개한다는 데 동의해야 한다(2024 발표). 2025년 결선 7팀 모두 공개했고, 공개는 시차를 두고 이뤄졌다 | 공개 라이선스로 누구나 실행할 수 있다. 공식 아카이브가 7개 CRS의 준결선·결선 릴리스 링크, 경기 API 구현, 채점 파이프라인을 보관한다 | DARPA 문장 [검색], 아카이브 [확인] archive.aicyberchallenge.com |
| AIxCC 규칙 v5 | §3.4 "Open-Source Requirement" 절이 있다 | 본문은 못 읽었다(PDF 404) | [검색] 목차만 |
| Kaggle | 대회마다 Winner License를 고른다. ① Open Source: 우승 제출물과 그것을 만든 소스를 OSI 승인 라이선스로 공개, 기본 MIT-0, 상업 이용을 막는 라이선스는 불가. ② Non-Exclusive: 스폰서와 그 지정인에게 "worldwide, non-exclusive, sub-licensable, transferable, fully paid-up, royalty-free, perpetual, irrevocable" 사용권을 준다. 우승자는 코드와 해법 문서를 넘긴다 | ②가 바로 "공개와 별개로 운영자가 영구히 쓸 권리"다 | [검색] (BNP Paribas 규칙, HeroX 사본, 포럼) |
| DrivenData | "Winning solutions need to be made available under The MIT License"를 상금 조건으로 건다. 필요한 모델·소프트웨어도 상업 이용 가능한 라이선스여야 한다 | 공개 = 실행권 | [검색] |
| XPRIZE | 대회마다 다르다. 대체로 팀이 IP를 보유하고, XPRIZE는 측정·채점 데이터를 보유한다 | 운영자 실행권은 기본으로 들어 있지 않다 | [검색] |
| 미국 연방 상금법 15 U.S.C. §3719 | 정부는 참가자 동의 없이 IP 지분을 얻을 수 없다. 라이선스는 협상할 수 있다 | 대조군: 공공 대회도 별도 라이선스를 따로 받아야 한다 | [검색] |
| Bittensor SN56 Gradients | "Winning tournament repositories are re-uploaded to the public winners organization"(github.com/gradients-opensource). "only submit code you are prepared to open-source if it wins". 비공개 저장소는 읽기 전용 토큰으로 허용한다. README: "the winning code is published in the open" | **운영자가 자기 조직으로 복사해 보관한다.** 마이너가 원본 저장소를 지워도 남는다 | [확인] G.O.D 문서 (miner.md는 커밋 고정본) |
| Bittensor SN62 Ridges | 검증자가 "pull submitted code and run it on benchmark problems". 평가와 검증을 마친 뒤 코드를 공개한다는 2차 서술이 있다 | 검증자가 실행 사본을 이미 갖는다. 공개 시점 규칙은 1차 문서에서 확인하지 못했다 | README [확인], 공개 시점 [검색] |

**관찰** [추론]
- 선례들은 **"공개"로 실행권을 해결**하거나(AIxCC·DrivenData·Kaggle OS·Gradients), **"비독점·영구·철회불가 라이선스"로 해결**한다(Kaggle Non-Exclusive). 지적 (d)가 요구하는 "공개 시점과 별개인 운영 실행권"은 Kaggle 방식이 정확히 해당한다.
- Gradients는 권리 조항보다 **물리적 복사(우승 저장소를 운영자 조직으로 재업로드)**로 보관을 보장한다. 권리가 있어도 사본이 없으면 소용없다.
- AIxCC는 공개를 **상금 수령 조건**으로 걸었다. 상금(Winnow에서는 방출)과 권리를 묶는 것이 집행 수단이다.

**Winnow가 빌릴 것** [추론]: 제출 약관에 두 가지를 따로 넣는다. (1) 제출하는 순간 소유자에게 Kaggle Non-Exclusive형 실행·호스팅·보관 라이선스를 준다(비독점, 영구, 철회 불가, 피드 운영 목적). (2) 공개 시점 규칙은 따로 둔다(예: 왕좌에서 내려온 뒤 OSI 라이선스). 집행은 Gradients처럼 제출 시점의 이미지 다이제스트와 소스를 운영자 저장소에 복사해 두는 것으로 한다. 방출을 받는다는 것은 위 조건을 받아들였다는 뜻으로 정한다.

---

## 종합

**(a) 기능 설명.** 선례는 하나같이 "악성 여부"와 "무엇을 할 수 있나"를 나눈다. Socket(net/fs/shell/env), Chrome 경고문, MCP 힌트, ClawHub requires가 모두 그렇다. 공개가 실제와 맞는지는 꾸민 데이터 트래픽(16%가 위반)과 동적 분석(81%가 불일치)으로 이미 측정됐다. 따라서 Winnow는 `capabilities[]`를 계약에 넣고 **"신고와 실제가 맞나"를 채점 축으로** 만들 수 있다. 저장소 맥락을 보니 검사기 플래그 2,887개 중 15개(0.52%)만 의심으로 남았다는 결과가 있다(46.8%와 분모가 다름, N 정정 3). 이는 우리 30건 중 20건이 순수 오탐, 10건이 기능 오분류였던 것과 같은 방향이다.

**(b) 근거 줄의 쓸모.** 업계의 쓸모 정의는 "본 뒤 행동했나"(Tricorder effective FP 10% 미만)다. 위치가 맞는지가 아니다. 학계의 설명 유용성 연구는 4~17명 규모로 작고, 정확도와 시간을 A/B로 잰다(60→77%). 반대 근거도 있다. 경고를 보는 사람은 17%, 이해하는 사람은 3%다. 근거 줄이 도움이 되는지는 **5~8명 패널 A/B로 먼저 확인할 가정**이다.

**(c) 시험대 위험은 실재한다.** Scan4You, VT에서 일어나는 악성코드 개발, EvadeML의 500/500 회피가 그 근거다. 라벨만 줘도 공격이 되므로 근거를 숨기는 것만으로는 부족하다. 현존 레지스트리(ClawHub·skills.sh)는 게시된 것만 검사하고 판정은 공개하지만 줄 근거는 주지 않는다. Winnow도 **게시된 해시만 검사하고, 비공개 경로에는 판정만 주고 이력 탐지를 한다**가 최소선이다.

**(d) 실행 권리.** "공개"와 "운영자 실행권"은 별개 조항으로 둘 수 있다. Kaggle Non-Exclusive(영구·철회불가·재허락 가능)가 그 형태다. 보관은 권리 조항이 아니라 **사본 확보**(Gradients의 재업로드, AIxCC 아카이브)로 보장된다. 집행은 상금과 묶는다(AIxCC).

---

## 출처

- MCP schema 2025-06-18 (ToolAnnotations): https://modelcontextprotocol.io/specification/2025-06-18/schema
- MCP tools: https://modelcontextprotocol.io/specification/2025-06-18/server/tools
- Claude Code skills: https://code.claude.com/docs/en/skills
- Agent Skills spec: https://agentskills.io/specification
- ClawHub skill format: https://docs.openclaw.ai/clawhub/skill-format
- Socket alerts: https://socket.dev/alerts ; issues list (403): https://docs.socket.dev/docs/issues-list
- Chrome permission warnings: https://developer.chrome.com/docs/extensions/develop/concepts/permission-warnings ; list: https://developer.chrome.com/docs/extensions/reference/permissions-list
- Google Play Data safety: https://support.google.com/googleplay/android-developer/answer/10787469
- Apple App Privacy: https://developer.apple.com/app-store/app-privacy-details/
- Felt et al. SOUPS 2012: https://research.google/pubs/android-permissions-user-attention-comprehension-and-behavior/
- Koch et al. PoPETs 2022: https://petsymposium.org/popets/2022/popets-2022-0119.php
- Arkalakis & Diamantaris USENIX Sec 2024: https://usenix.org/conference/usenixsecurity24/presentation/arkalakis
- Lalaine USENIX Sec 2023: https://homes.luddy.indiana.edu/luyixing/papers/Lalaine_Sec23.pdf
- Mozilla Data safety: https://www.mozillafoundation.org/sw/campaigns/googles-data-safety-labels
- Context Matters (arXiv 2603.16572): https://arxiv.org/abs/2603.16572
- Agent Skills in the Wild (2601.10338): https://arxiv.org/abs/2601.10338 ; Malicious Agent Skills (2602.06547): https://arxiv.org/pdf/2602.06547
- skills.sh audit example: https://www.skills.sh/socketdev/skills/socket-scan/security/agent-trust-hub ; Vercel changelog: https://vercel.com/changelog/automated-security-audits-now-available-for-skills-sh
- OpenClaw x VirusTotal: https://www.openclaw.ai/blog/virustotal-partnership ; VT blog: https://blog.virustotal.com/2026/02/from-automation-to-infection-how.html
- Invariant toxic flow analysis: https://invariantlabs.ai/blog/toxic-flow-analysis
- SWE at Google ch.20 (Tricorder): https://abseil.io/resources/swe-book/html/ch20.html ; CACM 2018: https://research.google/pubs/lessons-from-building-static-analysis-tools-at-google/
- Johnson et al. ICSE 2013: https://research.google/pubs/why-dont-software-developers-use-static-analysis-tools-to-find-bugs/
- Smith et al. SOUPS 2020: https://www.usenix.org/conference/soups2020/presentation/smith
- SAFE: https://arxiv.org/abs/2511.04179 ; DeepVulGuard: https://arxiv.org/abs/2412.14306 ; Vul-RAG: https://arxiv.org/pdf/2406.11147 ; Code-grounded: https://arxiv.org/pdf/2611.13041
- Scan4You (DOJ): https://www.justice.gov/opa/pr/cyber-criminal-residing-latvia-convicted-role-operation-counter-antivirus-service-scan4you ; https://www.justice.gov/opa/pr/operator-counter-antivirus-service-scan4you-sentenced-14-years-prison
- AMDHunter: https://insr.psu.edu/files/2017/05/Detecting-Android-Malware-Development-on-Public-Malware-Scanning-Platforms-A-Large-scale-Data-driven-Study-–-Heqing-Huang-Sencun-Zhu-et-al.-2ctob28.pdf
- SentinelOne: https://www.sentinelone.com/de/blog/automated-macos-malware-submissions-infecting-virustotal/
- EvadeML NDSS 2016: https://www.cs.virginia.edu/evans/pubs/ndss2016/ ; slides: https://www.ndss-symposium.org/wp-content/uploads/2017/09/11_2-ndss2016-slides.pdf
- Ilyas et al. ICML 2018: https://proceedings.mlr.press/v80/ilyas18a.html
- Chen, Carlini, Wagner: https://arxiv.org/abs/1907.05587
- VT Private Scanning: https://docs.virustotal.com/docs/private-scanning ; ToS: https://docs.virustotal.com/docs/terms-of-service
- DARPA AIxCC: https://www.darpa.mil/news/2025/aixcc-results ; https://www.darpa.mil/news/2024/ai-cyber-challenge-cybersecurity ; archive: https://archive.aicyberchallenge.com/ ; rules v5: https://aicyberchallenge.com/storage/2024/03/AIxCC-Rules-v5.pdf
- Kaggle BNP rules: https://kaggle.com/c/bnp-paribas-cardif-claims-management/rules ; HeroX copy: https://www.herox.com/VolatilityPrediction ; forum: https://kaggle.com/general/9363
- DrivenData example: https://www.drivendata.org/competitions/298/literacy-screening/page/934/
- XPRIZE FAQ: https://annualreport.xprize.org/prizes/qc-apps/faq ; 15 U.S.C. 3719: https://www.govinfo.gov/link/uscode/15/3719?link-type=html
- Gradients G.O.D: https://raw.githubusercontent.com/gradients-ai/G.O.D/main/README.md ; https://raw.githubusercontent.com/gradients-ai/G.O.D/0791bb6e345533cae8088ffcc4d214c70c22efaf/docs/miner.md
- Ridges: https://raw.githubusercontent.com/ridgesai/ridges/main/README.md ; https://iq.wiki/wiki/ridges-ai
