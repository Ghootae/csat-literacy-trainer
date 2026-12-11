# UNCOMMITTED-2026-12-11 — 남은 미커밋 파일 분류 (보고만, 커밋하지 않음)

기준: 커밋 `1da3f669`(.gitignore 찌꺼기 무시) 푸시 직후, 브랜치 experiment/problem-solving-mvp.
`git status --porcelain` 은 새 폴더를 한 줄로 접어 304줄이다. 폴더를 펼치면(`-uall`) **5,955개 파일**이다(수정 44 + 새 파일 5,911).
.gitignore 반영 뒤라 `.omc/`·`cost-reserved.json`·`codex.lock`·`__pycache__/` 는 이미 빠졌다.

## 한눈에

| 묶음 | 파일 수 | 대표 경로 5개 | 가장 최근 수정 |
|---|---|---|---|
| A. packages/ 코드·테스트 | 21 (수정 17 + 새 4) | `packages/app/src/client/DiagnosticApp.tsx`, `.../diagnostic/FeedbackScreen.tsx`, `.../diagnostic/ResultSolve.tsx`, `packages/app/src/server/diagnostic/controller.ts`, `.../http.ts` | 2026-11-26 |
| B. AGENTS.md, memory/ | 14 (수정 4 + 새 10) | `AGENTS.md`, `memory/CURRENT_STATE.md`, `memory/WORK_TREE.md`, `memory/OPEN_QUESTIONS.md`, `memory/checkpoints/2026-12-06-jt13-v5.md` | 2026-12-10 |
| C-고친 문서 | 23 | `docs/WORKSTREAM-STATE.md`, `docs/handoffs/WORKING-RULES.md`, `docs/handoffs/ROADMAP-generation.md`, `docs/handoffs/strategy/twin-gen/jt24/VERDICT-jt24.md`, `docs/experiments/set-pattern-2026-11-18/READ-jt2-ghootae.md` | 2026-12-11 |
| C-새 문서 | 5,895 | `docs/PARAGRAPH-GOLD-OPERATIONAL-BASELINE-2026-09-04.md`, `docs/STUDENT-STATE-MODEL-V1.md`, `docs/handoffs/2026-11-26-wrong-card-handoff.md`, `docs/experiments/axis-candidate-jev-five-passages-2026-10-02/…`, `docs/experiments/v5-repair-test-2026-10-10/…` | 2026-12-11 |
| D. 그 밖 | 2 | `node`(0바이트 파일), `test-results/.last-run.json` | 2026-11-19 |

## A. packages/ (진단 화면·서버)
- 고친 줄: 17개 파일, +153 / −62 (`git diff --stat`). 새 파일 4개는 빌드 결과(`packages/app/dist-client/index.html`, 같은 폴더 assets 2개)와 `packages/app/test-results/.last-run.json` 이다.
- 관련 테스트(파일 이름만, 돌리지 않음): `packages/app/e2e/diagnostic-wrong-card-answer-button.spec.ts`(수정됨), `packages/app/src/client/diagnostic/wrong-card-view.test.ts`(수정됨), `packages/app/src/server/diagnostic/controller.test.ts`(수정됨), `packages/app/src/server/diagnostic/http.test.ts`(수정됨).
- 출처 짐작: 2026-11-26 커밋 기록 "오답 카드 정답 해설 버튼: 읽기 전용 문항 화면 이동·결과로 돌아가기…"(5b896e1e)와 같은 작업의 이어진 수정으로 보인다. 짐작이다. 수정 파일 이름(오답 카드 버튼 e2e·wrong-card-view)과 handoff `docs/handoffs/2026-11-26-wrong-card-handoff.md`·`CLI-wrong-card-review-buttons*.md` 가 근거다.
- 빌드 결과(`dist-client`)·`test-results` 는 .gitignore 에 없다(커밋 대상인지 판단 필요).

## B. AGENTS.md, memory/
- 고친 것 4개: `AGENTS.md`, `memory/CURRENT_STATE.md`, `memory/OPEN_QUESTIONS.md`, `memory/WORK_TREE.md`. (memory 세 파일 + docs 고친 문서 합쳐 412 줄 추가 / 64 줄 삭제, 27개 파일.)
- 새 체크포인트 10개: `memory/checkpoints/2026-10-23-luna-self-misread-reminder-handoff.md` ~ `2026-12-06-jt13-v5.md`(진단 피드백 검토, jt9~jt13 작업).
- 출처 짐작: 12월 쌍둥이(jt9~jt13) 작업과 11월 진단 검토 작업의 기록이 커밋되지 않고 쌓인 것으로 보인다. 짐작이다(파일 이름과 날짜 근거).
- 참고: AGENTS.md 의 끝 절차("결정 기록·체크포인트·`node scripts/validate-memory.mjs`")는 이번 작업에서 돌리지 않았다.

## C. docs/
- **고친 문서 23개:** 8~11월 문서 몇 개, `docs/handoffs/` 규칙·템플릿(`WORKING-RULES.md`, `TEMPLATE.md`, `ROADMAP-generation.md`), set-pattern READ 파일 6개, jt14 `codex-runs.log`. 그중 `docs/handoffs/strategy/twin-gen/jt23e/VERDICT-jt23e.md` 와 `.../jt24/VERDICT-jt24.md` 두 개는 방금 커밋(755afd82) 뒤에 수정된 것이다.
- **새 문서 5,895개**(폴더별 큰 것): set-pattern-2026-11-18 1,567 / axis-candidate-jev-five-passages 688 / v5-repair-test 526 / central-story-two-stage-v2 230 / central-story-two-stage 223 / axis-auto-merge-audit 217 / axis-audit-v3 136 / axis-candidate-jev-eight 136 / axis-audit-v2 135 / axis-candidate-jev-mrna-passage 108 / examiner-strategy 103 … 10월 실험 폴더가 대부분이다. 총 docs/experiments 용량 1.0G.
- 새 문서 중 `docs/*.md` 정책 문서 13개(PARAGRAPH-*, STUDENT-STATE-*, PROBLEM-*), `docs/handoffs/` 48개(PNG 포함), PDF 하나(`docs/EBS _ 인공지능 DANCHOO+.pdf`). `docs/handoffs/CLI-uncommitted-inventory.md` 자체도 아직 미커밋이다.
- 출처 짐작: 2026-09~10월 실험 폴더(axis·central-story·v5-repair 등)는 그때 실험 산출물이 한 번도 커밋되지 않은 것으로 보인다(`git ls-files` 가 두 폴더 모두 0). 짐작이다. set-pattern-2026-11-18 의 새 파일 1,567개는 jt 실험 중 커밋에서 빠진 것으로 보인다.
- 주의: PDF(EBS)는 저작권 자료일 수 있고, 새 파일 5,895개 중 어떤 것이 커밋 대상인지는 사람 판단이 필요하다.

## D. 그 밖
- `node`: 0바이트 파일(2026-10-06). 실수로 생긴 파일로 보이나 짐작이다.
- `test-results/.last-run.json`: 2026-11-19 플레이라이트 결과(최상위 폴더). A 의 `packages/app/test-results/` 와 같은 종류.

## 다음 판단에 필요한 것 (제안, 실행하지 않음)
1. A + B 일부(오답 카드 작업): 테스트를 돌려 통과를 보고 그 작업 단위로 따로 커밋하는 것이 되돌리기 쉽다.
2. 10월 실험 폴더 대량 새 파일: 커밋 대상인지(저장소 용량 1.0G, 일부는 저작권 자료일 수 있음) 판단이 먼저다.
3. 빌드 결과·`test-results`·`node` 는 .gitignore 후보다.
