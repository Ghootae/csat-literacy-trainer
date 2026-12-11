# 문제 풀이 피드백 v4 구현과 검증

2026-10-01 사용자 구현 승인에 따라 D-0059의 세 수정안을 UI 없이 구현했다. 새 판정 계약,
상태 머신, 로컬 개발자 API와 기록 저장이 연결돼 있다. 기존 학생 UI와 운영 v3 경로는 유지한다.
최초 구현 당시 실제 포인트 차감, 운영 서버 재시작, 유료 실모델 평가는 하지 않았다.
후속 유료 시험과 네 실패 보완의 최신 결과는 아래 후속 보완 절과 연결 보고서를 따른다.

## 구현 범위

- `packages/pipeline/src/problem-solving/feedback-v4.ts`: 발문 극성의 일회 정규화, 선택 의미와
  근거의 파생 결론 분리, 코드 기반 일관성 비교, 전체 추론 가능성 게이트, 상태 전이.
- `packages/pipeline/src/problem-solving/feedback-v4-evaluator.ts`와
  `packages/pipeline/experiments/problem-solving/source-direct-problem-feedback-v4.md`: 선택 판정과
  누적 교정 판정의 별도 JSON 계약. 원문·해설·원자료 이미지를 사용하며 구조화 골드는 배제한다.
- `packages/app/src/server/problem-feedback-v4.ts`: 제출 검증, 중복 방지, 평가·재시도, 공개 뷰.
- `packages/app/src/shared/problem-feedback-v4.ts`: 채점 패키지를 가져오지 않는 요청·응답 타입.
- `packages/app/src/server/index.ts`: 기존 API와 분리한 로컬 개발자 전용 HTTP 경로.
- `packages/app/src/server/session.ts`: 별도 JSONL 감사 기록 저장.

OpenAI Docs의 [Structured Outputs 계약](https://developers.openai.com/api/docs/guides/structured-outputs)에
맞춰 strict JSON Schema 출력을 사용한다. 스키마 준수와 의미 정확성은 다르므로 인용·오류 ID·
상태 계약을 코드에서 추가 검증하고, 의미 판정의 실모델 정확성은 별도 검증 대상으로 남겼다.
모델 기본값은 기존 원문 직접 평가기의 설정을 사용하며 모델 업그레이드는 하지 않았다.

## 정책의 코드 경계

선택은 최대 두 번이다. 최초 오답의 근거 미제출은 오답 안내와 근거 보완 요청으로 이어지고,
보완 요청에서도 명시적 미제출을 허용한다. 빈 문자열은 미제출 선택이 아니라 잘못된 입력이며
아무 제출 동작도 없으면 상태가 바뀌지 않는다. 감점 대상 여부만 남기고 실제 차감은 항상 0이다.

전체 판단을 재구성할 수 없으면 국소 오류가 있어도 확인 불가가 우선한다. 정답 선택은 미검증
종료하고 오답 선택은 확인 어려움 안내·상세 코칭·정답과 해설 공개 후 종료한다. 근거와 정답의
실제 충돌이나 원자료 문제는 `ITEM_REVIEW`이며 학생 실패나 정상 코칭 종료로 바꾸지 않는다.

최초 응답에서 확정한 오류 목록만 교정 질문 대상으로 고정한다. 각 오류에 한 번씩 질문하고,
다른 답에서 이미 실제 수정된 오류의 질문은 생략한다. 중간 실패로 조기 종료하지 않는다.
새 오류는 질문 목록에 추가하지 않지만 별도 기록으로 추적하며 이후 판정에서 사라질 수 없다.
원래 오류와 새 오류 모두 실제 수정 근거가 있어야 최종 교정 성공이다. 단순 동의만으로는 성공
처리하지 않으며, 교정 단계에서는 수정된 근거와 과거 선택의 불일치를 새 실행 오류로 만들지 않는다.

최초 정답의 교정 성공은 종료하며 근거 충분성은 별도로 기록한다. 최초 오답의 교정 성공에만
마지막 재선택이 있다. 최종 선택에는 교정 질문이나 근거 보완 요청이 없다. 제출된 근거가 있으면
문항 경계 예외와 코칭 내용을 평가하되 정상 오답은 반드시 코칭 종료한다. 명시적 근거 미제출의
최종 오답은 모델 호출 없이 공식 해설로 종료한다. 모든 정상 코칭 종료에서 정답을 공개하고,
공개 후 확인 응답으로 재선택을 열거나 독립 해결로 승격하지 않는다.

## 로컬 API 사용 계약

새 서버 인스턴스에서 `CSAT_DEVELOPER_MODE=1`과 loopback Host가 필요하다. 이번 작업에서
기존 서버를 재시작하지 않았으므로 현재 켜진 UI 서버에 자동 반영됐다고 가정하면 안 된다.

- `POST /api/developer/problem-feedback-v4/session`: `{ "questionId": "information-asymmetry-free-marketplace-q13" }`
- `GET /api/developer/problem-feedback-v4/session/<sessionId>`: 현재 공개 상태 조회.
- 같은 세션 URL에 `POST`: 아래 요청으로 제출한다.

```json
{
  "transitionId": "unique-submission-id",
  "expectedRevision": 0,
  "command": {
    "type": "SELECT",
    "choiceId": "C4",
    "rationale": { "mode": "PROVIDED", "text": "학생의 판단 근거" }
  }
}
```

`expectedRevision`은 마지막 응답 값을 사용한다. 최초 선택과 최종 재선택은 `SELECT`,
근거 보완은 `RATIONALE`, 교정 답변은 `CORRECT`와 현재 `activeErrorId`·`text`를 보낸다.
명시적 미제출은 `{ "mode": "OMITTED" }`다. 평가 실패 후에는 새 transitionId와
`{ "type": "RESUME" }`을 사용한다. 같은 transitionId의 동일 요청은 결과를 공유하며
다른 내용·오래된 revision·동시에 들어온 다른 제출은 거부한다.

계약 오류와 일시적 통신 오류는 기본 한 번 자동 재시도하고, 여전히 실패하면 관찰을 보존한
`RETRYABLE_ERROR`에서 수동 재개한다. 재시도는 선택·질문 수를 더 쓰지 않는다. 자동 재시도별
원출력과 토큰 사용량도 보존한다. 원출력이나 내부 평가 오류에 들어 있을 수 있는 정답 정보는
공개 뷰에 반환하지 않는다. 명시적인 질문 내 정답 노출은 코드로 차단하나 암시적 힌트의 의미적
안전성은 실모델 검증이 필요하다.

기록은 `.omc/logs/problem-feedback-v4/events.jsonl`에 남는다. `CSAT_PROBLEM_FEEDBACK_V4_LOG`로
경로를 바꿀 수 있다. 원관찰·평가 결과·원출력·교정 목록·새 오류·종료 결과·실패가 보존된다.
기존 학생 상태 집계로 자동 편입하지 않으며 `DEVELOPER` 맥락으로 구분한다. 세션 조회와 중복
방지는 현재 프로세스 내 기능이다. 로그는 영속적이지만 서버 재시작 후 세션 자동 복원은 범위 밖이다.

## 검증 결과

새 테스트 64개가 대상으로 삼는 경로는 다음과 같다.

- 최초·최종 선택 × 정답/오답 × 미제출·타당·불충분·전체 확인 불가·국소 오류 동반 확인 불가·
  명시 오류·선택 불일치. 실제 문항/정답 충돌은 정상 오답 종료의 예외로 검사한다.
- 긍정/부정 발문 대조, 내용 오류의 실행 오류 오승격 차단, 과거 선택과 교정 답변의 시점 분리.
- 중간 실패/불확실 뒤 나중 수정, 후속 질문 생략, 오류 7개의 순차 질문, 추가 오류 추적,
  단순 동의·가짜 인용 거부, 정답 교정 후 충분성 분리, 코칭 종료의 정답 공개와 재선택 금지.
- 평가 실패·자동/수동 재시도, 중복·동시·오래된 제출, 공개 뷰의 내부 정보 차단, JSONL 기록.
- 실제 정보 비대칭 13번 원자료를 사용하는 HTTP 선택→교정→재선택→종료 흐름.

검증 명령은 `npm run build --silent`, `npm run typecheck:client --silent`, `npx vitest run --reporter=dot`이다.
전체 회귀는 992개 중 990개 통과, 변경 범위 밖 2개 실패다. 남은 실패는 다음과 같다.

1. `packages/app/src/boundary.test.ts`: 기존 `server/student-state.ts`의 파일시스템 import가
   저장소 허용 목록에 없다는 경계 검사. 이번 변경의 저장은 허용된 `server/session.ts`에 두었다.
2. `packages/pipeline/src/cli/axis-architecture-experiment.test.ts`: 기존
   `.omc/adhoc/paragraph-analysis-v3-1-six-3x-2026-08-26/run-1/hegel-aesthetics-absolute-spirit-p1.json` 누락.

테스트의 모델 출력은 고정 응답 또는 mock transport다. 실제 문항 원문을 읽은 HTTP 통합 테스트도
실모델 의미 정확도 시험은 아니다. 추가 유료 호출은 0회다. 배포 전에는 정보 비대칭 13번 원응답,
모호·불충분 근거, 여러 오류와 교정 중 새 오류를 대상으로 실모델 회귀와 사람 검토가 남는다.

## 후속 보완

이 문서의 위 검증 수치는 최초 구현 시점의 이력이다. 이후 가상 응답 시험에서 확인한 네 실패를
D-0063 승인으로 보완했다. 학생 관점 결론과 객관적 정오를 구별하고 선택 충돌 후보를 별도로
확인한다. 최신 교정 답변에는 reviewedResponse의 최신 ID와 실제 인용이 필요하다. 인용 복원은
공백·따옴표의 유일한 일치만 허용하고, 재시도는 실패 이유를 입력에 추가한다.

실제 공개될 코칭의 손상은 전이 확정 전에 차단하고 판정은 고정한 채 코칭만 재생성한다.
모델 원응답은 call.metadata.attempts에 호출 종류별로 보존한다. call.rawOutput은 코칭만
교체한 적용 후보일 수 있고, 정규화한 원문 인용은 session.assessments에서 확인한다.

최신 [재검증 보고서](./experiments/problem-feedback-v4-hardening-2026-10-01/REPORT.md)는
최초33/34(1 API 거부)·후속10/10 사전필드 일치, v4 77테스트 통과를 기록한다. 공개 코칭 손상
2건을 차단·재생성했지만 미사용 코칭 손상은 남았다. 교육 정책·UI·운영 전환은 변경하지 않았다.

## 근거

- `memory/decisions/D-0059-problem-feedback-clarifications-consolidated.md`
- `docs/review/problem-feedback-policy-tree-2026-10-01.html`
- `packages/pipeline/src/problem-solving/feedback-v4.test.ts`
- `packages/app/src/server/problem-feedback-v4.test.ts`
- `packages/app/src/server/problem-feedback-v4-http.test.ts`
