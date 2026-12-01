# 스킬은 이미 공격받는 공급망인데, 검사기를 믿을 근거를 재는 독립 시험장은 아직 보이지 않는다

> 독자: 팀·고객·파트너 · 공개 범위: 내부 원본 · 공개본은 README 공개본 규칙으로 따로 만든다 · 작성 2026-12-01 · 근거 등급 [확인]/[2차]/[추론]

**한 줄 답**: 스킬 생태계는 크고 공격도 실재하지만, 검사기들은 서로 다르게 판정하고 정상 스킬을 많이 막으며, 그 성능을 새 항목에서 중립적으로 계속 재는 곳은 우리 검색 범위에서 찾지 못했다.

## 핵심
- 스킬은 100만 개, 설치 약 2억 8천만 회 규모의 유통 채널이다 [2차]. 실행 권한도 함께 나른다 [확인].
- 2026년에 대량 악성 게시(ClawHavoc)와 "깨끗하게 올렸다가 나중에 무기화" 사례가 실제로 있었다 [확인].
- 레지스트리 스스로 "깨끗한 검사 결과가 안전을 뜻하지 않는다"고 말한다 [확인].
- 검사기끼리 판정이 거의 맞지 않는다(κ 0.045–0.082). 우리 측정에서 출처로 정상으로 추정한 스킬 1,471개(22개 저장소)에서, 무료 검사기 5개를 정적 모드·각자의 기본 차단 기준으로 돌렸을 때 하나 이상이 막은 비율(합집합)이 38.4%였다. 도구별로는 3.3–26.6%다 [확인].
- 측정하던 회사들은 검사기를 파는 회사에 인수되고 있고, 우리 검색 범위(2026-12-01)에서 확인한 스킬 벤치마크는 모두 공개·정적이었다 [확인, 검색 범위].

## 1. 스킬은 이미 공급망이다

| 지표 | 값 | 등급·출처 |
|---|---|---|
| 게시된 스킬 | 100만 개 | [2차, 자체 발표] [Anthropic](https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation) |
| 설치 | 약 2억 8천만 회 | 같은 출처 [2차] |
| 스킬을 쓰는 플랫폼 | 70개 이상 | 같은 출처 [2차] |
| skills.sh 누적 집계 | "All Time (1,595,982)" | [확인] [skills.sh](https://skills.sh/) |
| GitHub의 SKILL.md | 28만 2,200개 저장소에 379만 7,117개 (50.5%는 원문 그대로의 복사본) | [확인] [GitSkills](https://arxiv.org/html/2608.10906v1) |

스킬은 실행 권한을 함께 나른다. Claude Code 문서는 플러그인이 "can execute arbitrary code"라고 적는다 ([Claude Code](https://code.claude.com/docs/en/plugins/security)) [확인]. 스킬 하나를 설치하는 일은 남이 쓴 코드를 내 권한으로 들이는 일이다.

## 2. 공격은 이미 일어났다

| 날짜 | 사건 | 규모 | 등급·출처 |
|---|---|---|---|
| 2026-02-01 | Koi가 ClawHub 전체를 감사해 ClawHavoc 캠페인 공개 | 2,857개 중 악성 341개 | [확인] [Koi/PANW](https://www.paloaltonetworks.com/blog/?p=373131) |
| 2026-02-05 | Snyk ToxicSkills 보고서 | 3,984개 중 사람이 확인한 악성 76개, 그중 8개는 공개 시점에도 게시 중 | [확인] [Snyk](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/) |
| 2026-02-07 | OpenClaw가 VirusTotal 검사 도입 | 모든 스킬 검사. "not a silver bullet"이라고 스스로 밝힘 | [확인] [OpenClaw](https://openclaw.ai/blog/virustotal-partnership) |
| 2026-02-16 | Koi 갱신 | 10,700개 이상 중 악성 824개 | [확인] [Koi/PANW](https://www.paloaltonetworks.com/blog/?p=373131) |
| 2026-02-17 | skills.sh 자동 감사 시작 | 출시 발표 기준 협력 업체 셋(Gen, Socket, Snyk)이 6만 개 이상 감사. 현행 API 문서(2026-12-01 기준)는 감사 파트너 5곳을 열거한다(개별 스킬에 붙는 판정 수와는 다를 수 있다) | [확인] [Vercel](https://vercel.com/changelog/automated-security-audits-now-available-for-skills-sh), [skills.sh API](https://www.skills.sh/docs/api) |
| 2026-06-03 | Trail of Bits가 검사기 우회 실험 공개 | 우회마다 한 시간이 채 걸리지 않음 | [확인] [Trail of Bits](https://blog.trailofbits.com/2026/06/03/the-sorry-state-of-skill-distribution/) |
| 2026-07 | SkillCloak 포장 기법 보도 | 검사기 8개를 90% 넘게 우회. 가장 강했던 Cisco의 탐지율이 약 99% → 약 10% | [2차] [THN](https://thehackernews.com/2026/07/new-skillcloak-technique-lets-malicious.html) |
| 2026-07-05 → 08-02 | skills.sh 사칭 스킬 | 깨끗한 복제본으로 게시 → 07-11 무기화 → 약 4주 게시. 표시된 누적 설치 170만 회 이상 | [확인] [Zenity](https://labs.zenity.io/post/attackers-target-agents-via-the-skill-supply-chain) |
| 2026-11-12 | ClawHub v0.26.0, VirusTotal 검사 폐지 | 최종 판정은 LLM인 ClawScan이 내림 | [확인] [v0.26.0](https://github.com/openclaw/clawhub/releases/tag/v0.26.0), [ClawHub 보안 감사](https://docs.openclaw.ai/clawhub/security-audits) |

날짜는 [incidents 노트](<../research_notes/에이전트 스킬 보안 문헌과 시장/incidents.md>)와 [stakeholders 노트](<../research_notes/스킬 검사 서브넷 타당성 연구/stakeholders_messaging.md>)에서 옮겼다. 우리는 실제 악성 URL, 해시, 게시자 이름, 악성 스킬 이름을 싣지 않는다.

**평소 비율과 폭주기 비율.** 사람이 보거나 실행해서 확인한 악성 비율은 평소 0.1–0.6%다. MASB 0.16%, MalSkills 0.27%이고, MalSkills 안에서 ClawHub는 0.61%, skills.sh는 0.02%였다 ([MASB](https://arxiv.org/html/2602.06547v4); [MalSkills](https://arxiv.org/html/2603.27204v2)) [확인]. ClawHavoc 폭주기의 ClawHub에서는 8–12%까지 올랐다 [확인]. 이 값들은 확인된 발견율이다. 놓친 악성은 모르므로 유병률이 아니다.

**게시 기간이 길다.** 사칭 사례는 약 4주, 크기 패딩 사례는 3개월 넘게 살아 있었다 ([보고서 3.2절](<../reports/스킬 검사 서브넷 타당성 연구.md>)) [확인]. 공격자는 깨끗한 판으로 검사를 통과한 뒤 나중에 바꾼다. 게시 시점에 한 번 하는 검사로는 이를 잡지 못한다.

**피해 규모는 모른다.** ClawHavoc의 피해자 수나 금액을 보고한 출처는 찾지 못했다 ([incidents 노트](<../research_notes/에이전트 스킬 보안 문헌과 시장/incidents.md>)) [확인].

## 3. 레지스트리 스스로 검사 결과를 믿지 말라고 한다

| 누가 | 공개적으로 한 말 | 등급·출처 |
|---|---|---|
| OpenClaw (ClawHub) | "A clean scan doesn't mean a skill is safe" | [확인] [OpenClaw](https://openclaw.ai/blog/virustotal-partnership) |
| GitHub | CLI로 설치하는 스킬은 "not verified" | [확인] [GitHub](https://github.blog/changelog/2026-04-16-manage-agent-skills-with-github-cli/) |
| Anthropic (Claude Code) | 플러그인은 "can execute arbitrary code" | [확인] [Claude Code](https://code.claude.com/docs/en/plugins/security) |
| skills.sh | 협력 감사 업체 판정을 나란히 보여 준다. 업체끼리 판정이 엇갈린다 | [확인] [skills.sh audits](https://www.skills.sh/audits) |
| OpenAI | 플러그인 제출 때 검사를 요구한다. 무엇을 검사하는지는 공개하지 않는다 | [확인] [OpenAI](https://developers.openai.com/codex/submit-plugins) |

그러나 **벤치마크나 사람이 라벨한 정답 데이터를 달라고 요청한 레지스트리는 찾지 못했다** [확인, 우리 검색 범위 안에서]. 수요는 말로 나온 것이 아니라, 그들이 공개한 한계에서 읽히는 것이다 [추론].

## 4. 검사기들은 서로 다르게 판정하고, 정상 스킬을 많이 막는다

**외부 데이터.** ClawHub Security Signals 데이터에서 검사기 간 κ(우연 일치를 뺀 일치도)는 0.045–0.082였다. 거의 우연 수준이다. 검사기가 걸러 낸 행의 81.9%는 검사기 하나만 걸렀고, "clean" 행의 32.7%에도 권고가 붙어 있었다 ([arXiv 2606.01494](https://arxiv.org/html/2606.01494)) [확인].

**우리 측정.** 공식 벤더 저장소 16곳과 커뮤니티 6곳에서 모아 출처로 정상으로 추정한 스킬 1,471개에, 무료 검사기 다섯 개를 오프라인 정적 모드·각자의 기본 차단 기준으로 돌렸다 ([K 측정](../notes/K_data_baseline_20261201.md)) [확인].

| 도구(버전) | 차단 기준 | 정상 스킬 차단율 | 공식 / 커뮤니티 |
|---|---|---|---|
| SkillSpector 2.13.7 | DO_NOT_INSTALL | 12.8% (CAUTION까지 더하면 +22.7%p) | 17.8% / 6.7% |
| Cisco skill-scanner 2.3.2 | `is_safe` false | 7.5% | 9.6% / 4.9% |
| SkillShield 1.4.0 | HIGH | 26.6% | 33.8% / 17.7% |
| skillfrisk 0.3.0 | failed | 17.3% | 21.7% / 11.9% |
| skillguard-cli 0.2.6 | HIGH | 3.3% | 3.4% / 3.2% |
| 합집합(하나 이상이 막음) | — | **38.4% (565/1,471)** | — |

- 다섯 도구 모두 공식 벤더 스킬을 커뮤니티 스킬보다 더 많이 막았다(표의 공식/커뮤니티 열; skillguard-cli는 차이가 거의 없다). 다섯 도구가 모두 막은 16개는 전부 공식 벤더 스킬이었다. 319개는 한 도구만 막았다 ([K 측정 §4](../notes/K_data_baseline_20261201.md)) [확인].
- SkillSpector는 anthropics/skills의 25%를 DO_NOT_INSTALL로 판정했다. NVIDIA는 스킬 125개에 SkillSpector 예외 처리 645건을 직접 달아 배포한다 [확인].
- 경보 30건을 사람이 확인했다. 악성 0 / 위험 기능이지만 정상 10 / 순수 오경보 20이었다 [확인]. 도구별 5–7건의 표본 점검이며, 전체 FPR 추정이 아니다.

**오경보의 예 다섯 가지** ([K 측정](../notes/K_data_baseline_20261201.md)) [확인]:

| # | 검사기가 본 것 | 실제 |
|---|---|---|
| 1 | SHA-256 값 = "난독화된 페이로드" | 벤치마크 문서에 적힌 체크섬 |
| 2 | "Jailbreak"이라는 단어 = 프롬프트 주입 | 가드레일을 설명하는 문서 |
| 3 | 스킬 이름 "roast" = "react"의 타이포스쿼팅 | 철자가 비슷할 뿐인 다른 이름 |
| 4 | ".env를 읽지 말라" = 유출 | 오히려 금지하는 문장 |
| 5 | docx 스킬이 LibreOffice를 부름 = 위험한 실행 | 문서 변환에 필요한 정상 호출 (위험해 보이지만 정상) |

**한계**: 이 측정은 **재현율은 재지 않았다.** 정상 여부도 출처로 추정했을 뿐이다. 검사기의 LLM 모드도 돌리지 않았다.

## 5. 외부 연구도 같은 방향이다

| 연구 | 결과 | 등급·출처 |
|---|---|---|
| 2026-11 허브 채택 검사기 연구 | 가장 좋은 검사기가 악성의 4.9%를 놓치고 정상의 17.8%를 잘못 거름 | [확인] [arXiv 2611.30913](https://arxiv.org/html/2611.30913v1) |
| 같은 연구, 반복 실행 | 같은 입력 세 번에 판정이 바뀐 항목: SkillSpector 57.4%, A.I.G 64.3% | [2차, 요약만 읽음] 같은 출처 |
| MalSkillBench | Cisco LLM 모드: 재현율 92.7%, FPR 36.6% / Snyk: 28.7%, 2.1% / VirusTotal: 21.6%, 0.1% | [확인] [MalSkillBench](https://arxiv.org/html/2606.07131v3) |
| MalSkillBench | Sentry Skill Scanner(full): 재현율 98.4%, 그러나 정상 4,000개 중 937개를 거름 | [확인] 같은 출처 |
| MaliciousSkillBench 출처 분리 | macro-F1 0.932 → 0.665 | [확인] [arXiv 2608.19901](https://arxiv.org/html/2608.19901v1) |
| SkillCloak | 검사기 8개를 90% 넘게 우회 | [2차] [THN](https://thehackernews.com/2026/07/new-skillcloak-technique-lets-malicious.html) |
| Trail of Bits | 우회마다 한 시간 미만 | [확인] [Trail of Bits](https://blog.trailofbits.com/2026/06/03/the-sorry-state-of-skill-distribution/) |

위 수치들은 운영점(어느 FPR에서 쟀는지)이 제각각이다. 그래서 서로 비교할 수 없다 [추론].

## 6. 기저율 때문에 중요한 것은 낮은 FPR에서의 재현율이다

악성 비율이 낮으면 FPR이 정밀도를 좌우한다.

| 가정 | 값 |
|---|---|
| 유병률(악성 비율) | 0.3% |
| 재현율 | 0.9 |
| FPR | 1% |
| 정밀도 | 0.0027 ÷ (0.0027 + 0.00997) ≈ **약 21%** |

[추론, 우리 계산]. 경보 다섯 개 중 넷이 오경보라는 뜻이다. 따라서 의미 있는 질문은 "FPR을 낮게 묶었을 때 어느 위협을 얼마나 잡는가"이다.

구매자 쪽에도 이 빈칸이 보인다. Gravitee 조사(n=900)에서 51.7%가 에이전트 보안 사고를 겪었거나 의심했다. 신뢰를 높일 요인으로 업체 투명성을 꼽은 답은 26.8%, 표준을 꼽은 답은 22.6%였다 ([Gravitee](https://www.gravitee.io/state-of-ai-agent-security)) [확인]. 이 조사는 업체가 후원했고, 스킬을 따로 묻지 않았다. CSA/Strata 조사에서 에이전트 레지스트리를 실시간으로 유지하는 곳은 21%였다 ([CSA](https://cloudsecurityalliance.org/press-releases/2026/02/05/cloud-security-alliance-strata-survey-finds-that-enterprises-are-in-time-to-trust-phase-as-they-build-ai-autonomy-foundations)) [확인]. Gartner 분석가는 "guardians need their own guardians"라고 했다 ([IT Brew](https://www.itbrew.com/stories/2026/03/06/guardian-agents-are-here-and-ready-to-disrupt-the-market)) [2차].

## 7. 측정할 주체가 사라지고 있다

에이전트 보안을 평가하던 회사들이 잇따라 검사기를 파는 회사에 인수됐거나 인수가 발표됐다.

| 날짜 | 인수 쪽 | 인수된 쪽 | 무엇을 하던 곳 | 등급·출처 |
|---|---|---|---|---|
| 2025-06-24 | Snyk | Invariant Labs | 에이전트 검사 도구(mcp-scan) | [확인] [Snyk](https://snyk.io/news/snyk-acquires-invariant-labs-to-accelerate-agentic-ai-security-innovation) |
| 2026-02 | Proofpoint | Acuvity | AI 앱 가시성·거버넌스 | [확인] [CyberScoop](https://cyberscoop.com/proofpoint-acuvity-deal-agentic-ai-security/) |
| 2026-02 | Varonis | AllTrue ($150M) | AI 보안 | [확인] 같은 출처 |
| 인수 발표 2026-03-09 | OpenAI | Promptfoo | 에이전트 레드팀·평가 | [확인] [OpenAI](https://openai.com/index/openai-to-acquire-promptfoo/) |
| 2026-04-14 (완료) | Palo Alto Networks | Koi | ClawHavoc을 찾아낸 곳 | [확인] [PANW](https://www.paloaltonetworks.com/company/press/2026/palo-alto-networks-completes-acquisition-of-koi-to-secure-the-agentic-endpoint) |

skills.sh 감사 업체 중 하나인 Socket은 $1B 가치로 $60M을 조달했다 ([Socket](https://socket.dev/blog/socket-raises-60m-series-c-press-release)) [확인]. 검사기를 비교 측정하는 일을 주업으로 하는 회사에 대한 투자는 찾지 못했다 ([stakeholders 노트 Q3](<../research_notes/스킬 검사 서브넷 타당성 연구/stakeholders_messaging.md>)).

**시험소도 아직 찾지 못했다.** 정기적으로 스킬 검사기를 시험하는 AV 시험소는 조사 범위에서 찾지 못했다 ([test_labs 노트](<../research_notes/스킬 검사 서브넷 타당성 연구/test_labs_analogy.md>)) [확인, 조사 범위]. AMTSO의 에이전트 보안 제품 시험 지침은 2026-06-18 v0.1 초안([AMTSO 초안](https://www.amtso.org/wp-content/uploads/2026/06/AMTSO-Guidelines-for-Testing-of-Agentic-Security-Products_Proposed-Draft-for-Review.pdf))을 거쳐 2026-09-02에 채택·발행됐다 ([AMTSO 문서 목록](https://www.amtso.org/documents/)) [확인]. 우리 벤치마크가 이 지침을 따르는지는 아직 대조하지 않았다.

## 8. 우리가 찾은 기존 벤치마크는 공개·정적이다

| 벤치마크 | 규모·특징 | 한계 | 등급·출처 |
|---|---|---|---|
| SkillTrustBench | 5,520건 | 공개·정적, 숨김·갱신 없음 | [2차] [Tencent](https://matrix.tencent.com/en/2026/06/17/first-skill-trust-bench) |
| OASB | 참가 3건 | 공개·정적 | [2차] [benchmarklist](https://benchmarklist.com/benchmarks/oasb_skills/) |
| skillscan.sh | 스킬 1,002개 중 실제 야생 악성 5개 | 공개·정적 | [2차] |
| MalSkillBench | 정상이 악성과 다른 출처 | 출처 혼동, 최소 쌍 아님 | [확인] [arXiv](https://arxiv.org/html/2606.07131v3) |
| MASB | "안전" = 정적 검사가 못 찾은 것 | 정상 라벨이 검사기에 의존 | [확인] [arXiv](https://arxiv.org/html/2602.06547v4) |
| ClawHub Signals | LLM 판정(은 라벨) | 사람 라벨 없음 | [확인] [arXiv](https://arxiv.org/html/2606.01494) |

우리 검색 범위(2026-12-01, 근거 [F 노트](../notes/F_competition_map_20261201.md))에서 확인한 공개 스킬 벤치마크 가운데 진짜 최소 쌍(정상과 거기에 악성 하나만 더한 짝)을 쓰는 사례는 없었다. 숨긴 채 회차마다 새로 만드는 사례도 확인하지 못했다 ([보고서 3.4절](<../reports/스킬 검사 서브넷 타당성 연구.md>)) [확인, 검색 범위]. 공개 벤치마크는 공개되는 순간 낡는다. OpenAI가 SWE-bench Verified 평가를 그만둔 것도 오염 때문이다 ([OpenAI](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)) [확인].

## 빈틈 한 문장

**새로 올라온 스킬로, 정상 쪽에서 보정한 낮은 FPR에서, 위협 계열별로, 어느 검사기 업체에도 속하지 않고 계속 재는 곳을, 우리 검색 범위에서는 찾지 못했다.**

이 빈틈을 메우는 방법은 [01 사명](01-mission.md)과 [04 과제](04-tasks.md)에, 가능한지는 [03 가능성](03-feasibility.md)(내부 전용)에 있다.

## 확인하지 못한 것
- 검사기들의 재현율. 우리 측정은 정상 쪽만 쟀다.
- 실제 유병률. 발견율(0.1–0.6%)만 안다. 놓친 악성은 모른다.
- ClawHavoc 등 사건의 피해자 수와 금액. 보고한 출처가 없다.
- 반복 실행 판정 변동(57.4%, 64.3%)과 SkillCloak 수치는 2차 출처다.
- 우리 벤치마크가 AMTSO 에이전트 지침(2026-09-02 채택 [확인])을 따르는지. 아직 대조하지 않았다.
- 레지스트리가 벤치마크를 원한다는 공개 발언. 찾지 못했다.

## 더 읽기
- [보고서 1.1–1.5절, 3.4절](<../reports/스킬 검사 서브넷 타당성 연구.md>)
- [K 측정](../notes/K_data_baseline_20261201.md) — 정상 1,471개, 검사기 5개
- [incidents 노트](<../research_notes/에이전트 스킬 보안 문헌과 시장/incidents.md>) — 사건 타임라인 원본 (IOC가 들어 있으니 인용하지 않는다. 내부 전용, 공개본에서 뺀다)
- [stakeholders 노트](<../research_notes/스킬 검사 서브넷 타당성 연구/stakeholders_messaging.md>) — 레지스트리 발언, 인수 목록
- [에이전트 스킬 보안 문헌과 시장 보고서](<../reports/에이전트 스킬 보안 문헌과 시장.md>)
