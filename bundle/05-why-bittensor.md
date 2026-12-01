# 비텐서는 상시 경쟁 보상 엔진이지, 중립성 장치는 아니다

> 독자: 팀·고객·검사기 업체·마이너 · 공개 범위: 내부 원본 · 공개본은 README 공개본 규칙으로 따로 만든다 · 작성 2026-12-01 · 근거 등급 [확인]/[2차]/[추론]

**한 줄 답**: 비텐서는 후원자 없는 상시 경쟁 보상(가치는 알파 가격에 달림), 허가 없는 참가, 제출을 봉인하는 커밋 수단을 주지만, 판정의 중립성은 주지 않으므로 중립성은 공개 절차·이의 제기·AMTSO 지침 대조로 따로 증명한다.

## 핵심

- **주는 것 셋**: 마감일 없는 상시 보상(블록당 최대 1알파·반감·가치 비보장), 허가 없는 빠른 참가, 제출 해시를 미리 봉인하는 타임락 커밋 [확인] ([보고서 4.1](<../reports/스킬 검사 서브넷 타당성 연구.md>)).
- **주지 않는 것**: 판정의 탈중앙성. 소유자 핫키는 항상 가중치 권한을 갖고, 다른 검증자는 소유자를 복사하기 쉽다. 시험지도 소유자가 쥔다 [확인]/[추론] ([보고서 4.2](<../reports/스킬 검사 서브넷 타당성 연구.md>)).
- **보상 구조**: 서브넷 몫 = 알파 가격 EMA 비중 × (1 − MinerBurned) → 재정규화 → 연속 게이트 → 재정규화(§2.2). Taoflow가 아니다. 새 서브넷의 EMA는 약 4주에 걸쳐 0에서 오른다 [확인, 소스] ([정정 노트](<../research_notes/스킬 검사 서브넷 타당성 연구/corrections_main_session.md>)).
- **체인에는 셋만 둔다**: 제출 해시 커밋, 가중치, 보상 정산. 시험지·채점·보고서는 모두 체인 밖이다. 그래서 서브넷이 없어도 벤치마크는 남는다 [추론].

## 1. 비텐서가 주는 것

| 주는 것 | 무엇인가 | 숫자·사례 | 등급·근거 |
|---|---|---|---|
| 후원자 없는 상시 보상 | 시작된 서브넷은 12초 블록마다 알파(서브넷 자체 토큰)를 최대 1개 찍어 참여자에게 나눈다(반감, §2.1). 마감일은 없지만 지급 가치는 보장되지 않는다 | 기본 분배 마이너 41% / 검증자·스테이커 41% / 소유자 18%. 360블록(약 72분)마다 반복 | [확인] [Emissions](https://www.bittensor.com/llms.mdx/docs/concepts/emissions/content.md) |
| 허가 없는 빠른 참가 | 누구나 마이너로 등록해 검사기를 낼 수 있다 | SN129는 약 5.4일 만에 뉴런 72개, SN130은 약 3.4일 만에 182개 | [확인, 체인] [dev_flow 노트](<../research_notes/스킬 검사 서브넷 타당성 연구/dev_flow.md>) |
| 커밋 증명 수단 | Commitments 팔레트의 `TimelockEncrypted`는 drand 펄스에 맞춰 자동 공개된다. 제출 이미지 해시를 미리 봉인하고, 먼저 낸 쪽을 블록 순서로 가린다 | Albedo SN97, Talkhead가 이미 쓴다 | [확인] [Timelock](https://www.bittensor.com/llms.mdx/docs/guides/timelock/content.md), [MINING.md](https://raw.githubusercontent.com/unarbos/albedo/main/docs/MINING.md), [README](https://raw.githubusercontent.com/talkheadai/talkhead-subnet/main/README.md) |

코드 경쟁의 선례도 있다. Ridges는 업로드 요금과 사전 심사를 쓴다 ([Ridges](https://docs.ridges.ai/ridges/ridges-way.md)). Gradients는 고정 SHA, 인터넷 없는 H100, 중복 제거를 쓴다 ([Gradients](https://raw.githubusercontent.com/gradients-ai/G.O.D/main/docs/miner.md)). Affine은 동결 후 추첨과 짝지은 확인을 쓴다 ([Affine](https://github.com/AffineFoundation/affine/blob/main/docs/ARCHITECTURE.md)) [확인]. 고객이 결제할 체인 위 수단도 있다. Gamma는 서브넷 알파를 태워 만드는 달러 표시 서비스 크레딧이다 [확인] ([B_landscape](../notes/B_landscape.md)).

## 2. 보상 구조를 쉬운 말로

보상은 두 층으로 나뉜다. 서브넷 **안**에서 알파를 어떻게 나누는지, 그리고 네트워크 **전체**에서 이 서브넷이 TAO를 얼마나 받는지다.

### 2.1 서브넷 안: 블록당 최대 알파 1개

| 단계 | 사실 | 등급·근거 |
|---|---|---|
| 찍기 | 시작된 서브넷은 TAO 몫과 무관하게 블록당 최대 알파 1개를 참여자에게 내보낸다. 그 서브넷의 알파 발행량이 늘수록 반감한다 | [확인, 소스 `get_block_emission_for_issuance(get_alpha_issuance)`] [B_landscape](../notes/B_landscape.md) |
| 나누기 | 기본값 41% 마이너, 41% 검증자·스테이커, 18% 소유자. 소유자는 체인 범위 안에서 바꿀 수 있다(마이너 33% 이상, 검증자 50% 이하) | [확인] [Emissions](https://www.bittensor.com/llms.mdx/docs/concepts/emissions/content.md), [bittensor_fit 노트](<../research_notes/스킬 검사 서브넷 타당성 연구/bittensor_fit.md>) |
| 마이너 사이 분배 | 검증자들의 스테이크 가중 가중치(Yuma 합의)가 어느 마이너가 마이너 몫을 받을지 정한다 | [확인] [bittensor_fit 노트](<../research_notes/스킬 검사 서브넷 타당성 연구/bittensor_fit.md>) |
| 주기 | 360블록(약 72분)마다 반복, 마감일 없음 | [확인] [Emissions](https://www.bittensor.com/llms.mdx/docs/concepts/emissions/content.md) |
| 지급 조건 | 마이너 몫은 검증자 가중치를 받은 마이너에게만 간다. 이 서브넷은 고정 기준선을 넘은 만큼만 가중치를 준다(설계). 지급 가치는 알파 가격에 달려 보장되지 않는다 | [확인]; 기준선은 설계 [DESIGN_KO](../design/DESIGN_KO.md) |
| 등록비 | 마이너 UID 등록에는 소각되는 등록비가 들고 환불되지 않는다. 금액은 서브넷 설정(min_burn–max_burn, 기본 0.0005–100 τ) 안에서 정해진다 | [확인] [07 하이퍼파라미터](07-dev-flow.md) |

### 2.2 네트워크 전체: 서브넷 몫

체인 소스 v493과 v494(릴리스 후보)의 `get_shares()`는 다음 순서로 계산한다 [확인, 소스 판독] ([정정 노트](<../research_notes/스킬 검사 서브넷 타당성 연구/corrections_main_session.md>)).

| 순서 | 계산 | 쉬운 말 |
|---|---|---|
| ① | `get_shares_price_ema()` | 각 서브넷 알파 가격의 이동평균(EMA)을 전체 합으로 나눈 비중 |
| ② | `scale_price_shares_by_miner_burn()` | 그 비중에 (1 − MinerBurned)를 곱한다. MinerBurned는 마이너 몫 중 태운 비율이다. 마이너에게 주지 않고 태우면 그만큼 몫이 깎인다 |
| ③ | 재정규화 | ②의 값을 다시 전체 합으로 나눈다. 이것이 게이트의 s다 |
| ④ | 게이트 `s/(1+(θ/s)^3)` (`apply_emission_gate`, 지수 3 = `DefaultEmissionGateExponent`) | θ는 게이트 기준값(32번째로 큰 몫)이고 360블록마다 다시 계산한다. θ보다 한참 작은 몫은 연속으로 깎인다. 순위로 자르는 것이 아니다 |
| ⑤ | 재정규화 | ④의 값을 다시 전체 합으로 나눈 것이 최종 몫이다 |

소스: `pallets/subtensor/src/coinbase/subnet_emissions.rs`의 `get_shares`·`apply_emission_gate`, `lib.rs`의 `DefaultEmissionGateExponent` [확인, 소스].

새 서브넷의 가격 EMA는 0에서 시작해 약 4주(`EMAPriceHalvingBlocks`)에 걸쳐 오른다. 관측값은 생후 7일 서브넷 0.6%, 17일 서브넷 2.5%였다 [확인] ([B_landscape](../notes/B_landscape.md); [v440](https://www.bittensor.com/releases/v440-upgrade)). 루트는 서브넷의 TAO 발행을 끌 수 있다. 11-23에 SN110과 SN82가 꺼져 있었다 [확인] ([bittensor_fit 노트](<../research_notes/스킬 검사 서브넷 타당성 연구/bittensor_fit.md>)).

**정정 한 줄**: 이전 마케팅 노트는 순 TAO 유입(Taoflow, 약 87일 EMA)이 서브넷 몫을 정한다고 썼지만, 현재 소스와 다른 옛 규칙이라 틀렸다. 현재 코드에서 `get_shares_flow()`는 남아 있지만 호출되지 않는다 [확인] ([정정 기록](../notes/Q_bundle_corrections_20261201.md)).

따라서 서브넷 몫에 닿는 입력은 알파 가격 EMA의 상대 비중, MinerBurned, 게이트뿐이다. 이 계산 경로(①–⑤)는 [확인, 소스]다. 알파 매수가 지속돼 상대 EMA가 오르면 몫이 커진다는 것은 식에서 나온다. 그러나 마케팅이나 관심이 매수와 가격 EMA를 실제로 움직인다는 주장은 [추론]이다. 기존 알파의 위임·재배치나 소셜 언급 자체는 가격 효과를 보장하지 않는다 ([보고서 7.1](<../reports/스킬 검사 서브넷 타당성 연구.md>)).

## 3. 비텐서가 주지 않는 것

| 주지 않는 것 | 이유 | 등급·근거 |
|---|---|---|
| 판정의 탈중앙성 | 소유자 핫키는 스테이크와 무관하게 항상 검증자 권한(permit)을 갖고, 루트 검증자는 등록 때 소유자에게 자동 childkey된다(위임된다) | [확인] [bittensor_fit 노트](<../research_notes/스킬 검사 서브넷 타당성 연구/bittensor_fit.md>) |
| 가중치 복사 방지 | sundae_bar 검증자들은 소유자 검증자의 가중치를 복사한다. 비텐서 자체 논문도 무임승차를 다룬다 | [확인] [sundae_bar](https://github.com/sundae-bar/bittensor-subnet), [weight copying](https://docs.bittensor.com/papers/BT-Consensus-based-Weights.pdf) |
| commit-reveal의 완전한 효과 | 순위가 안정적이면 지연 공개를 해도 복사가 이득이다. 왕좌 방식은 순위가 오래 안정적이다 | [확인] [codex 노트](<../research_notes/스킬 검사 서브넷 타당성 연구/codex_independent.md>); 적용 [추론] |
| 시험지의 분산 | 숨긴 시험지는 소유자가 쥔다. 다른 검증자는 마감 뒤 소유자에게서 받아 돌리거나(소유자 신뢰) 소유자 가중치를 복사한다. 설계 초안에서 아직 정하지 않았다 | [추론] [보고서 4.2](<../reports/스킬 검사 서브넷 타당성 연구.md>) |
| 운영 분산 | 운영 주체는 소유자 팀이다. 독립성은 "어느 검사기 업체에도 속하지 않는다"까지만 주장하고, 운영 주체와 이해상충은 공개 절차로 밝힌다 | [추론] |
| 매출 | 유료 고객이 확인된 벤치마크 서브넷은 없다 | [확인] [보고서 2.8](<../reports/스킬 검사 서브넷 타당성 연구.md>) |
| 발행의 안정성 | 루트의 발행 차단, 큰 참여자의 이탈, 스테이크가 보상을 끄는 구조 | [확인] [bittensor_fit 노트](<../research_notes/스킬 검사 서브넷 타당성 연구/bittensor_fit.md>), [Lui & Sun](https://arxiv.org/abs/2507.02951) |

## 4. 체인에 둘 것과 체인 밖에 둘 것

| 체인 위 (셋) | 체인 밖 (나머지 전부) |
|---|---|
| 제출 해시 커밋 | 시험지 생성과 저장 |
| 가중치 | 검사기 실행과 채점 |
| 보상 정산 | 라벨 판정, 이의 제기 |
| | 리더보드, 고객용 보고서와 API |

고객은 TAO를 만지지 않는다. 보고서는 검사기 이미지 다이제스트에 묶인 도입 검토 자료다. 고객 환경의 오탐률, CI 차단 정책, 타임아웃, 보고서 만료·철회 동작은 CI 파일럿에서 검증한 뒤 범위를 쓴다. Codex도 같은 운영 모델을 제안했다 [추론] ([codex 노트](<../research_notes/스킬 검사 서브넷 타당성 연구/codex_independent.md>)). 이렇게 나누면 서브넷을 접어도 벤치마크와 고객 관계는 남는다.

## 5. 대안과 비교

| 대안 | 더 잘하는 것 | 약점 | 근거 |
|---|---|---|---|
| 고정 상금 대회 (Kaggle, K Prize, AIxCC) | 상금이 안정적이고 법적으로 명확하다 | 회차마다 후원자가 필요하다. K Prize 우승 점수 7.5%, AIxCC 86% | [확인] [Register](https://www.theregister.com/2020/01/21/ai_kaggle_cheat/), [TechCrunch](https://techcrunch.com/2025/07/23/a-new-ai-coding-challenge-just-published-its-first-results-and-they-arent-pretty), [DARPA](https://darpa.mil/news/2025/aixcc-results) |
| 버그바운티 플랫폼 | 책임질 사람이 있고, 정답이 실제 취약점이다 | Code4rena 정리. curl은 확인율이 15% 넘던 데서 5% 아래로 떨어져 바운티를 끝냈다 | [확인] [The Block](https://www.theblock.co/news/regulation/2026-05-13-immufefi-absorb-code4rena-bug-bounty-customers-shutdown-decision-401179), [curl](https://daniel.haxx.se/blog/2026/01/26/the-end-of-the-curl-bug-bounty/) |
| 독립 시험소 | 기관 신뢰와 책임 있는 사람 | 업체 후원 구조다. MITRE 평가 참가는 30곳에서 11곳으로 줄었다 | [확인] [SE Labs](https://selabs.uk/blog/public-and-private-testing), [Techzine](https://www.techzine.eu/blogs/security/137280/why-did-so-many-security-vendors-abandon-mitres-stresstest) |
| 공개 정적 벤치마크 | 싸고 재현 가능하다 | 오염된다. OpenAI는 SWE-bench Verified 평가를 중단했다 | [확인] [OpenAI](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/), [SWE-rebench](https://arxiv.org/abs/2505.20411) |

정리하면 비텐서가 고유하게 주는 것은 셋이다. 회차마다 후원자가 없어도 되는 상시 보상, 허가 없는 참가, 결제와 커밋의 수단이다. 대안이 더 잘하는 것은 여섯이다. 안정적인 상금, 법적 명확성, 실제 정답, 책임질 사람, 토큰 위험이 없음, 기관 신뢰다 [추론] ([bittensor_fit 노트](<../research_notes/스킬 검사 서브넷 타당성 연구/bittensor_fit.md>)).

## 6. 정직한 결론

- **비텐서는 경쟁 보상 엔진이다. 중립성 장치가 아니다.** 측정에 후원자 없는 상시 경쟁 보상을 붙이는 수단으로 쓴다. 보상의 가치는 알파 가격에 달려 보장되지 않는다 [추론] ([보고서 결론](<../reports/스킬 검사 서브넷 타당성 연구.md>)).
- **중립성은 체인 밖에서 증명한다.** 측정 절차를 회차 전에 공개하고, 이의 제기 기간과 외부 감사를 두고, AMTSO 에이전트 시험 지침(2026-09-02 채택 [확인] [AMTSO 문서 목록](https://www.amtso.org/documents/))과 대조한다 [추론]. 아직 대조하지 않았다. "소유자가 시험지를 쥐니 탈중앙이 아니다"라는 반론은 맞다. 소유자 신뢰는 남는다 ([보고서 5.2](<../reports/스킬 검사 서브넷 타당성 연구.md>)).
- **"탈중앙 판정"이라고 말하지 않는다.** 사명 문장에도 "탈중앙"과 "토큰"을 쓰지 않는다 ([01-mission.md](01-mission.md)).
- **서브넷 없이도 운영할 수 있다.** 구매자 관문(G8)을 넘지 못하면, 서브넷 없이 공개 벤치마크와 측정 보고서로 운영하는 선택지가 있다. 등록 전에는 G1–G9가 모두 필수다. G8 없이 등록하는 예외는 사용자가 승인자·비용 한도·중단 조건을 적어 명시적으로 결정할 때만 있다 [추론] ([보고서 9.2](<../reports/스킬 검사 서브넷 타당성 연구.md>)).
- 메인넷 등록은 순서에서 마지막이다. 유일하게 되돌릴 수 없는 단계이기 때문이다 ([03-feasibility.md](03-feasibility.md), [07-dev-flow.md](07-dev-flow.md)).

## 확인하지 못한 것

- v494(릴리스 후보)가 메인넷에서 활성인지. 다만 v493과 v494 모두 같은 몫 규칙이라 결론은 같다 [확인] ([정정 기록](../notes/Q_bundle_corrections_20261201.md)).
- Etao 슬롯의 소각이 MinerBurned로 잡히는지 [보고서 8.2](<../reports/스킬 검사 서브넷 타당성 연구.md>).
- 숨긴 시험지를 다른 검증자와 어떻게 나눌지(소유자 단일 검증자 모델 여부). 설계에서 아직 정하지 않았다.
- 비텐서 마이너가 이 과제에 얼마나 빨리 모이는지. 오프체인에서는 시험할 수 없고 테스트넷이 일부만 대신한다.
- 우리 벤치마크가 AMTSO 에이전트 시험 지침(2026-09-02 채택 [확인] [AMTSO 문서 목록](https://www.amtso.org/documents/))을 따르는지. 아직 대조하지 않았다.

## 더 읽기

- [보고서 4절 왜 비텐서인가](<../reports/스킬 검사 서브넷 타당성 연구.md>), 0절 충돌 표 1·6·7행
- [정정 노트](<../research_notes/스킬 검사 서브넷 타당성 연구/corrections_main_session.md>), [묶음 정정 기록](../notes/Q_bundle_corrections_20261201.md)
- [bittensor_fit 노트](<../research_notes/스킬 검사 서브넷 타당성 연구/bittensor_fit.md>) — 배출·게이트·소유자 권한·비판
- [codex_independent](<../research_notes/스킬 검사 서브넷 타당성 연구/codex_independent.md>) — 체인 밖 운영 모델
- [B_landscape](../notes/B_landscape.md) — 체인 소스 판독(게이트, EMA, Gamma)
- 관련 장: [00-summary.md](00-summary.md), [03-feasibility.md](03-feasibility.md), [07-dev-flow.md](07-dev-flow.md), [08-risks.md](08-risks.md)
