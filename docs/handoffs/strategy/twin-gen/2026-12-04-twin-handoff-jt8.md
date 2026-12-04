# 인계서: 쌍둥이 문제 생성, jt7 판정 뒤 (2026-12-04 오후 4시)

다른 계정·새 스레드가 이 문서 하나로 이어서 일할 수 있게 적었다. 경로는 모두 Mac 저장소 `/Users/mac/Projects/csat-literacy-problem-solving-mvp/` 기준. 프로젝트 파일 `/mnt/project-files/handoffs/...` = Mac `docs/handoffs/...`(같은 경로). 실험 결과는 Mac `docs/experiments/set-pattern-2026-11-18/` 에만 있다(작업 브랜치 experiment/problem-solving-mvp). 기출 DB는 Mac `/Users/mac/Projects/suneung_db/output/passages/*.json`.
이전 인계서: `strategy/twin-gen/2026-12-04-twin-handoff-jt7.md`(jt7 직전까지 전체 흐름).

## 1. 목적 (Ghootae)
- 좋은 문항 하나가 아니라 **API로 품질 있는 쌍둥이 지문 + 고난도 〈보기〉 문항을 만드는 일반 규칙·절차**를 찾는 일. 설계도까지 API.
- 판정은 Ghootae 읽기가 주, 채점기는 쓰지 않는다.

## 2. 지금까지 결과
| 회차 | 내용 | 결과 |
|---|---|---|
| jt3·jt4b·jt4c·jt6 | 노자 16(인문)·공시 12(법) | API 설계도로 손 수준 |
| jt5 | 약물 19(과학 계산형) 설계도부터 API | 빗물 저류조 판 원본 근접, 지문만 어려움 |
| jt5b | 지문만 표현 규칙 E로 다시 쓰기 | "읽기에 훨씬 편함" → 규칙 E-1~E-16 |
| **jt7** | 세 기출 새 주제 한 판씩, API 설계도 + 개요 먼저 + 규칙 E, $2.28 | **공시 12 원본 근접 / 약물 19 쓸 만함 / 노자 16 안 됨** |

jt7 자세한 판정·원인: `strategy/twin-gen/jt7/VERDICT.md` (꼭 먼저 읽기).
- 노자 16 안 됨 = 의도 정답 ⑤ 말고 ①(테이트 결말 수긍)도 이의 가능. 〈보기〉의 유보·원칙 문장("모든 비극에 요구하지는 않았다", "나중에 보탠 말을 가려야", "다른 무대에 그대로 요구하면")이 ①을 반대로 당김. 구조 대조(7b)가 초고·고친 판 둘 다 실패했는데 절차가 멈추지 않았고, 풀이 점검은 '정답 하나 고르기'만 해서 시비를 못 잡음.
- 약물 19 걸린 곳 = 소재(틀 대고 물감 칠하기)가 이름 없는 활동. 기출 과학 43편 제목 전부 이름 붙은 현상·장치·기술·과정 → `jt7/CHECK-topic-naming-gichul.md`, 규칙 후보 T-1.
- 셈법대로 **절차 고정(PROCEDURE-twin-v2)은 보류.**

## 3. 다음 할 일 (Ghootae 결정 아직 안 받음)
웹 추천안 = **jt8: 고친 것 넣고 노자 16·약물 19만 새 주제로 다시 한 판씩** (공시 12는 통과했으니 뺌). 추정 약 $1.6, 상한 $3. 세션 하나 병렬 규칙대로.
넣을 것 다섯(`jt7/VERDICT.md` "고칠 것"):
1. 7b 문: 초고·고친 판 모두 구조 실패면 쓰기부터 한 번만 다시, 그래도 실패면 멈추고 보고.
2. 시비 점검(코덱스 새 세션): 정답 아닌 네 선지마다 지문·〈보기〉 근거로 가장 강한 '부적절' 반론을 쓰고 성립 여부 판정. 하나라도 성립 → 실패(1과 같은 처리).
3. 〈보기〉 규칙 후보: 유보·단서 문장은 정답·경쟁 선지 판정에만 걸리게. 적절 선지가 쓰는 〈보기〉 문장과 맞부딪히는 다른 〈보기〉 문장이 없는지 문장표로 확인.
4. 소재 규칙 T-1(과학): 이름 붙은 실제 현상·장치·기술·과정만. 주제 출력에 "제목(○○의 원리 꼴)"·"실제로 쓰이는 분야" 칸. 개요 검토에도 묻기.
5. 개요 검토가 "주제를 바꿔야 함"이면 주제 다시 고르기.
- 할 일 순서: Ghootae에게 jt8 진행 여부 묻기(결정 카드: jt8 두 판 재시험 / 고칠 것만 문서로 굳히고 절차 고정 / 노자 16만 재시험) → 정해지면 `CLI-jt7-procedure-lock.md`를 바탕으로 `CLI-jt8-...md` 작성(N16·D19만, 위 1~5 추가, 금지 주제에 jt7 주제 추가) → 돌린 뒤 READ-jt8 읽기 안내 → 판정.
- 둘 다 "쓸 만함" 이상이면 PROCEDURE-twin-v2 작성(설계도 → 주제(T-1) → 개요 → 검토 → 수정 → 쓰기(E) → 점검(7b 문·시비 점검) → 표현 수정 → 읽기 점검).

## 4. 규칙 문서
- `strategy/twin-gen/RULES-joint-twin-v1.md`: 2절 R1~R9, 7절 개요 먼저, 8절 정답 짜임 묶기(8-1~8-13; 8-13 = 미끼는 겹마다 따로).
- `strategy/twin-gen/jt5b/RULES-E-readability.md`: **지문 표현 규칙 E-1~E-16**(생성 프롬프트에 그대로 넣는 판). 핵심: 생소한 전문어는 풀어 쓰거나 빼기, 사슬 값만 지문 정의 용어, 선지에도 흐름에도 필요 없는 전문 디테일 삭제, 모형은 실제 대상 먼저, 새 대상은 소개 먼저, 길이·폭은 무엇의 것인지, 일반 사실과 가정 상황 분리("다음 상황을 가정해 보자"), "~하면 ~한다"엔 고정 조건 밝히기, 〈보기〉 표 유형 칸엔 겉모양 이름만. 점검 출력 = 용어표·문장표.
- 읽기 중 지적 원문: `strategy/twin-gen/jt5/NOTES-ghootae-review-jt5.md`.
- 과학 사슬 규칙: `docs/handoffs/hard-review/RULES-chain-draft.md` 2절(CH1~CH10).
- 아직 RULES-joint-twin-v1 에 E를 정식으로 합치지 않았다. jt7 결과 뒤 PROCEDURE-twin-v2 쓸 때 합친다.

## 5. Ghootae 작업 규칙 (꼭 지킬 것)
- **문항 검토·읽기 파일엔 각 문항 바로 밑에 정답·경쟁 선지(명시된 경우만)·해설(계산·선지별 판정)을 붙인다**(12-04 일반 규칙). 블라인드는 "어느 판이 어느 조건인지"만 숨기고, 키는 Ghootae 판정 뒤에 연다. 코덱스 수치도 판정 뒤에 공개(선입견 방지).
- 한 단위 작업이 끝날 때마다 `docs/handoffs/ROADMAP-generation.md`(Mac 원본, 프로젝트 사본) 갱신 → 바뀐 줄을 답글에 적고 파일 첨부. 문체는 최대한 쉽게, 용어·버전 번호 빼기.
- 결과 문서는 .md, project-files와 Mac 같은 경로 둘 다 저장(커밋은 CLI가).
- CLI 지시문: 한 줄 "docs/.../CLI-xxx.md 를 읽고 코드 블록 안의 지시를 그대로 실행해", 추정 비용·상한 명시, 최소 실행 기본, 뒤에 무엇을·어떻게·왜 쉽게 설명. 지시문 안에 "붙여 넣는 것이 API·codex·커밋·푸시 승인"을 적는다.
- **여러 케이스(지문·판)에 같은 규칙을 돌리는 CLI 지시문은 세션 하나에서 스크립트 병렬로**(12-04 일반 규칙): 케이스마다 run 스크립트를 백그라운드로 동시에(API 호출 병렬), codex 점검은 잠금 파일로 한 번에 하나씩(429 방지), 비용은 공유 기록 파일 하나에 합산해 상한 넘으면 모두 멈춤, 보고서·읽기 묶음·커밋은 다 끝난 뒤 한 번. CLI 세션 여러 개·서브 에이전트·워크트리는 쓰지 않는다.
- 번호만으로 부르지 말고 괄호에 내용(예: "①(속성 추정)").
- 생성 기본 gpt-6.2-sol, 개요 검토 gpt-6.1-sol, 점검 codex(무료, 한 번에 한 세션·새 세션, 429면 쉬고 재시도).
- 판정은 Ghootae, 전달은 자동. 판정 한 회마다 멈춰 결과·선택지.

## 6. 그 밖에 열린 것
- 8-13(미끼 겹) 목록에 과학용 겹 보탤지: PROCEDURE 쓸 때 결정. 근거 `strategy/twin-gen/jt5/CHECK-bait-layers-api-vs-hand.md`.
- 기출 DB 카테고리 없는 55편은 소재 검토에서 안 봄(필요하면 제목만 훑기).
- jt7 산출물·jt7 웹 문서(VERDICT, CHECK-topic-naming)는 아직 커밋 안 됨 → 다음 CLI 지시문 커밋 목록에 넣기.
- 수학 확장은 별도 스레드("문항 분해 방식을 수학으로 넓히기").

## 7. 주요 파일
- 지시문: `strategy/twin-gen/CLI-jt7-procedure-lock.md`(jt8 바탕), `CLI-jt5-drug19-science-chain.md`, `CLI-jt5b-readability-rewrite.md`
- 판정: `strategy/twin-gen/jt7/VERDICT.md`, `jt7/CHECK-topic-naming-gichul.md`, `jt5/VERDICT.md`, `jt5b/VERDICT.md`, `jt6/VERDICT.md`
- jt7 결과 사본: `strategy/twin-gen/jt7/READ-jt7-ghootae.md`, `REPORT-jt7.md`, `REPORT-jt7-human.md` (원본은 Mac `docs/experiments/set-pattern-2026-11-18/`)
- 노자 16 진단에 쓴 코덱스 출력: Mac `docs/experiments/set-pattern-2026-11-18/jt7/N16/struct-check*.md`, `final-solve.md`, `outline-review.md`
