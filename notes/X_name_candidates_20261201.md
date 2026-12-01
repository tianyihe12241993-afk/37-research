# X. 서브넷 이름 후보 (2026-12-01)

**상태: 후보 제시, 사용자 선택 대기.** 사용자 12-01 원문: "우리서브넷 이름부터 달아야돼겠다."

## 기준

1. 영어 한 단어로 짧고 발음하기 쉬울 것. 공개 저장소와 마케팅(X, Facebook)은 영어로만 한다.
2. 하는 일을 비유로 말할 것: 가려내기, 시험하기, 독립적인 측정. "공격"을 떠올리게 하는 이름은 피한다. SN61 RedTeam과 겹쳐 보이고, 이중 용도로 오해받을 수 있다.
3. 다음과 충돌하지 않을 것: 기존 서브넷 이름, 스킬 검사 제품과 논문 이름, 같은 분야(AI 보안, 암호화폐)의 회사.
4. 번호를 넣지 않는다. netuid는 등록할 때 정해지고, 임시 이름 sn37은 이미 netuid 37 Aurelius와 겹친다 [확인: `chain_identities_20261123.json`].

## 충돌 검사 방법

- 온체인 서브넷 이름: `chain_identities_20261123.json`(128개)과 `chain_snapshot_20261201.json`의 SubnetIdentitiesV3(126개)에서 후보 단어를 grep했다. 4개 후보 모두 0건 [확인].
- 웹: WebSearch(standard)로 "이름 + AI agent skills security", "이름 + crypto/blockchain" 등을 찾았다. 상표 데이터베이스, 도메인, X 계정이 비어 있는지는 확인하지 않았다(curl 금지, 계정 조회 안 함).

## 후보

| 이름 | 뜻 | 하는 일과의 연결 | 충돌 검사 결과 |
|---|---|---|---|
| **Winnow** | 키질하다. 바람에 날려 쭉정이와 알곡을 가른다 | 악성 스킬을 정상 스킬과 가려내고, 검사기 중에서도 좋은 것을 가려낸다. 영어 사용자는 바로 알아듣는다 | AI 보안·암호화폐 쪽에서는 검색되지 않음. 음식물 쓰레기를 다루는 AI 회사 Winnow가 있다고 알고 있으나, 이번 검색에서는 확인하지 않았다 [미확인] |
| **Cupel** | 회취법 시금 접시. 불에 녹여 금·은의 순도를 가리는 작은 그릇 | 독립 시험소가 순도를 재듯 검사기를 잰다 | 소프트웨어, AI, 보안 쪽에서 검색되지 않음. 대신 단어가 낯설어서 한 줄 설명이 늘 필요하다 |
| **Touchstone** | 시금석. 문질러 금의 순도를 보는 돌. "판단 기준"이라는 뜻도 있다 | 업계가 검사기를 믿을지 판단하는 기준이 된다 | 사이버보안 서비스 회사 Touchstone Security가 있다(Crunchbase, CB Insights). 영화사 Touchstone Pictures도 있다. 검색에서 우리를 찾기 어렵다 |
| **Assay** | 시금. 광석·금속의 성분을 시험한다 | 뜻은 가장 정확하다 | Assay Protocol이 Alchemy dapp 목록에 "AI 에이전트 경제의 신뢰 인프라"로 올라 있다. 바로 옆 분야라 혼동될 수 있다 |

탈락시킨 것:
- Skillproof: GitHub, npm `skillproof-mcp`, skillproof.dev가 이미 쓴다.
- vett: Product Hunt에 스킬 검사 도구로 이미 있다.
- Crucible: Dreadnode의 AI 레드팀 플랫폼 이름이다. 레드팀 이미지라 기준 2에도 어긋난다 [기억, 이번 검색 미확인].
- Proofmark: 검색하면 Proofpoint와 섞인다.
- Litmus, Sentinel, Argus, Aegis, Canary, Sentry, Verity: 이미 많이 쓰이는 이름이다.
- Provenance: SN87 Provenonce와 비슷하다. Witness: SN20과 겹친다.

## 고른 뒤 할 일 (TODO N3)

- 공개 저장소 37과 37-web의 이름을 바꿀지는 따로 묻는다. GitHub에서 저장소 이름을 바꾸면 예전 주소가 넘겨주기는 하지만, 외부에 보이는 변경이다.
- 37-research의 문서와 덱에서 "sn37"을 새 이름으로 바꾼다.
- 등록 전에 도메인, X 계정, 상표를 다시 확인한다.

## 출처

- https://www.alchemy.com/dapps/assay-protocol
- https://crunchbase.com/organization/touchstone-security
- https://www.cbinsights.com/company/touchstone-security
- https://github.com/gangj277/SkillProof
- https://socket.dev/npm/package/skillproof-mcp
- https://www.producthunt.com/products/vett-2
- https://skillshield.pages.dev/blog/mcp-security-scanner-comparison-2026
