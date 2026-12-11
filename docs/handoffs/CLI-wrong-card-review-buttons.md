# CLI: 오답 카드 버튼 재설계 — 내 판단과 정답 풀이 확인 / 출제 전략 보기 (2026-11-26 22시 KST)

굵은 글씨 = 밑줄. 읽을 것: `docs/handoffs/2026-11-26-wrong-card-handoff.md`(상태·미커밋 변경), `docs/handoffs/2026-11-20-wrong-card-revision-impl.md` 끝 "후속 지시 실행 결과". 이전 지시문 `CLI-wrong-card-answer-button-2.md`(answerViewable 숨김)는 **이번 지시로 대체**한다.

## 왜 (쉬운 설명)

지금은 검토(피드백 대화)를 끝낸 문항에만 "정답 해설 보기" 버튼이 보여서, 건너뛴 문항 카드에는 버튼이 없다(경마 5번 ④ 선택 카드에서 Ghootae가 확인). Ghootae 결정(2026-11-26 22:48): 문항 상태에 따라 버튼을 나눈다.

- **검토를 건너뛴 문항** → 버튼 "내 판단과 정답 풀이 확인": 누르면 문항 화면에서 지문 결과 화면의 그 검토 인터랙션(고르고→근거→질문→마무리 해설)을 **지금 다시 할 수 있게** 한다.
- **이미 검토한 문항** → 버튼 "내 판단과 정답 풀이 확인(재확인)": 누르면 이전 검토 내용을 **읽기 전용으로 다시 본다**(이미 만든 `FeedbackScreen readOnly` 흐름).
- **두 경우 모두** 버튼 "출제 전략 보기": 문항 화면에서 출제자 전략 글을 본다.
- 돌아오기("← 결과로 돌아가기")·카드 위치·3층 펼침 복원은 이미 구현됐으니 세 경우 모두 그대로 쓴다.

## 비용

코드 읽기·수정·테스트만. **모델 호출 0, API 비용 없음.** 테스트는 고정 응답·기존 모의를 쓰고 새 모델 호출을 만들지 않는다. (건너뛴 문항 검토를 실제로 돌리면 문항당 판정 호출이 생기는 게 서비스 동작이니, 실제 실행 확인은 Ghootae가 개발 서버에서 한다.)

## 0단계: 전제 확인 (없으면 멈추고 보고)

1. 미커밋 화면 작업(`hasAnswerButton`, `answerViewable`, `openAnswer`, `backToResult`, 복원 함수)이 작업 폴더에 있는지 `git status`·grep으로 확인. `git checkout/stash/restore`로 되돌리지 말 것.
2. 경마 5번(④ 선택, 근거 쓰고 틀림) 카드에서 버튼이 안 보인 원인을 먼저 가린다: 그 문항의 `answerViewable` 값, 피드백 세션 `phase`, 옛 결과·옛 서버 때문인지. 결과만 짧게 보고에 적는다(구현은 아래 대로 진행).

## 1단계: 건너뛴 문항 검토를 지금 다시 할 수 있는가 (조사, 코드 읽기만)

- 지문이 이미 `DONE`일 때 그 문항의 피드백을 **새로 시작**할 수 있는지(`feedbackTarget(..., 'start'|'read')`, `startFeedback` 등), 지문 결과 화면에서 문항을 눌러 검토를 시작하는 경로가 무엇인지 확인한다.
- **지켜야 할 것 (Ghootae 결정 2026-11-06)**: 분석·점수는 **첫 응답(첫 선택·근거, 첫 요약)만** 쓴다. 늦은 검토에서 다시 고른 답·근거가 점수·읽기 패턴·카드 입력을 **바꾸면 안 된다**(코칭 뒤 고친 답은 점수에 안 넣음). 늦은 검토의 결과가 어디에 저장되는지, 저장돼도 첫 응답 기반 결과를 건드리지 않는지 확인한다.
- 할 수 있고 안전하면 → 2단계 구현. 서버 계약 변경이 크거나(상태 전이 허용 변경, 점수 영향 가능성) 선택지가 갈리면 **멈추고 선택지를 보고**한다(구현하지 말 것).

## 2단계: 구현

- `ResultCard3.tsx`(오답 카드 2층 "정답 선지" 칸 아래):
  - 검토 안 함 → "내 판단과 정답 풀이 확인" → 문항 화면(편집 가능, 1단계에서 확인한 경로). 돌아가기는 결과 화면.
  - 검토 함(`answerViewable`) → "내 판단과 정답 풀이 확인(재확인)" → 읽기 전용 화면(기존).
  - 정답 카드(근거 부족 정답 등)에는 지금처럼 이 버튼을 만들지 않는다. 단 검토를 건너뛴 **오류 있는 정답**도 같은 버튼이 필요한지는 지금 정답 카드 구조 변경이라 하지 말고 보고에 한 줄 적는다.
- "출제 전략 보기": 두 경우 모두. 기존 3층 링크 "문항으로 돌아가 출제자 설명 보기 →"(`strategyAvailable`일 때만)를 이 버튼으로 대체·통합한다. **진단 4지문(audio·consciousness·horse-race·plastic)엔 전략 글이 아직 없으므로 `strategyAvailable`이 false인 문항은 버튼을 숨긴다**(전략 글 생성은 별도 작업, 이 지시에서 하지 않는다). 전략 글 화면은 진단용 읽기 전용 화면에서 풀이 재시작 없이 열려야 한다. 어떻게 여는지(기존 `/problem/lab` 전략 보기는 세션이 끝나야 열려서 안 맞음) 확인해 가장 작은 방법으로 붙이고, 어려우면 멈추고 보고.
- `answerViewable`은 그대로 쓰되 의미가 "버튼을 숨김"이 아니라 "버튼 문구·동작을 가름"으로 바뀐다. 이름을 바꿀지는 알아서(바꾸면 테스트·픽스처 함께).
- 버튼 문구는 위 문구 그대로(괄호 포함).
- 기존 문항 화면 흐름·정답 카드 구조·모델 호출·`PROMPT-v1.4.md` 변경 없음.

## 3단계: 테스트·캡처

- 단위: 검토 함/안 함/전략 있음/없음 조합별 버튼 문구·표시, 건너뛴 문항 버튼의 이동 대상, 첫 응답 기반 결과가 늦은 검토로 바뀌지 않음(1단계에서 구현했다면).
- `npx vitest run packages/app/src/server/diagnostic packages/app/src/client/diagnostic`, `npm run typecheck`, 기존 e2e `diagnostic-wrong-card-answer-button.spec.ts`를 새 문구에 맞게 수정(고정 응답, 서버·모델 불필요).
- 캡처(PC, 배율 2) 2장을 `docs/handoffs/`에: `2026-11-26-wrong-card-review-buttons-1-skipped.png`(건너뛴 문항 카드: "내 판단과 정답 풀이 확인"), `-2-reviewed.png`(검토한 문항 카드: "(재확인)"). 전략 글이 있는 픽스처로 "출제 전략 보기"도 보이게 한 장 더(`-3-strategy.png`). 픽스처의 지어낸 문장은 보고에 밝힐 것.

## 하지 않을 것

- 커밋·푸시(Ghootae가 캡처를 본 뒤 한다). 모델 호출, 카드 재생성, 출제자 전략 글 생성, 점수·분석 계산 변경.

## 결과 보고

이 파일 끝에 적는다: 0단계 원인, 1단계 결론(가능/멈춤+선택지), 변경 파일, 테스트 결과, 캡처 경로, 막힌 것.

## 결과 보고 (2026-11-26, 1단계에서 멈춤 — 구현 없음)

**상태: 2·3단계 미실행.** 코드·테스트·캡처 변경 0. 모델 호출 0.

### 0단계
- 미커밋 화면 작업: 작업 폴더에 존재(`hasAnswerButton` logic.ts:409, `answerViewable` controller.ts:1115, `openAnswer`·`backToResult`는 ResultView/Containers/DiagnosticApp/DevDiagnostic/FeedbackScreen). 단 `git status`에 packages 소스 변경이 없다: 커밋 5b896e1e에 이미 들어 있음(인계서 "미커밋"과 다름).
- 경마 5번 ④ 카드에서 버튼이 안 보인 원인: 지정 세션 `a5a1f4b3`의 경마 q5는 ③ 선택·정답(`VERIFIED_CORRECT`, `COMPLETED`)이라 해당 사례가 아니다. ④를 고른 경마 q5는 세션 `b3faa9c2`: 첫 선택 ④, 근거 있음, 피드백 `phase=AWAITING_CORRECTION`, `item.skipped=true`, 지문 `devSkipped`·`DONE`. 개발용 지문 건너뛰기(`devSkipPassage`, controller.ts:567-572)가 `phase`를 COMPLETED로 만들지 않고 `item.skipped`만 켜서 `answerViewable`(= phase==='COMPLETED', controller.ts:1115)이 false → 버튼 숨김. 옛 서버·옛 결과 탓이 아님. (a5a1f4b3의 비완료 문항은 q13(소비 13)·plastic q9: phase `AWAITING_END_START`.)
- 참고: 실제 학생 흐름의 SKIP 명령(controller.ts:465)은 phase를 COMPLETED로 닫는 것으로 보이며(결과 `skipped:true`, 렌더 ResultSolve.tsx:131), 그 경우 버튼은 이미 보인다. "건너뜀"은 두 가지: (가) 학생 SKIP(COMPLETED), (나) 개발용 건너뛰기/미검토로 DONE(phase 미완료).

### 1단계 결론: 멈춤 (서버 계약 변경 필요 + 선택지 갈림)
근거(코드 위치):
1. 지문이 DONE이면 쓰기 불가: `feedbackTarget(..., 'write')`가 `state.status === 'DONE'`이면 409 "이미 끝난 지문입니다"(controller.ts:911-914). 새로 시작·재개하려면 이 전이 허용을 바꿔야 한다. 읽기(`'read'`)는 DONE에서도 된다(읽기 전용 화면의 근거).
2. 늦은 검토의 저장 위치: 같은 피드백 세션(`item.session`)에 selections·transcript·phase·correctionSucceeded·result가 덧붙는다. 점수·분류는 `item.first`, `assessments[0]`, `selectionComparisons[0]`만 읽어(controller.ts:666-667, 792-798, 874-880) 첫 응답 기반 값은 직접 안 바뀌는 것으로 보인다. 그러나:
   - `afterFeedback.corrected/skipped`(controller.ts:1108)와 카드 칩 "피드백으로 고쳤어/건너뜀"(ResultSolve.tsx:131)은 늦은 검토로 바뀐다(점수는 아니나 결과 화면 표시가 바뀜).
   - `reviewTarget`은 `phase !== 'ITEM_REVIEW'`로 판정(controller.ts:900): 늦은 검토가 ITEM_REVIEW로 가면 카드의 review 분기·`reviewTarget`이 뒤집힐 수 있음(점수 영향 가능성).
   - `thoughtDiagnosis`·`wrongCard`는 저장본 재사용이라 직접 영향은 낮아 보이나 입력 해시에 세션 필드가 들어가는지 미확인.
   - 판정 호출(문항당 모델 호출)이 DONE 이후에 발생: 비용·`itemOpen` 조건 점검 필요.
3. "출제 전략 보기": 전략은 `/problem/lab`의 `getExaminerStrategy(completedSession)`(ProblemLabApp.tsx:116, API `/examiner-strategy`)이 **피드백 sessionId 기준**이고 진단 http에는 전략 엔드포인트가 없다(grep). 진단 문항 화면에 붙이려면 (a) 진단용 전략 읽기 엔드포인트 신설, 또는 (b) 기존 링크(`/problem/lab?questionId=`)를 새 문항 세션으로 열기 중 택일.

선택지:
- A. 서버 변경 최소: `'write'`의 DONE 금지를 "첫 응답 보존 확인 뒤 허용"으로 완화(조건: 문항 phase≠COMPLETED, 지문 DONE이어도 허용) + 늦은 검토 결과는 기존 필드에 쌓되 `afterFeedback`은 완료 시점 기준 고정 안 함. 점수 영향 없음을 테스트로 증명 필요(첫 응답 기반 `category`·`reviewTarget`·읽기 습관 입력 해시 불변).
- B. 늦은 검토 전용 새 세션(분리 저장 `lateReview`)을 만들어 원본 `item.session` 불변 보장. 가장 안전하지만 서버 계약·저장 형태 변경이 큼.
- C. 이번엔 버튼 "내 판단과 정답 풀이 확인(재확인)"(검토 함, 읽기 전용)과 "출제 전략 보기"만 구현하고, 건너뛴 문항 버튼은 후속으로 미룸(건너뛴 문항은 현재 숨김 유지).
- 추천: C로 먼저(서버 무변경) 하고 건너뛴 문항은 B로 설계 확정 뒤 진행. 단 C에서도 전략 보기는 위 3번 (a)(b) 선택이 필요.

### 변경 파일 / 테스트 / 캡처
- 없음(미실행). 캡처 없음. 픽스처 지어낸 문장 없음(미작성).

### 막힌 것
- Ghootae의 선택: A/B/C 중 하나, 전략 보기 방식 (a)/(b), 건너뛴 오류 있는 정답 카드에 같은 버튼이 필요한지(정답 카드 구조 변경이라 이번엔 안 다룸).
