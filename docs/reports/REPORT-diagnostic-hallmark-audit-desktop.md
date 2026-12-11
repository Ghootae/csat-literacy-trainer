# 진단평가 UI hallmark 점검 — Desktop 보고서 (2026-11-11)

웹 에이전트와 논의하기 위한 기록. 측정과 해석을 나눈다. 코드는 바꾸지 않았다(hallmark `audit`는 보고만 한다).

## 1. 실행 조건

- 기준 커밋: `556b75f5` (D-0228까지 반영), 브랜치 `experiment/problem-solving-mvp`, 커밋하지 않은 변경은 `memory/`·`docs/` 위주로 진단 UI 코드와 무관.
- 스킬: hallmark v2.0.0 (`~/.agents/skills/hallmark`, 출처 GitHub `Nutlope/hallmark`). 범위 판정: 앱 화면(`flow.md` § App screens). 그래서 히어로·사진·섹션 수 규칙은 빠진다.
- 정적 검사: `node ~/.agents/skills/hallmark/scripts/sloplint.mjs packages/app/src/client/diagnostic packages/app/src/client/DiagnosticApp.tsx --scope app --genre modern-minimal`. 프로젝트에 `.hallmark/`를 만들지 않으려고 스크래치 폴더에서 실행했다.
- 화면 캡처: 렌더 검사(`--render`)는 시작 화면만 열 수 있어서, 기존 e2e `packages/app/e2e/diagnostic-flow.spec.ts`를 `DIAGNOSTIC_SCREENSHOT_DIR`를 지정해 다시 돌렸다. 가짜 평가기만 쓰므로 외부 전송은 없다. 2개 통과, 19장(1280px 데스크톱, 결과 화면은 390px 휴대폰도). 캡처는 세션 임시 폴더에 있어 지워질 수 있다. 같은 명령으로 다시 만들 수 있다.
  `DIAGNOSTIC_SCREENSHOT_DIR=<폴더> CSAT_API_PORT=5584 PLAYWRIGHT_CLIENT_PORT=5583 npx playwright test packages/app/e2e/diagnostic-flow.spec.ts`
- 빠진 단계: `gates.md` § 5의 판정 관문 전체 목록은 읽지 않았다. 판정 항목은 SKILL.md의 바닥 규칙 16개와 앱 화면 규칙으로 캡처를 보고 매겼다.

## 2. 측정: 정적 검사 건수

| 등급 | 관문 | 건수 | 내용 |
|---|---|---|---|
| FAIL | 48 | 79 | 토큰 밖 색·글꼴 직접값. 21건은 개발자 지도(`.diag-dev*`, 학생 화면 아님) |
| FAIL | 20 | 1 | CSS 첫 줄 hallmark 표식 없음 (hallmark 자체 관례, 이 프로젝트엔 의미 없음) |
| FAIL | 39a | 1 | 꺼진 버튼을 흐림만으로 표시, `diagnostic.css:98` |
| REFLEX | 24b | 33 | 4px 간격 체계 밖 값(6·10·14·18px 등) |
| REFLEX | 26b | 1 | `:active` 상태 없음 |
| WARN | F3 | 1 | 제목에 `text-wrap: balance` 없음 |
| WARN | F6 | 1 | 큰 숫자에 `tabular-nums` 없음, `diagnostic.css:30` |
| WARN | 28a | 1 | 첫 이미지 지연 로딩, `QuestionPanes.tsx:17` |

토큰 주의: `--diag-*` 토큰은 `:root`가 아닌 `.diag-page`에 선언돼 있어(`diagnostic.css:2`) 토큰 정의 자체도 FAIL로 셌다. 실제 문제는 토큰을 두고도 쓰지 않은 직접값(`#45454b` 4곳, `#fff` 9곳 등)이다.

통과 확인: `:focus-visible`이 있고(`diagnostic.css:130`), `transition: all`과 크기 애니메이션은 없다.

## 3. 측정: 화면에서 본 것 (캡처 근거)

| ID | 내용 | 캡처 | 근거 위치 | 관련 규칙 |
|---|---|---|---|---|
| A | 두 벌의 시각 체계. 시작·지문 결과·최종 결과는 파랑 강조(`#2a4fcc`)에 흰 카드, 요약·답 입력·검토 작업대는 초록(`#2f5f4f` 계열). 주요 버튼 모양이 넷이다: 시작하기(파랑), 요약 마치고 문제 풀기(진초록), 다음 문단(진회청), 제출(작은 진초록) | 01, 02, 03e, 04 | `diagnostic.css:1` 주석, 84–99; 작업대는 공용 `dialogue-workbench.css`·`problem-feedback-workbench.css` | 앱 화면 "강조색은 주요 동작·선택·상태에만", 페이지 불변식(주 버튼 한 모양) |
| B | 한글 단어 중간 줄바꿈: "근/거도"(390 결과), "대/한 철학적"(문항별 행 제목), "주/장은"(선지), "것/은?"(발문) | 08, 07-result, 03e | `diagnostic.css`에 `word-break` 없음. 작업대 지문만 `keep-all`(`dialogue-workbench.css:21`) | 판독성 (hallmark 규칙 밖, 한국어 특유) |
| C | 두 수치를 가운뎃점으로 묶음: "정답률 68% · 78%". 어느 쪽이 화작·언매인지 카드 맨 아래 각주에만 있다. "4등급 · 29%", "걸린 함정 · 방향 뒤집기"도 같은 형식 | 07, 07-result | `ResultView.tsx`, `FeedbackScreen.tsx` 표기 | 바닥 규칙 10 (63) |
| D | 카드 안의 카드: 최종 결과 문항 상세는 흰 카드 안 테두리 카드 안 회색 상자 | 07-result | 결과 화면 펼침 카드 | 바닥 규칙 11 (4) |
| E | 작은 파란 굵은 표제(eyebrow): "이 지문의 문제 풀이 결과", "⊙ 내 위치", "⊙ 문제 풀이 결과" | 04, 07-result | `.diag-label` 계열 | 바닥 규칙 9 (54) |
| F | 꺼진 "다음 지문" 버튼이 옅은 파랑. 흐림만으로 꺼짐을 표시. 위에 "다시 검토할 문제가 2개 남았어" 문구는 있다 | 04, 07 | `diagnostic.css:98` | 39a |
| G | 1280px 답 입력칸에서 버튼 네 개 중 "소거법"이 둘째 줄로 넘어간다. 번호 칸과 입력칸 사이가 크게 비어 있다 | 03e | D-0226·D-0228 입력칸 안 버튼 | 판단 |
| H | 결과를 가린 상태에서 오른쪽에 빈 점선 상자가 5개 있다. 무엇이 들어올지 알려 주는 말이 없다 | 04 | 지문 결과 행 | 앱 화면 "빈 상태는 무엇이 들어올지와 채우는 동작" |
| I | 최종 결과 "근거 없이 낸 정답" 칸의 괄호 설명이 세 줄로 넘쳐 세 칸 높이가 어긋난다. 큰 숫자에 고정폭 숫자 설정이 없다 | 07-result | `diagnostic.css:28–30` | F6, 판단 |

잘된 점(유지 대상):
- 정답·오답을 색, ✓/✕, 글자 세 가지로 함께 표시해 색만으로 구분하지 않는다.
- 지문 결과와 최종 결과는 가장 가능성 높은 등급 하나를 크게 쓰고, 그 아래 확률 곡선과 막대를 둔다(D-0222, D-0225). hallmark가 말하는 "이 도구를 기억하게 하는 하나의 대상"에 해당한다.
- 작업대의 지문·발문·답 세 칸 배치는 시험지를 펴 놓은 모양이라 익숙하다.
- 수치는 모두 실제 자료(메가스터디 정답률, 진단 확률)이고 지어낸 수치가 없다.

## 4. 해석

- 학생 체감이 큰 순서: B(단어 중간 줄바꿈) > C(두 수치의 뜻이 각주에만) > A(화면마다 다른 색과 버튼) > G·H·I(배치 다듬기) > F·D·E > 정적 검사의 토큰·간격 항목(학생에게 안 보이고 유지보수 문제).
- 깊이 판단: B·C·F·H·I와 토큰 정리는 다듬기(polish)로 충분하다. A는 재단장(restyle)이 필요하다. 작업대 CSS는 문단 요약 대화·문제 피드백 앱과 공용이라, 진단만 바꾸면 `.diag-workbench` 보정이 더 늘고 전역으로 바꾸면 다른 앱이 함께 바뀐다. D·E·G는 확정된 배치 결정(D-0221~D-0228)을 건드릴 수 있어 전면 개편 쪽 판단이다.
- hallmark로 다듬기·재단장을 하면 CSS 첫 줄 표식과 `tokens.css`·`base.css`를 더하는 관례가 따라온다. 이 프로젝트의 기존 CSS 관례와 다르다. 다듬기 항목은 hallmark 없이 프로젝트 방식으로 직접 고치는 편이 더 가볍다.

## 5. 제안

1. 다듬기 묶음을 진단 화면 안에서만 고친다(인계 문서 → executor):
   - B: `.diag-page`와 `.diag-workbench` 아래 문장에 `word-break: keep-all`
   - C: 두 수치에 과목 이름 붙이기, 예 "화작 68% · 언매 78%"
   - F: 꺼진 버튼을 채움·글자색·커서 세 가지로 표시
   - H: 빈 점선 상자에 안내 문구
   - I: 고정폭 숫자, 넘치는 설명 줄이기
   - 토큰: 직접값을 기존 `--diag-*` 토큰으로 바꾸기
2. A(색과 버튼 통일)는 공용 작업대에 영향을 주므로 별도 결정 기록과 함께 판단한다.

## 6. 열린 질문

- 진단평가 강조색을 파랑과 초록 중 하나로 통일할 것인가? 통일한다면 공용 작업대까지 바꿀 것인가?
- C의 "화작·언매" 표기: 과목명을 수치 바로 옆에 붙일 것인가, 화면 위에서 과목을 한 번 고르게 할 것인가?
- G: 입력칸 안 버튼 네 개(D-0228)를 1280px에서 한 줄에 둘 것인가?

## 7. 파일

- 정적 검사 원문·캡처: 세션 임시 폴더(지워질 수 있음, 1절 명령으로 다시 만들 수 있음).
- 대상 코드: `packages/app/src/client/diagnostic/`, `packages/app/src/client/DiagnosticApp.tsx`, 공용 `packages/app/src/client/dialogue-workbench.css`, `problem-feedback-workbench.css`.
