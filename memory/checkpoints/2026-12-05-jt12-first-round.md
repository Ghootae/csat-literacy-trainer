# 2026-12-05 jt12 1차: 기준 절차 v4, 기출 셋의 v1 판 (커밋 df4bf609)

- 지시문: `docs/handoffs/strategy/twin-gen/CLI-jt12-v4-two-each.md` (1차). 산출물: `docs/experiments/set-pattern-2026-11-18/jt12/`.
- GS12-v1: 개요 1차 검토에서 통과, 자동 점검 통과, 8b 채택. BL-v1: 개요 다시 검토 뒤 통과, 자동 점검 통과(다듬은 판). 사람 판정은 아직 없음.
- PL10: 설계도 형식 실패로 멈춤. 1차 설계도(c1)는 F절 두 부분, 고친 설계도(c3)는 옛 꼴. c3 프롬프트에 V4 F절 단락이 없음(`jt12/call.mjs`).
- BL-v1 의 8b 되돌림은 스크립트 오류: `rw.md` 의 '## 바꾼 곳' 아래 '### 지문' 을 `common.py` 의 `sec(..,'## 지문')` 이 지문으로 읽어 `post8b.md` 가 잘못 조립됨. BL-v1 8b 점검 결과는 해석하지 않는다.
- 유료 API 합 약 $2.04 (`jt12/cost-ledger.jsonl`).
- 다음: Ghootae 가 1차 보고를 보고 위 두 오류의 수정 여부와 2차(v2) 실행을 정함.
