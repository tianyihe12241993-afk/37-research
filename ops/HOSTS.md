# Winnow 서버 목록

이 프로젝트(Winnow)가 쓰는 기계를 정의합니다. 바꿀 때는 날짜와 근거를 적습니다.
설계는 `design/SYSTEM_DESIGN_V1_KO.md` 2장, 7장.

---

## winnow-1 = 207.244.236.5 (API 서버, 정해짐 2026-12-03)

**정한 사람과 원문**: 사용자, 2026-12-03 "207.244.236.5 이서버에서 돌리도록하자 우리목록에 정확히 정의하고"

| 항목 | 값 | 확인 |
|---|---|---|
| 역할 | Winnow 검사 API (`winnow-api` + Caddy) | 계획. **아직 아무것도 설치하지 않음** |
| 주소 | IPv4 207.244.236.5/20, 게이트웨이 207.244.224.1. IPv6 기본 경로 없음(SN24가 지움) → DNS는 A 레코드만 | SN24 기록 07:29Z |
| 접속 | `ssh sbx8-3` (= root@207.244.236.5, 키 `~/.ssh/id_ed25519`, 비밀번호 로그인 꺼짐) | 08:59Z 접속됨 |
| 제공자 | Contabo, 인스턴스 vmi3812039 | SN24 기록 |
| 사양 | vCPU 12 (EPYC), 메모리 48,174 MiB, 스왑 없음, 디스크 581 GB (사용 5.1 GB) | 08:59Z `nproc`, `free -m`, `df` |
| 운영체제 | Ubuntu 24.04.5, 커널 6.8.0-147, 시간대 Europe/Berlin. 재부팅 대기 표시 있음(재부팅하지 않음) | SN24 기록 |
| 소프트웨어 | Python 3.12.3, git. Caddy 없음(apt 후보 2.6.2-6ubuntu0.24.04.3). sqlite3 명령 없음 | 08:59Z |
| 방화벽 | ufw inactive. nftables `ip filter` input 정책 accept. SN24 mcsbx 표들(건드리지 않음) | 08:59Z |
| 자동 업데이트 | 꺼짐 (SN24가 07:40Z에 끔) | SN24 기록 |

**함께 쓰는 것: SN24**
- SN24 c4#3 채굴기: 핫키 sn24c4-3, UID 1005, 샌드박스 8개, v0.4.1, 07:33Z 시작. 이 서버의 주인 역할은 SN24입니다.
- SN24가 쓰는 포트: 22(ssh), 8091(miner), 8094(agent), 127.0.0.1:9101, 127.0.0.1의 containerd.
- SN24 샌드박스를 모두 빌려주면 CPU 약 9개, 메모리 약 34.8 GiB를 씁니다.
- SN24 쪽 기록: `/home/dev/mscomputer/STATE.md` ("SBX8-3 INSTALL + C4#3 MOVE").

**Winnow 몫과 포트 (계획)**

| 것 | 값 |
|---|---|
| 포트 | 443(HTTPS), 80(인증서·HTTPS로 넘기기), 127.0.0.1:8787(내부) |
| CPU | winnow-api 150% (1.5개), Nice 10 |
| 메모리 | winnow-api 2 GiB, Caddy 256 MiB |
| 디스크 | `/opt/winnow`, `/var/lib/winnow`, `/etc/winnow`, `/etc/caddy` |
| 사용자 | `winnow` (시스템 계정, 로그인 셸 없음), `caddy` (apt 패키지가 만듦) |

**하지 않는 것**
- docker·containerd 사용, nftables·netplan·sshd 설정 변경, `apt upgrade`, 재부팅, SN24 유닛 재시작·정지.
- 설치는 `apt-get install --no-upgrade caddy` 하나만. 파이썬 의존성은 개발 기계에서 만든 wheel로 오프라인 설치.

**설치 조건**
- M3b(127.0.0.1에만 설치): 사용자 허락 + SN24 c4#3 검증 통과 뒤.
- M3c(공개): 도메인(H1) + 사용자 허락 뒤.

**나중에**: 돈 내는 고객 전에 전용 서버로 옮기기를 권합니다(H5).

---

## 개발 기계 (이 기계, 함께 씀)

- 엔진·API·CLI를 만들고 시험하는 곳. 127.0.0.1에만 엽니다. sudo·apt 없음. 부하 한도 약 20.
- 서버 백업 사본 자리: `~/winnow-backups` (git에 넣지 않음).
