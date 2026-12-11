# 인계: 중심 이야기 두 단계 생성 v2 — 구현과 사전 검증

- 날짜: 2026-10-07
- 작성: Claude
- 실행: Codex
- 관련 결정: `memory/decisions/D-0097-central-story-two-stage-v2.md`, `memory/decisions/D-0095-central-story-two-stage-generation.md`, `memory/decisions/D-0092-claude-codex-work-division.md`
- 선행 인계: `docs/handoffs/2026-10-07-central-story-two-stage-generation.md`(v1). v1 구현의 관례·계약을 그대로 따른다.

## 목표

- v1과 같은 25문단·같은 2단계 지침으로 두 단계 생성 v2를 실행할 준비가 된다. 바뀌는 것은 1단계 지침, 1단계 출력 스키마, 1단계 계약 검사뿐이다.
- `prepare`는 API 호출 없이 입력 동결, 요청 생성, 계약 자기 검사를 마친다. `run`은 별도 전송 승인 기록 없이는 실행되지 않는다.
- **이번 작업의 OpenAI API 호출은 0회다.**

## 범위 밖

- API 호출(`run` 실행)
- v1 산출물 변경: `docs/experiments/central-story-two-stage-2026-10-07/` 전체, `scripts/test-central-story-two-stage.mjs`
- 운영 골드, 원본 골드, UI, 서버, 다른 실험 폴더와 스크립트, `memory/`
- 2단계 지침과 2단계 계약 변경
- 커밋, git 상태 변경, `packages/pipeline` 재빌드

## 손댈 파일과 계약

### 수정: `scripts/lib/central-story-two-stage-contract.mjs` (+ `.test.mjs`)

v1 동작은 바꾸지 않는다. v1의 `Stage1`·`validateStage1`·기존 테스트는 그대로 통과해야 한다. 다음을 **추가**한다.

- `Stage1V2`: v1 `Stage1`에서 `centralStory` 필드를 뺀 스키마. 다른 필드와 제약은 같다.
- `validateStage1V2(input, raw) → string[]`: v1 `validateStage1`과 같은 검사를 하되 다음만 다르다.
  1. 출력에 `centralStory`가 없으므로 'centralStory 불일치' 검사는 하지 않는다. 덧붙이기 검사와 '보충 없음이면 동일' 검사는 입력의 `centralStory`를 기준으로 그대로 한다.
  2. **신규 검사:** 각 `additions[].sourceQuote`는 CONNECTIVE가 아닌 문장(설명 단위에 배정된 문장)의 텍스트 가운데 적어도 하나에 포함되어야 한다. 비교는 v1과 같은 공백 정규화다. CONNECTIVE 문장에만 들어 있으면 위반('CONNECTIVE 문장 내용 보충')이다.
- `minimumAxes`, `stage2InputFor`는 v2 출력에도 그대로 쓸 수 있어야 한다(`paragraphFunction`, `explanationUnits`, `revisedCentralStory`, `paragraphId`만 사용).
- 테스트 추가(최소): v2 정상 통과, CONNECTIVE 문장만 근거로 한 보충은 위반, 설명 단위 문장 근거는 통과, `centralStory` 필드가 없어도 덧붙이기·삭제 검사가 작동, v1 테스트 무변경 통과.

### 신규: `scripts/test-central-story-two-stage-v2.mjs`

v1 스크립트(`scripts/test-central-story-two-stage.mjs`)를 바탕으로 만든다. v1 파일은 수정하지 않는다. v1과 다른 점은 다음과 같다.

- 출력 폴더: `docs/experiments/central-story-two-stage-v2-2026-10-07/`
- **1단계 지침:** 아래 텍스트를 그대로 쓴다. v1 지침에서 세 곳을 바꾼 것이다(보강 절 끝에 두 줄 추가, CONNECTIVE 정의 교체, 출력 절의 centralStory 문구 삭제).
- **1단계 요청:** 지침과 `text.format`(`zodTextFormat(Stage1V2, 'central_story_stage1')`)만 v1과 다르다. 모델, reasoning, service_tier, store, `max_output_tokens: 8000`, 입력 JSON 구조(`paragraphId`, `centralStory`, `sentences`, `passageContext`)는 v1과 같다.
- **1단계 검사:** `validateStage1V2`
- **2단계:** v1과 같다(candidate-2 + 문장 교체 + 최소 축 수 절, `validateStage2`). 2단계 지침 텍스트가 v1 동결본(`docs/experiments/central-story-two-stage-2026-10-07/stage2-prompt.md`)과 바이트 단위로 같은지 prepare에서 확인한다.
- **입력 동결:** v1 `inputs.json`의 25문단 `stage1Input`과 v2 입력이 같은지 prepare에서 확인한다. 같은 원문, 문장 분할, 중심 이야기, 지문 문맥이어야 한다.
- **비교 자료(report 전용, manifest 해시 대상):**
  - 운영 골드 `conditional-meta-v1/{id}.json`
  - v1 결과 `docs/experiments/central-story-two-stage-2026-10-07/{id}--final.json`(없는 3문단은 '실패'로 표시)
  - 사람 판정 두 파일 `docs/experiments/axis-audit-v2-min-two-2026-10-06/HUMAN-REVIEW.md`, `docs/experiments/central-story-two-stage-2026-10-07/HUMAN-REVIEW.md`
- **사람 판정 상수:**

  | 문단 | 판정 |
  |---|---|
  | `surface-tension-laplace-p3` | 1축 적당 |
  | `information-asymmetry-free-marketplace-p2` | 1축 적당 |
  | `gongsun-long-later-mohists-p3` | 경계 |
  | `dopamine-motor-control-p4` | v1 AX1(개관 문장) 잉여 → 1축 적당 |
  | `surface-tension-laplace-p6` | v1 AX2(요약 문장) 잉여 → 1축 적당 |

- **승인 확인:** 번호가 97보다 큰 `D-\d{4}`여야 한다. frontmatter는 `status: accepted`, `scope`는 `central-story-two-stage-v2-`로 시작하고 `transfer`를 포함해야 한다.
- **`summary.json`:** v1 항목에 더해 다음을 넣는다.
  - v1 대비 축 수 변화(문단별 v1→v2)
  - 사람 판정 5문단의 v2 축 수와 판정 일치 여부. '1축 적당'은 v2 축 수 1이면 일치, '경계'는 판정하지 않는다.
  - CONNECTIVE 배정 문장 목록
  - 1축 문단 목록
- **`REVIEW.md`:** v1 구성에 v1 새 축 열을 더해 '운영 골드 / v1 / v2' 순으로 보여 준다. 사람 판정 5문단을 표시한다.
- 그 밖의 실행 정책(동시 처리 3, 재시도 0, 최대 50회, 파일 이름, 오류 문단 재호출 금지, wire 검증, report가 실패해도 멈추지 않음)은 v1과 같다.

### 1단계 지침 v2 (그대로 사용)

```text
당신은 사람이 검토해 확정한 문단의 centralStory를 원문과 대조해, 빠진 핵심 의미만 보충한다. 또한 문단의 기능을 판정하고 원문 문장을 설명 단위에 배정한다.

## 중심 이야기 보강
- centralStory는 이 문단에서 학생이 이해해야 할 핵심 관계를 담은 기준 문서다. 원문을 대조해, 문단의 중심 설명을 성립시키는 핵심 관계·정의·조건·적용 범위가 centralStory에서 빠졌을 때만 보충한다.
- 부수 세부(예시의 세부 수치, 구성 성분, 사례 묘사, 반복 표현)는 보충하지 않는다. 원문의 모든 세부를 넣는 작업이 아니다.
- 기존 centralStory의 문자를 지우거나 바꾸지 않는다. 필요한 위치에 단어·구·문장을 덧붙이는 방식으로만 보충한다. 보충할 것이 없으면 revisedCentralStory는 centralStory와 똑같아야 한다.
- additions에는 덧붙인 각 문자열을 revisedCentralStory에 들어간 그대로 적고(content), 근거가 된 원문 구절을 sentences의 텍스트에서 정확히 인용하며(sourceQuote), 왜 핵심 의미인지 쓴다(reason).
- 다른 문단 내용이나 외부 지식을 넣지 않는다. 원문에 없는 대비·목적·원인·평가를 만들지 않는다.
- CONNECTIVE로 배정한 문장의 내용은 보충하지 않는다.
- 용어의 정의는 그 정의 자체가 문단의 핵심 관계일 때만 보충한다. 설명을 돕기 위한 용어 풀이는 부수 세부다.

## 문단 기능
- passageContext로 지문 전체 흐름을 보고 대상 문단이 지문 전체의 화제를 소개하는 도입 문단(introduction)인지, 앞의 논의를 정리·마무리하는 정리 문단(conclusion)인지, 그 밖의 일반 문단(general)인지 판정한다.
- introduction·conclusion은 그 기능이 분명할 때만 고르고, evidenceQuote에 그 기능을 보여 주는 원문 구절을 한 구절 그대로 인용한다(생략 부호로 잇지 않는다). 확실하지 않으면 uncertain을 true로 한다. 이때는 일반 문단으로 처리된다.

## 설명 단위와 문장 배정
- 문단 안에서 학생이 따로 답해야 할 서로 다른 핵심 질문(무엇의 어떤 관계인가)마다 설명 단위를 만든다(E1, E2, ...). 공통 소재나 서술이 이어진다는 사실만으로 같은 단위로 보지 않는다. 주장과 그 이유·예시·구체화가 같은 관계를 설명하면 같은 단위다.
- sentences의 모든 문장을 순서대로 하나씩 설명 단위나 CONNECTIVE에 배정한다.
- CONNECTIVE는 이 문단에서 학생이 따로 답해야 할 새 관계를 제시하지 않는 문장이다. 다음 네 가지가 해당한다: 뒤 설명의 화제를 예고·도입하는 문장, 다른 문단의 논의로 연결만 하는 문장, 새 관계를 더하지 않고 뒤 설명의 화제·범위만 미리 제시하는 개관 문장, 앞 설명을 다시 정리하거나 결론짓기만 하는 요약 문장.
- 관계·주장·근거·사례 적용·정의를 처음 제시하는 문장은 CONNECTIVE가 아니다. 확실하지 않으면 설명 단위에 배정한다.
- explanationUnits의 summary는 그 단위가 답하는 핵심 질문과 답을 한 문장으로 쓴다.

## 출력
Structured Outputs JSON Schema를 정확히 따른다. paragraphId는 입력 그대로 둔다.
```

## 완료 조건

- [ ] `node --test scripts/lib/central-story-two-stage-contract.test.mjs` 통과(v1 테스트 + v2 테스트)
- [ ] `node --test scripts/lib/*.test.mjs` 전체 통과
- [ ] `node scripts/test-central-story-two-stage-v2.mjs prepare` 성공, API 0회. `preflight-validation.json`에 다음을 기록한다.
  - 25문단 입력이 v1과 같음
  - 1단계 요청 25개가 결정적으로 생성됨
  - v1 요청과 지침·`text.format`만 다름
  - 2단계 지침이 v1 동결본과 바이트 단위로 같음
  - 합성 v2 출력 자기 검사가 25문단 모두 통과
  - CONNECTIVE 문장만 근거로 한 합성 보충이 위반으로 잡힘
- [ ] prepare를 두 번 실행해도 결과가 같다.
- [ ] `run`은 인자 없이, `D-0097`로, 없는 ID로 실행하면 API 호출 전에 거부한다.
- [ ] v1 스크립트 `prepare`가 여전히 통과한다. v1 산출물 해시가 그대로여야 한다.
- [ ] 운영 골드·원본 골드·기존 실험 폴더에 변경이 없다.

## 중단·보고 조건

- 이 문서와 코드·테스트·결정 기록이 충돌하거나 설계 판단이 필요하면 멈추고 충돌과 선택지를 보고한다. 설계를 임의로 바꾸지 않는다.
- v1 계약 함수를 바꿔야만 v2를 구현할 수 있으면 멈추고 보고한다.
- 외부 API 호출이 필요해지면 실행 전에 멈춘다.

## 결과 보고 (실행 후 작성)

- 실행 결과: 구현·API 없는 사전 검증 완료. 인계 내용과 코드·결정 기록 사이의 충돌 또는 설계 변경 없음. 외부 API 호출 0회. 실제 승인 ID로 run을 실행하지 않았다.
- 새 파일(6개):
  - `scripts/test-central-story-two-stage-v2.mjs`
  - `docs/experiments/central-story-two-stage-v2-2026-10-07/manifest.json`
  - `docs/experiments/central-story-two-stage-v2-2026-10-07/inputs.json`
  - `docs/experiments/central-story-two-stage-v2-2026-10-07/stage1-prompt.md`
  - `docs/experiments/central-story-two-stage-v2-2026-10-07/stage2-prompt.md`
  - `docs/experiments/central-story-two-stage-v2-2026-10-07/preflight-validation.json`
- 기존 파일 변경:
  - `scripts/lib/central-story-two-stage-contract.mjs`: 파일 끝에 Stage1V2·validateStage1V2만 추가. v1 함수·스키마의 기존 바이트는 그대로 보존했다. v2 스키마 검사 후 입력 centralStory를 넣어 기존 validateStage1을 재사용하며, 설명 단위 문장 안의 인용 근거 검사를 추가했다.
  - `scripts/lib/central-story-two-stage-contract.test.mjs`: 기존 15개 테스트 무변경, v2 테스트 6개 추가.
  - 이 인계 문서의 결과 보고 절만 작성했다.
- 테스트 명령과 결과:
  - `node --test scripts/lib/central-story-two-stage-contract.test.mjs`: 21 통과 / 0 실패 / 0 건너뜀(v1 15 + v2 6).
  - `node --test scripts/lib/*.test.mjs`: 첫 실행 89 통과 / 0 실패 / 0 건너뜀. 작업 중 별도 v5 테스트 파일이 추가되어 마지막 재실행은 107 통과 / 0 실패 / 0 건너뜀.
  - `node --check scripts/test-central-story-two-stage-v2.mjs`: 종료 코드 0.
  - `node --input-type=module` heredoc의 인메모리 report 모의 검사: 7 통과 / 0 실패. 정상 25문단, stage2 계약 오류, 손상 final, wire 불일치, 원천 해시 변경, inputs 항목 손상, 결과 미생성에서 summary/REVIEW 생성과 실패 기록을 확인했다. v1→v2 축 수·사람 판정 5건·CONNECTIVE 목록·1축 목록·운영/v1/v2 표시도 확인했다. 파일 입출력을 메모리로 대체했고 실제 파일 쓰기·API 호출은 0회다. 정상 모의 summary의 openaiCalls=50은 합성 wire 개수이며 실제 호출 수가 아니다.
  - `node --input-type=module` heredoc의 동결 산출물 검사: manifest의 산출물 해시 전부 일치, 실제 폴더 파일이 prepare 5개뿐임, 1단계 지침이 인계 원문과 일치, 2단계 지침 해시가 v1과 일치함을 확인했다.
- prepare 결과:
  - `node scripts/test-central-story-two-stage-v2.mjs prepare` 두 번 모두 종료 코드 0. 기존 동결본과 재생성 manifest·모든 산출물 바이트가 같았다.
  - 5지문·25문단 입력이 v1과 동일하다. 1단계 요청 25개는 지침·text.format만 v1과 다르고 결정적으로 생성된다.
  - 합성 v2 1단계와 2단계 계약은 각각 25/25 통과. CONNECTIVE만 근거로 한 합성 보충과 최소2축 대비 1축 출력은 기대대로 거부했다.
  - manifest 원천/비교 파일 85개. v1 결과가 없는 3문단은 null SHA-256으로 동결했고 report에서 실패로 표시한다: `dopamine-motor-control-p3`, `information-asymmetry-free-marketplace-p2`, `surface-tension-laplace-p1`.
  - 입력 객체 SHA-256: `0903c2f32321f6d2c11c3a9caccc22671f96235de6a0a6940f6785cc9324bf0b`.
  - `node scripts/test-central-story-two-stage.mjs prepare`: 종료 코드 0. v1 폴더 전체 합산 해시는 작업 시작/종료에 같았고, v1 스크립트도 무변경이다.
- preflight-validation.json 전체 내용:

```json
{
  "v1InputsMatched": 25,
  "stage1OnlyInstructionsAndTextFormatDifferFromV1": 25,
  "stage2PromptByteIdenticalToV1": true,
  "connectiveOnlyAdditionRejected": true,
  "connectiveOnlyAdditionErrors": [
    "additions[0].sourceQuote: CONNECTIVE 문장 내용 보충 또는 설명 단위 문장 근거 없음"
  ],
  "paragraphs": 25,
  "sentenceSplitRestorationPassed": 25,
  "sentenceCountMatched": 25,
  "stage1RequestsGenerated": 25,
  "deterministicStage1V2Requests": 25,
  "syntheticStage1V2ContractPassed": 25,
  "stage2OnlyInstructionsAndInputDiffer": 25,
  "deterministicStage2Requests": 25,
  "syntheticStage2ContractPassed": 25,
  "minimumAxesTwoRejectsOneAxis": true,
  "minimumAxesViolationErrors": [
    "minimumAxes=2: 축 수 1 미달"
  ],
  "apiCalls": 0
}
```

- run 거부 확인: 3/3 기대대로 거부, 각각 종료 코드 1.
  - `node scripts/test-central-story-two-stage-v2.mjs run`: `run <D-0097 이후 전송 승인 결정 ID> 필요`.
  - `node scripts/test-central-story-two-stage-v2.mjs run D-0097`: 같은 승인 ID 조건으로 거부.
  - `node scripts/test-central-story-two-stage-v2.mjs run D-9999`: `결정 기록 없음 또는 중복: D-9999`(기록 없음).
  - 모두 승인 검사에서 종료했다. 환경변수 로드·OpenAI 클라이언트 생성·API 호출·run 파일 쓰기 전에 거부됐다. 실제 v2 폴더에는 prepare 산출물 5개만 있으며 run-approval/request/wire/response/result/error/final/summary/REVIEW 파일이 없다.
- 변경 범위와 남은 문제:
  - 이 작업의 쓰기는 위 새 파일 6개, 계약·테스트의 끝부분 추가 2개, 이 문서 결과 보고 절뿐이다. memory 수정, git add/commit/stash/checkout 등 상태 변경, pipeline 재빌드는 하지 않았다.
  - 작업 시작/종료 디렉터리별 파일 목록·SHA-256 대조에서 운영 골드·원본 골드·v1 폴더·시작 시 존재한 기존 실험 폴더·memory·packages/pipeline 모두 동일했다. scripts/lib도 이번 추가분과 별도 v5 새 파일을 제외하면 시작 해시와 동일했다.
  - 마지막 동결 검사에서도 원천/비교 파일 85개와 manifest의 산출물 해시 4개가 모두 일치했다. v2 폴더는 prepare 5개 파일뿐이다.
  - 동시 변경은 별도로 관측됐다: `.omc/state/`, `scripts/lib/v5-marker-judgment.mjs`·`.test.mjs`, `scripts/test-v5-marker-judgment-gongsun.mjs`, `scripts/.v5-marker-fake-check.mjs`, 새 `docs/experiments/v5-marker-judgment-gongsun-2026-10-07/`. 이 경로에는 쓰지 않았고 되돌리지 않았다. 전체 저장소 무변경이라고 주장하지 않는다.
  - 구현 중단 사유 없음. 실제 모델의 보강·CONNECTIVE 의미 판정·축 품질은 미검증이다. 다음 단계는 Claude의 인계 대비 diff 검토와 별도 전송 승인이다.

## Claude 검토 (2026-10-07)

- **재현 확인:** 계약 테스트, 전체 테스트, v1·v2 prepare, `run` 거부 3/3이 모두 재현됐다. 1단계 v2 지침은 이 문서의 원문과 같고, 2단계 지침은 v1 동결본과 바이트 단위로 같다. 보호 대상 1,876개 파일(v1 결과 포함)은 변경되지 않았다.
- **설계 빈틈 수정(Claude 직접, D-0092 작은 작업 예외):** 이 문서의 신규 검사("CONNECTIVE가 아닌 문장 가운데 적어도 하나에 포함")는 두 문장에 걸친 정당한 근거 인용을 거부했다. v1 실제 보충 27건 가운데 1건(도파민1, 시냅스 전/후 정의)이 이 경우다.
  - 규칙 변경: 근거 인용이 연속된 설명 단위 문장 구간 안에 들어 있으면 통과하고, CONNECTIVE 문장에 걸치면 위반이다.
  - `validateStage1V2`를 수정하고, 문장 경계를 넘는 인용을 거부하던 테스트를 위 규칙에 맞게 고쳤다.
  - 수정 후 결과: 계약 테스트 22/22, 전체 108/108, v1·v2 prepare 통과.
- **v1 실제 1단계 출력을 v2 계약으로 재검사:** 24/25 통과. 표면 장력1(실제 문구 치환)만 위반이다.
