# 진단평가 혼합 수준 가상 학생 검토

- 2026-11-13 `/diagnostic?dev=1`에서 기존 가상 세션의 의식 지문을 초기화한 뒤 문단 1~3과 12~16번을 진행했다. 첫 선택 정답 3/5. 다른 3지문은 이번 실행 자료가 아니다. [인간 보고](../../docs/experiments/diagnostic-mixed-review-2026-11-13/REPORT-mixed-student-human.md), [상세 보고](../../docs/experiments/diagnostic-mixed-review-2026-11-13/REPORT-mixed-student-desktop.md).
- 높은 수준 요약과 짧은 정답 근거를 인정했고, 소재만 쓴 요약에는 핵심 관계를 물었다. 13번 오개념은 국소 질문 후 수정·정답 재선택까지 진행했다. 이는 가상 응답 관측이며 실제 학습 효과 증거가 아니다.
- 새 위험: 의식 2문단의 “같은 기능이면 중국어를 안다”는 후속 오개념을 피드백이 바로잡은 뒤에도 ‘지금까지 내 요약’ 상자에 남았다(Q-0050). 표시값은 `packages/app/src/client/diagnostic/SummaryDialogue.tsx:86-87`의 `restatedSummary`.
- 14번 확신 없는 오답은 피드백에서 다시 이유를 요구했다. 이유 입력 뒤 긴 대기와 오류 위치 확인 불가 안내, 정답 공개로 끝났다. 정확한 지연 시간은 계측하지 않았다.
- 기존 11-11 검토의 확인불가 칭찬·분모 명칭은 현 코드(`packages/app/src/client/diagnostic/logic.test.ts:24-26`, `ResultView.tsx:72`)와 다르다. 코드의 문구 변경은 확인했지만 그 두 갈래의 실제 UI 재생은 하지 않았다(Q-0048). 정책·코드 변경은 없었다.
