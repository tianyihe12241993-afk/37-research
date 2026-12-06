# V — SN61 RedTeam과 우리 흐름의 겹침, 그리고 다른 서브넷의 메커니즘 유형 (2026-12-01)

사실만 적는다. 설계 제안은 하지 않는다. 등급: **[코드]** = 로컬 클론에서 내가 이번에 직접 읽음(경로:줄), **[노트]** = 우리 로컬 노트에 적힌 사실(노트 날짜 표시, 그 뒤 바뀌었을 수 있음), **[추론]** = 내가 읽은 것에서 도출, **[미확인]** = 못 찾음.

입력:
- SN61: `/home/dev/work/sn61-redteam/ORIENTATION.md`(11-23 작성), `STATE.md` 상단(11-30 18:10Z까지), `codemap/MINER.md`(11-23), 메모리 `sn61-*.md`. 코드는 로컬 클론만 읽음(새로 fetch하지 않음): `RedTeam` origin/main `8fa06fa4`(커밋 11-28, FETCH_HEAD 11-30), `bot-virus-challenge` origin/main `ea26f80`(11-26), `validator` `f0b4a36`(10-13), `rest-scoring-api` `e061a47`.
- 우리: `presentations/2026-12-01-subnet-flow/slides/{flow,miner,strata,score,guard,phases}.html`, `design/DESIGN_KO.md`, `bundle/04-tasks.md`, `bundle/05-why-bittensor.md`, `bundle/07-dev-flow.md`, `37/docs/*`.
- 다른 서브넷: 메모리 `sn*-index.md`, `notes/E_recent_subnets_20261201.md`(이하 E), `notes/F_competition_map_20261201.md`(이하 F), `notes/L_design_refs_20261201.md`(이하 L).

---

## 1. SN61 흐름, 단계별

### 1.0 지금 무엇이 활성인가
- RedTeam origin/main `4.12.0`(11-28)의 `src/redteam_core/challenge_pool/active_challenges.yaml`: **bot_virus_v2 가중치 0.6**(이미지 `rest-bv-challenge:2.0.0`, 수락 최저 0.6, `max_unique_commits: 10`, 유사도 상한 0.6) + **bex_tracer_v1 0.4**(수락 최저 0.8, unique 10, 유사도 상한 0.6). ADA는 `d1f42e6b refactor: remove ada_detection submodule`로 빠짐 [코드]. 이 커밋이 검증자에 배포됐는지는 [미확인]. 11-30 대시보드에 bot_virus_v2 수락 5건이 보였다 [노트 STATE 11-30 15:30Z].
- SN61은 여러 "챌린지"를 돌려 왔다. 문서 폴더 기준: 탐지 쪽 ab_sniffer(자동화 프레임워크 탐지), ada_detection(안티디텍트 브라우저 탐지), bex_tracer(확장 프로그램 탐지), flowradar(VPN 트래픽 분류, `train.py`+`submissions.py`), dev/historical_fingerprinter; 회피 쪽 bot_virus, humanize_behaviour(사람처럼 보이는 봇) [코드 `RedTeam` origin/main `docs/challenges/*`]. 즉 SN61 안에는 **탐지기 과제와 회피기 과제가 둘 다** 있다. 단, 각 과제의 상대는 운영자가 고정한 쪽(운영자 봇 러너, 운영자 비공개 탐지기)이다. 서로 다른 마이너의 탐지기와 회피기를 맞붙이는 코드는 찾지 못했다 [미확인, 아래 4절].

### 1.1 제출물
- **형식**: Docker Hub **비공개** 이미지. 이미지는 FastAPI `/solve`를 띄워 `commit_files`(소스 파일 목록)를 돌려준다. BV2는 `src/commit/bot.py`(≤2,000줄, Ruff 통과, `run_bot(url)->bool`) + `src/commit/Dockerfile`(≤500줄, apt만, 단일 스테이지, 허용된 베이스만) 정확히 2개. "The platform builds the Dockerfile from this same content." [코드 `RedTeam` origin/main `docs/challenges/bot_virus/v2.md` "Submission contract", "Local /solve check"]. ADA-3은 JS 탐지기 6개(각 ≤500줄, ESLint) [코드 `docs/challenges/ada_detection/v3.md`]. BEX는 그룹별 `<group>.js`(≤750줄, 262,144 B) [코드 `docs/challenges/bex_tracer/v1.md`].
- → 운영자는 **소스를 받아** 자기 인프라에서 빌드·실행한다. 이미지 자체가 블랙박스로 도는 구조가 아니다 [추론, 위 문서 문장].
- 마이너는 Docker Hub PAT를 운영자 스토리지 API(`storage-api.theredteam.io/miner/docker-info`)에 등록하고, 저장소가 공개면 마이너가 종료한다 [노트 `codemap/MINER.md` §1 3–4번, 11-23].
- 등록비만 있고 업로드 요금은 없다. 등록 소각 0.02857 τ(11-23) [노트 ORIENTATION §4]; 11-30에는 ~0.19 τ로 인용 [노트 STATE 11-30].

### 1.2 커밋/공개
- 커밋 평문 `challenge---<docker_hub_id>@sha256` 를 Fernet으로 암호화해 **axon `Commit` synapse**로 내놓는다(체인 커밋 아님) [노트 ORIENTATION §1d, `protocol.py:24-37`].
- 검증자는 모든 axon에 질의해 암호문과 키를 받고, 암호문이 바뀌면 `commit_timestamp=time.time()`인 새 커밋 객체를 만든다 [코드 `validator/src/validator/_core.py:584-599`]. 키가 있고 `is_commit_on_time`(커밋 후 24h 경과)일 때만 복호화한다 [코드 `_core.py:602-612`; `RedTeam/.../config/main.py:118-128`, origin/main에서도 24h].
- 비활성 챌린지 커밋은 버린다 [코드 `_core.py:573-575`]. 마이너 쪽에도 24h 후 키 공개 타이머가 있어 "24h 시계 2개" [노트 ORIENTATION §1d].
- 같은 docker_hub_id는 한 번만 채점, 이미 채점된 id는 재채점 안 함 [노트 ORIENTATION §2.2, `_core.py:646`].
- 미출시 마이너 브랜치는 axon 공개 방식을 Core API `/commits/submit` 전송으로 바꾸는 중 [노트 ORIENTATION §1d, 11-23].

### 1.3 채점 위치
- **중앙 채점.** 검증자 설정 `USE_CENTRALIZED_SCORING` 기본 `True` [코드 `validator/.../config/validator.py:29-32`]. 운영자의 `rest-scoring-api`가 새로 공개된 커밋을 commit_timestamp 순으로 3개씩 배치 채점한다 [노트 ORIENTATION §2, `rest-scoring-api/src/api/__main__.py:387-463`].
- 검증자는 매일 UTC `SCORING_HOUR`(14시) 이후 1회 스토리지 API에서 결과를 받아 자기 ChallengeManager에 반영하고, 1200 s 루프로 set_weights [노트 ORIENTATION §2.3–2.4; 코드 `_core.py:262,321` 시각 조건 확인].
- BV2 채점 인프라는 비공개: "The evaluation infrastructure is private. Miners cannot run it locally." [코드 `bot_virus/v2.md` "Evaluation flow"]. 채점 = 비공개 anti-bot 스코어러가 매긴 1세션 점수 [노트 ORIENTATION §1b].

### 1.4 숨긴 과제
- BV2: 과제 페이지 동작(3구석 클릭 → 16자 이상 입력 → submit)은 **공개**, 연습 페이지도 공개 [코드 `v2.md`]. 숨긴 것은 **판정기**(비공개 anti-bot 탐지)다 [노트 ORIENTATION §1b].
- BEX: 공개된 확장 89개 풀에서 라운드마다 비밀 부분집합 12개를 켜고, 6라운드 [코드 `bex_tracer/v1.md` "Current defaults"].
- ADA-3(지금 제거됨): 운영자 봇 러너가 안티디텍트 브라우저 5종 × headed/headless를 돌리고 사람 세션을 섞음 [코드 `ada_detection/v3.md`; 노트 `sn61-index.md` 09-24: 23 tasks].
- 회차마다 실제 세계 데이터를 새로 모아 시험지를 만드는 구조는 아니다. 챌린지 버전이 바뀔 때(v1→v2) 환경이 바뀐다 [추론, 위 문서들].

### 1.5 사전 검증(무효 판정) — LLM 코드 리뷰
- BV2 흐름 4단계: "The submission passes validation. A failed validation sets the status to `Invalid` and stops scoring." [코드 `v2.md`]. 규칙: 난독화·`eval`·런타임 다운로드 금지, 샌드박스 약화·브라우저 API 위조 금지, Dockerfile 출처 제한 [코드 `v2.md` "Bot behaviour rules", "Dockerfile rules"].
- 검증은 컨트롤러가 비공개 내부 서비스 `{INTERNAL_SERVICES.API_URL}/check/challenge/<type>/`에 보내고, `is_valid=False`면 유사도 1.0을 강제해 0점 [노트 `sn61-bv2-integrity-is-code-review.md` 11-30]. 대시보드 note 분류 INTEGRITY / FORMAT / OBFUSCATION / PROMPT_INJECTION; 830행 중 INTEGRITY 325 [노트 STATE 11-30 01:32Z]. 이것이 LLM 리뷰라는 결론은 네 출처가 일치한 [노트] 수준이고, 서비스는 비공개라 직접 본 적은 없다.

### 1.6 수락 기준과 점수
- 매니저(BV): `score` = scoring_logs 최대 raw, `penalty` = comparison_logs 최대 유사도(없으면 0.0). **수락 = 0 ≤ penalty < 0.6 AND score ≥ min_score(yaml 0.6)** [코드 `bot-virus-challenge` origin/main `src/bv_challenge/challenge_manager.py:57-81`, `:26-32`]. (11-23 bt-2의 `min_score=0.85` 하드코딩은 origin/main에서 yaml 읽기로 바뀜 [코드 `:32`].)
- 유사도로 점수 감액: penalty 0.4 미만 그대로, 0.4–1.0 감액 [코드 `:83-86`, `_adjust_score_by_similarity` `:197`; 구간 값은 노트 ORIENTATION §3a].
- best_commit은 sticky: 엄밀히 초과하거나 1.0일 때만 교체 [노트 ORIENTATION §3a, `redteam_core/validator/models.py:294-317`].
- ADA-3(참고): 사람 세션 오탐 1건이면 최종 0, headless 놓치면 0, 충돌은 10% 크레딧 [코드 `ada_detection/v3.md` "Scoring"].

### 1.7 유사도/복사 검사
- 비교 기준 = **그 패스 이전에 수락된 모든 커밋**(+BV는 운영자 baseline 스크립트) [노트 ORIENTATION §2, §1b]. `/compare/all` 최대 유사도 ≥ 0.6이면 채점 자체를 건너뜀 [노트 ORIENTATION §2]. 판정은 비공개 서비스 `/compare`, `/compare/all`, `/compare/same-score` [노트 ORIENTATION §2].
- ADA 시절 대시보드 근거 열을 보면 유사도는 "파일별 기법 겹침"을 산문 이유와 함께 매기는 **LLM 판정**; 먼저 낸 쪽이 그 기법을 갖는다 [노트 `sn61-validation-and-similarity-are-llm-judged.md`, 09-23]. 문서 표현: "100% similarity = zero score. Similarity score above 0.6 will result in rejection." [코드 `ada_detection/v3.md` "Plagiarism Policy"].
- 동일 주체 제외: 같은 IP·겹치는 coldkey·같은 Docker username이면 한 주체, 챌린지마다 최고 UID 하나만 보상 [노트 ORIENTATION §3b, `miner_manager.py:83-175`; origin/main에도 `exclude_same_miner` 있음 코드 확인].

### 1.8 보상 분배
- 챌린지 안: 0이 아닌 점수에 **softmax(score/0.2)** [코드 `challenge_manager.py:25,235-254`]. 수락된 커밋 전원이 나눈다(승자독식 아님).
- 챌린지 합산: softmax 결과 × 챌린지 가중치. **수락 커밋이 없는 챌린지의 가중치는 다른 챌린지에 비례 재분배** [코드 `RedTeam` `validator/miner_manager.py:29-81`, origin/main 같은 구조 `:43-76`].
- alpha burn 경로는 주석 처리 [코드 origin/main `miner_manager.py:191-201`] → 소각 없음. 체인 MB 0.00, 9.4 τ/일, 50위 [노트 F Part 1, 12-01].

### 1.9 시간 감쇠
- 채점 후 **10일 평탄**, 10–15일 `1-(진행)^2`, **15일 이후 0** [코드 `challenge_manager.py:21-22,218-231`] × `exp(-0.002·min(d,10))` [코드 `:23-24,209-216`].

### 1.10 피드백
- 운영자 대시보드 `theredteam.io/dashboard/data?challenge=<name>`: 커밋별 점수, note(INTEGRITY 등), 유사도 [노트 ORIENTATION §4, STATE 11-30].
- BV2 점수 피드백은 실패 영역 이름만(session_integrity, mouse_movement, keyboard 등 12개) + hard-fail 코드 5개 + 실행 간 반복이면 cross-run cap [노트 ORIENTATION §1b, `docs/feedback.md`].
- 무효 판정 피드백은 고정 제목(예: "Script is legitimate and follows the challenge rules.", "Submission violates the challenge security rules.") [노트 STATE 11-27/11-30].

### 1.11 거절 비용·주기
- 거절 = 그 docker_hub_id 하루(+24h 공개 대기). 핫키는 안 쓴다(재제출 가능) [노트 ORIENTATION §3c]. 상시 접수, 일 1회 반영 [노트 ORIENTATION §2]. 0점 마이너는 꽉 찬 서브넷에서 먼저 가지치기된다(우리 uid146 11-27→11-30) [노트 STATE 11-30 01:32Z].

---

## 2. 나란히 놓기

### 2.1 단계별 표

| 단계 | SN61 RedTeam | 우리 설계 (12-01) | 판정 |
|---|---|---|---|
| 참가 비용 | 등록 소각만, 업로드 요금 없음 (1.1) | 등록 소각(값 미정, "복사 농장을 막을 등록비" 07 §하이퍼파라미터), 업로드 요금 언급 없음 | 같음 |
| 제출 단위 | Docker 이미지 1개(챌린지당), 다이제스트로 지목 | 컨테이너 이미지 1개, 해시 커밋 (miner 슬라이드, DESIGN §2) | **같음** |
| 이미지 안에 든 것 | `/solve`가 소스 파일을 돌려주고 운영자가 그 소스를 빌드·실행 (1.1) | 이미지 자체가 검사기. 스킬마다 JSON(risk, family, evidence) 출력 | 다름 |
| 봉인과 공개 | Fernet 암호문을 axon synapse로, 24h 뒤 키 공개, 체인 밖 (1.2) | 체인 Commitments `TimelockEncrypted`, drand 펄스로 자동 공개 (flow 슬라이드, 05 §1) | **목적 같음, 수단 다름** |
| 동점·선착 | 먼저 수락된 커밋이 뒤 커밋의 비교 기준; best sticky (1.6–1.7) | 점수가 같으면 먼저 커밋한 쪽 (DESIGN §2) | 비슷 |
| 시험 데이터 | 공개 과제 + 비공개 판정기(BV) / 공개 풀의 비밀 부분집합(BEX). 버전 교체 때만 환경 변경 (1.4) | 커밋 마감 **이후** 게시된 실제 정상 스킬 + 그 위에 심은 최소 쌍 악성, 4층, 보류 생성기, 회차마다 새로 (flow·strata 슬라이드) | 숨김은 같음, 출처·갱신 방식 다름 |
| 마이너가 공식 채점을 직접 돌릴 수 있나 | 불가 ("Miners cannot run it locally") | 시험지는 비공개, 채점식은 공개 코드 `37/src/tamka/scoring/metrics.py` | 시험지 숨김은 같음, 채점식 공개 여부 다름 |
| 실행·채점 위치 | 운영자 중앙 채점 API, 검증자는 하루 1회 결과를 받음 (1.3) | 검증자가 수집·출제·실행·채점 (flow 슬라이드 2–5). 단 "숨긴 시험지를 다른 검증자와 어떻게 나눌지" 미정 (05 확인하지 못한 것) | 설계 의도는 다름; 소유자 단일 검증자가 되면 같아짐 [추론] |
| 실행 환경 | 운영자 네트워크(`redteam_local`), BV 봇은 지정 URL만 접속 | 네트워크 차단, 읽기 전용, 시간·메모리 상한 | 다름 |
| 사전 무효 검사 | 비공개 LLM 코드 리뷰 + Ruff/구조. 실패 = Invalid = 0 (1.5) | 없음. 출력 스키마 위반은 risk 0.0(INVALID_VERDICT), 처리 규칙 미정 (miner 슬라이드) | 다름 |
| 점수 산식 | 비공개 탐지기 점수(BV) / 숨은 정답과의 정확도(BEX, ADA) | 공개 고정식: 무작위 정상층 FPR 1% 임계값에서 계열 macro 재현율 − FP 유도·변형층 벌점 − 계열 하한 벌점, + 근거 줄 F1 10% (score 슬라이드) | 다름 (LLM 없음, 공개식) |
| 오탐 처리 | ADA: 사람 오탐 1건이면 0 (하드 게이트) | 무작위 정상층에서 FPR 1%로 임계값 보정, 별도 층 FPR 5% 초과분 ×2 벌점 | 같은 문제를 다룸, 방식 다름 |
| 수락 기준 | 절대 바: raw ≥ min_score(BV 0.6, BEX 0.8) AND 유사도 < 0.6 | 고정 기준선을 넘은 만큼만 가중치; 왕좌 교체 = 짝 부트스트랩 하한 > 0 | 다름 (절대 바 vs 기준선·왕좌 대비 상대) |
| 복사 방지 | LLM 유사도(수락 코퍼스 대비) 감액·거절 + 동일 주체 제외 (1.7) | 코드 유사도 검사 없음. commit-reveal + 선착 + 교체 마진 (guard 슬라이드, 04 §7) | 다름 |
| 지급 형태 | 챌린지 안 softmax(/0.2)로 수락자 전원 분배, 챌린지 가중치 합산, 빈 챌린지 재분배 (1.8) | 왕좌(챔피언) 방식. "회차별 지급식"은 미정 (04 §5 끝) | 다름 (단 우리 지급식 미정) |
| 시간 감쇠 | 10일 평탄 → 15일 0 (1.9) | 명시 없음 | 다름 |
| 주기 | 상시 접수, 일 1회 반영 | 회차(1–2주, 공급에 묶임 ≈ 9일) | 다름 |
| 피드백 | 공개 대시보드: 커밋별 점수·note·유사도; BV는 실패 영역 이름만 | 계열별 측정 보고서, 회차 뒤 실제 정상 항목 ID와 집계 (04 §9) | 비슷 (커밋별 결과 공개) / 내용 다름 |
| 과제 수 | 여러 챌린지 동시, 가중치 0.6/0.4 | 과제 1개(8계열을 한 점수로) | 다름 |
| 산출물의 쓰임 | 비공개 저장소 강제, 운영자가 코드 보유 | 챔피언 검사기·판정 피드·측정 보고서 공개; 우승 코드 공개 시점 미정(권고: 왕좌에서 내려온 뒤) | 다름 |
| 반대편 트랙 | 회피기 챌린지(bot_virus, humanize)가 따로 있음. 상대는 운영자 탐지기 | 2단계 레드팀 트랙: 레드팀 마이너가 **현재 챔피언**을 피하는 무해화 스킬 제출 (DESIGN §5, 09 §표) | 이름·발상 비슷, 상대가 다름 |

### 2.2 두 흐름을 "같아 보이게" 하는 요소 (정확히)
1. **산출물 = Docker 이미지 1개를 다이제스트로 지목**하고, 그 다이제스트를 **봉인했다가 나중에 공개**한다. (SN61 Fernet+24h, 우리 TimelockEncrypted. 슬라이드 1단계 "이미지 해시를 타임락으로 봉인"과 SN61 1.2가 같은 문장으로 요약된다.)
2. **보안 도메인의 탐지기 과제**: "숨긴 양성을 잡되 정상/사람은 건드리지 마라." SN61 ADA-3("identify … while staying silent on genuine human traffic"), AB Sniffer, BEX, FlowRadar가 이 모양이고, 우리 "FPR 1%에서 계열별 재현율"도 이 모양이다.
3. **운영자가 쥔 숨은 평가**: 마이너는 공식 판정을 로컬에서 돌릴 수 없고 공개 계약·연습 키트로만 맞춘다(SN61 practice page / 우리 연습 키트 P3).
4. **체인에는 커밋과 가중치만**, 실행·채점은 체인 밖 운영 인프라 (SN61 중앙 채점 API / 우리 "체인 위 셋만").
5. **마이너가 출력을 내고 운영자가 고정 계약으로 검사**하는 단일 과제 명세 + 파일·줄 수·시간 상한.
6. **먼저 낸 쪽 우선** 규칙(SN61 선착 기준 코퍼스·sticky best / 우리 동점 시 먼저 커밋).
7. **커밋별 결과를 공개 대시보드/보고서로** 돌려준다.
8. **"레드팀"** 이름과, 탐지기 쪽과 회피 쪽을 한 서브넷에 두는 구성(SN61 챌린지 목록 / 우리 2단계 레드팀 트랙).

반대로 SN61에 있고 우리에 없는 것: LLM 코드 리뷰 게이트, LLM 유사도 게이트, 절대 수락 바, softmax 분산 지급, 10/15일 감쇠, 다중 챌린지 가중치·재분배, 동일 주체 제외, 비공개 Docker 저장소 강제. 우리에 있고 SN61에 없는 것: 마감 후 실제 데이터로 회차마다 새로 짓는 시험지, 최소 쌍·층 구조, FPR 보정 임계값, 공개 결정적 채점식, 짝 부트스트랩 왕좌 교체, 네트워크 차단 블랙박스 실행, 출제자 격차(G4) 감사.

---

## 3. 다른 서브넷의 메커니즘 유형

각 행의 날짜는 근거 노트 날짜다. "SN61에 없는 요소"는 1절 사실과 대조한 것이다.

### 3.1 서브넷별 한 줄

| SN | 마이너가 내는/하는 것 | 검증 방식 | 정답(ground truth)의 출처 | 주기 | 지급 | 근거 |
|---|---|---|---|---|---|---|
| 61 RedTeam | 소스를 돌려주는 비공개 Docker 이미지 | 중앙 비공개 채점 + LLM 무효·유사도 | 운영자 비공개 탐지기/봇 러너 | 상시, 일 1회 반영 | 수락자 softmax, 10–15일 감쇠 | 1절 |
| 62 Ridges | agent.py(≤2 MB), diff 반환; 운영자 프록시 추론을 마이너가 지불 | 결정적 테스트, 모든 검증자가 푼 문제만; LLM 하드코딩 판정 31.8% 거절 | 실제 upstream 수정을 되돌린 과제 | 세트별, 24h당 1업로드, 업로드당 $5 알파×1.1 소각 | 감쇠하는 로열티(리더 대비 +3%), 14일 반감 | F 2A (노트 09-10, 낡음) |
| 15 ORO | .py 1개(<1 MB), 허용 목록 OpenRouter $2/$5 상한 | 과제별 pass/fail + LLM 리더; 검증자 2회 평균 | 레이스마다 이름 바꾼 숨은 90과제 세계 + 모의 쇼퍼 | 일일 레이스, 하위 65% 탈락 | 1위 ~93%, 마진 0.011, 3.5일 반감 | F 2A (노트 11-29) |
| 67 Harnyx | Python 스크립트, 마이너 키로 LLM·검색 과금 | LLM 짝 비교 심판 + LLM 새로움 판정 | 생성된 숨은 과제(2개 벤치), 인용 기준답 | 일일 레이스 | 챔피언 50→25→12.5%, 참가자 stage×novelty | F 2A (노트 11-29) |
| 26 Pocket | 하네스 소스(HF) + 체인 commit-reveal | 결정적 정확 일치 + 증거 재생, 단 실제 채점은 운영자 비공개 JSON | 라운드 ID+마감 블록 해시 시드로 생성 | 2주 라운드 | 승자독식, 동점은 먼저 커밋 | E §2, F 2A (12-01, 코드 읽기) |
| 113 Elo | 에이전트 레이어 아카이브, 체인 커밋 | 결정적, 기준선 대비 짝 속도비 중앙값 | 블록 해시 시드 자체 호스팅 사이트 60과제 | ~12일 | 승자독식, max(2.5%, 3σ) 마진, 리더 몫 7일 감쇠 | E §2 (12-01) |
| 3 Teutonic | 전체 체크포인트 | 왕 대비 짝 CE, 델타 0.0095 | 공개 코퍼스(홀드아웃 없음) | 상시 | 최근 왕 5명 0.20씩, 핫키당 평가 1회 | F 2C (노트 09-21, 낡음) |
| 97 Ingot | FP8 양자화 모델 | 교사 대비 KL + 은닉 상태 거리, 둘 다 왕을 이겨야 | 검증자 자체 프롬프트 데이터셋 | 상시 | 최근 왕 5명 20%씩 5일, 나머지 소각 | sn97-index (10-20, 낡음) |
| 56 Gradients | 학습 코드 GitHub 커밋, 운영자 H100 오프라인 실행 | 결정적 손실 + 짝 부트스트랩; LLM 중복·부정 리뷰 | 운영자 생성 과제, 숨은 홀드아웃 손실 | 주간 토너먼트 R1→보스 | 76.2/19.0/4.8%, 참가비 0.4–0.7 τ | F 2C (노트 11-30) |
| 116 Carbon | 레시피(JAX 그래프 ≤32 KiB), 검증자가 재학습 | 결정적 숨은 시험 클래스(분포 밖) | 운영자 숨은 시험 | 상시 | 챌린지별 왕 1명, 24h마다 반감 | E §2 (11-23) |
| 129 Microtensor | 소형 모델 + 시스템 코드, 마이너가 4090에서 서명 실행 | 결정적 채점, 조정자 GPU 재실행 토큰 일치 | 회전하는 숨은 아레나, 동결 후 라벨 공개 | 아레나별 | 풀별 상위 5명 40/25/15/12/8 | sn129-index, E §2 (11-27) |
| 1 Apex | 대회별 모델·코드 | 운영자 오케스트레이터 점수, 검증자는 중계 | 대회별 운영자 시드 | 라운드 | 대회별 1위, 1% 초과로 교체, 하루 0.1 소각 계수 | sn1-index (10-27/11-09) |
| 5 Hone | 마이너가 솔버 에이전트를 **호스팅**, 숨은 실제 SWE 과제에 답 | 숨은 정답 다이제스트와 결정적 대조, 과제 1회용 | 운영자 숨은 실제 과제 | 상시 | 순위 0.995^r | F 2B (노트 11-24) |
| 24 Ms.Computer | VM 호스팅·샌드박스 서비스(코드 수정 금지, 하드웨어·가동만 경쟁) | 소유자 단일 비공개 검증자, 자격 작업 + 실제 샌드박스 임대 | 실제 임대 사용 + 운영자 자격 시험 | ~25분 가중치, 72분 epoch | 분산 | sn24-index (11-20~11-27) |
| 105 Beam | 대역폭: 실제 파일 전송 | 24h 검증된 업로드 MiB 순위 → 티어; PRISM 이웃 1:1 대결은 배정 비율만 | 실제 트래픽 + 검증 작업 | 24h 창 | 티어 분산, 상위 60이 96% | sn105-index (11-24~12-01) |
| 11 TrajRL | Intel TDX 샌드박스 용량(단위·시간) | 운영자 서명 정산서, 검증자는 산술만 재계산 | 운영자 서비스 기록 | 상시 | 단위·시간 비례 | sn11-index (12-01) |
| 6 Numinous | 타임락 봉인 JSON "진술"(질문별) | 마감 뒤 비공개 백엔드가 뉴스와 대조(LLM 재판정이 결과를 뒤집은 사례) | **지연된 실제 사건** | 일일 질문, 30일 누적 | 상위 25명 credits² 98% | sn6-index (11-24) |
| 41 Almanac | 95%: Polymarket 실거래; 5%: 예측 .py 업로드 | 시장 PnL·거래량 / 예측 시점 시장가 대비 Brier | **실제 시장 결과** | 일 단위 | 분산, PnL ≤ 0은 0 | sn41-index (11-24) |
| 76 Ormas | 실제 고객 코딩 작업의 결과 코드 | 고객 `verify_command` | **실제 고객 정산 USD** | 48h 창 | 정산액 비례 | E §2 (09-20) |
| 35 TTedu | 강사 에이전시(기술 제출 없음) | YouTube 시청 분, 권한 받은 검증자 대조 | **실제 시청** | 72h 창 | 비례, 70% 소각 | E §2 (12-01) |
| 54 Yanez | 합성 얼굴·신원 변형 데이터 | 20%만 사람 채점, 평판 감쇠 | 운영자 사람 채점 | 상시 | 분산(소유자·파트너 65.8%) | sn54-index (09-11, 낡음) |
| 32 ItsAI | 탐지 서비스(80%) + 휴머나이저 모델(20%) | 소유자 평가기 | 운영자 | ? | 휴머나이저 왕 85/10/5 | F 2C (CLAIMED) |
| 23 Trishool | 탈옥 프롬프트 템플릿 | LLM 심판 0/1/2 + 중복 검사 | LLM 판정 | ? | 지금 100% 소각 | F 2B (CLAIMED) |

### 3.2 유형으로 묶기

**A. 절대 바 수락 + 수락자 분산 지급 (상시 접수)** — 예: SN61.
- 특징: 운영자 고정 환경에 대해 바를 넘으면 수락, 수락자끼리 점수로 나눔, 시간이 지나면 소멸.
- 로컬 노트에서 같은 모양을 가진 다른 서브넷은 찾지 못했다. 가장 가까운 것은 순위 곡선으로 나누는 SN5 Hone(0.995^r)이지만 바가 아니라 순위다.

**B. 코드/모델 경쟁, 왕좌(KOTH)·챔피언 상대 평가** — 예: SN113 Elo, SN26 Pocket, SN3 Teutonic, SN97 Ingot, SN116 Carbon, SN56 Gradients, SN1 Apex, SN15 ORO(레이스형), SN62 Ridges(로열티형), SN67 Harnyx.
- SN61에 없는 요소: 현재 왕 대비 **짝지은 상대 비교**와 교체 마진(Elo max(2.5%,3σ), Ingot 1.5%/0.84%, Gradients 짝 부트스트랩); **라운드 경계**와 마감 블록 해시로 과제 시드(Pocket, Elo); 왕 1명 또는 최근 왕 N명에게 몰아주기; 핫키당 평생 1회 같은 소모형 진입(Teutonic, Ingot, Axonry); 참가비/업로드 소각(Gradients 0.4–0.7 τ, Ridges $5); 마이너 부담 추론비(ORO, Ridges, Harnyx); 탈락 토너먼트(ORO 하위 65%, Gradients R1→보스).
- 우리 설계는 이 유형에 속한다(왕좌·짝 부트스트랩·회차).

**C. 상시 서비스 제공 + 운영자 검사·실사용 측정** — 예: SN105 Beam, SN24 Ms.Computer, SN5 Hone(솔버 호스팅), SN103 Terza(유료 탐침, E §2).
- SN61에 없는 요소: 마이너가 **계속 켜 둔 서비스**가 점수 대상(제출물 없음 또는 고정 코드); 처리량·가동률·실제 트래픽이 점수; 매 epoch 갱신되는 가중치; 같은 과제를 여러 번 보는 대신 흐르는 요청을 표본 검사.

**D. 지연된 실제 결과로 채점(예측)** — 예: SN6 Numinous, SN41 Almanac, SN7 Tensorader, SN21 AdTAO(F 2C, CLAIMED).
- SN61에 없는 요소: 제출 시점에 **정답이 아직 존재하지 않음**(운영자도 모름); 봉인 후 세상이 정답을 만든다; 누적 창(30일, 일 단위)에서 점수 합산; 운영자가 시험지를 만들 필요가 없음(단 Numinous는 사건 판정에 LLM 백엔드를 씀).

**E. 실제 고객·사용 결과로 채점** — 예: SN76 Ormas(정산 USD), SN42 CADmind(유료 CAD 작업, F 2B), SN35 TTedu(시청 분).
- SN61에 없는 요소: **구매자/사용자가 판정자**; 정산·사용량 비례 지급; 운영자 숨은 시험지 없음.

**F. 양쪽 대결(공격·방어)** — 예: SN61 자체의 탐지 챌린지와 회피 챌린지(서로 독립, 상대는 운영자), SN32 ItsAI(탐지 80% + 휴머나이저 20%, CLAIMED), SN23 Trishool(탈옥 vs LLM 심판, CLAIMED).
- 로컬 노트에서 **한 마이너의 공격물을 다른 마이너의 방어물에 직접 돌려 서로 점수를 매기는** 서브넷은 확인하지 못했다. 우리 2단계 레드팀 트랙(챔피언을 피하는 무해화 스킬)이 그 모양이다.
- SN61에 없는 요소(그런 서브넷이 있다면): 상대가 운영자 고정물이 아니라 **다른 마이너의 현재 산출물**; 공격 성공이 곧 다음 회차 시험 항목이 되는 순환.

**G. 데이터 생산·기여** — 예: SN54 Yanez(합성 신원 데이터), SN120 Affine(RL 배치, F 2C), SN5 Hone(답이 RLVR 데이터로 팔림).
- SN61에 없는 요소: 산출물이 **데이터 자체**이고 그 데이터가 상품; 사람 채점 표본(Yanez 20%); 기여량·품질 누적.

**H. 연산·용량 제공** — 예: SN11 TrajRL(TDX 단위·시간), SN36 Weir(GPU 임대), SN90 KubeTEE.
- SN61에 없는 요소: 성능 경쟁 대신 **검증된 용량·시간**; 하드웨어 증명(TDX, 행렬 챌린지); 정산서 기반.

**가로지르는 축(유형이 아니라 채점 방식)**: LLM 심판으로 점수를 매기는 곳 — SN67 Harnyx, SN17 404-GEN(VLM 대결), SN38 ChronoLLM, SN121 sundae_bar(30% LLM 루브릭) [F 2A/2C]. 게이트에만 LLM을 쓰는 곳 — SN61, SN62, SN56, SN99, SN118 [F 2A/2C, 3.2]. 우리는 둘 다 없음.

---

## 4. 확인하지 못한 것

- RedTeam 4.12.0(origin/main, ADA 제거·BV 0.6/BEX 0.4)이 지금 검증자에 배포됐는지. Docker Hub `agent-validator` 태그를 이번에 보지 않았다. 로컬 클론도 이번에 fetch하지 않았다(마지막 FETCH_HEAD 11-30).
- `rest-scoring-api` 중앙 채점기와 비공개 `/check`, `/compare` 서비스의 실제 동작. 유사도·무효 판정이 LLM이라는 것은 대시보드 이유 문구·문서·컨트롤러 호출에서 나온 [노트] 결론이고, 서비스 코드는 본 적 없다.
- BV2 비공개 anti-bot 탐지기가 다른 마이너의 탐지 챌린지 제출물(BEX, 예전 ADA)을 쓰는지. 쓰지 않는다는 증거도, 쓴다는 증거도 찾지 못했다.
- SN61 대시보드의 현재(12-01) 수락 수와 분배. 11-30 값만 있다.
- 다른 서브넷 행은 대부분 노트 날짜 기준이다. 낡음 표시: SN62(09-10), SN3(09-21), SN97(10-20), SN54(09-11), SN76(09-20). SN32·SN23·SN21은 CLAIMED만. SN26·SN113은 E 작성 때 워커가 읽은 코드(일부 재확인).
- 마이너끼리 공격·방어를 직접 맞붙이는 서브넷(유형 F의 순수형)은 로컬 노트 범위에서 찾지 못했다. 웹 검색은 하지 않았다.
- 우리 설계의 미정 항목은 비교 대상에서 "미정"으로 두었다: 회차별 지급식(승자독식 여부 포함), 검증자 간 시험지 공유 방식, 무효 출력 처리, 등록비 값, 우승 코드 공개 시점.
