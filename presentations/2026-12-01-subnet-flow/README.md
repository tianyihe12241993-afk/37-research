# 서브넷 전체 흐름 발표 (2026-12-01, 내부 토론용)

- 덱: https://claude.ai/artifact/1ns4L1wwNdqRHYArdbjVCH (Slides 아티팩트, 26장, 비공개. 다른 사람이 보려면 페이지의 Share 메뉴에서 공유해야 한다)
- 요청 (사용자, 12-01 원문): "아직은 아니야. 우선 발표물같은게 필요해. 피피티부터 우선 만들어보자. 전체 서브넷흐름에 대해서 말이야. 그래야 리해하기 쉽고 또 토론도 하지. 아직 다른건 진행하지 말고 연구단계야. 이런 연구내용들은 다 리써치허브에 넣으라."
- 상태: 연구 단계. P0(시험지 v0)는 시작하지 않았다.
- 고객·외부용이 아니다. 외부에 보일 때는 저장소 README의 "공개본 규칙"에 따라 영어 공개본을 따로 만든다.

## 파일

| 경로 | 내용 |
|---|---|
| `deck.json` | 슬라이드 순서, 장(section) 구분, 글꼴 |
| `deck.css` | 공통 스타일 (색 토큰, 카드, 표, 바닥글) |
| `slides/<id>.html` | 슬라이드 하나씩. 끝의 `<aside>`가 발표자 노트(근거·등급·출처 위치) |
| `fit_check.py` | 각 슬라이드가 1920×1080 안에 들어가는지 재는 로컬 점검 페이지를 만든다 |

## 흐름 (26장, 5장)

| 장 | 슬라이드 | 근거 |
|---|---|---|
| 1 왜 필요한가 | cover, answer, terms, problem, gap, mission | bundle/00–02 |
| 2 한 회차가 도는 방식 | flow, miner, strata, families, pair, score, toy | bundle/04 §1–5, 공개 채점기 37 v0.1.0 |
| 3 오래 가는 법 | guard, supply, loop, expand, market | bundle/04 §7, 09, 10 |
| 4 왜 비텐서·보상 | bittensor, emission | bundle/05 |
| 5 순서·위험·결정 | phases, gates, risks, status, decide, end | bundle/07 §1·§4, 08, DESIGN_KO §7 |

모든 수치는 bundle과 같은 근거 등급([확인] [2차] [추론])을 따른다.

## 맞춤 점검 (12-01)

`fit_check.py`로 만든 점검 페이지를 헤드리스 Firefox로 렌더링해 26장 모두 B0 R0(안전 영역 안)을 확인했다. gates는 처음 43px 넘쳐서 카드 설명을 한 줄로 줄였다. 한계: Slides 타입 자체 페이지의 기본 여백·표 스타일과 다를 수 있다. 실제 화면에서 넘치면 그 슬라이드를 알려 주면 고친다.

## 고칠 때

원본은 이 폴더다. 아티팩트 쪽 경로는 `project/deck.json`, `project/deck.css`, `project/slides/<id>.html`이다. 다시 올릴 때는 이 폴더 내용을 작업용 폴더의 `project/` 아래로 복사하고, 같은 URL에 `root` = 그 작업용 폴더로 바뀐 파일만 publish한다. 고친 뒤에는 이 폴더에도 되돌려 복사하고 커밋한다.
