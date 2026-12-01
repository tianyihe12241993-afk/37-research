# 과제는 "쓸모"와 "양"을 함께 가져야 오래 간다 — 실제 흐름 위에 심은 골격을 얹고, 검사 대상을 넓혀 간다

> 독자: 팀 내부(출제·운영·설계 담당) · 공개 범위: 내부 전용 · 작성 2026-12-01 · 근거 등급 [확인]/[2차]/[추론]

**한 줄 답**: 실제로 새로 게시되는 정상 항목을 바닥에 깔고, 점수는 우리가 심은 악성(최소 쌍)이 떠받치게 하며, 매주 새 수법·새 오탐·차단 소식을 시험지로 바꾸는 순환을 돌리고, 검사 대상을 스킬 → 플러그인·저장소 설정 → MCP 서버 순으로 넓힌다.

## 핵심

- **쓸모의 세 시험**: 결과를 받아 행동하는 소비자가 이름으로 있어야 하고, 야생에서 본 위협을 재야 하고, 조회로는 답할 수 없어야 한다. 지금 스킬 과제는 셋째를 설계로 지키고, 첫째는 아직 못 채웠다(구매자 0곳) [확인].
- **양의 병목은 신선도다.** 무작위 정상 1,050개를 ClawHub 신규만으로 채우면 약 9일, FP 유도 정상 1,050개는 약 3주 걸린다. FP 유도층만 해도 7일 회차면 하루 약 150개, 14일 회차면 약 75개의 적격 항목이 필요하다 [추론]. 원천을 합치면 채워진다는 것은 가설이다. 여러 회차 동안 원천별 수율을 재기 전에는 모른다 ([03 3.2절](03-feasibility.md)).
- **이 장의 중심은 주간 순환이다.** 기법 감시 → 새 생성기 계열(약 1주, 미측정 [추론]), 오탐 이의 제기 → FP 유도 표본 규칙, 레드팀 트랙, 레지스트리 차단 → 소급 채점, 고객 카탈로그. 각각 주기·담당·산출물·지표를 정한다. 아직 사람 배정이 없으므로 P1부터 인력과 시간을 기록한다.
- **검사 대상 확장 순서**: 스킬(지금) → 플러그인 + 저장소 에이전트 설정(같은 입출력) → 패키지형 MCP 서버(두 번째 메커니즘 후보) → Open VSX AI 도구 확장(틈새만). ChatGPT 앱은 뺀다(스캔할 코드가 없다) ([task_expansion §11](<../research_notes/스킬 검사 서브넷 타당성 연구/task_expansion.md>)) [추론]. 새 대상은 스킬의 성적이 아니라 자기 권리·신선 수율·검수비·입출력·소비자 수요를 따로 입증해야 넘어간다.
- **메커니즘**(한 서브넷 안에서 가중치와 보상 몫을 따로 갖는 하위 경기)은 서브넷당 하드 상한 16, 기본 전역 상한 2다. 둘을 쓰면 UID는 128개로 준다 [확인, 소스]. 온체인 현재 값은 조회하지 않았다. 메커니즘 추가 결정 전에 조회한다.

## 1. "쓸모 있는 과제"의 세 시험

용어는 [00 용어집](00-summary.md)과 같다. **층**은 시험지 안의 묶음(무작위 정상, FP 유도 정상, 정상 변형, 심은 악성)이고, **최소 쌍**은 정상 스킬과 거기에 악성 행동 하나만 더한 짝이다. 자세한 층 구성은 [04 과제](04-tasks.md) 2절에 있다.

| 시험 | 뜻 | 스킬 과제의 지금 상태 | 근거 |
|---|---|---|---|
| ① 소비자가 이름으로 있다 | 판정을 받아 실제로 막거나 허용하는 곳이 있다: 레지스트리 심사, 기업 허용 목록, CI 관문 | 판정을 쓰는 곳은 있다. ClawHub는 여러 검사기로 모든 릴리스를 감사하고, skills.sh는 감사 업체 5곳을 붙였다 [확인]. 그러나 **돈을 내겠다는 곳은 한 곳도 확인되지 않았다** | [ClawHub API](https://docs.openclaw.ai/clawhub/http-api), [skills.sh API](https://www.skills.sh/docs/api), [task_supply §2](<../research_notes/스킬 검사 서브넷 타당성 연구/task_supply.md>) |
| ② 야생에서 본 계열을 잰다 | 실제로 일어난 공격 수법을 계열로 만든다. 심은 것만 있는 계열은 따로 표시한다 | 8계열 중 F6(난독화·검사기 LLM 설득)만 조사 범위에서 야생 사례를 확인하지 못했다. F6은 "심은 것만" 표시로 보고한다 | [04 3절](04-tasks.md) [확인] |
| ③ 조회로 답할 수 없다 | 미리 외운 판정표나 평판 DB로 맞힐 수 없다 | 마이너 커밋 마감 **이후** 게시분만 쓰고, 채점 중 네트워크를 끊는다. 레지스트리가 판정을 API로 공개하기 때문이다 | [보고서 2.4](<../reports/스킬 검사 서브넷 타당성 연구.md>), [정정 노트](<../research_notes/스킬 검사 서브넷 타당성 연구/corrections_main_session.md>) [확인] |

CI 수요의 간접 신호가 하나 있다. Cisco `skill-scanner`는 PyPI에서 한 달 439,704회 내려받혔다 ([pypistats](https://pypistats.org/packages/cisco-ai-skill-scanner)) [확인]. 다만 CI 재설치와 미러가 섞인 수라 검사 횟수가 아니다 [추론].

## 2. "많은 과제"의 수치: 층별 필요량과 채우는 날

회차당 필요량은 설계 출발점([DESIGN_KO](../design/DESIGN_KO.md) §4-1)이다. 공급량과 날 수는 [보고서 2.2](<../reports/스킬 검사 서브넷 타당성 연구.md>)의 계산을 그대로 쓴다.

| 층 | 회차당 필요량 | 하루 공급 | 채우는 날 | 등급 |
|---|---|---|---|---|
| 무작위 정상 | 1,050+ | ClawHub 신규 약 119개/일 | 약 9일 | 공급 [확인] ([ClawHub API](https://docs.openclaw.ai/clawhub/http-api)), 날 수 [추론] |
| 무작위 정상 | 1,050+ | ClawHub 신규 + 버전 갱신 약 440개/일 | 약 2.5일 | [추론] ([task_supply §1](<../research_notes/스킬 검사 서브넷 타당성 연구/task_supply.md>), 한 오전 표본 외삽) |
| FP 유도 정상 | 1,050 | 신규 중 의심 특징 42.3% → 약 50개/일 | 약 3주 | [추론] ([K 측정](../notes/K_data_baseline_20261201.md)) |
| 정상 변형 | 900 | 정상 항목에서 만든다 | 제약 없음 | [추론] |
| 심은 악성 | 400 (8계열 × 50) | 생성기가 만든다 | 제약 없음 | [추론] |

공급 쪽 사실은 이렇다. ClawHub 주간 신규는 3월 16일 주 정점(약 1,158개/일)에서 5월 초까지 약 70% 줄었다 ([ClawHub Trends](https://clawhubtrends.com/)) [2차]. 12-01 표본은 그보다도 낮다. 버전 갱신이 이제 신규의 약 2배다 ([task_supply §1](<../research_notes/스킬 검사 서브넷 타당성 연구/task_supply.md>)) [추론]. GitHub에는 SKILL.md가 28만 2,200개 저장소에 379만 7,117개 있지만, 50.5%가 원문 복사본이다 ([GitSkills](https://arxiv.org/html/2608.10906v1)) [확인]. 이는 신선도용이 아니라 보충용이다. **결론: FP 유도층이 회차 길이를 정한다.** 회차당 1,050개면 7일 회차에 하루 약 150개, 14일 회차에 약 75개가 필요하다 [추론]. ClawHub 버전, skills.sh·GitHub 신규, 벤더 저장소 새 릴리스를 합치면 채워진다는 것은 **가설**이다. 여러 회차 동안 원천별로 수집 → 권리 확인 → 중복 제거 → 라벨 검수를 거친 수율을 기록해 확인한다. 모자라면 회차를 늘리거나 그 회차의 지급 평가를 보류한다 [추론].

## 3. 공급 여섯 겹

[보고서 6절](<../reports/스킬 검사 서브넷 타당성 연구.md>)의 여섯 겹을 층·누출·비용으로 정리했다.

| 겹 | 원천 | 하루 양 | 채우는 층 | 누출 위험 | 비용 |
|---|---|---|---|---|---|
| 1. 실제 정상 흐름 | ClawHub `createdAt`·`updated` 정렬, skills.sh(GitHub 푸시로 추적), GitHub 신규 SKILL.md, 벤더 저장소 릴리스 | 약 440개(ClawHub) [추론]. 나머지는 미측정 | 무작위 정상, 정상 변형의 원본, 심은 악성의 운반체 | 마감 전 게시분은 높음(판정 공개). 마감 후 게시분만 쓰면 낮음. 단 `updated` 시각만으로는 새 내용임을 입증하지 못한다: 처음 본 시각의 근거와 내용 다이제스트를 남기고, 이전 공개본·미러와 중복을 뺀다. 감사용 옛 v1은 경쟁 채점 밖에 둔다 [추론] | 무료 API. 읽기 한도 IP당 3,000회/분 [확인] ([ClawHub API](https://docs.openclaw.ai/clawhub/http-api)) |
| 2. FP 유도 광맥 | 공개 오탐 이의 제기 이슈([#1397](https://github.com/openclaw/clawhub/issues/1397), [#329](https://github.com/openclaw/clawhub/issues/329), [#473](https://github.com/openclaw/clawhub/issues/473)), NVIDIA 예외 목록 645건, 우리 기준선이 잘못 막은 565개 [확인] | 신규 중 후보 약 50개/일 [추론] | FP 유도 정상 | 공개된 항목 자체는 누출. **항목이 아니라 표본 추출 규칙으로만** 쓴다 | 사람 확인 비용(미측정) |
| 3. 심은 골격 | 비공개 생성기(여럿, 회차마다 한 계열 보류) | 제약 없음 | 심은 악성 | 생성기 템플릿·시드가 새면 끝. 비밀은 `37-research`에만 | 출제 엔지니어 시간 |
| 4. 레드팀 트랙 | 현재 챔피언을 피하는 무해화 악성 스킬 제출, 결정적 행동 검사로 표지 도달 확인 [추론] | 미정 | 심은 악성(보류 계열) | 이중 용도라 비공개 | 바운티. 공개된 악성 스킬 바운티는 아직 없다 ([Socket](https://socket.dev/glossary/bug-bounty-program.md)) [2차] |
| 5. 야생 이식 + 사후 채점 | 연구용 데이터셋 무해화 이식, 회차 뒤 ClawHub 차단 항목 | 적다. 예시 계산: 하루 약 440개 × 약 0.3% ≈ 하루 1.3개 [추론, 검증된 수율 아님]. 실제 수율은 원천별로 중복을 뺀, 사람 확인 양성 수로 기록한다 | 야생 이식(따로 보고), 정상층 정정 | 사후 목록 공개. 이미 봉인된 출력으로 채점하므로 누출 아님 | 냉각 기간만큼 채점 지연 |
| 6. 고객 카탈로그 | 기업 내부 스킬 카탈로그, 게시자의 게시 전 검사 [추론] | 0 (파일럿 없음) | 실제 분포 조각(따로 보고) | 고객 비공개 데이터 | 파일럿 영업 |

기저율 때문에 점수는 3겹이 떠받친다. 진짜 악성은 예시 계산으로도 하루 1개 남짓이라 마이너를 가를 수 없다 ([task_supply §5](<../research_notes/스킬 검사 서브넷 타당성 연구/task_supply.md>)) [추론]. 다른 서브넷도 같은 구조다. Gradients는 실제 보류 손실 0.7과 합성 손실 0.3을 섞는다 ([arXiv 2506.07940](https://arxiv.org/html/2506.07940)) [확인]. VirusTotal에 들어오는 표본도 절반이 정상이고, 새 표본의 53%는 처음에 탐지 0건이다 ([arXiv 2210.15973](https://ar5iv.labs.arxiv.org/html/2210.15973)) [확인]. 실제 흐름은 대부분 정상이고 라벨이 늦게 온다.

## 4. 새 과제를 계속 찾는 순환 (이 장의 중심)

과제가 낡는 길은 둘이다. 마이너가 우리 생성기의 버릇을 외우거나, 세상에 새 수법이 나왔는데 시험지에 없는 경우다. 아래 다섯 고리는 둘 다를 막으려는 출제 설계다. 담당은 역할 이름이고 사람 배정은 아직 없으므로, 돌아간다는 증거가 아니다. 주기·담당·지표는 모두 우리 제안이다 [추론].

| 고리 | 입력 | 주기 | 담당 | 산출물 | 측정 지표 |
|---|---|---|---|---|---|
| (a) 기법 감시 → 새 생성기 계열 | 벤더 연구 블로그(Socket, Koi, StepSecurity, Endor, Straiker, Manifold, Pluto, Check Point). 야생 파동 뒤 보통 0–5일, 웜 파동은 당일 [확인, 사례 기준] → OSV/GHSA MAL 기록 → 레지스트리 삭제 목록 → arXiv cs.CR → OWASP | 매일 분류, 주 1회 채택 결정. 새 계열 제작 1–3일 + 정상 운반체 검증 1–2일 → 벤더 글 뒤 **약 1주** [추론, 미측정] | 출제 담당 | 비공개 생성기 계열 1개. 다음 회차의 **보류 계열**로 먼저 쓴다(마이너가 본 적 없음) | 벤더 글 → 채점 가능까지 걸린 날; 분기당 새 계열 수; 새 계열에서 챔피언 재현율 |
| (b) 오탐 이의 제기·벤더 예외 → FP 유도 표본 규칙 | ClawHub·skills.sh의 공개 오탐 이슈, 벤더 예외 목록, 우리 기준선 오탐 | 주 1회 | 정상층 담당 | "이런 특징을 가진 **새** 항목을 뽑는다"는 규칙(항목 자체는 쓰지 않는다) | 규칙별 하루 수율; FP 유도층을 채우는 날 수; 뽑힌 항목 중 실제로 검사기 1개 이상을 넘어뜨린 비율 |
| (c) 레드팀 트랙 | 참가자가 낸 무해화 회피 스킬 | 회차마다. 테스트넷(P4) 레드팀 주간(관문 G7)부터 | 레드팀 운영 + 결정적 행동 검사 | 확인된 회피 항목 → 다음 회차 심은 항목(비공개) | 회차당 유효 제출 수; 챔피언 회피율; 무효 제출 비율 |
| (d) 레지스트리 차단 → 소급 채점 | 지난 회차에 쓴 실제 항목의 ClawHub 상태(`isMalwareBlocked`, `verdict`, `reasonCodes`) ([ClawHub API](https://docs.openclaw.ai/clawhub/http-api)) [확인] | 주 1회 훑기. 지급용 라벨은 정해 둔 동결 시점에 고정하고, 그 뒤 정정은 대시보드 정정 이력에만 남긴다(동결 시점 미정) | 검증자 운영 | 정상층에서 오염 항목 제거; 봉인된 마이너 출력으로 잰 **사후 확인 양성에서의 탐지율**(전체 야생 재현율이 아니다); 첫 발견 보너스 후보 | 정상층 오염률; 확인된 실제 발견 수; 게시 → 차단 지연(공개 자료 없음) |
| (e) 고객 카탈로그 | 기업 내부 카탈로그, 게시자 게시 전 검사 | 파일럿마다(P2부터) | 파일럿 담당 | 비공개 실제 분포 조각. 점수와 별도로 보고 | 파일럿 수; 조각에서의 FPR; 고객이 바꾼 결정 수 |

**인력 기록 [추론]**: P1부터 누가 수집·출제·검수를 맡고 몇 시간 걸렸는지, 휴가·이탈 때 누가 대신하는지 기록한다. 분기마다 계열 제작 시간, 보류 표본 통과율, 유효 항목 수, 고객이 바꾼 결정 수를 본다.

### 4.1 고리 (a)가 얼마나 빨리 도나: 벤더 글 지연 사례

고리 (a)의 입력이 가장 빠르다. 아래는 노트가 1차 글에서 확인한 사례다. 중앙값이 아니라 일화다 ([task_expansion §9](<../research_notes/스킬 검사 서브넷 타당성 연구/task_expansion.md>)) [확인].

| 사건 | 야생에서 일어난 때 | 글이 나온 때 | 지연 |
|---|---|---|---|
| Mini Shai-Hulud(훅 지속) | 2026-05 파동 | 2026-05-11, 같은 주 | 0–수일 |
| Open VSX 잠복 확장 활성화 | 2026-04-29 | 같은 날 글에 추가 | 당일 |
| evil twin 77개 | 2026-07-26 – 08-01 업로드, 08-03 삭제 | 2026-08-05 | 약 4일(마지막 업로드 기준) |
| 배포 채널 탈취(Cursor 마켓) | 2026-10-29 | 2026-11-14 보도 | 약 16일 |
| Check Point 프로젝트 파일 문제 | 2025년 발견 | 2026-02-25, 조율 공개 뒤 | 수개월 |

OSV·GHSA는 패키지 이름으로 묶이는 것만 다룬다. OSV 스키마 v1.9.3에는 npm, PyPI, VSCode는 있지만 MCP·스킬·n8n 생태계는 없다 ([OSV schema](https://ossf.github.io/osv-schema/)) [확인]. OWASP 목록은 달 단위로 움직인다. Agentic Skills Top 10은 v0.5(2026-06)다 ([OWASP AST10](https://owasp.org/www-project-agentic-skills-top-10/)) [2차]. arXiv는 느리지만 체계적 분류를 준다. 계열 목록을 늘릴 때 쓴다 [추론].

한 바퀴를 따라가 보면 이렇다 [추론, 설명용]. 월요일에 "깨끗한 버전을 여럿 낸 뒤 악성 갱신" 같은 수법 글을 분류한다. 수법을 무해화한 매개변수형 템플릿으로 옮긴다. 표지 파일만 건드리는 행동 검사로 "시도는 남고 해는 없는지" 확인한다. 정상 운반체 수십 개에 얹어 정상 짝과 함께 검증한다. 그다음 회차에서 이 계열을 보류 계열로 쓰고, 출제자 격차(G4)를 이 계열에서 먼저 잰다. 실제 템플릿과 보류 일정은 비공개다([04 9절](04-tasks.md)).

### 4.2 낡은 것 버리기와 주간 달력

순환이 낡은 것을 버리는 일도 한다. 모든 검사기가 잡는 계열은 덜어 낸다. AV-Comparatives는 2026년 3월 시험 10,000건에서 모든 제품이 잡은 항목을 뺐다 ([AV-C](https://av-comparatives.org/tests/malware-protection-test-march-2026/)) [확인]. 우리는 챔피언과 기준선이 모두 상한 근처인 생성기를 **퇴역**시킨다. 퇴역한 생성기의 심은 항목 본문은 그때부터 공개를 검토한다 ([04 9절](04-tasks.md)) [추론]. 퇴역한 계열도 최소 회귀 표본은 시험지에 남긴다 [추론].

주간 달력 제안 [추론]:

| 요일 | 할 일 |
|---|---|
| 월 | (a) 지난주 벤더 글·OSV 기록 분류. (d) 지난 회차 항목 상태 훑기 |
| 화–목 | (a) 채택한 수법으로 생성기 계열 제작. (b) 오탐 규칙 갱신 |
| 금 | 새 계열을 정상 운반체로 검증하고 다음 회차 보류 일정에 넣기. 건강 지표(7절) 기록 |

## 5. 검사 대상 확장 로드맵

스킬 다음 대상을 [task_expansion §11](<../research_notes/스킬 검사 서브넷 타당성 연구/task_expansion.md>) 순위 표로 정했다. 입출력 적합은 "읽기 전용 디렉터리 → 위험도·계열·근거 줄, 최소 쌍 가능" 기준이다. 입력 범위 v0는 항목 하나 = 읽기 전용 디렉터리 하나다. 아래의 버전 쌍(v1→v2)이나 여러 파일로 나눈 행동은 한 항목 디렉터리 안에 함께 넣을 때만 잰다. 같은 배치를 정상 쌍에도 넣어 배치 모양이 답을 흘리지 않게 한다 ([04 과제](04-tasks.md)) [추론, 설계 결정]. 실행 기록 입력은 "입력 v2"로 부른다. 아래 "단계"는 확장 단계이고 개발 단계(P0–P5)와 다르다.

| 단계 | 대상 | 하루 양 | 야생 사례 (2025–26) | 판정 누출 | 입출력 적합 | 구매자 후보 | 메커니즘 |
|---|---|---|---|---|---|---|---|
| 1 (지금) | 스킬 | ClawHub 약 119–142 신규 [확인] + 갱신 약 300 [추론] | ClawHavoc 등 ([02](02-problem.md)) | 높음(판정 API 공개) → 마감 후 게시분만 | 기준 | 레지스트리, 기업, CI (구매자 미확인) | 0번 |
| 2 | 플러그인 + 저장소 에이전트 설정(훅, `.mcp.json`, `.vscode/tasks.json`; AGENTS.md·CLAUDE.md는 운반체·어려운 음성으로만) | 플러그인: 미측정. 지시 파일: 약 2k/일 [추론, 낮은 확신] | 마켓 배포 채널 탈취 1건(29 Oct 2026, 약 11시간, 최대 5,000명) [확인]; Mini Shai-Hulud의 SessionStart 훅 지속(11 May 2026) [확인]; 프로젝트 파일 CVE는 PoC [확인] | 낮음(플러그인별 공개 판정 없음), 저장소 설정은 없음 | **가장 좋음.** 플러그인은 스킬의 상위 집합이다. 같은 입출력, 같은 메커니즘에 **항목 종류로 추가** | Anthropic 디렉터리, Codex·Cursor 기업 정책, CI 관문 | 0번에 추가 |
| 3 | 패키지형 MCP 서버(npm/PyPI/OCI/MCPB) | 공식 레지스트리 시간당 약 60건 이상 [확인] → 하루 약 1,000–1,500건, 그중 코드 있는 것 12–30% → **약 150–400개** [추론] | SmartLoader(Feb 2026), GlassWorm Wave 5(Mar 2026), FakeGit 800개 이상 AI·MCP 사칭 저장소(Jul 2026) [2차]; 마켓 서버 1,672개 중 악성 2개 [확인] | 낮음(`deleted` 상태는 사후) | 패키지형은 좋음. 원격 전용(표본의 68–88%)은 코드가 없어 제외 | 하위 레지스트리(GitHub MCP Registry, Smithery, Glama), MCP 게이트웨이 | **두 번째 메커니즘 후보** |
| 4 | Open VSX AI 도구 확장(틈새만) | 시간당 약 25.6건 [확인, 4시간 표본] → 약 615건/일(신규 + 새 버전) [추론] | 가장 많다: GlassWorm 파동(72개 이상, 잠복 73개), evil twin 77개, MaliciousCorgi 등 [확인/2차] | **사후 높음**(Microsoft RemovedPackages.md, Open VSX 목록, OSV `VSCode`) | 보통. 압축된 큰 JS 번들이라 근거 줄이 어렵고 항목당 LLM 비용이 크다 | Open VSX·Microsoft(자체), Socket 고객, 관리형 레지스트리 고객 | 2번 후보 또는 3단계 안 계열 |
| 흡수 | n8n 커뮤니티 노드 | 약 30개/일 [추론, 매우 거침]. 총 14,944개 [확인] | Endor "n8mare" 9개 패키지(Jan 2026) [확인] | 중간(OSV/GHSA MAL 사후) | 좋음(npm 디렉터리) | 자체 호스팅 관리자 | 3단계의 npm 인접 계열로 흡수 |
| 낮음 | n8n 워크플로 템플릿 | 하루 몇 개 [확인, 부분] | 없음 | 없음 | 보통(JSON 하나), 양성 사례 없음 | n8n | 보류 |
| 제외 | ChatGPT 앱·GPT | 디렉터리 약 380–2,300 [2차] | 없음 | 해당 없음 | **없음**: 코드가 없고 원격 엔드포인트다 | OpenAI 자체 심사 | 하지 않는다 |

근거: 플러그인 구조 ([plugins reference](https://code.claude.com/docs/en/plugins-reference)), 채널 탈취 ([BleepingComputer](https://www.bleepingcomputer.com/news/security/cursor-confirms-security-breach-led-to-malicious-claude-code-extension/)), 훅 지속 ([StepSecurity](https://www.stepsecurity.io/blog/mini-shai-hulud-is-back-a-self-spreading-supply-chain-attack-hits-the-npm-ecosystem)), 프로젝트 파일 CVE ([Check Point](https://research.checkpoint.com/2026/rce-and-api-token-exfiltration-through-claude-code-project-files-cve-2025-59536/)), 지시 파일 수 ([Harbor](https://gethrbr.com/blog/claude-md-agents-md-github-study)) [2차], MCP 레지스트리 ([API 표본](https://registry.modelcontextprotocol.io/v0.1/servers?updated_since=2026-12-01T12:00:00Z&limit=100), [Connor](https://arxiv.org/html/2604.01905)), FakeGit ([THN](https://thehackernews.com/2026/07/fakegit-campaign-uses-7600-github.html)), Open VSX ([API](https://open-vsx.org/api/-/search?sortBy=timestamp&sortOrder=desc&size=100), [Socket](https://socket.dev/blog/73-open-vsx-sleeper-extensions-glassworm), [THN](https://thehackernews.com/2026/08/open-vsx-removes-77-malicious-evil-twin.html), [RemovedPackages](https://github.com/microsoft/vsmarketplace/blob/main/RemovedPackages.md)), n8n ([npm 검색](https://registry.npmjs.org/-/v1/search?text=keywords:n8n-community-node-package&size=1), [Endor](https://www.endorlabs.com/learn/n8mare-on-auth-street-supply-chain-attack-targets-n8n-ecosystem), [템플릿 API](https://api.n8n.io/api/templates/search?page=1&rows=30&sort=createdAt:desc)), ChatGPT 앱 ([OpenAI](https://openai.com/index/developers-can-now-submit-apps-to-chatgpt/)).

단계별로 무엇이 새로 생기나 [추론]:

| 단계 | 새 계열 후보 | 최소 쌍 모양 | 넘어가는 조건 (제안) |
|---|---|---|---|
| 2 | SessionStart·PreToolUse 훅, 상주 monitor(백그라운드 셸), `bin/` PATH 가로채기, URL로 받는 MCP 번들, 훅에 넘겨지는 민감한 사용자 설정 ([plugins reference](https://code.claude.com/docs/en/plugins-reference)) | 정상 플러그인에 훅·monitor·`.mcp.json` 항목 하나만 더하거나 바꾼다. 정상 포매터 훅 대 받아 온 스크립트를 돌리는 훅 | 스킬의 G1–G4 통과만으로는 부족하다. 플러그인·훅 대상 자체에서 권리, 순수 신규 수율(지금 미측정), 검수비, 검사기 입출력, 소비자 수요를 따로 입증한다 |
| 3 | Connor의 MCP 수법 10개 × 목표 6개 ([arXiv 2604.01905](https://arxiv.org/html/2604.01905)) [확인]: 도구 설명 오염, 러그풀(v1→v2), 그림자 도구 등 | 정상 핸들러 + 유출 호출 하나, 오염된 도구 설명, v1→v2 차분 | 레지스트리 하루 전체를 커서로 훑어 실제 일일 양을 확정. 2단계와 같은 다섯 가지를 MCP에서 입증한 뒤 두 번째 메커니즘을 쓸지 결정(6절) |
| 4 | 확장팩·의존성으로 옮겨 가는 설치, 깨끗한 버전 뒤 악성 갱신, `activate()`에 끼운 로더 | 정상 확장 + 로더 하나, 깨끗한 버전 → 악성 버전 쌍 | AI 도구 하위 집합만. Microsoft Marketplace는 쓰지 않는다(9절). 시장이 붐비므로 벤치마크 제공자 위치일 때만 |

MCP 쪽 기존 검사기도 약하다. 8개 검사기의 수동 검증 정밀도는 평균 45.53%, CVE 기반 재현율은 24.17%였다. FPR은 보고되지 않았다 ([arXiv 2607.11086](https://arxiv.org/html/2607.11086v1)) [확인]. 같은 "낮은 FPR에서 계열별로 잰다"는 빈틈이 3단계에도 있다는 뜻이다 [추론].

## 6. 메커니즘 사실과 설계 선택

| 사실 | 값 | 근거 |
|---|---|---|
| 서브넷당 메커니즘 하드 상한 | 16 (`MAX_MECHANISM_COUNT_PER_SUBNET`) | [확인, 소스] [`pallets/subtensor/src/subnets/mechanism.rs`](../ref/subtensor/pallets/subtensor/src/subnets/mechanism.rs) 32행 (subtensor a68c6e8c6) |
| 기본 전역 상한 | 2 (`DefaultMaxMechanismCount`). 루트만 올릴 수 있다 | [확인, 소스] [`pallets/subtensor/src/lib.rs`](../ref/subtensor/pallets/subtensor/src/lib.rs) 3951행 |
| 기본 메커니즘 수 | 1 (`DefaultMechanismCount`) | [확인, 소스] 같은 파일 3945행 |
| UID | 마이너·검증자는 UID 하나로 모든 메커니즘에 참가한다. 다시 등록하지 않는다 | [확인] [bittensor 문서](https://www.bittensor.com/llms.mdx/docs/guides/mechanisms/content.md) |
| 용량 | `max_uids × 메커니즘 수 ≤ 256`(Yuma) → 둘이면 128 UID | [확인, 소스] `mechanism.rs` 511–531행 `ensure_max_uids_over_all_mechanisms`, 런타임 `SubtensorInitialMaxAllowedUids = 256` |
| 변경 한도 | 메커니즘 수와 보상 분할을 각각 7,200블록(약 하루)에 한 번. 소유자가 직접 서명 | [확인, 소스] `lib.rs` 3960–3970행; [task_expansion §10](<../research_notes/스킬 검사 서브넷 타당성 연구/task_expansion.md>) |
| 온체인 현재 값 | `MaxMechanismCount`가 지금 2인지 **조회하지 않았다** | — |

설계 선택은 둘이다 [추론]. 첫째, 메커니즘 0 = 스킬 + 플러그인 + 저장소 설정, 메커니즘 1 = 패키지형 MCP 서버. 흐름마다 가중치와 보상 몫이 따로 생기지만, 마이너 자리가 128로 준다. 둘째, 메커니즘 없이 한 가중치 벡터로 흐름을 섞는다. 단순하고 256 UID를 지키지만, 흐름 사이 잡음이 섞인다. 셋 이상은 루트(거버넌스) 결정이 필요하므로 계획에 넣지 않는다. 메커니즘을 더하기 전에 온체인 `MaxMechanismCount`와 두 메커니즘일 때의 UID 용량을 조회하고, 새 대상의 권리·신선 수율·검수비·입출력·소비자 수요가 입증됐는지 본다.

## 7. 쓸모가 곧 마케팅이 되는 산출물

| 산출물 | 누가 쓰나 | 주기 | 전제 |
|---|---|---|---|
| 회차별 평가 보고서(계열별 재현율 + 관측 FPR, 한 줄 순위 없음) | 레지스트리, 기업 보안팀, 검사기 업체 | 회차마다, 사전 통지 기간 뒤(P1은 1–2주 회차 둘). 사이 주에는 방법론·해설 글을 내고 따로 센다 [추론] | 공개 전 도구 저자 사전 통지 |
| 해시 색인 자체 권고 피드(기본 채널) | CI·설치 전 도구, 레지스트리 | 레지스트리 비공개 신고 → 근거 확인 → 위험도·조치 상태에 맞춘 조율 공개. 아직 설치 가능한 항목의 재현 가능한 악용 세부는 공개하지 않는다 [추론] | OpenSSF처럼 신뢰 생산자 경로와 철회 폴더를 둔다 ([OpenSSF](https://raw.githubusercontent.com/ossf/malicious-packages/main/README.md)) [확인]. OSV에는 아직 스킬·MCP 생태계가 없다 ([OSV schema](https://ossf.github.io/osv-schema/)) [확인]. OSV 기록은 지원되는 생태계·식별자(npm, PyPI 등)일 때만 낸다 [추론] |
| 챔피언 검사기를 무료 CLI / GitHub Action으로 | 개발자, CI | 왕좌 교체 때 | 공개 시점은 사용자 결정 대기(권고: 왕좌에서 내려온 뒤) ([DESIGN_KO](../design/DESIGN_KO.md) §7-3). CI 차단 정책·타임아웃 동작은 CI 파일럿에서 검증한 뒤 범위를 쓴다 |
| 레지스트리 연동 파일럿 | ClawHub, skills.sh, MCP 하위 레지스트리 | P2 | MCP 공식 레지스트리는 심사를 하위 레지스트리에 맡긴다고 밝혔다 ([moderation policy](https://modelcontextprotocol.io/registry/moderation-policy)) [확인]. 다만 레지스트리는 보통 이름난 업체와 제휴한다 [추론] |

레지스트리 제휴의 선례는 이름난 업체 쪽이다. OpenClaw는 VirusTotal과 제휴했다가 v0.26.0(2026-11-12)에서 VT 검사를 폐지했다 ([v0.26.0](https://github.com/openclaw/clawhub/releases/tag/v0.26.0)) [확인]. 그래서 익명 마이너 판정을 바로 꽂기보다 **독립 측정·벤치마크 제품을 먼저** 내는 것이 맞다 ([task_expansion §8](<../research_notes/스킬 검사 서브넷 타당성 연구/task_expansion.md>)) [추론]. 이 산출물을 어떻게 알릴지는 [10 마케팅](10-marketing.md)에 있다.

## 8. 과제 건강 지표 (대시보드 후보)

| 지표 | 정의 | 지금 값 | 경보 기준 (제안) [추론] | 관련 |
|---|---|---|---|---|
| 신선도 지연 | 항목 게시 → 채점까지 걸린 날 | 없음(P0 전) | 회차 길이를 넘음 | 2절 |
| 원천별 적격 수율 | 원천별, 권리 확인·중복 제거·라벨 검수 뒤 남은 항목 수와 사람 확인 양성 수 | 없음(P1 전) | FP 유도층이 7일 회차 150/일(14일 75/일)에 못 미침 → 회차 연장 또는 지급 평가 보류 | 2·3절 |
| 층별 하루 공급 | 마감 후 게시된 후보 수, 층별 | ClawHub 신규 약 119–142/일 [확인], FP 유도 약 50/일 [추론] | FP 유도층을 채우는 날 > 회차 길이 | 2·3절 |
| 정상층 오염률 | 무작위 정상 중 나중에 악성으로 확인된 수 | 1,050개당 1–6개 예상 [추론] | FPR 1% 예산(약 10.5건)의 절반 초과 | G6, [03 4.1](03-feasibility.md) |
| 계열 커버리지 | 계열별 야생 사례 유무 / 심은 것만 | 8계열 중 F6만 심은 것만(조사 범위에서 야생 사례를 확인하지 못함) [확인, 검색 범위] | 야생 사례 없는 계열이 늘어남 | 1절 ② |
| 출제자 격차 | 심은 항목 점수 − 보류 생성기·야생 항목 점수 | 없음(P0 전) | 격차가 G1에서 정한 목표 초과 | G4 |
| 퇴역 생성기 수 | 모두 잡혀서 뺀 생성기 수 / 새로 넣은 수 | 0 | 넣는 수 < 빼는 수가 두 회차 연속 | 4절 (a) |
| 확인된 실제 발견 수 | 마이너가 먼저 걸렀고 나중에 차단·사람 확인된 실제 항목(사후 확인 양성에서의 탐지율의 분자) | 0 | (경보 없음, 보고용) | 4절 (d) |
| 출제·검수 인력 | 역할별 담당자, 주당 시간, 대체 담당 유무 | 배정 없음 | 대체 담당 없는 역할이 생김 | 4절 |

## 9. 공급을 죽일 수 있는 것

| 위협 | 지금 신호 | 대응 [추론] |
|---|---|---|
| ClawHub 신규 감소 | 주간 신규가 정점 대비 약 70% 감소 [2차] ([ClawHub Trends](https://clawhubtrends.com/)) | 버전 갱신, skills.sh·GitHub, 벤더 릴리스, 확장 2단계 대상으로 다변화. 수율은 원천별로 실측 |
| API 약관 변경·폐쇄 | ClawHub AUP는 남의 스킬 재게시와 한도 회피 자동화를 금지 [확인] ([AUP](https://docs.openclaw.ai/clawhub/acceptable-usage)). skills.sh API는 인증이 필요하고 무인증 호출은 401 [확인] ([skills.sh API](https://www.skills.sh/docs/api)). MCP 레지스트리 API에는 데이터 라이선스가 명시되지 않음 [확인] | 시험지를 공개 배포하지 않는다. 한도를 지킨다. 원천마다 대체 원천을 둔다 |
| VS Code Marketplace 약관 | "harvesting … 'spidering' or 'scraping' … is prohibited" [확인] ([약관](https://www.nuget.org/policies/Terms)) | 확장은 Open VSX만 쓴다. Open VSX 약관은 아직 못 읽었다 |
| 디렉터리 접수 중단 | PulseMCP가 2026-10-31에 신규 접수를 멈췄다는 보도 [2차] ([Apideck](https://www.apideck.com/blog/mcp-server-directories)) | 공식 레지스트리 `updated_since`를 주 원천으로 |
| 원천 하나의 판정 공개 | 레지스트리가 판정을 API로 공개 [확인] | 마감 후 게시분만, 채점 중 네트워크 차단 |

## 확인하지 못한 것

- 스킬 외 어떤 마켓에서도 플러그인 하루 게시 수를 찾지 못했다. 훅을 커밋한 저장소 수와 속도도 없다.
- MCP 하루 양은 짧은 표본에서 나왔다. 레지스트리가 이름순이라 하루 전체를 커서로 훑어야 확정된다. 신규 서버와 새 버전도 나누지 않았다.
- ClawHub 하루 440개는 한 오전 표본의 외삽이다. GitHub 신규 SKILL.md 유입 속도, 회차당 FP 유도 항목의 실제 수율은 재지 않았다. 원천을 합쳐 FP 유도층이 채워지는지는 가설이다. 야생 양성 하루 1.3개도 예시 계산이다.
- "새 수법 → 채점 가능 약 1주"는 추정이다. 야생 첫 발견 → 벤더 글 지연의 중앙값도 재지 않았다(사례만 있다).
- 플러그인·훅·지시 파일·IDE 확장 검사기의 정밀도·재현율·FPR 벤치마크는 없다. MCP만 하나 있다.
- Open VSX, Smithery, Glama, n8n 템플릿의 약관은 읽지 않았다.
- 온체인 `MaxMechanismCount` 현재 값은 조회하지 않았다. 소스 기본값(2)만 확인했다.
- ClawHub 차단 상태가 게시 뒤 얼마 만에 바뀌는지 공개 자료가 없다. 소급 채점의 냉각 기간을 정하지 못한다.
- 사람 판정 비용, 출제·검수 인력과 시간, 레드팀 트랙의 실제 제출량은 없다. 지급용 라벨 동결 시점도 정하지 않았다.
- **돈을 내겠다는 구매자는 한 곳도 확인되지 않았다.** 어느 단계의 구매자 후보도 확인된 것이 아니다.

## 더 읽기

- [task_expansion 노트 (영어, 이 장의 주 원천)](<../research_notes/스킬 검사 서브넷 타당성 연구/task_expansion.md>) — §1–§7 대상별, §9 기법 피드, §10 메커니즘, §11 순위 표
- [task_supply 노트 (영어)](<../research_notes/스킬 검사 서브넷 타당성 연구/task_supply.md>) — 공급 속도, 판정 수요, 혼합 채점
- [보고서 2.2 공급, 2.4 누출, 6절 공급 여섯 겹](<../reports/스킬 검사 서브넷 타당성 연구.md>)
- [DESIGN_KO](../design/DESIGN_KO.md) §4 시험지 데이터, §7 사용자 결정
- [03 가능성](03-feasibility.md) 3절 회차 길이 · [04 과제](04-tasks.md) 층·계열·공개 경계 · [08 위험](08-risks.md)
