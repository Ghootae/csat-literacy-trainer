# 쌍둥이 인계서 — jt23(비판 → 수정 → 일반 독자 판단, 두 갈래 맞붙이기) 결과부터 (2026-12-10 오후 2시 45분, 웹)

새 스레드는 **jt23 결과 읽기**부터 시작한다. Ghootae가 12-10 오후 2시 45분쯤 CLI로 실행을 시작했다.

## 결과 파일 (Mac, 저장소 루트 기준)
- 보고서: `docs/experiments/set-pattern-2026-11-18/jt23/REPORT-jt23.md` (1 판단자 보정 / 2 바퀴별 흐름 / 3 블라인드 점수 / 4 비용 / 5 판 원문 / 6 1바퀴 비판)
- 갈래별 폴더: `jt23/ds/`, `jt23/cs/` (base·rN-crit·rN-rev·rN-judge-a/b·boardN·final·path.txt·rounds.json), `jt23/calib/`, `jt23/score/`(key-a/b.json = 블라인드 키)
- 실행 로그 `jt23/run.out`, 장부 `jt23/cost-ledger.jsonl`. 보정 실패면 `jt23/CALIB-FAIL.md`.

## 무엇을 돌렸나
- 대상: jt21 과학 S12-v1(비누화) 1차 판. 원본 = 2026학년도 6월 평가원 12번(수소 저장), 정답 ④, 경쟁 ⑤. 지문 판정(하위 에이전트) "안 됨": 기름 4/5 덜어 반응(목적 없는 장면), 몰 정의·세는 법 과설명(정의 모음), 원본 4문단(활용) 같은 맥락 문단 빠짐, 메타 문장.
- 갈래 ds: 비판·수정 딥시크 V4-Pro, 최대 6바퀴. 갈래 cs: 비판 Claude 소넷 5.5(API) + 수정 솔, 최대 3바퀴.
- 판단자: 제미나이 3.1 Pro(reasoning medium), 바퀴마다 새로 두 번, 쌍둥이 시험지만 봄. 둘 다 OK + 둘 다 정답이면 멈춤. 둘 다 정답 못 고르면 그 바퀴 되돌림.
- 보정: 원본 OK 1/2 이상, 1차 판 OK 0/2이어야 진행.
- 끝: 모든 바퀴 판(t0, ds-rN, cs-rN)을 섞어 제미나이가 원본 기준 지문·문항 10점(두 번).
- 추정 비용 ~$2.5~3.4(갈래 ds 최대 ~$1.5, cs 최대 ~$1.3, 보정·점수 각 ~$0.3), 상한 $5.5.

## 설계·프롬프트·스크립트
- 설계: `docs/handoffs/strategy/twin-gen/adversarial/DESIGN-critic-reviser-v0.md` (v0 비판자·수정자 + v1 판단자)
- 프롬프트: `docs/handoffs/strategy/twin-gen/jt23/prompts/` CRIT(대응표·왜 묻기·밀도·탈락 사유, 원본 인용 칸, 원본 기준선, 독자 지적), CRIT-BASE, REV(받아들임/반박·의도·자연스러운 수단·잠금 확인·문단 재구성 허용), JUDGE, SCORE
- 스크립트: `docs/experiments/set-pattern-2026-11-18/jt23/adv.py`(흐름), `call.mjs`(네 회사 한 장부), `mock.mjs`. 지시문 `CLI-jt23-adversarial-cycle.md`.
- 사본: project-files `handoffs/strategy/twin-gen/jt23/`(prompts, scripts).

## 미리 정한 성공 기준 (설계 v0)
1. 1바퀴 비판이 지문 판정의 핵심 셋(기름 4/5, 정의 과설명, 맥락 문단 빠짐) 중 둘 이상을 잡는다.
2. 정해진 바퀴 안에 독자 OK(두 번 모두), 정답 ④ 유지.
3. 마지막 판을 따로 읽은 판정(하위 에이전트 또는 Ghootae)이 "쓸 만함" 이상.
4. (갈래 비교) 바퀴가 늘수록 블라인드 점수가 오르나, 싼 모델 많이 vs 비싼 모델 적게 중 어느 쪽이 나은가.
- 실패면 어디서 갈렸나 적기: 비판이 얕음 / 수정이 땜질·새 억지 / 잠금 때문에 못 고침 / 판단자가 너그러움·엄격.

## 새 스레드 할 일
1. REPORT-jt23.md와 두 갈래 final.md를 읽고, 원본 → 1차 판 → 갈래별 마지막 판을 비교 페이지로(각 문항 밑 정답·경쟁 선지·해설). 블라인드는 판 출처만 숨김.
2. 위 기준으로 판정 의견 + Ghootae 판정 받기.
3. 볼 것: 판단자 보정이 제대로 갈랐나, 판단자 OK가 너무 쉽게 나왔나(원본 기준 모르는 일반 독자라 너그러울 위험), 수정자가 Ⓐ를 '방식의 성질'로 바꿨나 다른 지어낸 장면으로 바꿨나.
4. ROADMAP-generation.md 한 줄 + 변경 줄 보여 주기(프로젝트 규칙).

## 그 밖에 대기 중
- jt22(사회 관점 L13, `CLI-jt22-social-view.md`) 실행 대기.
- jt21 Ghootae 최종 판정 대기(하위 에이전트 판정 VERDICT-jt21-subagent.md·VERDICT-jt21-passage-subagent.md). 지문 규칙 후보 셋은 Ghootae "받아들일 만함"(아직 생성 규칙에 넣지 않음).
- 안 해 본 유형 칸: 과학 실험·과학 그래프·사회 그래프(TYPES-tested-untested-2026-12-10.md).
