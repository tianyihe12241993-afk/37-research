# AD. "우리 테스트 1등이 내일의 실제 스킬에서도 1등인가" — 외부 평가 방법론 조사 (2026-12-01)

목적: 외부 리뷰어 반론(같은 팀이 모든 테스트를 쓰면 작성 습관이 새고, 실사례 0–2건인 공격 계열은 합성 점수가 전이되지 않을 수 있다;
독립 검토 표본에서 1등이 유지되는지, 몇 건이 필요한지)에 답할 수 있는 Bittensor 밖의 확립된 방법을 모은다.
등급: [확인]=1차 페이지를 직접 읽음 / [검색]=검색 스니펫만 / [추론]=내 계산·해석. 연구 노트일 뿐, 결정 없음.

---

## 1. 시간축(전향적) 평가 — TESSERACT (USENIX Security 2019, 확장판 arXiv 2402.01359)

- 메커니즘: 두 가지 편향을 정의. 공간 편향(test의 malware:goodware 비율이 실제 배치와 다름), 시간 편향(미래 지식이 학습에 섞이는 시간 분할). [확인]
  제약 C1 "학습 객체는 모두 테스트 객체보다 엄격히 시간상 앞서야 한다", C2 각 테스트 슬롯 Δ 안의 객체는 같은 시간창,
  C3 테스트의 악성 비율을 실제 추정치(Android ≈10%)에 맞춤. 지표 AUT = 시간축 성능곡선 아래 면적(0–1). [확인]
- 효과(2019판, 129,728 앱, 2014 학습 → 2015–16 테스트, 악성 월 8–12%): [확인]
  - MaMaDroid(Alg2): 원 논문 F1 "최대 0.99"(10-fold, 악성 86%) → AUT(F1,24m) **0.32**
  - DREBIN(Alg1): AUT **0.58**, DL: AUT **0.64**
  - **순위 역전**: 편향 설정에선 Alg2가 1등으로 보이지만, 편향 제거 후 DL > Alg1 > Alg2(꼴찌). "실전에서 최대 50% 하락". [확인]
- 확장판(259,230 앱, 5년): Drebin/DeepDrebin 10-fold F1 0.85/0.84 → AUT(F1,48m) 0.50/0.49. 2019판의 "DL이 더 견고"
  주장은 "일관되게 성립하지 않음" — 즉 시간축 순위조차 평가 창 길이에 따라 바뀜. [확인]
- Winnow 차용: **동결 시점 T0 이후에 공개된 스킬만으로 만든 전향적 창**을 별도로 두고, 그 창의 양성:악성 비율을 실제 레지스트리
  추정치에 맞춘다(C3). 1등 판정은 내부 셋 1회 점수가 아니라 시간창별 곡선(AUT 유사)으로 본다. [추론]

## 2. 롤링 무오염 벤치마크 — LiveBench / LiveCodeBench / SWE-bench-Live

- LiveBench (arXiv 2406.19314): 문항을 매달 추가·교체, 최근 수학대회·arXiv·뉴스 기반, 객관적 정답으로 자동채점. [확인]
  **새 문항은 한 달 늦게 공개** → 리더보드의 약 1/6은 항상 비공개, 약 6개월이면 전체가 교체. [확인]
  업데이트 간 순위상관 ">0.997"(갱신해도 순위는 거의 안 흔들림), Chatbot Arena와 상관 0.91. [확인]
- LiveCodeBench (arXiv 2403.07974): 문항마다 대회 날짜(공개일)를 붙여, 모델 cutoff 이후 문항만으로 평가하는 시간창. [확인]
  오염 증거: DeepSeek·GPT-4o·Codestral이 2023-08 이후 LeetCode 문항에서 급락, GPT-4o는 공식 cutoff(2023-11)와 일치,
  DS-Base-33B는 5월 문항 Pass@1 ≈60 → 9월 ≈0. HumanEval은 잘하나 LCB는 못하는 모델군 = HumanEval 과적합 의심. [확인]
- SWE-bench-Live (arXiv 2505.23419): 2024-01 이후 생성 이슈만, 1,319 과제/93 저장소, 월간 갱신 "계획". [확인]
  동일 설정(OpenHands+Claude 3.7 Sonnet) Live 19.25% vs Verified 43.20%(2배 이상). 원 SWE-bench 8개 저장소 출신 과제 22.96%
  vs 그 외 18.89% → 익숙한 저장소 과적합 시사. 단 **1위 조합은 Verified 순위와 일치**(절대점수만 반토막). [확인]
- 해석: 정적 점수는 절대값을 크게 과대평가하지만, 1위 순위가 항상 뒤집히는 것은 아니다(LiveBench·SWE-bench-Live). 순위 역전은
  TESSERACT처럼 편향이 특정 후보에게만 유리할 때 일어남. [추론]
- Winnow 차용: 모든 테스트 항목에 **"작성/수집 일자"와 "작성자 ID"를 메타데이터로 의무 기록**, 최신 항목은 한 주기 늦게
  공개(LiveBench식 지연 공개), 일정 주기로 전체 교체. [추론]

## 3. 리더보드 적응적 과적합 — Ladder / Reusable holdout / Kaggle 메타분석

- Blum & Hardt "The Ladder" (ICML 2015, arXiv 1502.04585): [확인]
  - 규칙: 새 제출의 손실이 이전 최고보다 η 이상 좋아졌을 때만 공개하고 η 배수로 반올림, 아니면 이전 최고를 그대로 반복.
    오차 O(log^(1/3)(kn)/n^(1/3)) — Kaggle 방식(√k로 증가) 대비 제출 수 k에 지수적으로 개선.
  - 공격: 무작위 라벨 벡터를 제출해 손실 ≤1/2인 것들의 다수결을 내면 공개 손실을 1/2 − Ω(√(k/n))까지 낮출 수 있음(boosting attack).
  - 파라미터 없는 변형: 대응 t-검정(손실차 표준편차 s/√n)을 넘을 때만 공개, 1/n 반올림. 실제 Kaggle(200팀, 1,785 제출,
    12,000 테스트) 재현 시 순위가 거의 동일, 차이는 top-10 내부뿐, 1위와 유의하게 다른 건 8·9위뿐.
- Dwork 외 reusable holdout / Thresholdout (Science 2015; NeurIPS 2015 arXiv 1506.02629): holdout을 차등프라이버시 메커니즘으로만
  접근 — 학습셋 값과 가까우면 "가깝다"는 1비트만, 아니면 잡음 섞은 값을 반환. 재사용 가능 횟수는 holdout 크기의 대략 제곱으로 증가. [확인: Google 블로그; 잡음 분포·임계값 세부는 [검색]]
- Roelofs 외 2019 (NeurIPS, 120개 Kaggle 대회 메타분석): 공개/비공개 리더보드 비교에서 "큰 과적합 효과 없음", 상위 제출의 효과 크기
  대개 <1% 정확도. 예외는 **non-iid 분할**과 **작은 테스트셋**(비공개 100–209건 대회 등). "적응적 과적합 방어엔 최소 ~10,000건이
  합리적" 제안. 순위 셰이크업은 근소 점수 다수일 때 잡음만으로 생기므로 과적합 신호로 쓰지 않음. [확인]
- Winnow 차용: (a) 마이너에게 돌려주는 피드백을 **유의한 개선일 때만, 반올림해서** 공개(Ladder), (b) 숨은 셋은 크기가 작으므로
  (수백 건 규모) Roelofs의 "작은 셋=위험" 조건에 해당 — 제출 횟수 제한·회전이 필수. Kaggle 결론("과적합 거의 없음")은 iid·대형 셋
  전제라 Winnow에 그대로 옮기면 안 됨. [추론]

## 4. 순위 안정성 — 순위 신뢰구간과 표본 크기

- Chatbot Arena (arXiv 2403.04132): Bradley-Terry 계수에 pivot bootstrap 또는 sandwich(robust) SE로 CI를 내고, 다중비교 보정 CI 사용.
  **모델 순위 = 1 + (자기 CI보다 CI 전체가 위에 있는 모델 수)** → 겹치면 공동 순위. 모델당 평균 ~8K 표. 능동 샘플링으로 같은 정밀도에
  필요한 표 6,800→4,400. [확인]
- Miller "Adding Error Bars to Evals" (arXiv 2411.00640): [확인]
  - 두 모델 비교는 문항 단위 **대응(paired) 차이**로 검정. 문항이 묶여 있으면(같은 지문 등) **군집 SE** — 순진한 SE 대비 최대 3.05배(DROP).
  - 표본크기 n = (z_{α/2}+z_β)²·(ω²+σ_A²/K_A+σ_B²/K_B)/δ². 예시(δ=3pt, α=.05, 검정력 80%, ω²=1/9 가정) → 969문항, "새 평가셋은 1,000문항 이상".
- 이항 계산(Clopper-Pearson, 내 계산) [추론]:
  | 주장 | 필요한 양성(benign) 수 |
  |---|---|
  | "FPR<1%"(단측 95%), FP 0건 관측 | ≥299 (rule of three) |
  | 같은 주장, FP 1 / 2 / 3 / 5 / 10건 | ≥473 / 628 / 773 / 1,049 / 1,693 |
  | 0/100 관측 시 상한 | 2.95% (1% 주장 불가) |
  | 10/1000 관측 시 95% CI | [0.48%, 1.83%] |
  | FPR 1% vs 2% 차이(비대응, 검정력 80%) | 군당 ~2,316 — 대응 설계 필수 |
- 재현율(악성) [추론]: 대응 McNemar 근사, 검정력 80%·α=.05:
  - 재현율 차 10pt, 불일치 쌍 비율 15–20% → 악성 **~120–160건**; 차 5pt, 불일치 10–15% → **~310–470건**; 3pt → ~520건 이상.
  - 계열별: 4/5 관측 시 95% CI [0.28, 0.995], 2/2 → [0.16, 1.0], 17/20 → [0.62, 0.97]. **0–2건 계열은 순위 근거로 통계적으로 무의미.**
- Winnow 차용: 순위는 점수 정렬이 아니라 Arena식 "CI로 구분되는 그룹"으로 발표. 1위가 2위와 대응 검정으로 구분 안 되면 "공동 1위". [추론]

## 5. 보안 제품 시험 표준 — AMTSO / AV-Comparatives / SE Labs / MITRE ATT&CK Evals

- AMTSO Testing Protocol Standard (v1.3, 2019-11; 2018-05 최초 승인): 시험 시작 전 AMTSO 통보 + **상세 시험계획 공개**(일정 포함),
  벤더는 계획 검토·설계 문제 제기 가능하되 시험 방해 금지, 시험 후 벤더 코멘트, AMTSO가 준수 여부 판정 후 추적 시스템에 공개. [확인]
  SE Labs는 2018년 중반 채택, 요지 "할 일을 말하고, 하고, 증명할 준비를 하라". [확인]
- AV-Comparatives Real-World Protection Test: 현재 활성인 실제 악성 URL/익스플로잇(자체 크롤러·수동탐색·외부 연구자), 매달,
  케이스마다 모든 제품에 동시 투입, 기본 설정, 클라우드 허용. FP는 같은 시험 안에서 인기 도메인 ~1,000개 + 클린 앱 ~100개.
  사용자 판단 요구 시 "허용"을 눌러 user-dependent로 별도 집계. [확인; 단 방법론 페이지 날짜가 2015-11이라 현행과 다를 수 있음]
- AV-Comparatives False Alarm Test: **독립 수집된 대표 클린셋**을 스캔·실행. FP 10건까지는 감점 없이 허용, 초과 시 감점.
  2025-09 결과 3건(Kaspersky)부터 85건(Panda)까지 분포. 크랙·키젠 제외, 같은 앱 다중 FP는 1건, 확산도 0 파일 제거, 확산도 5단계 표기. [확인]
  클린셋 출처: 동의한 실사용자(수리점 협력), 배포판, 잡지 DVD, 다운로드 사이트; 지속 갱신; 실제보다 신규·고확산 쪽으로 치우침을 스스로 명시;
  "대부분 FP는 사용자 100명 미만 파일에서" → 무명 소프트웨어를 넣어야 FP가 잡힘. 벤더가 잘 알려진 서명 파일만 쓰자고 압력. [확인]
  2026부터 악성 셋 10,000건 고정(Malware Protection Test). [검색]
- SE Labs: 보호 정확도 + **정상 소프트웨어 정확도(Legitimate Accuracy)** 를 합산한 Total Accuracy Rating(예: 86%/94%/91%). [검색]
- MITRE ATT&CK Evaluations: 공개 위협정보 기반으로 특정 위협그룹을 에뮬레이션하고 기법별 탐지를 공개하되 **점수·순위를 매기지 않음**
  ("제품 비교가 아니다"). 비판: 벤더가 참가비를 내고, 각자 "100%" 승리를 주장. [검색 — MITRE 공식 페이지는 접속 실패]
- Winnow 차용: (a) 시험계획(셋 구성 원칙·크기·일정·채점식)을 **사전 공개**하고 셋 내용은 비공개(AMTSO), (b) 양성셋은 독립 출처·무명
  저확산 스킬 포함, FP 허용치 명시(AV-C), (c) 실사례 0–2건 계열은 MITRE식 **사례별 결과 공개, 점수 미반영**. [추론]

## 6. 독립·비공개 최종평가가 있는 대회 — AIxCC / CGC / Kaggle

- DARPA AIxCC (SoK arXiv 2602.07666): 준결승 42팀 → 결승 7팀. 결승 과제 48개(full 16, delta 32) 중 **8개는 주입 취약점이 없음**
  (음성 대조군), 주입 취약점 63개는 "과거 N-day에서 영감을 받은 수작업 합성 — AI 학습데이터 오염 회피", 소수는 실제 0-day. [확인]
  채점: PoV 1–2, 패치 3–6, SARIF 0.5–1, 번들 −7~+7, 시간 감쇠(마감 직전 제출은 절반), **부정확 제출에 비선형 정확도 승수 감점**
  (정확도 90%는 미미, 50%는 −6%). 무채점 연습 라운드가 최종 환경을 그대로 모사, 팀은 대회 중 시스템 접근 금지(완전 자율). [확인]
  전이 관측치: 7팀 모두 실제 0-day를 ≥1건 발견, 총 25건/10개 OSS 프로젝트. 결승 CRS 전부 오픈소스화 예정(발표 당일 4/7 공개). [확인: SoK / [검색]: DARPA·ARPA-H 발표]
  단 SoK는 합성 점수와 실제 0-day 발견의 상관을 분석하지 않음. [확인]
- DARPA CGC: CQE는 약 130–131개 **사전 미공개** 바이너리, 28팀. 대회 후 상위 13팀 제출물과 과제가 공개됨. [검색]
- Kaggle code competition: 노트북을 숨은 테스트셋에 재실행, 비공개 리더보드는 종료 후 공개, 최종 제출 선택 수 제한. 시계열·예측
  대회는 마감 후 실제 값으로 채점. [검색 — Kaggle 공식 문서 본문은 읽지 못함]
- Winnow 차용: (a) 숨은 셋에 **악성 0개 번들(음성 대조) 비율을 일정하게** 섞기, (b) 합성 악성은 실제 사건(N-day)에서 영감만 받고
  새로 작성, (c) 정확도 승수처럼 오탐에 비선형 벌점, (d) **"전이 관측치"를 별도로 기록** — AIxCC의 실제 0-day처럼, 상위 스캐너를
  공개 레지스트리 신규 스킬에 돌려 실제로 찾은 건수. [추론]

## 7. 작성자 습관 누출과 교차 작성자/교차 데이터셋 일반화

- Gururangan 외 2018 (arXiv 1803.02324): 전제 없이 가설만 보는 분류기가 SNLI 약 67%, MultiNLI 약 53% 정답. 원인은 작성 습관
  ("nobody/no/never"→모순, 목적절→중립). 가설-only로 못 맞힌 Hard 부분집합에서 SNLI 84.7–86.5 → 69.4–72.7, MNLI 72–77 → 55.8–64.4. [확인]
- Geva 외 2019 (EMNLP, arXiv 1908.07898): 작성자 ID를 입력에 넣으면 성능 상승 = 모델이 작성자를 학습. **작성자 분리 분할**에서
  OpenBookQA −12.4~−23.3pt(5개 셋 모두 하락), CommonsenseQA 최대 ~10pt, MNLI ~5pt 하락. 권고: 데이터 수집 중 신규 작성자 성능
  모니터링, **학습 작성자와 테스트 작성자를 분리**. 작성자 수가 많고 분포가 덜 치우친 MNLI에선 효과 작음. [확인]
- Dynabench (arXiv 2104.14337): 사람이 현재 모델이 틀리고 다른 사람은 맞히는 예제를 작성하는 human-and-model-in-the-loop 플랫폼,
  정적 벤치마크 포화 문제 대응. [확인 — 라운드 수·수치는 이 페이지에 없음]
- 보안 ML의 교차 데이터셋 하락:
  - 피싱 URL (arXiv 2411.09813): XGBoost 데이터셋 내 97.1%/99.0% → 교차(D1→D2) **51%**, (D2→D1) **59%**, 병합 학습 91%. [확인]
  - 악성 프롬프트 분류 "When Benchmarks Lie" (arXiv 2602.14161): 17개 데이터셋 leave-one-dataset-out(LODO). 5-fold CV AUC 0.996
    → LODO 0.912(모델별 격차 8.0–16.5pt), 데이터셋별 최대 25.4% 차. 상위 SAE 특징의 28–44%가 데이터셋 지름길. 간접 공격 탐지
    PromptGuard 2 37.3%, LlamaGuard 27.4%(양성 FPR 0.4%, 3.0%). [확인]
  - "Prompt Injection Detection is Regime-Dependent" (arXiv 2605.26999): ID / 주 OOD / hard-negative OOD / 표준 injection OOD 4개
    체제에서 macro-F1 1위가 각각 RoBERTa+IBVS / DeBERTa / **TF-IDF** / Semantic+IBVS로 모두 다름. hard-negative 1위(TF-IDF)는
    TPR@1%FPR에서 최하위. 외부 LLM Guard는 hard-negative에서 TPR@1%=0. [확인]
  - npm 악성 패키지 탐지기 대규모 평가 (arXiv 2603.27549): 6,420 악성/7,288 양성, 11개 도구 16변형; ML 성능 저하는 drift가 아니라
    "악성코드가 단순해져 양성과 구분 불가"(concept convergence) 탓. 교차 데이터셋 수치는 초록에 없음. [확인: 초록만]
- Winnow 차용: **leave-one-author-out(LOAO)** 과 leave-one-source-out 평가를 기본 보고 항목으로, 작성자별 성능 분산을 공개. hard-negative
  (악성처럼 보이는 정상 스킬) 셋을 별도 체제로 두고, 체제마다 1위가 같은지 본다. [추론]

---

## 8. 종합 — "우리 우승자가 전이되는가" 검증 프로토콜 초안 [추론]

원칙: 숨은 셋 1등이 (1) 다른 작성자, (2) 이후 시점, (3) 실제 분포에서도 CI상 1등 그룹에 남는지를 **사전 등록된 규칙**으로 판정.

| 단계 | 내용 | 근거 | 비용·실현성 |
|---|---|---|---|
| P0 동결 | 평가 대상 = 상위 k(예: 3–5)개 스캐너의 아티팩트 해시 + 내부 보정셋에서 정한 **임계값을 함께 봉인**. 전이셋 열람 전 변경 금지. | TESSERACT C1, Kaggle 최종제출 고정 | 거의 0. 해시·임계값 기록만. |
| P1 독립 작성자셋 | 내부 저자와 겹치지 않는 외부 작성자 ≥3명(또는 팀)이 같은 계열 명세로 합성 악성 작성; 작성자 ID 기록; LOAO 보고, 작성자 단위 군집 SE. | Geva 2019, Gururangan 2018, Miller 군집 SE | 중간. 외부 보안 연구자 사례비. 작성자당 30–50건이면 3명으로 ~120–150건 → 10pt 재현율 차 판별 가능선. |
| P2 시간 분할 | T0(동결) 이후 레지스트리에 새로 올라온 **실제 양성 스킬**을 수집해 FP 측정; T0 이후 실제 악성 사건이 생기면 사례로 추가. 각 항목에 수집일 기록, 지연 공개. | TESSERACT, LiveCodeBench, LiveBench 1개월 지연 | 양성: 저렴(수집·라벨 검토). 실제 악성: 희소 — 사례 보고로만. |
| P3 실제 비율 | 전이셋의 악성:양성 비율을 실제 추정치에 맞춘 버전도 함께 보고(정밀도 왜곡 방지). | TESSERACT C3 | 저렴. 재가중만. |
| P4 순위 CI | 항목을 계열·작성자 군집으로 묶어 군집 부트스트랩; 순위 = 1 + CI상 확실히 더 나은 후보 수; 1위 vs 2위는 대응 검정(McNemar/대응 bootstrap). | Chatbot Arena, Miller | 거의 0(계산만). |
| P5 최소 크기 | 양성 ≥300(FP 0건으로 FPR<1% 주장), FP 몇 건을 허용하려면 ≥1,000–1,700. 악성 대응 비교 ~120–160건(10pt), ~300–470건(5pt). 계열당 n<10은 순위 근거에서 제외하고 사례별 결과만. | 4절 계산, MITRE 비순위, AV-C FP 허용치 | 양성 1,000+는 실제 스킬 수집으로 현실적; 악성 300+ 독립 작성은 비쌈 → 첫 회는 10pt 판별(~150)로 시작. |
| P6 판정 규칙 | "전이됨" = 내부 1위가 전이셋에서 1위 그룹(CI상 1위 배제 안 됨)에 남고, FPR 상한이 사전 한도 이하. 실패 시 원인을 작성자/시간/계열로 분해 보고. | Arena 순위 규칙 | 거의 0. 사전 공개가 핵심(AMTSO). |
| P7 피드백 통제 | 마이너에게는 유의한 개선만 반올림 공개, 셋 주기적 교체, 최신 항목 지연 공개. | Ladder, LiveBench, Roelofs(작은 셋 위험) | 저렴(구현 규칙). |
| P8 음성 대조·현장 관측 | 숨은 셋에 악성 0개 번들 일정 비율; 상위 스캐너를 공개 신규 스킬에 돌려 실제 발견 건수를 별도 관측치로. | AIxCC 음성 과제·실제 0-day | 중간. 발견 건 수동 검증 비용. |

리뷰어 질문별 답:
- "같은 팀 작성 습관 누출?" → P1 LOAO. 근거 문헌상 작성자 분리 시 하락 폭은 0~23pt로 데이터셋 의존 — **측정하기 전엔 크기를 모름**.
- "0–2건 계열의 합성 점수가 전이되나?" → 통계적으로 판정 불가(2/2의 95% CI [0.16, 1.0]). 순위 가중에서 빼고 사례 보고(MITRE식)로 분리하는 것이 표준 관행에 가장 가깝다.
- "몇 건 필요?" → 양성 300(FP 0)~1,700(FP 10), 악성 대응 비교 ~150(10pt)~470(5pt). 상위 k개만 돌리면 실행비는 작고, 비용의 대부분은 **독립 작성자 확보**.
- 주의: SWE-bench-Live·LiveBench에선 절대점수는 크게 떨어져도 1위는 유지됐고, TESSERACT·프롬프트 탐지기에선 1위가 바뀌었다. 어느 쪽일지는 Winnow 셋에서 측정해야 하며, 선례로 결론을 대신할 수 없다.

미검증: AIxCC 팀별 0-day 수와 순위의 관계(SoK 본문에 없음), Thresholdout 잡음 세부, Kaggle 공식 문서 문구, SE Labs 산식, MITRE 공식 문구, AV-C 현행 RWPT 방법론(읽은 페이지는 2015년판).

## Sources
- TESSERACT USENIX: https://www.usenix.org/conference/usenixsecurity19/presentation/pendlebury ; 본문: https://ar5iv.labs.arxiv.org/html/1807.07838
- TESSERACT 확장판: https://arxiv.org/html/2402.01359v2
- LiveBench: https://arxiv.org/abs/2406.19314 , https://arxiv.org/html/2406.19314
- LiveCodeBench: https://arxiv.org/html/2403.07974v2
- SWE-bench-Live: https://arxiv.org/html/2505.23419v2
- The Ladder: https://arxiv.org/html/1502.04585 , http://proceedings.mlr.press/v37/blum15.html
- Reusable holdout: https://research.google/blog/the-reusable-holdout-preserving-validity-in-adaptive-data-analysis/ , https://arxiv.org/abs/1506.02629 (검색)
- Roelofs 2019: https://papers.nips.cc/paper/2019/hash/ee39e503b6bedf0c98c388b7e8589aca-Abstract.html , 본문 텍스트 https://object.cloud.sdsc.edu/v1/AUTH_da4962d3368042ac8337e2dfdd3e7bf3/ml-papers-txt/NeurIPS/2019/a_metaanalysis_of_overfitting_in_machine_learning__682ee801.txt
- Chatbot Arena: https://arxiv.org/html/2403.04132
- Adding Error Bars to Evals: https://arxiv.org/html/2411.00640v1
- AMTSO Standard: https://www.amtso.org/standards/
- AV-Comparatives RWPT 방법론: https://www.av-comparatives.org/real-world-protection-test-methodology/
- AV-Comparatives False Alarm 2025-09: https://www.av-comparatives.org/tests/false-alarm-test-september-2025/
- AV-Comparatives FP 해설: https://av-comparatives.org/spotlight-on-security-the-problem-with-false-alarms/
- SE Labs: https://selabs.uk/blog/security-product-tests-reliability/ ; TAR 예시(검색) https://selabs.uk/wp-content/uploads/2026/07/security-evaluation-test-report-home-totalav-premium-2026-07-factsheet.pdf
- MITRE ATT&CK Evals(검색): https://medium.com/mitre-engenuity/making-sense-of-att-ck-evaluations-data-42ca844940b9 , https://www.forrester.com/blogs/dont-trust-vendor-claims-about-getting-100-on-the-mitre-attck-evaluations
- AIxCC SoK: https://arxiv.org/html/2602.07666v1 ; DARPA 결과(검색) https://darpa.mil/news/2025/aixcc-results ; ARPA-H https://arpa-h.gov/news-and-events/arpa-h-darpa-challenge-showcases-ais-power-secure-americas-health-care
- CGC(검색): https://archive.ll.mit.edu/cgc/cgc-corpus/about , https://sites.cs.ucsb.edu/%7Evigna/publications/2018_SPMag_MechPhish.pdf
- Kaggle(검색): https://dev.to/alan_scottencinas/everyone-knows-it-scores-half-nobody-checks-which-half-953
- Gururangan 2018: https://ar5iv.labs.arxiv.org/html/1803.02324
- Geva 2019: https://ar5iv.labs.arxiv.org/html/1908.07898
- Dynabench: https://arxiv.org/abs/2104.14337
- 피싱 교차 데이터셋: https://arxiv.org/html/2411.09813v2
- When Benchmarks Lie: https://arxiv.org/html/2602.14161
- Regime-dependent PI detection: https://arxiv.org/html/2605.26999
- npm 탐지기 평가: https://arxiv.org/abs/2603.27549
