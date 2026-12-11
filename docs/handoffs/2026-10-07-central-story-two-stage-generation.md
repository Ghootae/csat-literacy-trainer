# 인계: 중심 이야기 기반 두 단계 골드 생성 실험 — 구현과 사전 검증

- 날짜: 2026-10-07
- 작성: Claude
- 실행: Codex
- 관련 결정: `memory/decisions/D-0095-central-story-two-stage-generation.md`, `memory/decisions/D-0094-source-jev-gold-flow-stopped.md`, `memory/decisions/D-0092-claude-codex-work-division.md`

## 목표

- 5지문 25문단(mRNA·헤겔 제외)에 대해, 아래 두 단계 생성을 실행할 수 있는 실험 스크립트와 계약 검사 모듈이 준비된다.
- `prepare`는 API 호출 없이 입력 동결, 문장 분할, 요청 본문 생성, 계약 자기 검사를 마친다.
- `run`은 별도 전송 승인 기록 없이는 실행되지 않는다.
- **이번 작업에서 OpenAI API 호출은 0회다.**

## 범위 밖

- API 호출(`run` 실행) 일체. `run` 경로는 구현하되 실행하지 않는다.
- 운영 골드 `packages/pipeline/fixtures/experiments/dialogue/conditional-meta-v1/`, 원본 골드 `packages/pipeline/fixtures/experiments/dialogue/gold-v2/`, 개발자·학생 UI, 서버 코드 변경
- 기존 실험 폴더와 스크립트 변경: `scripts/prepare-conditional-meta-ui.mjs`, `scripts/test-axis-*.mjs`, `scripts/lib/axis-audit-v2-contract.mjs`, `docs/experiments/*`(새 폴더 제외)
- `memory/` 수정(Claude가 한다)
- 커밋

## 손댈 파일과 계약

### 새 파일

- `scripts/lib/central-story-two-stage-contract.mjs`: 순수 함수만 둔다(파일 입출력·네트워크 없음).
- `scripts/lib/central-story-two-stage-contract.test.mjs`: `node:test` 단위 테스트
- `scripts/test-central-story-two-stage.mjs`: `prepare | run <승인 결정 ID> | report`
- `docs/experiments/central-story-two-stage-2026-10-07/`: prepare 산출물(`manifest.json`, `inputs.json`, `stage1-prompt.md`, `stage2-prompt.md`, `preflight-validation.json`)

관례는 `scripts/test-axis-audit-v3.mjs`를 따른다: 요청 저장, wire 일치 검사, 응답→결과 복구, 오류 파일이 있으면 재호출 금지, `maxRetries:0`.

### 입력

- 지문: `packages/pipeline/fixtures/experiments/dialogue/passages/{corporate-law,dopamine-motor-control,gongsun-long-later-mohists,information-asymmetry-free-marketplace,surface-tension-laplace}.json`. 순서는 지문 파일 순서, 그 안에서는 `paragraphs` 순서다.
- 원본 골드: 각 문단의 `goldPath`(gold-v2). 쓰는 필드는 `paragraphText`와 `centralStory`다.
- 비교용(보고서에서만 사용): 운영 골드 `conditional-meta-v1/{paragraphId}.json`, v3 결과 `docs/experiments/axis-audit-v3-substantive-min-two-2026-10-07/{id}--final.json`(없는 문단은 '실패'로 표시), 사람 판정 `docs/experiments/axis-audit-v2-min-two-2026-10-06/HUMAN-REVIEW.md`(표면 장력3·정보 비대칭2 = 1축 적당, 공손룡3 = 경계; 상수로 넣어도 된다)
- `manifest.json`에 위 파일 전부와 candidate-2 요청 파일의 SHA-256을 넣는다. 이후 모든 단계에서 재검증한다.

### 문장 분할 (계약 모듈)

`splitSentences(text) → string[]`: 문장 끝 부호(`. ? !`) 뒤에 닫는 따옴표·괄호·`*`가 올 수 있고, 그 뒤에 공백이나 문자열 끝이 올 때 문장을 자른다. 끝 부호 없이 남은 텍스트도 한 문장이다. 기준은 `scripts/lib/axis-audit-v2-contract.mjs`의 `sentenceCount`이며 같은 결과여야 한다. 다음 경우는 자르지 않는다: `‘…아니다.’라는`처럼 끝 부호 바로 뒤에 글자가 오는 경우, `0.1`, `정관*이나`.

- 25문단 모두에서 `splitSentences(t).join(' ')`를 공백 정규화하면 `t`를 공백 정규화한 것과 같아야 한다.
- 문장 ID는 `S1, S2, …`다.

### 1단계: 중심 이야기 보강 (문단당 1회)

**요청:** `model: 'gpt-5.6-terra'`, `reasoning: {effort:'medium'}`, `service_tier: 'default'`, `store: false`, `max_output_tokens: 8000`, Structured Outputs(strict)

**입력 JSON:**

```json
{
  "paragraphId": "...",
  "centralStory": "<원본 골드 centralStory>",
  "sentences": [{"id": "S1", "text": "..."}],
  "passageContext": [{"paragraphId": "...", "position": 1, "text": "..."}]
}
```

**지침(그대로 사용):**

```text
당신은 사람이 검토해 확정한 문단의 centralStory를 원문과 대조해, 빠진 핵심 의미만 보충한다. 또한 문단의 기능을 판정하고 원문 문장을 설명 단위에 배정한다.

## 중심 이야기 보강
- centralStory는 이 문단에서 학생이 이해해야 할 핵심 관계를 담은 기준 문서다. 원문을 대조해, 문단의 중심 설명을 성립시키는 핵심 관계·정의·조건·적용 범위가 centralStory에서 빠졌을 때만 보충한다.
- 부수 세부(예시의 세부 수치, 구성 성분, 사례 묘사, 반복 표현)는 보충하지 않는다. 원문의 모든 세부를 넣는 작업이 아니다.
- 기존 centralStory의 문자를 지우거나 바꾸지 않는다. 필요한 위치에 단어·구·문장을 덧붙이는 방식으로만 보충한다. 보충할 것이 없으면 revisedCentralStory는 centralStory와 똑같아야 한다.
- additions에는 덧붙인 각 문자열을 revisedCentralStory에 들어간 그대로 적고(content), 근거가 된 원문 구절을 sentences의 텍스트에서 정확히 인용하며(sourceQuote), 왜 핵심 의미인지 쓴다(reason).
- 다른 문단 내용이나 외부 지식을 넣지 않는다. 원문에 없는 대비·목적·원인·평가를 만들지 않는다.

## 문단 기능
- passageContext로 지문 전체 흐름을 보고 대상 문단이 지문 전체의 화제를 소개하는 도입 문단(introduction)인지, 앞의 논의를 정리·마무리하는 정리 문단(conclusion)인지, 그 밖의 일반 문단(general)인지 판정한다.
- introduction·conclusion은 그 기능이 분명할 때만 고르고, evidenceQuote에 그 기능을 보여 주는 원문 구절을 한 구절 그대로 인용한다(생략 부호로 잇지 않는다). 확실하지 않으면 uncertain을 true로 한다. 이때는 일반 문단으로 처리된다.

## 설명 단위와 문장 배정
- 문단 안에서 학생이 따로 답해야 할 서로 다른 핵심 질문(무엇의 어떤 관계인가)마다 설명 단위를 만든다(E1, E2, ...). 공통 소재나 서술이 이어진다는 사실만으로 같은 단위로 보지 않는다. 주장과 그 이유·예시·구체화가 같은 관계를 설명하면 같은 단위다.
- sentences의 모든 문장을 순서대로 하나씩 설명 단위나 CONNECTIVE에 배정한다.
- CONNECTIVE는 이 문단에서 학생이 따로 답해야 할 관계를 제시하지 않고, 뒤 설명의 화제를 예고·도입하거나 다른 문단의 논의로 연결만 하는 문장이다. 관계·주장·근거·사례 적용·정의를 담은 문장은 CONNECTIVE가 아니다. 확실하지 않으면 설명 단위에 배정한다.
- explanationUnits의 summary는 그 단위가 답하는 핵심 질문과 답을 한 문장으로 쓴다.

## 출력
Structured Outputs JSON Schema를 정확히 따른다. paragraphId와 centralStory는 입력 그대로 둔다.
```

**출력 스키마(zod v4 → `zodTextFormat`):**

```text
{
  paragraphId: string,
  centralStory: string,                     // 입력 그대로
  revisedCentralStory: string(min1),
  additions: [{ content: string(min1), sourceQuote: string(min1), reason: string(min1) }],
  paragraphFunction: { role: 'introduction'|'conclusion'|'general', uncertain: boolean, evidenceQuote: string, reason: string(min1) },
  explanationUnits: [{ id: string, summary: string(min1) }] (min1),
  sentenceAssignments: [{ sentenceId: string, unit: string, reason: string(min1) }] (min1)
}
```

**계약 검사 `validateStage1(input, out) → string[]`:** 빈 배열이면 통과다. 위반 문자열을 모아 반환한다.

1. `paragraphId`와 `centralStory`가 입력과 정확히 같다.
2. **덧붙이기만 했는가:** 원래 `centralStory`가 `revisedCentralStory`의 부분 수열이다(공백 정규화 후 문자 단위, 순서 유지).
3. `additions`가 비어 있으면 `revisedCentralStory === centralStory`(공백 정규화 비교)
4. 각 `additions[].content`는 `revisedCentralStory`의 부분 문자열이고, 각 `sourceQuote`는 대상 문단 원문의 부분 문자열이다. 비교는 연속 공백만 하나로 정규화하며, 띄어쓰기 차이는 허용하지 않는다(v2 계약의 `norm`과 같다).
5. 실제 role이 introduction·conclusion이면(`uncertain`이면 general로 본다) `evidenceQuote`가 원문의 부분 문자열이다.
6. `explanationUnits`의 ID는 `E1..En`이 순서대로다.
7. `sentenceAssignments`는 입력의 `S1..Sm`과 순서·개수가 정확히 같다. `unit`은 `explanationUnits`의 ID이거나 `'CONNECTIVE'`이다. 모든 설명 단위는 한 문장 이상을 배정받는다.
8. 파생값 `minimumAxes`: 실제 role이 general이고 `explanationUnits.length ≥ 2`이면 2, 그 밖에는 1이다.

### 2단계: 축 생성 (문단당 1회, 1단계 계약을 통과한 문단만)

**요청:** 기존 candidate-2 요청(`docs/experiments/meta-axis-generation-corporate-p4-2026-09-29/requests.json`의 `id==='candidate-2'`의 `request`)을 복제한다. `model`·`reasoning`·`service_tier`·`store`·`max_output_tokens`·`text.format`(스키마 `central-axis-meta-openai-v1`)은 그대로 둔다. `instructions`와 `input`만 바꾼다.

**`instructions`:** candidate-2 지침에 두 가지만 바꾼다.

(a) 문장 교체. 원문의 이 문장을

```text
입력에는 paragraphId와 centralStory만 있다. 문단 원문, coreRelations, diagnosticRole은 제공되지 않으며 추측해서도 안 된다.
```

다음으로 교체한다.

```text
입력에는 paragraphId, centralStory, minimumAxes, explanationUnits가 있다. 문단 원문, coreRelations, diagnosticRole은 제공되지 않으며 추측해서도 안 된다.
```

(b) 지침 끝에 다음 절을 덧붙인다.

```text
## 최소 축 수

- minimumAxes는 이 문단에 학생이 따로 답해야 할 서로 다른 핵심 질문이 몇 개 이상인지에 따라 앞 단계에서 정해진 값이다. explanationUnits는 그 질문들의 요약이며 축 경계의 참고 자료다. 축 문구는 centralStory에서만 가져온다.
- centralAxes의 개수는 minimumAxes 이상이어야 한다. 이 조건은 위의 묶음 규칙(인과사슬, 대조, 분류, 원리와 적용, 종합)보다 우선한다.
- minimumAxes가 2 이상이면, 서로 다른 explanationUnits에 해당하는 의미가 한 축 안에서만 함께 요구되지 않도록 나눈다. 같은 질문의 주장·이유·예시는 한 축에 둔다.
- minimumAxes 때문에 의미를 새로 만들거나 centralStory에 없는 내용을 축에 넣지 않는다. centralStory의 의미만으로 minimumAxes를 채울 수 없으면 NEEDS_REVIEW와 AXIS_BOUNDARY_AMBIGUOUS로 보고한다.
```

**`input` JSON:**

```json
{
  "paragraphId": "...",
  "centralStory": "<1단계 revisedCentralStory>",
  "minimumAxes": 1,
  "explanationUnits": [{"id": "E1", "summary": "..."}]
}
```

**계약 검사 `validateStage2(stage2Input, out) → string[]`:**

1. 기존 생성기와 같이 `Gen.parse`를 한다. `Gen`은 `scripts/prepare-conditional-meta-ui.mjs`의 `Gen`과 같은 정의다.
2. `validateCentralAxisDecompositionResult`(`packages/pipeline/dist/central-axis-decomposition/evaluator.js`)를 기존 생성기와 같은 방식으로 호출한다. 메타 축을 빼고 `schemaVersion: 'central-axis-decomposition-openai-v2'`로 바꾼 객체와, `paragraphId`·`centralStory`만 담은 입력을 넘긴다.
3. `verdict === 'READY'`
4. 축 ID가 `AX1..`로 순서대로다.
5. `centralAxes.length ≥ minimumAxes`
6. 모든 `metaAxis`가 비어 있지 않다.

`NEEDS_REVIEW`는 위반으로 기록하고 재시도하지 않는다.

### 실행 정책 (`run`)

- **승인 확인:** 인자는 `D-\d{4}`이고 번호가 95보다 커야 한다. `memory/decisions`에서 해당 파일을 찾아 frontmatter를 파싱하고, `status: accepted`이며 `scope`가 `central-story-two-stage-`로 시작하고 `transfer`를 포함하는지 확인한다. 통과하면 `run-approval.json`을 저장한다. v3 스크립트의 승인 확인을 이 조건으로 바꾸면 된다.
- 문단 3개를 동시에 처리하고, 1단계 → 2단계 순서로 진행한다. 1단계 계약이 실패한 문단은 2단계를 부르지 않는다. 최대 호출은 50회다.
- **파일 이름:** `{id}--stage1-{request|wire|response|result|error}.json`, `{id}--stage2-…`. 계약 위반은 `{id}--stage{N}-contract-error.json`, 최종 결과는 `{id}--final.json`이다.
- `final.json` 필드: `paragraphId`, `passageId`, `title`, `position`, `originalCentralStory`, `stage1`(출력 전체), `minimumAxes`, `axes`(2단계 `centralAxes`: id, description, metaAxis), `stage2Verdict`, `productionEligible: false`
- 재시도는 없다. 오류 파일이 있으면 그 문단은 다시 호출하지 않는다.

### `report`

- 해시와 wire 일치를 재검증하고, 성공한 `final.json` 전부를 계약 함수로 다시 검사한다. 실패 문단은 `summary.failed`에 사유와 함께 넣는다. 크래시하지 않아야 한다.
- `summary.json`에 넣을 항목:
  - 문단 수, 성공 수
  - 축 수(새 결과 / 운영 골드 / v3), 1축 문단 수
  - 보강 문단 수와 추가 건수, `minimumAxes=2`인 문단 수
  - 운영 골드가 1축이고 `minimumAxes=2`인 문단 목록
  - CONNECTIVE 배정 문장 수
  - 문단 기능 분포, 불확실 판정 수
  - L1 평균 길이(새 결과 / 운영 골드)
  - 토큰 사용량
- `REVIEW.md`에는 문단마다 다음을 담는다.
  - 원문(문장 번호 포함)
  - 원래 중심 이야기와 보강본, 그리고 추가 항목·근거 인용
  - 문단 기능, 설명 단위와 문장 배정, `minimumAxes`
  - 운영 골드 축 / v3 축 / 새 축(L1·L2)
  - 사람 판정 3문단에는 판정 표시
- `REPORT.md`는 쓰지 않는다(Claude가 쓴다).

## 완료 조건

- [ ] `node --test scripts/lib/central-story-two-stage-contract.test.mjs` 통과. 최소한 다음 경우를 다룬다.
  - 문장 분할: 위 특수 경우와 끝 부호 없는 꼬리
  - 덧붙이기 검사: 덧붙이기는 통과, 삭제·치환은 위반
  - additions가 비었는데 문구가 바뀐 경우
  - content·sourceQuote 인용 위반, evidenceQuote 위반(uncertain이면 면제)
  - 문장 배정의 누락·순서·알 수 없는 단위·빈 단위
  - `minimumAxes` 계산(general·E≥2 → 2, introduction → 1, uncertain → general)
  - 2단계에서 축 수가 `minimumAxes` 미만, `NEEDS_REVIEW`, ID 순서 오류
- [ ] `node --test scripts/lib/*.test.mjs` 전체 통과(기존 테스트 포함)
- [ ] `node scripts/test-central-story-two-stage.mjs prepare` 성공, API 0회. `preflight-validation.json`에 다음을 기록한다.
  - 25문단 문장 분할 복원 일치
  - 25개 1단계 요청 생성(결정적 생성 확인)
  - 합성 출력 자기 검사: 1단계 '보충 없음·모든 문장 E1 배정' 출력이 25문단 모두 통과
  - 2단계 요청 본문이 candidate-2와 `instructions`·`input`만 다른지 비교
  - `minimumAxes=2`에서 1축 출력이 위반으로 잡히는지
- [ ] `prepare`를 두 번 실행해도 결과가 같다(해시와 입력 재검증).
- [ ] `run`은 인자 없이, `D-0095`로, 존재하지 않는 ID로 실행하면 API 호출 전에 거부한다.
- [ ] 운영 골드·원본 골드·기존 실험 폴더에 변경이 없다(`git status`로 확인).

## 중단·보고 조건

- 이 문서와 코드·테스트·결정 기록이 충돌하거나 설계 판단이 필요해지면 구현을 멈추고, 충돌 내용과 선택지를 보고한다. 설계를 임의로 바꾸지 않는다. 예:
  - candidate-2 지침에서 교체할 문장을 정확히 찾을 수 없을 때
  - `validateCentralAxisDecompositionResult`가 새 입력 필드 때문에 실패할 때
  - `splitSentences`가 25문단 중 하나라도 복원에 실패할 때
- 외부 API 호출이나 외부 전송이 필요해지면 실행 전에 멈춘다(별도 승인 필요).
- `packages/pipeline/dist`가 없거나 다시 빌드해야 하면 빌드하지 말고 보고한다.

## 결과 보고 (실행 후 작성)

- 실행 결과: 구현·API 없는 사전 검증 완료. 인계 내용과 구현 사이의 충돌 또는 설계 변경 없음. 외부 API 호출 0회. 승인된 ID로 `run`을 실행하지 않았다.
- 만든 파일(8개):
  - `scripts/lib/central-story-two-stage-contract.mjs`
  - `scripts/lib/central-story-two-stage-contract.test.mjs`
  - `scripts/test-central-story-two-stage.mjs`
  - `docs/experiments/central-story-two-stage-2026-10-07/manifest.json`
  - `docs/experiments/central-story-two-stage-2026-10-07/inputs.json`
  - `docs/experiments/central-story-two-stage-2026-10-07/stage1-prompt.md`
  - `docs/experiments/central-story-two-stage-2026-10-07/stage2-prompt.md`
  - `docs/experiments/central-story-two-stage-2026-10-07/preflight-validation.json`
- 수정 파일: 이 인계 문서의 결과 보고 절만 채웠다.
- 테스트 명령과 최종 결과:
  - `node --test scripts/lib/central-story-two-stage-contract.test.mjs`: 15 통과 / 0 실패 / 0 건너뜀.
  - `node --test scripts/lib/*.test.mjs`: 기존 테스트 포함 70 통과 / 0 실패 / 0 건너뜀(새 15개 포함).
  - `node --check scripts/test-central-story-two-stage.mjs`: 종료 코드 0, 구문 검사 통과.
  - 추가 검사: `node --experimental-vm-modules --input-type=module`의 heredoc 인메모리 report 모의 검사 7 통과 / 0 실패. 정상 25문단, stage2 오류, 손상 final, wire 불일치, 원본 해시 변화, 손상 inputs 배열, 결과 미생성의 경우를 확인했다. summary.failed/전역 오류 기록과 REVIEW 생성을 확인했으며 실제 파일 쓰기·API 호출은 0회다. 첫 모의 검사에서는 VM과 호스트 객체의 prototype 차이 때문에 harness assertion 1회 실패했고, JSON 값으로 비교하도록 harness를 보정한 뒤 7개 모두 통과했다. 저장소 구현의 실패는 아니었다.
- prepare:
  - `node scripts/test-central-story-two-stage.mjs prepare`를 두 번 실행해 모두 종료 코드 0.
  - 5지문·25문단, 원천/비교 파일 82개(없는 v3 결과 2개는 null SHA-256으로 동결), 1단계 요청 25개를 inputs.json 안에 저장했다.
  - 25문단의 문장 복원·기존 sentenceCount 일치·합성 1단계/2단계 계약 검사 통과. candidate-2와 instructions/input 이외의 모든 요청 필드가 동일함을 25건 확인했다.
  - 두 실행 사이의 5개 산출물 SHA-256이 모두 같아 바이트 단위로 동일했다. 입력 객체 SHA-256: `68c167d55d93766ee6eb342578d430124c5f79d4113a1065b2a6dd254db88046`.
  - 마지막 재검증에서도 manifest의 82개 원천/비교 파일 해시(결측 포함)는 일치했다.
- preflight-validation.json 전체 내용:

```json
{
  "paragraphs": 25,
  "sentenceSplitRestorationPassed": 25,
  "sentenceCountMatched": 25,
  "stage1RequestsGenerated": 25,
  "deterministicStage1Requests": 25,
  "syntheticStage1ContractPassed": 25,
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

- run 거부 확인(3/3 기대대로 거부, 각각 종료 코드 1):
  - `node scripts/test-central-story-two-stage.mjs run`: `run <D-0095 이후 전송 승인 결정 ID> 필요`.
  - `node scripts/test-central-story-two-stage.mjs run D-0095`: 같은 승인 ID 조건으로 거부.
  - `node scripts/test-central-story-two-stage.mjs run D-9999`: `결정 기록 없음 또는 중복: D-9999`로 거부(해당 기록 없음).
  - 모두 승인 검사에서 종료했다. run-approval.json, 단계별 request/wire/response/result/error/final 파일은 생성되지 않았다. 실제 폴더에는 prepare 산출물 5개만 있다.
- 변경 범위 확인과 남은 문제:
  - 이 작업은 위 8개 새 파일과 이 문서의 결과 보고 절만 썼다. memory 수정, git add/commit/stash/checkout 등 git 상태 변경 명령, packages/pipeline 재빌드, 외부 API 호출은 하지 않았다. 실제 report 산출물(summary.json/REVIEW.md/REPORT.md)도 쓰지 않았다.
  - `git status --short` 시작/종료 비교에서 새 상태 항목은 이번 실험 폴더와 실행 스크립트뿐이다. 계약 모듈·테스트는 이미 untracked로 표시된 scripts/lib/ 안에 추가됐다. 운영/원본 골드와 이 실험의 82개 입력은 해시 재검증을 통과했다.
  - 다만 전체 저장소의 비허용 경로 합산 해시는 시작/종료 사이 달라졌다(파일 수 6584→6591). 도중에 기존 `docs/experiments/marker-gloss-pipeline-gongsun-2026-10-07/`, `.omc/artifacts/ask/`, 일부 memory 파일이 다른 작업으로 갱신되는 것이 관측됐다. 이 경로들에는 쓰기 작업을 하지 않았으며 되돌리지 않았다. 따라서 완료 조건 중 '기존 실험 폴더 전체 무변경'은 동시 작업 때문에 확인할 수 없다.
  - 기존 v3 결과가 없는 문단: `corporate-law-p1`, `information-asymmetry-free-marketplace-p1`. 인계대로 report에서 비교 실패로 표시하도록 구현했다.
  - 구현 중단 사유는 없다. 실제 모델의 보강/기능/설명 단위/축 의미 품질은 미검증이다. 다음 단계는 Claude의 인계 대비 diff 검토와 별도 전송 승인이다.
