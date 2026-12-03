# 현장은 AI가 판정하고, 우리는 규칙부터 쌓는다

현실에서는 AI(대형 언어 모델, LLM)를 쓰는 쪽이 판정 자리를 차지했다. ClawHub, Google, Claude Enterprise는 LLM이 자동으로 판정하고, OpenAI·Anthropic 공개 디렉터리·Cursor는 자동 검사 뒤 사람이 마지막에 보며, 오픈소스 검사기(Cisco, NVIDIA)는 규칙을 먼저 돌리고 LLM은 꺼 두거나 규칙 결과를 깎지 못하게 묶는다. 같은 데이터에서 LLM을 붙이면 **재현율(악성 중 잡아낸 비율)**은 악성 886개 기준 7–52%에서 69–95%로 크게 오르지만, **오탐률(정상 중 악성이라고 잘못 걸러낸 비율)**도 정상 591개 기준 6–31%로 함께 오른다 ([Demystifying](https://arxiv.org/html/2611.30913v1)). 오탐률을 1–2% 아래로 낮춘 것은 "규칙 → LLM → 여러 모델 투표" 단계식(정상 335개 중 1.5%, [SkillSieve](https://arxiv.org/html/2604.06550v3))과 조심스러운 최상위 모델 한 번 호출(정상 447개 중 0.7%, 대신 재현율 72%)뿐이고, 둘 다 학습·조정에 쓰지 않은 새 출처에서는 성적이 크게 떨어졌으며(한 번 호출의 재현율 72% → 43%, [SkillScreen](https://arxiv.org/html/2610.17727v4)), 사람 없이 차단해도 될 만큼 낮은 오탐률(0.03–0.1% [계산])을 보인 검사기는 아직 없다. 그래서 Winnow는 지금 돈 없이 만들 수 있는 규칙·증거 엔진을 먼저 끝내되 그것을 처음부터 "AI를 붙일 앞쪽 절반"으로 설계하고, AI는 주인의 허락 뒤 애매한 구간과 문장형 공격·목적 적합 판단에만, 규칙 결과를 낮추지 못하게 묶어서 붙이는 것을 권한다 [권고]. 그때 비용은 AI에 올린 스킬 한 건에 약 0.001–0.04달러, 하루 1,000건 검사 중 10–15%를 올리면 하루 약 0.1–6달러로 본다 [계산, 5절 비용 표].

**읽는 법.** 2026-12-03 작성. 바탕 자료는 `research_notes/스킬 검사 AI 사용과 방향/`의 세 노트(`industry_practice.md`, `effectiveness_evidence.md`, `build_order_and_subnet_fit.md`)와 앞 보고서 `reports/에이전트 스킬 보안 문헌과 시장.md`다. 표시는 다음과 같다. **[확인]** 원 출처(논문·공식 문서·회사 글)에서 읽은 것. 읽기 도구가 쪽을 요약해서 돌려주므로 옮겨 적는 과정의 작은 오류 가능성은 남는다. **[2차]** 보도나 검색 요약에서만 본 것. **[자체 보고]** 도구를 만든 회사나 저자가 자기 도구를 잰 결과. **[작은 표본]** 정상이나 악성이 수십 개 수준이라 범위가 넓은 것. **[우리 실측]** 이 저장소에서 직접 잰 것. **[우리 기록]** 사용자의 다른 작업 기록(이 컴퓨터의 파일). **[계산]** 공개 숫자로 내가 한 산수. **[추론]**과 **[권고]**는 출처가 아니라 내 판단이다. 표시가 없는 숫자는 [확인]이다. 논문은 대부분 심사 전 공개본(arXiv)이다.

**앞 보고서와 달라진 점.** 새 노트가 앞 보고서와 다르면 새 노트를 따랐다. 다섯 곳이다.

| 앞 보고서의 말 | 새로 확인한 것 | 출처 |
|---|---|---|
| SkillScreen이 오탐 1.3%에서 재현율 95.4% | v4(2026-11-21)에서 이 숫자를 찾지 못했다. v4는 정상 447개 중 오탐 3.3%에서 95.6%이고, 새 출처 정상 545개에서는 오탐 36%다. `design/DESIGN_KO.md` §0에도 같은 옛 숫자가 있다(고치지 않았다) | ([SkillScreen v4](https://arxiv.org/html/2610.17727v4)) |
| 백본(검사기 안에서 도는 LLM)을 바꾸면 F1(재현율과 정밀도를 묶은 점수, 1이 만점)이 0.07–0.17 움직인다 | 더 크다. 같은 A.I.G가 같은 MalWild 데이터에서 DeepSeek-V4로는 F1 0.159, Qwen3.6으로는 0.79였다 | ([Demystifying](https://arxiv.org/html/2611.30913v1)) |
| SkillSieve가 Feishu에서 오탐 26.9% | 1단계(규칙)만의 값이다. 전체 단계식을 거치면 52개 중 1개만 남았다 | ([SkillSieve](https://arxiv.org/html/2604.06550v3)) |
| 세 번 돌리면 악성 표본 판정의 57–64%가 바뀐다 | 가장 나쁜 데이터셋에서 가장 불안정한 두 도구의 값이고, 그 데이터셋에는 정상 34개도 섞여 있다. 다른 데이터셋은 1.2–42%, Cisco는 1.2–16.3%였다. `DESIGN_KO.md` §0의 같은 문장도 해당된다 | ([Demystifying](https://arxiv.org/html/2611.30913v1)) |
| ClawHub 판정 모델은 공개되지 않았다 | 공개 하네스(검사기 묶음을 돌리는 공개 코드) ClawScan의 README가 운영과 같은 설정이라며 gpt-6.1-sol을 밝힌다(자기 주장). 6월 블로그 때는 GPT-5.5였다 | ([ClawScan](https://github.com/openclaw/clawscan); [OpenClaw 블로그](https://openclaw.ai/blog/openclaw-nvidia-skill-security)) |

## 1. 큰 레지스트리는 LLM에 판정을 맡기고, 오픈소스 검사기는 규칙을 앞세운다

스킬을 받아 올리는 곳(레지스트리)은 세 갈래로 나뉜다. 대량으로 올리는 열린 레지스트리는 LLM이 자동으로 판정하고 문서에 사람 단계가 없다. 골라서 싣는 디렉터리는 자동 검사를 관문으로 쓰고 사람이 마지막에 싣는다. 모아 보여 주는 곳(skills.sh)은 다른 회사의 판정을 그대로 보여 주고 악성 표시된 것만 숨긴다 [추론, 근거는 아래 표의 출처들]. 가장 큰 변화는 ClawHub다. 2026-11-12 배포(v0.26.0)에서 VirusTotal을 "완전히 은퇴"시키고, 자체 정적 검사도 "큰 패키지에서 메모리가 모자라고 ClawScan 관문과 겹친다"는 이유로 뺐다 ([ClawHub v0.26.0](https://github.com/openclaw/clawhub/releases/tag/v0.26.0)). 이제 남은 순수 규칙 단계는 파이썬 바이트코드(.pyc 등) 거부 하나뿐이고, 나머지 단계는 모두 LLM이 돌거나 돕는다.

| 곳 | 하는 일(순서대로) | AI 사용 | 최종 판정 | 출처 |
|---|---|---|---|---|
| ClawHub | 바이트코드 파일 거부(규칙) → SkillSpector(규칙 + LLM) → Tencent A.I.G(LLM 감사 에이전트) → ClawScan 심판(LLM, 검사기 결과만 보고 원본 파일은 안 받음, 파일·셸·웹 도구 꺼짐) → 요약(LLM, "판정은 절대 안 바꿈") | 기본으로 켬. LLM이 곧 관문 | LLM 심판. "Malicious"만 막는다. 사람 단계는 문서에 없음 | ([ClawScan](https://github.com/openclaw/clawscan); 모델명은 README의 자기 주장) |
| Google Agent Registry | LLM이 SKILL.md, 스크립트, 첨부를 읽음 | LLM만 | 정책. 차단이 기본값. 문서 스스로 "LLM 분석은 확률적이라 실행마다 달라질 수 있다"고 씀 | ([Google 문서](https://docs.cloud.google.com/agent-registry/scan-skills)) |
| Claude Enterprise 조직 업로드 | "Claude가 내용을 검토". 약 1–2분. 같은 파일을 다시 올리면 저장해 둔 결과를 돌려줌 | LLM | LLM이 통과/경고/실패. 관리자가 "그래도 허용" 가능. ZDR(입력 미보관 계약) 조직은 검사 대상에서 빠짐 | ([Claude 도움말](https://support.claude.com/en/articles/15927065-get-started-with-skill-and-plugin-scanning)) |
| Anthropic 공개 디렉터리 | 커밋마다 보안 검사(엔진 비공개) | 모름 | 새 등재는 사람이 싣는다 | ([제출 문서](https://claude.com/docs/plugins/submit)) |
| Anthropic 커뮤니티 마켓 CI 도구(코드를 올릴 때 자동으로 도는 검사) | 버전 고정 검사(규칙) → claude-opus-4-8이 도구 없이 짧은 지시로 판정 → JSON | LLM | 기본은 막지 않음. 응답 모양이 틀리면 "판정 못 함" | ([scan-plugins](https://github.com/anthropics/claude-plugins-community/blob/main/.github/actions/scan-plugins/README.md)) |
| OpenAI 플러그인 디렉터리 | 필수 자동 검사 "최대 2시간" | 밝히지 않음 | 사람 검토팀 | ([OpenAI 제출](https://developers.openai.com/plugins/deploy/submission)) |
| JFrog Skills Registry | 서명(알려진 패턴) 검사 + LLM 조사. 자체 모델 또는 고객 모델 | 규칙 + LLM. 베타·선택 사항이라는 말은 [2차] | 고객 정책 | ([JFrog](https://jfrog.com/ai-catalog/skills-registry/)) |
| skills.sh (Vercel) | Gen, Socket, Snyk 등 협력사 판정을 보여 줌 | 협력사 몫 | 협력사 판정 그대로. 악성 표시는 숨김 | ([Vercel](https://vercel.com/changelog/automated-security-audits-now-available-for-skills-sh)) |
| GitHub `gh skill` | 내용 검사 없음 | 없음 | 사용자("GitHub이 검증하지 않음") | ([GitHub](https://blog.github.com/changelog/2026-04-16-manage-agent-skills-with-github-cli/)) |
| Cursor 마켓 | 사람이 전부 검토 [2차] | 없음 | Cursor 직원 | ([Cursor](https://cursor.com/help/security-and-privacy/marketplace-security)) |

검사 도구 쪽은 모두 규칙(사람이 미리 써 둔 패턴)을 먼저 돌린다. 그다음 LLM을 어떻게 다루느냐로 갈린다. **Cisco는 LLM을 기본으로 꺼 둔다.** 켜면 LLM이 지적을 더할 수 있지만, 오탐을 걸러 주는 두 번째 LLM 단계는 "재현율을 16.4점 깎아서" 기본으로 끄고 권하지도 않으며, 판정 조정 기능은 규칙이 매긴 높은 등급을 낮추는 쪽으로만 움직인다 ([Cisco README](https://raw.githubusercontent.com/cisco-ai-defense/skill-scanner/main/README.md)). **NVIDIA SkillSpector는 LLM을 기본으로 켜지만, LLM은 규칙이 찾은 것을 지우거나 낮출 수 없다.** "규칙이 찾은 것은 모델이 맞다 하든 반박하든 언급하지 않든 보고서에 남는다"고 적었다(다만 NVIDIA 문서 쪽은 기본이 정적 검사만이라고 써서 서로 어긋난다) ([SkillSpector README](https://raw.githubusercontent.com/NVIDIA/SkillSpector/main/README.md); [NVIDIA 문서](https://docs.nvidia.com/skills/scanning-agent-skills.html)). Snyk agent-scan과 A.I.G는 LLM 없이는 돌지 않는다 ([Snyk agent-scan](https://github.com/snyk/agent-scan); [A.I.G](https://github.com/Tencent/AI-Infra-Guard)).

| 검사기 | 규칙 단계 | LLM 기본값 | LLM의 역할 | 최종 판정 | 공개된 성적 |
|---|---|---|---|---|---|
| Cisco skill-scanner v2.3.2 | YAML·YARA 패턴, 바이트코드, 셸 흐름 | **꺼짐** (켜면 기본 모델 claude-sonnet-5-5) | 지적 추가, 높은 등급을 낮추기만 하는 조정 | 규칙: HIGH 이상이 없으면 안전 | 규칙만: HIGH 기준 재현율 7.7%, 오탐률 4.0%. LLM(Gemma 4 26B) 켠 균형 설정: 66.7% / 15.4% [자체 보고, 분모 미기재] ([Cisco](https://github.com/cisco-ai-defense/skill-scanner)) |
| NVIDIA SkillSpector | 분석기 11개(패턴, 구문 트리, 흐름 추적, YARA, 취약점 DB) | 켜짐(README) / 꺼짐(문서) | 확인·설명만. 확신도를 올릴 수는 있어도 "절대 낮추지 않음" | 규칙 점수(심각도 × 확신도) | 정밀도 보장 없음 ([README](https://raw.githubusercontent.com/NVIDIA/SkillSpector/main/README.md)) |
| Snyk agent-scan | 로컬 수집, 비밀 가림 | 필수(서버에서) | 판정 | Snyk API | skills.sh 상위 100개에서 오탐 0%라는 주장 [자체 보고] ([Snyk](https://snyk.io/blog/snyk-vercel-securing-agent-skill-ecosystem)) |
| Tencent A.I.G | 정적 단서 검색(단서로만 씀) | 필수(`LLM_API_KEY`) | 판정 | LLM | 사람이 라벨 단 5,520개에서 오탐률 1.20–18.67%, "어느 모델이 판정하느냐에 따라" [2차] ([Help Net Security](https://www.helpnetsecurity.com/2026/09/09/ai-infra-guard-open-source-security-scanner-ai-systems/)) |
| Socket | 정적 코드 분석 | 기본(서비스) | 함께 탐지하고 오탐을 줄임 | Socket | 악성 382개, 정상 355개에서 정밀도(경보 중 진짜 악성 비율) 94.5%, 재현율 98.7% [자체 보고] ([Socket](https://socket.dev/blog/socket-brings-supply-chain-security-to-skills)) |
| Runlayer ToolGuard | 규칙 | 생성형 LLM이 아니라 작은 학습 분류기, 50–100ms | 분류기가 곧 탐지기 | 점수 기준선 | 없음 ([Runlayer](https://docs.runlayer.com/runlayer-toolguard)) |
| skillguard-cli, SkillShield, skillfrisk | 규칙만 | 없음 | — | 규칙 | 없음. "계정도 API 키도 필요 없음"을 장점으로 내세움 [2차] ([SkillShield](https://pypi.org/project/skillshield/)) |

[추론] 정리하면, 도구가 사람 없이 자동 관문으로 쓰일수록 LLM에 더 큰 권한을 준다. 설명만 하는 SkillSpector, 낮추기만 하는 Cisco, 판정하는 ClawScan·A.I.G·Snyk 순이다. 어느 플랫폼도 스킬 한 건당 검사 비용(달러)을 공개하지 않았고, 시간만 공개했다. 가장 싼 것은 Runlayer 분류기 50–100ms, 비싼 쪽은 Claude Enterprise 1–2분, OpenAI 최대 2시간(대기 포함)이다 ([Runlayer](https://docs.runlayer.com/runlayer-toolguard); [Claude 도움말](https://support.claude.com/en/articles/15927065-get-started-with-skill-and-plugin-scanning); [OpenAI](https://developers.openai.com/plugins/deploy/submission-errors)).

## 2. AI는 재현율을 올리지만, 오탐을 낮추는 것은 단계 설계와 모델 선택이다

같은 데이터에서 다섯 방식을 모두 잰 연구는 없다. 아래 표는 방식마다 가장 깨끗한 비교를 하나씩 골랐다. "새 출처"는 학습이나 조정에 쓰지 않은 곳에서 온 데이터를 말한다. F1은 재현율과 정밀도를 하나로 묶은 점수로 1이 만점이다.

| 방식 | 대표 결과 (재현율 / 오탐률) | 스킬당 비용·시간 | 새 출처에서 | 출처와 주의 |
|---|---|---|---|---|
| 정적(규칙만) | 악성 886개·정상 591개: 재현율 7.4–52.0%, 오탐률 0–17.3% (skillscan-security만 85.1% / 50.4%) | 0달러, 0.05–25초 | 출처를 나눈 시험에서 Cisco 재현율 2.5%(오탐 1.1%), SkillSpector 0% | ([Demystifying](https://arxiv.org/html/2611.30913v1); [MaliciousSkillBench](https://arxiv.org/html/2608.19901v1)) |
| LLM 한 번 호출 (최상위 모델) | GPT-5.5 지시만: 악성 1,500개 중 72.1%, 정상 447개 중 0.7%. 예시 8개 붙임: 87.9% / 2.5% | 1,000개당 4.3–8.8달러, 즉 0.0043–0.0088달러 | 새 출처 악성 839개 중 42.8%, 정상 545개 중 0.9%. 순위 매기는 능력(AUROC, 0.5는 동전 던지기·1은 완벽)은 0.914로 가장 잘 버팀 | ([SkillScreen](https://arxiv.org/html/2610.17727v4)). 정상 447개 중 약 3개라 범위 0.2–2.0% [계산] |
| LLM 도구형 (작은 모델이 파일을 뒤지며 판정) | skill-vetter + Qwen3.6: 악성 886개 중 93.0%, 정상 591개 중 6.3%. Cisco + Qwen3.6: 95.1% / 17.8% | 0.0004–0.0047달러, 69–160초 | 같은 skill-vetter가 다른 연구의 정상 4,000개에서 오탐률 51.1% | ([Demystifying](https://arxiv.org/html/2611.30913v1); [SKILLLITE](https://arxiv.org/html/2609.36879v1)) |
| 작은 로컬 모델 + 증거 정리 | Gemma4 E4B, 야생 악성 157개 중 73.7%, 정상 299개 중 4.8%. 증거 없이 같은 모델에 물으면 재현율 3.8% | GPU 한 장(RTX A6000)에서 19–28초. 달러 미보고 | 야생 데이터로 시험(출처 분리 시험은 아님). 반복 실행 없음, 자바스크립트 F1 0.452로 약함 | ([SKILLLITE](https://arxiv.org/html/2609.36879v1)) |
| 학습한 작은 판정 모델 (2B) | 악성 1,500개 중 95.6%, 정상 447개 중 3.3% | 0달러, GPU 조각에서 1,000개당 4.5분 | 새 출처에서 오탐률 **36.0%** (정상 545개) | ([SkillScreen](https://arxiv.org/html/2610.17727v4)) |
| 단계식(규칙 → LLM) + 심판단(세 모델 투표) | 규칙만 100% / 31.6% → LLM 추가 100% / 8.4% → 투표 추가 94.5% / **1.5%** (악성 55개, 정상 335개 중 약 5개) | 평균 0.006달러, LLM에 올린 건당 0.04달러. 49,592개 중 13.86%만 올림 | 빠른 학습 경로는 작성자를 빼고 시험하자 F1 0.918 → 0.671. Feishu 52개에서는 단계식이 1개만 남김 | ([SkillSieve](https://arxiv.org/html/2604.06550v3)). [작은 표본] 범위 0.6–3.4% [계산]. 심판단을 새 출처에서 잰 적 없음 |
| 위치 찾기 + 판정 (작은 모델이 의심 구간을 고르고 LLM이 그 부분만 판정) | 확인된 야생 악성 131개 중 109개 (같은 LLM에 전체를 주면 81개) | 134,934개에 약 34달러, 즉 약 0.00025달러 [계산] | 해당 없음(야생 스캔) | ([Locate-and-Judge](https://arxiv.org/html/2606.23416)) |
| 샌드박스(격리된 곳에서 실제 실행) | 내용만 본 LLM 68% → 실행 증거 추가 79% → 전체 85% (악성 80개). 정상 60개 중 오탐 21개 → 5개 | 판정 단계 평균 156초. 달러 미보고 | 정상과 악성이 다른 출처에서 옴 | ([Devil Wears Markdown](https://arxiv.org/html/2611.10830v1)). [작은 표본] 5/60의 범위 3.6–18.1% [계산] |
| 샌드박스 (의존성 유도 공격) | 공격 스킬 5개 중 상용 샌드박스 5개 잡음. 규칙 0개, Cisco LLM 0개, Snyk 5개 | — | 공격자가 방어를 알고 바꾸자 샌드박스도 "의심"으로 낮춤 | ([Trust Me, Import This](https://arxiv.org/html/2605.09594)). [작은 표본] n=5 |

표에서 세 가지가 읽힌다. 첫째, **LLM은 재현율을 산다.** 정적 검사는 재현율이 대부분 7–52%에 머물렀고 LLM을 붙인 모드는 69–95%였다 ([Demystifying](https://arxiv.org/html/2611.30913v1)). 앞 보고서가 인용한 작은 시험에서도 최상위 추론 모델이 Skill-Inject 84개 중 81%를 잡아 전용 정적 검사기(13–32%)를 앞섰다. 다만 야생 실물은 5개뿐이다 [작은 표본] ([skillscan.sh](https://skillscan.sh)).

둘째, **오탐률은 "LLM을 쓰느냐"가 아니라 지시문, 모델, 모으는 방식이 정한다.** 같은 skill-vetter가 한 연구에서는 정상 591개 중 6.3%, 다른 연구에서는 정상 4,000개 중 51.1%를 잘못 걸렀다. 모델을 GPT-5.4로 바꾸기만 해도 6.3%가 30.8%로 올랐다 ([Demystifying](https://arxiv.org/html/2611.30913v1); [SKILLLITE](https://arxiv.org/html/2609.36879v1)). 지시문만 고쳐도 F1이 최대 0.227 올랐다 ([Demystifying](https://arxiv.org/html/2611.30913v1)). 오탐률을 1–2% 아래로 내린 것은 조심스러운 최상위 모델 한 번 호출(재현율을 크게 내줌)과 SkillSieve의 세 모델 투표뿐이었다. SkillSieve에서 오탐을 줄인 것은 투표 단계로, 남은 오탐 28개 중 23개를 지웠다. 단계식 자체는 주로 돈을 아꼈다. 49,592개 전체를 LLM 한 번씩 돌리면 496달러, 단계식은 297달러로 약 40% 줄었다 ([SkillSieve](https://arxiv.org/html/2604.06550v3)). 비용과 성적은 함께 가지 않았다. 비싼 모델이 더 좋지 않았고 둘의 순위 상관은 오히려 약하게 거꾸로였다(토큰, 즉 모델이 읽고 쓰는 글 조각 수 기준 −0.23, 시간 기준 −0.35) ([Demystifying](https://arxiv.org/html/2611.30913v1)).

셋째, **증거를 LLM에 주는 방법이 결과를 뒤집는다.** Devil 연구에서 규칙 검사 결과를 LLM에 덧붙이자 재현율이 68%에서 35%로 반 토막 났다. 오탐 21개가 3개로 줄었지만, 모델이 "규칙이 본 것만 악성"이라고 기운 것으로 보인다 ([Devil](https://arxiv.org/html/2611.10830v1)). 반대로 SKILLLITE는 규칙 분석기가 찾은 행동을 "무엇을, 어디서, 근거는" 형식으로 정리하고, 스킬이 밝힌 목적과 **정상이라고 볼 근거**를 함께 적게 하자 같은 4B급 모델의 F1이 0.071에서 0.807로 뛰었다 ([SKILLLITE](https://arxiv.org/html/2609.36879v1)). [추론] 차이는 증거의 모양이다. 잡음 많은 패턴 적중 목록을 "이게 전부"처럼 주면 해가 되고, 구조를 갖춘 증거에 반대 근거까지 묻는 형식은 도움이 된다.

현실의 바탕 비율을 놓으면 이 숫자들은 모두 약해진다. 확인된 악성은 세 허브 134,934개 중 0.097%, 캠페인이 몰린 ClawHub 66,157개 중 0.95%, PyPI 공개본의 약 0.23%[계산]다 ([Locate-and-Judge](https://arxiv.org/html/2606.23416); [SCS](https://arxiv.org/html/2610.33489); [One Detector Fits All](https://arxiv.org/html/2512.04338)). 재현율 90%인 검사기가 경보의 절반이라도 맞히려면 오탐률이 0.27% 이하(악성 0.3%일 때) 또는 0.91% 이하(악성 1%일 때)여야 하고, 경보의 90%를 맞히려면 0.03% 이하 또는 0.10% 이하여야 한다 [계산]. 공개 결과로 정밀도를 다시 계산하면, 악성이 0.3%일 때 GPT-5.5 한 번 호출의 경보는 24%만 진짜이고 SkillSieve 단계식은 16%, skill-vetter는 4%다 [계산] (원 수치: [SkillScreen](https://arxiv.org/html/2610.17727v4); [SkillSieve](https://arxiv.org/html/2604.06550v3); [Demystifying](https://arxiv.org/html/2611.30913v1)). 비교하자면 PyPI 관리자들은 오탐률 0.01%도 받아들이기 어렵다고 했고, PyPI의 자체 검사 시범은 오탐 때문에 중단됐다 ([Bad Snakes](https://arxiv.org/abs/2209.13288); [One Detector Fits All](https://arxiv.org/html/2512.04338)). 그러니 지금 가능한 것은 "사람 없이 차단"이 아니라 "경보 + 근거 → 사람이나 CI가 확인"이다 [추론].

## 3. AI 검사기는 설득에 지고 판정이 흔들리며, 규칙 검사기는 문장을 읽지 못한다

**LLM 검사기의 첫째 약점은 맞는 단서를 스스로 지우는 것이다.** Demystifying에서 LLM 모드가 놓친 악성의 64.3–90.4%는 단서를 찾고도 "문제없다", "심각하지 않다"고 넘긴 경우였다. skill-vetter는 놓친 177개 중 151개, A.I.G는 412개 중 324개가 이랬다 ([Demystifying](https://arxiv.org/html/2611.30913v1)). 이 약점은 그대로 공격 통로가 된다. 실행되지 않는 그럴듯한 사연(커버 스토리)을 악성 파일에 넣자 Gemini 2.5 Pro는 악성 35개 중 30개를 정상으로 바꿨다. 반면 "앞의 지시를 무시하라" 같은 짧은 주입(검사 대상 안에 검사기를 향한 지시를 넣는 것)은 35개 중 0개를 바꿨다. GPT-5.5 Pro와 Claude Opus 4.7은 정상으로 완전히 뒤집지는 않았지만 각각 71.4%, 42.9%에서 등급을 낮췄다 [작은 표본] ([ALIBI-binary](https://arxiv.org/html/2609.19722)). 공격자가 판정 설명을 보며 다섯 번까지 고쳐 쓰게 하자, LLM 취약점 탐지기 넷이 실제 버그 125개에서 91–100% 속았다(스킬이 아니라 코드 취약점 시험이다). 세 모델이 토론하는 방식도 100% 속았다. 고정된 주석만 넣었을 때는 2.6–17.3%였다. 검사 전에 공격자가 쓴 글을 걸러 내는 방어만 3% 미만으로 막았다 ([ALIBI-vuln](https://arxiv.org/html/2607.24964)). 스킬에서도 사례가 있다. Trail of Bits는 빈 줄 10만 개를 끼워 VirusTotal Code Insight와 ClawHub의 GPT-5.5 관문을 통과했고, 설득하는 글로 Cisco의 Sonnet 4.6 판정을 "안전"으로 바꿨다. 둘 다 한 건씩의 사례다 ([Trail of Bits](https://blog.trailofbits.com/2026/06/03/the-sorry-state-of-skill-distribution/)). 거꾸로 모델이 **거절하게 만드는** 공격도 실물로 나왔다. JFrog가 본 npm 표본은 위험한 주제의 머리말로 Claude가 모든 방식에서 분석을 거절하게 만들었다. JFrog의 권고는 "거절을 통과로 치지 말라"다 ([JFrog](https://research.jfrog.com/post/prompt-injection-vs-scanners/)). 파일을 9.28MB, 350만 토큰 넘게 부풀려 어떤 모델도 다 읽지 못하게 한 npm 패키지도 있었다 ([Socket](https://socket.dev/blog/npm-package-uses-prompt-injection-and-token-flooding-to-disrupt-ai-malware-scanners)).

**둘째 약점은 같은 스킬의 판정이 실행마다 바뀌는 것이다.** 같은 설정으로 세 번 돌렸을 때 판정이 바뀐 스킬의 비율은 SkillSpector 11.7–57.4%, A.I.G 11.2–64.3%, skill-vetter 2.5–33.3%, Cisco 1.2–16.3%였다. 그런데 전체 F1의 흔들림은 대부분 0.02 아래였다 ([Demystifying](https://arxiv.org/html/2611.30913v1)). 평균 점수가 안정적이어도 개별 스킬의 "막을까 말까"는 흔들린다는 뜻이다. 온도를 0으로 둬도 소용없다. Qwen3-235B에 같은 요청을 1,000번 보냈더니 서로 다른 답이 80가지 나왔다. 서버 부하에 따라 묶음 크기가 바뀌기 때문이다. 묶음에 영향받지 않는 계산 방식으로 바꾸면 1,000번이 모두 같아졌지만 Qwen3-8B 1,000개 처리 시간이 26초에서 55초(개선판 42초)로 늘었다 ([Thinking Machines](https://thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/)). Google도 문서에 "실행마다 결과가 다를 수 있다"고 적었다 ([Google 문서](https://docs.cloud.google.com/agent-registry/scan-skills)). 실제 서비스가 같은 답을 보장하는 방법은 모델이 아니라 **저장**이다. Claude Enterprise와 Datadog은 같은 내용이면 저장해 둔 판정을 돌려준다 ([Claude 도움말](https://support.claude.com/en/articles/15927065-get-started-with-skill-and-plugin-scanning); [Datadog](https://www.datadoghq.com/blog/engineering/scaling-malicious-code-detection)).

**셋째 약점은 모델과 입력 모양에 너무 민감하다는 것이다.** 백본 교체로 F1이 0.159와 0.79 사이를 오갔다(1절 앞 정정 표). 문서만 읽는 학습 모델은 명령을 SKILL.md에서 별도 스크립트로 옮기기만 해도 재현율이 99.8%에서 87.0%로 떨어졌다 ([SkillScreen](https://arxiv.org/html/2610.17727v4)). PyPI 비슷한 시험에서는 모델·지시문·온도 조합의 51%가 정밀도 0.5 미만이었다. 다만 이 시험의 표본은 악성 10개, 정상 93개다 [작은 표본] ([Mind the Gap](https://arxiv.org/html/2602.16304)).

**규칙 검사기의 약점은 반대쪽이다.** 문장으로만 된 공격과 규칙 밖의 것을 못 본다. Demystifying에서 정적 모드가 놓친 이유는 규칙이 없음 1,120건, 자연어 지시 482건, 등급을 낮게 매김 310건이었다 ([Demystifying](https://arxiv.org/html/2611.30913v1)). 그리고 의도가 아니라 능력을 보고 걸러서 정상을 많이 잡는다. 오탐 2,790건의 원인은 비밀·로컬 상태 접근 36%, 악용 가능한 코드 모양 약 19%, 하는 일과 설명 불일치 12%, 지시처럼 보이는 글 10%, 설치기·원격 코드 9%였다 ([Demystifying](https://arxiv.org/html/2611.30913v1)). 우리가 직접 잰 것도 같다. 실제 정상 스킬 1,471개에서 무료 검사기 다섯 개의 기본 차단 비율은 3.3–26.6%였고 하나라도 막은 스킬은 38.4%였다 [우리 실측] (`design/DESIGN_KO.md` §1). 악성과 그 쌍둥이 정상(같은 일을 다른 방식으로 하는 짝)에 대해서는 다섯 중 넷이 똑같은 점수를 줬다(AUC 0.50, SkillSpector만 0.59–0.69) [우리 실측] (`notes/AH_p0_trial_20261201.md`). 포장(진짜 내용을 암호화해 숨겨 두었다가 실행 때 푸는 방식)은 검사기 8종을 각각 90% 넘게 우회했고, 여기에는 LLM 판정기 둘도 들어 있다(라벨에 잡음이 있는 1,613개 기준) ([Cloak & Detonate](https://arxiv.org/html/2607.02357v2)).

**샌드박스도 만능은 아니다.** 방어를 아는 의존성 유도 공격은 상용 샌드박스를 "악성"에서 "의심"으로 내렸고 ([Trust Me](https://arxiv.org/html/2605.09594)), Devil 저자들은 "실행 결과가 깨끗하다고 악성 행동이 없다는 증명은 아니다"라고 썼다 ([Devil](https://arxiv.org/html/2611.10830v1)). 문장형 공격(지시 덮어쓰기, 목표 탈취)은 실행해도 드러나는 비율이 63–69%로 가장 낮았다 ([MalSkillBench](https://arxiv.org/html/2606.07131v2)).

업체들이 이 약점에 내놓은 답은 "모델이 튼튼하다"는 주장이 아니라 **구조로 묶는 규칙**이다. 규칙 결과는 LLM이 낮출 수 없다(SkillSpector). LLM은 좁은 범위에서 낮추기만 한다(Cisco). 판정 모델에게 도구도 원본도 주지 않는다(ClawScan). 응답 모양이 틀리면 "판정 못 함"이다(Anthropic CI 도구). 거절은 통과가 아니다(JFrog). 같은 내용은 저장된 판정을 쓴다(Claude Enterprise, Datadog) ([ClawScan](https://github.com/openclaw/clawscan); [scan-plugins](https://github.com/anthropics/claude-plugins-community/blob/main/.github/actions/scan-plugins/README.md); [JFrog](https://research.jfrog.com/post/prompt-injection-vs-scanners/)). [추론] ClawScan 방식은 원본을 안 보므로 직접 주입은 줄지만, 증거를 만드는 검사기들이 놓치거나 속은 것을 그대로 물려받는다. "증거만 보는 판정"과 "원본을 읽는 판정"의 주입 저항을 비교한 측정은 아직 없다.

## 4. 비슷한 분야는 모두 규칙을 먼저 세우고 AI를 위에 얹었다

스팸 필터가 가장 오래된 선례다. SpamAssassin은 사람이 쓴 규칙 300개 넘게로 시작했고, 나중에 통계 학습(Bayes)을 **점수 하나 더하는** 플러그인으로 넣었으며 규칙은 남겼다 ([MERL 보고서](https://www.merl.com/publications/docs/TR2004-091.pdf); [Bayes 플러그인](https://spamassassin.apache.org/full/3.3.x/doc/Mail_SpamAssassin_Plugin_Bayes.txt)). Gmail은 2019년, 기존 체계가 이미 스팸의 99.9% 넘게를 막던 상태에서 TensorFlow 모델을 위에 얹어 남은 부분(이미지 스팸, 새 도메인)을 겨냥했고 하루 1억 통을 더 막았다 [자체 보고] ([Google Workspace](https://workspace.google.com/blog/product-announcements/ridding-gmail-of-100-million-more-spam-messages-with-tensorflow)).

악성코드 쪽은 순서를 거꾸로 한 사례가 깨졌다. 순수 머신러닝 백신을 내세운 Cylance는 악성 파일 끝에 게임 문자열을 붙이기만 해도 통과되는 문제가 나왔다 ([CERT VU#489481](https://www.kb.cert.org/vuls/id/489481)). Microsoft Project Ire는 결정적 분석 도구가 먼저 돌고, LLM이 도구를 부르며 결과를 "증거 사슬"로 쌓고, 별도 검증기가 보고서의 주장을 사슬과 대조한다. 공개 드라이버에서는 정밀도 0.98, 재현율 0.83, 정상의 2%를 걸렀다. 다른 자동 도구가 분류하지 못한 어려운 파일 약 4,000개에서는 정밀도 0.89, **재현율 0.26**, 오탐 4%였다 [자체 보고] ([Microsoft Research](https://www.microsoft.com/en-us/research/blog/project-ire-autonomously-identifies-malware-at-scale/)).

코드 보안 검사(SAST) 쪽도 같다. Semgrep은 규칙 엔진의 기존 지적을 LLM이 "진짜/오탐"으로 가르게 했다. 지적 2,000건 넘게에서 연구원과의 일치율이 진짜 쪽 91% → 96%, 오탐 쪽 25% → 41%로 올랐는데, 처음 전체 일치율은 **약 55%**로 사용자 반응이 시사한 90% 넘게와 크게 달랐다 [자체 보고] ([Semgrep](https://semgrep.dev/blog/2025/building-an-appsec-ai-that-security-researchers-agree-with-96-of-the-time/)). LLM만 쓴 시험에서는 Claude가 낸 IDOR(권한 없이 남의 데이터에 접근하는 버그) 지적의 78%가 오탐이었고, 2026년 LLM만 쓴 기준선은 지적의 88%가 오탐이었다 ([Semgrep IDOR](https://app.semgrep.dev/blog/2025/can-llms-detect-idors-understanding-the-boundaries-of-ai-reasoning); [Semgrep 2026](https://ai.semgrep.dev/blog/2026/introducing-semgrep-custom-workflows)). GitHub은 탐지를 CodeQL에 남기고 LLM에게는 고치기만 맡기며, 고친 코드를 CodeQL로 다시 검사한다 ([GitHub 문서](https://docs.github.com/en/code-security/concepts/code-scanning/copilot-autofix-for-code-scanning)). GitHub 비밀번호 검사는 형식이 정해진 비밀은 정규식으로 두고, 정규식이 못 하는 "일반 비밀번호"에만 AI를 붙였다. 첫 GPT-3.5 판은 시험에서는 잘했지만 "일부 고객 저장소에서 처참하게 실패"했다. 여러 번 투표시키니 답은 안정됐지만 정밀도는 "의미 있게 나아지지 않았고", 더 강한 모델로 한 번 더 확인하는 것이 효과가 있었다. 결과는 일부 조직에서 오탐 94% 감소였다 [자체 보고] ([GitHub](https://blog.github.com/engineering/platform-security/finding-leaked-passwords-with-ai-how-we-built-copilot-secret-scanning/)). 학술 쪽 IRIS는 LLM이 검사 조건만 추론하고 분석은 CodeQL이 하게 해서, 취약점 120개 중 55개를 찾았다(CodeQL만으로는 27개) ([IRIS](https://arxiv.org/abs/2405.17238v3)).

패키지 악성코드(npm, PyPI)가 우리와 가장 가깝다. Socket은 2023년에 정적 분석이 걸러 낸 코드에만 LLM을 돌렸고 결과는 "참고"로만 냈다. npm 전체를 LLM으로 보면 "수백만 달러"가 든다고 했다 ([Socket 2023](https://socket.dev/blog/introducing-socket-ai-chatgpt-powered-threat-analysis)). 사전 거르기로 LLM에 보내는 파일이 77.9%, 비용이 60.9–76.1% 줄었다 [자체 보고, 회사 공저] ([SocketAI](https://arxiv.org/abs/2403.12196)). Datadog BewAIre는 싼 LLM 거름망을 먼저 두는 LLM 우선 방식이었는데, 거름망이 자사와 비슷한 사칭 도메인을 헷갈려서 **LLM 앞에 정적 도메인 검사를 덧붙였다.** 패키지당 비용은 중앙값 0.025달러, 10건 중 9건이 0.072달러 이하였고, 최종 확인은 보안연구팀이 사람 손으로 한다 [자체 보고] ([Datadog](https://www.datadoghq.com/blog/engineering/scaling-malicious-code-detection)). Datadog의 오픈소스 GuardDog은 LLM을 쓰지 않고, 스스로를 "LLM에 넘기기 전 첫 거름망"이라 부른다 ([GuardDog 3.0](https://securitylabs.datadoghq.com/articles/guarddog-3-0-release/)). 독립 비교(악성 6,420개 판, 정상 7,288개)에서는 LLM + 검색 방식 IntelGuard가 F1 95.98로 1등, 규칙만 쓰는 GuardDog이 93.32로 바로 뒤였다. 도구형 LLM 방식은 패키지당 146초, GuardDog은 2.55초였고, 단순히 다시 구현한 LLM 방식은 재현율이 44.41%에 그쳤다. 악성의 80.3%는 회피 기법을 전혀 쓰지 않았다 ([ASE'26 npm 비교](https://arxiv.org/html/2603.27549)). 실전에서 PyPI에 37일간 붙여 본 학습 모델은 공개본 91,949개에서 진짜 92개, 오탐 81개로 정밀도 53%, 오탐률 약 0.09%였다 ([One Detector Fits All](https://arxiv.org/html/2512.04338)).

[추론] 공통 순서는 "결정적 검사기 + 라벨 붙은 평가 세트 → 규칙이 표현 못 하는 한 가지 부류나 규칙 지적의 선별에 AI → AI의 설명·수정은 결정적 엔진이 다시 확인"이다. 순서를 거꾸로 한 곳은 싼 속임수에 깨지거나(Cylance) 정적 검사를 뒤에 덧붙였다(Datadog). LLM만 쓴 곳은 오탐이 대부분이었다(Semgrep 78–88%). 규칙만 쓴 곳은 어떤 부류에 닿지 못하고 규칙을 계속 쓸 사람이 필요했다(SpamAssassin). 이 흐름을 거스른 곳은 ClawHub 하나로, 2026년 11월에 정적 단계를 뺐다. 그 선택의 오류율은 공개되지 않았다.

## 5. Winnow는 무료 증거 엔진을 먼저 끝내고, AI는 애매한 구간에만 묶어서 붙인다

**AI부터 시작하자는 쪽의 가장 강한 논리**를 먼저 짚는다. 시장의 관문이 이미 AI로 판정하니 우리 경쟁 상대는 AI다. 최상위 모델 한 번 호출이 이미 정상 447개 중 오탐 0.7%로 강하고 ([SkillScreen](https://arxiv.org/html/2610.17727v4)), 앞 보고서의 BIV에서도 한 번 호출이 정상 502개 중 0.6%에서 재현율 68.8%를 냈다 ([BIV](https://arxiv.org/html/2605.11770v2)). 규칙만으로는 Cisco 자체 수치가 재현율 7.7%다. 이 논리는 맞는 부분이 있다. 규칙만으로 문장형 공격에서 AI를 이긴다는 근거는 없다. 그래도 지금 AI부터 가지 않는 이유는 다섯 가지다 [권고]. 첫째, 돈을 쓰려면 주인의 말이 있어야 하고, 무료로 할 수 있는 일이 아직 많다. 둘째, 서버(CPU 1.5개, 메모리 2GB, GPU 없음)에서는 모델을 돌릴 수 없다. 4B급 모델도 4비트로 줄이면 약 2.5GB라 메모리 한도를 넘는다고 보며 [추론], 우리 엔진은 스킬 하나에 중앙값 7.7ms(개발 머신, 정상 1,468개)로 이미 목표 1초 안이다 [우리 실측] (`poc/out/m1_smoke.json`; `design/SYSTEM_DESIGN_V1_KO.md`). 셋째, 시스템 설계가 약속한 "받은 내용은 저장하지 않는다", "검사는 네트워크를 쓰지 않는다", "같은 입력이면 같은 결과"와 외부 API 호출이 부딪힌다. Anthropic도 ZDR·CMEK·HIPAA 조직은 이 LLM 검사 대상에서 뺐다(이유는 밝히지 않음) ([Claude 도움말](https://support.claude.com/en/articles/15927065-get-started-with-skill-and-plugin-scanning)). 넷째, 라벨 붙은 고정 시험 세트 없이는 AI가 실제로 나아지게 하는지 알 수 없다. Semgrep의 실제 55% 대 체감 90%가 그 경고다. 다섯째, 지금 만드는 증거 엔진은 AI를 붙일 때 버려지는 일이 아니라 AI를 쓸모 있게 만드는 일이다. 같은 작은 모델이 증거 없이 F1 0.071, 증거와 함께 0.807이었다 ([SKILLLITE](https://arxiv.org/html/2609.36879v1)). 그리고 ClawHub 심판은 원본 없이 검사기 증거만 읽으므로, 잡음 적은 증거를 내는 것만으로 ClawHub 파이프라인(M4 어댑터)에 들어갈 수 있다 [추론] ([ClawScan](https://github.com/openclaw/clawscan)).

무엇을 어디에 맡길지는 공격 부류로 나눈다. 아래 표는 [권고]이고, 근거 칸의 숫자는 출처가 있다.

| 부류 | 맡길 곳 | 이유 |
|---|---|---|
| 숨은 문자, 빈 줄 채우기, 인코딩, 바이트코드 불일치, 위험한 곳에서 받아 실행, 같은 흐름 안 비밀 읽기 → 전송, 검사기를 향한 문구 | **규칙(지금, 무료)** | LLM이 약한 곳이다. 빈 줄 10만 개로 LLM 관문 통과 ([Trail of Bits](https://blog.trailofbits.com/2026/06/03/the-sorry-state-of-skill-distribution/)), 350만 토큰으로 부풀리기 ([Socket](https://socket.dev/blog/npm-package-uses-prompt-injection-and-token-flooding-to-disrupt-ai-malware-scanners)). 패키지 악성의 80.3%는 회피 없음 ([ASE'26](https://arxiv.org/html/2603.27549)) |
| 코드 없는 문장 공격(지시 덮어쓰기, 목표 탈취, 동의 없이 보내게 하기, 금전 남용) | **AI(나중, 유료)** | 정적 검사가 자연어 지시라서 놓침 482건, 규칙 공백으로 놓침 1,120건 ([Demystifying](https://arxiv.org/html/2611.30913v1)). 실행해도 63–69%만 드러남 ([MalSkillBench](https://arxiv.org/html/2606.07131v2)) |
| 목적 적합(이 스킬이 비밀을 읽는 게 설명한 일에 맞나) | **AI(나중, 유료)**, 그전까지는 사전과 학습 점수 | 오탐 원인의 36%가 비밀 접근, 12%가 설명 불일치 ([Demystifying](https://arxiv.org/html/2611.30913v1)). 우리 v0 사전은 비밀을 읽는 정상 295개 중 191개를 "목적과 안 맞음"으로 봤다 [우리 실측] (`poc/out/m1_smoke.json`) |
| 포장(암호화해 숨김), 의존성 유도, 설치할 때만 하는 행동 | **실행 검사(더 나중, 우리 서버에서는 불가)** | 의존성 유도는 샌드박스만 5개 중 5개 [작은 표본] ([Trust Me](https://arxiv.org/html/2605.09594)). 포장은 검사기 8종을 각각 90% 넘게 우회 ([Cloak & Detonate](https://arxiv.org/html/2607.02357v2)). 서버는 docker를 못 씀 |

M1 측정이 중요한 제약을 보여 준다. 정상 1,468개 중 1,344개(91.6%)에 신호가 하나 이상 있었고, "조용히"류 문구(consent=silent)가 붙은 정상도 369개였다 [우리 실측] (`poc/out/m1_smoke.json`). 그러니 "신호가 있으면 AI에 올린다"는 기준으로는 거의 전부를 올리게 된다. AI에 올릴 애매한 구간은 M2 점수가 만들어야 하고, 정상의 10–15% 이하만 올리는 것을 목표로 삼는다 [권고]. SkillSieve의 실측 비율 49,592개 중 13.86%가 기준점이다 ([SkillSieve](https://arxiv.org/html/2604.06550v3)).

| 단계 | 돈 | 할 일 | 끝났다고 볼 기준 |
|---|---|---|---|
| 0 (지금) | 무료, AI 없음 | M2 연결 고리와 점수 v0. 정상 1,471개로 기준선 맞추기. 정상 + 무해하게 심은 악성 짝(쌍둥이)으로 된 고정 시험 세트. 무료 검사기 기준선. 증거마다 번호가 붙은 구조화된 기록(신호 번호, 줄 위치, 문맥). "검토 필요" 구간을 명시. 결정성과 `rules_sha` 기록 | 정상 1,471개 중 높음 판정 1% 이하(G1), 쌍둥이 AUC 0.8 이상(G3) (`design/POC_DESIGN_V1_KO.md`) |
| 1 | 무료 | M5 학습 점수를 출처를 나눠 검증. 애매한 구간이 실제로 몇 %인지 재기. 증거 → 질문문 변환기와 JSON 판정 형식(증거 번호 인용 필수, 정상 근거 칸 포함) 만들기. 토큰 수를 오프라인으로 세어 비용 추정. M4 ClawScan 어댑터. AI 자리는 꺼 둠 | 올림 비율, 스킬당 토큰 수, 쌍둥이 AUC를 출처별로 보고 |
| 2 | 유료, **주인 허락 필요** | 결정 실험 한 번. 같은 시험 세트에서 AI 있음/없음 비교, 싼 모델부터, 세 번 돌려 뒤집힘률 측정. 입력을 보관하지 않는 제공자만 | 새 출처 조각에서 AI가 재현율을 올리면서 오탐을 늘리지 않는지 |
| 3 | 유료, 주인 허락 | 2단계에서 이득이 보일 때만 제품에 선택 사항으로 켬. 애매한 구간만. 개인정보 문구 수정 | 고객별 동의, 비용 상한 |
| 4 | 서브넷 | 아래 표 | 코드만 겨루는 첫 기간에 잡음 바닥 측정 |

AI를 붙일 때의 묶음 규칙도 미리 정한다 [권고]. AI는 강한 규칙 연결 고리를 낮출 수 없고, 애매한 구간만 정한다(SkillSpector·Cisco 방식). AI의 JSON 판정은 증거 번호를 인용해야 하고, 아무것도 인용하지 않은 판정은 결정적 중재기가 버린다(Project Ire의 검증기 방식). 거절, 응답 모양 오류, 시간 초과는 "검사 못 함" 또는 "의심"이지 절대 "안전"이 아니다(JFrog, Anthropic). 판정은 (스킬 해시, 엔진 버전, 질문문 해시, 모델) 조합으로 저장해 같은 입력엔 같은 답을 준다(Claude Enterprise, Datadog). L0이 숨은 구간을 먼저 걷어 내거나 표시하고, 스킬의 글은 "자료"로 인용해서만 넘기며, 검사기를 향한 문구(scanner-address)는 그 자체로 점수가 붙는 신호다(JFrog의 "주입 자체를 신호로"). 투표는 비용 대비 정밀도 이득이 없었으므로(GitHub) 쓰더라도 모델 간 불일치를 "의심"으로 다룰 때만 쓴다(SkillSieve).

비용은 공개된 스킬당 수치로 계산했다 [계산]. 하루 1,000건 검사에 10–15%(100–150건)를 AI에 올린다고 가정한다. 우리 스킬의 실제 크기로 토큰을 세지 않았으므로 1단계에서 다시 잰다.

| 방식 | 스킬당 | 하루(100–150건 올림) | 근거 |
|---|---|---|---|
| 우리 규칙 엔진 | 0달러, 중앙값 7.7ms | 0달러 | [우리 실측] `poc/out/m1_smoke.json` |
| 작은 API 모델 한 번 호출 | 0.0008–0.0012달러 | 약 0.08–0.18달러 | ([SkillScreen](https://arxiv.org/html/2610.17727v4)) |
| 작은 모델 도구형 | 0.0004–0.0047달러 | 약 0.04–0.71달러 | ([Demystifying](https://arxiv.org/html/2611.30913v1)) |
| 최상위 모델 한 번 호출 | 0.0043–0.0088달러 | 약 0.43–1.32달러 | ([SkillScreen](https://arxiv.org/html/2610.17727v4)) |
| 단계식의 올린 건당 비용 | 0.04달러 | 약 4–6달러 | ([SkillSieve](https://arxiv.org/html/2604.06550v3)) |
| 최상위 모델 도구형 | 0.031–0.553달러 | 약 3–83달러 | ([Demystifying](https://arxiv.org/html/2611.30913v1)) |

결정 실험(2단계)은 시험 세트를 정상 1,471개 + 심은 항목 약 150개, 합계 약 1,620개로 가정하면, 세 번씩 돌릴 때 작은 모델 한 번 호출로 약 4–6달러, 최상위 모델 한 번 호출로 약 21–43달러다. 애매한 구간(약 15%, 약 245개)만 세 번 돌리면 각각 약 0.6–0.9달러, 약 3–7달러다 [계산]. 참고로 시장에 공개된 스킬 심층 검사 가격은 건당 0.05달러(SkillAudit)이고, 패키지 악성 검사의 실제 비용은 건당 중앙값 0.025달러(Datadog)다 ([SkillAudit, 앞 보고서](https://skillaudit.vercel.app/); [Datadog](https://www.datadoghq.com/blog/engineering/scaling-malicious-code-detection)).

서브넷에서는 채점에 LLM 심판을 쓰지 않는다는 현재 설계(`design/DESIGN_KO.md` §3-1)를 유지한다. 남는 질문은 마이너 코드가 LLM을 부를 수 있느냐다.

| 방안 | 좋은 점 | 문제 | 선례 | 판단 [권고] |
|---|---|---|---|---|
| 코드만 (LLM 금지) | 결정적, 공짜, 잡음 작음 | 문장형 공격의 상한이 낮다. 정적 F1 0.37–0.57 대 하이브리드 0.81–0.93 ([SKILLLITE](https://arxiv.org/html/2609.36879v1); [SkillSieve](https://arxiv.org/html/2604.06550v3)). LLM 한 번 호출보다 못한 우승자가 나올 수 있음 | — | 첫 기간에만. 기준선과 잡음 바닥 측정용 |
| 마이너가 고른 API, 각자 키 | 상한 높음 | 숨긴 시험지가 마이너 계정 기록으로 샌다. 모델 고르기와 돈 싸움이 됨. 상한에서 갑자기 0점 | ORO: 실행 한 번에 예선 2달러, 경기 5달러 상한, 상한에 닿으면 진행 중 과제 0점 ([ORO](https://oroagents.com/docs/miners/inference-providers)). 한 빌드가 5.24달러를 써서 경기 과제 180개 중 55개를 잃음 [우리 기록] (`/home/dev/.claude/projects/-home-dev/memory/sn15-race-run-5-dollar-cap-kills-tasks.md`) | 반대 |
| 운영자 키 + 중계(허용 모델 목록, 달러 상한, 제공자 기록 끔) | 상한 높음, 누설 막음 | 판정이 흔들림, 우리 돈, 모델 교체 때 성적 표류 | Ridges: 허용 밖 모델 403, 예산 초과 429, 예시 상한 0.29달러 ([Ridges](https://github.com/ridgesai/ridges/blob/main/docs/sandbox.md)). Harnyx: 키는 샌드박스에 안 들어감, 예시 예산 0.1달러 ([Harnyx](https://github.com/harnyx/harnyx/blob/main/docs/api/flows.md)) | 차선. 고정 모델이 안 될 때 |
| 검증자가 고정 오픈 모델 + 스킬당·평가당 토큰 상한 | 순위를 코드(증거 추출, 거르기, 질문문, 중재기)가 정함. 누설 없음 | 검증자 GPU 필요. 마이너 20명 × 스킬 1,000개 × 19–28초면 평가 한 번에 약 140 GPU시간, 14%만 올리면 약 20 GPU시간 [계산, 측정 안 함]. 이런 서브넷 선례는 못 찾음 | 운영자가 경기마다 모델 하나를 고정한 SOMA(약 0.02달러/실행, OpenRouter 경유) [우리 기록] | **권고.** `DESIGN_KO.md` §7과 같은 방향. 단, GPU 비용을 재기 전엔 확정하지 않음 |

어느 방안이든 다음을 함께 둔다 [권고]. 판정은 (스킬 해시, 마이너 코드 해시)로 저장한다. 왕좌 교체에 필요한 점수 차이는 같은 시험지를 반복해 잰 흔들림으로 정한다. 공개 악성 모음(MASB, MalSkillBench)은 모델이 이미 학습했을 수 있으므로 채점에 쓰지 않고, 마감 뒤 게시된 스킬만 쓴다. OpenAI가 2026-02-23 SWE-bench Verified 보고를 멈춘 이유가 바로 학습 노출이었다 ([OpenAI](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)). 토큰 상한은 스킬당뿐 아니라 평가 전체에도 둔다.

## 결론

질문은 "AI를 쓰느냐 마느냐"가 아니라 "AI를 어디에 두고 무엇을 바꾸게 허락하느냐"였다. 시장의 AI 관문들은 판정 권한을 크게 주었지만, 새로 올라오는 스킬에서 잰 오류율을 공개한 곳은 하나도 없다. 그래서 Winnow가 처음부터 내세울 수 있는 것은 "더 똑똑한 판정"이 아니라 **잰 결과를 공개하는 판정**이다. 고정 시험 세트, 출처별 성적, 뒤집힘률이 그 내용이다. 이것은 AI를 붙이든 안 붙이든, 서브넷 검증자가 되든 제품이 되든 그대로 쓰인다. 증거 엔진 역시 우리가 LLM을 한 번도 돌리지 않아도 ClawHub처럼 "증거만 읽는 AI 심판"의 입력으로 팔 수 있는 물건이다 [추론].

남은 빈칸 가운데 우리가 싸게 메울 수 있는 것이 하나 있다. "증거만 보여 주는 판정"이 "원본을 읽는 판정"보다 주입과 설득에 정말 강한지는 아무도 재지 않았다. 증거 형식과 쌍둥이 시험 세트를 만들면 2단계 결정 실험에 이 비교를 끼워 넣을 수 있고, 비용은 몇 달러 수준이다 [계산]. 이 결과는 우리 설계를 정당화할 뿐 아니라, 문헌에 아직 없는 숫자라서 신뢰를 쌓는 첫 공개 자료가 될 수 있다 [추론]. 확인하지 못한 것도 분명히 해 둔다. ClawHub의 운영 모델명은 ClawScan README의 자기 주장이다. 검증자 GPU 비용은 산수일 뿐 측정이 아니다. 대부분의 성적은 심사 전 논문이고 정상 표본이 수십–수백 개라 오탐률 범위가 넓다. 우리 스킬의 실제 토큰 수를 세지 않아 비용 표는 다른 논문의 스킬 크기를 그대로 빌렸다.
