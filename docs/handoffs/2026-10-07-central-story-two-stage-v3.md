# 인계: 두 단계 생성 v3 — 문단 기능 면제 제거, 4문단 2단계 재실행

- 날짜: 2026-10-07
- 작성: Claude
- 실행: Codex
- 관련 결정: `memory/decisions/D-0099-central-story-two-stage-v3-no-role-exemption.md`, `memory/decisions/D-0097-central-story-two-stage-v2.md`, `memory/decisions/D-0092-claude-codex-work-division.md`
- 선행 인계: `docs/handoffs/2026-10-07-central-story-two-stage-v2.md`. v2 구현의 관례(동결·wire 검증·재시도 금지·오류 문단 재호출 금지·report 무중단)를 따른다.

## 목표

- 최소 축 수를 문단 기능과 관계없이 계산하는 v3 실험의 준비를 마친다. 설명 단위가 2개 이상이면 2, 아니면 1이다.
- v2의 1단계 결과를 재사용하고, 최소 축 수가 v2와 달라지는 문단만 2단계를 다시 호출한다.
- **이번 작업의 OpenAI API 호출은 0회다.**

## 범위 밖

- API 호출(`run` 실행)
- 1단계 재실행. 1단계 요청은 만들지 않는다.
- 1단계·2단계 지침 변경
- v1·v2 산출물과 스크립트(`scripts/test-central-story-two-stage.mjs`, `scripts/test-central-story-two-stage-v2.mjs`), 운영 골드, 원본 골드, UI, `memory/`
- 기존 계약 함수의 동작 변경, 커밋, git 상태 변경, 재빌드

## 손댈 파일과 계약

### `scripts/lib/central-story-two-stage-contract.mjs` (+ `.test.mjs`): 추가만

- `minimumAxesV3(out) = out.explanationUnits.length >= 2 ? 2 : 1`. 문단 기능은 쓰지 않는다.
- `stage2InputForV3(out)`: `stage2InputFor`와 같되 `minimumAxes`만 `minimumAxesV3(out)`을 쓴다.
- 기존 `minimumAxes`·`stage2InputFor`는 그대로 둔다.
- 테스트:
  - introduction·conclusion·uncertain에서도 설명 단위가 2개 이상이면 2, 1개면 1
  - 기존 함수의 결과가 바뀌지 않음

### 신규 `scripts/test-central-story-two-stage-v3.mjs`: `prepare | run <승인 결정 ID> | report`

**출력 폴더:** `docs/experiments/central-story-two-stage-v3-2026-10-07/`

**prepare (API 없음):**

1. **입력 동결.** 다음 파일을 manifest에 해시로 넣는다.
   - v2 폴더의 `inputs.json`, `stage2-prompt.md`
   - 각 문단의 `--final.json`, `--stage1-result.json`, `--stage1-contract-error.json`(있는 경우)
   - 비교 자료: 운영 골드 `conditional-meta-v1/{id}.json`, v1 `--final.json`, 사람 판정 두 파일
2. **v2 1단계 결과 재검사.** v2에서 성공한 문단의 1단계 결과를 `validateStage1V2`로 다시 검사해 모두 통과해야 한다.
3. **대상 계산.** v2 성공 문단마다 `minimumAxesV3(stage1)`과 v2 `final.minimumAxes`를 비교해, 다른 문단을 재실행 대상으로 삼는다.
   - **기대값은 정확히 4문단이다:** `corporate-law-p1`, `dopamine-motor-control-p1`, `information-asymmetry-free-marketplace-p1`, `surface-tension-laplace-p1`. 다르면 멈추고 보고한다.
4. **2단계 요청 생성.** 대상 문단만, v2와 같은 방식(`stage2RequestFor` = candidate-2 + 문장 교체 + 최소 축 수 절)에 입력은 `stage2InputForV3(v2 stage1 결과)`를 쓴다.
   - 지침이 v2 `stage2-prompt.md`와 바이트 단위로 같은지 확인한다.
   - 각 대상 요청과 v2 요청을 비교해 `input`의 `minimumAxes` 값만 다른지 확인한다.
5. **비대상 문단.** v2 2단계 입력과 v3 입력이 같은지 확인한다(20문단). 재호출하지 않는다.
6. **`preflight-validation.json`에 기록할 것:** 대상 목록, 각 대상의 v2·v3 minimumAxes, 비대상 입력 일치 수, 재검사 통과 수, 요청의 결정성, 합성 2단계 출력에서 `minimumAxes=2`일 때 1축이 위반으로 잡히는지, `apiCalls: 0`
7. prepare를 다시 실행해도 결과가 같아야 한다.

**run:**

- **승인 확인:** 번호가 99보다 큰 `D-\d{4}`여야 한다. frontmatter는 `status: accepted`, `scope`는 `central-story-two-stage-v3-`로 시작하고 `transfer`를 포함해야 한다.
- 대상 4문단의 2단계만 호출한다. 최대 4회, 재시도는 없다. 파일 이름은 `{id}--stage2-…`다.
- 결과를 `validateStage2`로 검사하고, 위반하면 `--stage2-contract-error.json`에 남긴다.
- 대상 문단의 `--final.json`은 v2 final과 같은 구조로 쓴다(`stage1`은 v2 결과, `minimumAxes`는 v3 값, `axes`는 새 결과).

**report:**

- **v3 결과 집합:** 대상 4문단은 새 결과, 비대상 20문단은 v2 결과, 법인2는 실패로 둔다.
- **`summary.json`에 넣을 것:**
  - 성공 문단 수, 축 수(운영 골드 / v1 / v2 / v3), 1축 문단 수와 목록
  - 대상 4문단의 v2→v3 축 수
  - 사람 판정 5문단의 일치 여부(v2와 같은 판정 상수)
  - 사용량
- **`REVIEW.md`:**
  - 대상 4문단: 원문(문장 번호), 설명 단위, 문장 배정, v2 축 대 v3 축 전문
  - 문서 끝: 25문단 축 수 표(운영 골드 / v1 / v2 / v3)

## 완료 조건

- [ ] `node --test scripts/lib/central-story-two-stage-contract.test.mjs`, `node --test scripts/lib/*.test.mjs` 통과
- [ ] `node scripts/test-central-story-two-stage-v3.mjs prepare` 성공(API 0회), 두 번 실행해도 결과가 같다. 대상은 정확히 위 4문단이다.
- [ ] `run`은 인자 없이, `D-0099`로, 없는 ID로 실행하면 API 호출 전에 거부한다.
- [ ] v1·v2 `prepare`가 여전히 통과하고, v1·v2 산출물 해시가 그대로다.
- [ ] 운영 골드·원본 골드·기존 실험 폴더에 변경이 없다.

## 중단·보고 조건

- 대상 문단이 4개가 아니거나, v2 1단계 결과가 재검사를 통과하지 못하면 멈추고 보고한다.
- 이 문서와 코드·테스트·결정 기록이 충돌하면 멈추고 보고한다. 설계를 임의로 바꾸지 않는다.
- 외부 API 호출이 필요해지면 실행 전에 멈춘다.

## 결과 보고 (실행 후 작성)

- 실행 결과: v3 구현·API 없는 사전 검증 완료. 인계 문서와 코드·결정 기록 사이의 충돌이나 중단 사유 없음. 외부 API 호출 0회. 실제 승인 ID로 run을 실행하지 않았다.
- 새 파일(5개):
  - `scripts/test-central-story-two-stage-v3.mjs`
  - `docs/experiments/central-story-two-stage-v3-2026-10-07/manifest.json`
  - `docs/experiments/central-story-two-stage-v3-2026-10-07/inputs.json`
  - `docs/experiments/central-story-two-stage-v3-2026-10-07/stage2-prompt.md`
  - `docs/experiments/central-story-two-stage-v3-2026-10-07/preflight-validation.json`
- 기존 파일 추가·변경:
  - `scripts/lib/central-story-two-stage-contract.mjs`: 끝에 `minimumAxesV3`·`stage2InputForV3`만 추가. 기존 파일 전체가 바이트 단위로 동일한 접두부로 보존됐다. 기존 minimumAxes·stage2InputFor·v1·v2 동작 유지.
  - `scripts/lib/central-story-two-stage-contract.test.mjs`: 기존 22개 테스트 바이트 그대로 보존, v3 테스트 7개 추가. introduction·conclusion·general 각각 uncertain true/false 및 설명 단위 1·2·3개를 검사한다.
  - 이 문서의 결과 보고 절만 작성했다. 완료 조건 등 다른 절은 수정하지 않았다.
- 테스트 명령과 결과:
  - `node --test scripts/lib/central-story-two-stage-contract.test.mjs`: 29 통과 / 0 실패 / 0 건너뜀(기존 22 + 추가 7).
  - `node --test scripts/lib/*.test.mjs`: 136 통과 / 0 실패 / 0 건너뜀. 기존 다른 실험 테스트의 가짜 전송 로그는 실제 API 호출이 아니다.
  - `node --check scripts/test-central-story-two-stage-v3.mjs`: 종료 코드 0.
  - `node --test /tmp/central-story-v3-report-check.mjs`: 최종 7 통과 / 0 실패 / 0 건너뜀. 파일 읽기 일부와 모든 쓰기를 인메모리로 대체하고 report 함수만 실행했다. 정상 합성 결과 4개+v2 재사용 20개+법인2 실패, 계약 오류, 손상 final, wire 불일치, 원천 해시 변경, inputs 항목 손상, 새 결과 미생성을 검사했다. 비교 축 수·1축 수/목록·사람 판정 5건·새 호출 사용량·원문/설명 단위/문장 배정/축 전문·25문단 표도 확인했다. 실제 파일 쓰기·외부 API 호출·run 실행 0회. 첫 실행은 6 통과/1 실패로, 손상 입력 시 유효 행 24개를 공통 검사에서 25개로 기대한 검사 코드 오류였다. 공통 검사를 summary.paragraphs 기준으로 고친 뒤 7/7 통과했으며 구현 변경은 없었다. 합성 summary의 openaiCalls=4는 인메모리 wire 4개의 집계다.
- prepare 결과:
  - `node scripts/test-central-story-two-stage-v3.mjs prepare`: 두 번 모두 종료 코드 0. 두 번째 실행은 manifest와 모든 산출물의 재생성 바이트 일치를 검증하고 기존 파일을 쓰지 않았다.
  - 대상은 정확히 `corporate-law-p1`, `dopamine-motor-control-p1`, `information-asymmetry-free-marketplace-p1`, `surface-tension-laplace-p1`이며 모두 minimumAxes 1→2다.
  - v2 성공 문단의 1단계 재검사 24/24 통과. 비대상 입력 20/20 일치. 법인2는 v2의 덧붙이기 계약 실패로 유지한다.
  - 1단계 요청 0개, 대상 2단계 요청 4개만 inputs.json에 생성·동결했다. 4개 요청은 결정적으로 재생성되며, v2 요청과 비교하면 input.minimumAxes만 다르다. 2단계 지침은 v2 stage2-prompt.md와 바이트 단위로 같다.
  - 원천·비교 파일 해시 298개(없는 결과/오류 기록의 null 해시 28개 포함), 산출물 해시 3개 모두 검증했다. 입력 객체 SHA-256: `f27aaf5e3640458ffc672ca4f9997a4ebc2f34ca6ce2a9f22825c2132976e953`.
  - `node scripts/test-central-story-two-stage.mjs prepare`, `node scripts/test-central-story-two-stage-v2.mjs prepare`: 각각 종료 코드 0. v1 전체 223개·v2 전체 230개 파일의 목록과 SHA-256이 작업 시작/종료에 동일하다.
  - v1 전체 파일 해시 맵(경로→SHA-256, 키 정렬·공백 없는 JSON)의 SHA-256: `9fca91ad7b94a8a25ce483c755470df6239eab6d4b95fcb7f62202d8f1a25f17`.
  - v2 같은 방식의 SHA-256: `30f15ba198815a0837eabb5d54f46caf38ba1c5a92712df01a9f4a1f8658d961`.
- preflight-validation.json 전체 내용:

```json
{
  "targets": [
    {
      "paragraphId": "corporate-law-p1",
      "v2MinimumAxes": 1,
      "v3MinimumAxes": 2
    },
    {
      "paragraphId": "dopamine-motor-control-p1",
      "v2MinimumAxes": 1,
      "v3MinimumAxes": 2
    },
    {
      "paragraphId": "information-asymmetry-free-marketplace-p1",
      "v2MinimumAxes": 1,
      "v3MinimumAxes": 2
    },
    {
      "paragraphId": "surface-tension-laplace-p1",
      "v2MinimumAxes": 1,
      "v3MinimumAxes": 2
    }
  ],
  "targetParagraphs": [
    "corporate-law-p1",
    "dopamine-motor-control-p1",
    "information-asymmetry-free-marketplace-p1",
    "surface-tension-laplace-p1"
  ],
  "targetCount": 4,
  "paragraphs": 25,
  "v2Stage1RevalidationPassed": 24,
  "v2FailedParagraphs": [
    "corporate-law-p2"
  ],
  "nonTargetInputsMatched": 20,
  "stage1RequestsGenerated": 0,
  "stage2RequestsGenerated": 4,
  "stage2PromptByteIdenticalToV2": true,
  "targetRequestsOnlyMinimumAxesDifferFromV2": 4,
  "deterministicStage2Requests": 4,
  "minimumAxesTwoRejectsOneAxis": true,
  "minimumAxesViolationErrors": [
    "minimumAxes=2: 축 수 1 미달"
  ],
  "apiCalls": 0
}
```

- run 거부 확인: 지정된 3건만 실행, 3/3 기대대로 거부, 각각 종료 코드 1.
  - `node scripts/test-central-story-two-stage-v3.mjs run`: `run <D-0099 이후 전송 승인 결정 ID> 필요`.
  - `node scripts/test-central-story-two-stage-v3.mjs run D-0099`: 같은 ID 조건으로 거부.
  - `node scripts/test-central-story-two-stage-v3.mjs run D-9999`: `결정 기록 없음 또는 중복: D-9999`(기록 없음).
  - 승인 검사에서 종료하며 환경변수 로드·OpenAI 클라이언트 생성·API 호출·run 산출물 쓰기보다 앞이다. 실제 v3 폴더에는 prepare 산출물 4개만 있다. 승인/request/wire/response/result/error/final/summary/REVIEW 파일은 만들지 않았다.
- 보존·남은 문제:
  - 시작 시 `scripts`, `docs/experiments`, `docs/handoffs`, `memory`, `packages/pipeline` 아래 7,810개 파일의 목록·SHA-256을 동결해 대조했다. 변경은 계약·테스트의 끝부분 추가와 이 문서 결과 보고 절, 위 새 파일 5개뿐이다. 운영 골드·원본 골드·시작 시 존재한 기존 실험 폴더는 변경되지 않았다. memory 296개·packages/pipeline 1,774개 파일도 모두 동일하다.
  - memory 수정, git add/commit/stash/checkout 등 git 상태 변경, pipeline 재빌드는 하지 않았다.
  - 실제 모델의 새 2단계 결과·축 품질은 미검증이다. API 미실행이므로 실제 summary.json·REVIEW.md는 생성하지 않았다. report 구현은 위 인메모리 검사로 검증했다.
  - 다음 단계는 Claude의 인계 대비 diff 검토와 별도 전송 승인이다. 구현 중단 사유 없음.

## Claude 검토 (2026-10-08)

- 재현 결과: 전체 테스트 136/136, v3 prepare 재현, v2 prepare 통과, `run` 거부 3/3(인자 없음·D-0099·없는 ID)
- 대상 4문단의 2단계 요청은 v2 요청과 비교해 `input.minimumAxes`(1→2)만 다르다. 지침과 나머지 필드는 같고, `stage2-prompt.md`는 v2와 바이트 단위로 같다.
- 보호 대상 2,107개 파일(v1·v2 결과 포함)은 바뀌지 않았다. 검토 통과.
