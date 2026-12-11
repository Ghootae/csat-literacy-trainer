# 인수인계: 진단 결과 오답 카드 (2026-11-26 17시 KST)

굵은 글씨 = 밑줄. 브랜치 `experiment/problem-solving-mvp`. 이전 인계서: `docs/handoffs/2026-11-21-wrong-card-handoff.md`(배경·3층 구조·결정은 거기).

## 1. 지금 상태

- **커밋됨(푸시 완료, b54573e)**: 지시문 v1.4 + 서버 코드 검사(기호 집합, 1층 140자 3문장, 1층 정답 번호 금지) + 경마 6·7번 재생성 기록.
- **미커밋(Mac 작업 폴더에만 있음)**: 화면 버튼 작업 전부. 모델 호출 0, 비용 없음.
  - 오답 카드 2층 "문항 화면에서 정답 해설 보기" 버튼 → 읽기 전용 문항 화면(`FeedbackScreen readOnly`, 풀이 재시작 없음).
  - 읽기 전용 화면 머리의 "← 결과로 돌아가기" → 돌아오면 보던 카드로 스크롤 + 3층 펼침 복원(`sessionStorage`, 새로고침 시 복원 안 됨은 의도).
  - 결과 데이터에 `answerViewable`(그 문항 피드백 `phase === 'COMPLETED'`) 추가, false면 버튼 숨김.
  - 새 e2e: `packages/app/e2e/diagnostic-wrong-card-answer-button.spec.ts`(`page.route` 고정 응답, 서버·모델 불필요).
  - 변경 파일: `controller.ts`, `types.ts`, `logic.ts`, `ResultCard3.tsx`, `ResultSolve.tsx`, `ResultView.tsx`, `Containers.tsx`, `FeedbackScreen.tsx`, `DiagnosticApp.tsx`, `DevDiagnostic.tsx` + 테스트 파일들 + 캡처 4장.
- 검증: vitest(server/diagnostic + client/diagnostic) 13파일 255개 통과, typecheck 통과, e2e 1개 통과.
- 캡처 4장(`docs/handoffs/`): `2026-11-26-wrong-card-answer-button-1-result.png`(6번, 버튼 보임), `-1b-result-no-button.png`(7번, 버튼 없음), `-2-read.png`(읽기 전용 화면), `-3-back.png`(복귀 후 같은 카드·3층 펼침).
- 결과 보고 원문: `docs/handoffs/2026-11-20-wrong-card-revision-impl.md` 끝 "후속 지시 실행 결과", `docs/handoffs/CLI-wrong-card-answer-button-2.md` 끝.

## 2. Ghootae가 볼 것 (커밋 전)

1. 캡처 4장: 버튼 위치, 읽기 전용 화면의 "결과로 돌아가기", 돌아온 뒤 카드 위치·3층 펼침, 1층에 정답 번호 없음.
2. 주의 두 가지:
   - e2e 픽스처의 선지 1·4·5번과 해설 대화 3줄은 지어낸 고정 문장이다(캡처에 보이는 해설 내용은 실제가 아님).
   - 결과 화면에서 6·7번 문항 칩이 서로 겹쳐 Playwright 일반 click이 막혔다(e2e는 `dispatchEvent('click')`로 우회). **칩 겹침이 실제 화면 문제인지는 확인 안 함** → 개발 서버에서 직접 눈으로 확인 필요.

## 3. 커밋·푸시 (캡처 확인 뒤 한 번에)

- 대상: 위 변경 파일 전부 + 캡처 4장 + `docs/handoffs/2026-11-26-wrong-card-handoff.md`·`CLI-wrong-card-answer-button-2.md`·`2026-11-20-wrong-card-revision-impl.md`. 고난도 문항 작업 파일과 섞지 않는다(`git status`로 오답 카드 관련만 골라 add).
- 커밋 전 `npx vitest run packages/app/src/server/diagnostic packages/app/src/client/diagnostic`, `npm run typecheck`.
- 메시지 요지: "오답 카드: 정답 해설 보기 버튼(읽기 전용 문항 화면) + 결과로 돌아가기 + 카드·3층 복원 + answerViewable". git checkout·stash·restore로 되돌리지 말 것.

## 4. 그다음 할 일 (순서)

1. 개발 서버에서 칩 겹침 직접 확인(겹치면 고침, 코드만, 비용 없음).
2. **진단 4지문 출제자 전략 글 생성**(audio·consciousness·horse-race·plastic): `scripts/run-examiner-strategy.mjs`, sol, PROMPT-v4. 기존 `docs/experiments/examiner-strategy-2026-10-23/FINAL.json`엔 다른 6지문뿐. 모델 호출이라 **실행 전 호출 수×단가로 비용 추정해 보고, 판정에 필요한 지문만**. 생기면 카드 생성 입력 `examinerStrategy`와 "출제자 의도 자세히" 버튼(3층의 기존 링크 `strategyAvailable`)에 연결 — 지금은 이 버튼을 만들지 않음.
3. 지시문 규칙 3(근거 쓴 오답 1층 첫 문장은 학생 근거 기준 "너는 …로 읽었어") 효과는 다음 실제 진단 자료에서 확인. 재생성 안 함.
4. 실제 학생 자료가 생기면 경우별 카드 몇 장으로 1층 품질 확인.

## 5. 결정(변경 없음, 지킬 것)

- 1층은 내 오답만, 정답 선지 언급 금지, 결론은 고른 선지에 대해(140자 3문장). 기호 풀이는 발문·고른 선지·1층 기호 전부.
- 정답 해설·출제자 의도 자세히는 문항 화면 버튼 + 결과로 돌아가기.
- 라벨이 아니라 내용으로 학생이 실수를 알게. 결과 문서는 .md만. CLI 지시문엔 추정 비용·무엇/어떻게/왜.
- 오답 카드 생성은 카드 1회 ≈ $0.03~0.05(sol), 학생 1명 5~9장. 이미 저장된 카드는 재생성하지 않는다.
