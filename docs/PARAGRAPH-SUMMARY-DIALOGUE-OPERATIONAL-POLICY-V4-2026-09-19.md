# 문단 요약 V4: 축별 공개와 학생 선택형 보완

- 정책 ID: `PS-DIALOGUE-STUDENT-AGENCY-V4`
- 승인 근거: 2026-09-19 사용자 ‘오케이. 구현 승인.’ 및 앞선 모든 상태에서 진행 선택 허용 결정.
- 범위: 문단 요약 판정·질문·UI·문제 진입을 위한 문단 기록. 문제 풀이 원문 직접 V3와 골드 자산은 변경하지 않는다.
- 상태: 소스 구현 및 로컬 모의 검증. 공개 서버 재시작·실모델 의미 품질 검증은 별개다.

## 목적과 판정 범위

불필요한 질문으로 학생이 이탈하는 위험을 줄이는 것을 우선한다. 일부 모호한 답을 허용하는
대신 명백한 오류나 큰 공백에 질문을 집중한다. 그래도 학생은 질문을 건너뛸 수 있다.

중심축 description이 유일한 통과 기준이다. 원문은 뜻의 해석과 학생 발화의 사실 확인에만
사용하고 새 필수 세부사항을 추가하지 않는다. 중심 이야기는 입력에서 제외한다.
축을 원자적 항목으로 쪼개거나 누락 개수·길이·압축률을 점수로 사용하지 않는다.
청킹·압축 측정은 D-0012에 따라 보류한다.

## 축별 공개와 행동

| 공개 상태 | 의미 | 박스 내용 | 질문 |
|---|---|---|---|
| PASS | 해당 축의 의미 확인 | 확인된 축 의미를 짧게 공개 | 없음 |
| UNCLEAR_OK | 중심 관계는 드러나고 일부 의미만 미확인 | 학생 근거로 확인한 올바른 부분만 공개 | 자동 질문 없음. ‘더 보완하기’로 요청 |
| UNCLEAR_SERIOUS | 소재만 언급하거나 중요한 중심 관계의 근거가 매우 부족 | 내용 비공개 | 진단 질문 제시 |
| ERROR | 학생이 유지하는 명시적 왜곡 | 붉은 박스, 내용 비공개 | 교정 질문 제시 |

OK/SERIOUS 경계가 애매하면 OK를 우선한다. 근거가 전혀 없는 축의 확인된 의미를 만들어
공개하지는 않는다. 형식 상태 captured/partial/unknown/distorted와 학생용 상태를 같은
1차 호출에서 함께 반환한다. captured=PASS, distorted=ERROR이며 partial/unknown은
공백의 중요성에 따라 나누되 공개에는 학생 근거가 필요하다.

모든 상태에서 다음 문단으로 갈 수 있다. ERROR → SERIOUS → OK 순서로 질문 하나를
선택하며, 같은 심각도에서는 대화 맥락을 따른다. 문단당 진단·교정·선택적 보완을 합해
최대 3회이며 소진하면 더 묻지 않고 다음으로 갈 수 있도록 안내한다.

## 호출과 공개 정보의 분리

1. 최초/후속 응답: 1차 판정 호출. 축 상태, 공개 텍스트, 누적 응답, 질문 목적을 함께 반환.
2. ERROR/SERIOUS: 2차 질문 생성. PASS/OK만 남으면 2차 호출하지 않음.
3. OK에서 학생이 보완 요청: 저장된 1차 validatedResult와 questionIntent를 재사용하여
   2차만 호출. 가짜 학생 답변이나 새 판정 턴을 추가하지 않음.
4. 학생이 실제로 답하면 누적 학생 발화로 다음 판정. 질문 소진 시 2차 생략.

누적 학생 의미는 `effectiveResponse`로 별도 표시한다. 공개 기준 텍스트 `revealedText`와
섞지 않는다. 과거 공개 내용은 `revealedAxisContent`라는 별도 입력으로 전달하고 학생의
독립적인 이해 근거로 사용하지 않는다. 후속에 따라 한 답을 최초부터 알고 있었던 것으로
소급하지 않는다. 실제 근거와 의미 정확성은 모델 판단이므로 코드가 완전히 보장하지 않는다.

주장 기록 확장 `claims-v2`는 1차에서 주장별 현재/수정/철회 상태와 변경 근거를
`claimLedger`로 받는다. 현재 `expressedClaims`는 current 항목에서만 코드가 생성한다.
변경 이력과 원래 학생 발화는 보존한다. 일부 수정으로 다른 미수정 주장을 없애지 않으며,
상태의 의미 판별은 모델 책임이고 코드 검사는 인용 출처·순서·현재 목록 분리를 보장한다.

Structured Output은 축 누락·중복, 축 상태/공개 상태 충돌, 숨겨야 할 텍스트 공개,
근거 없는 공개, 대상 우선순위를 검증한다. 기존 축 인용·상태 전이 계약과 원출력 감사도 유지한다.
계약을 검사한다고 OK/SERIOUS 경계나 공개 텍스트의 의미 정확성이 검증된 것은 아니다.

## 진행·저장·문제 연결

- 미통과에서 진행을 선택하면 문단 종료 상태는 SKIPPED, 학생 판정·누적 응답은 그대로 유지한다.
- 이미 3회 질문 뒤 UNRESOLVED가 된 문단은 그 상태를 유지하고 진행 사실만 따로 기록한다.
- PASS는 이해 확인, SKIPPED는 진행 선택이며 서로 바꾸거나 합산하지 않는다.
- 각 문단이 PASS 또는 명시적인 진행 선택으로 마무리되면 연결 문항을 연다. 단순 화면 탐색은
  명시적 진행 선택으로 취급하지 않는다.
- `.omc/logs/dialogue-experiment/sessions.jsonl`: 종료된 문단의 기존 발화·판정·질문·상태.
  선택적 질문의 실제 호출은 `turns[].questionCall`에 별도 기록한다. 비용 집계는 기존
  `call`과 `questionCall`을 함께 읽어야 하며 같은 게이트 비용을 중복 계산하지 않는다.
- `.omc/logs/dialogue-experiment/progression.jsonl`: 학습 세션/문단 세션 ID, 진행 선택,
  당시 판정과 종료 상태. 문제 handoff에도 `STUDENT_CONTINUED`와 SKIPPED를 보존한다.
- 응답/질문 실패 시 UI 초안을 지우지 않고 해당 제출을 재시도할 수 있다. 처리 중 중복 제출과
  문단 이동은 차단한다. 서버 프로세스 재시작 후 진행 중 세션 복원은 이번 범위가 아니다.

## 버전과 호환성

- 학생용 파이프라인 기본값: `axis-dialogue-selective-v4`.
- 1차: `central-story-gate-prompt-v4-claims-v2` / `central-story-gate-openai-v8` (현재 주장·오류 구절 기록; 실모델 미검증).
- 2차: `dialogue-selective-feedback-prompt-v4-guide-v1` / `dialogue-selective-feedback-openai-v3` (현재 SERIOUS 원문 안내 추가).
- 합성 기록 스키마: 안내 포함 `axis-dialogue-selective-openai-v7`; 안내 없는 현재 주장·오류 인용 기록 v6 및 구 기록 호환. 과거 실험은 안내를 꺼 원 계약을 유지한다.
- questionIntent 계약은 V3.1 후보에서 계승하되 V4 목적에 맞춰 사용한다. V3.1의 의미 성능이
  검증·승격됐다는 뜻이 아니며 V4는 별도 정책/실험 대상이다.
- 저수준 게이트/피드백 클래스의 무옵션 생성자는 기존 V3 호환용이다. 학생용 TwoStage는
  명시적으로 V4를 선택한다. 과거 CLI 세 개는 V3를 명시해 기존 재생 조건을 보존한다.
- 기존 snapshot/handoff는 새 필드가 없어도 읽을 수 있다. handoff v1의 선택 필드를
  확장하고 outcome에 SKIPPED를 추가했다. 문제 풀이 프롬프트 V3는 바꾸지 않았다.
- 새 1차는 errorClaims로 현재 오류 구절·출처·응답 번호·current 주장 참조를 별도 지정한다.
  코드가 출처·현재 여부·distorted 축과의 일치를 검사하고, 실패하면 기존 계약 재시도를 사용한다.
  snapshot은 `evidenceScope: student_error_quote`로 저장하고 2차에는 대상 축 오류를 전달한다.
  옛 출력에 지정 인용이 없으면 `evidence: null`·`evidenceScope: axis_context`와 axisEvidence를
  유지한다. 축 첫 근거를 오류 인용으로 삼거나 옛 기록을 소급 보충하지 않는다.
  실제 모델이 선택한 구절의 의미적 오류 여부는 별도 검증 대상이다.

## 구현 근거와 검증 경계

2026-09-20 개인 워크벤치는 개발자 `/dialogue/dev` 3단·맵, 학생 `/dialogue` 2단·진행 서랍으로
구분한다. `CSAT_DEVELOPER_MODE=1`일 때만 골드·검사 API를 활성화하나 인증 수단은 아니다.
맵 이동을 완료나 초기화로 간주하지 않는다. 실제 존재하는 지문 단위 문항 연결만 표시한다.

현재 SERIOUS 질문에 한해 2차가 원문 위치 후보를 반환하고 코드가 정확 인용·등장 순번을 검증한다.
잘못된 인용은 표시만 생략하며 판정이나 정상 질문을 차단하지 않는다. 원문 안내는 새 통과 조건이
아니며 `shownSourceGuides`로 학생 발화와 분리해 기록한다. 위치의 의미 적합성은 아직 실모델로
검증하지 않았다. [구현 보고](./experiments/dialogue-workbench-2026-09-20/REPORT.md)에 화면·검증·운영 한계를 기록한다.

- `packages/pipeline/src/dialogue-experiment/{gate,selective-feedback,two-stage-evaluator,session,schema}.ts`
- `packages/pipeline/src/learning-session/handoff.ts`
- `packages/app/src/server/dialogue.ts`, `packages/app/src/client/DialogueApp.tsx`
- `packages/pipeline/src/dialogue-experiment/optional-revision-v4.test.ts`
- `packages/app/src/server/dialogue.test.ts`, `packages/app/e2e/dialogue-optional-revision.spec.ts`

구체적인 실행 결과는 `memory/checkpoints/2026-09-19-paragraph-v4-implemented.md`에 기록한다.
모의 판정 테스트는 UI/제어 흐름 검증이며 실제 학생 응답의 의미 판정·사용성 개선을 입증하지 않는다.
다음 검증 대상은 실제 짧은 응답의 OK/SERIOUS 경계, 공개 텍스트의 근거 범위, 오류 건너뛰기 경험이다.
