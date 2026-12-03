# 37-research — 스킬 보안 검사기 서브넷 연구 (비공개)

이 저장소는 **비공개**입니다. 한국어로 씁니다.
공개 저장소(`37` 서브넷 코드, `37-web` 대시보드)에는 여기서 정리된 내용 중 공개해도 되는 것만 **영어로** 옮깁니다.

## 연구 묶음 (`bundle/`) — 팀·고객 설명과 대시보드 첨부용

| 문서 | 무엇을 답하나 |
|---|---|
| `bundle/00-summary.md` | 한 장 요약: 무엇, 왜, 왜 지금, 왜 비텐서 |
| `bundle/01-mission.md` | 사명: 누구의 어떤 문제를 풀고, 성공하면 세상이 어떻게 달라지나 |
| `bundle/02-problem.md` | 실제 문제와 존재 이유: 사고, 기존 방어의 빈틈, 증거 |
| `bundle/03-feasibility.md` | 가능성 연구: 기술, 데이터 공급, 라벨, 비용, 법·안전, 경쟁, 경제성, 진행/중단 기준 |
| `bundle/04-tasks.md` | 과제 연구: 마이너가 실제로 받는 문항의 실례, 입출력, 채점 예시 |
| `bundle/05-why-bittensor.md` | 왜 비텐서인가 (그리고 비텐서가 아니어도 되는 부분) |
| `bundle/06-value.md` | 장점 설명: 레지스트리, 기업, 개발자, 마이너, 검증자, 스테이커별 + 예상 반론과 답 |
| `bundle/07-dev-flow.md` | 서브넷 개발 흐름: 단계, 관문, 테스트넷→메인넷, 무엇을 먼저 만드나 |
| `bundle/08-risks.md` | 위험과 미해결 문제 |
| `bundle/09-task-supply.md` | 오래 가려면: 쓸모 있고 많은 과제를 어디서 계속 얻나 |
| `bundle/10-marketing.md` | 마케팅: X와 페이스북 운영 계획 |
| `bundle/sources.md` | 출처 목록 |

## 나머지 폴더

| 경로 | 내용 |
|---|---|
| `exports/winnow-research-all-in-one.md` | **전체 묶음 한 파일**: 결론 요약 + 정정 사항 + 모든 연구 문서 + 통합 출처. 다시 만들기: `python3 tools/build_all_in_one.py . exports/front_KO.md exports/winnow-research-all-in-one.md` |
| `STATE.md` | 작업 재개용 상태 (맨 위 블록부터) |
| `design/` | 설계 v0 (`DESIGN_KO.md`), 검사기 상세 |
| `reports/`, `research_notes/` | deep-research 보고서와 조사원 원본 노트 |
| `notes/` | 작업 노트 (실측 K, 설계 참고 L, Codex 공동조사·검토 M·O, 정정 기록 N, 벤치마크 첫 생각 T 등) |
| `presentations/` | 발표 덱 원본. `2026-12-01-subnet-flow/` = 서브넷 전체 흐름 26장 (내부 토론용, Slides 아티팩트 링크는 그 폴더 README) |
| `data/benign/`, `data/clawhub/` | 링크: `/home/dev/work/37/store/raw/github`, `/home/dev/work/37/store/raw/clawhub` (git 제외). 22개 저장소 목록·라이선스는 `data/manifests/benign_22repos_MANIFEST.csv` |
| `/home/dev/work/37/store/` | **스킬 자료 저장소** (git 밖): 레지스트리 `registry/skills.db`, 원본 `raw/`, 악성 자료 `quarantine/`, 용도별 목록 `views/`, 로그 `logs/`. 설계 `design/DATA_WORKSPACE_V1_KO.md`, 안내 `store/README.md` |
| `skilldata/` | 자료 저장소 도구 (표준 라이브러리만): 레지스트리, GitHub·ClawHub·공개 데이터셋 수집, 목록 만들기. `python3 -m skilldata status`, 데이터셋 목록 `skilldata/catalog/datasets.json`, 테스트 `python3 -m unittest discover -s skilldata/tests -t .` |
| `.claude/skills/` | 반복 작업 절차 (영어): `skilldata-status`, `skilldata-collect-clawhub`, `skilldata-collect-github`, `skilldata-collect-datasets`, `skilldata-build-views`, `poc-smoke` |
| `tools/` | 수집·스캔 스크립트, `out/`에 결과 요약 |
| `ref/` | subtensor 소스 (git 제외) |
| `archive/early-ideas/` | 스킬 검사기로 정하기 전의 아이디어 문서 |

## 공개본 규칙 (고객·대시보드용)
`bundle/`은 내부 원본입니다. 팀·고객·대시보드에 보여 줄 때는 아래 규칙으로 **영어 공개본**을 따로 만들고, 원본을 그대로 내보내지 않습니다.
1. 허용 목록만 옮깁니다: 방법론, 공개 코드(`37`, `37-web`) 링크, 외부 공개 출처, 우리 실측 수치(정의·분모·조건과 함께).
2. 지웁니다: 내부 노트·보고서·로컬 경로 링크, 저장소 이름과 비밀 보관 위치, 등록 견적·사용자 결정 같은 내부 의사결정, 가격·스테이킹·보상 운영 설명, IOC가 든 노트로 가는 링크.
3. 수치마다 조건을 붙입니다: 예) 38.4%는 "정상으로 추정한 1,471개, 무료 검사기 5개의 정적 모드·기본 기준, 합집합". FPR 1%는 보정 목표이고 관측 FPR은 따로 적습니다.
4. 독립성은 "어느 검사기 업체에도 속하지 않는다"까지만 씁니다. 운영 주체와 이해상충 공개 절차를 함께 적습니다.
5. 공개 전에 사람이 한 번 읽고, Codex 검토 노트(`notes/S_codex_bundle_review_20261201.md`)의 고객용 지적이 반영됐는지 확인합니다.

## 규칙
- 검증자 비밀(변종 생성기, 시드, 심은 표본, 숨긴 정상 스킬 목록)은 이 저장소에만 둡니다. 공개 저장소로 옮기지 않습니다.
- 악성 예시는 모두 무해화합니다 (가짜 도메인 `.invalid`, 표식 파일만 건드림). 실제 악성 공개 데이터셋은 내려받아도 됩니다 (사용자 12-03). 단 `store/quarantine/`에만, 텍스트만, 읽기 전용(폴더 0555, 파일 0444)으로 두고 절대 실행·import·source하지 않습니다. 악성 내용은 노트·git·공개 자료에 인용하지 않고 레지스트리 id로만 가리키며, URL은 무해화(`hxxp`, `[.]`)합니다.
- 수치마다 [확인] 원문 확인 / [2차] 2차 보도 / [추론] 우리 계산·추론을 붙입니다.
