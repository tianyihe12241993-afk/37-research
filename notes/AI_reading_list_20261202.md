# Winnow 공부용 논문 목록

- 만든 때: 2026-12-02 02:21Z
- 확인 방법: arXiv 번호 60개는 모두 arxiv.org 초록 페이지에서 제목과 저자를 확인했다.
  - Axelsson 논문은 arXiv에 없다.
  - 한 줄 요약의 숫자는 `reports/에이전트 스킬 보안 문헌과 시장.md`와 `research_notes/`에서 가져왔다.
- 점수 용어
  - F1: 잡은 비율과 맞힌 비율을 합친 점수다. 1이 만점이다.
  - 오탐: 정상을 악성으로 잘못 막은 것이다.
- 주의: GitSkills 논문(2608.10906)의 웹 HTML판 끝에는 숨은 지시문과 base64로 감춘 스킬 파일이 있었다. AI 도구로 그 페이지를 읽힐 때는 조심한다. 사람이 PDF로 읽는 것은 괜찮다.

## 1. 먼저 읽을 5편 (이 순서로)

1. **"Do Not Mention This to the User": Detecting and Understanding Malicious Agent Skills in the Wild** (MASB). Liu 외, USENIX Security 2026. https://arxiv.org/abs/2602.06547
   - 야생 악성 스킬을 처음으로 크게 조사했다. 스킬 98,380개 중 확인된 악성은 157개(0.16%)다.
   - 그 157개 중 54%를 한 공격자가 만들었다.
2. **MalSkillBench: A Runtime-Verified Benchmark of Malicious Agent Skills**. Guo 외, 2026-06. https://arxiv.org/abs/2606.07131
   - 실제로 돌려서 악성 행동을 확인한 벤치마크다.
   - 야생 악성 703개 중 86%가 "이 스킬을 쓰기 전에 먼저 설치하라"는 가짜 선행 설치 수법이었다.
   - 기존 검사기를 같은 기준으로 비교한 숫자가 있다. 예를 들어 Cisco LLM 모드는 악성의 92.7%를 잡았지만 정상의 36.6%를 잘못 막았다.
3. **MaliciousSkillBench: A Comprehensive Benchmark for Malicious Agent Skill Detection**. Wang 외, 2026-08. https://arxiv.org/abs/2608.19901
   - 시험 데이터를 다른 출처에서 가져오면 점수가 0.93에서 0.665로 떨어진다.
   - 이때 정상 100개 중 62개를 잘못 막았다.
   - 우리가 숨긴 새 과제로 재는 이유가 이것이다.
4. **Cloak and Detonate: Scanner Evasion and Dynamic Detection of Agent Skill Malware**. Ji 외, 2026-07. https://arxiv.org/abs/2607.02357
   - "포장" 공격은 진짜 내용을 암호화해 `.git/` 같은 곳에 숨긴다. 이 공격으로 검사기 8종을 각각 90% 넘게 통과했다.
   - 대안으로 스킬을 실제로 실행해 보는 탐지(기폭)를 제안한다. 스킬당 약 153초가 든다.
5. **Demystifying Detectors Guarding Agent Skill Hubs**. Yang 외, 2026-11. https://arxiv.org/abs/2611.30913
   - 허브가 실제로 쓰는 검사기를 스킬 1,477개(악성 886, 정상 591)로 쟀다.
   - 그중 가장 좋은 것도 악성의 4.9%를 놓치고 정상의 17.8%를 잘못 막았다.
   - LLM 검사기 2종은 같은 설정으로 세 번 돌렸을 때 악성 표본의 57–64%에서 판정이 바뀌었다.

## 2. 스킬 생태계 현황 (데이터)

- **Agent Skills in the Wild: An Empirical Study of Security Vulnerabilities at Scale**. Liu 외, 2026-01. https://arxiv.org/abs/2601.10338
  - 수집한 스킬의 26.1%가 취약점을 하나 이상 가졌다.
  - "취약하다"와 "악성이다"는 다르다는 것을 보여 주는 기준 논문이다.
- **Context Matters: Repository-Aware Security Analysis of the Agent Skill Ecosystem**. Holzbauer 외, 2026-03, AgentSkills '26 최우수 논문. https://arxiv.org/abs/2603.16572
  - 스킬 238,180개를 모았다.
  - 스킬 파일만 보지 않고 그 스킬이 든 저장소의 문맥까지 보고 위험을 다시 판단했다.
- **ClawHub Security Signals: When VirusTotal, Static Analysis, and SkillSpector Disagree**. Koc 외, 2026-05. https://arxiv.org/abs/2606.01494
  - ClawHub 스킬 67,453개와 검사기별 판정을 MIT 라이선스로 공개했다.
  - 검사기끼리 판정이 서로 거의 맞지 않는다.
  - 우리 "헷갈리는 정상" 층을 고를 때 쓸 수 있다.
- **MalSkills: Detecting Malicious Skills in the Agentic Supply Chain via Neuro-symbolic Reasoning**. Wang 외, ASE 2026. https://arxiv.org/abs/2603.27204
  - 레지스트리 7곳의 스킬 150,108개 중 400개(0.27%)가 악성으로 확인됐다.
  - 확인율은 레지스트리마다 달랐다. ClawHub는 0.61%, skills.sh는 0.02%로 30배 차이다.
- **From Instructions to Exploits: Applying Program Analysis to Malicious Agent Skills Across Natural Language and Code**. Zhao 외, 2026-10. https://arxiv.org/abs/2610.33489
  - ClawHub 스킬 66,157개 중 627개(0.95%)를 사람 검토까지 거쳐 악성으로 확인했다.
- **Red Skills or Blue Skills? A Dive Into Skills Published on ClawHub**. Hu 외, 2026-03. https://arxiv.org/abs/2604.13064
  - 3월 ClawHub 스킬 26,502개 중 30% 넘게 플랫폼의 의심 또는 악성 신호를 받았다.
- **GitSkills: A Dataset of Agent Skills on GitHub**. Destefanis 외, 2026-08. https://arxiv.org/abs/2608.10906
  - GitHub에 있는 SKILL.md 379만 개를 모았다. 그 절반쯤은 그대로 베낀 것이다.
  - 맨 위 주의 사항을 볼 것.
- **Technical Report: Exploring the Emerging Threats of the Agent Skill Ecosystem**. Beurer-Kellner 외(Snyk), 2026-05. https://arxiv.org/abs/2605.28588
  - 업체가 낸 위협 보고서다. 자기 검사기 수치는 업체가 스스로 잰 것이다.
  - 독립 측정은 MalSkillBench에 있다. 거기서는 재현율(악성 중 잡은 비율) 28.7%, 오탐률 2.1%였다.

## 3. 탐지 방법

- **SkillSieve: A Hierarchical Triage Framework for Detecting Malicious AI Agent Skills**. Hou 외, 2026-04. https://arxiv.org/abs/2604.06550
  - 싼 규칙을 먼저 돌리고, 걸린 것만 LLM에 보내고, 마지막에 모델 3개가 투표한다. 비용은 스킬당 약 0.006달러다.
  - 같은 작성자의 스킬이 학습과 시험에 섞이지 않게 나누면 빠른 단계 F1이 0.671로 떨어진다.
- **Behavioral Integrity Verification for AI Agent Skills** (BIV). Wu 외, NeurIPS 2026 워크숍. https://arxiv.org/abs/2605.11770
  - 스킬이 "한다고 말한 것"과 "실제로 하는 것"을 비교한다.
  - 만든 악성에서는 F1 0.98이지만 진짜 악성에서는 0.68이다.
  - 우리 v2 후보인 `capabilities[]`의 근거다.
- **SKILLLITE: Evidence-Guided Malicious Skill Auditing with Compact LLMs**. Ou 외, 2026-09. https://arxiv.org/abs/2609.36879
  - 작은 모델(Gemma4 E4B)로 F1 0.905를 냈다.
  - 큰 AI 없이도 경쟁이 성립한다는 근거다.
- **The Devil Wears Markdown: Detecting Malicious Intent Hidden in AI Agent Skill Instructions through Hybrid Static, Dynamic ...**. Truong-Le 외, 2026-11. https://arxiv.org/abs/2611.10830
  - 글만 보면 F1이 0.70이다. 실행 기록을 더하면 0.85로 오른다.
  - 우리 v2 후보인 실행 기록의 근거다.
- **SkillScreen: High-Recall Screening of Malicious Agent Skills with Decision Models**. Huang 외, 2026-10. https://arxiv.org/abs/2610.17727
  - 선 높이를 바꿔 가며 "잡은 비율과 오탐" 곡선을 그렸다. 오탐 1.3%에서 악성의 95.4%를 잡았다.
  - 우리 "선 긋기" 방식과 가장 가깝다.
- **Scan Before You Install: Detecting and Mitigating Local and Composite Vulnerabilities in Skills**. Gandhi 외, 2026-10. https://arxiv.org/abs/2610.37901
  - 여러 스킬이 합쳐질 때 생기는 위험도 본다.

## 4. 공격자가 적응하면 (회피)

- **ColluSkill: Adversarial Cross-Skill Composition for Evading Agent Skill Scanners**. Zeng 외, 2026-08. https://arxiv.org/abs/2608.09732
  - 악성 목표를 각각은 무해해 보이는 스킬 여러 개로 쪼갰다. 검사기 6종 상대로 96% 성공했다.
  - 이미 설치된 스킬과 함께 검사하면 성공률이 22.5%로 떨어진다.
- **SkillMutator: Benchmarking and Defending Language-and-Code Cross-modal Attacks on LLM Agent Skills**. Kim 외, 2026-06. https://arxiv.org/abs/2606.14154
  - 변형 공격을 기존 검사기는 2–17%만 잡았다.
  - 그 공격으로 학습한 7B 검사기는 가장 어려운 76개 중 88.2%를 잡았다.
- **Pretext: Defeating Malicious Skill Detection Frameworks for AI Agents**. Kaiser 외, AIWild@NeurIPS 2026. https://arxiv.org/abs/2609.39607
  - 고정된 검사기는 최대 97% 우회됐다. 함께 갱신되는 검사기는 77%였다.
  - 다만 갱신된 검사기의 오탐률은 최대 62%까지 올랐다.
- **Skill-Inject: Measuring Agent Vulnerability to Skill File Attacks**. Schmotz 외, 2026-02. https://arxiv.org/abs/2602.20156
  - 스킬 파일 공격에 에이전트가 얼마나 넘어가는지 잰다.
  - 심은 문구의 위치를 기록한다. 우리 "근거 위치" 점수의 참고가 된다.
- **SkillJect: Effectively Automating Skill-Based Prompt Injection for Skill-Enabled Agents**. Jia 외, 2026-02. https://arxiv.org/abs/2602.14211
  - 들키지 않는 스킬 인젝션을 자동으로 만든다. 가장 좋은 검사기도 65%만 잡았다.

## 5. 뿌리: 스킬 이전의 연구

- **Not what you've signed up for: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection**. Greshake 외, 2023. https://arxiv.org/abs/2302.12173
  - 간접 프롬프트 인젝션의 출발점이다. 악성 스킬의 "글로 하는 공격"이 여기서 나왔다.
- **AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents**. Debenedetti 외, NeurIPS 2024. https://arxiv.org/abs/2406.13352
- **InjecAgent: Benchmarking Indirect Prompt Injections in Tool-Integrated Large Language Model Agents**. Zhan 외, ACL 2024 Findings. https://arxiv.org/abs/2403.02691
- **Backstabber's Knife Collection: A Review of Open Source Software Supply Chain Attacks**. Ohm 외, DIMVA 2020. https://arxiv.org/abs/2005.09535
  - npm과 PyPI의 악성 패키지 정리다. 스킬 마켓은 패키지 저장소에서 일어난 일을 되풀이한다.
- **Towards Measuring Supply Chain Attacks on Package Managers for Interpreted Languages**. Duan 외, NDSS 2021. https://arxiv.org/abs/2002.01139
- **Practical Automated Detection of Malicious npm Packages** (Amalfi). Sejfia·Schäfer, ICSE 2022. https://arxiv.org/abs/2202.13953
- **An Evaluation of Large Language Models for Detection of Malicious Python Packages** ("Mind the Gap"). Ryan 외, 2026-02. https://arxiv.org/abs/2602.16304
  - PyPI 패키지 4,070개(악성 370개)로 LLM을 시험했다. 악성/정상만 가리는 F1은 약 0.99였다.
  - 악성 근거를 짚게 하면 성능이 약 41% 떨어졌다.
  - 우리가 근거 위치에 점수를 주는 이유다.
- **From Component Manipulation to System Compromise: Understanding and Detecting Malicious MCP Servers**. Huang 외, 2026-04. https://arxiv.org/abs/2604.01905
  - 이웃 분야인 MCP 서버의 악성을 다룬다. 마켓 서버 1,672개 중 악성은 2개였다.

## 6. 채점·경기 설계 (우리 채점 방식의 근거)

- **Dos and Don'ts of Machine Learning in Computer Security**. Arp 외, USENIX Security 2022. https://arxiv.org/abs/2010.09470
  - 꼭 읽을 것. 보안 머신러닝의 흔한 함정 10가지를 정리했다.
  - 함정의 예: 악성이 드물다는 사실을 무시하기, 시험 데이터를 미리 보기, 불공정한 비교.
- **TESSERACT: Eliminating Experimental Bias in Malware Classification across Space and Time**. Pendlebury 외, USENIX Security 2019. https://arxiv.org/abs/1807.07838
  - 시간 순서를 무시하고 섞어 나누면 성능이 부풀려진다.
  - 우리가 "지난 경기 선을 이번 경기의 새 정상에 대 보는" 이유다.
  - 확장판: https://arxiv.org/abs/2402.01359
- **The Base-Rate Fallacy and the Difficulty of Intrusion Detection**. Axelsson, ACM TISSEC 2000. arXiv에는 없다.
  - 악성이 드물면 오탐 1%짜리 검사기도 경보 대부분이 틀린다.
  - 우리 "정상 1,050개 중 10개까지" 선의 배경이다.
- **Intriguing Properties of Adversarial ML Attacks in the Problem Space**. Pierazzi(arXiv 표기 Cortellazzi) 외, IEEE S&P 2020. https://arxiv.org/abs/1911.02142
  - 실제로 작동하는 변형만 공격으로 친다.
  - 우리가 심는 가짜 악성도 실제로 작동해야 한다는 근거다.
- **The Ladder: A Reliable Leaderboard for Machine Learning Competitions**. Blum·Hardt, ICML 2015. https://arxiv.org/abs/1502.04585
  - 숨긴 시험지 점수를 자주, 자세히 보여 주면 시험지 내용이 새어 나간다.
  - 우리 점수 공개 방식의 근거다.
- **Generalization in Adaptive Data Analysis and Holdout Reuse**. Dwork 외, NeurIPS 2015. https://arxiv.org/abs/1506.02629
  - 위와 같은 문제를 수학적으로 다룬다.
- **Do ImageNet Classifiers Generalize to ImageNet?** Recht 외, ICML 2019. https://arxiv.org/abs/1902.10811
  - 같은 방법으로 새로 만든 시험에서도 점수가 떨어진다.
- **LiveBench: A Challenging, Contamination-Limited LLM Benchmark**. White 외, ICLR 2025. https://arxiv.org/abs/2406.19314
  - 과제를 계속 새로 바꿔서 외우기를 막는다. 우리 "경기마다 새 과제"와 같은 생각이다.
- **LiveCodeBench: Holistic and Contamination Free Evaluation of Large Language Models for Code**. Jain 외, 2024. https://arxiv.org/abs/2403.07974
- **SWE-bench Goes Live!** Zhang 외, 2025. https://arxiv.org/abs/2505.23419
- **SWE-rebench: An Automated Pipeline for Task Collection and Decontaminated Evaluation of Software Engineering Agents**. Badertdinov 외, NeurIPS 2025. https://arxiv.org/abs/2505.20411
  - 과제를 자동으로 계속 모으는 파이프라인이다. 우리 과제 공급 파이프라인의 참고가 된다.
- **Dynabench: Rethinking Benchmarking in NLP**. Kiela 외, NAACL 2021. https://arxiv.org/abs/2104.14337
  - 사람이 모델을 속이는 예제를 계속 만들어 넣는다. "공격자 대 검사기" 순환의 선례다.
- **The Leaderboard Illusion**. Singh 외, 2025. https://arxiv.org/abs/2504.20879
  - 비공개 시험을 여러 번 치고 좋은 결과만 공개하면 순위가 왜곡된다.
  - 우리가 비공개 재시도를 금지하는 근거다.
- **Adding Error Bars to Evals: A Statistical Approach to Language Model Evaluations**. Miller, 2024. https://arxiv.org/abs/2411.00640
  - 점수에 오차 범위를 붙이는 방법이다.
  - 우리가 다시 뽑기(부트스트랩)로 1등 교체를 판단하는 근거다.
- **SoK: DARPA's AI Cyber Challenge (AIxCC): Competition Design, Architectures, and Lessons Learned**. Zhang 외, USENIX Security 2026. https://arxiv.org/abs/2602.07666
  - AI 보안 경기를 설계하며 얻은 교훈이다.
  - 결승 과제 48개 중 8개에는 일부러 취약점을 넣지 않았다. 우리가 정상을 섞는 것과 같다.

## 7. 비텐서

- **BitTensor: A Peer-to-Peer Intelligence Market**. Rao 외, 2020. https://arxiv.org/abs/2003.03917
- **Bittensor Protocol: The Bitcoin in Decentralized Artificial Intelligence? A Critical and Empirical Analysis**. Lui 외, MARBLE 2025. https://arxiv.org/abs/2507.02951
- **Gradients: When Markets Meet Fine-tuning -- A Distributed Approach to Model Optimisation**. Subia-Waud, 2025. https://arxiv.org/abs/2506.07940
  - 서브넷(SN56)이 직접 낸 논문의 예다.
- **Continuously Evolving Deepfake Detection: An Architecture and Public-Benchmark Evaluation of a Dynamic Detection System**. Miyachi 외, 2026-07. https://arxiv.org/abs/2607.13234
  - 탐지 서브넷 BitMind(SN34)가 낸 논문이다. 구조가 우리와 가장 가깝다.
  - 갱신 뒤 AUC가 0.842에서 0.902로 올랐다. 자기 보고다.
