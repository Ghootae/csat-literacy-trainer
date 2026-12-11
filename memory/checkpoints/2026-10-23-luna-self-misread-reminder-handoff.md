---
date: 2026-10-23
scope: luna-self-misread-reminder-handoff
base_commit: bffc5e4
---

# 세션 인계: DeepSeek 1017 재시험 이후 · luna 자기 오독 리마인드

계정 사용량 한도로 다른 계정에서 이어 하기 위한 기록이다. 이 세션의 작업 순서와 남은 일만 담는다.

## 끝난 일

- DeepSeek V4.1 Flash-1017 공급자 재시험 완료·커밋 `86d2c8c`. 사용자 "가" 선택 → [D-0165](../decisions/D-0165-keep-luna-sol-over-deepseek-1017.md)(luna·sol 유지, 1017 종결).
  보고서: [human](../../docs/experiments/v5-provider-compare-1017-2026-10-22/REPORT-human.md)·[desktop](../../docs/experiments/v5-provider-compare-1017-2026-10-22/REPORT-desktop.md),
  [체크포인트](./2026-10-22-v5-provider-compare-deepseek-1017.md).
- 사용자 설명 요청 두 건에 답함(기록용 요약):
  - DeepSeek low S7-r1·r3: "ⓓ=갑이 가지고 있지 않은 옷"을 UNDETERMINED로 두어 INSUFFICIENT → 종료 설명이 오독을 고치지 않고 학생이 한 ④ 연결을 "아직 안 했다"고 함. 부정문("없다는 게 아니라") 처리 실패로 추정.
  - luna S2-r3: 판정기 자신이 ⓓ를 "빨간 옷이 필요한데 없다는 뜻"으로 오독(reason·claim·질문·코칭 모두). 질문 두 보기 모두 틀림. 같은 답 r1·r2는 정상. 운영 정답 자리라 실제 노출 가능.

## 기록만 하고 보류한 일 (사용자: "분명히 해결해야 할 지점", 리마인드 요청)

- [`OPEN_QUESTIONS.md`](../OPEN_QUESTIONS.md) 맨 위 Q-0030 "판정기 자신의 기호 오독(2026-10-22, 해결 필요·리마인드 요청)" 항목에
  후보 ① 교정 질문 자동 검사, ② 정답 선택이라도 ERROR면 교정 단계 sol, ③ 선지 연결 동결본을 판정 입력에 넣기(2026-10-23 보류)와 각 단점을 적었다.
- [`WORK_TREE.md`](../WORK_TREE.md) 문제 풀이 갈래에 리마인드 줄을 넣었다.
- 다시 열 때 권고 순서: 기존 기록에서 luna 정답 칸 기호 오독 빈도 집계(외부 호출 없음) → 빈도를 보고 방안 선택.
  ③을 고르면 D-0167 2항(좌표는 마지막 설명에만) 범위 변경 판단이 먼저다.

## 미커밋 상태 (다음 세션 확인)

- 이 세션이 고친 줄: `memory/OPEN_QUESTIONS.md`(맨 위 Q-0030 항목 1개), `memory/WORK_TREE.md`(리마인드 줄 1개), 이 체크포인트 파일.
  두 memory 파일에는 이 세션 전부터 다른 미커밋 변경이 있으므로 커밋할 때 이 줄만 골라 올린다(`git add -A` 금지, 사용자 승인 후).
- 다른 세션 작업이 진행 중이다: [D-0167](../decisions/D-0167-choice-link-end-explanation-comparison.md) 마지막 설명 좌표 비교 실험
  (`docs/experiments/choice-link-end-explanation-compare-2026-10-23/`, `scripts/run-end-explanation-choice-link-compare*.mjs`, 미커밋). 이 세션은 손대지 않았다.

## 다음 세션 시작 시

1. `git status --short --branch`로 브랜치(`experiment/problem-solving-mvp`)와 위 미커밋 파일 확인.
2. `memory/WORK_TREE.md` → `memory/CURRENT_STATE.md` → 이 체크포인트 순으로 읽기.
3. 사용자에게 Q-0030 리마인드(luna 자기 오독)를 먼저 알리고, 위 미커밋 줄 커밋 여부를 묻는다.
