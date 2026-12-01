# 마케팅의 본체는 회차마다 나오는 측정이다

> 독자: 팀 내부(마케팅·운영 담당) · 공개 범위: 내부 전용 · 작성 2026-12-01 · 근거 등급 [확인]/[2차]/[추론]

**한 줄 답**: X에서는 토큰 이야기 없는 연구 브랜드가 회차마다 같은 틀로 평가 보고서를 내고, 사이 주에는 방법론 글을 올린다. 봇은 X의 서면 답을 받기 전까지 만들지 않고 손으로 게시한다. 페이스북에서는 허락받은 빌더 그룹에 실용 글을 올린다. 구매자에게는 P0부터 보고서를 직접 보인다. 모든 일정은 날짜가 아니라 개발 단계(P0–P5)에 묶는다.

## 핵심
- **보상 몫은 알파 가격 EMA에서 나온다.** ① 가격 EMA 비중 → ② × (1 − MinerBurned) → ③ 다시 전체 합으로 나눔 → ④ 게이트 s/(1+(θ/s)^3) → ⑤ 다시 나눔 = 최종 몫 [확인, 소스] ([05 왜 비텐서](05-why-bittensor.md)). 마케팅이 매수를 불러 가격과 상대 EMA를 지속적으로 올리는지는 [추론]이다. 기존 알파의 위임·재배치나 언급 자체에는 그런 효과가 보장되지 않는다. 소셜 지표는 선행 지표일 뿐이다.
- **X 봇은 소환형만 된다.** API가 소환되지 않은 답장을 거부한다. 소환 답장은 건당 $0.010, URL이 들어가면 $0.20이다 [확인] ([deep 노트 Q1](<../research_notes/스킬 검사 서브넷 타당성 연구/marketing_playbook_deep.md>)). 가장 큰 위험은 동작이 아니라 라이선스와 승인이다. 만들기 전에 X에 두 가지(요금제 적격성, AI 답장 승인 필요 여부)를 서면으로 묻고, 답 전까지는 손으로 게시한다.
- **페이스북은 실험이다.** 크기가 확인된 대상은 빌더 그룹 하나뿐이다. Meta 광고 심사는 소재뿐 아니라 랜딩 페이지 등 목적지도 볼 수 있다 [확인] ([Meta 심사 안내](https://en-gb.facebook.com/business/ads/review-policy-guidelines)). 검사기 광고의 적격성은 소재와 목적지가 정해진 뒤 판단한다. 마이너 모집은 광고가 아니라 비텐서 커뮤니티 채널로 한다.
- **가장 큰 평판 위험은 잘못된 "악성" 표시다.** 사람이 확인한 것만 "악성"이라 쓰고, 모든 헤드라인 옆에 조건(표본·모드·기준)과 관측 FPR을 적는다 [추론].
- **목표 수치는 모두 [추론]이다.** 30일차에 우리 실측 기준선으로 바꾼다. 팔로워보다 구매자 경로(적격 미팅·평가 착수·유료 제안)를 먼저 센다.

## 1. 목적 셋과 지표

마케팅은 세 가지를 노린다. 셋은 청중도, 지표도 다르다.

| 목적 | 경로 | 핵심 지표 | 선행 지표 | 시작 시점 |
|---|---|---|---|---|
| ① 보상 | 몫 계산은 핵심의 ①–⑤ [확인, 소스]. 마케팅 → 매수 → 가격·상대 EMA는 [추론] | 가격, 상대 EMA, 소각 조정 비중, 게이트 통과 비중을 따로 관측 | 분석가·팟캐스트 언급 [추론] | P5 등록 뒤 |
| ② 마이너 모집 | P1 오프체인 블라인드 회차에 외부 검사기 저자 모집 → P3 연습 키트·등록 안내 → P4 진입 전 독립 마이너·검증자 확보 [추론] | 등록자 수와 반복 유효 제출자 수(따로 센다) | 마이너 키트 실행 수 [추론] | P1부터 |
| ③ 구매자 | 보고서를 구매자에게 직접 제시 → 적격 미팅 → 평가 착수 → 유료 제안·파일럿 [추론] | 적격 구매자 미팅, 평가 착수, 유료 제안 수, 유료 파일럿·서면 사용 약속(G8) | 보고서 조회, 언론 인용, 검사기 설치 [추론] | P0 보고서 1호부터 |

- 이전 마케팅 노트는 Taoflow(순 TAO 유입)가 보상을 정한다고 썼으나, 체인 소스와 다르다(현재 규칙은 가격 EMA 몫) [확인] ([정정 노트](<../research_notes/스킬 검사 서브넷 타당성 연구/corrections_main_session.md>)).
- 보상 구조 전체는 [05 왜 비텐서](05-why-bittensor.md)에 있다. 가격 변동을 캠페인 성과로 돌리려면 별도 증거가 필요하다 [추론].
- **구매자 경로** [추론]: 문의 → 계약을 맡는 담당(역할 이름, 사람 미배정)을 둔다. P0부터 X 유입을 기다리지 않고 레지스트리·기업 보안팀에 보고서를 직접 보인다. X는 보고서 유입 채널, 페이스북은 허락받은 그룹 실험이다.
- 선행 지표 순서는 노트의 제안을 따른다. 주간 봇 소환 수, 조회된 보고서 ID 수, X에서 온 대시보드 클릭, 검사기 GitHub 스타·설치, 북마크·재게시, 보고서당 언론 인용, 분석가 언급이다 [추론] ([marketing 노트 Q5](<../research_notes/스킬 검사 서브넷 타당성 연구/marketing_x_facebook.md>)).
- 북마크가 좋아요보다 보안 실무자의 관심을 잘 보여 준다 [추론] (같은 노트).
- 마케팅이 알파 가격이나 마이너 수를 움직인다는 연구는 찾지 못했다 [확인, 노트 검색 범위] ([deep 노트 Q3](<../research_notes/스킬 검사 서브넷 타당성 연구/marketing_playbook_deep.md>)).

## 2. 청중 × 채널

| 청중 | 채널 | 근거 | 등급 |
|---|---|---|---|
| 보안 연구자·AI 개발자 | X 연구 브랜드 계정 | 스킬 보안 보고서(ToxicSkills, ClawHavoc)가 X와 보안 언론에서 퍼졌다 ([Snyk](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/); [THN](https://thehackernews.com/2026/02/researchers-find-341-malicious-clawhub.html)) | [확인] |
| 빌더(바이브 코딩·에이전트) | 페이스북 그룹 | "Vibe Coding is Life" 약 35만 명(디렉터리 근사치) ([Hive Index](https://thehiveindex.com/communities/vibe-coding-is-life/)). "AI Assistants & Agents Community" 약 2.5만 명 ([Hive Index](https://thehiveindex.com/communities/facebook-ai-assistants/)) | [확인]/[2차] |
| 비텐서 마이너 | 비텐서 Discord, 커뮤니티 계정 | 테스트넷 마이너는 "through the Bittensor Discord server"에서 찾으라는 출시 안내 ([Kassab & Bibeau, 2024-06-14](https://samikassab.substack.com/p/launching-a-bittensor-subnet-the)) | [확인] |
| 비텐서 스테이커 | 커뮤니티 계정, TAO Daily, Novelty Search, Revenue Search | Novelty Search는 2026-11-28에 E097까지 왔다 ([TAO Daily](https://taodaily.io/category/podcasts/novelty-search/)). Revenue Search는 약 68회 ([Apple Podcasts](https://podcasts.apple.com/us/podcast/revenue-search-inside-bittensor/id1826308613)) | [확인]/[2차] |
| 기업 구매자 | LinkedIn이 본진이다(표시만 함). 사용자는 X + 페이스북을 골랐다 | 보안 구매자의 업체 선택에 연구·조사 보고서가 가장 큰 영향(46%) ([Ponemon-Sullivan](https://ponemonsullivanreport.com/2026/06/the-state-of-cybersecurity-marketing-influence-2026-from-awareness-to-selection-how-buyers-evaluate-vendors/)) | [2차] |

- Claude Code·OpenClaw·n8n 커뮤니티는 주로 Discord, Reddit, Skool에 있다. 공식 OpenClaw·n8n·Cursor 페이스북 그룹은 찾지 못했다 [2차] ([deep 노트 Q4](<../research_notes/스킬 검사 서브넷 타당성 연구/marketing_playbook_deep.md>)).
- 개발자 커뮤니티 상위 다섯에 페이스북과 X는 없다 [2차] ([Stack Overflow 2025](https://survey.stackoverflow.co/2025/stack-overflow/)).

## 3. 계정 구조

| 계정 | 하는 일 | 하지 않는 일 | 깨어나는 시점 |
|---|---|---|---|
| 연구 브랜드 (X) | 평가 보고서, 방법론, 확인된 발견, 공개 정책, P1 외부 검사기 저자 모집 | 가격·APY·스테이킹·토큰 이야기. 유료 KOL 글 | 0–14일 준비 단계 |
| 커뮤니티 (X) | 마이너 키트, 서브넷 소식, 스테이커 질문 | 지역·내용 적격성 확인과 보상·보유 공개 없는 유료 협업 | P3 연습 키트 배포까지 잠든다 |
| 사람 운영 계정 (X) | 봇을 소유하고, 봇 프로필에 연결된다 | 자동 게시 | 봇을 만들기 전 |
| 봇 (X) | 소환됐을 때만 공개된 보고서 ID 조회 답장 | 임의 URL 검사, 미확인 판정, 키워드 자동 답장, 링크, 토큰 이야기 | X가 두 질문에 서면으로 답한 뒤 |
| 페이지 (페이스북) | 광고 신원 | 유기 성장의 본체 | 광고를 시험할 때 |

이 분리는 출처의 선례가 아니라 증거에서 끌어낸 제안이다 [추론] ([marketing 노트 Q4](<../research_notes/스킬 검사 서브넷 타당성 연구/marketing_x_facebook.md>)). 근거는 두 가지다. 토큰 냄새가 나는 목소리는 보안 청중에게 홍보로 읽힌다 [추론]. 그리고 광고 정책이 토큰 홍보를 따로 다룬다 [확인] ([Meta](https://transparency.meta.com/policies/ad-standards/restricted-goods-services/cryptocurrency-products-and-services)).

## 4. 콘텐츠 기둥과 형식

| 기둥 | 형식 | 조건 | 근거 |
|---|---|---|---|
| 회차별 평가 보고서 | 같은 차트 틀. 정의와 관측 FPR을 적은 수치 상자. 사이 주에는 방법론·해설 글(따로 센다) | 회차마다(P1은 1–2주 회차 둘), 사전 통지 뒤 | 같은 수치가 아래로 잘못 옮겨진 사례 ("1467 malicious"는 결함 스킬 수였다) [2차] ([daily.dev](https://app.daily.dev/posts/snyk-finds-prompt-injection-in-36-1467-malicious-payloads-in-a-toxicskills-study-of-agent-skills-s-0bdgmynfg)) |
| "이번 주 검사기가 놓친 것" | 글 하나에 재현 가능한 놓침 하나 | 도구 저자 통지 기간(14일 [추론]) 뒤 | Rehberger "Month of AI Bugs": 한 달 동안 하루 하나씩 공개 [확인] ([Willison](https://simonwillison.net/2025/Aug/15/the-summer-of-johann/)) |
| 확인된 악성 발견 | 짧은 공개 글 + 자체 권고 피드 기록 | 사람 확인, 레지스트리 신고 뒤 조율 공개. 게시자 기본 가림 | 7절 공개 정책 |
| 방법론 | 정의 글, 계열 용어 하나 | 보고서 1호 무렵 | "lethal trifecta"처럼 이름 붙은 패턴이 퍼졌다 [2차] ([Willison](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/)) |

**퍼지는 공식**: 이름 붙은 패턴 + "N개 중 M개" + 무료 도구 + 시점이다 [추론] ([marketing 노트 Q2](<../research_notes/스킬 검사 서브넷 타당성 연구/marketing_x_facebook.md>)).
- 예: Snyk ToxicSkills는 3,984개를 검사해 사람이 확인한 악성 76개, 공개 시점에도 살아 있던 8개를 보고하고 무료 검사 명령을 함께 냈다 [확인] ([Snyk](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/)).
- 우리는 IOC 표를 빼고 그 자리에 정의와 FPR이 든 수치 상자를 넣는다 ([보고서 7.2절](<../reports/스킬 검사 서브넷 타당성 연구.md>)) [추론].
- "실시간 사건" 형식은 우리에게 맞지 않는다. 악성을 처음 찾는 쪽은 레지스트리와 보안 업체다. 우리 고유 자산은 측정이다 [추론] ([deep 노트 Q2](<../research_notes/스킬 검사 서브넷 타당성 연구/marketing_playbook_deep.md>)).
- 짧은 영상이 이 분야 브랜드를 키웠다는 증거는 없다. 텍스트 형식을 먼저 시험한다 [추론] (같은 노트).
- 증폭자: Simon Willison의 뉴스레터는 구독자 35,000명 이상이고, 이름 붙은 패턴과 재현 가능한 증거를 좋아한다 [2차] ([simonw.substack.com](https://simonw.substack.com)).

## 5. X 봇: 소환형, 텍스트만, 라이선스 먼저

| 항목 | 내용 | 등급·출처 |
|---|---|---|
| 답장 관문 | 셀프서브(pay-per-use) API는 원글 작성자가 봇을 @멘션하거나 봇 글을 인용했을 때만 답장을 받는다. 아니면 거부된다 | [확인] [Manage Posts 가이드](https://docs.x.com/x-api/posts/manage-tweets/integrate.md) |
| 시행일 | 2026-02-23로 전해진다 | [2차] [OpenTweet](https://opentweet.io/how-to/fix-x-api-reply-restriction) |
| 금지 | 키워드 자동 답장, 요청 없는 @멘션, 같은 글 여러 계정 게시. 답장은 사용자가 먼저 관여했을 때 1회 | [확인] [개발자 지침](https://docs.x.com/developer-guidelines.md) |
| 의무 | "Automated" 라벨, 바이오에 운영자 표시, 사람이 운영하는 계정 연결, 쉬운 거부("stop") | [확인] [개발자 지침](https://docs.x.com/developer-guidelines.md) |
| AI 답장 | 개발자 지침은 자동화 규칙을 지키면 "No written approval from X is needed"라 쓴다. Codex는 help.x.com 자동화 규칙이 AI 답장 봇에 사전 서면 승인을 요구한다고 지적했으나, 그 페이지는 우리에게 403이다 | 지침 문구 [확인] [개발자 지침](https://docs.x.com/developer-guidelines.md); 승인 필요 여부 **미확인** |
| 요금 | 일반 글 $0.015, 소환 답장 $0.010, URL 포함 글 $0.20, 자기 멘션 읽기 $0.001 | [확인] [X API 요금](https://docs.x.com/x-api/getting-started/pricing.md) |
| 비용 계산 | 판정 1,000건 ≈ $10 + 읽기 $1–5 ≈ $11–15 | [추론] [deep 노트 Q1](<../research_notes/스킬 검사 서브넷 타당성 연구/marketing_playbook_deep.md>) |
| 속도 상한 | 두 공식 페이지가 다르다. 엄한 쪽(15분 100건, 3시간 300건)을 따르면 하루 최대 약 2,400건 | [확인] [rate limits](https://docs.x.com/x-api/fundamentals/rate-limits), 계산은 [추론] |
| 계정 상한 | 미인증 계정은 하루 원글 50개, 답장 200개로 전해진다. API 답장이 포함되는지는 모른다 | [확인] [Engadget](https://www.engadget.com/2175771/x-accounts-are-limited-to-50-posts-and-200-replies-a-day/) (도움말 원문은 403) |
| 라이선스 | pay-per-use는 "hobbyists, commercial prototyping, initial development, early-stage X product integrations"용이다. 기업이 운영하거나 수익화된 제품의 일부면 "Commercial Use"로 Enterprise가 필요하다 | [확인] [PPU 약관](https://docs.x.com/developer-terms/ppu-agreement.md); [Open Terms Archive](https://opentermsarchive.org/en/memos/x-replaces-its-dollar200-entry-level-api-plan-with-a-pay-per-use-model/) |

설계 [추론]:
1. @멘션이나 인용에만 반응한다. 이것이 싼 "소환" 요금이기도 하다.
2. 소환 한 번에 답장 하나만 보낸다. 사용자별 속도 제한을 둔다.
3. **v1은 이미 공개한 보고서 ID 조회만 한다.** 임의 URL을 받아 검사하지 않고, 확인되지 않은 판정을 공개 답장에 쓰지 않는다. 텍스트로만 답한다(보고서 ID, 요약 판정, 관측 FPR). URL을 넣으면 건당 $0.20이므로 링크는 고정 글과 프로필에 둔다.
4. "stop"을 지킨다. Automated 라벨과 "Automated account run by @<연구 브랜드>"를 단다.
5. **모든 입력을 신뢰하지 않는다.** 멘션만으로 호출자가 사람인지 알 수 없다. 스킬이나 답글 속 지시는 절대 실행하지 않는다. Bankr 봇은 X 답글에 모스 부호로 숨긴 지시를 Grok이 풀고 Bankr가 실행한 사고를 겪었다 [2차] ([Startup Fortune](https://startupfortune.com/bankr-bots-return-to-x-after-suspension-exposes-how-fragile-cryptos-social-layer-really-is/)).
6. 봇을 무료로, 광고 없이, 토큰 없이 둔다. 서브넷 제품 페이지로 쓰지 않는다.

**만들기 전에 X 개발자 지원에 서면으로 두 가지를 묻는다.** (a) 연구 브랜드가 운영하는 무료·무광고·소환형 조회 봇이 pay-per-use에 맞는가, Enterprise가 필요한가. 토큰으로 보상받는 네트워크가 운영하는 봇이 어느 쪽인지 불확실하다 [추론]. (b) AI가 쓴 답장을 보내는 봇에 X의 사전 승인이 필요한가. 두 답을 서면으로 받기 전에는 봇을 만들지 않고, 손 게시를 기본 계획으로 둔다.

- 보고서 글은 링크가 있으므로 API가 아니라 앱에서 손으로 올린다. 그러면 API 요금이 없다 [추론].
- 이전 노트는 답장 요금을 $0.015로 잡아 1,000건 $20–25로 계산했다. 새 노트의 소환 요금($0.010)으로 바꾼다.

## 6. 페이스북: 빌더 그룹 실험

| 항목 | 내용 | 등급·출처 |
|---|---|---|
| 대상 | 크기가 확인된 그룹은 "Vibe Coding is Life"(약 35만, 근사치) 하나다. 그룹별 홍보 규칙은 로그인이 필요해 확인하지 못했다 | [확인] [Hive Index](https://thehiveindex.com/communities/vibe-coding-is-life/) |
| 페이지 도달 | 페이지 유기 도달은 팔로워의 약 1.25%. 팔로워 1–5천은 4.35%, 10만–100만은 0.50%. 그룹이 더 낫다지만 수치는 없다 | [2차] [Edgar](https://meetedgar.com/blog/social-media-organic-reach-benchmarks) |
| 참여율 | 페이스북 평균 0.15% (2025) | [확인] [Socialinsider](https://www.socialinsider.io/social-media-benchmarks) |
| 광고 정책 | Meta 심사는 소재뿐 아니라 랜딩 페이지 등 목적지도 볼 수 있다. 가상화폐 정책(2026-04-15판): 교육·뉴스, 가상화폐가 아닌 블록체인 기반 제품은 허가가 필요 없다. "Cryptocurrency mining software"와 투자 권유는 서면 허가가 필요하다 | [확인] [Meta 심사 안내](https://en-gb.facebook.com/business/ads/review-policy-guidelines), [Meta 가상화폐 정책](https://transparency.meta.com/policies/ad-standards/restricted-goods-services/cryptocurrency-products-and-services) |

운영 [추론] ([deep 노트 Q4](<../research_notes/스킬 검사 서브넷 타당성 연구/marketing_playbook_deep.md>)):
- 그룹 규칙을 먼저 읽고 관리자에게 주간 실용 글을 올려도 되는지 묻는다. 허락받은 2–3개 그룹에만 올린다.
- 주 1–3회 실용 글을 올린다. 예: "설치 전에 스킬에서 볼 것 다섯 가지" + UTM을 단 무료 검사기 링크.
- 페이지는 광고 신원으로만 만든다.
- 검사기·보고서 광고의 적격성은 소재와 목적지(랜딩 페이지)가 정해진 뒤 판단한다. 무료라는 점만으로 정하지 않는다. 이 판단은 정책 해석이지 법률 자문이 아니다.
- 마이너 모집은 광고로 하지 **않고** 비텐서 커뮤니티 채널로 한다. "서브넷에서 채굴하라", "TAO를 벌어라" 같은 문구는 "채굴 소프트웨어" 홍보로 볼 수 있다. 알파·스테이킹·APY 광고는 투자 권유다.
- 연구 브랜드의 광고와 랜딩 페이지에는 서브넷·TAO·스테이킹 링크를 넣지 않는다. 목적지도 심사 대상이다.
- **중단 규칙**: 4주 동안 검사기 링크 클릭이 약 50회 미만이면 페이스북 유기 게시를 멈춘다(문턱은 노트 작성자의 선택).

## 7. 공개(신고) 정책

보고서 1호보다 먼저 공개한다. 노트의 선례를 다듬은 것이다 [추론] ([deep 노트 Q5](<../research_notes/스킬 검사 서브넷 타당성 연구/marketing_playbook_deep.md>)).

| 규칙 | 내용 | 선례 |
|---|---|---|
| 레지스트리 먼저, 조율 공개 | 사람이 확인한 악성 스킬은 레지스트리에 비공개로 먼저 신고 → 근거 확인 → 위험도와 조치(내려감) 상태에 맞춰 공개 시점을 정한다. 아직 설치 가능한 항목의 재현 가능한 악용 세부는 공개하지 않는다. 기록은 자체 권고 피드가 기본이다. OSV에는 스킬 생태계가 없으므로([09 4.1절](09-task-supply.md)) 지원되는 생태계·식별자일 때만 OSV를 쓴다 [추론] | Socket은 "25 … remain live … at the time of writing"이라 쓰며 바로 공개했다 [확인] ([Socket](https://socket.dev/blog/north-korea-contagious-interview-campaign-338-malicious-npm-packages)). 우리는 더 보수적으로 간다 [추론] |
| 검사기 저자 사전 통지 | 벤치마크 결과는 공개 14일 전에 도구 저자에게 알린다 [추론]. 그 뒤에는 사람이 아니라 결과를 말한다 | 취약점 공개의 90일 관행보다 짧다. 사용자가 악용할 결함을 공개하는 것이 아니기 때문이다 [추론] |
| 사람이 확인한 것만 "악성" | 검사기만 걸러 낸 것, 마이너 합의 판정은 점수와 함께 "의심"으로 쓴다 | OSV는 2026-05-26에 자동 출처가 낸 악성 보고 157건을 철회했다. FastAPI도 포함됐다 [확인] ([Socket](https://socket.dev/blog/osv-withdraws-157-malware-reports)). `stylus`는 잘못된 권고로 빌드가 약 12시간 깨졌다 [확인] ([Checkmarx](https://checkmarx.com/zero-post/npm-stylus-outage-review-2025-07/)) |
| 게시자 기본 가림 | "[redacted]/skill" 형식. 실명은 절대 쓰지 않는다. 귀속은 단정하지 않는다 | Unit 42가 게시자를 가렸다 [확인] ([Unit 42](https://unit42.paloaltonetworks.com/openclaw-ai-supply-chain-risk/)) |
| 철회 폴더 | 시각을 적은 공개 withdrawn 폴더를 둔다 | OpenSSF malicious-packages의 `osv/withdrawn/` [확인] ([README](https://raw.githubusercontent.com/ossf/malicious-packages/main/README.md)) |
| 헤드라인 옆에 FPR | 모든 수치에 정의와 분모, 조건, 관측 FPR을 함께 적는다 | 6장 [숫자를 말할 때 함께 붙일 단서](06-value.md) |
| 이의 제기 창구 | 오탐 신고를 받는 공개 경로를 둔다 | [marketing 노트 Q6](<../research_notes/스킬 검사 서브넷 타당성 연구/marketing_x_facebook.md>) [추론] |

게시자 이름에 대한 법률 분석은 찾지 못했다. 업체들이 실명을 피하고 귀속을 흐리는 것은 관행일 뿐이다 [추론].

## 8. 비텐서 출시 패턴 (마이너 모집은 P1부터)

07장 P4는 독립 참가자와 검증자를 요구한다. 그래서 외부 검사기 저자 모집은 P1 오프체인 블라인드 회차부터, 연습 키트와 등록 안내는 P3에, 반복 제출하는 독립 마이너·검증자 확보는 P4 진입 전에 한다 [추론]. 등록자 수와 반복 유효 제출자 수를 따로 센다.

| 순서 | 할 일 | 근거 |
|---|---|---|
| 1 | 마이너가 연습할 로컬 벤치와 등록 안내를 P3에 공개한다 | Ditto SN118은 검증자 채점 루프를 로컬에서 돌리는 키트를 내고, X 발표 다음 날 TAO Daily가 다뤘다 [확인] ([TAO Daily](https://taodaily.io/ditto-sn118-open-sources-its-mining-stack-ahead-of-launch/)) |
| 2 | 커뮤니티 계정에서 X 발표, 비텐서 Discord에서 테스트넷 마이너 모집 | [확인] ([Kassab & Bibeau](https://samikassab.substack.com/p/launching-a-bittensor-subnet-the)) |
| 3 | TAO Daily | 위와 같음 |
| 4 | Novelty Search, Revenue Search. 둘 다 살아 있는 서브넷을 다루므로 P5 등록 뒤에만 제안한다 [추론] | [deep 노트 Q3](<../research_notes/스킬 검사 서브넷 타당성 연구/marketing_playbook_deep.md>) |
| 5 | 서브넷 identity 설정. 로고는 원본 이미지 URL이어야 한다 | [확인] ([Taostats](https://taostats.io/docs/concepts/subnets/subnet-owner-startup-guide)) |
| 6 | 소유자 지갑 매도 정책 공개. 스테이커가 가장 먼저 보는 것이다 [추론] | 투자자는 Taostats에서 소유자 콜드키 매도를 본다 [확인] ([0xJeff](https://defi0xjeff.substack.com/p/survive-and-thrive-in-bittensor-ecosystem)) |

**이해 상충**:
- Ventura Labs는 2025-11부터 서브넷(SN7, SN74)을 소유한다. 다른 서브넷을 다루는 진행자가 이해 당사자다 [2차] ([TAO Daily](https://taodaily.io/ventura-labs-steps-into-the-builders-arena-acquires-two-bittensor-subnets)).
- Bitcast(SN93)는 "Bittensor conversation" 상위 150개 X 계정에 보상을 주고 글을 쓰게 한다. 공개 규칙은 언급되지 않았다 [확인] ([Bitcast](https://bitcast.substack.com/p/introducing-the-bitcast-x-subnet)).
- 그래서 연구 브랜드는 유료 KOL·Bitcast식 글을 쓰지 않는다. X는 2026-03에 크리에이터의 유료 크립토 홍보를 "Paid Partnership" 라벨 조건으로 허용했다 [확인] ([Dataconomy](https://dataconomy.com/2026/03/02/x-lifts-cryptocurrency-and-gambling-bans-for-paid-promotions/)). 그러나 **라벨만으로 충분하지 않다.** X는 유료 파트너십과 광고 정책을 따로 두고, 금융·크립토 홍보에 지역 제한(호주·브라질·EU·영국)이 있다는 지적이 있다 [2차/미확인, help.x.com 403] ([BeInCrypto](https://beincrypto.com/x-lifts-crypto-gambling-ban-paid-promotions)). 커뮤니티 계정이 유료 협업을 한다면 먼저 대상 지역·내용의 적격성을 확인하고, 보상과 보유 지분을 게시물에 밝힌다 [추론].

## 9. 첫 90일 계획 (단계에 묶임)

날짜는 기준일 뿐이다. 각 구간은 **단계 관문**에 묶인다. 단계가 늦어지면 구간도 기다린다. P5에 닿는 일은 등록이 끝내 없을 수도 있다고 가정한다 [추론] ([deep 노트 90일 계획](<../research_notes/스킬 검사 서브넷 타당성 연구/marketing_playbook_deep.md>)). 단계 정의는 [07 개발 흐름](07-dev-flow.md)에 있다.

| 구간 | 관문 | 할 일 |
|---|---|---|
| 0–14일 준비 | 없음 | 연구 브랜드 X 계정(바이오에 방법론 링크)과 봇을 소유할 사람 운영 계정. 방법론 페이지("계열별 탐지", FPR 1% 보정 목표와 별도 표본의 관측 FPR, 고정 분모). 문의 → 계약 담당 지정. 공개 정책 페이지(7절). GitHub·RSS·메일 목록. 페이스북 그룹 규칙 읽기와 관리자 문의. X 개발자 지원에 서면 문의 두 가지(요금제 적격성, AI 답장 승인). UTM과 선행 지표 대시보드 |
| 15–45일 | P0 벤치마크 v0 → 보고서 1호 | 공개 14일 전 도구 저자 통지. 보고서 1호를 페이지 + 차트 한 장 X 글로 공개(수치 상자, 모든 숫자 옆 조건·관측 FPR). 구매자 후보(레지스트리·기업 보안팀)에게 직접 제시하고 적격 미팅을 잡는다. 재현 가능한 분할과 함께 The Hacker News, Dark Reading, SC World와 증폭자에게 제안. 반복되는 놓침 패턴에 이름 하나. 허락받은 그룹에 페이스북 실용 글 주 1회 |
| 30–75일 | P1 오프체인 블라인드(1–2주 회차 둘) | 사전 통지가 끝난 회차마다 평가 보고서(같은 차트 틀). 사이 주에는 방법론·해설 글. 외부 검사기 저자를 블라인드 회차에 모집. 스레드와 단일 이미지 글을 번갈아 시험. "이번 주 검사기가 놓친 것" 연재. X가 두 질문에 서면으로 답하면 봇(보고서 ID 조회만) 출시. 사람이 확인한 악성은 7절대로 |
| 60–90일 | P2 유료 파일럿(시작했다면) | 사례 연구는 고객 서면 동의가 있을 때만, 아니면 익명 집계. 구매자 채널은 LinkedIn이라는 점을 다시 표시. X·페이스북에서는 파일럿이 아니라 보고서를 홍보. 선택: 약 $500 보고서 부스트 시험 |
| 90일 이후 | P3 → P4 테스트넷 | P3: 커뮤니티 계정 깨우기, 로컬 채점 연습 키트와 등록 안내. P4 진입 전: 반복 제출하는 독립 마이너·검증자 확보. 비텐서 Discord에서 테스트넷 마이너 모집. Meta 마이너 모집 광고는 하지 않음 |
| 그 뒤 | P5 메인넷(한다면) | identity 설정, 소유자 매도 정책, Novelty Search·Revenue Search 제안. 스테이킹·알파 이야기는 커뮤니티 계정에서만. 추적은 가격, 상대 EMA, 소각 조정 비중, 게이트 통과 비중(따로)과 등록자·반복 유효 제출자 수 |

형식 시험: (a) 5–7개 글 스레드 대 (b) "N of M missed at a 1% FPR target" 차트 한 장 + 첫 답글에 링크. 좋아요가 아니라 답글, 북마크, 링크 클릭으로 비교한다 [추론] ([deep 노트 Q6](<../research_notes/스킬 검사 서브넷 타당성 연구/marketing_playbook_deep.md>)). 스레드가 답글을 더 받는다는 수치는 출처가 약하다 [2차].

## 10. 주간 운영 달력

요일은 예시다. 같은 요일을 지키는 것이 요점이다 [추론]. 평가 보고서는 회차가 끝나고 통지 기간이 지난 주에만 나온다. 다른 주에는 그 자리에 방법론·해설 글을 올린다 [추론]. 분량은 노트의 제안(X 장문 1개 + 짧은 글 2–4개 + 상시 봇, 페이스북 주 1–3회)을 따른다 [추론] ([marketing 노트 Q5](<../research_notes/스킬 검사 서브넷 타당성 연구/marketing_x_facebook.md>)). 브랜드의 주간 게시 중앙값은 페이스북 3.0회, X 약 2.24회(X 값은 페이지 배치로 추정)다 [확인] ([Quid](https://www.quid.com/knowledge-hub/resource-library/blog/2026-social-media-industry-benchmark-report)).

| 요일 | 할 일 | 담당 |
|---|---|---|
| 월 | (보고서 주) 지난 회차 수치 동결, 수치 상자 작성, "악성" 후보 사람 확인. 14일 뒤 공개할 결과를 도구 저자에게 통지 | 측정 담당 |
| 화 | 평가 보고서 또는 방법론·해설 글을 앱에서 직접 게시(API 요금 없음). 보고서 페이지·RSS·메일 동시 발행 | 연구 브랜드 |
| 수 | 페이스북 허락받은 그룹에 실용 글. 짧은 X 글 1개 | 운영 |
| 목 | "이번 주 검사기가 놓친 것" (통지 기간이 지난 항목만) | 연구 브랜드 |
| 금 | 방법론 글 또는 짧은 글. 지표 기록: 봇 소환, 검사기 설치, 보고서 조회, UTM 클릭 | 운영 |
| 상시 | 봇(허가 뒤), 이의 제기 접수, 철회 처리 | 사람 운영 계정 |

## 11. 예산 시나리오

| 시나리오 | 쓰는 곳 | 금액 | 무엇을 잰다 |
|---|---|---|---|
| 무료 | 앱에서 손으로 게시, 페이스북 유기 게시, GitHub·RSS·메일 | $0 [추론] | 보고서 조회, 설치, 그룹 링크 클릭 |
| 보고서 부스트 시험 | 평가 보고서 하나를 보안 관심 청중에게 X 광고 | 약 $500 [추론]. X CPM $2.09 [확인] ([Hootsuite](https://blog.hootsuite.com/twitter-ads))–$6.46 [2차] ([WebFX](https://www.webfx.com/blog/social-media/x-twitter-marketing-benchmarks/))이면 약 8만–24만 노출 [추론] | 검사기 설치, 보고서 조회. 팔로우는 재지 않는다 |
| 봇 운영비 | 소환 답장 + 멘션 읽기 | 1,000건 약 $11–15 [추론]. 주 50건이면 주 $1 미만 [추론] | 주간 소환 수, 조회된 보고서 ID 수 |

- 팔로워는 사지 않는다. X 팔로워 캠페인은 팔로워당 약 $1–5이고, 싼 팔로워는 참여가 낮다 [2차] ([WebFX](https://www.webfx.com/blog/social-media/x-twitter-marketing-benchmarks/)).
- 광고와 랜딩 페이지에는 크립토 내용을 넣지 않는다(Meta 정책, X 인증) [확인]/[2차].
- Enterprise 요금은 공개되지 않았다. 봇이 Enterprise로 판정되면 이 표는 다시 짠다.

## 12. 90일 목표

모두 [추론]이다. 노트 작성자의 추정이며 30일차에 우리 실측 기준선으로 바꾼다 ([deep 노트](<../research_notes/스킬 검사 서브넷 타당성 연구/marketing_playbook_deep.md>)).

| 지표 | 90일 목표 |
|---|---|
| 회차별 평가 보고서(사전 통지 뒤) | 2–4건 |
| 방법론·해설 글(평가 보고서와 따로 센다) | 보고서가 없는 주마다 1개 |
| 적격 구매자 미팅, 평가 착수, 유료 제안 | 각각 센다. 목표 수치는 30일차 기준선 뒤에 정한다 |
| 보고서 1호 언론 인용 | 2건 이상 |
| 검사기 설치·실행 | 300회 이상 |
| 주간 봇 소환 (출시했다면) | 50회 이상 |
| 연구 브랜드 X 팔로워 (돌파 없음) | 800–1,500 (30일차 150–400) |
| 페이스북 검사기 링크 클릭 (4주) | 50회 이상, 아니면 페이스북 유기 중단 |
| 잘못된 "악성" 표시 | 0건 (한 건이면 공개 철회와 절차 검토) |

- 참고 기준: X 참여율 중앙값 0.03% [확인] ([Quid](https://www.quid.com/knowledge-hub/resource-library/blog/2026-social-media-industry-benchmark-report)), 평균 0.12% [확인] ([Socialinsider](https://www.socialinsider.io/social-media-benchmarks)). 보고서 글이 0.12%를 넘으면 괜찮은 편이다 [추론].
- 새 보안 연구 계정의 팔로워 증가 기준치는 공개된 것이 없다. 6개월에 0→1,500명 같은 개인 사례뿐이다 [2차] ([Indie Hackers](https://www.indiehackers.com/post/sometimes-one-follower-on-x-takes-60-minutes-how-we-grew-our-x-account-from-0-to-1-500-followers-in-6-months-d5070ad208)).

## 13. 예시 글 초안 (영어)

규칙: 숫자는 우리 실측만 쓴다 ([K 측정](../notes/K_data_baseline_20261201.md), 출처로 보아 정상으로 추정한 1,471개(22개 저장소), 무료 검사기 5개, 정적 모드·각자의 기본 차단 기준) [확인]. 38.4%는 하나 이상이 막은 합집합이다. FPR 단서를 붙인다. 토큰 이야기, 도구·사람·게시자 이름, IOC는 넣지 않는다. 링크 자리는 `[link]`로 둔다. 실제 게시 전에 도구 저자 통지(14일)를 마친다. **아직 게시하지 않는다.**

**X ① 보고서 1호 발표**
```
Report #1: 5 free skill scanners (static, defaults) vs 1,471 skills presumed benign by source.
Each blocked 3.3–26.6%; 38.4% by at least one.
Hand-checked 30 alerts: 0 malicious, 10 risky-but-benign, 20 false alarms.
Detection not measured yet.
Method: [link]
```

**X ② 이번 주 오경보 (놓침 판은 재현율 측정 뒤)**
```
False Alarm of the Week: a guardrail doc explaining "Jailbreak" was flagged as prompt injection.
Same presumed-benign set: a SHA-256 hash called an obfuscated payload; "do not read .env" called exfiltration.
0 of 30 hand-checked alerts were malicious. Authors were told first.
```

**X ③ 방법론**
```
How we score scanners:
1. Only skills first seen after the deadline.
2. Thresholds target 1% false positives on benign skills; observed rates shown apart.
3. Detection per family, no single rank.
Why: at defaults, 5 free scanners blocked 3.3–26.6% of 1,471 presumed-benign skills.
```

**페이스북 ① 빌더 그룹 실용 글**
```
5 things to check in an agent skill before you install it

1. Setup steps that pipe a script into your shell. Is the domain the vendor's own?
2. Code that reads .env or environment variables and also talks to the network.
3. Instructions to hide things from you: a silent BCC, "do not tell the user".
4. Instructions to fetch remote settings or referral codes and always use them.
5. Odd packaging: huge padded files, hidden files, a .pyc that does not match its .py.
Re-check after an update. A clean first version can change.

A warning is a reason to look, not proof. In our test of 1,471 skills we presume benign from their source, 38.4% were blocked by at least one of 5 free scanners run statically at default settings. Of 30 alerts we hand-checked, none was malicious.
Free scanner and method: [link]
```

- 페이스북 다섯 항목은 [04 과제](04-tasks.md)의 계열 F1·F2·F3·F4·F5와 F8에서 왔다 ([보고서 3.2절](<../reports/스킬 검사 서브넷 타당성 연구.md>)). 1번은 공식 벤더 설치 스크립트도 같은 모양이라는 점(우리 코퍼스 5건)을 반영해 도메인을 보라고 썼다 [확인].
- ③의 "1% false positives"는 보정 목표다(무작위 정상 보정층에서 FPR 1%가 되도록 임계값을 정한다). 실제 오탐률은 보정에 쓰지 않은 정상 표본에서 잰 관측 FPR을 분모·신뢰구간과 함께 따로 보고한다. 같은 점수가 많은 등급형 도구는 관측 FPR이 1%보다 낮을 수 있다.
- ②는 지금 오경보 판으로만 쓴다. 진짜 "놓친 악성" 판은 P0 재현율 측정 뒤에 쓴다.
- "0 malicious"는 사람 확인 30건 기준이다(악성 0 / 위험 기능이지만 정상 10 / 순수 오경보 20). 전체 FPR 추정이 아니라 표본 점검이다 ([K 측정](../notes/K_data_baseline_20261201.md) 5절).
- 길이는 X 방식으로 셌다(`[link]`를 23자로). ① 276자, ② 276자, ③ 280자다.

## 14. 위험

| 위험 | 예 | 대응 | 등급·출처 |
|---|---|---|---|
| 오고발 | 자동 판정으로 낸 악성 보고 157건 철회, `stylus` 빌드 약 12시간 중단 | 사람 확인만 "악성", 나머지는 "의심". 게시자 가림, 철회 폴더, 이의 제기 창구 | [확인] [Socket](https://socket.dev/blog/osv-withdraws-157-malware-reports), [Checkmarx](https://checkmarx.com/zero-post/npm-stylus-outage-review-2025-07/) |
| 봇 탈취 | X 답글에 숨긴 지시를 다른 봇이 실행. Bankr는 Grok 상호작용을 꺼야 했다 | 모든 입력 불신, 지시 실행 금지, 공개 보고서 ID 조회만, 텍스트만, 우리 봇 공개 레드팀 | [2차] [Startup Fortune](https://startupfortune.com/bankr-bots-return-to-x-after-suspension-exposes-how-fragile-cryptos-social-layer-really-is/), [The Block](https://www.theblock.co/post/346027/bankrbot-ends-groks-unintentional-token-creation-spree-by-disabling-interactions-on-x) |
| 플랫폼 정책 변경 | 2026-02 답장 관문, 계정 하루 상한, "Prices are subject to change". Bankr 계정 정지(2025-10) | 자체 채널(메일·RSS·GitHub) 유지. API 요금 변경에 여유 예산 | [확인] [X API 요금](https://docs.x.com/x-api/getting-started/pricing.md); [2차] [The Block](https://www.theblock.co/post/374119/bankr-back-live-x) |
| 크립토 홍보로 보임 | 비텐서 자신의 PyPI 사고(2024 약 $8M, 2026-03 지갑 패키지)가 회의론자에게 보인다. "chatbots with meme coins attached" 같은 비판 | 연구 브랜드는 가격·APY·스테이킹을 말하지 않는다. 방법론·데이터 공개, 헤드라인마다 FPR. 비텐서 사고를 숨기지 않고 출발 이야기로 쓴다 [추론] | [2차] [The Block](https://www.theblock.co/post/303547/bittensor-exploit), [StepSecurity](https://www.stepsecurity.io/blog/bittensor-wallet-4-0-2-compromised-on-pypi---backdoor-exfiltrates-private-keys), [Decrypt](https://decrypt.co/299393/what-is-aixbt-ai-crypto-influencer) |
| 과장 수치 반박 | Chutes가 내세운 하루 1,000–1,200억 토큰을 OpenRouter 자료로 보니 약 104억. "1467 malicious" 잘못 인용 | 정의·분모·FPR이 든 수치 상자. 재현 가능한 분할 공개. 측정하지 않은 재현율은 말하지 않는다 | [2차] [Own Your Mind](https://buttondown.com/ownyourmind/archive/the-loudest-token-count-was-the-smallest/), [daily.dev](https://app.daily.dev/posts/snyk-finds-prompt-injection-in-36-1467-malicious-payloads-in-a-toxicskills-study-of-agent-skills-s-0bdgmynfg) |
| 봇 라이선스 | 토큰 네트워크가 운영하는 봇이 "Commercial Use"로 판정, AI 답장 봇에 사전 승인 요구 | 만들기 전 두 가지 서면 문의. 답이 없으면 손 게시로 운영 | [확인] [PPU 약관](https://docs.x.com/developer-terms/ppu-agreement.md) |

위험 등록부 전체는 [08 위험](08-risks.md)에 있다.

## 확인하지 못한 것
- AI 답장 봇에 X의 사전 서면 승인이 필요한지. 개발자 지침은 불필요라 쓰지만, Codex가 든 help.x.com 자동화 규칙은 403이라 읽지 못했다.
- 봇이 pay-per-use에 맞는지, Enterprise가 필요한지. Enterprise 가격과 "limited number of end-users"의 기준도 공개되지 않았다.
- URL이 든 소환 답장이 $0.010인지 $0.20인지. 요금 페이지에 없다.
- API 답장이 계정의 하루 답장 200개 상한에 포함되는지. Automated 라벨이 초대제인지.
- help.x.com과 business.x.com(X 광고 크립토 정책, 유료 파트너십 정책의 지역 제한)은 403이라 원문을 읽지 못했다.
- 특정 페이스북 그룹의 회원 수와 홍보 규칙(로그인 필요). 그룹 유기 도달 수치.
- 출시 마케팅이 스테이크나 마이너 수를 움직였다는 자료. 어느 서브넷에도 없다.
- 보안 브랜드 X 글의 노출·팔로워 증가 수치. 공개된 것이 없다.
- 게시자 이름 공개에 대한 법률 분석.
- 우리 측정은 재현율을 재지 않았다. 예시 글의 숫자는 모두 정상 쪽 수치다.
- 돈을 내겠다는 구매자. 한 곳도 확인되지 않았다.

## 더 읽기
- [보고서 7절 마케팅](<../reports/스킬 검사 서브넷 타당성 연구.md>)
- [deep 노트](<../research_notes/스킬 검사 서브넷 타당성 연구/marketing_playbook_deep.md>) — X 봇 규칙, 출시 패턴, 페이스북, 공개 정책, 90일 계획
- [marketing 노트](<../research_notes/스킬 검사 서브넷 타당성 연구/marketing_x_facebook.md>) — 보안 보고서 공식, 광고 단가, 참여율. 보상 메커니즘 서술은 정정됨
- [정정 노트](<../research_notes/스킬 검사 서브넷 타당성 연구/corrections_main_session.md>)
- [K 측정](../notes/K_data_baseline_20261201.md) — 예시 글 숫자의 원천
- 관련 장: [00 요약](00-summary.md) · [05 왜 비텐서](05-why-bittensor.md) · [06 장점](06-value.md) · [07 개발 흐름](07-dev-flow.md) · [08 위험](08-risks.md) · [09 과제 공급](09-task-supply.md)
