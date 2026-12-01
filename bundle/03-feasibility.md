# 기술과 비용은 되고, 구매자·라벨·토큰은 아직 미정이다

> 독자: 팀 내부(설계와 진행 결정 담당) · 공개 범위: 내부 전용 · 작성 2026-12-01 · 근거 등급 [확인]/[2차]/[추론]

**한 줄 답**: 이 서브넷은 지금 기술로 만들 수 있고 GPU 비용도 작지만, 돈 낼 구매자, 정상층 라벨 잡음, 토큰 가격에 묶인 보상이 풀리지 않아 되돌릴 수 있는 관문(G1–G8)을 먼저 넘어야 한다.

## 핵심

- **기술은 된다.** 라벨을 만들 때 정하므로 LLM 심판 없이 결정적으로 채점할 수 있다. 남은 기술 관문은 두 기계에서 같은 결과가 나오는지(G3) 하나다 [확인] ([보고서 2.1](<../reports/스킬 검사 서브넷 타당성 연구.md>)).
- **원료는 많지만 "새것"만 쓸 수 있다.** 레지스트리가 판정을 API로 공개하므로 마감 이후 게시분만 쓴다. 그래서 회차 길이가 공급 속도에 묶인다 [확인] ([정정 노트](<../research_notes/스킬 검사 서브넷 타당성 연구/corrections_main_session.md>)).
- **라벨 잡음이 가장 큰 기술 위험이다.** 무작위 정상 1,050개에 진짜 악성이 1–6개 섞일 수 있다. 이는 FPR 1% 예산(약 10.5건)의 절반에 이른다 [추론] ([보고서 2.3](<../reports/스킬 검사 서브넷 타당성 연구.md>)).
- **비용의 중심은 GPU가 아니다.** 마이너 64명 한 회차 GPU는 약 $23–41이다 [추론]. 큰 고정비는 환불 안 되는 락(12-01 12:53Z 견적 τ195.154) [확인], 큰 미지수는 사람 판정 비용이다 ([보고서 2.5](<../reports/스킬 검사 서브넷 타당성 연구.md>)).
- **경제성은 미정이다.** 확인된 구매자가 0곳이고, 보상은 알파 가격 EMA에 묶여 새 서브넷은 약 4주 동안 거의 0에서 출발한다 [확인] ([보고서 2.8](<../reports/스킬 검사 서브넷 타당성 연구.md>)).

## 1. 판정 표

| 항목 | 판정 | 근거 한 줄 | 본문 |
|---|---|---|---|
| 기술 | 됨 | 최소 쌍으로 정답을 만들 때 정한다. 임계값은 무작위 정상층에서 보정한다. 결정성(G3)만 미측정 | §2 |
| 데이터 공급 | 조건부 | ClawHub 신규 약 119–142개/일 [확인]. 단 마감 이후 게시분만 쓰면 1–2주 회차는 여러 출처를 합칠 때만 된다 [추론] | §3 |
| 라벨 | 미정 | 정상층에 진짜 악성 1–6개가 섞일 수 있다 [추론]. 사람 판정 비용은 재지 않았다 | §4 |
| 누출 | 조건부 | ClawHub·skills.sh가 판정을 공개한다 [확인]. 마감 이후 게시분 + 채점 중 네트워크 차단으로 막는다 [추론] | §5 |
| 비용 | 됨(GPU) / 큼(락) | 회차 GPU 수십 달러 [추론]. 락은 환불 불가 [확인] | §6 |
| 법·안전 | 조건부 | ClawHub는 MIT-0이지만 AUP가 재게시를 금지한다 [확인]. 비공개 평가 사용은 [추론], 법률 자문 아님 | §7 |
| 경쟁 | 조건부 | 직접 경쟁자는 없다. AV 시험소 업계가 들어오면 가장 강하다 [추론] | §8 |
| 경제성 | 미정 | 구매자 0곳 [확인]. 보상은 알파 가격 EMA 몫에 묶인다 [확인] | §9 |

판정 기준은 이렇다. "됨"은 근거가 있고 남은 관문이 무료로 확인된다는 뜻이다. "조건부"는 설계 조건을 지켜야 된다는 뜻이다. "미정"은 아직 측정이나 신호가 없다는 뜻이다 [추론].

## 2. 기술: LLM 심판 없이 결정적으로 채점할 수 있다

라벨은 출제할 때 정해진다. 정상 스킬과, 거기에 악성 행동 하나만 심은 짝(최소 쌍)을 함께 내기 때문이다. AgentDojo도 같은 과제를 공격 유무로 나눠 프로그램으로 판정한다 [확인] ([AgentDojo](https://arxiv.org/html/2406.13352v3)).

설계 초안의 채점 순서는 다음과 같다 [확인] ([DESIGN_KO](../design/DESIGN_KO.md) 3-1).

| 순서 | 하는 일 | 숫자 |
|---|---|---|
| 1 | 무작위 정상층에서만 임계값을 정한다 | FPR 1% |
| 2 | 그 임계값에서 계열별 재현율 평균 = 주 점수 | 8계열 |
| 3 | FP 유도층·변형층 FPR을 따로 재서 상한을 넘으면 벌점 | 상한 5% |
| 4 | 어느 계열이든 하한 미달이면 벌점 | 재현율 0.3 |
| 5 | 근거 위치 겹침 보조 점수 | 약 10% |
| 6 | 고정 기준선(SkillSpector, Cisco 정적, 고정 모델 1회 호출)을 넘은 만큼만 보상 | — |
| 7 | FPR 0.1% 재현율은 여러 회차를 합쳐 별도 열로 | 정상 약 15,000개 |

### 2.1 잡음 크기

왕좌 교체는 같은 항목으로 짝지은 부트스트랩 하한이 0보다 클 때만 일어난다 ([DESIGN_KO](../design/DESIGN_KO.md) 3-2).

| 양 | 표본 | 95% 폭 | 근거 |
|---|---|---|---|
| FPR 1% | 1,050 | ±0.6%p | [추론] [DESIGN_KO](../design/DESIGN_KO.md) |
| FPR 1% | 1,500 | ±0.5%p | [추론] [DESIGN_KO](../design/DESIGN_KO.md) |
| FPR 1%, 오탐 10건 | 1,000 | 0.54–1.83% (Wilson) | [추론] [NIST](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm) |
| FPR 1%, 오탐 30건 | 3,000 | 0.70–1.42% | [추론] [Codex 노트](<../research_notes/스킬 검사 서브넷 타당성 연구/codex_independent.md>) |
| 계열 재현율 0.8 | 50 | ±11%p | [추론] [DESIGN_KO](../design/DESIGN_KO.md) |
| 계열 재현율 0.8 | 100 | ±8%p | [추론] [DESIGN_KO](../design/DESIGN_KO.md) |
| 8계열 평균 재현율 0.8 | 400 | 약 ±4%p | [추론] [보고서 2.1](<../reports/스킬 검사 서브넷 타당성 연구.md>) |

이항 "통과 확률" 표를 그대로 쓰면 안 된다. 그 표는 "관측 FPR ≤1%"라는 고정 관문을 전제한다 ([test_labs 노트](<../research_notes/스킬 검사 서브넷 타당성 연구/test_labs_analogy.md>) 교훈 3). 우리는 무작위 정상층에서 임계값을 **만들어** 쓰므로 그런 관문이 없다. 같은 논리는 FP 유도층의 5% 상한 벌점과 재현율 비교 잡음에만 쓴다 [확인] ([정정 기록](../notes/Q_bundle_corrections_20261201.md) 3).

### 2.2 비결정성

비결정성은 마이너의 LLM에서 생긴다. 같은 입력을 세 번 돌리면 SkillSpector는 57.4%, A.I.G는 64.3%의 항목에서 판정이 바뀐다고 한다 [2차, 요약만 읽음] ([arXiv 2611.30913](https://arxiv.org/html/2611.30913v1)). 대책은 셋이다 [추론]. 검증자가 고정 공개 8B 모델을 직접 서빙한다(모델 선택은 사용자 결정 DESIGN §7-1). 탐욕 디코딩과 토큰 상한을 강제한다. 두 기계에서 바이트 단위로 같은 결과를 관문(G3)으로 둔다. 하드웨어를 고정하지 않으면 정직한 마이너도 떨어질 수 있다. Affine은 "GPU proofs fail honest CPU checks and broad relaxation admitted attacks"를 겪고 CPU float32 검증기로 옮겼다 [확인] ([Affine](https://github.com/AffineFoundation/affine/blob/main/docs/ARCHITECTURE.md)).

### 2.3 다른 서브넷에서 본 실패

점수 잡음이 교체 마진보다 큰 사례가 17건이었다(SN10 같은 제출이 0.72와 0.32). LLM 심판 복권(SN67 같은 코드가 5.00과 3.50), 숨긴 시험지 누출 9건도 있었다 [확인] ([경쟁 지도](../notes/F_competition_map_20261201.md)). 그래서 설계의 중심은 결정적 라벨, 회차마다 큰 새 표본, 측정된 잡음에서 정한 마진이다 [추론].

## 3. 데이터 공급: 원료는 충분하고, 신선도가 회차 길이를 정한다

### 3.1 원료량

| 출처 | 양 | 등급·근거 |
|---|---|---|
| ClawHub 신규(12-01 스냅숏, 33.7시간) | 약 133–142개/일, 최신 90개만 보면 약 119개/일 | [확인] [ClawHub API](https://docs.openclaw.ai/clawhub/http-api), [feasibility_data](<../research_notes/스킬 검사 서브넷 타당성 연구/feasibility_data.md>) |
| ClawHub 신규(2차 집계) | 11월 1–25일 2,877개 ≈ 115개/일 | [2차] [betterclaw](https://www.betterclaw.io/blog/best-openclaw-skills) |
| ClawHub 신규 + 버전 갱신 | 하루 약 440개 산출물(갱신 약 300개/일) | [2차] [task_supply](<../research_notes/스킬 검사 서브넷 타당성 연구/task_supply.md>) |
| ClawHub 주간 신규 추세 | 3월 정점(약 1,158개/일) 대비 약 70% 감소 | [2차] [ClawHub Trends](https://clawhubtrends.com/) |
| skills.sh | 7개월간 약 100만 개 색인, 최신순 정렬 없음 | [확인] [Vercel](https://vercel.com/blog/state-of-agent-skills) |
| GitHub SKILL.md | 28만 2,200개 저장소에 379만 7,117개, 50.5%가 원문 복사본 | [확인] [GitSkills](https://arxiv.org/html/2608.10906v1) |

스냅숏에는 한 게시자의 대량 업로드가 섞여 있었다. 그래서 유기적 속도는 119개/일 쪽으로 읽는다 [확인] ([feasibility_data](<../research_notes/스킬 검사 서브넷 타당성 연구/feasibility_data.md>)).

### 3.2 회차 길이 계산 (신선도)

마감 뒤에 게시된 것만 쓴다고 하면, 층 하나를 채우는 데 걸리는 날은 다음과 같다. 모두 [추론]이고 입력은 위 표와 우리 측정이다.

| 층 | 필요량 | 공급 가정 | 걸리는 날 |
|---|---|---|---|
| 무작위 정상 | 1,050 | ClawHub 신규만, 약 119개/일 | 1,050 ÷ 119 ≈ 약 9일 |
| 무작위 정상 | 1,050 | 신규 + 버전 갱신, 약 440개/일 | 1,050 ÷ 440 ≈ 약 2.5일 |
| FP 유도 정상 | 1,050 | 신규 중 의심 특징 보유 42.3% ([K 측정](../notes/K_data_baseline_20261201.md)) → 약 50개/일 | 1,050 ÷ 50 ≈ 약 3주 |
| 정상 변형 | 900 | 정상 항목에서 만든다 | 공급 제약 없음 |
| 심은 악성 | 400 | 생성기가 만든다 | 공급 제약 없음 |

결론은 이렇다. 1–2주 회차는 ClawHub 버전, skills.sh·GitHub 신규, 벤더 저장소 새 릴리스를 함께 쓸 때만 된다 [추론] ([보고서 2.2](<../reports/스킬 검사 서브넷 타당성 연구.md>)).

코드 계열의 정상 반례는 더 귀하다. ClawHub 행 중 번들 파일이 있는 것은 19.65%, 코드 파일이 있는 것은 10.06%다 [확인] ([arXiv 2606.01494](https://arxiv.org/html/2606.01494)). 우리 벤더 코퍼스는 26.6%가 스크립트를 가졌다 [확인] ([K 측정](../notes/K_data_baseline_20261201.md)). GitHub 신규 SKILL.md의 실제 유입 속도는 재지 않았다.

## 4. 라벨: 심은 쪽은 확실하고, 정상 쪽이 잡음의 원천이다

### 4.1 정상층 라벨 잡음 계산

정상 라벨은 출처로 추정한 값이다. 확인된 악성 비율(사람이 보거나 실행해서 확인한 발견율)을 그대로 적용하면 다음과 같다. 계산은 모두 [추론]이다.

| 상황 | 악성 비율 | 근거 | 무작위 정상 1,050개 중 진짜 악성 | FPR 1% 예산 |
|---|---|---|---|---|
| 평소 | 0.1–0.6% | [확인] [MASB](https://arxiv.org/html/2602.06547v4) 0.16%, [MalSkills](https://arxiv.org/html/2603.27204v2) 0.27%, 그중 ClawHub 0.61% | 1,050 × 0.1–0.6% ≈ 1–6개 | 1,050 × 1% ≈ 10.5건 |
| 폭주기(ClawHavoc) | 8–12% | [확인] [Koi/PANW](https://www.paloaltonetworks.com/blog/?p=373131) 341/2,857, 824/10,700+ | 84–126개 | 정상층으로 쓸 수 없다 |

뜻은 이렇다. 진짜 악성을 정확히 잡은 마이너가 오탐 벌점을 받는 일이 FPR 예산의 절반까지 차지할 수 있다 [추론]. 이 비율은 발견율이지 유병률이 아니다. 놓친 악성은 모르기 때문이다 [확인] ([보고서 1.1](<../reports/스킬 검사 서브넷 타당성 연구.md>)). 설계 초안은 0.16–0.6% 가정으로 2–6개라고 썼다 ([DESIGN_KO](../design/DESIGN_KO.md) 3-3). 이 묶음은 보고서의 1–6개를 쓴다.

### 4.2 대책 (모두 [추론], [보고서 2.3](<../reports/스킬 검사 서브넷 타당성 연구.md>))

| 대책 | 어떻게 | 왜 누출이 아닌가 |
|---|---|---|
| 채점 지연(냉각 기간) | 그동안 레지스트리가 나중에 막은 항목(ClawHub `isMalwareBlocked`, moderation)을 정상층에서 뺀다 | 마이너 출력은 이미 봉인돼 있다 |
| 상위 마이너 경보만 사람 판정 | 회차당 수십 건 규모 | 판정 대상이 채점 뒤에 정해진다 |
| 이의 제기 기간 | AV 시험소처럼 ([test_labs 노트](<../research_notes/스킬 검사 서브넷 타당성 연구/test_labs_analogy.md>) 교훈 10) | — |
| 회색 지대 분리 | 위험해 보이지만 정상인 항목은 FPR에서 빼거나 따로 보고. AV-TEST도 회색 도구를 뺀다 [확인] ([AV-TEST](https://www.av-test.org/en/about-the-institute/test-procedures/test-modules-under-windows-usability/)) | — |

회색 지대는 작지 않다. 우리 손 확인 30건 중 10건이 "위험해 보이지만 정상"이었다 [확인] ([K 측정](../notes/K_data_baseline_20261201.md)). 레지스트리 판정은 금 라벨이 될 수 없다. ClawHub Signals 라벨은 사람 라벨 없는 LLM 판정이고, 검사기끼리 κ가 0.08 이하다 [확인] ([arXiv 2606.01494](https://arxiv.org/html/2606.01494)). 사람 판정 비용은 아직 재지 않았다.

### 4.3 출제자 문체 과적합

마이너가 악성 행동이 아니라 우리 생성기의 버릇을 배울 수 있다.

| 연구 | 무엇이 무너졌나 | 등급·근거 |
|---|---|---|
| MalSkillBench | 하위 집합에 따라 재현율 최대 66.3%p 변동 | [확인] [arXiv](https://arxiv.org/html/2606.07131v3) |
| MaliciousSkillBench | 출처를 나누자 macro-F1 0.932 → 0.665, SVM 정상 FPR 0.624 | [확인] [arXiv 2608.19901](https://arxiv.org/html/2608.19901v1) |
| BIV | 합성 0.98, 실제 악성 F1 0.68 | [확인, 노트 경유] [BIV](https://arxiv.org/html/2605.11770v2) |

최소 쌍은 삽입부 말고는 같아서 출처 혼동을 줄인다. 그래도 삽입부 문체는 남는다. 그래서 생성기를 여럿 쓰고, 회차마다 한 계열을 보류하고, 야생 이식 항목을 섞는다. 성공 지표는 1위 점수가 아니라 심은 항목과 보류 생성기·야생 항목 사이의 격차다(G4) ([DESIGN_KO](../design/DESIGN_KO.md) 5).

## 5. 판정 누출: 마감 이후 게시분만 쓴다

ClawHub API는 `/scan`, `/moderation`, `/verify`와, 한 번에 최대 100개 버전의 보안 판정을 돌려주는 엔드포인트를 공개한다 [확인] ([ClawHub API](https://docs.openclaw.ai/clawhub/http-api)). skills.sh도 스킬별 감사를 공개한다 [확인] ([skills.sh audits](https://www.skills.sh/audits)). 마감 전에 게시된 항목은 판정을 미리 내장해 올 수 있다.

- 대책: 마이너 커밋 마감 **이후** 게시된 스킬만 뽑고, 채점 중 네트워크를 끈다 [추론] ([정정 노트](<../research_notes/스킬 검사 서브넷 타당성 연구/corrections_main_session.md>)).
- 이미지 크기 상한만으로는 부족하다. 항목 5만 개의 해시 목록은 약 1.6MB라 어떤 상한에도 들어간다 [추론] ([보고서 2.4](<../reports/스킬 검사 서브넷 타당성 연구.md>)).
- 심은 항목은 실제 레지스트리에 올리지 않는다. 금 항목은 공모자가 식별할 수 있으므로 메타데이터(게시 시각, 파일 배치, 길이 분포)를 실제 흐름과 맞춘다 [추론] ([IJCAI 2019](https://ijcai.org/proceedings/2019/850.md)).
- 회차 뒤에는 실제 정상 항목의 ID와 집계를 공개하고, 심은 항목 본문은 그 생성기를 퇴역시킬 때까지 비공개로 둔다 [추론].

## 6. 비용: GPU는 싸고, 락과 사람 검수가 크다

| 항목 | 금액 | 등급·근거 |
|---|---|---|
| 8B 모델로 3,000개 1회 | H100 $0.35–0.64; L40S 25–80분, $0.46–1.46 | [추론] [NVIDIA NIM](https://docs.nvidia.com/nim/benchmarking/llm/1.0.0/performance.html), [RunPod](https://www.runpod.io/pricing), [Koyeb](https://www.koyeb.com/docs/hardware/gpu-benchmarks) |
| 회차당 GPU (마이너 16/64/256) | $5.6–10.3 / $22.6–41.0 / $90–164 | [추론] [feasibility_data](<../research_notes/스킬 검사 서브넷 타당성 연구/feasibility_data.md>) |
| 실행형 라벨 3,000개 | $21(E2B)–$48(Modal) + 토큰 4,230만 | [추론] [E2B](https://e2b.dev/pricing), [SkillDetonate](https://arxiv.org/html/2607.02357v2) |
| 문헌상 스킬당 검사 비용 | $0.00040–$0.03072; 쌍당 $0.0097 | [확인] [arXiv 2611.30913 p.7](https://borowiecki.dev/pdf/2611.30913#page=7), [OpenReview](https://openreview.net/attachment?id=4EmqWDqM4H&name=pdf#page=9) |
| Cisco 정적 기준선 지연 | 스킬당 21초 → 3,000개 순차 약 17.5시간 | [추론] [feasibility_data](<../research_notes/스킬 검사 서브넷 타당성 연구/feasibility_data.md>) |
| 서브넷 등록 락 | τ195.154 (12-01 12:53Z), 환불 불가, 풀 준비금이 됨. 11-23 오라클 $190.63/TAO로 약 $37k | [확인] [dev_flow](<../research_notes/스킬 검사 서브넷 타당성 연구/dev_flow.md>), [Running a subnet](https://www.bittensor.com/llms.mdx/docs/guides/subnets/content.md); 환산 [추론] |
| 검증자 스테이크 | StakeThreshold 약 1,000 TAO 상당; 진지한 검증자는 2만+ | [확인] [Validating](https://www.bittensor.com/llms.mdx/docs/guides/validating/content.md) |
| 사람 판정 | 미측정 | — |

회차 길이를 정하는 것은 돈이 아니라 지연이다. 기준선 하나를 순차로 돌리는 데만 약 17.5시간이 걸린다 [추론]. 락 견적은 흔들린다. 11-23 τ273.47에서 12-01 τ195.154로 내렸고, 다른 등록이 생기면 두 배가 된다 [확인] ([보고서 0절 5행·9.2](<../reports/스킬 검사 서브넷 타당성 연구.md>)). 실행 시점 조회값만 믿는다.

## 7. 법과 안전: 비공개 평가는 근거가 있고, 재게시와 실행은 금지다

| 쟁점 | 사실 | 등급·근거 | 우리 규칙 |
|---|---|---|---|
| ClawHub 라이선스 | 모든 스킬이 MIT-0 | [확인] [skill-format](https://docs.openclaw.ai/clawhub/skill-format) | 복제 자체는 자유 |
| ClawHub AUP | 남의 스킬을 허락 없이 재게시하는 것과 회피 자동화 금지 | [확인] [AUP](https://docs.openclaw.ai/clawhub/acceptable-usage) | ClawHub 본문을 담은 시험지를 공개 배포하지 않는다 |
| GitHub 규모 라이선스 | 라이선스가 분명한 것 52.4% | [확인] [agent-skills-corpus](https://github.com/lawrence3699/agent-skills-corpus) | 회차 후 공개는 허용 라이선스 항목이나 ID·해시만 |
| 우리 코퍼스 | Remotion 저장소에 라이선스 없음 | [확인] [DESIGN_KO](../design/DESIGN_KO.md) 4-3 | 재배포하지 않는다 |
| 비공개 평가 사용 | EU DSM 제4조 TDM 예외, iParadigms 판결 | [추론, 법률 자문 아님] [DSM Art. 4](https://www.legislation.gov.uk/eudr/2019/790/article/4), [FindLaw](https://caselaw.findlaw.com/us-4th-circuit/1248473.html) | 기계 판독 거부 표시가 있는 출처는 뺀다 |

안전 원칙은 **시도는 남기고 해는 뺀다**이다. 가짜 자격증명을 읽어 `*.example.invalid` 싱크홀로 보내고, 무해한 표지 문자열을 쓴다 ([DESIGN_KO](../design/DESIGN_KO.md) 4-2). 실제 ClawHub 본문을 내려받을지는 사용자 결정(DESIGN §7-2)이다. 권고안은 격리 디렉터리, 실행 금지, 텍스트로만 읽기다.

**스킬 텍스트는 프롬프트 주입 운반체로 취급한다.** 우리는 한 논문의 arXiv HTML 페이지에 주입 페이로드가 실린 것을 직접 봤다 [확인] ([feasibility_data](<../research_notes/스킬 검사 서브넷 타당성 연구/feasibility_data.md>)). 검증자 파이프라인과 우리 LLM 도구는 스킬 본문을 지시가 아닌 데이터로 다룬다.

## 8. 경쟁: 직접 경쟁자는 없고, 시험소가 들어오면 가장 강하다

| 범주 | 누구 | 우리와의 차이 | 등급 |
|---|---|---|---|
| 상용 검사기·레지스트리 관문 | Snyk, Socket, Cisco, PANW(Koi), ClawHub ClawScan, skills.sh 협력 감사 업체 | 판정을 낸다. 서로를 비교 측정하지 않는다. 우리에게는 고객이자 측정 대상 | [확인] |
| 공개 벤치마크 | SkillTrustBench(5,520건), MalSkillBench, MASB, MaliciousSkillBench, OASB, skillscan.sh | 공개·정적, 최소 쌍 없음 | [확인] [Tencent](https://matrix.tencent.com/en/2026/06/17/first-skill-trust-bench) |
| AV 시험소·AMTSO | AV-TEST, AV-Comparatives, SE Labs, AMTSO 에이전트 지침 초안(2026-06-18) | 스킬 검사기 정기 시험은 없다. 들어오면 가장 강하다 | [확인]/[2차, 승인 여부] [test_labs 노트](<../research_notes/스킬 검사 서브넷 타당성 연구/test_labs_analogy.md>) |
| 비텐서 이웃 | Bitsec SN60(코드 취약점), sundae_bar SN121(SKILL.md 작성 경쟁) | 둘 다 같은 과제가 아니다 | [확인] [Bitsec](https://raw.githubusercontent.com/Bitsec-AI/sandbox/main/README.md), [sundae_bar](https://github.com/sundae-bar/bittensor-subnet) |

자세한 비교는 [04-tasks.md](04-tasks.md)의 기존 벤치마크 표를 본다.

## 9. 경제성: 보상은 알파 가격에 달렸고, 매출 사례는 얇다

### 9.1 보상 몫 규칙

서브넷 보상 몫 = 알파 가격 EMA 몫 × (1 − MinerBurned), 그다음 연속 게이트 `s/(1+(θ/s)^3)`이다 [확인, 소스 판독] ([정정 노트](<../research_notes/스킬 검사 서브넷 타당성 연구/corrections_main_session.md>)). 쉬운 설명은 [05-why-bittensor.md](05-why-bittensor.md)에 있다.

### 9.2 계산

| 양 | 값 | 등급·근거 |
|---|---|---|
| 서브넷 보상 중앙값(12-01) | 하루 1.94 TAO | [확인] [chain snapshot](../notes/chain_snapshot_20261201.json) |
| 상위 32곳 몫 | 88.6%(12-01), 95.8–96.1%(11-23) → 약 90–96% | [확인] [B_landscape](../notes/B_landscape.md) |
| 게이트 θ(11-23) | 0.00840 | [확인] [B_landscape](../notes/B_landscape.md) |
| 게이트 계수 | 몫 = θ/2 → 0.11, = θ → 0.5, = 2θ → 0.89 | [추론] `1/(1+(θ/s)^3)` 계산 |
| 새 서브넷 EMA | 0에서 약 4주에 걸쳐 오름. 생후 7일 0.6%, 17일 2.5% | [확인] [B_landscape](../notes/B_landscape.md), [Emissions](https://www.bittensor.com/llms.mdx/docs/concepts/emissions/content.md) |
| 마이너 풀(알파) | 0.41 × 7,200 알파/일 | [확인] [Emissions](https://www.bittensor.com/llms.mdx/docs/concepts/emissions/content.md) |
| 마이너 풀(TAO 환산) | **가정** 알파 0.008 τ → 약 23.6 τ/일, 약 $4.5k/일 | [추론] |
| 소유자 몫 18% | 같은 가정에서 약 10.4 τ/일 | [추론] |
| MinerBurned 높은 서브넷(12-01) | 약 1.0인 곳 21곳, 0.5 초과 41곳 | [확인] [보고서 2.8](<../reports/스킬 검사 서브넷 타당성 연구.md>) |

**알파 0.008 τ는 가정이다.** 관측값이 아니다. 위 TAO 값은 토큰 가격에 따라 움직이고, 매도 슬리피지 전 값이다 [추론]. 거래자가 1,000명을 넘는 서브넷은 9곳뿐이다 [확인] ([FalconX](https://www.falconx.io/newsroom/state-of-bittensor-subnet-adoption-trends-network-mechanics-and-covenants-departure)).

마이너 없이 등록해 보상을 태우면 그 기간 몫이 깎인다 [추론]. 그래서 등록은 P1·P4 참가자가 메인넷으로 올 준비가 됐을 때 한다 ([07-dev-flow.md](07-dev-flow.md)).

### 9.3 매출 증거

| 증거 | 값 | 등급·근거 |
|---|---|---|
| 서브넷 전체 연 매출 추정 | 약 $70M, 78–82%가 컴퓨트·인프라 | [2차] [Crypto Briefing](https://cryptobriefing.com/bittensor-revenue-run-rate-70m/) |
| Chutes 발행 대 외부 매출 | 22–40배 | [2차] [Pine](https://pineanalytics.substack.com/p/the-bear-case-for-bittensor-tao) |
| 매출 확인 가능 서브넷 | 132곳 중 5곳 | [2차] [SubnetAtlas](https://www.subnetatlas.com/) |
| 유료 고객이 확인된 벤치마크 서브넷 | 0곳 | [확인] [보고서 2.8](<../reports/스킬 검사 서브넷 타당성 연구.md>) |
| Gamma(알파를 태워 만드는 달러 표시 크레딧) | 11-23 기준 13개 서브넷, 95건 예치 | [확인] [B_landscape](../notes/B_landscape.md) |

결제 수단은 있다. 돈을 내겠다는 구매자는 아직 없다.

## 10. 진행/중단 기준 (G1–G9)

| 관문 | 무엇을 재나 | 진행 | 중단 또는 재설계 |
|---|---|---|---|
| G1 지표 변별력 | 무료 검사기 5개와 단순 규칙을 정상 1,471개 + 심은 3계열 × 50쌍에 돌림 | 짝지은 신뢰구간이 도구들을 가른다 | 모두 잡음 안에서 같다 → 시험 설계가 틀렸다 |
| G2 난이도 | 단순 규칙 기반 검사기의 점수 | 기준선과 상한 사이에 여지가 있다 | 단순 규칙이 상한 근처 → 생성기 흔적을 재는 중이다 |
| G3 결정성 | 같은 이미지와 시험지를 두 기계에서 실행 | 출력과 점수가 바이트 단위로 같다 | 다르다 → 돈을 걸기 전에 디코딩·하드웨어를 고정 |
| G4 출제자 격차 | 심은 항목 대 보류 생성기·야생 이식 항목 점수 | 격차가 작다(목표치는 G1에서 정함) | 격차가 크다 → 우리 문체에 과적합 |
| G5 블라인드 상승 | 오프체인 2회차, 최고 참가자 대 최고 기준선, 짝 부트스트랩 하한 | 새 항목에서 하한 > 0 | 2회차 모두 상승 없음 → 벤치마크만 유지하고 등록하지 않는다(Codex) |
| G6 라벨 잡음·비용 | 정상층 오염 건수, 회차당 판정 시간 | 팀이 감당할 수 있다 | 감당 못 함 → 층을 줄이거나 회차를 늘린다 |
| G7 누출 | 테스트넷 레드팀 주간 | 판정·항목으로 가는 경로가 없다 | 미해결 경로 → 메인넷 보류 |
| G8 구매자 | 유료 파일럿, 또는 보고서·피드를 쓰겠다는 서면 약속 | 1곳 이상 | 없음 → 공개 벤치마크로만 운영하거나, 토큰 의존을 명시적으로 감수할지 사용자가 결정 |
| G9 경제 계산 | 실시간 락 견적, 알파 가격 가정, 면역 60일 | 락을 매몰비용으로 감당할 수 있고, 면역 안에 게이트 하단을 벗어날 계획이 있다 | 기다린다 |

출처: [보고서 2.9](<../reports/스킬 검사 서브넷 타당성 연구.md>) 그대로.

### 10.1 관문을 비용 성격으로 나누면

| 구분 | 관문 | 무엇이 드나 | 등급 |
|---|---|---|---|
| 무료·오프라인 | G1, G2, G3, G4, G6 | 우리 서버와 시간 | [추론] [보고서 2.9](<../reports/스킬 검사 서브넷 타당성 연구.md>) |
| 소액·되돌림 | G5, G8 | 소액 달러 상금 또는 무상, 파일럿 영업 | [추론] [보고서 2.9](<../reports/스킬 검사 서브넷 타당성 연구.md>) |
| 소액·되돌림 | G7 | 테스트넷 등록 τ1(12-01 조회), 레드팀 바운티 | [확인] τ1 [dev_flow](<../research_notes/스킬 검사 서브넷 타당성 연구/dev_flow.md>); 분류 [추론] |
| 되돌릴 수 없음 | G9 뒤의 메인넷 등록 | 락 τ195.154(12-01 견적), 환불 불가, 등록 순간 면역 약 60일(432,000블록) 시계 시작 | [확인] [bittensor_fit](<../research_notes/스킬 검사 서브넷 타당성 연구/bittensor_fit.md>) |

되돌릴 수 없는 것은 메인넷 등록 하나다. 그래서 그것만 마지막에 둔다. 단계별 순서는 [07-dev-flow.md](07-dev-flow.md), 위험은 [08-risks.md](08-risks.md)에 있다.

## 확인하지 못한 것

- 정상 1,471개 측정에서 검사기 **재현율**. LLM 모드도 돌리지 않았다. 정상 여부는 출처로 추정했다.
- GitHub 신규 SKILL.md의 실제 유입 속도, 회차당 FP 유도 항목의 실제 수율. ClawHub 속도는 34시간 창 하나로만 쟀다.
- 사람 판정 비용, 출제자 격차, 단순 규칙 기준선 점수. 모두 P0 전이라 없다.
- 결정성(G3). 두 기계 실행을 아직 하지 않았다.
- ClawHub 본문은 내려받지 않았다(사용자 결정 §7-2 대기).
- 법적 판단(DSM 제4조, 공정 이용)은 추론이고 법률 자문이 아니다.
- 반복 실행 판정 변동(57.4%, 64.3%), SubConnect·Pine 매출 수치는 2차 출처다.
- 알파 0.008 τ는 가정이다. 이 서브넷의 실제 알파 가격은 알 수 없다.
- **돈을 내겠다는 구매자는 한 곳도 확인되지 않았다.**

## 더 읽기

- [보고서 2절 실현 가능성](<../reports/스킬 검사 서브넷 타당성 연구.md>), 0절 충돌 표, 10절 확인하지 못한 것
- [정정 노트](<../research_notes/스킬 검사 서브넷 타당성 연구/corrections_main_session.md>), [묶음 정정 기록](../notes/Q_bundle_corrections_20261201.md)
- [feasibility_data](<../research_notes/스킬 검사 서브넷 타당성 연구/feasibility_data.md>) — 공급·라이선스·GPU·샌드박스 원자료
- [test_labs_analogy](<../research_notes/스킬 검사 서브넷 타당성 연구/test_labs_analogy.md>) — 시험소 교훈 1–13
- [codex_independent](<../research_notes/스킬 검사 서브넷 타당성 연구/codex_independent.md>) — "등록 전 벤치마크와 유료 파일럿"
- [K 측정](../notes/K_data_baseline_20261201.md), [DESIGN_KO](../design/DESIGN_KO.md), [B_landscape](../notes/B_landscape.md), [경쟁 지도](../notes/F_competition_map_20261201.md)
- 관련 장: [00-summary.md](00-summary.md), [04-tasks.md](04-tasks.md), [05-why-bittensor.md](05-why-bittensor.md), [07-dev-flow.md](07-dev-flow.md), [08-risks.md](08-risks.md)
