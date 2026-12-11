# CLI: 오답 카드 버튼 — C안 (재확인 + 출제 전략 보기) (2026-11-26 23시 KST)

굵은 글씨 = 밑줄. 읽을 것: `docs/handoffs/CLI-wrong-card-review-buttons.md`(원 지시와 CLI 보고) + `docs/handoffs/2026-11-26-wrong-card-handoff.md`. 이 지시문이 원 지시의 **2·3단계를 C안으로 좁혀 대체**한다. 0·1단계 조사는 끝났으니 다시 하지 않는다.

## 결정 (Ghootae, 2026-11-26 23:34)

- **C안**: 건너뛴 문항(검토가 `COMPLETED`가 아닌 문항)은 **지금처럼 버튼을 숨긴다.** 서버 쓰기 규칙(DONE 지문 409), 세션 구조, 점수·분석 계산은 건드리지 않는다. A·B(늦은 검토 허용·새 세션)는 하지 않는다.
- 전략 보기는 **(i) 진단용 전략 읽기 경로를 새로 만든다.** `/problem/lab` 링크로 풀이를 다시 시작하는 (ii)는 쓰지 않는다.
- 이유(쉬운 설명): 5번이 버튼이 없던 건 개발용 "지문 건너뛰기"로 검토가 중간에 멈춰서였고, 실제 학생이 검토에서 건너뛰기를 누르면 `COMPLETED`라 버튼이 이미 보이는 걸로 보인다. 큰 서버 공사 전에 실제로 필요한지 먼저 본다.

## 비용

코드 읽기·수정·테스트만. **모델 호출 0, API 비용 없음.** 테스트는 고정 응답.

## 할 일

1. **버튼 문구**: 검토를 끝낸 문항(`answerViewable`)의 버튼 문구를 "내 판단과 정답 풀이 확인(재확인)"으로 바꾼다. 동작은 지금과 같다(읽기 전용 문항 화면, "← 결과로 돌아가기", 카드 위치·3층 펼침 복원). `answerViewable` false면 숨김 그대로.
2. **출제 전략 보기 (i)**:
   - 서버: 진단 참가자·문항 기준 **읽기 전용** 전략 조회 경로를 새로 만든다(풀이 세션을 만들거나 바꾸지 않음). 전략 글 출처는 기존 `strategyFor`·`getExaminerStrategy`가 쓰는 자료(`docs/experiments/examiner-strategy-2026-10-23/FINAL.json` 계열)를 재사용하고, 진단 4지문(audio·consciousness·horse-race·plastic)에 글이 없으면 **없음**으로 답한다.
   - 노출 조건: 그 문항의 검토가 `COMPLETED`이고 전략 글이 있을 때만(정답을 미리 새게 하지 않기 위해 C안에선 검토 끝난 문항에만 있음).
   - 결과 항목에 `strategyAvailable`(진단 문항 기준)을 더하고, 있으면 버튼 "출제 전략 보기"를 정답 해설 버튼 옆에 둔다. 누르면 읽기 전용 문항 화면 안에서 전략을 보여 준다(어디에 어떻게 보일지는 기존 lab의 전략 표시 컴포넌트를 재사용하는 가장 작은 방법). "← 결과로 돌아가기"로 돌아오면 카드·3층 복원.
   - 기존 3층 링크 "문항으로 돌아가 출제자 설명 보기 →"는 이 버튼으로 **대체**해 한 곳만 남긴다.
   - 전략 글이 없는 문항(지금 진단 4지문 전부)은 버튼을 숨긴다.
3. 건너뛴 오류 있는 정답 카드·정답 카드는 건드리지 않는다.

## 테스트·캡처

- 단위·서버: 전략 조회 경로(있음/없음/검토 안 끝남 → 거절 또는 없음), `strategyAvailable` 계산, 버튼 표시 조합(검토 함+전략 있음 / 검토 함+전략 없음 / 검토 안 함). 첫 응답 기반 점수·분류가 바뀌지 않는다는 점(쓰기 없음) 확인.
- `npx vitest run packages/app/src/server/diagnostic packages/app/src/client/diagnostic`, `npm run typecheck`, 기존 e2e `diagnostic-wrong-card-answer-button.spec.ts`를 새 문구·전략 버튼에 맞게 수정(고정 응답, 전략 글은 픽스처).
- 캡처(PC, 배율 2) `docs/handoffs/`: `2026-11-26-wrong-card-review-buttons-C-1-reviewed.png`(재확인 + 출제 전략 보기 버튼이 보이는 카드), `-C-2-strategy.png`(전략 화면), `-C-3-back.png`(돌아온 뒤). 픽스처의 지어낸 문장은 보고에 밝힌다.

## 하지 않을 것

- 커밋·푸시(캡처 확인 뒤 Ghootae가 한다), 모델 호출, 전략 글 생성, 쓰기 규칙·점수·분석 변경.

## 결과 보고

이 파일 끝에 적는다: 변경 파일, 테스트 결과, 캡처 경로, 막힌 것, 전략 글 연결을 위해 남은 일.

## 결과 보고 (2026-11-26, 실행 완료)

**변경 파일**
- 서버: `packages/app/src/server/diagnostic/controller.ts`(`strategyView` 추가, `strategyAvailable`=전략 글 있음 AND 검토 COMPLETED), `http.ts`(`GET /item/:q/strategy`, 읽기 전용).
- 클라이언트: `client/diagnostic/api.ts`(`getStrategy`), `logic.ts`(`ANSWER_BUTTON_LABEL`), `ResultCard3.tsx`(버튼 문구 "내 판단과 정답 풀이 확인(재확인)" + "출제 전략 보기", 3층 lab 링크 제거), `ResultSolve.tsx`(`onOpenStrategy`, 옛 형식 카드의 lab 링크도 버튼으로 대체), `ResultView.tsx`·`Containers.tsx`(`openAnswer`에 'strategy' 종류), `FeedbackScreen.tsx`(`loadStrategy`: 읽기 전용 화면에서 기존 `examiner-strategy-state` 함수로 전략 말풍선·선지 전환·다음 버튼 표시), `DiagnosticApp.tsx`·`DevDiagnostic.tsx`(read 화면 strategy 플래그), `diagnostic.css`(버튼 줄).
- 테스트: `controller.test.ts`(strategyAvailable·strategyView 읽기 전용/불변), `http.test.ts`(strategy GET 200·POST 404), `wrong-card-view.test.ts`(버튼 조합·새 문구), e2e `diagnostic-wrong-card-answer-button.spec.ts`(C안으로 재작성).

**테스트**: vitest server/diagnostic + client/diagnostic 13파일 253개 통과, `npm run typecheck` 통과, e2e 1개 통과.

**캡처(docs/handoffs/)**: `2026-11-26-wrong-card-review-buttons-C-1-reviewed.png`(두 버튼 보임), `-C-2-strategy.png`(전략 말풍선 3개, 읽기 전용), `-C-3-back.png`(같은 카드·3층 펼침 복원). 이미지를 직접 읽어 확인함.

**픽스처의 지어낸 문장**: 전략 문단 3개("(지어낸 전략 문단 1~3) …")와 해설 대화 3줄, 선지 1·4·5번 "(이 캡처에서는 생략한 선지 N)"은 지어낸 자리 표시 문장. 카드 내용은 저장된 v1.4 카드(경마 6번).

**막힌 것**: 없음. 건너뛴 문항(검토 안 함) 버튼은 C안대로 숨김 유지, 서버 쓰기 규칙·점수·세션 구조 무변경.

**전략 글 연결을 위해 남은 일**: 진단 4지문(audio·consciousness·horse-race·plastic) 전략 글을 `examiner-strategy-2026-10-23/FINAL.json` 형식으로 생성(모델 호출, 비용 추정 후 승인). 글이 들어가면 `strategyAvailable`이 자동으로 켜지고 카드 생성 입력 `examinerStrategy`에도 연결됨. 현재 4지문은 버튼 숨김.
