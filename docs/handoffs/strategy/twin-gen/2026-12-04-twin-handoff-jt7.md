# 인계서: 쌍둥이 문제 생성, 절차 고정 시험(jt7) 직전 (2026-12-04 낮 12시 45분)

다른 계정·새 스레드가 이 문서 하나로 이어서 일할 수 있게 적었다. 경로는 모두 Mac 저장소 `/Users/mac/Projects/csat-literacy-problem-solving-mvp/` 기준. 프로젝트 파일 `/mnt/project-files/handoffs/...` = Mac `docs/handoffs/...`(같은 경로). 실험 결과는 Mac `docs/experiments/set-pattern-2026-11-18/` 에만 있다(작업 브랜치 experiment/problem-solving-mvp).

## 1. 목적 (Ghootae)
- 좋은 문항 하나가 아니라 **API로 품질 있는 쌍둥이 지문 + 고난도 〈보기〉 문항을 만드는 일반 규칙·절차**를 찾는 일.
- 설계도까지 API가 써야 한다("API 설계도가 안 되면 그만둬야").
- 판정은 Ghootae 읽기가 주, 채점기는 쓰지 않는다(이 수준을 못 가림).

## 2. 지금까지 결과 (한눈에)
| 회차 | 내용 | 결과 | 문서 |
|---|---|---|---|
| jt3 | 노자 16(인문) 정답 짜임 묶기 | API 판이 손 판 수준 | twin-gen/jt3/VERDICT.md |
| jt4b·jt4c | 공시 12(법) | 사기 취소 판·〈보기〉 6문장 판 1등 | twin-gen/jt4c/VERDICT.md |
| jt6 | API 설계도 vs 손 설계도(노자·공시, 생성 없음) | API 설계도 충분, 미끼 겹 하나만 손이 깊음 → 규칙 8-13 | twin-gen/jt6/VERDICT.md |
| jt5 | 약물 19(과학 계산형), 설계도부터 API, 두 판 | **나(환경, 빗물 저류조) 원본 근접.** 문항 짜임 OK, 지문 너무 어려움 | twin-gen/jt5/VERDICT.md |
| jt5b | 나 지문만 일반 표현 규칙 E로 다시 쓰기(문항 고정, $0.115) | 고친 판 "읽기에 훨씬 편함", 문항 그대로 | twin-gen/jt5b/VERDICT.md |

→ **인문·법·과학 세 유형 모두 API 설계도로 문항 짜임이 원본 수준. 지문 읽기는 규칙 E로 고쳐짐.**

## 3. 지금 할 일: jt7 (Ghootae가 CLI에서 돌릴 차례)
```
docs/handoffs/strategy/twin-gen/CLI-jt7-procedure-lock.md 를 읽고 코드 블록 안의 지시를 그대로 실행해
```
- 무엇: 노자 16·공시 12·약물 19 기출마다 **새 주제 쌍둥이 한 판씩**. 기존 API 설계도(노자·공시 = jt6, 약물 = jt5) + 개요 먼저 절차(jt5 2~9단계) + 읽기 규칙 E 16줄. 끝에 코드 점검(길이·각주·용어표·표 유형 칸) + 코덱스 읽기 걸림 검사(원본 대비).
- 비용 약 $1.9, 상한 $3.
- 결과: `docs/experiments/set-pattern-2026-11-18/READ-jt7-ghootae.md`(판마다 원본 → 새 쌍둥이, 문항마다 정답·경쟁 선지·해설), `REPORT-jt7.md`, `REPORT-jt7-human.md`, `jt7/`.
- 미리 정한 셈법: 세 판 모두 Ghootae가 "쓸 만함" 이상 → **절차 고정, 웹이 PROCEDURE-twin-v2 문서 작성**(설계도 → 개요 → 검토 → 수정 → 쓰기 → 점검 → 표현 수정 → 읽기 점검, 규칙 8절 + E 포함). 하나라도 "안 됨" → 그 유형에서 어느 단계(설계도/개요/쓰기/표현)에서 갈렸는지 찾기.
- 새 스레드 첫 일: Ghootae가 "돌렸어" 하면 Mac에서 REPORT·READ 가져와 READ 파일 안내 → Ghootae 판정 받기 → VERDICT·로드맵 갱신.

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
- 8-13(미끼 겹) 목록에 과학용 겹(표 겉 순서 반대 / 선지 낱말이 지문 그대로 / 중간값 하나만 따라가면 반대)을 보탤지: jt7 뒤 PROCEDURE 쓸 때 결정. 근거 `strategy/twin-gen/jt5/CHECK-bait-layers-api-vs-hand.md`.
- 가(물리, 오목렌즈) 판은 지문 고치기를 안 했다(필요하면 jt5b 지시문을 C1로 바꿔 $0.12).
- 수학 확장 논의는 별도 스레드("문항 분해 방식을 수학으로 넓히기"), `strategy/math-extend/`.

## 7. 지난 이틀 주요 파일
- 지시문: `strategy/twin-gen/CLI-jt5-drug19-science-chain.md`, `CLI-jt5b-readability-rewrite.md`, `CLI-jt6-api-blueprint-gongsi-noja.md`(+jt6a), `CLI-jt7-procedure-lock.md`
- 판정: `strategy/twin-gen/jt5/VERDICT.md`, `jt5b/VERDICT.md`, `jt6/VERDICT.md`
- 읽기 묶음: `strategy/twin-gen/jt5/READ-jt5-ghootae.md`(정답·해설 포함판), `jt5b/READ-jt5b-ghootae.md`
- 이전 인계서: `strategy/twin-gen/2026-12-03-twin-handoff-jt6.md`
