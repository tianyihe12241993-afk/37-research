# Winnow 전체 시스템 설계 v1 (2026-12-03)

**상태**: 설계 초안입니다. 코드도 없고, 서버에 아무것도 설치하지 않았습니다. 정할 것은 13장과 `TODO.md` 섹션 SYS에 있습니다.

**사용자 원문 (2026-12-03, 두 번)**
- "내 생각에는 스킬 폴더를 넣는거보다 다른 방법이 있어야해 실ㄹ례로 우리가 엄떠한 머신에서 서비스를 돌리고 에이피아이키를 통해서 외부로 나가고 외부에서 ㄷ도 도 접속할수  그럼 사용자는 자기의 로컬에서 그키를 받아가지고 돌리면 자기가 검사하려는걸 검사할수. 어떻나?"
- "207.244.236.5 이서버에서 돌리도록하자 우리목록에 정확히 정의하고 시 그리고 전체 서비스 구조를 어떻게 하겠는지.. 자료구조 , 등등 내 말은 전체 시스텀 디자인보구 그래"

**제가 읽은 뜻**
- 사용자가 사이트에 폴더를 올리는 방식 대신, 우리 서버의 검사 서비스를 API 키로 엽니다.
- 사용자는 자기 컴퓨터에서 우리 프로그램(CLI)에 키를 넣고 돌려, 검사하고 싶은 것을 검사합니다.
- 서버는 207.244.236.5로 정했습니다. 서버 정의는 `ops/HOSTS.md`에 있습니다.

**함께 보는 파일**
- `design/POC_DESIGN_V1_KO.md`: 검사 엔진 안쪽(5층). 이 문서는 엔진 바깥 전체를 다룹니다.
- `design/poc/API_CONTRACT.md` v0.2: API 약속(영어). 키 인증, 사용량, CLI 약속이 들어갔습니다.
- `design/poc/report.schema.json`: 보고서 형식. **바뀌지 않았습니다**(0.1 그대로).
- `ops/HOSTS.md`: 서버 목록과 정의.

---

## 0. 한 장 요약

```
 사용자 컴퓨터 / 고객 CI                         207.244.236.5 (sbx8-3, SN24와 함께 씀)
┌──────────────────────────┐   HTTPS + API 키   ┌──────────────────────────────────────────┐
│ winnow CLI (공개, 1파일)  │ ─────────────────▶ │ Caddy :443  (TLS 자동, 본문 4 MB 한도)    │
│  · 폴더 / 설치된 스킬 /   │                    │   │ 127.0.0.1:8787                        │
│    zip / GitHub 주소      │                    │   ▼                                       │
│  · 비밀 파일 빼기, 가리기 │                    │ winnow-api (파이썬, 비공개)               │
│  · --dry-run (보낼 것 보기)│                    │  키 확인 → 속도·하루 한도 → 입력 검사     │
│  · 결과 보기, CI 종료코드 │ ◀───────────────── │   │                                       │
└──────────────────────────┘   보고서 JSON      │   ▼  검사마다 새 자식 프로세스 (최대 2개)  │
                                                │ winnow_scanner 엔진 (5층, 실행 안 함)     │
 웹사이트 (GitHub Pages, Codex)                 │  · 네트워크 차단, 메모리·CPU·시간 한도     │
  · 예시 보고서, CLI 안내, 키 신청(메일)         │   │                                       │
  · API를 부르지 않음 (브라우저는 키를 못 숨김)  │   ▼                                       │
                                                │ SQLite: 계정, 키(해시), 사용량, 검사 기록 │
 관리 (우리 개발 기계에서 ssh)                  │        (내용·파일 이름은 저장 안 함)       │
  · winnow-admin: 키 발급·폐기, 사용량           └──────────────────────────────────────────┘
  · 5분마다 상태 확인, 바뀔 때만 알림
```

- **사용자가 할 일**: 키를 받는다 → `winnow scan ./my-skill` 또는 `winnow scan --installed` → 결과를 본다.
- **서버가 하는 일**: 키 확인, 한도 확인, 정적 검사, 보고서 반환. 받은 내용은 저장하지 않습니다.
- **엔진은 서버에만** 있습니다. 공개하는 것은 파일을 모아 보내는 CLI뿐입니다. 그래서 P1(코드 공개)은 "엔진 비공개, CLI 공개"로 정리됩니다.
- **이 서버는 SN24 채굴기(c4#3, 샌드박스 8개)와 함께 씁니다.** 우리 서비스는 CPU 1.5개, 메모리 2 GiB 안에 묶어 SN24를 방해하지 않게 합니다(2장).
- **공개 순서**: 개발 기계에서 완성 → 서버에 설치하되 127.0.0.1에만 열고 SSH 터널로 시험 → 도메인과 사용자 허락 뒤 공개(12장).

---

## 1. 원칙

1. **읽기만 합니다.** 스킬 안의 코드를 실행하거나, import하거나, 설치하거나, 링크를 열지 않습니다(POC_DESIGN §9).
2. **받은 내용은 저장하지 않습니다.** 메모리에서 검사하고 버립니다. 남기는 것은 숫자(파일 수, 크기, 시간, 점수)와 키 번호뿐입니다.
3. **서버는 밖으로 나가지 않습니다.** 주소를 받아 대신 내려받는 일은 CLI가 사용자 컴퓨터에서 합니다. 서버가 하면 그 자체가 공격 통로(SSRF)가 됩니다.
4. **실패하면 "안전"이라고 하지 않습니다.** 서버가 꺼졌거나 시간이 넘으면 CLI는 "검사 못 함"을 크게 보이고 0이 아닌 종료코드를 냅니다.
5. **같은 입력, 같은 엔진이면 같은 결과입니다.** 엔진은 입출력이 없는 순수 함수입니다. 시험하기 쉽고, 나중에 서브넷 판정 형식으로도 그대로 씁니다.
6. **함께 쓰는 서버를 존중합니다.** SN24의 docker, containerd, 방화벽(nftables), 네트워크 설정, 서비스는 건드리지 않습니다. 재부팅하지 않습니다.

---

## 2. 서버: 207.244.236.5 (자세한 정의는 `ops/HOSTS.md`)

**확인한 사실** (2026-12-03 08:59Z, ssh 읽기 전용 확인)

| 항목 | 값 |
|---|---|
| 이름 | ssh 별칭 `sbx8-3`, root@207.244.236.5 (Contabo vmi3812039) |
| 사양 | vCPU 12개(EPYC), 메모리 48,174 MiB, 스왑 없음, 디스크 581 GB(5.1 GB 사용) |
| 운영체제 | Ubuntu 24.04.5, 커널 6.8.0-147, 시간대 Europe/Berlin |
| 이미 도는 것 | SN24 c4#3 채굴기 (UID 1005, 샌드박스 8개, 07:33Z부터). 열린 포트 22, 8091(miner), 8094(agent) |
| 비어 있는 포트 | 80, 443 |
| 방화벽 | ufw 꺼짐, nftables input 정책 accept. SN24용 mcsbx 표가 있음(건드리지 않음) |
| 소프트웨어 | Python 3.12.3, git 있음. Caddy 없음(apt 후보 2.6.2). sqlite3 명령 없음(파이썬 모듈은 있음) |
| 네트워크 | IPv4만 씀. SN24 때문에 IPv6 기본 경로를 지웠음 → DNS는 A 레코드만 |

**SN24와 나누는 방법**
- SN24 샌드박스 8개가 다 빌려지면 CPU 약 9개, 메모리 약 34.8 GiB를 씁니다(SN24 설치 기록). 남는 것은 CPU 약 3개, 메모리 약 13 GiB입니다.
- 우리 몫(systemd로 강제)
  - winnow-api 전체: CPU 150%(1.5개), 메모리 2 GiB, 우선순위 낮춤(Nice 10).
  - Caddy: 메모리 256 MiB.
- 우리가 쓰는 포트: 443(HTTPS), 80(인증서 발급과 HTTPS로 넘기기), 127.0.0.1:8787(내부).
- 하지 않는 것: docker 사용, nftables·netplan 변경, apt upgrade, 재부팅, SN24 유닛 재시작.
  - 이 서버에는 재부팅 대기 표시(reboot-required)가 있지만, 재부팅은 SN24 샌드박스를 모두 끊으므로 하지 않습니다.

**위험 (숨기지 않고 적습니다)**
- SN24 검증자는 "CPU / RAM 느림"을 판정하는데 방법이 비공개입니다. 우리 부하가 판정에 영향을 줄 수 있는지 모릅니다. 그래서 한도를 낮게 두고, 설치 전후로 SN24 상태판을 비교합니다.
- 이 서버에서는 남의 코드도 돕니다: SN24 운영자의 agent(root)와, 샌드박스를 빌린 사람들의 코드(gVisor로 격리)입니다. 우리 DB에는 내용이 없고 키도 해시뿐이라 PoC에는 받아들일 만합니다. **돈 내는 고객이 생기면 전용 서버로 옮기기를 권합니다(H5).**

---

## 3. 구성 요소

| # | 이름 | 어디서 | 공개 | 하는 일 |
|---|---|---|---|---|
| C1 | `winnow` CLI | 사용자 컴퓨터, 고객 CI | 공개 (H3) | 파일 모으기, 비밀 빼기·가리기, 보내기, 결과 보기, 종료코드 |
| C2 | Caddy | 서버 :80/:443 | - | TLS 인증서 자동 발급·갱신, 본문 크기 한도, 127.0.0.1:8787로 넘김 |
| C3 | `winnow-api` | 서버 127.0.0.1:8787 | 비공개 | 키 확인, 한도, 입력 검사, 엔진 호출, 기록 |
| C4 | `winnow_scanner` 엔진 | C3의 자식 프로세스 | 비공개 | 5층 정적 검사 → 보고서 (POC_DESIGN §4) |
| C5 | SQLite DB | 서버 `/var/lib/winnow/winnow.db` | 비공개 | 계정, 키 해시, 사용량, 검사 기록, 의견 |
| C6 | `winnow-admin` | 서버 (ssh로 실행) | 비공개 | 계정·키 발급/폐기, 사용량, 의견 보기, 백업 |
| C7 | 웹사이트 | GitHub Pages (37-web) | 공개 | 소개, 예시 보고서, CLI 안내, 키 신청(메일), 보안 정책 |
| C8 | 상태 확인 | 우리 개발 기계 | 비공개 | 5분마다 health와 인증서 만료 확인, 바뀔 때만 알림 |

**관리용 HTTP 주소는 만들지 않습니다.** 키 발급은 ssh로 서버에 들어가 `winnow-admin`으로만 합니다. 밖으로 열린 관리 화면이 없으니 뚫릴 곳도 하나 줄어듭니다.

---

## 4. 요청 한 번의 흐름

```
CLI                         Caddy                 winnow-api                        엔진 자식 프로세스
 │ 1 파일 모으기·비밀 빼기
 │ 2 POST /v1/scan ───────▶ TLS, 본문 ≤4 MB ───▶ 3 키 확인 (없음·틀림 → 401)
 │   Authorization: Bearer                         4 분당 속도, 동시 2개 (→ 429)
 │                                                 5 JSON 읽기, 입력 검사 (→ 400/413)
 │                                                 6 하루 한도 (→ 429 quota_exceeded)
 │                                                 7 대기열 ≤16 (→ 503 busy) ──────▶ 8 새 프로세스에서 검사
 │                                                                                    · 메모리 1 GiB, CPU 10초
 │                                                                                    · 15초 넘으면 강제 종료 (→ 504)
 │                                                 9 결과가 스키마에 맞는지 확인 ◀── 보고서 JSON
 │                                                10 숫자만 기록 (scan_log, usage_daily)
 │ ◀──────────────────────────────────────────── 11 200 + 보고서 + 한도 헤더
 │ 12 화면 출력 / --json / --sarif, 종료코드
```

- 3번이 맨 앞입니다. 키가 없으면 본문을 읽지도 않습니다.
- 8번은 **검사마다 새 프로세스**입니다. forkserver에 엔진을 미리 올려 두고 fork하므로 시작이 빠릅니다(수 ms 예상, 확인 필요). 고객 사이에 상태가 섞이지 않고, 멈춘 검사는 그 프로세스만 죽이면 됩니다.
- 9번: 엔진이 이상한 결과를 내면 반쪽 보고서를 보내지 않고 500을 냅니다.
- 실패 응답은 모두 같은 모양입니다: `{"error":{"code","message"}}`. 메시지에 입력 내용을 되풀이하지 않습니다.

---

## 5. 자료구조

### 5.1 API 키

```
wnw_live_k7m2q9x4ab_3fz8w2c0n6p1t5v9r4d7h2j8m3q6s0x1
└┬┘ └┬─┘ └───┬────┘ └───────────────┬───────────────┘
 │   │       │                       └ 비밀 32자 (base32, 160비트, 무작위)
 │   │       └ key_id 10자 (공개해도 되는 번호, DB 기본키)
 │   └ live (나중에 test 키를 따로 둘 수 있게)
 └ 접두어: 깃허브 비밀 검색이나 우리 CLI가 키를 알아보게
```

- **서버에는 비밀을 저장하지 않습니다.** `secret_hmac = HMAC-SHA256(pepper, 비밀)`만 저장합니다.
  - pepper는 서버의 별도 파일(`/etc/winnow/credentials/pepper`, root 600)에 두고 systemd `LoadCredential`로만 넘깁니다. DB만 새어도 키를 만들 수 없습니다.
  - 비밀이 160비트 무작위라 느린 해시(bcrypt 등)는 필요 없습니다.
- 확인: key_id로 찾고 → `hmac.compare_digest`로 비교 → 상태(active), 만료 확인.
- **키는 만들 때 한 번만 보여 줍니다.** 잃어버리면 폐기하고 새로 만듭니다.
- 키가 없거나, 모양이 틀리거나, 없는 키면 모두 같은 401입니다(어느 것이 틀렸는지 알려 주지 않음). 폐기·만료된 키는 403으로 알려 줍니다(정당한 사용자가 이유를 알게).

### 5.2 검사 요청 (CLI → 서버)

```json
{
  "client": { "name": "winnow-cli", "version": "0.1.0", "os": "linux" },
  "source": { "kind": "folder" },
  "client_withheld": 2,
  "files": [
    { "path": "SKILL.md", "content": "---\nname: weather-lookup\n...", "redactions": 0 },
    { "path": "scripts/fetch.py", "content": "import os\n...", "redactions": 1 },
    { "path": "bin/helper", "binary": true, "size": 81234, "sha256": "9f2c...e1" }
  ]
}
```

- `source.kind`: `folder` / `installed` / `zip` / `git` / `hub` / `ci` / `other`. 어떤 방식을 많이 쓰는지 세는 데만 씁니다. 저장소 이름이나 경로는 보내지 않습니다.
- `client_withheld`: CLI가 비밀 파일이라 빼고 보낸 파일 수. 서버는 보고서 `limits`에 "N개 파일은 사용자 쪽에서 보내지 않았습니다"를 넣습니다. **보고서 형식은 바뀌지 않습니다.**
- `redactions`: 그 파일에서 가린 비밀 값 수.
- 바이너리는 내용 없이 크기와 sha256만 보냅니다. 엔진은 원래도 바이너리를 읽지 않습니다.
- 한도: 파일 200개, 글 합계 2 MB, 경로 300자, 한 줄 10,000자(넘으면 잘라서 읽고 `limits`에 적음).
- 경로 규칙: 슬래시(`/`)로 나눈 상대 경로, NFC 정규화, `..`·맨 앞 `/`·NUL·제어문자 없음, 중복 없음.
- zip은 CLI가 사용자 컴퓨터에서 메모리로 열어 위 목록으로 바꿔 보냅니다. **서버는 JSON만 받습니다**(v0.1의 multipart zip 업로드는 뺐습니다. 서버의 공격면이 줄어듭니다).

### 5.3 묶음 지문 `bundle_sha256`

```
sha256( 경로 순으로 정렬된 각 파일마다:  path + "\0" + (content의 UTF-8 | "bin:" + sha256) + "\0" )
```

- CLI와 서버가 같은 방법으로 계산합니다. CLI는 결과 옆에 지문을 보여 줍니다.
- 쓰임: 같은 스킬을 다시 검사했는지, 엔진이 바뀐 뒤 판정이 달라졌는지 비교.
- 내용이 아니라 지문이지만, 같은 스킬을 알아보는 데는 쓰일 수 있습니다. 그래서 **서버에 저장할지는 사용자가 정합니다(H4).** 정하기 전에는 저장하지 않습니다.

### 5.4 응답

- 성공: `200` + 보고서 한 개 (`report.schema.json` 0.1, 바뀌지 않음). `scan_id`는 `scn_` + ULID(시간순 정렬되는 26자).
- 헤더
  - `X-Winnow-Request-Id`: 요청 번호 (문의할 때 씀).
  - `X-Winnow-Quota-Limit`, `X-Winnow-Quota-Remaining`, `X-Winnow-Quota-Reset`(다음 UTC 자정, 유닉스 초).
  - 429, 503에는 `Retry-After`.

### 5.5 오류 표 (v0.1에서 바뀐 것 굵게)

| HTTP | code | 언제 | CLI 동작 |
|---|---|---|---|
| 400 | `bad_request` | JSON 깨짐, 파일 0개, 나쁜 경로 | 고칠 점 출력, 종료 2 |
| **401** | **`unauthorized`** | 키 없음·모양 틀림·없는 키 | "키를 확인하세요", 종료 3 |
| **403** | **`key_revoked`** / **`key_expired`** | 폐기·만료된 키 | 종료 3 |
| 413 | `too_large` | 크기·개수 한도 넘음 | 무엇이 넘었는지, 종료 3 |
| 415 | `unsupported_media_type` | JSON이 아님 | 종료 3 |
| 429 | `rate_limited` | 분당 속도·동시 수 넘음 | `Retry-After`만큼 기다려 한 번 재시도 |
| **429** | **`quota_exceeded`** | 하루 한도 다 씀 | 재시도 안 함, 종료 3 |
| 500 | `internal` | 엔진 오류 | 종료 3 |
| **503** | **`busy`** | 대기열 가득 | 기다려 한 번 재시도 |
| **504** | **`scan_timeout`** | 검사가 15초 넘음 | 종료 3 ("검사 못 함") |

- `invalid_archive`(422)는 서버가 zip을 받지 않으므로 없어졌습니다. zip 오류는 CLI가 사용자 컴퓨터에서 바로 알려 줍니다.

### 5.6 DB (SQLite, WAL 모드)

```sql
CREATE TABLE schema_meta (version INTEGER NOT NULL);

CREATE TABLE accounts (
  account_id  TEXT PRIMARY KEY,               -- 'acc_' + 8자
  name        TEXT NOT NULL,                  -- 예: 시범 고객 회사 이름
  contact     TEXT,                           -- 연락처. 비공개, 로그에 절대 안 씀
  kind        TEXT NOT NULL DEFAULT 'pilot' CHECK (kind IN ('internal','pilot','customer')),
  status      TEXT NOT NULL DEFAULT 'active' CHECK (status IN ('active','suspended')),
  created_at  TEXT NOT NULL,                  -- RFC 3339 UTC
  notes       TEXT
);

CREATE TABLE api_keys (
  key_id       TEXT PRIMARY KEY,              -- 키의 공개 부분 10자
  account_id   TEXT NOT NULL REFERENCES accounts(account_id),
  secret_hmac  TEXT NOT NULL,                 -- HMAC-SHA256(pepper, 비밀), hex
  label        TEXT,                          -- 예: 'ci', 'laptop'
  status       TEXT NOT NULL DEFAULT 'active' CHECK (status IN ('active','revoked')),
  rate_per_min INTEGER NOT NULL DEFAULT 30,
  daily_quota  INTEGER NOT NULL DEFAULT 500,
  max_parallel INTEGER NOT NULL DEFAULT 2,
  created_at   TEXT NOT NULL,
  expires_at   TEXT,                          -- NULL이면 만료 없음 (시범 키는 90일 권장)
  revoked_at   TEXT,
  last_used_at TEXT
);

CREATE TABLE usage_daily (                    -- 하루 한도와 시범 증거
  key_id   TEXT NOT NULL REFERENCES api_keys(key_id),
  day      TEXT NOT NULL,                     -- UTC 'YYYY-MM-DD'
  scans    INTEGER NOT NULL DEFAULT 0,        -- 200으로 끝난 검사만
  errors   INTEGER NOT NULL DEFAULT 0,
  bytes_in INTEGER NOT NULL DEFAULT 0,
  n_high   INTEGER NOT NULL DEFAULT 0,
  n_medium INTEGER NOT NULL DEFAULT 0,
  n_low    INTEGER NOT NULL DEFAULT 0,
  PRIMARY KEY (key_id, day)
);

CREATE TABLE scan_log (                       -- 검사 한 번에 한 줄. 내용·경로·스킬 이름 없음
  scan_id        TEXT PRIMARY KEY,            -- 'scn_' + ULID
  key_id         TEXT NOT NULL,
  created_at     TEXT NOT NULL,
  client_name    TEXT,
  client_version TEXT,
  source_kind    TEXT,
  file_count     INTEGER NOT NULL,
  bytes_in       INTEGER NOT NULL,
  withheld       INTEGER NOT NULL DEFAULT 0,
  bundle_sha256  TEXT,                        -- H4 허락 전에는 늘 NULL
  status         TEXT NOT NULL,               -- 'ok' 또는 오류 code
  level          TEXT,
  risk           REAL,
  family         TEXT,
  n_findings     INTEGER,
  engine_version TEXT NOT NULL,
  rules_sha      TEXT NOT NULL,               -- 규칙 묶음 지문: 어떤 규칙으로 판정했는지
  engine_ms      INTEGER,
  total_ms       INTEGER
);
CREATE INDEX scan_log_key_time ON scan_log(key_id, created_at);

CREATE TABLE feedback (                       -- 고객의 "틀렸다/맞다" 의견 = 측정 자료
  feedback_id TEXT PRIMARY KEY,
  scan_id     TEXT NOT NULL REFERENCES scan_log(scan_id),
  key_id      TEXT NOT NULL,                  -- 자기 검사에만 의견을 달 수 있음
  verdict     TEXT NOT NULL CHECK (verdict IN ('false_positive','false_negative','correct','unsure')),
  note        TEXT,                           -- 1,000자 이하, 비공개
  created_at  TEXT NOT NULL
);

CREATE TABLE audit_log (                      -- 키 발급·폐기, 한도 변경 기록
  id     INTEGER PRIMARY KEY AUTOINCREMENT,
  at     TEXT NOT NULL,
  actor  TEXT NOT NULL,                       -- 'admin' 또는 'system'
  action TEXT NOT NULL,                       -- 'account.add', 'key.create', 'key.revoke', ...
  target TEXT,
  detail TEXT
);
```

- 크기: scan_log 한 줄은 약 200바이트입니다. 100만 번 검사해도 약 200 MB입니다.
- 분당 속도와 동시 수는 메모리에서 셉니다(프로세스 하나라 충분). 하루 한도는 DB에서 셉니다(재시작해도 유지).
- 401이 계속 나는 IP는 메모리에서만 세어 10분에 20번 넘으면 429를 냅니다. IP는 DB에 쓰지 않습니다.

### 5.7 엔진 안의 자료구조 (POC_DESIGN §4의 5층과 같은 이름)

```python
@dataclass(frozen=True)
class Span:            file: str; line_start: int; line_end: int

@dataclass
class SourceFile:      # L0 받아들이기, L1 구조 읽기
    path: str
    kind: str          # skill_md / markdown / python / shell / js / yaml / json / text / binary
    lines: list[str]   # 바이너리면 빈 목록
    sha256: str
    decoded: list["DecodedBlob"]   # 안에서 찾은 base64/hex를 2단계까지 푼 것 (원래 위치 기억)
    flags: set[str]    # invisible-chars, very-long-line, padding, ...

@dataclass
class Bundle:
    skill_name: str | None; skill_description: str | None   # frontmatter에서
    files: dict[str, SourceFile]
    skipped: list["Skipped"]; withheld: int; redactions: int

@dataclass
class Action:          # L2 "무엇을": 읽기·보내기·내려받아 실행·시작 파일 쓰기·지갑 주소 ...
    kind: str; target: str | None; span: Span; via: str   # via: python-ast / shell / js / prose

@dataclass
class Context:         # L2 "어떻게": 같은 행동이라도 이것이 악성과 정상을 가름
    consent: str       # asks / silent / unknown
    purpose_fit: str   # on / off / unknown  (스킬 설명과 맞는가)
    source: str        # official / unofficial / unknown
    concealment: bool; encoded: bool; hidden_location: bool; addressed_to_scanner: bool

@dataclass
class Signal:          action: Action; context: Context; rule: str; weight: float

@dataclass
class Chain:           # L3 공격 이야기: 예) 비밀 읽기 → 같은 흐름에서 → 엉뚱한 곳으로 보내기
    family: str; signals: list[Signal]; score: float; spans: list[Span]

# L4: chains → risk(0–1), family, level (thresholds로)   L5: → 보고서 dict (schema 0.1)
def scan(files: list[FileIn], *, created_at: str, scan_id: str) -> dict: ...
```

- 엔진의 바깥 함수는 `scan()` 하나입니다. 파일·네트워크·시계를 쓰지 않습니다. 시간과 번호도 밖에서 받습니다.
- **규칙 묶음**은 `winnow_scanner/rules/*.yaml`(비공개)입니다. 한 규칙의 모양:

```yaml
- id: WNW-EXF-001
  family: credential-exfiltration
  needs: [read-secret, net-send]        # 이 두 행동이
  same_flow: true                       # 같은 함수나 같은 파이프라인 안에 있고
  unless: [purpose_fit:on+declared-target]  # 설명에 밝힌 정당한 곳으로 보내는 경우는 빼고
  weight: 0.70
  title: "Secrets read and sent to an outside server"
  explain: "The {secret} is read and posted to {host}, which the skill's description does not mention."
```

- `rules_sha`(규칙 묶음 지문)가 scan_log에 남으므로, 어떤 판정이 어떤 규칙에서 나왔는지 뒤에 되짚을 수 있습니다.

### 5.8 CLI 쪽 자료

| 것 | 위치 | 내용 |
|---|---|---|
| 키 | 환경변수 `WINNOW_API_KEY` (CI 권장) 또는 `~/.config/winnow/key` (권한 600) | 키 한 줄 |
| 설정 | `~/.config/winnow/config.toml` | `api_base`, `fail_on`, 기본 출력 형식 |
| 결과 | 표준 출력 또는 `--json FILE`, `--sarif FILE` | 보고서. SARIF는 깃허브 코드 스캐닝에 바로 올릴 수 있는 형식 |

---

## 6. CLI 설계 (공개, 영어)

**모양**: 파이썬 표준 라이브러리만 쓰는 **파일 하나**(`winnow.py`). 설치는 `pipx install winnow-cli`(나중에) 또는 파일을 그대로 받아 실행. 의존성이 없어야 보안팀이 몇 분 안에 읽고 믿을 수 있습니다.

**명령**

```
winnow login                      # 키를 ~/.config/winnow/key에 저장 (입력은 화면에 안 보임)
winnow whoami                     # 계정, 키 이름, 오늘 남은 한도  (GET /v1/me)
winnow scan PATH                  # 폴더 아래의 모든 SKILL.md를 찾아 스킬마다 검사
winnow scan FILE.zip              # zip을 메모리에서 열어 검사
winnow scan --installed           # 이 컴퓨터의 에이전트에 설치된 스킬 전부
winnow scan --git URL [--ref R]   # 깃허브는 zip으로 받아 메모리에서, 다른 곳은 안전 옵션으로 clone
winnow scan ... --dry-run         # 보낼 파일·뺀 파일·가린 값 수만 보여 주고 보내지 않음
winnow scan ... --json out.json --sarif out.sarif --fail-on high|medium|never
winnow feedback SCAN_ID fp|fn|ok "이유"   # 틀렸다/맞다 의견 (POST /v1/feedback)
```

**스킬 찾기**: 어떤 폴더든 그 아래 `SKILL.md`가 있는 폴더 하나 = 스킬 하나입니다. `--installed`는 아래 위치를 봅니다(표로 두어 쉽게 고침).

| 에이전트 | 위치 | 확인 |
|---|---|---|
| Claude Code | `~/.claude/skills/*/`, 프로젝트 `.claude/skills/*/`, 플러그인 `~/.claude/plugins/**/skills/*/` | 앞 둘은 확인됨, 플러그인 경로는 M3a에서 확인 |
| OpenAI Codex | `~/.codex/skills/` 등 | 확인 필요 |
| OpenClaw (ClawHub) | 작업공간 `skills/` 등 | 확인 필요 |

**보내지 않는 것 (기본값)**
- 파일 이름: `.env`, `.env.*`(단 `.env.example`·`.env.sample`·`.env.template`은 가려서 보냄), `*.pem`, `*.key`, `*.p12`, `*.pfx`, `id_rsa*`, `id_ed25519*`, `.npmrc`, `.pypirc`, `.netrc`, `.git-credentials`, `credentials*.json`, `*.kdbx`.
- 폴더: `.git/`, `.ssh/`, `.aws/`, `.gnupg/`, `node_modules/`, `.venv/`, `venv/`, `__pycache__/`.
- 뺀 파일은 화면에 이름을 보여 주고, 서버에는 개수만 보냅니다.

**가리는 것**: 클라우드 키(AKIA…), 깃허브 토큰(ghp_…), `sk-…` 형태의 API 키, 슬랙 토큰, 개인 키 블록, `password=`/`token=` 같은 대입문의 긴 무작위 값.
- 값만 `[REDACTED:kind]`로 바꾸고 줄 번호와 나머지 글은 그대로 둡니다.
- **주소의 호스트는 남깁니다.** 예: `https://discord.com/api/webhooks/[REDACTED:webhook]`. 어디로 보내는지가 악성 판정의 핵심 증거이기 때문입니다.

**출력 안전**: 보고서의 발췌는 악성 스킬의 글입니다. 터미널 제어문자(ANSI escape)로 화면을 속이거나 명령을 심을 수 있으므로, CLI는 제어문자와 보이지 않는 글자를 `‮` 같은 표기로 바꿔 보여 줍니다.

**네트워크 안전**: CLI는 `api_base` 말고 다른 곳에 키를 보내지 않습니다. 리다이렉트를 따라가지 않습니다(키가 다른 곳으로 새지 않게). 기본 `api_base`는 `https://`만 허용합니다(시험용 `http://127.0.0.1`은 예외).

**종료코드** (CI용)

| 코드 | 뜻 |
|---|---|
| 0 | 검사함. 모든 스킬이 `--fail-on` 수준 아래 (기본 `high`) |
| 1 | 검사함. 어떤 스킬이 `--fail-on` 수준 이상 |
| 2 | 사용법 오류 (옵션, 없는 경로) |
| 3 | **검사 못 함** (네트워크, 키, 한도, 서버 오류, 시간 초과). 0이 되는 일은 없음 |

여러 스킬을 검사할 때는 가장 나쁜 코드를 냅니다(3 > 1 > 0).

---

## 7. 서버 안쪽

### 7.1 파일 배치

```
/opt/winnow/releases/<버전>/     가상환경 + 엔진·서비스 wheel (버전마다 따로)
/opt/winnow/current -> releases/<버전>
/etc/winnow/winnow.toml          한도, 동시 수, 주소 (비밀 없음)
/etc/winnow/credentials/pepper   root 600
/var/lib/winnow/winnow.db        SQLite
/var/lib/winnow/backup/          매일 백업, 14개 보관
/etc/caddy/Caddyfile             도메인 → 127.0.0.1:8787
사용자 winnow (시스템 계정, 로그인 셸 없음)
```

### 7.2 systemd 유닛 (핵심 줄)

```ini
[Service]
User=winnow
ExecStart=/opt/winnow/current/bin/uvicorn winnow_service.app:app --host 127.0.0.1 --port 8787 --workers 1 --no-server-header
Nice=10
CPUQuota=150%
MemoryMax=2G
TasksMax=64
IPAddressDeny=any               # 밖으로 나가는 연결을 커널에서 막음
IPAddressAllow=localhost        # Caddy와의 127.0.0.1 연결만 허용
RestrictAddressFamilies=AF_INET AF_INET6 AF_UNIX
NoNewPrivileges=yes
ProtectSystem=strict
ProtectHome=yes
PrivateTmp=yes
PrivateDevices=yes
ReadWritePaths=/var/lib/winnow
LoadCredential=pepper:/etc/winnow/credentials/pepper
SystemCallFilter=@system-service
RestrictNamespaces=yes
LockPersonality=yes
```

- 엔진 자식 프로세스도 같은 cgroup이라 **네트워크 차단과 CPU·메모리 한도를 그대로 물려받습니다.** docker 없이 격리합니다(이 서버의 docker는 SN24 것이라 쓰지 않음).
- 자식마다 추가로 `RLIMIT_AS` 1 GiB, `RLIMIT_CPU` 10초를 겁니다.
- `MemoryDenyWriteExecute`는 파이썬과 부딪칠 수 있어 M3b에서 시험해 보고 켭니다.

### 7.3 Caddy

```
api.<도메인> {
    request_body { max_size 4MB }
    reverse_proxy 127.0.0.1:8787
    header -Server
}
```

- `log` 줄을 넣지 않습니다. Caddy는 기본으로 접속 기록(IP)을 남기지 않습니다. 남용 대응이 필요해지면 7일 보관으로 켭니다.

- 인증서는 Let's Encrypt에서 자동으로 받고 갱신합니다. 이를 위해 80과 443이 밖에서 열려 있어야 합니다(지금 방화벽은 열려 있음, 바꿀 것 없음).
- **도메인이 있어야 합니다(H1).** IP 주소만으로 인증서를 받는 방법은 apt의 Caddy 2.6.2로는 안 됩니다.

### 7.4 의존성

- 서버: `starlette`, `uvicorn`, `pyyaml`(엔진의 frontmatter 읽기). 그 밖에는 표준 라이브러리입니다.
- 설치: 개발 기계에서 버전을 고정한 wheel 묶음을 만들어 복사하고, 서버에서는 `pip install --no-index`로 설치합니다. 서버가 인터넷에서 아무것도 받지 않습니다.
- Caddy만 apt로 설치합니다: `apt-get install --no-upgrade caddy`. 다른 패키지는 올리지 않습니다(SN24가 docker·containerd 버전을 고정해 둠).

---

## 8. 보안: 위협과 막는 법

| # | 위협 | 막는 법 |
|---|---|---|
| T1 | 악성 스킬이 엔진을 공격 (파서 버그, 느린 정규식, 거대한 줄, 압축 폭탄) | 실행 안 함, 크기·줄 길이 한도, 검사마다 새 프로세스 + 메모리·CPU·시간 한도, 네트워크 차단, 읽기 전용 파일시스템. zip은 서버에 오지 않음 |
| T2 | 악성 스킬이 결과를 보는 사람을 공격 (사이트 XSS, 터미널 제어문자) | 사이트는 글자로만 표시(`textContent`), CLI는 제어문자를 표기로 바꿈 |
| T3 | 키 도난 | 서버에는 HMAC만, 키별 한도, 즉시 폐기, 시범 키 90일 만료, 접두어 `wnw_`로 깃허브 비밀 검색에 걸리게(등록은 나중, 외부 연락이라 사용자 허락) |
| T4 | 서버 침입 | 고객 내용은 원래 없음. DB에는 해시·숫자·연락처만. pepper는 DB와 따로. 매일 백업 |
| T5 | **검사기를 연습장으로 쓰기** (공격자가 점수가 내려갈 때까지 악성 스킬을 고쳐 가며 보냄) | 키는 확인된 시범 고객에게만, 하루 한도, 같은 키에서 비슷한 묶음이 점수만 내려가며 반복되는지 사용량으로 살핌. 나중에 모르는 키에는 근거를 덜 자세히 보여 주는 등급을 둘 수 있음 |
| T6 | 서비스 거부 | Caddy 본문 한도, 키 확인 먼저, 대기열 16개 넘으면 503, 401 반복 IP 차단, CPU 1.5개 상한(SN24 보호) |
| T7 | 서버를 시켜 다른 곳 공격 (SSRF) | 서버는 주소를 열지 않음. 커널에서 나가는 연결 차단 |
| T8 | 고객 비밀이 우리에게 옴 | CLI 기본 제외·가리기·`--dry-run`. 서버는 내용·경로를 기록하지 않음 |
| T9 | CLI 자체가 오염 | 표준 라이브러리만 쓰는 파일 하나, 릴리스마다 sha256 공개(나중에 서명) |
| T10 | 같은 서버의 남의 코드 (SN24 agent, 샌드박스 임대인) | PoC 동안은 받아들임(T4 때문에 잃을 것이 적음). 유료 고객 전에 전용 서버(H5) |
| T11 | 검증자 비밀 유출 (나중에 서브넷) | 검증자 생성기·씨앗·숨은 문제는 이 서버에 절대 두지 않음. 이 서버는 검사기만 돌림 |

---

## 9. 운영

**배포** (개발 기계에서 명령 하나)
1. 시험 통과 → wheel 묶음 만들기 → 서버 `/opt/winnow/releases/<버전>/`에 복사·설치.
2. DB 바꿀 것이 있으면 `winnow-admin migrate` (앞으로만 가는 스크립트, 실행 전 백업).
3. `current` 링크를 새 버전으로 바꾸고 `systemctl restart winnow-api`. 끊김 1–2초, CLI는 연결 실패에 한 번 재시도합니다.
4. 되돌리기: 링크를 전 버전으로 돌리고 재시작.

**키 발급** (사람이 함)
1. 시범 고객이 사이트의 메일로 신청합니다.
2. **사용자가 허락합니다.**
3. 제가 ssh로 `winnow-admin account add`, `winnow-admin key create --account … --daily 500 --expires 90d`를 실행합니다. 키는 한 번만 출력됩니다.
4. **키를 고객에게 보내는 것은 사용자가 합니다.** 저는 외부에 연락하지 않습니다.

**관리 명령** (`winnow-admin`, 모두 audit_log에 남음)
```
account add|list|suspend      key create|list|revoke|limits      usage [--days 7]
feedback [--since DATE]       migrate      backup
```

**상태 확인** (우리 개발 기계, 5분마다)
- 공개 주소의 `GET /v1/health`, 인증서 남은 날수, ssh로 `systemctl is-active winnow-api caddy`와 메모리 사용.
- 처음 본 값은 기준일 뿐 알림이 아닙니다. 상태가 **바뀔 때만** 알립니다. 확인 실패는 "바뀜"이 아니라 "모름"으로 둡니다(CLAUDE.md 모니터 규칙).
- 사용량 요약은 물으실 때 드립니다(실시간 보고 안 함).

**백업**: 서버에서 매일 SQLite 온라인 백업, 14개 보관. 주 1회 우리 개발 기계로 가져옴(`~/winnow-backups`, git에 넣지 않음. 연락처가 들어 있으므로).

**능력**: 검사 한 번 ≤1초(목표 G5), 동시 2개 → 시간당 최대 약 7,000번. 시범 단계에서 하루 수백~수천 번이면 남습니다. 모자라면 동시 수를 올리기 전에 SN24 몫을 먼저 봅니다.

---

## 10. 웹사이트와의 관계 (Codex)

- **사이트는 API를 부르지 않습니다.** 브라우저는 키를 숨길 수 없고, 키 없이 열린 검사 주소를 두면 T5·T6이 커집니다.
- 사이트 v0.2가 하는 일
  - "Try it": 예시 스킬과 그 보고서(엔진이 만든 것, M2 뒤 교체).
  - **"CLI"** 새 페이지: 설치, 키 넣기, 명령, 무엇을 보내고 무엇을 빼는지, 종료코드, CI 예시.
  - "Pilot": 키 신청(메일). 키는 사람이 확인하고 줍니다.
  - "Security": 신고 정책, 개인정보(서버가 기록하는 것: 숫자와 키 번호뿐).
- Codex 명령문은 이 방식에 맞게 고쳤습니다(`design/poc/CODEX_WEBSITE_PROMPT.md`): 실시간 검사 모드와 zip 올리기를 빼고 CLI 페이지를 넣었습니다.
- 나중에(사용자가 원하면) 키 없는 작은 공개 데모 주소를 따로 둘 수 있습니다: 하루·IP당 몇 번, 예시 크기만. 지금은 만들지 않습니다.

---

## 11. 나중에 비텐서와 잇는 길 (지금 만들지 않음)

- **계정 = 나중의 결제 단위.** 전략 문서의 Gamma 방식에서는 계정마다 핫키를 두고, 고객이 Gamma로 사용량을 냅니다. `accounts`에 `hotkey` 열을 더하면 됩니다.
- **엔진 버전 = 나중의 마이너 검사기.** 서브넷에서 이긴 검사기를 `winnow_scanner`와 같은 `scan()` 모양으로 감싸 이 서비스 뒤에 붙입니다. 보고서 안의 `verdict`가 이미 서브넷 판정 형식이라 바꿀 것이 없습니다.
- **검증자 쪽 자료는 이 서버와 섞지 않습니다**(T11).

---

## 12. 단계 (POC_DESIGN §10의 M3를 셋으로 나눔)

| 단계 | 할 일 | 끝나는 조건 | 어디서 | 추정 |
|---|---|---|---|---|
| M0–M2 | 엔진 (POC_DESIGN 그대로) | 측정 보고서 v0 | 개발 기계 | 7–9일 |
| **M3a** | `winnow-api` + DB + `winnow-admin` + CLI. 위 오류 표 전부 시험 | CLI → 127.0.0.1 API → 보고서, 종료코드 0/1/2/3, 401·403·413·429·503·504 재현 | 개발 기계 (127.0.0.1) | 3일 |
| **M3b** | 서버에 설치. **127.0.0.1에만 열고** SSH 터널로 시험. Caddy는 아직 안 켬 | 터널로 M3a 시험 통과, 엔진에서 밖으로 연결 시도 → 막힘 확인, SN24 상태판·부하 전후 비교 | 207.244.236.5 | 1일 |
| **M3c** | 도메인 + Caddy + TLS로 공개, 우리 키 하나로 시험, 상태 확인 켬 | 밖에서 HTTPS로 검사, 인증서 자동 발급 확인 | 207.244.236.5 | 0.5일 |
| M4–M5 | ClawScan 어댑터, 학습 점수 (POC_DESIGN 그대로) | | | |

- **M3b는 사용자 허락 뒤에 합니다**(서버에 사용자·폴더·서비스를 만듦). 그리고 SN24 c4#3이 검증을 통과하고 안정된 뒤에 합니다.
- **M3c는 H1(도메인)과 사용자 허락 뒤에 합니다.** 밖으로 서비스를 여는 일이기 때문입니다.
- 첫 시범 키 발급은 그 뒤, 사용자 허락으로.

---

## 13. 정할 것 (→ `TODO.md` 섹션 SYS)

- **H1 도메인**: 인증서(HTTPS)에 도메인이 필요합니다.
  - (가) 무료 DuckDNS 하위 도메인. 사용자 계정에서 만들어야 합니다. 우리 시험에는 충분합니다. 다만 일부 회사 방화벽은 무료 DDNS 도메인을 막습니다.
  - (나) 도메인 구입. 해마다 약 10–15달러. 고객에게 보일 때는 이쪽을 권합니다.
  - 추천: M3c는 (가)로 시작하고, 첫 시범 고객 전에 (나).
- **H2 서버 몫**: SN24와 함께 쓰면서 우리 몫을 CPU 1.5개, 메모리 2 GiB로 묶는 것이 괜찮은지. 그리고 M3b를 c4#3 검증 통과 뒤에 하는 것.
- **H3 CLI 공개 위치**: 새 공개 저장소(예: `winnow-cli`, Apache-2.0, 영어)로 낼지. 저장소 만들기는 외부 공개라 사용자 허락이 필요합니다. 그 전까지는 37-research의 `poc/cli/`에 둡니다.
- **H4 지문 저장**: `bundle_sha256`을 서버에 남길지. 남기면 재검사·엔진 변경 비교가 되고, 사이트의 개인정보 설명에 한 줄 더 들어갑니다. 추천: 남김(내용이 아니므로).
- **H5 전용 서버**: 돈 내는 고객이 생기기 전에 SN24와 떨어진 서버로 옮길지. 추천: 옮김.

이 설계로 정리되는 기존 항목
- **P1 코드 공개** → 엔진 비공개, CLI 공개 (H3에서 위치만 정함).
- **P5 호스팅** → API는 207.244.236.5, 사이트는 GitHub Pages. 남은 것은 H1(도메인).

---

## 14. 확인하지 않은 것

- forkserver fork 시간(수 ms 예상)과 검사 1초 목표는 엔진이 생긴 뒤 재야 압니다.
- `IPAddressDeny`가 이 서버 커널(6.8)과 cgroup v2에서 기대대로 막는지 M3b에서 실제로 연결을 시도해 확인합니다.
- SN24 검증자가 우리 부하에 반응하는지는 모릅니다(판정 방법 비공개). 설치 전후 비교가 유일한 확인 방법입니다.
- `--installed`의 Codex·OpenClaw 경로는 아직 확인하지 않았습니다.
- 사용자 수요(하루 검사 수)는 추정입니다. 시범 고객이 생겨야 압니다.
