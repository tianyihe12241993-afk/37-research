# 작업 구조와 스킬 자료 관리 v1 (2026-12-03)

**사용자 결정 (12-03 원문)**
> "1. 다 받으라. 천천히 받으라. 2. 악성도 받아놓고 정확히 관리하라. 이건 실지 큰 프로젝트이고 앞으로 작기간 가야하기때문에 지금부터 작업구조, 홀더들을 잘 관리하도록 정확히 진행하고 반복되는일들같은것들도 모듈이라 스킬들 같은걸로 정의해놓아서 앞으로도 정상적으로 사용,갱신 하룻있게 해야 한다."

- 1 = ClawHub 전부(목록 87,942개)와 조사에서 찾은 공개 저장소를 받습니다. 천천히(아래 속도) 받습니다.
- 2 = 공개 악성 자료집(P3)을 받습니다. 격리하고, 장부에 적고, 실행하지 않습니다.
- 3 = 폴더 구조를 고정하고, 반복 작업은 코드 모듈 + Claude Code 스킬로 정의합니다.

---

## 1. 폴더 지도

```
/home/dev/work/37/
  README_LOCAL.md            작업공간 지도 (이 문서와 맞춤)
  37/                        공개 서브넷 코드 (영어만)
  37-web/                    공개 웹사이트 저장소 (영어만, 지금은 비공개 유지 = 푸시 안 함)
  37-research/               비공개 연구 + PoC (한국어 가능, git)
    STATE.md TODO.md README.md
    design/ notes/ reports/ research_notes/ bundle/ exports/ presentations/ archive/ ops/
    poc/                     검사 엔진 winnow_scanner (제품 코드)
    skilldata/               [새] 스킬 자료 수집·관리 모듈 (파이썬 패키지, 표준 라이브러리만)
    .claude/skills/          [새] 반복 작업 스킬 (git으로 버전 관리)
    tools/                   지난 일회성 스크립트 (그대로 둠. 새 반복 작업은 skilldata로)
    data/p0/                 검증자 비밀 과제 (그대로. store와 섞지 않음. PoC는 절대 읽지 않음)
    data/benign, data/clawhub → store로 옮기고 같은 이름의 링크만 남김 (옛 경로가 깨지지 않게)
  store/                     [새] 모든 스킬 자료. git 밖. 어디에도 올리지 않음
    README.md                무엇이 어디 있나, 규칙
    registry/skills.db       장부 (SQLite)
    raw/github/<owner>__<repo>/          git 복제본
    raw/clawhub/<owner>__<slug>/<version>/  글 파일
    raw/datasets/<이름>/      정상 위주 공개 자료집
    quarantine/<이름>/        진짜 악성이 든 자료집 (읽기 전용, 실행 권한 없음)
    views/                   용도별 목록 (스킬 번호 목록 파일. 복사본 아님)
    logs/  runs/             수집 기록, 엔진 실행 결과
  preview/                   사이트 스크린샷
```

**왜 store를 git 밖에 두나**
- 37-research는 GitHub(비공개)로 푸시됩니다. 실수로 `git add -A`를 해도 10 GB나 악성 표본이 올라가지 않게 합니다.
- 검증자 비밀(`data/p0`)과 바깥 세계 자료(store)를 물리적으로 나눕니다.

---

## 2. 장부 (registry/skills.db)

스킬 하나의 한 버전 = 한 줄입니다.

| 칸 | 뜻 |
|---|---|
| `skill_uid` | 글 파일들의 (경로, 내용 지문) 목록으로 만든 지문. 같은 내용이면 출처가 달라도 같은 번호 |
| `source_id` | 예: `github:anthropics/skills`, `clawhub`, `dataset:MaliciousSkillBench` |
| `source_ref` | 저장소@커밋:경로, owner/slug@버전, 자료집 안 번호 |
| `store_path` | store 안의 위치 |
| `tier` | A 공식 회사 / B 인기 커뮤니티 / C 야생 / M 악성 자료집 / H 우리가 만든 무해 예시 |
| `label` | `benign_assumed` / `unknown` / `flagged` / `malicious` / `benign_by_dataset` |
| `label_source` | 예: `tier-A`, `clawscan:suspicious`, `dataset:S4:malicious` |
| `family` | 자료집이 준 공격 종류 (있을 때만) |
| `license`, `use_policy` | 라이선스와 쓰임 제한 (`ok` / `internal-eval-only` / `no-redistribution`) |
| `first_seen_utc`, `published_utc` | 우리가 처음 본 때, 출처가 밝힌 게시 시각 |
| `n_files`, `n_bytes`, `n_binary` | 글 파일 수, 크기, 저장하지 않은 바이너리 수 |
| `dup_of` | 먼저 본 같은 내용의 `skill_uid` |
| `gone_utc` | 출처에서 사라진 때 (악성이 지워지는 것도 기록) |

다른 표: `sources`(출처마다 주소, 등급, 라이선스, 받은 시각), `fetch_runs`(수집마다 시작·끝·개수·오류).

**첫 본 시각을 남기는 이유**: 서브넷에서는 "경기 마감 뒤 새로 올라온 정상 스킬"이 시험지 재료입니다. 장부가 그 날짜를 이미 갖고 있으면 그대로 넘어갑니다.

---

## 3. 등급과 라벨

| 등급 | 무엇 | 기본 라벨 | 쓰임 |
|---|---|---|---|
| A | 공식 회사·벤더 저장소 (Anthropic, OpenAI, Microsoft 등) | `benign_assumed` | 오탐 측정, 기준선 맞추기 |
| B | 인기 커뮤니티 저장소 (실제 관리자, 별 200개 이상 등) | `benign_assumed` (약함) | 오탐 측정 보조 |
| C | 야생 (ClawHub, 그 밖의 저장소) | `unknown`, ClawScan 의심이면 `flagged` | 비교, 사람 확인, 신고 후보 |
| M | 공개 악성 자료집 | 자료집 라벨 그대로 | 탐지율 측정 |
| H | 우리 무해 예시 (`poc/examples`) | 예시마다 정함 | 테스트 |

- **같은 내용은 하나로 셉니다** (`dup_of`). 모음 저장소가 다른 저장소를 복사한 경우가 많기 때문입니다.
- **보정용과 측정용을 나눕니다.** 출처(저장소) 단위로 나눠, 기준선을 맞춘 자료로 다시 재지 않습니다. 단어만 보는 모델이 무작위 분할 0.932에서 출처 분할 0.665로 떨어진 사례가 있습니다 (POC_DESIGN §4 L4).

---

## 4. 악성 자료 관리 (사용자 12-03: "정확히 관리")

1. **자리**: `store/quarantine/<자료집>/`에만 둡니다. git, 웹사이트, 공개 문서, 노트에 원문을 복사하지 않습니다.
2. **글만 저장합니다.** 실행 파일과 압축 안의 바이너리는 지문·크기·경로만 적고 저장하지 않습니다. 암호 걸린 원본 압축(예: Datadog, 비밀번호 "infected")은 **풀지 않은 채** 보관하고, 글 파일만 꺼냅니다.
3. **권한**: 꺼낸 뒤 폴더·파일을 읽기 전용으로 바꾸고 실행 권한을 모두 뺍니다.
4. **실행 금지**: 실행, 설치, import, 링크 따라가기를 하지 않습니다. 엔진은 글로만 읽습니다(지금 설계 그대로).
5. **인용할 때는 무력화**합니다: `hxxp://`, `example[.]com`. 악성 주소·지갑·IOC는 공개 저장소와 사이트에 절대 쓰지 않습니다.
6. **라이선스를 지킵니다.**
   - "학술 연구 전용"(MalSkillBench), 비상업(SkillTrustBench, CC BY-NC-SA) → `internal-eval-only`. 내부 측정에만 쓰고, 제품 학습·서브넷 과제·공개 숫자에는 쓰기 전에 따로 정합니다.
   - 신청해야 받는 자료(MASB 전체 표본, VSMEx, Backstabber's Knife)는 받지 않습니다. 외부 연락이 필요하기 때문입니다.
7. **장부에 다 적습니다**: 출처 주소, 받은 시각, 원본 지문, 라이선스, 라벨, 개수.
8. **받는 방법**: python urllib 또는 git만 씁니다. curl·wget은 쓰지 않습니다(이 서버의 보안 감시가 경보를 냄).

**받을 목록 (1차, `notes/U_public_benchmarks_20261201.md` 표 1-1)**: 에이전트 스킬 자료집만 받습니다. MCP·npm·PyPI 같은 인접 자료(1-2, 1-3)는 나중에 정합니다.

| 번호 | 자료집 | 라이선스 | 비고 |
|---|---|---|---|
| S4 | MaliciousSkillBench | 메타 CC BY 4.0, 원문은 원 출처 조건 | 13개 출처 모음, 악성 7,505 / 정상 2,235. 먼저 받음 |
| S1 | MalSkillBench | 학술 전용 | 3,944 / 4,000 |
| S2 | SkillTrustBench | CC BY-NC-SA 4.0 | 비상업 |
| S5 | Agent Skill Malware | MIT | 야생 악성 원문 |
| S6 | SkillHarm | CC BY 4.0 | 합성 |
| S7 | ATR Skill Security Benchmark | MIT | 어려운 정상 포함 |
| S8 | AgentTrap | other | 무해화 설계 |
| S9 | SkillLeakBench | MIT | 메타데이터 위주 |
| S10 | SkillFortifyBench | MIT / Elastic 2.0 | 합성 |
| S11 | SkillSafetyBench | Apache-2.0 | 에이전트 행동용 |
| S12 | Skill-Inject | MIT | 근거 줄 있음 |
| S13 | SkillTrojan | Apache-2.0 | 예시 3개 |
| S14 | ClawHub Security Signals | MIT | ClawScan 라벨 66k (AI 라벨) |
| S15 | MalSkills | Apache-2.0 (자료 조건 확인 필요) | 100 / 100 |
| S17 | Devil Wears Markdown | CC BY 4.0 | Zenodo zip 77.7 MB |
| S20 | Datadog AI-Skills 하위 묶음 | Apache-2.0 | 실제 악성, 암호 압축 그대로 보관 |

---

## 5. 받는 속도와 순서

- **ClawHub**: 공식 문서 한도는 익명 읽기 1분에 3,000번, 내려받기 1분에 1,200번입니다. 우리는 **1초에 2번 이하**로 받습니다(12-03 사용자 "속도 조금 늘여도된다", 처음엔 1번). 스킬 하나에 두 번(버전 정보, 압축) 부르므로 약 83,000개에 **약 2일** 걸린다고 봅니다(추정). 중간에 멈춰도 이어서 받습니다. 그 뒤로는 매일 새것·바뀐 것만 받습니다.
- **GitHub**: 얕은 복제(`--depth 1`)를 한 번에 하나씩 받습니다. 조사(notes/AO) 결과로 목록을 정합니다.
- **자료집**: 하나씩 받고, 받을 때마다 장부와 개수를 확인합니다.
- 모든 수집은 `nice`로 돌리고, 서버 부하가 높으면 쉽니다.

---

## 6. 반복 작업 = 모듈 + 스킬

코드는 `37-research/skilldata/`에 두고 `python3 -m skilldata <명령>`으로 부릅니다. 사용법은 `37-research/.claude/skills/<이름>/SKILL.md`에 적습니다(영어, 작업자와 다음 세션이 읽음).

| 스킬 | 하는 일 | 주기 |
|---|---|---|
| `skilldata-status` | 장부 숫자, 수집 진행, 오류, 디스크 | 수시 |
| `skilldata-collect-clawhub` | 목록 → 새/바뀐 버전만 받기 → 장부 | 처음 전부(약 2일), 이후 매일 |
| `skilldata-collect-github` | 저장소 목록 → 복제·갱신 → 스킬 폴더 등록 | 매주 |
| `skilldata-collect-datasets` | 공개 자료집(악성 포함) → 정상은 raw, 악성은 quarantine → 장부 | 새 자료집이 나올 때 |
| `skilldata-build-views` | 중복 합치기, 등급별·용도별 목록, 출처 단위 보정/측정 분할 | 자료가 바뀔 때 |
| `poc-smoke` | 엔진을 목록 하나에 돌려 멈춤·속도·신호 수 확인 | 엔진이 바뀔 때 |

스킬마다 같은 틀을 씁니다: 언제 쓰나, 명령, 끝났는지 확인하는 법, 지켜야 할 것, 결과가 어디 남나, 고칠 때 무엇을 같이 고치나.

---

## 7. 나중에 서브넷으로 넘어가는 부분

- `skilldata`의 수집기와 장부 = 검증자의 "새 정상 스킬" 공급 장치입니다.
- `views`의 보정/측정 분할 규칙 = 검증자 채점의 정상 쪽 규칙입니다.
- `quarantine` 자료 = 우리 엔진의 탐지율 측정용입니다. 서브넷 시험지로 쓰려면 라이선스를 따로 정해야 합니다(4장 6번).

## 8. 확인하지 않은 것

- ClawHub 전체 크기는 4,895개 523 MB에서 비례로 낸 추정(약 9–10 GB)입니다.
- 자료집 일부는 행 수와 카드 설명이 다릅니다(U 노트). 받은 뒤 다시 셉니다.
- Claude Code가 `37-research/.claude/skills/`를 이 세션에서 자동으로 읽는지 확인해야 합니다. 읽지 못하면 STATE.md와 README에서 경로를 가리킵니다.
