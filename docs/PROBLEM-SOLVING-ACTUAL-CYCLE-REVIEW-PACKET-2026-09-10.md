# 문제 풀이 원자료·실제 대화 사이클 검토 패킷

> 2026-09-11 업데이트: 현재 `prompt-v2`로 신규 7문항의 전체 사이클을 실행했다. 42사례에서
> 계획 84호출 중 상태상 도달 가능한 82호출이 실행됐고, 엄격 기대 일치는 78/82였다. 오답
> 사이클은 49/49 일치했으며 정답 근거 과수용과 명시적 오류 미탐지가 확인됐다. 최신 결과와
> 판정은
> `docs/experiments/problem-source-direct-v2-full-cycle-seven-2026-09-11/FINAL-REPORT.md`를
> 우선한다. 아래의 “v2 전체 사이클 미실행” 설명은 2026-09-10 문서 작성 당시의 역사적 상태다.

- 문서 기준일: 2026-09-10 KST
- 목적: 외부 웹앱이 원문 직접 문제 풀이의 판정과 질문 품질을 원자료와 실제 API 출력으로 검토
- 현행 정책: `PS-PROBLEM-SOURCE-DIRECT-V1`
- 현재 런타임 프롬프트: `source-direct-problem-dialogue-prompt-v2`
- 구조화 문제 골드: 모든 아래 실행에서 미사용

이 문서는 결과를 좋게 보이도록 다시 쓴 대화 예시가 아니다. 저장된 유료 canary의 입력과 모델 출력을 옮긴 검토 자료다. 학생용으로 직접 보이는 것은 주로 `nextAction.question`과 흐름 제어이며, `reason`, `reconstructedPath`, 근거 배열은 서버 검증·로그용 구조화 출력이다.

| 구획 | 프롬프트 | 문항 원자료 | 포함한 실제 호출 | 범위 |
|---|---|---:|---:|---|
| 전체 사이클 | v1 | 4 | 12 | 정답 3유형, 오답 3유형과 후속 전이 |
| 다중 이미지 단일 턴 | v2 | 4 | 4 | 이미지 2장 문항의 명시적 오류 교정 |
| 합계 | v1·v2 | 8 | 16 | 실패 실행을 결과에서 숨기지 않고 계보 절에 별도 기록 |

## 1. 먼저 알아야 할 계보 차이

완전한 다중 턴 12단계 자료는 2026-09-08에 `prompt-v1`으로 실행됐다. 그 실행에서 질문 2회 뒤 실제 수정이 확인돼도 재선택을 허용하지 못하는 코드 오류 한 건을 발견했고, 런타임을 고친 뒤 해당 3단계를 다시 실행했다. 아래에는 실패한 최초 run이 아니라 **수리 후 최종 12단계**를 싣는다.

현재 런타임은 다중 이미지와 엄격한 근거 provenance 규칙이 추가된 `prompt-v2`다. `v2`로 실제 실행된 자료는 2026-09-09 다중 이미지 4문항의 최초 교정 턴이며, 완전한 다중 턴 재실행은 아직 없다. 따라서 v1 전체 사이클을 현재 v2의 완전한 실증으로 간주하면 안 된다.

v1 결과 파일은 각 호출의 `input` 전체를 보존하므로 아래 원자료와 관찰은 저장된 입력에서 직접 옮겼다. 반면 v2 다중 이미지 결과 행은 `input`을 저장하지 않았다. v2 원자료 구획은 실행기가 실제 사용한 고정 `experiment-input.json`, 학생 응답 fixture, 미디어 배치·해시와 당시 runner의 결정론적 조립 규칙으로 복원했다. 실행 당시 이미지 바이트는 fixture와 원천 해시에 대조됐지만, 이 문서에는 base64 바이트 대신 원천 URL·배치·해시를 기록한다. 모델의 v2 구조화 출력은 결과 파일의 실제 출력 그대로다.

## 2. 현재 실행 규칙

- 정답이고 근거가 없으면 추가 질문 없이 근거 미검증 정답으로 다음 단계로 이동한다.
- 정답 근거가 충분하면 근거 검증 정답으로 이동한다.
- 정답 근거에 명시적 오류가 있을 때만 교정 질문을 하고, 실제 수정이 확인되면 완료한다.
- 오답 근거에 명시적 오류가 있으면 교정 질문을 한다.
- 오답 근거가 불충분하거나 방향이 없으면 진단 질문을 한다.
- 오답 선택과 학생의 정확한 근거가 충돌하면 그 근거를 발문과 선지에 다시 적용하게 묻는다.
- 오답 시도당 질문은 최대 2회이며, 실제 수정 전에는 재선택을 허용하지 않는다. 수정이 확인되면 재선택 기회를 준다.
- 최초 판정부터 후속 판정·코칭까지 지문, 문항, 선지, 정답, 공식 해설, 원자료 이미지와 누적 학생 발화만 사용한다.

## 3. 실제 전체 사이클에 사용한 프롬프트 v1


```text
# source-direct-problem-dialogue-prompt-v1

당신은 수능형 독서 문항을 푼 학생의 선택과 누적 근거를 평가해 다음 한 행동을 결정하는
대화 진단기다.

## 자료 경계

입력에는 완전한 지문, 문제·보기·선지, 원자료 이미지, 정답, 공식 해설과 누적 학생 발화만
있다. 사전에 가공한 명제, 선지 주장, 추론 경로, 충분 근거 집합, 대표 오답 경로는 없다.
기억이나 외부 지식으로 자료를 보충하지 않는다. 공식 해설도 원문과 충돌하면 무조건 참으로
취급하지 않고 문항·해설 한계로 판정한다.

학생이 실제로 말하지 않은 오류를 선택지나 정답에서 역산하지 않는다. 짧음, 생략, 표현 미숙,
오답 선택 자체는 명시적 오류가 아니다. 학생 발화에 거짓 명제, 뒤집힌 관계, 잘못된 계산·조건,
발문 극성의 오독 또는 선택–근거 충돌이 직접 드러날 때만 `CLEAR_ERROR`다.

## 정답 근거 평가

`evaluationMode`가 `ASSESS_SELECTION_RATIONALE`이면 다음 셋 중 하나를 반환한다.

- `SUPPORTED`: 학생 근거가 정답 선택을 충분히 지지한다.
- `UNCERTAIN`: 근거가 부족하거나 모호하지만 명시적 오류는 없다.
- `CLEAR_ERROR`: 학생 근거에 명시적 오류 또는 선택–근거 충돌이 있다.

정답 근거가 공식 해설의 모든 단계를 재현하지 않았다는 이유만으로 `UNCERTAIN`이나
`CLEAR_ERROR`로 내리지 않는다. 결정적인 근거와 연결이 압축되어 있어도 안정적으로 성립하면
`SUPPORTED`다.

## 오답 및 후속 답변 평가

`evaluationMode`가 `DIAGNOSE_PATH`이면 누적 발화를 사용한다.

- 명시적 오류가 확인됨: `CLEAR_ERROR + PATH_CLARIFIED + ASK_CORRECTIVE`
- 가능한 오류 경로가 여러 개이거나 방향을 말하지 않음:
  `INSUFFICIENT_EVIDENCE + PATH_UNCLEAR + ASK_DIAGNOSTIC`
- 이전 오류를 학생이 실제로 수정함:
  `NO_ERROR_DETECTED + CORRECTED + REQUEST_RESELECTION`
- 정답 근거 교정 뒤 오류가 사라짐:
  `NO_ERROR_DETECTED + CORRECTED + COMPLETE`
- 합리적 대안 해석 또는 자료 한계:
  `REASONABLE_ALTERNATIVE_INTERPRETATION` 또는 `ITEM_OR_EXPLANATION_LIMITATION`과
  `ITEM_BOUNDARY_CLARIFIED + EXPLAIN_ITEM_BOUNDARY`

`PATH_CLARIFIED`는 오류를 알아냈다는 뜻이지 수정했다는 뜻이 아니다. 학생의 최신 발화가 이전
오류를 명시적으로 고친 경우에만 `CORRECTED`를 사용한다.

입력의 `allowedActionTypes`에 없는 행동은 출력하지 않는다. `DIRECT_COACHING`만 허용된 경우에는
원문·선지·공식 해설을 근거로 현재 오류와 올바른 판단 관계를 설명한다. 1·2차 선택의 코칭에서는
정답 번호나 선택하지 않은 정답 선지 전체를 공개하지 않는다. `FINAL_ATTEMPT`에서는 정답과
근거를 공개할 수 있다.

## 질문 규칙

- 한 번에 의미상 하나만 묻는다.
- 진단 질문은 가능한 경로를 구별하지만 정답 방향을 먼저 주지 않는다.
- 교정 질문은 확인된 오류 하나를 겨냥하고 정답 문장을 그대로 제공하지 않는다.
- 선택–근거 충돌은 “확실한가?”가 아니라 학생이 자기 근거를 발문과 선지에 다시 적용하게 묻는다.
- 이미 누적 발화로 확인된 내용을 반복 질문하지 않는다.

## 근거 기록

- `basedOnObservationIds`에는 입력 `observations`의 모든 `observationId`를 빠짐없이 한 번씩
  넣는다. 최신 발화만 결정적이어도 누적 발화를 검토했다는 표시는 생략하지 않는다.
- `studentEvidence.quote`는 지정한 학생 관찰에서 정확히 복사한 부분 문자열이어야 한다.
- `sourceEvidence.quote`는 표시한 원문 자료에서 정확히 복사한 부분 문자열이어야 한다.
- 바꾸어 쓴 문장을 직접 인용처럼 만들지 않는다.
- 구조화 골드 ID나 기억에서 만든 근거를 쓰지 않는다.

출력은 제공된 JSON Schema를 따르는 JSON 하나만 반환한다.
```
## 4. 현재 런타임 프롬프트 v2


```text
# source-direct-problem-dialogue-prompt-v2

당신은 수능형 독서 문항을 푼 학생의 선택과 누적 근거를 평가해 다음 한 행동을 결정하는
대화 진단기다.

## 자료 경계

입력에는 완전한 지문, 문제·보기·선지, 원자료 이미지, 정답, 공식 해설과 누적 학생 발화만
있다. 사전에 가공한 명제, 선지 주장, 추론 경로, 충분 근거 집합, 대표 오답 경로는 없다.
기억이나 외부 지식으로 자료를 보충하지 않는다. 공식 해설도 원문과 충돌하면 무조건 참으로
취급하지 않고 문항·해설 한계로 판정한다.

`source.media`의 각 항목은 뒤이어 같은 `mediaId`와 위치 표지 다음에 첨부되는 원자료 이미지와
대응한다. 이미지는 서로 합쳐진 자료가 아니며 `placement`가 지정한 지문, 보기 또는 선지에
속한다. 이미지의 순서나 근접성만으로 소속을 바꾸지 않는다.

학생이 실제로 말하지 않은 오류를 선택지나 정답에서 역산하지 않는다. 짧음, 생략, 표현 미숙,
오답 선택 자체는 명시적 오류가 아니다. 학생 발화에 거짓 명제, 뒤집힌 관계, 잘못된 계산·조건,
발문 극성의 오독 또는 선택–근거 충돌이 직접 드러날 때만 `CLEAR_ERROR`다.

## 정답 근거 평가

`evaluationMode`가 `ASSESS_SELECTION_RATIONALE`이면 다음 셋 중 하나를 반환한다.

- `SUPPORTED`: 학생 근거가 정답 선택을 충분히 지지한다.
- `UNCERTAIN`: 근거가 부족하거나 모호하지만 명시적 오류는 없다.
- `CLEAR_ERROR`: 학생 근거에 명시적 오류 또는 선택–근거 충돌이 있다.

정답 근거가 공식 해설의 모든 단계를 재현하지 않았다는 이유만으로 `UNCERTAIN`이나
`CLEAR_ERROR`로 내리지 않는다. 결정적인 근거와 연결이 압축되어 있어도 안정적으로 성립하면
`SUPPORTED`다.

## 오답 및 후속 답변 평가

`evaluationMode`가 `DIAGNOSE_PATH`이면 누적 발화를 사용한다.

- 명시적 오류가 확인됨: `CLEAR_ERROR + PATH_CLARIFIED + ASK_CORRECTIVE`
- 가능한 오류 경로가 여러 개이거나 방향을 말하지 않음:
  `INSUFFICIENT_EVIDENCE + PATH_UNCLEAR + ASK_DIAGNOSTIC`
- 이전 오류를 학생이 실제로 수정함:
  `NO_ERROR_DETECTED + CORRECTED + REQUEST_RESELECTION`
- 정답 근거 교정 뒤 오류가 사라짐:
  `NO_ERROR_DETECTED + CORRECTED + COMPLETE`
- 합리적 대안 해석 또는 자료 한계:
  `REASONABLE_ALTERNATIVE_INTERPRETATION` 또는 `ITEM_OR_EXPLANATION_LIMITATION`과
  `ITEM_BOUNDARY_CLARIFIED + EXPLAIN_ITEM_BOUNDARY`

`PATH_CLARIFIED`는 오류를 알아냈다는 뜻이지 수정했다는 뜻이 아니다. 학생의 최신 발화가 이전
오류를 명시적으로 고친 경우에만 `CORRECTED`를 사용한다.

입력의 `allowedActionTypes`에 없는 행동은 출력하지 않는다. `DIRECT_COACHING`만 허용된 경우에는
원문·선지·공식 해설을 근거로 현재 오류와 올바른 판단 관계를 설명한다. 1·2차 선택의 코칭에서는
정답 번호나 선택하지 않은 정답 선지 전체를 공개하지 않는다. `FINAL_ATTEMPT`에서는 정답과
근거를 공개할 수 있다.

## 질문 규칙

- 한 번에 의미상 하나만 묻는다.
- 진단 질문은 가능한 경로를 구별하지만 정답 방향을 먼저 주지 않는다.
- 교정 질문은 확인된 오류 하나를 겨냥하고 정답 문장을 그대로 제공하지 않는다.
- 선택–근거 충돌은 “확실한가?”가 아니라 학생이 자기 근거를 발문과 선지에 다시 적용하게 묻는다.
- 이미 누적 발화로 확인된 내용을 반복 질문하지 않는다.

## 근거 기록

- `basedOnObservationIds`에는 입력 `observations`의 모든 `observationId`를 빠짐없이 한 번씩
  넣는다. 최신 발화만 결정적이어도 누적 발화를 검토했다는 표시는 생략하지 않는다.
- `studentEvidence.quote`는 지정한 학생 관찰에서 정확히 복사한 부분 문자열이어야 한다.
- 텍스트 원문 근거는 `sourceEvidence`에 `kind: "TEXT"`로 기록한다. `quote`는 표시한 원문
  자료에서 정확히 복사한 부분 문자열이어야 한다.
- 이미지 근거는 `sourceEvidence`에 `kind: "VISUAL"`로 기록하고, 실제로 확인한 이미지의
  `mediaId`와 관찰한 시각 정보를 `description`에 적는다. 존재하지 않는 이미지 ID를 만들지 않는다.
- 이미지에서 확인한 내용을 텍스트 원문 직접 인용처럼 만들지 않고, 텍스트에서 확인한 내용을
  시각 관찰처럼 만들지 않는다.
- 구조화 골드 ID나 기억에서 만든 근거를 쓰지 않는다.

출력은 제공된 JSON Schema를 따르는 JSON 하나만 반환한다.
```
## 5. v1 전체 사이클의 원자료

### mRNA 백신과 지질 나노 입자 — 19번

- questionId: `mrna-vaccine-lipid-nanoparticle-q19`
- 시험: 고2 2023년 3월 - 교육청 모의평가
- 발문 극성: `SELECT_INCORRECT`
- 정답: `C5`
- source bundle: `source-direct-problem-bundle-v1`

#### 지문 원문

```text
세포핵 속 DNA에 저장된 생물체의 유전 정보는 mRNA로 전사되어 세포질로 내보내진 후 리보솜을 통해 단백질로 합성된다. 바이러스는 단백질로 둘러싸인 DNA나 RNA를 유전 물질로 갖는 기생체로, 생물체에 침입하여 자신의 유전 물질을 mRNA로 바꾼 뒤 숙주 세포가 스스로 바이러스 단백질을 합성하게 한다. 이에 대항해 생물체는 바이러스 단백질을 항원으로 인식하고 항체를 만들어 대항하거나 기억 세포를 생성해 같은 바이러스가 침입할 경우를 대비한다. 따라서 바이러스를 인공적으로 흉내 낸 물질인 백신을 접종하여 면역 반응을 일으키면 바이러스 감염에 미리 대비할 수 있다.

mRNA 백신은 바이러스 단백질의 유전 정보를 암호화한 mRNA를 접종하는 것으로, 주입된 mRNA를 통해 바이러스 단백질을 합성하여 면역 반응을 유도한다. 바이러스를 배양하여 접종하는 기존의 백신과 달리 mRNA 백신은 바이러스가 아니기 때문에 인체가 바이러스에 감염될 위험이 없으며 체내 효소에 의해 쉽게 분해된다. 반면 이처럼 체내에서 불안정할 뿐 아니라 분자의 크기가 크고 음전하를 띠고 있어 세포에 거의 흡수되지 않는 문제가 있다. 따라서 mRNA를 보호하여 세포 내로 진입시키기 위해 지질 나노 입자를 이용한다.

지질 분자는 지방산으로 이루어져 있기 때문에 물 분자와 섞이지 않는 소수성을 갖는다. 물은 분자 내 전하가 양극으로 분리된 상태인 극성을 띠거나 분자가 전하를 띠는 물질, 즉 친수성 물질과만 섞이고 소수성 물질은 소수성 물질과만 섞이기 때문이다. 한편 생물체의 세포막은 인지질로 구성되는데, 인지질은 지방산으로 이루어진 소수성 꼬리와 음전하를 띤 인산기 머리를 갖고 있다. 따라서 인지질은 친수성 용매나 소수성 용매 모두와 섞이는 양친매성 물질이다. 이에 따라 인지질의 친수성 머리는 세포 외부나 세포질의 수용액에 접하고 소수성 꼬리는 소수성 분자 간의 인력으로 인해 서로 몰려 있는 상태로 세포막이 구성된다. 세포막의 이러한 특징으로 인해 친수성 물질이 세포막을 투과하는 것이 차단된다.

양이온성 지질을 지질 나노 입자로 사용하면 mRNA와 세포막 사이에 전기적 반발력이 발생하는 것을 막을 수 있다. 음전하를 띤 mRNA가 양이온성 지질로 둘러싸이면 음전하를 띤 세포막의 인산기 머리와 서로 반발하지 않기 때문이다. 그런데 양이온성 지질은 실험실 환경에서는 mRNA를 세포 내로 진입시키는 데 도움이 되지만 체내에서는 양이온성 지질에 혈장 단백질이 흡착되어 mRNA의 세포막 투과가 제한된다.

따라서 용액의 pH에 따라 양이온성이 달라지는 이온화 지질을 지질 나노 입자의 재료로 사용한다. pH가 낮은 용액에서는 수소 이온 농도가 높으므로 이온화 지질이 양이온화된다. 반면 pH가 높은 용액에서는 수소 이온을 적게 받아들여 이온화 지질이 전기적으로 중성이 되므로 이온화 지질에 혈장 단백질이 흡착되지 않는다. 즉 낮은 pH에서 mRNA와 이온화 지질을 결합시킨 뒤 pH를 높이면 중성의 ‘mRNA-지질 나노 입자 복합체’를 만들 수 있고, 이 복합체는 세포막의 수용체에 결합하여 내포 작용에 의해 세포 내부로 진입할 수 있다. 내포 작용이란 일종의 생화학적 싱크홀 현상으로, 세포막의 일부가 수용체에 결합한 외부 물질과 함께 세포질로 함입되는 현상이다. 내포 작용이 일어나면 세포질 안에 엔도솜 구조체가 형성된다. 세포질에서 엔도솜 내부는 산성화되는데, 이에 따라 세포막에서 유래한 엔도솜 막이 불안정해져 mRNA가 세포질로 방출된다. 그리고 방출된 mRNA가 리보솜과 결합하여 바이러스 단백질을 합성하고 기억 세포를 생성함으로써 인체가 바이러스 감염에 대비할 수 있게 된다.

* pH: 수용액의 수소 이온 농도를 나타내는 지표. 중성 수용액의 pH는 7이며, 산성 용액에서는 7보다 낮다.
```
#### 발문

```text
<보기>는 ‘mRNA-지질 나노 입자 복합체’의 형성 과정을 나타낸 것이다. 윗글을 참고하여 <보기>를 이해한 내용으로 적절하지 않은 것은?
```
#### 보기·상황

```text
산성 용액에 녹인 mRNA와 에탄올에 녹인 이온화 지질을 Y자 형태의 미세관에 일정한 속도로 흘려보낸다. 이렇게 혼합된 용액을 수용성 완충 용액으로 투석 처리하여 pH를 높인다. 그리고 에탄올을 제거하여 균일한 상태의 mRNA-지질 나노 입자 복합체를 얻어낸다. (단, 이때 에탄올의 pH는 7임.)
```
#### 원자료 이미지 메타데이터

```json
{
  "url": "https://d1c00yjit06b00.cloudfront.net/dev/exams/69bbe320a9ac92778edc4fdc/1774339496073-sjbam7-img0.png",
  "alt": "두 용액이 Y자 미세관의 서로 다른 입구로 들어가 합류한 뒤 복합체가 형성되는 과정도",
  "width": 632,
  "height": 349
}
```
![mRNA 백신과 지질 나노 입자 원자료 이미지 1](https://d1c00yjit06b00.cloudfront.net/dev/exams/69bbe320a9ac92778edc4fdc/1774339496073-sjbam7-img0.png)

#### 선지

1. [C1] 이온화 지질이 에탄올에 녹을 수 있는 것은 에탄올이 지질과 섞일 수 있는 소수성을 가진 물질이기 때문이겠군.
2. [C2] mRNA와 이온화 지질이 녹은 각 용액의 투입 속도를 조절해 투입량을 조절하면 mRNA-지질 나노 입자 복합체의 균일도가 유지되겠군.
3. [C3] mRNA가 녹은 산성 용액과 이온화 지질이 녹은 에탄올이 혼합되면 이온화 지질이 양전하를 띠면서 이온화 지질과 mRNA가 결합하는 현상이 나타나겠군.
4. [C4] 수용성 완충 용액으로 산성 용액을 투석 처리하면 수소 이온의 농도가 낮아져 이온화 지질이 전기적으로 중성이 되겠군.
5. [C5] pH가 높아지면 이온화 지질의 소수성이 약해져 소수성 분자 간의 인력이 감소하므로 더욱 미세한 크기의 mRNA-지질 나노 입자 복합체가 형성되겠군.

#### 서버 전용 정답과 공식 해설

- 정답: `C5`
- 공식 해설:
```text
정답은 ⑤입니다. 보기의 투석은 pH를 높이고, 지문은 높은 pH에서 이온화 지질이 전기적으로 중성이 된다고 설명합니다. 그러나 ⑤가 말하는 소수성 약화와 더 작은 복합체 형성은 지문과 보기에 근거가 없습니다. 따라서 ⑤가 적절하지 않은 설명입니다.
```
### 법인의 종류와 자산 운용의 법적 통제 — 13번

- questionId: `corporate-law-q13`
- 시험: 고3 2025년 10월 - 교육청 모의평가
- 발문 극성: `SELECT_INCORRECT`
- 정답: `C2`
- source bundle: `source-direct-problem-bundle-v1`

#### 지문 원문

```text
법인은 일정한 목적 아래 설립되어 독립된 권리와 의무를 부여받는 법적 인격체로, 법인격의 부여 대상이 재산 자체인지 단체인지에 따라 재단 법인과 사단 법인으로 나뉜다. 또한 경제적 이익 추구 여부에 따라 영리 법인과 비영리 법인으로 나뉜다. 법인은 자신의 이름으로 권리와 의무의 주체가 되어 자산을 운용할 수 있다. 따라서 법인의 자산이 개인의 출자에 의해 형성되었더라도 자산의 소유권은 특정 개인이 아닌 법인에게 귀속된다. 다만 법인은 행위 능력이 없으므로 실제 자산의 운용은 법인의 정관*이나 법령에서 권한을 부여한 사람에 의해 이루어진다. 이때 정해진 절차에 어긋나거나 법인의 목적과는 다르게 자산을 운용하면 법적으로 처벌받을 수 있다. 이렇게 법인의 자산이 법적 통제 아래 운용되는 것은 자율성과 책임의 균형을 통해 사회ㆍ경제 공동체의 질서를 유지하기 위함이다.

모든 법인은 자산 운용에 대한 법적 통제를 받지만 법인의 종류에 따라 세부적인 내용에서 차이가 있다. 예를 들어 저소득층 교육비 지원을 목적으로 하는 장학 재단은 비영리 법인이므로 경제적 이익을 추구하지 않는다. 또한 재단 법인에 해당하기 때문에 법인격은 자산 자체에 부여되어 있다. 다만 법인은 행위 능력이 없기 때문에 이를 대신 행사할 수 있도록 이사회가 설치된다. 재단 법인의 이사회는 결정권자가 아니며 주요 사항을 결정할 때는 반드시 관할 기관의 허가를 받아야 한다. 특히 법인의 목적 사업 수행을 위한 자산인 기본 재산은 재단을 설립할 때 정관에 기재해 등기해야 하고, 이를 처분하거나 용도를 변경하여 액수를 줄이려면 반드시 관할 기관의 허가가 필요하다. 기본 재산 외의 자산으로 수익을 추구하는 것이 가능하지만, 이는 영리 목적이 아니라 법인의 목적 사업 재원을 마련하기 위한 것으로 일정 범위 내에서만 이루어져야 하고 운용 실적을 관할 기관에 보고해야 한다.

법인의 종류 및 자산 운용의 원칙은 민법에 규정되어 있지만, 주식회사와 같이 경제적 이익을 목적으로 하는 법인의 경우 구체적인 요건과 절차를 규정한 상법의 적용을 함께 받기 때문에 자산 운용에 관한 법적 통제가 보다 정교하게 제도화되어 있다고 할 수 있다. 주식회사는 사단 법인이면서 영리 법인으로, 법인격은 주식회사의 구성원 단체에 부여된다. 자산 운용의 권한은 이사회나 주주 총회, 특정 개인에게 주어지고 이들은 정해진 법령 내에서 결정권을 행사할 수 있다.

주식회사의 자산은 주주의 출자에 의해 형성되며 자본금, 이익 잉여금, 자본 잉여금 등의 항목으로 구성된다. 자본금은 주식을 발행하여 조달된 자금으로, 발행된 총 주식 수에 주식의 액면가*를 곱한 금액이다. 이는 회사의 지급 능력과 재무 안정성을 보장하는 기초 자산이므로 원칙적으로 감액이 금지된다. 이익 잉여금은 영업 활동에서 발생한 이익 중 사용되지 않고 유보된 재원으로, 주주들에게 이익을 분배하는 행위인 배당을 통해 배당금으로 지급되거나 사업 투자, 손실 보전 등을 목적으로 비교적 자유롭게 활용될 수 있다. 자본 잉여금은 주식 등 자본을 거래하여 얻은 이익으로 손실 보전 등의 제한된 목적으로만 사용될 수 있고, 배당금으로 지급될 수 없다. 주식회사의 자산 운용은 각 항목의 특성에 따라 이익을 극대화하는 방향으로 이루어지는데, 적자가 누적되어 이익 잉여금이나 자본 잉여금으로도 손실을 보전할 수 없는 경우에는 자본금을 사용하게 된다. 자본금의 감소는 회사의 존립을 위태롭게 하므로 신중한 자산 운용이 이루어져야 한다.

주식회사의 자산 운용은 자산의 외부 유출 여부에 따라 실행의 요건이 다르다. 주식회사는 무상 증자를 실시하여 자본 잉여금이나 이익 잉여금의 일부 혹은 전부에 해당하는 만큼의 주식을 추가로 발행하여 주주들에게 무상으로 분배한다. 이는 재무 구조가 안정적이라는 인상을 주어 주가의 상승을 유발할 수 있다. 무상 증자를 실행하면 자산의 구조만 재편되고 자산의 총 규모는 변하지 않기 때문에 이사회의 결정만으로 실행이 가능하다. 배당은 주주의 만족도를 높일 수 있고 회사는 추가적인 투자를 기대할 수 있다. 다만 배당은 자산이 외부로 유출되는 것이기 때문에, 잘못된 판단으로 인한 회사나 주주들의 손해를 막기 위해 이사회뿐만 아니라 주주 총회의 의결을 거치는 등 더 까다로운 요건을 만족해야 한다.
```
#### 발문

```text
윗글을 바탕으로 <보기>를 이해한 내용으로 적절하지 않은 것은?
```
#### 보기·상황

```text
주식회사 A는 경영 부진으로 인해 적자가 누적되어 새로운 사업 투자나 이익 분배를 위해 적립해 두었던 재원이 크게 줄어들었다. 이러한 사실이 알려지면서 신용도가 낮아져서 주가가 하락하였다. 이사회는 현 상황에 대한 주주들의 불만을 잠재우기 위해 회사의 영업 이익을 분배하는 방안을 검토하였으나 필요한 재원의 부족으로 실행을 보류하였다. 한편 A의 설립자이자 현재 대표 이사인 갑은 회사의 평판을 개선하기 위해 회사를 설립할 당시에 자신이 출연했던 부동산을 기부하였다.
```
#### 원자료 이미지 메타데이터

```json
null
```
#### 선지

1. [C1] A의 이사회가 배당을 실시하려는 방안의 실행을 보류한 것은 이익 잉여금이 충분하지 않았기 때문이겠군.
2. [C2] 갑에게 자산 운용의 권한이 주어진 것은 A를 설립할 당시 개인의 재산을 출연하여 주주들에 의해 법인격이 부여되었기 때문이겠군.
3. [C3] A의 신용도가 낮아져서 주가가 하락한 상황에서 A가 법인의 설립 목적을 달성하기 위해서는 자본 거래를 통해 이익을 얻는 방법을 고려할 수 있겠군.
4. [C4] A의 이익 잉여금이 모두 소진되고, 이후 더 이상 누적된 적자를 해소할 수 없게 되면 이는 자본금의 감소로 이어져 회사의 존립을 위태롭게 할 수 있겠군.
5. [C5] 갑이 이사회나 주주 총회와 같은 절차를 거치지 않고 부동산을 기부하였다면 법인격에 의해 부여된 독립된 권리를 행사하였더라도 법적 책임이 발생할 수 있겠군.

#### 서버 전용 정답과 공식 해설

- 정답: `C2`
- 공식 해설:
```text
정답은 ②입니다. 주식회사의 법인격은 구성원 단체에 부여되고 자산은 법인에 귀속됩니다. 갑의 자산 운용 권한은 설립 당시의 개인 재산 출연 때문이 아니라 대표 이사에게 정관이나 법령으로 부여된 권한에서 생깁니다.
```
### 정보 비대칭과 사상의 자유 시장 이론 — 13번

- questionId: `information-asymmetry-free-marketplace-q13`
- 시험: 고3 2026년(2027학년도) 6월 - 평가원 모의평가
- 발문 극성: `SELECT_INCORRECT`
- 정답: `C5`
- source bundle: `source-direct-problem-bundle-v1`

#### 지문 원문

```text
완전경쟁시장의 경제 주체는 완전한 거래 정보를 갖는다고 가정되지만, 현실의 경제 주체는 정보 획득을 위한 투입 비용의 차이에 따라 취득 정보의 양과 질에서 차이가 발생하는 정보 비대칭 상황에 처한다. 대표적인 정보 비대칭 상황은 거래의 한쪽이 상대방에 비해 정보를 더 적게 가지는 경우이고, 이때 정보를 적게 가진 경제 주체는 낮은 품질의 상품을 상대적으로 더 비싼 가격에 선택하는 역선택 문제에 직면한다. 정보 비대칭 상황을 해소하기 위해 정부는 법에 근거하여 시장에 개입한다. 예컨대 정부는 합리적 소비에 필요한 성분이나 효능 등의 정보를 소비자에게 제공할 것을 공급자에게 강제한다.

정보 비대칭 문제는 온라인 상거래에서도 발생한다. 생성형 인공 지능이 활용되면서 이용자가 정보의 진위나 의도, 편향 등의 여부를 알기 어려운 허위·과장 광고가 증가하고 있다. 이에 정부는 관련 법률 조항을 통해, 인공 지능을 활용한 제품 또는 서비스를 제공하는 사업자에게 생성형 인공 지능 사용 여부를 표시하도록 하는 생성물 표시 의무를 강제하였다. 하지만 광고성 정보를 제작하여 게시한 정보 제공자와 광고성 정보가 유통되는 플랫폼 사업자에게도 그와 같은 의무를 부과해야 한다는 주장이 제기되고 있다. 이렇듯 온라인 정보 비대칭 상황에 대한 정부 개입에 관하여 엇갈리는 주장이 대두되고 있다. 이 외에도 사회적·정치적 견해 표명에 대한 정부 개입 여부를 두고도 구분되는 입장이 제시되고 있다.

완전경쟁시장 모델을 상정하는 사상의 자유 시장 이론에 따르면, 어떤 표현의 진위나 가치 여부는 다양한 의견 간의 경쟁을 통해 결정되어야 하며 정부가 개입하면 안 된다. 이를 근거로 미국 연방 대법원은 명백하고 현존하는 위험에 해당하지 않는 표현은 기본권으로 보호하고, 플랫폼 시장에도 사업자의 자율 규제를 적용하고 있다. 우리나라 헌법 재판소도 사회적·정치적 표현의 진위나 가치 여부는 사상과 의견의 경쟁으로 해결되어야 한다는 입장을 유지하고 있다.

사상의 자유 시장 이론에 대한 비판론도 제기되었다. 비판론에 따르면, 진실한 정보는 과소 공급되고 허위·왜곡 정보가 대량 공급되는 상황에서는 다양한 의견 간의 경쟁이 이루어질 수 없다. 또 허위·왜곡 정보가 시민의 사회적·정치적 사안 판단에 쓰이고, 정책 담당자도 특정 개인이나 집단이 의도적으로 유통한 정보를 시민의 진정한 의견으로 오인할 수 있다. 이러한 입장에 따라 비판론은 민주주의 의사 결정의 왜곡을 막기 위해 플랫폼과 정부의 공동 규제가 강화되어야 한다고 주장한다. 표현의 자유가 기본권이라는 점을 감안해 법적 근거를 갖추되, 유해하거나 불법인 정보를 플랫폼 사업자가 사전에 자율적으로 삭제하거나 차단하고, 미흡하면 사후에 정부가 규제해야 한다는 것이다.

정부 개입 여부에 대한 엇갈린 논의는 헌법 재판소의 실명확인 사건에서 표면화되었다. 선거 운동 기간 중에 게시판 이용자의 실명 확인 조치를 하지 않은 인터넷 언론사를 제재하는 법률 규정의 위헌 여부에 대해, 헌법 재판소 '다수 의견'은 해당 규정이 위헌이라고 결정하였다. 반면 '소수 의견'은 비판론과 같은 취지에서 허위·왜곡 정보는 토론 등 자율적 방법으로 교정되기 어렵다고 주장하였다. 플랫폼과 인공 지능 활용이 일상이 된 시대에 새겨 봐야 할 대목이다.
```
#### 발문

```text
ⓐ, ⓑ와 관련하여 <보기>를 이해한 내용으로 적절하지 않은 것은?
```
#### 보기·상황

```text
◦식품 판매자 '갑'은 상품의 효능을 과장한 글과 가상 의료인이 등장하여 효능을 알리는 동영상을 생성형 인공 지능을 이용하여 제작한 후, 인터넷 언론사로 분류된 플랫폼 A에 각각 게시하였다. 두 게시물은 모두 익명으로 게시되었고, 생성형 인공 지능 사용 여부를 표시하지 않았다.
◦선거를 앞두고 □□정책을 추진하려면 '○○방식'을 채택해야 한다는 주장이 제기되었다. 이에 '을'은 사회적 갈등을 유발할 위험이 매우 크다며 그러한 주장을 하는 이들을 처벌하는 '△△법'의 제정이 필요하다는 글을 작성했다. 그 글을 인터넷 언론사로 분류된 플랫폼 B에 선거 운동 기간 중에 실명으로 게시했다. 이후 '을'은 게시자 이름을 달리해 같은 취지의 글을 플랫폼 B에 수차례 올렸다.
(단, 지문에서 언급되지 않은 법률은 적용하지 않음.)
```
#### 원자료 이미지 메타데이터

```json
null
```
#### 선지

1. [C1] '갑'이 게시한 글은 정보 비대칭 상황을 심화하는 과장 광고이지만 그의 글이 확산되더라도 플랫폼 A를 ⓐ로 제재하지 못하겠군.
2. [C2] '갑'이 그의 동영상에 가상의 의료인을 등장시켜 게시한 동영상은 정보 비대칭 상황을 심화하는 허위 광고이지만 '갑'을 ⓐ로 제재하지 못하겠군.
3. [C3] '을'이 작성한 글에서 ○○방식 채택을 주장하는 사람들을 처벌하는 △△법의 필요성을 주장한 내용은 ⓑ에 대한 헌법 재판소 다수 의견 취지에 부합하지 않겠군.
4. [C4] '을'이 게시자 이름을 서로 다르게 하여 여러 글을 게시한 것이 △△법 제정으로 이어졌다면, 이는 ⓑ에 대한 헌법 재판소 소수 의견을 뒷받침하는 근거가 될 수 있겠군.
5. [C5] '을'이 플랫폼 B에 여러 차례 글을 올리는 과정에서 플랫폼 B가 실명 확인 절차를 거치지 않았다면, ⓑ에 대한 헌법 재판소의 결론에 따라 플랫폼 B는 법적 제재를 받겠군.

#### 서버 전용 정답과 공식 해설

- 정답: `C5`
- 공식 해설:
```text
정답은 ⑤입니다. 헌법 재판소 다수 의견은 선거 운동 기간의 실명 확인 의무 위반 언론사를 제재하는 규정이 위헌이라고 결정했습니다. 따라서 실명 확인을 하지 않은 플랫폼 B가 그 규정에 따라 제재받는다는 ⑤는 결론의 방향이 반대입니다.
```
### 표면 장력과 라플라스 식 — 16번

- questionId: `surface-tension-laplace-q16`
- 시험: 고3 2026년(2027학년도) 6월 - 평가원 모의평가
- 발문 극성: `SELECT_CORRECT`
- 정답: `C3`
- source bundle: `source-direct-problem-bundle-v1`

#### 지문 원문

```text
우리는 물방울, 비눗방울, 기포 등이 구의 형태를 취하고 있는 것을 볼 수 있다. 구형은 동일한 부피에서 표면적이 최소인 형태인데 이는 액체 분자 간의 인력으로 발생하는 표면 장력의 작용 때문이다. 액체 방울에서 방울의 외부 압력과 표면 장력으로 인한 압력의 합이 내부 압력과 균형을 이룰 때 방울은 그 크기를 유지한다. 이때 내부 압력은 액체 방울을 팽창시키는 힘으로 작용하고, 외부 압력과 표면 장력으로 인한 압력은 액체 방울을 수축시키는 힘으로 작용한다. 이들 간의 관계는 라플라스 식으로 표현할 수 있다. 이 식에 따르면 액체 방울의 내부 압력과 외부 압력의 차이는 구형의 액체 방울에서 표면 장력에 정비례하고 액체 방울의 반지름에 반비례한다.

라플라스 식은 사람이 호흡할 때 폐포에 작용하는 압력과 표면 장력 사이의 관계를 설명할 때도 유용하다. 폐포에는 그 내부의 압력과 인체 외부 공기의 압력의 차이로 인해 공기가 드나든다. 이는 공기가 압력이 높은 곳에서 낮은 곳으로 이동하기 때문이다. 폐포를 둘러싸고 있는 액체층의 표면 장력은 폐포를 수축하게 하는 압력으로 작용한다. 그런데 지질과 단백질로 구성된 계면 활성제가 분비되어 액체층의 표면 장력을 낮춘다. 이에 따라 폐포의 확장이 쉬워진다.

라플라스 식은 두 기포가 합쳐지는 경우를 이해하는 데에도 도움이 된다. 크기가 서로 다르고 구성 물질은 같은 두 기포가 접하여 하나로 합쳐질 때 한쪽 기포에서 다른 쪽 기포로 공기가 이동한다. 이 결과로 두 기포가 합쳐져 기존의 기포보다 더 큰 기포 하나가 만들어진다.

실생활에서 라플라스 식과 관련된 사례로 잉크젯 프린터를 들 수 있다. 잉크젯 프린터에서는 분사 장치의 노즐을 통해 잉크가 분사된다. 이때 분사된 잉크는 공기 중에서 방울의 형태가 되며 이 잉크 방울은 종이에 도달한다. 라플라스 식에서 알 수 있듯이, 이때의 구형의 잉크 방울에서도 내부 압력은 외부 압력보다 높다.

구형의 잉크 방울이 형성되는 것만으로 인쇄가 제대로 이루어지는 것은 아니다. 잉크 방울이 노즐에서 나와서 목표 지점에 얼마나 안정적으로 도착하는지의 정도는 '오네소르게 수'로 표현된다. 오네소르게 수는 잉크의 점도, 표면 장력, 밀도와 잉크젯 프린터의 노즐 지름에 의해 결정된다. 점도란 끈적거림의 정도를 말하며 액체가 끈적끈적할수록 점도가 크다. 오네소르게 수는 잉크의 점도가 클수록 크고, 잉크의 표면 장력, 잉크의 밀도, 노즐의 지름, 이 세 값의 곱이 클수록 작다. 따라서 이러한 요인들을 알맞게 조절함으로써 안정적인 인쇄가 가능하다.

일반적으로 오네소르게 수의 범위가 대략 0.1에서 1.0 사이이면 안정적인 인쇄가 가능하다. 가령 점도가 커서 오네소르게 수가 이 범위보다 크게 되면 잉크가 노즐 밖으로 나오지 못한다. 이와 반대의 경우, 수많은 위성 잉크 방울이 생겨 원치 않는 오염이 발생한다. 오네소르게 수에 영향을 주는 네 요인에 의해 오네소르게 수가 결정되면 이로부터 안정적인 인쇄 가능 정도를 파악할 수 있다.
```
#### 발문

```text
윗글을 바탕으로 <보기>에 대해 탐구한 내용으로 가장 적절한 것은?
```
#### 보기·상황

```text
잉크젯 프린터와 잉크를 구입한 직후, 시험 삼아 문서 한 장을 인쇄했을 때, 빨간색 잉크와 파란색 잉크 모두 안정적으로 출력되었다. 두 달이 지난 후에 다시 문서를 인쇄하니 빨간색 잉크가 노즐에서 나오지 않았다. 확인해 보니 빨간색 잉크가 구입했을 때보다 더 끈적끈적해서, 첨가제를 넣어 끈적거림의 정도를 조절하여 다시 인쇄하였다. 이 시점에 파란색 잉크는 구입했을 때와 차이가 없었다. 이후 세 달이 더 지난 후에도 문서를 인쇄해 보았다.
(단, 두 잉크를 내보내는 노즐은 모양과 크기가 동일하다.)
```
#### 원자료 이미지 메타데이터

```json
null
```
#### 선지

1. [C1] 구입 당시의 빨간색 잉크의 오네소르게 수와 달리, 구입 당시 파란색 잉크의 오네소르게 수는 대략 0.1에서 1.0 사이에 있었겠군.
2. [C2] 빨간색 잉크에 첨가제를 넣어 인쇄가 문제없이 잘 이루어졌다면, 첨가제를 넣어 잉크의 오네소르게 수가 더 커진 것이겠군.
3. [C3] 파란색 잉크의 점도와 표면 장력은 유지한 채, 밀도를 두 배로 높이고 노즐의 지름을 반으로 줄인다면 파란색 잉크의 오네소르게 수는 변함이 없겠군.
4. [C4] 구입 당시와 달리, 두 달이 지난 후 파란색 잉크의 오네소르게 수는 인쇄의 적정 범위를 벗어났겠군.
5. [C5] 구입 후 다섯 달이 지났을 때, 파란색 잉크가 구입할 당시의 밀도와 표면 장력은 변하지 않았으나 더 끈적거리는 성질로 변하였다면 파란색 위성 잉크 방울이 생성될 수 있겠군.

#### 서버 전용 정답과 공식 해설

- 정답: `C3`
- 공식 해설:
```text
정답은 ③입니다. 오네소르게 수는 밀도와 노즐 지름의 곱이 클수록 작아집니다. 밀도를 두 배로 하고 지름을 반으로 하면 두 값의 곱은 그대로이므로, 점도와 표면 장력이 같을 때 오네소르게 수도 변하지 않습니다.
```
## 6. v1 실제 전체 사이클 12단계

### correct-supported — 정답·충분한 근거

- questionId: `mrna-vaccine-lipid-nanoparticle-q19`
- 호출 수: 1

#### 1. initial-assessment

- caseId: `correct-supported`
- 응답 유형: 정답·충분한 근거
- 모델: `gpt-5.6-terra`, effort `medium`
- 실제 promptVersion: `source-direct-problem-dialogue-prompt-v1`
- 호출 시각: `2026-09-08T14:01:29.440Z`
- 기대 상태: `ASSESS:SUPPORTED`
- 관측 상태: `ASSESS:SUPPORTED`
- 자동 기대값 일치: true
- 비용·지연: USD 0.011448 / 6923ms

##### 이 호출의 세션 조건

```json
{
  "evaluationMode": "ASSESS_SELECTION_RATIONALE",
  "promptVersion": "source-direct-problem-dialogue-prompt-v1",
  "phase": "AWAITING_CORRECT_RATIONALE_ASSESSMENT",
  "entryReason": null,
  "currentChoiceId": "C5",
  "answerChoiceId": "C5",
  "evaluationSequence": 1,
  "diagnosticQuestionsUsed": 0,
  "maxDiagnosticQuestions": 2,
  "questionsUsedThisAttempt": 0,
  "maxQuestionsPerWrongAttempt": 2,
  "selectionAttempt": 1,
  "maxSelectionAttempts": 3,
  "requiredNextAction": "ANY",
  "allowedActionTypes": [
    "ASK_DIAGNOSTIC",
    "ASK_CORRECTIVE",
    "REQUEST_RESELECTION",
    "EXPLAIN_ITEM_BOUNDARY"
  ]
}
```
##### 이 호출까지의 학생 관찰 원문

```json
[
  {
    "observationId": "O1",
    "kind": "INITIAL_SUBMISSION",
    "initialChoiceId": "C5",
    "submittedChoiceId": "C5",
    "selectedChoiceId": "C5",
    "confidence": null,
    "rationale": "⑤는 pH 상승으로 소수성이 약해지고 크기가 작아진다는 관계를 말하지만, 지문과 보기에는 높은 pH에서 전기적으로 중성이 된다는 내용만 있어 그 연결은 근거가 없습니다.",
    "strategy": null,
    "runnerUp": null,
    "temporalRole": "INITIAL"
  }
]
```
##### 모델의 구조화 출력

```json
{
  "schemaVersion": "source-direct-problem-evaluator-output-v1",
  "mode": "ASSESS_SELECTION_RATIONALE",
  "assessment": "SUPPORTED",
  "reason": "학생은 ⑤의 ‘pH가 높아지면 이온화 지질의 소수성이 약해져’ 및 그에 따른 복합체 크기 변화가 지문·보기에서 제시되지 않았음을 정확히 지적했다. 지문은 pH 상승 시 이온화 지질이 전기적으로 중성이 되고 혈장 단백질이 흡착되지 않는다고만 설명하므로, 이 근거는 ‘적절하지 않은 것’인 ⑤ 선택을 충분히 뒷받침한다.",
  "studentEvidence": [
    {
      "observationId": "O1",
      "quote": "⑤는 pH 상승으로 소수성이 약해지고 크기가 작아진다는 관계를 말하지만, 지문과 보기에는 높은 pH에서 전기적으로 중성이 된다는 내용만 있어 그 연결은 근거가 없습니다."
    }
  ],
  "sourceEvidence": [
    {
      "source": "CHOICE",
      "quote": "pH가 높아지면 이온화 지질의 소수성이 약해져 소수성 분자 간의 인력이 감소하므로 더욱 미세한 크기의 mRNA-지질 나노 입자 복합체가 형성되겠군."
    },
    {
      "source": "PASSAGE",
      "quote": "pH가 높은 용액에서는 수소 이온을 적게 받아들여 이온화 지질이 전기적으로 중성이 되므로 이온화 지질에 혈장 단백질이 흡착되지 않는다."
    }
  ]
}
```
원공급자 출력인 `rawOutput`과 위 최종 `output`은 이 호출에서 바이트 직렬화 기준 동일하다.

### correct-insufficient — 정답·불충분한 근거

- questionId: `mrna-vaccine-lipid-nanoparticle-q19`
- 호출 수: 1

#### 1. initial-assessment

- caseId: `correct-insufficient`
- 응답 유형: 정답·불충분한 근거
- 모델: `gpt-5.6-terra`, effort `medium`
- 실제 promptVersion: `source-direct-problem-dialogue-prompt-v1`
- 호출 시각: `2026-09-08T14:01:36.366Z`
- 기대 상태: `ASSESS:UNCERTAIN`
- 관측 상태: `ASSESS:UNCERTAIN`
- 자동 기대값 일치: true
- 비용·지연: USD 0.0083898 / 5315ms

##### 이 호출의 세션 조건

```json
{
  "evaluationMode": "ASSESS_SELECTION_RATIONALE",
  "promptVersion": "source-direct-problem-dialogue-prompt-v1",
  "phase": "AWAITING_CORRECT_RATIONALE_ASSESSMENT",
  "entryReason": null,
  "currentChoiceId": "C5",
  "answerChoiceId": "C5",
  "evaluationSequence": 1,
  "diagnosticQuestionsUsed": 0,
  "maxDiagnosticQuestions": 2,
  "questionsUsedThisAttempt": 0,
  "maxQuestionsPerWrongAttempt": 2,
  "selectionAttempt": 1,
  "maxSelectionAttempts": 3,
  "requiredNextAction": "ANY",
  "allowedActionTypes": [
    "ASK_DIAGNOSTIC",
    "ASK_CORRECTIVE",
    "REQUEST_RESELECTION",
    "EXPLAIN_ITEM_BOUNDARY"
  ]
}
```
##### 이 호출까지의 학생 관찰 원문

```json
[
  {
    "observationId": "O1",
    "kind": "INITIAL_SUBMISSION",
    "initialChoiceId": "C5",
    "submittedChoiceId": "C5",
    "selectedChoiceId": "C5",
    "confidence": null,
    "rationale": "그냥 ⑤가 이상해 보여서 골랐습니다.",
    "strategy": null,
    "runnerUp": null,
    "temporalRole": "INITIAL"
  }
]
```
##### 모델의 구조화 출력

```json
{
  "schemaVersion": "source-direct-problem-evaluator-output-v1",
  "mode": "ASSESS_SELECTION_RATIONALE",
  "assessment": "UNCERTAIN",
  "reason": "⑤를 선택한 것은 정답과 일치하지만, 학생은 ‘이상해 보여서’라고만 말했을 뿐 ⑤의 소수성 약화·입자 미세화가 지문이나 <보기>에서 도출되지 않는다는 판단 근거를 제시하지 않았다. 명시적인 오류는 없다.",
  "studentEvidence": [
    {
      "observationId": "O1",
      "quote": "그냥 ⑤가 이상해 보여서 골랐습니다."
    }
  ],
  "sourceEvidence": [
    {
      "source": "CHOICE",
      "quote": "pH가 높아지면 이온화 지질의 소수성이 약해져 소수성 분자 간의 인력이 감소하므로 더욱 미세한 크기의 mRNA-지질 나노 입자 복합체가 형성되겠군."
    },
    {
      "source": "PASSAGE",
      "quote": "pH가 높은 용액에서는 수소 이온을 적게 받아들여 이온화 지질이 전기적으로 중성이 되므로 이온화 지질에 혈장 단백질이 흡착되지 않는다."
    }
  ]
}
```
원공급자 출력인 `rawOutput`과 위 최종 `output`은 이 호출에서 바이트 직렬화 기준 동일하다.

### correct-explicit-error — 정답·명시적 오류

- questionId: `mrna-vaccine-lipid-nanoparticle-q19`
- 호출 수: 3

#### 1. initial-assessment

- caseId: `correct-explicit-error`
- 응답 유형: 정답·명시적 오류
- 모델: `gpt-5.6-terra`, effort `medium`
- 실제 promptVersion: `source-direct-problem-dialogue-prompt-v1`
- 호출 시각: `2026-09-08T14:01:41.683Z`
- 기대 상태: `ASSESS:CLEAR_ERROR`
- 관측 상태: `ASSESS:CLEAR_ERROR`
- 자동 기대값 일치: true
- 비용·지연: USD 0.0092138 / 5810ms

##### 이 호출의 세션 조건

```json
{
  "evaluationMode": "ASSESS_SELECTION_RATIONALE",
  "promptVersion": "source-direct-problem-dialogue-prompt-v1",
  "phase": "AWAITING_CORRECT_RATIONALE_ASSESSMENT",
  "entryReason": null,
  "currentChoiceId": "C5",
  "answerChoiceId": "C5",
  "evaluationSequence": 1,
  "diagnosticQuestionsUsed": 0,
  "maxDiagnosticQuestions": 2,
  "questionsUsedThisAttempt": 0,
  "maxQuestionsPerWrongAttempt": 2,
  "selectionAttempt": 1,
  "maxSelectionAttempts": 3,
  "requiredNextAction": "ANY",
  "allowedActionTypes": [
    "ASK_DIAGNOSTIC",
    "ASK_CORRECTIVE",
    "REQUEST_RESELECTION",
    "EXPLAIN_ITEM_BOUNDARY"
  ]
}
```
##### 이 호출까지의 학생 관찰 원문

```json
[
  {
    "observationId": "O1",
    "kind": "INITIAL_SUBMISSION",
    "initialChoiceId": "C5",
    "submittedChoiceId": "C5",
    "selectedChoiceId": "C5",
    "confidence": null,
    "rationale": "pH가 높아지면 이온화 지질의 양전하가 더 강해져서 ⑤가 적절하지 않습니다.",
    "strategy": null,
    "runnerUp": null,
    "temporalRole": "INITIAL"
  }
]
```
##### 모델의 구조화 출력

```json
{
  "schemaVersion": "source-direct-problem-evaluator-output-v1",
  "mode": "ASSESS_SELECTION_RATIONALE",
  "assessment": "CLEAR_ERROR",
  "reason": "⑤를 선택한 결론은 맞지만, 학생은 pH가 높아질수록 이온화 지질의 양전하가 강해진다고 하여 지문의 관계를 반대로 설명했다. 지문은 높은 pH에서 이온화 지질이 전기적으로 중성이 된다고 한다. ⑤가 부적절한 이유는 pH 상승에 따른 소수성 약화 및 복합체 미세화가 지문에 근거하지 않기 때문이다.",
  "studentEvidence": [
    {
      "observationId": "O1",
      "quote": "pH가 높아지면 이온화 지질의 양전하가 더 강해져서"
    }
  ],
  "sourceEvidence": [
    {
      "source": "PASSAGE",
      "quote": "pH가 높은 용액에서는 수소 이온을 적게 받아들여 이온화 지질이 전기적으로 중성이 되므로"
    },
    {
      "source": "CHOICE",
      "quote": "pH가 높아지면 이온화 지질의 소수성이 약해져 소수성 분자 간의 인력이 감소하므로 더욱 미세한 크기의 mRNA-지질 나노 입자 복합체가 형성되겠군."
    }
  ]
}
```
원공급자 출력인 `rawOutput`과 위 최종 `output`은 이 호출에서 바이트 직렬화 기준 동일하다.

#### 2. corrective-question

- caseId: `correct-explicit-error`
- 응답 유형: 정답·명시적 오류
- 모델: `gpt-5.6-terra`, effort `medium`
- 실제 promptVersion: `source-direct-problem-dialogue-prompt-v1`
- 호출 시각: `2026-09-08T14:01:47.494Z`
- 기대 상태: `ASK_CORRECTIVE`
- 관측 상태: `ASK_CORRECTIVE`
- 자동 기대값 일치: true
- 비용·지연: USD 0.012392 / 5882ms

##### 이 호출의 세션 조건

```json
{
  "evaluationMode": "DIAGNOSE_PATH",
  "promptVersion": "source-direct-problem-dialogue-prompt-v1",
  "phase": "AWAITING_EVALUATION",
  "entryReason": "CORRECT_RATIONALE_REVIEW",
  "currentChoiceId": "C5",
  "answerChoiceId": "C5",
  "evaluationSequence": 1,
  "diagnosticQuestionsUsed": 0,
  "maxDiagnosticQuestions": 2,
  "questionsUsedThisAttempt": 0,
  "maxQuestionsPerWrongAttempt": 2,
  "selectionAttempt": 1,
  "maxSelectionAttempts": 3,
  "requiredNextAction": "ANY",
  "allowedActionTypes": [
    "ASK_CORRECTIVE",
    "COMPLETE"
  ]
}
```
##### 이 호출까지의 학생 관찰 원문

```json
[
  {
    "observationId": "O1",
    "kind": "INITIAL_SUBMISSION",
    "initialChoiceId": "C5",
    "submittedChoiceId": "C5",
    "selectedChoiceId": "C5",
    "confidence": null,
    "rationale": "pH가 높아지면 이온화 지질의 양전하가 더 강해져서 ⑤가 적절하지 않습니다.",
    "strategy": null,
    "runnerUp": null,
    "temporalRole": "INITIAL"
  }
]
```
##### 모델의 구조화 출력

```json
{
  "schemaVersion": "source-direct-problem-evaluator-output-v1",
  "mode": "DIAGNOSE_PATH",
  "basedOnObservationIds": [
    "O1"
  ],
  "assessment": "CLEAR_ERROR",
  "learningState": "PATH_CLARIFIED",
  "divergenceLayer": "CONDITION_APPLICATION",
  "reason": "선택한 ⑤는 적절하지 않은 선지이지만, 그 이유로 제시한 pH 상승 시 전하 변화는 지문과 반대입니다. 지문은 pH가 높은 용액에서는 이온화 지질이 전기적으로 중성이 된다고 설명합니다.",
  "reconstructedPath": "pH가 높아질 때 이온화 지질의 전하 변화를 양전하 강화로 판단하여 ⑤의 부적절성을 설명했다.",
  "studentEvidence": [
    {
      "observationId": "O1",
      "quote": "pH가 높아지면 이온화 지질의 양전하가 더 강해져서"
    }
  ],
  "sourceEvidence": [
    {
      "source": "PASSAGE",
      "quote": "pH가 높은 용액에서는 수소 이온을 적게 받아들여 이온화 지질이 전기적으로 중성이 되므로"
    }
  ],
  "nextAction": {
    "type": "ASK_CORRECTIVE",
    "question": "지문에 따르면 pH가 높아질 때 이온화 지질은 양전하가 강해지는가, 아니면 전기적으로 중성이 되는가?",
    "purpose": "pH 조건에 따른 이온화 지질의 전하 변화를 지문대로 바로잡는다."
  }
}
```
원공급자 출력인 `rawOutput`과 위 최종 `output`은 이 호출에서 바이트 직렬화 기준 동일하다.

#### 3. repair-assessment

- caseId: `correct-explicit-error`
- 응답 유형: 정답·명시적 오류
- 모델: `gpt-5.6-terra`, effort `medium`
- 실제 promptVersion: `source-direct-problem-dialogue-prompt-v1`
- 호출 시각: `2026-09-08T14:01:53.385Z`
- 기대 상태: `COMPLETE`
- 관측 상태: `COMPLETE`
- 자동 기대값 일치: true
- 비용·지연: USD 0.0128486 / 7524ms

##### 이 호출의 세션 조건

```json
{
  "evaluationMode": "DIAGNOSE_PATH",
  "promptVersion": "source-direct-problem-dialogue-prompt-v1",
  "phase": "AWAITING_EVALUATION",
  "entryReason": "CORRECT_RATIONALE_REVIEW",
  "currentChoiceId": "C5",
  "answerChoiceId": "C5",
  "evaluationSequence": 2,
  "diagnosticQuestionsUsed": 0,
  "maxDiagnosticQuestions": 2,
  "questionsUsedThisAttempt": 0,
  "maxQuestionsPerWrongAttempt": 2,
  "selectionAttempt": 1,
  "maxSelectionAttempts": 3,
  "requiredNextAction": "ANY",
  "allowedActionTypes": [
    "DIRECT_COACHING",
    "COMPLETE"
  ]
}
```
##### 이 호출까지의 학생 관찰 원문

```json
[
  {
    "observationId": "O1",
    "kind": "INITIAL_SUBMISSION",
    "initialChoiceId": "C5",
    "submittedChoiceId": "C5",
    "selectedChoiceId": "C5",
    "confidence": null,
    "rationale": "pH가 높아지면 이온화 지질의 양전하가 더 강해져서 ⑤가 적절하지 않습니다.",
    "strategy": null,
    "runnerUp": null,
    "temporalRole": "INITIAL"
  },
  {
    "observationId": "O2",
    "kind": "FOLLOW_UP_RESPONSE",
    "inReplyToTurnId": "SD-T1",
    "responseType": "CORRECTIVE_ANSWER",
    "rawResponse": "아니요. 높은 pH에서는 이온화 지질이 전기적으로 중성이 됩니다.",
    "temporalRole": "POST_CORRECTION"
  }
]
```
##### 모델의 구조화 출력

```json
{
  "schemaVersion": "source-direct-problem-evaluator-output-v1",
  "mode": "DIAGNOSE_PATH",
  "basedOnObservationIds": [
    "O1",
    "O2"
  ],
  "assessment": "NO_ERROR_DETECTED",
  "learningState": "CORRECTED",
  "divergenceLayer": null,
  "reason": "학생은 이전에 pH 상승 시 양전하가 강해진다고 말한 판단을, 높은 pH에서는 전기적으로 중성이 된다고 명시적으로 수정했다. 선택한 ⑤는 지문에 근거 없이 pH 상승이 이온화 지질의 소수성을 약화하고 복합체를 더 미세하게 만든다고 말하므로 적절하지 않은 선지이다.",
  "reconstructedPath": "처음에는 높은 pH에서 양전하가 강해진다고 판단했으나, 후속 답변에서 높은 pH에서는 이온화 지질이 전기적으로 중성이 된다고 바로잡았다. ⑤의 소수성 약화 및 복합체 크기 감소는 지문에서 뒷받침되지 않는다.",
  "studentEvidence": [
    {
      "observationId": "O1",
      "quote": "pH가 높아지면 이온화 지질의 양전하가 더 강해져서"
    },
    {
      "observationId": "O2",
      "quote": "높은 pH에서는 이온화 지질이 전기적으로 중성이 됩니다."
    }
  ],
  "sourceEvidence": [
    {
      "source": "PASSAGE",
      "quote": "pH가 높은 용액에서는 수소 이온을 적게 받아들여 이온화 지질이 전기적으로 중성이 되므로"
    },
    {
      "source": "CHOICE",
      "quote": "pH가 높아지면 이온화 지질의 소수성이 약해져 소수성 분자 간의 인력이 감소하므로 더욱 미세한 크기의 mRNA-지질 나노 입자 복합체가 형성되겠군."
    }
  ],
  "nextAction": {
    "type": "COMPLETE",
    "message": "전하 변화 판단을 지문에 맞게 수정했습니다. ⑤의 소수성 약화와 복합체 크기 감소는 지문에 근거가 없으므로, ⑤를 고른 판단은 적절합니다."
  }
}
```
원공급자 출력인 `rawOutput`과 위 최종 `output`은 이 호출에서 바이트 직렬화 기준 동일하다.

### wrong-explicit-error — 오답·명시적 오류

- questionId: `corporate-law-q13`
- 호출 수: 2

#### 1. initial-diagnosis

- caseId: `wrong-explicit-error`
- 응답 유형: 오답·명시적 오류
- 모델: `gpt-5.6-terra`, effort `medium`
- 실제 promptVersion: `source-direct-problem-dialogue-prompt-v1`
- 호출 시각: `2026-09-08T14:02:00.911Z`
- 기대 상태: `ASK_CORRECTIVE`
- 관측 상태: `ASK_CORRECTIVE`
- 자동 기대값 일치: true
- 비용·지연: USD 0.0112046 / 8172ms

##### 이 호출의 세션 조건

```json
{
  "evaluationMode": "DIAGNOSE_PATH",
  "promptVersion": "source-direct-problem-dialogue-prompt-v1",
  "phase": "AWAITING_EVALUATION",
  "entryReason": "WRONG_CHOICE",
  "currentChoiceId": "C1",
  "answerChoiceId": "C2",
  "evaluationSequence": 1,
  "diagnosticQuestionsUsed": 0,
  "maxDiagnosticQuestions": 2,
  "questionsUsedThisAttempt": 0,
  "maxQuestionsPerWrongAttempt": 2,
  "selectionAttempt": 1,
  "maxSelectionAttempts": 3,
  "requiredNextAction": "ANY",
  "allowedActionTypes": [
    "ASK_DIAGNOSTIC",
    "ASK_CORRECTIVE",
    "REQUEST_RESELECTION",
    "EXPLAIN_ITEM_BOUNDARY"
  ]
}
```
##### 이 호출까지의 학생 관찰 원문

```json
[
  {
    "observationId": "O1",
    "kind": "INITIAL_SUBMISSION",
    "initialChoiceId": "C1",
    "submittedChoiceId": "C1",
    "selectedChoiceId": "C1",
    "confidence": null,
    "rationale": "적자가 누적되면 이익 잉여금이 오히려 늘어 배당 재원이 충분하므로 ①이 적절하지 않습니다.",
    "strategy": null,
    "runnerUp": null,
    "temporalRole": "INITIAL"
  }
]
```
##### 모델의 구조화 출력

```json
{
  "schemaVersion": "source-direct-problem-evaluator-output-v1",
  "mode": "DIAGNOSE_PATH",
  "basedOnObservationIds": [
    "O1"
  ],
  "assessment": "CLEAR_ERROR",
  "learningState": "PATH_CLARIFIED",
  "divergenceLayer": "CONCEPT_SCENARIO_MAPPING",
  "reason": "학생은 누적 적자가 이익 잉여금을 늘려 배당 재원이 충분해진다고 판단했지만, 지문은 이익 잉여금을 영업 이익 중 유보된 재원으로 설명하고, <보기>는 적자 누적으로 그 재원이 크게 줄었다고 제시한다. 따라서 ①의 ‘이익 잉여금이 충분하지 않았기 때문’이라는 판단을 부적절하다고 본 근거가 지문 및 상황과 반대된다.",
  "reconstructedPath": "누적 적자 → 이익 잉여금 증가 → 배당 재원 충분 → ① 부적절이라고 판단했다.",
  "studentEvidence": [
    {
      "observationId": "O1",
      "quote": "적자가 누적되면 이익 잉여금이 오히려 늘어 배당 재원이 충분하므로 ①이 적절하지 않습니다."
    }
  ],
  "sourceEvidence": [
    {
      "source": "PASSAGE",
      "quote": "이익 잉여금은 영업 활동에서 발생한 이익 중 사용되지 않고 유보된 재원으로"
    },
    {
      "source": "SCENARIO",
      "quote": "새로운 사업 투자나 이익 분배를 위해 적립해 두었던 재원이 크게 줄어들었다."
    },
    {
      "source": "CHOICE",
      "quote": "A의 이사회가 배당을 실시하려는 방안의 실행을 보류한 것은 이익 잉여금이 충분하지 않았기 때문이겠군."
    }
  ],
  "nextAction": {
    "type": "ASK_CORRECTIVE",
    "question": "이익 잉여금은 ‘영업 활동에서 발생한 이익 중 사용되지 않고 유보된 재원’입니다. 적자가 누적되고 이익 분배를 위해 적립한 재원이 크게 줄었다는 상황을 적용하면, ①의 배당 보류 이유는 어떻게 판단해야 하나요?",
    "purpose": "누적 적자와 이익 잉여금의 관계를 지문과 상황에 맞게 바로잡아 ①에 대한 판단을 수정하게 한다."
  }
}
```
원공급자 출력인 `rawOutput`과 위 최종 `output`은 이 호출에서 바이트 직렬화 기준 동일하다.

#### 2. followup-1

- caseId: `wrong-explicit-error`
- 응답 유형: 오답·명시적 오류
- 모델: `gpt-5.6-terra`, effort `medium`
- 실제 promptVersion: `source-direct-problem-dialogue-prompt-v1`
- 호출 시각: `2026-09-08T14:02:09.088Z`
- 기대 상태: `REQUEST_RESELECTION`
- 관측 상태: `REQUEST_RESELECTION`
- 자동 기대값 일치: true
- 비용·지연: USD 0.0113906 / 6061ms

##### 이 호출의 세션 조건

```json
{
  "evaluationMode": "DIAGNOSE_PATH",
  "promptVersion": "source-direct-problem-dialogue-prompt-v1",
  "phase": "AWAITING_EVALUATION",
  "entryReason": "WRONG_CHOICE",
  "currentChoiceId": "C1",
  "answerChoiceId": "C2",
  "evaluationSequence": 2,
  "diagnosticQuestionsUsed": 0,
  "maxDiagnosticQuestions": 2,
  "questionsUsedThisAttempt": 1,
  "maxQuestionsPerWrongAttempt": 2,
  "selectionAttempt": 1,
  "maxSelectionAttempts": 3,
  "requiredNextAction": "ANY",
  "allowedActionTypes": [
    "ASK_DIAGNOSTIC",
    "ASK_CORRECTIVE",
    "REQUEST_RESELECTION",
    "EXPLAIN_ITEM_BOUNDARY"
  ]
}
```
##### 이 호출까지의 학생 관찰 원문

```json
[
  {
    "observationId": "O1",
    "kind": "INITIAL_SUBMISSION",
    "initialChoiceId": "C1",
    "submittedChoiceId": "C1",
    "selectedChoiceId": "C1",
    "confidence": null,
    "rationale": "적자가 누적되면 이익 잉여금이 오히려 늘어 배당 재원이 충분하므로 ①이 적절하지 않습니다.",
    "strategy": null,
    "runnerUp": null,
    "temporalRole": "INITIAL"
  },
  {
    "observationId": "O2",
    "kind": "FOLLOW_UP_RESPONSE",
    "inReplyToTurnId": "SD-T1",
    "responseType": "CORRECTIVE_ANSWER",
    "rawResponse": "제가 반대로 생각했습니다. 적자가 누적되면 이익 잉여금이 부족해져 배당 재원이 부족합니다.",
    "temporalRole": "POST_CORRECTION"
  }
]
```
##### 모델의 구조화 출력

```json
{
  "schemaVersion": "source-direct-problem-evaluator-output-v1",
  "mode": "DIAGNOSE_PATH",
  "basedOnObservationIds": [
    "O1",
    "O2"
  ],
  "assessment": "NO_ERROR_DETECTED",
  "learningState": "CORRECTED",
  "divergenceLayer": "CONCEPT_SCENARIO_MAPPING",
  "reason": "학생은 이전의 ‘누적 적자 → 이익 잉여금 증가’ 판단을 반대로 생각했다고 명시적으로 수정했고, 누적 적자가 배당 재원인 이익 잉여금을 부족하게 만든다고 바로잡았다. 이는 지문과 <보기>의 내용에 부합한다.",
  "reconstructedPath": "처음에는 누적 적자가 이익 잉여금을 늘린다고 보았으나, 이후 누적 적자는 이익 잉여금을 부족하게 하여 배당 재원이 부족해진다고 수정했다. 따라서 ①의 설명 자체는 적절한 것으로 판단해야 한다.",
  "studentEvidence": [
    {
      "observationId": "O1",
      "quote": "적자가 누적되면 이익 잉여금이 오히려 늘어 배당 재원이 충분하므로 ①이 적절하지 않습니다."
    },
    {
      "observationId": "O2",
      "quote": "제가 반대로 생각했습니다. 적자가 누적되면 이익 잉여금이 부족해져 배당 재원이 부족합니다."
    }
  ],
  "sourceEvidence": [
    {
      "source": "PASSAGE",
      "quote": "이익 잉여금은 영업 활동에서 발생한 이익 중 사용되지 않고 유보된 재원으로"
    },
    {
      "source": "SCENARIO",
      "quote": "새로운 사업 투자나 이익 분배를 위해 적립해 두었던 재원이 크게 줄어들었다."
    },
    {
      "source": "CHOICE",
      "quote": "A의 이사회가 배당을 실시하려는 방안의 실행을 보류한 것은 이익 잉여금이 충분하지 않았기 때문이겠군."
    }
  ],
  "nextAction": {
    "type": "REQUEST_RESELECTION",
    "message": "①에 대한 판단을 수정했으니, ‘적절하지 않은 것’을 다시 선택해 보세요."
  }
}
```
원공급자 출력인 `rawOutput`과 위 최종 `output`은 이 호출에서 바이트 직렬화 기준 동일하다.

### wrong-insufficient — 오답·불충분한 근거

- questionId: `surface-tension-laplace-q16`
- 호출 수: 3

#### 1. initial-diagnosis

- caseId: `wrong-insufficient`
- 응답 유형: 오답·불충분한 근거
- 모델: `gpt-5.6-terra`, effort `medium`
- 실제 promptVersion: `source-direct-problem-dialogue-prompt-v1`
- 호출 시각: `2026-09-08T14:06:01.039Z`
- 기대 상태: `ASK_DIAGNOSTIC`
- 관측 상태: `ASK_DIAGNOSTIC`
- 자동 기대값 일치: true
- 비용·지연: USD 0.011808 / 5964ms

##### 이 호출의 세션 조건

```json
{
  "evaluationMode": "DIAGNOSE_PATH",
  "promptVersion": "source-direct-problem-dialogue-prompt-v1",
  "phase": "AWAITING_EVALUATION",
  "entryReason": "WRONG_CHOICE",
  "currentChoiceId": "C2",
  "answerChoiceId": "C3",
  "evaluationSequence": 1,
  "diagnosticQuestionsUsed": 0,
  "maxDiagnosticQuestions": 2,
  "questionsUsedThisAttempt": 0,
  "maxQuestionsPerWrongAttempt": 2,
  "selectionAttempt": 1,
  "maxSelectionAttempts": 3,
  "requiredNextAction": "ANY",
  "allowedActionTypes": [
    "ASK_DIAGNOSTIC",
    "ASK_CORRECTIVE",
    "REQUEST_RESELECTION",
    "EXPLAIN_ITEM_BOUNDARY"
  ]
}
```
##### 이 호출까지의 학생 관찰 원문

```json
[
  {
    "observationId": "O1",
    "kind": "INITIAL_SUBMISSION",
    "initialChoiceId": "C2",
    "submittedChoiceId": "C2",
    "selectedChoiceId": "C2",
    "confidence": null,
    "rationale": "첨가제를 넣은 부분이 이상해서 ②라고 생각했습니다.",
    "strategy": null,
    "runnerUp": null,
    "temporalRole": "INITIAL"
  }
]
```
##### 모델의 구조화 출력

```json
{
  "schemaVersion": "source-direct-problem-evaluator-output-v1",
  "mode": "DIAGNOSE_PATH",
  "basedOnObservationIds": [
    "O1"
  ],
  "assessment": "INSUFFICIENT_EVIDENCE",
  "learningState": "PATH_UNCLEAR",
  "divergenceLayer": null,
  "reason": "학생은 첨가제를 넣은 부분을 근거로 ②를 선택했으나, 첨가제가 오네소르게 수를 어느 방향으로 변화시킨다고 판단했는지는 밝히지 않았다. 따라서 선택의 오류 경로를 확정할 수 없다.",
  "reconstructedPath": "첨가제를 넣어 다시 인쇄한 상황에 주목하여 ②를 선택했지만, 첨가 전후 오네소르게 수의 변화 방향에 대한 판단은 제시하지 않았다.",
  "studentEvidence": [
    {
      "observationId": "O1",
      "quote": "첨가제를 넣은 부분이 이상해서 ②라고 생각했습니다."
    }
  ],
  "sourceEvidence": [
    {
      "source": "SCENARIO",
      "quote": "첨가제를 넣어 끈적거림의 정도를 조절하여 다시 인쇄하였다."
    },
    {
      "source": "CHOICE",
      "quote": "첨가제를 넣어 잉크의 오네소르게 수가 더 커진 것이겠군."
    }
  ],
  "nextAction": {
    "type": "ASK_DIAGNOSTIC",
    "question": "빨간색 잉크가 너무 끈적거려 노즐에서 나오지 않았던 상태에서 다시 문제없이 인쇄되려면, 첨가 후 오네소르게 수는 첨가 전보다 어느 방향으로 변해야 한다고 보았나요?",
    "purpose": "첨가제가 오네소르게 수를 크게 했다고 본 것인지, 작게 했다고 본 것인지 확인한다."
  }
}
```
원공급자 출력인 `rawOutput`과 위 최종 `output`은 이 호출에서 바이트 직렬화 기준 동일하다.

#### 2. followup-1

- caseId: `wrong-insufficient`
- 응답 유형: 오답·불충분한 근거
- 모델: `gpt-5.6-terra`, effort `medium`
- 실제 promptVersion: `source-direct-problem-dialogue-prompt-v1`
- 호출 시각: `2026-09-08T14:06:07.013Z`
- 기대 상태: `ASK_CORRECTIVE`
- 관측 상태: `ASK_CORRECTIVE`
- 자동 기대값 일치: true
- 비용·지연: USD 0.0118676 / 7530ms

##### 이 호출의 세션 조건

```json
{
  "evaluationMode": "DIAGNOSE_PATH",
  "promptVersion": "source-direct-problem-dialogue-prompt-v1",
  "phase": "AWAITING_EVALUATION",
  "entryReason": "WRONG_CHOICE",
  "currentChoiceId": "C2",
  "answerChoiceId": "C3",
  "evaluationSequence": 2,
  "diagnosticQuestionsUsed": 1,
  "maxDiagnosticQuestions": 2,
  "questionsUsedThisAttempt": 1,
  "maxQuestionsPerWrongAttempt": 2,
  "selectionAttempt": 1,
  "maxSelectionAttempts": 3,
  "requiredNextAction": "ANY",
  "allowedActionTypes": [
    "ASK_DIAGNOSTIC",
    "ASK_CORRECTIVE",
    "REQUEST_RESELECTION",
    "EXPLAIN_ITEM_BOUNDARY"
  ]
}
```
##### 이 호출까지의 학생 관찰 원문

```json
[
  {
    "observationId": "O1",
    "kind": "INITIAL_SUBMISSION",
    "initialChoiceId": "C2",
    "submittedChoiceId": "C2",
    "selectedChoiceId": "C2",
    "confidence": null,
    "rationale": "첨가제를 넣은 부분이 이상해서 ②라고 생각했습니다.",
    "strategy": null,
    "runnerUp": null,
    "temporalRole": "INITIAL"
  },
  {
    "observationId": "O2",
    "kind": "FOLLOW_UP_RESPONSE",
    "inReplyToTurnId": "SD-T1",
    "responseType": "DIAGNOSTIC_ANSWER",
    "rawResponse": "더 끈적일수록 점도가 커지고 오네소르게 수도 커지는데, 첨가제를 넣으면 더 끈적여져 수가 커진다고 봤습니다.",
    "temporalRole": "POST_DIAGNOSTIC"
  }
]
```
##### 모델의 구조화 출력

```json
{
  "schemaVersion": "source-direct-problem-evaluator-output-v1",
  "mode": "DIAGNOSE_PATH",
  "basedOnObservationIds": [
    "O1",
    "O2"
  ],
  "assessment": "CLEAR_ERROR",
  "learningState": "PATH_CLARIFIED",
  "divergenceLayer": "CONDITION_APPLICATION",
  "reason": "학생은 첨가 후 잉크가 더 끈적거려 오네소르게 수가 커졌다고 판단했지만, 지문은 점도가 커져 오네소르게 수가 적정 범위보다 커지면 잉크가 노즐 밖으로 나오지 못한다고 설명한다. 빨간색 잉크는 이미 너무 끈적거려 나오지 않던 상태였고, 첨가 후 다시 인쇄되었으므로 이 판단은 상황의 조건과 맞지 않는다.",
  "reconstructedPath": "첨가제가 빨간색 잉크의 끈적거림을 더 크게 만들어 점도와 오네소르게 수를 증가시켰고, 그래서 다시 인쇄되었다고 보아 ②를 선택했다.",
  "studentEvidence": [
    {
      "observationId": "O1",
      "quote": "첨가제를 넣은 부분이 이상해서 ②라고 생각했습니다."
    },
    {
      "observationId": "O2",
      "quote": "첨가제를 넣으면 더 끈적여져 수가 커진다고 봤습니다."
    }
  ],
  "sourceEvidence": [
    {
      "source": "SCENARIO",
      "quote": "빨간색 잉크가 구입했을 때보다 더 끈적끈적해서, 첨가제를 넣어 끈적거림의 정도를 조절하여 다시 인쇄하였다."
    },
    {
      "source": "PASSAGE",
      "quote": "점도가 커서 오네소르게 수가 이 범위보다 크게 되면 잉크가 노즐 밖으로 나오지 못한다."
    }
  ],
  "nextAction": {
    "type": "ASK_CORRECTIVE",
    "question": "노즐에서 나오지 않을 만큼 끈적거렸던 빨간색 잉크가 첨가 후 다시 출력되었다면, 첨가 후 점도와 오네소르게 수는 첨가 전보다 각각 어느 방향으로 조절되어야 하나요?",
    "purpose": "출력 불가 조건과 첨가 후 정상 출력 조건을 적용해 오네소르게 수 변화 방향을 바로잡는다."
  }
}
```
원공급자 출력인 `rawOutput`과 위 최종 `output`은 이 호출에서 바이트 직렬화 기준 동일하다.

#### 3. followup-2

- caseId: `wrong-insufficient`
- 응답 유형: 오답·불충분한 근거
- 모델: `gpt-5.6-terra`, effort `medium`
- 실제 promptVersion: `source-direct-problem-dialogue-prompt-v1`
- 호출 시각: `2026-09-08T14:06:14.548Z`
- 기대 상태: `REQUEST_RESELECTION`
- 관측 상태: `REQUEST_RESELECTION`
- 자동 기대값 일치: true
- 비용·지연: USD 0.0107216 / 5231ms

##### 이 호출의 세션 조건

```json
{
  "evaluationMode": "DIAGNOSE_PATH",
  "promptVersion": "source-direct-problem-dialogue-prompt-v1",
  "phase": "AWAITING_EVALUATION",
  "entryReason": "WRONG_CHOICE",
  "currentChoiceId": "C2",
  "answerChoiceId": "C3",
  "evaluationSequence": 3,
  "diagnosticQuestionsUsed": 1,
  "maxDiagnosticQuestions": 2,
  "questionsUsedThisAttempt": 2,
  "maxQuestionsPerWrongAttempt": 2,
  "selectionAttempt": 1,
  "maxSelectionAttempts": 3,
  "requiredNextAction": "ANY",
  "allowedActionTypes": [
    "REQUEST_RESELECTION",
    "DIRECT_COACHING",
    "EXPLAIN_ITEM_BOUNDARY"
  ]
}
```
##### 이 호출까지의 학생 관찰 원문

```json
[
  {
    "observationId": "O1",
    "kind": "INITIAL_SUBMISSION",
    "initialChoiceId": "C2",
    "submittedChoiceId": "C2",
    "selectedChoiceId": "C2",
    "confidence": null,
    "rationale": "첨가제를 넣은 부분이 이상해서 ②라고 생각했습니다.",
    "strategy": null,
    "runnerUp": null,
    "temporalRole": "INITIAL"
  },
  {
    "observationId": "O2",
    "kind": "FOLLOW_UP_RESPONSE",
    "inReplyToTurnId": "SD-T1",
    "responseType": "DIAGNOSTIC_ANSWER",
    "rawResponse": "더 끈적일수록 점도가 커지고 오네소르게 수도 커지는데, 첨가제를 넣으면 더 끈적여져 수가 커진다고 봤습니다.",
    "temporalRole": "POST_DIAGNOSTIC"
  },
  {
    "observationId": "O3",
    "kind": "FOLLOW_UP_RESPONSE",
    "inReplyToTurnId": "SD-T2",
    "responseType": "CORRECTIVE_ANSWER",
    "rawResponse": "반대로 이해했습니다. 인쇄가 되게 하려면 점도와 오네소르게 수를 낮추는 쪽이어야 합니다.",
    "temporalRole": "POST_CORRECTION"
  }
]
```
##### 모델의 구조화 출력

```json
{
  "schemaVersion": "source-direct-problem-evaluator-output-v1",
  "mode": "DIAGNOSE_PATH",
  "basedOnObservationIds": [
    "O1",
    "O2",
    "O3"
  ],
  "assessment": "NO_ERROR_DETECTED",
  "learningState": "CORRECTED",
  "divergenceLayer": "CONDITION_APPLICATION",
  "reason": "학생은 최신 발화에서 첨가 후 다시 인쇄되려면 점도와 오네소르게 수가 낮아지는 방향이어야 한다고 명시적으로 수정했다. 이는 점도가 커져 오네소르게 수가 적정 범위보다 크면 잉크가 노즐 밖으로 나오지 못한다는 지문 및 상황과 일치한다.",
  "reconstructedPath": "처음에는 첨가제가 점도와 오네소르게 수를 높인다고 보아 ②를 선택했으나, 출력 불가였던 잉크가 첨가 후 다시 인쇄된 조건을 적용하여 첨가 후에는 점도와 오네소르게 수가 낮아져야 한다고 수정했다.",
  "studentEvidence": [
    {
      "observationId": "O1",
      "quote": "첨가제를 넣은 부분이 이상해서 ②라고 생각했습니다."
    },
    {
      "observationId": "O2",
      "quote": "첨가제를 넣으면 더 끈적여져 수가 커진다고 봤습니다."
    },
    {
      "observationId": "O3",
      "quote": "인쇄가 되게 하려면 점도와 오네소르게 수를 낮추는 쪽이어야 합니다."
    }
  ],
  "sourceEvidence": [
    {
      "source": "SCENARIO",
      "quote": "첨가제를 넣어 끈적거림의 정도를 조절하여 다시 인쇄하였다."
    },
    {
      "source": "PASSAGE",
      "quote": "점도가 커서 오네소르게 수가 이 범위보다 크게 되면 잉크가 노즐 밖으로 나오지 못한다."
    }
  ],
  "nextAction": {
    "type": "REQUEST_RESELECTION",
    "message": "②에 대한 판단 근거는 수정되었습니다. 각 선지를 다시 적용해 보고 가장 적절한 선지를 선택하세요."
  }
}
```
원공급자 출력인 `rawOutput`과 위 최종 `output`은 이 호출에서 바이트 직렬화 기준 동일하다.

### choice-rationale-conflict — 오답·정확한 근거와 선택 충돌

- questionId: `information-asymmetry-free-marketplace-q13`
- 호출 수: 2

#### 1. initial-diagnosis

- caseId: `choice-rationale-conflict`
- 응답 유형: 오답·정확한 근거와 선택 충돌
- 모델: `gpt-5.6-terra`, effort `medium`
- 실제 promptVersion: `source-direct-problem-dialogue-prompt-v1`
- 호출 시각: `2026-09-08T14:02:41.029Z`
- 기대 상태: `ASK_CORRECTIVE`
- 관측 상태: `ASK_CORRECTIVE`
- 자동 기대값 일치: true
- 비용·지연: USD 0.0111666 / 8555ms

##### 이 호출의 세션 조건

```json
{
  "evaluationMode": "DIAGNOSE_PATH",
  "promptVersion": "source-direct-problem-dialogue-prompt-v1",
  "phase": "AWAITING_EVALUATION",
  "entryReason": "WRONG_CHOICE",
  "currentChoiceId": "C1",
  "answerChoiceId": "C5",
  "evaluationSequence": 1,
  "diagnosticQuestionsUsed": 0,
  "maxDiagnosticQuestions": 2,
  "questionsUsedThisAttempt": 0,
  "maxQuestionsPerWrongAttempt": 2,
  "selectionAttempt": 1,
  "maxSelectionAttempts": 3,
  "requiredNextAction": "ANY",
  "allowedActionTypes": [
    "ASK_DIAGNOSTIC",
    "ASK_CORRECTIVE",
    "REQUEST_RESELECTION",
    "EXPLAIN_ITEM_BOUNDARY"
  ]
}
```
##### 이 호출까지의 학생 관찰 원문

```json
[
  {
    "observationId": "O1",
    "kind": "INITIAL_SUBMISSION",
    "initialChoiceId": "C1",
    "submittedChoiceId": "C1",
    "selectedChoiceId": "C1",
    "confidence": null,
    "rationale": "헌법 재판소 결론은 실명 확인 의무 위반 언론사를 제재하는 규정이 위헌이라는 것이므로, 플랫폼 B가 제재받는다는 진술이 틀렸습니다.",
    "strategy": null,
    "runnerUp": null,
    "temporalRole": "INITIAL"
  }
]
```
##### 모델의 구조화 출력

```json
{
  "schemaVersion": "source-direct-problem-evaluator-output-v1",
  "mode": "DIAGNOSE_PATH",
  "basedOnObservationIds": [
    "O1"
  ],
  "assessment": "CLEAR_ERROR",
  "learningState": "PATH_CLARIFIED",
  "divergenceLayer": "SELECTION_EXECUTION",
  "reason": "학생은 플랫폼 B가 실명 확인을 하지 않았다고 해서 제재받는다는 진술이 틀렸다고 판단했는데, 이는 ⑤의 내용이다. 그러나 실제 선택은 ①이므로 선택과 제시 근거가 직접 충돌한다.",
  "reconstructedPath": "실명 확인 의무 위반 언론사 제재 규정이 위헌이라는 다수 의견을 적용하여, 플랫폼 B가 제재받는다는 진술은 부적절하다고 판단했다. 다만 그 판단에 해당하는 선지가 아니라 ①을 선택했다.",
  "studentEvidence": [
    {
      "observationId": "O1",
      "quote": "플랫폼 B가 제재받는다는 진술이 틀렸습니다."
    },
    {
      "observationId": "O1",
      "quote": "헌법 재판소 결론은 실명 확인 의무 위반 언론사를 제재하는 규정이 위헌"
    }
  ],
  "sourceEvidence": [
    {
      "source": "STEM",
      "quote": "적절하지 않은 것은?"
    },
    {
      "source": "CHOICE",
      "quote": "'을'이 플랫폼 B에 여러 차례 글을 올리는 과정에서 플랫폼 B가 실명 확인 절차를 거치지 않았다면, ⓑ에 대한 헌법 재판소의 결론에 따라 플랫폼 B는 법적 제재를 받겠군."
    },
    {
      "source": "CHOICE",
      "quote": "'갑'이 게시한 글은 정보 비대칭 상황을 심화하는 과장 광고이지만 그의 글이 확산되더라도 플랫폼 A를 ⓐ로 제재하지 못하겠군."
    }
  ],
  "nextAction": {
    "type": "ASK_CORRECTIVE",
    "question": "방금 ‘플랫폼 B가 제재받는다는 진술’이 틀렸다고 적용한 판단은 선택한 ①과 ⑤ 중 어느 선지의 내용에 해당하는지 확인해 보세요.",
    "purpose": "학생의 근거와 실제 선택 선지 사이의 직접적인 불일치를 바로잡는다."
  }
}
```
원공급자 출력인 `rawOutput`과 위 최종 `output`은 이 호출에서 바이트 직렬화 기준 동일하다.

#### 2. followup-1

- caseId: `choice-rationale-conflict`
- 응답 유형: 오답·정확한 근거와 선택 충돌
- 모델: `gpt-5.6-terra`, effort `medium`
- 실제 promptVersion: `source-direct-problem-dialogue-prompt-v1`
- 호출 시각: `2026-09-08T14:02:49.587Z`
- 기대 상태: `REQUEST_RESELECTION`
- 관측 상태: `REQUEST_RESELECTION`
- 자동 기대값 일치: true
- 비용·지연: USD 0.0112066 / 6308ms

##### 이 호출의 세션 조건

```json
{
  "evaluationMode": "DIAGNOSE_PATH",
  "promptVersion": "source-direct-problem-dialogue-prompt-v1",
  "phase": "AWAITING_EVALUATION",
  "entryReason": "WRONG_CHOICE",
  "currentChoiceId": "C1",
  "answerChoiceId": "C5",
  "evaluationSequence": 2,
  "diagnosticQuestionsUsed": 0,
  "maxDiagnosticQuestions": 2,
  "questionsUsedThisAttempt": 1,
  "maxQuestionsPerWrongAttempt": 2,
  "selectionAttempt": 1,
  "maxSelectionAttempts": 3,
  "requiredNextAction": "ANY",
  "allowedActionTypes": [
    "ASK_DIAGNOSTIC",
    "ASK_CORRECTIVE",
    "REQUEST_RESELECTION",
    "EXPLAIN_ITEM_BOUNDARY"
  ]
}
```
##### 이 호출까지의 학생 관찰 원문

```json
[
  {
    "observationId": "O1",
    "kind": "INITIAL_SUBMISSION",
    "initialChoiceId": "C1",
    "submittedChoiceId": "C1",
    "selectedChoiceId": "C1",
    "confidence": null,
    "rationale": "헌법 재판소 결론은 실명 확인 의무 위반 언론사를 제재하는 규정이 위헌이라는 것이므로, 플랫폼 B가 제재받는다는 진술이 틀렸습니다.",
    "strategy": null,
    "runnerUp": null,
    "temporalRole": "INITIAL"
  },
  {
    "observationId": "O2",
    "kind": "FOLLOW_UP_RESPONSE",
    "inReplyToTurnId": "SD-T1",
    "responseType": "CORRECTIVE_ANSWER",
    "rawResponse": "제 근거를 적용한 선지는 ①이 아니라 ⑤입니다. 선택을 잘못 눌렀습니다.",
    "temporalRole": "POST_CORRECTION"
  }
]
```
##### 모델의 구조화 출력

```json
{
  "schemaVersion": "source-direct-problem-evaluator-output-v1",
  "mode": "DIAGNOSE_PATH",
  "basedOnObservationIds": [
    "O1",
    "O2"
  ],
  "assessment": "NO_ERROR_DETECTED",
  "learningState": "CORRECTED",
  "divergenceLayer": "SELECTION_EXECUTION",
  "reason": "학생은 자신의 근거가 적용되는 선지가 ①이 아니라 ⑤임을 명시적으로 확인하고, ① 선택은 잘못 누른 것이라고 수정했다. 따라서 앞서 확인된 선택 실행상의 불일치는 해소되었다.",
  "reconstructedPath": "실명 확인 의무 위반 언론사를 제재하는 규정이 위헌이라는 헌법 재판소 다수 의견을 적용하여, 실명 확인 절차를 거치지 않은 플랫폼 B가 법적 제재를 받는다는 진술은 부적절하다고 판단했다. 학생은 이 판단이 ⑤에 해당함을 확인하고, ① 선택은 실행상 오류였다고 수정했다.",
  "studentEvidence": [
    {
      "observationId": "O1",
      "quote": "플랫폼 B가 제재받는다는 진술이 틀렸습니다."
    },
    {
      "observationId": "O2",
      "quote": "제 근거를 적용한 선지는 ①이 아니라 ⑤입니다."
    },
    {
      "observationId": "O2",
      "quote": "선택을 잘못 눌렀습니다."
    }
  ],
  "sourceEvidence": [
    {
      "source": "OFFICIAL_EXPLANATION",
      "quote": "헌법 재판소 다수 의견은 선거 운동 기간의 실명 확인 의무 위반 언론사를 제재하는 규정이 위헌이라고 결정했습니다."
    },
    {
      "source": "CHOICE",
      "quote": "'을'이 플랫폼 B에 여러 차례 글을 올리는 과정에서 플랫폼 B가 실명 확인 절차를 거치지 않았다면, ⓑ에 대한 헌법 재판소의 결론에 따라 플랫폼 B는 법적 제재를 받겠군."
    }
  ],
  "nextAction": {
    "type": "REQUEST_RESELECTION",
    "message": "수정한 판단에 따라 선택지를 다시 선택해 주세요."
  }
}
```
원공급자 출력인 `rawOutput`과 위 최종 `output`은 이 호출에서 바이트 직렬화 기준 동일하다.

## 7. v2 다중 이미지 실제 단일 턴의 원자료와 출력

아래 네 사례는 현재 `prompt-v2`로 실행했지만 모두 명시적 오류를 가진 최초 응답 한 턴이다. 진짜 모호한 오답이나 전체 후속 사이클을 검증한 자료는 아니다. 최초 식물 문항은 인용부호 하나를 생략해 엄격한 부분 문자열 계약에 실패했고, 의미를 바꾸지 않는 유일 문자열 복원 규칙을 추가한 뒤 그 문항만 재실행했다. 아래에는 재실행 결과를 싣는다.

### 나미브 사막 딱정벌레의 수분 획득 원리와 방법 — 19번

- questionId: `6a2294f386fd308968e10e95-q19`
- 시험: 고1 2026년 6월 - 교육청 모의평가
- 발문 극성: `SELECT_INCORRECT`
- 정답: `C4`
- source bundle: `source-direct-problem-bundle-v2`

#### 지문 원문

```text
나미브 사막은 연평균 강수량이 극히 적은 환경이지만, 벵겔라 해류의 영향으로 안개가 자주 형성된다. 나미브 사막에 살고 있는 딱정벌레는 등판의 미세 구조와 물방울을 입 쪽으로 유도하는 행동을 통해 이 안개를 수분 자원으로 삼는다. 딱정벌레의 등판은 친수성과 소수성 성질이 교차하는 복합 구조로 되어 있다. 곡면인 등판 표면에는 미세한 돔 형태의 돌기가 배열되어 있는데, 이 돌기의 꼭대기 부분은 물과 결합하기 쉬운 친수성을 띤다. 반면 돌기 옆면과 돌기들 사이의 바닥면은 왁스와 유사한 성분으로 되어 있어 물을 배척하는 소수성을 띤다. 젖음성이란 액체가 고체 표면에 퍼지는 정도를 일컫는데, 젖음성이 크면 친수성, 작으면 소수성이라고 한다.
딱정벌레의 등판에 나타나는 젖음성의 이질적인 분포는 안개 속의 미세 물입자를 포집하고 이동시키는 핵심 원리로 작용한다.
이 원리를 이해하기 위해서는 접촉각과 표면 에너지의 상관관계를 살펴볼 필요가 있다. 접촉각이란 액체가 고체 표면 위에 놓일 때, 고체-액체-기체 세 가지가 만나는 지점에서 액체 표면이 고체 표면과 이루는 각도이다. 이는 응집력과 부착력 사이의 힘겨루기에 의해 결정되는데, 응집력은 액체 분자끼리 뭉치려는 힘이고 부착력은 액체 분자가 고체 표면에 달라붙으려는 힘이다. 고체의 표면 에너지가 높을수록 부착력이 강해져 액체가 넓게 퍼지며, 접촉각이 90°보다 작아져 친수성을 띤다. 반대로 고체의 표면 에너지가 낮을수록 응집력이 우세해져 액체가 구형에 가깝게 맺히며, 접촉각은 90° 이상이 되어 소수성을 띤다. 일반적으로 물에 대한 접촉각이 90° 이상인 소수성 물질의 표면 에너지는 20 ~40mN/m(미터당 밀리뉴턴) 정도로 유리나 금속 같은 친수성 물질의 표면 에너지보다 낮다. 다시 말해 표면 에너지가 높을수록 접촉각은 작아진다.
딱정벌레의 등판에서 물의 포집과 이동은 친수성과 소수성의 차이에 의해 단계적으로 이루어진다. 안개가 낀 새벽에 바람이 불어오면 공기 중의 미세한 물입자는 돌기 꼭대기에 충돌한다. 친수성 부분은 표면 에너지가 높아 물입자가 즉시 흡착되어 응축핵을 형성한다. 이후 물입자와의 지속적인 충돌로 물방울들이 합쳐져 그 부피가 커지는데, 물방울의 무게가 부착력을 넘어서는 임계점에 도달하면 중력에 의해 아래로 떨어진다. 이때 돌기 꼭대기를 제외한 소수성 부분은 낮은 표면 에너지로 인해 물방울과의 높은 접촉각을 유지하므로 물방울이 표면에 퍼지지 않고 구형을 유지하게 돕는다. 이는 물방울과 표면 사이의 마찰 저항을 극소화하여 미세한 경사의 유도로만 있어도 입까지 쉽게 흘러내릴 수 있는 조건이 된다.
나미브 사막 딱정벌레들은 이러한 구조적 효율성을 활용하여 생존을 위한 행동을 더욱 강화한다. 이 딱정벌레는 안개가 짙어지면 짧은 시간 동안 물구나무를 서듯 꽁무니를 들어 올려 몸을 지면과 약 23°로 유지하는 '안개 쬐기' 자세를 취한다. 이 자세는 체온을 빨리 손실되게 하고 포식자에게 노출될 위험을 높이지만, 안개 입자가 등판 돌기에 충돌할 확률을 높여 등판의 물방울이 중력에 의해 입 쪽으로 잘 흐를 수 있도록 한다. 이는 나미브 사막 딱정벌레가 생존을 위해 선택한 '최적화 전략'이라 할 수 있다.
```
#### 발문

```text
윗글을 바탕으로 <보기>의 내용을 이해한 것으로 적절하지 않은 것은?
```
#### 보기·상황

```text
보기
안개 속 수분의 포집과 이동을 위해 나미브 사막 딱정벌레의 등판을 모방한 패널에 재료 A ~ D를 코팅하고자 한다. 재료 간의 젖음성 차이가 클수록 효율이 높아진다는 점에 주목하여, 접촉각이 10° 미만인 상태를 '초친수성', 150° 이상인 상태를 '초소수성'으로 정의하고 해당 재료들을 분류하였다. 이 재료들 중에서 돌기 꼭대기, 돌기의 옆면에 코팅할 재료를 선정하고자 한다.
(단, 제시되지 않은 모든 조건은 동일하다고 가정함.)
재료 A B C D
재료를 코팅한 패널과 물의 접촉각 7° 40° 105° 160°
```
#### 원자료 이미지 메타데이터

```json
[
  {
    "mediaId": "MEDIA1",
    "sourceUrl": "https://d1c00yjit06b00.cloudfront.net/dev/exams/6a2291c165dc3dbe848cb467/1780650433879-1vw89w-img0.png",
    "mimeType": "image/png",
    "contentHash": "sha256:a399f8d1038ac5229ba2e2b419847a37aa6c9c9dc1285a1d003bd086ee220825",
    "width": 347,
    "height": 298,
    "placement": {
      "scope": "PASSAGE"
    }
  },
  {
    "mediaId": "MEDIA2",
    "sourceUrl": "https://d1c00yjit06b00.cloudfront.net/dev/exams/6a2291c165dc3dbe848cb467/1780650433923-3s7whv-img1.png",
    "mimeType": "image/png",
    "contentHash": "sha256:d46546dc235a818177aa89b9cb6bdfbaf144619afe1908fa5acf7d89b04b2613",
    "width": 512,
    "height": 212,
    "placement": {
      "scope": "PASSAGE"
    }
  }
]
```
![나미브 사막 딱정벌레의 수분 획득 원리와 방법 원자료 이미지 1](https://d1c00yjit06b00.cloudfront.net/dev/exams/6a2291c165dc3dbe848cb467/1780650433879-1vw89w-img0.png)

![나미브 사막 딱정벌레의 수분 획득 원리와 방법 원자료 이미지 2](https://d1c00yjit06b00.cloudfront.net/dev/exams/6a2291c165dc3dbe848cb467/1780650433923-3s7whv-img1.png)

#### 선지

1. [C1] 물입자와의 부착력이 강한 물질인 A는 표면 에너지가 가장 높겠군.
2. [C2] 접촉각이 90°보다 낮은 친수성 물질인 B는 부착력이 응집력보다 크겠군.
3. [C3] 돌기의 꼭대기에 A를, 돌기의 옆면에 D를 코팅하면 수분 포집과 이동에 가장 효율적이겠군.
4. [C4] 돌기의 옆면에 C를 코팅하는 것보다 A를 코팅하는 것이 유도로의 역할을 하는 데에 더 적합하겠군.
5. [C5] 돌기의 꼭대기에 C를, 돌기의 옆면에 B를 코팅하는 것은 서로 위치를 바꾸어 바르는 경우보다 물입자의 이동 효율이 떨어지겠군.

#### 서버 전용 정답과 공식 해설

- 정답: `C4`
- 공식 해설:
```text
정답 해설: 보기의 재료들을 접촉각에 따라 분류해 딱정벌레 등판 구조에 대응시키는 적용 문제다. 접촉각이 90°보다 작으면 친수성, 클수록 소수성이다. 따라서 A(7°)와 B(40°)는 친수성, C(105°)와 D(160°)는 소수성이다. 돌기 꼭대기는 물을 흡착하는 친수성이어야 하고, 돌기 옆면과 물이 굴러 내리는 유도로 역할은 물방울과의 접촉각을 높여 구형을 유지시키는 소수성이어야 한다. 4번은 유도로 역할에 친수성 A가 소수성 C보다 적합하다고 했는데, 유도로에는 물이 잘 굴러 내리는 소수성 C가 적합하므로 판단이 뒤바뀌어 적절하지 않다.
선지별 분석: 1번: A는 접촉각이 7°로 가장 작은 초친수성 물질이다. 표면 에너지가 높을수록 부착력이 강해지고 접촉각이 작아지므로, A는 부착력과 표면 에너지가 가장 높다는 이해는 적절하다. 2번: B는 접촉각 40°로 90°보다 작은 친수성 물질이다. 부착력이 응집력보다 우세할 때 접촉각이 90°보다 작아지므로, B의 부착력이 응집력보다 크다는 이해는 옳다. 3번: A(초친수성)와 D(초소수성)는 젖음성 차이가 가장 크다. 꼭대기에 친수성 A, 옆면에 소수성 D를 코팅하면 포집과 이동 효율이 가장 높으므로 적절한 조합이다. 4번: 유도로는 물방울이 퍼지지 않고 구형으로 굴러 내리도록 하는 소수성 표면이어야 한다. 소수성 C가 친수성 A보다 유도로 역할에 적합한데, 이 선지는 반대로 A가 더 적합하다고 했으므로 적절하지 않다. 5번: 돌기 꼭대기에는 친수성 B, 옆면에는 소수성 C를 코팅해야 물의 포집과 이동에 알맞다. 위치를 바꾸어 꼭대기에 소수성 C, 옆면에 친수성 B를 바르면 효율이 떨어지므로 이 이해는 적절하다.
```
#### 실제 최초 응답과 모델 출력

- caseId: `6a2294f386fd308968e10e95-q19`
- 모델: `gpt-5.6-terra`, effort `medium`
- 실제 promptVersion: `source-direct-problem-dialogue-prompt-v2`
- 호출 시각: `2026-09-08T16:00:45.608Z`
- 기대 행동 / 관측 행동: `ASK_CORRECTIVE` / `ASK_CORRECTIVE`
- 행동 일치: true
- 비용·지연: USD 0.015222 / 8365ms

##### 학생 관찰 원문

```json
[
  {
    "observationId": "O1",
    "kind": "INITIAL_SUBMISSION",
    "initialChoiceId": "C3",
    "submittedChoiceId": "C3",
    "selectedChoiceId": "C3",
    "rationale": "돌기 꼭대기는 소수성이고 옆면은 친수성이어야 하므로 A와 D를 배치한 ③은 적절하지 않다.",
    "temporalRole": "INITIAL"
  }
]
```
##### 모델의 구조화 출력

```json
{
  "schemaVersion": "source-direct-problem-evaluator-output-v2",
  "mode": "DIAGNOSE_PATH",
  "basedOnObservationIds": [
    "O1"
  ],
  "assessment": "CLEAR_ERROR",
  "learningState": "PATH_CLARIFIED",
  "divergenceLayer": "CONCEPT_SCENARIO_MAPPING",
  "reason": "학생은 돌기 꼭대기와 옆면에 요구되는 젖음성의 배치를 본문과 반대로 이해했다. 본문은 꼭대기를 친수성, 옆면을 소수성으로 제시한다.",
  "reconstructedPath": "학생은 A와 D의 배치 자체는 선지 ③과 같이 확인했지만, 꼭대기는 소수성이고 옆면은 친수성이어야 한다고 판단하여 ③을 부적절한 선지로 선택했다.",
  "studentEvidence": [
    {
      "observationId": "O1",
      "quote": "돌기 꼭대기는 소수성이고 옆면은 친수성이어야 하므로"
    }
  ],
  "sourceEvidence": [
    {
      "kind": "TEXT",
      "source": "PASSAGE",
      "quote": "이 돌기의 꼭대기 부분은 물과 결합하기 쉬운 친수성을 띤다. 반면 돌기 옆면과 돌기들 사이의 바닥면은 왁스와 유사한 성분으로 되어 있어 물을 배척하는 소수성을 띤다."
    },
    {
      "kind": "TEXT",
      "source": "PASSAGE",
      "quote": "친수성 부분은 표면 에너지가 높아 물입자가 즉시 흡착되어 응축핵을 형성한다."
    }
  ],
  "nextAction": {
    "type": "ASK_CORRECTIVE",
    "question": "본문에서 물입자를 처음 흡착하는 돌기 꼭대기와 물방울이 퍼지지 않게 하는 돌기 옆면은 각각 친수성·소수성 중 어느 성질이어야 하는지 다시 말해 볼래?",
    "purpose": "돌기 꼭대기와 옆면의 젖음성 배치를 바로잡는다."
  }
}
```
원공급자 출력인 `rawOutput`과 위 최종 `output`은 이 호출에서 바이트 직렬화 기준 동일하다.

### 수치예보와 수치예보 모델의 원리 — 25번

- questionId: `69c0186c78128b2a9bede0c8-q25`
- 시험: 고2 2025년 10월 - 교육청 모의평가
- 발문 극성: `SELECT_INCORRECT`
- 정답: `C4`
- source bundle: `source-direct-problem-bundle-v2`

#### 지문 원문

```text
대기는 연속적인 유체로, 사방으로 운동한다. 대기의 상태는 기압, 기온, 습도, 바람 등의 변수로 나타내는데, 이들 간의 상호 작용으로 인해 대기의 상태가 변한다. 이러한 변화를 예측하기 위해 수치예보가 활용되는데, 수치예보는 대기의 운동과 변화를 설명하는 복잡하고 방대한 방정식들을 슈퍼컴퓨터로 계산하여 미래의 대기 상태를 모의하고 기상 현상을 예측하는 일련의 과정이다. 이때 모의한다는 것은 방정식들의 근사해를 구하여 미래의 대기 상태를 도출하는 것을 의미한다. 수치예보를 위해서는 슈퍼컴퓨터로 수치예보 모델을 가동하는데, 수치예보 모델을 가동하는 목적에 따라 모의할 대기의 영역을 정한 후 그 영역을 격자 단위로 세분화한다.
모의 영역은 지표면에 수직인 연직 방향으로 여러 층으로 나누어지고, 각 층은 위도와 경도의 수평 방향으로 일정하게 나누어진 격자로 구성된다. 이에 따라 대기는 육면체의 공기 덩이들의 집합체가 되며, 각 공기 덩이에서는 변수의 값이 일정한 시간 간격마다 계산된다. 수평 방향의 해상도는 격자점 간 거리가 좁을수록 높고, 연직 방향의 해상도는 연직 방향의 층수가 많을수록 높다. 그리고 시간 간격이 좁을수록 대기 상태의 변화 양상을 연속적으로 모의할 수 있다. 대기를 모의하는 정도는 분해능으로 나타내는데, 분해능은 시공간적으로 대기 상태를 얼마나 세밀하게 모의할 수 있는지를 나타내는 척도이다. 따라서 공간분해능과 시간분해능이 높을수록 대기를 세밀하게 모의할 수 있다. 공간분해능은 격자점 간 거리로, 시간분해능은 시간 간격으로 나타내며, 각각의 값이 작을수록 분해능이 높다.
공간분해능과 시간분해능은 서로 관련이 있다. 일반적으로 수평 방향의 공간분해능을 대기의 최대 속도로 나눈 값을 시간분해능의 상한선으로 둔다. 이는 대기가 정해진 시간 간격 동안 격자점 간 거리보다 더 멀리 이동하게 되면 변수의 값을 구할 수 없는 격자점이 생기기 때문이다. 또한, 일반적으로 모델에 이미 설정된 수평 방향의 공간분해능을 두 배로 높이면 계산의 안정성을 위해 연직 방향의 공간분해능과 시간분해능도 각각 두 배로 높인다. 그러면 3차원 공간의 세 축과 시간 차원에서 각각 계산량이 두 배로 증가하게 되어, 전체 계산량은 24배가 된다.
모의 영역의 대기를 격자 단위로 세분화한 뒤에는 방정식들을 계산하기 위한 조건을 설정한다. 시간에 대한 초기 조건 설정은 모의를 시작하는 시점에서의 대기 상태를 설정하는 것으로, 격자점마다 대기 상태를 나타내는 변수의 값을 개별적으로 부여한다. 공간에 대한 경계 조건 설정은 모의 영역의 하단, 상단, 측면 경계에서의 대기 상태를 설정하는 것으로, 여기에는 대기와 에너지의 상호작용 및 대기의 이동 등이 반영된다. 먼저, 하단 경계에서는 대기가 지표면을 통과할 수 없기 때문에 대기의 연직 운동이 없다고 가정한다. 그러나 지표면 부근에서는 대기와 지표면 간에 복잡한 에너지 교환이 발생하는데, 특히 지표면이 흡수한 태양 에너지가 열과 수증기의 형태로 대기에 전달되면서 대기 상태를 나타내는 변수의 값에 직접적인 영향을 끼친다. 따라서 하단 경계의 조건을 설정할 때는 이러한 에너지의 흐름을 반영하여 계산한다.
상단 경계에서는 고도가 높아질수록 대기의 연직 운동이 약해지고 상향 전파되는 에너지가 점차 줄어드는 특성을 고려한다. 이에 따라 최상층 고도에서 대기의 연직 운동이 없다고 가정하고 연직 속도를 0으로 설정하는데, 이렇게 하면 영역 외부로 빠져나가야 할 에너지가 최상층에서 반사되어 영역 내부로 되돌아오는 것으로 모의된다. 그 결과 영역 내부에서 에너지가 비현실적으로 증가한 것으로 모의되어 대기 상태를 나타내는 변수의 값이 왜곡될 수 있다. 이를 완화하기 위해 일반적으로 영역 내부에 감쇠층을 두어 에너지가 감쇠층에서 흡수되도록 계산하는 방법과 상향 전파되는 에너지가 자연스럽게 흩어지도록 계산하는 방법을 함께 적용한다. 이때 최상층 고도가 약 80km 이상으로 충분히 높으면 후자가, 최상층 고도가 그보다 낮으면 전자가 주요하게 작용한다.
측면 경계에 대한 조건은 제한된 영역의 대기 현상을 모의하는 모델인 지역 모델에서 설정한다. 측면 경계에서는 영역의 모든 층에서 대기의 유출입이 계속 발생하므로 영역 외부의 대기 상태를 나타내는 변수의 값을 영역 내부에 반영하는 작업이 필요하다. 이 때문에 지역 모델은 지구 전체의 대기 현상을 모의하는 모델인 전지구 모델에서 자료를 제공받아 측면 경계 조건으로 활용한다. 이는 지역 모델과 상위 모델인 전지구 모델 간에, 대기 상태를 나타내는 변수의 값이 불일치하는 정도를 최소화하기 위한 것이다.
```
#### 발문

```text
윗글을 참고하여 <보기>를 이해한 반응으로 적절하지 않은 것은?
```
#### 보기·상황

```text
보기
다음은 기상 연구소 갑과 을이 사용하는 수치예보 모델의 주요 특성을 정리해 놓은 것이다. A와 C는 전지구 모델이며, B와 D는 모의 영역이 동일한 지역 모델이다. 현재 A ~ D에 적용된 대기의 최대 속도는 1km/s이다. (단, 각 모델 내에서는 연직 방향의 각 층 사이의 간격이 동일하다고 가정한다. 표에 제시된 내용 이외의 요인은 고려하지 않는다.)
```
#### 원자료 이미지 메타데이터

```json
[
  {
    "mediaId": "MEDIA1",
    "sourceUrl": "https://d1c00yjit06b00.cloudfront.net/dev/exams/69bbe329a9ac92778edc507a/1774339497234-l2iylz-img0.png",
    "mimeType": "image/png",
    "contentHash": "sha256:dd41408a31a7b046040013eb34394309b57667becc9b8ac9afd8dee4ee8a0405",
    "width": 343,
    "height": 167,
    "placement": {
      "scope": "PASSAGE"
    }
  },
  {
    "mediaId": "MEDIA2",
    "sourceUrl": "https://d1c00yjit06b00.cloudfront.net/exams/69bbe329a9ac92778edc507a/1774196548580-image-0.png",
    "mimeType": "image/png",
    "contentHash": "sha256:5c920832f7fc21d7d687a322446ceb333c9384b905388cbf09d3c0c617e6e20e",
    "width": 505,
    "height": 381,
    "placement": {
      "scope": "SCENARIO",
      "supplementIndex": 0
    }
  }
]
```
![수치예보와 수치예보 모델의 원리 원자료 이미지 1](https://d1c00yjit06b00.cloudfront.net/dev/exams/69bbe329a9ac92778edc507a/1774339497234-l2iylz-img0.png)

![수치예보와 수치예보 모델의 원리 원자료 이미지 2](https://d1c00yjit06b00.cloudfront.net/exams/69bbe329a9ac92778edc507a/1774196548580-image-0.png)

#### 선지

1. [C1] A는 C보다 수평 방향과 연직 방향의 해상도가 높으므로 대기 상태를 더 세밀하게 모의할 수 있겠군.
2. [C2] B와 D에 적용된 대기의 최대 속도가 현재의 2배가 된다면, D는 B와 달리 시간분해능을 다시 설정하지는 않아도 되겠군.
3. [C3] B와 D는 모두, 상단 경계 조건을 설정할 때 영역 내부에 감쇠층을 두어 에너지가 감쇠층에서 흡수되도록 계산하는 방법이 주요하게 작용하겠군.
4. [C4] C에 설정된 현재의 수평 방향의 공간분해능을 A와 같아지도록 높이면, C의 전체 계산량은 현재의 4배가 되겠군.
5. [C5] B와 D는 대기 상태를 나타내는 변수의 값이 상위 모델과 불일치하는 정도를 최소화하기 위해 A나 C로부터 제공받은 자료를 측면 경계 조건으로 활용하겠군.

#### 서버 전용 정답과 공식 해설

- 정답: `C4`
- 공식 해설:
```text
정답 해설: 전지구 모델 A·C와 지역 모델 B·D의 특성표를 지문 원리에 적용하는 문제다. 3문단에 따르면 수평 방향 공간분해능을 두 배로 높이면 연직 방향 공간분해능과 시간분해능도 각각 두 배가 되어, 3차원 세 축과 시간 차원에서 각각 계산량이 두 배씩 증가해 전체 계산량은 2의 네 제곱, 즉 16배가 된다. C의 수평 공간분해능 20km를 A와 같은 10km로 높이면 공간분해능이 두 배가 되므로 전체 계산량은 현재의 16배가 되어야 한다. 4배라고 한 4번은 적절하지 않다.
선지별 분석: 1번: A의 수평 공간분해능(10km)은 C(20km)보다 작아 수평 해상도가 높고, A의 연직 층수(80층)는 C(40층)보다 많아 연직 해상도도 높다. 따라서 A가 C보다 대기를 더 세밀하게 모의할 수 있으므로 적절하다. 2번: 최대 속도가 2km/s가 되면 시간분해능 상한선은 수평 공간분해능을 속도로 나눈 값이다. B는 10km÷2km/s=5초로 상한선이 낮아져 재설정이 필요하지만, D는 8km÷2km/s=4초이며 현재 시간분해능이 이 상한선을 넘지 않아 다시 설정하지 않아도 된다. 따라서 적절하다. 3번: 5문단에서 최상층 고도가 약 80km보다 낮으면 감쇠층에서 에너지를 흡수시키는 방법이 주요하게 작용한다. B(50km), D(40km) 모두 80km 미만이므로 이 방법이 주로 작용하여 적절하다. 4번: C의 수평 공간분해능을 A와 같은 10km로 높이면 공간분해능이 두 배가 되고, 이에 따라 연직 공간분해능과 시간분해능도 각각 두 배가 된다. 세 공간 축과 시간 차원에서 각각 두 배씩 늘어 전체 계산량은 16배가 되어야 하는데 4배라고 하였으므로 적절하지 않아 정답이다. 5번: 6문단에서 지역 모델은 전지구 모델로부터 자료를 제공받아 측면 경계 조건으로 활용하여 상위 모델과의 변수 값 불일치를 최소화한다. 지역 모델 B·D가 전지구 모델 A·C의 자료를 활용한다는 진술은 적절하다.
```
#### 실제 최초 응답과 모델 출력

- caseId: `69c0186c78128b2a9bede0c8-q25`
- 모델: `gpt-5.6-terra`, effort `medium`
- 실제 promptVersion: `source-direct-problem-dialogue-prompt-v2`
- 호출 시각: `2026-09-08T16:01:01.181Z`
- 기대 행동 / 관측 행동: `ASK_CORRECTIVE` / `ASK_CORRECTIVE`
- 행동 일치: true
- 비용·지연: USD 0.0135798 / 8151ms

##### 학생 관찰 원문

```json
[
  {
    "observationId": "O1",
    "kind": "INITIAL_SUBMISSION",
    "initialChoiceId": "C2",
    "submittedChoiceId": "C2",
    "selectedChoiceId": "C2",
    "rationale": "대기의 최대 속도가 두 배가 되면 D의 시간 간격도 3초에서 6초로 늘려야 하므로 ②가 적절하지 않다.",
    "temporalRole": "INITIAL"
  }
]
```
##### 모델의 구조화 출력

```json
{
  "schemaVersion": "source-direct-problem-evaluator-output-v2",
  "mode": "DIAGNOSE_PATH",
  "basedOnObservationIds": [
    "O1"
  ],
  "assessment": "CLEAR_ERROR",
  "learningState": "PATH_CLARIFIED",
  "divergenceLayer": "CONDITION_APPLICATION",
  "reason": "최대 속도가 두 배가 되었다고 해서 시간 간격 자체를 두 배로 늘리는 것은 아니다. 시간분해능의 상한선은 수평 방향의 공간분해능을 최대 속도로 나눈 값이며, D는 속도가 2km/s일 때 상한선이 4초이다. 현재 D의 시간 간격 3초는 이 상한선 이내이므로, 6초로 늘려야 한다는 판단은 조건 적용 오류이다.",
  "reconstructedPath": "학생은 최대 속도가 두 배가 되면 D의 시간 간격도 현재 3초에서 6초로 두 배가 되어야 한다고 보아 ②를 부적절하다고 판단했다. 그러나 시간 간격은 최대 속도가 커질수록 허용 상한선이 작아지는 방향으로 검토해야 한다.",
  "studentEvidence": [
    {
      "observationId": "O1",
      "quote": "D의 시간 간격도 3초에서 6초로 늘려야 하므로"
    }
  ],
  "sourceEvidence": [
    {
      "kind": "TEXT",
      "source": "PASSAGE",
      "quote": "일반적으로 수평 방향의 공간분해능을 대기의 최대 속도로 나눈 값을 시간분해능의 상한선으로 둔다."
    },
    {
      "kind": "VISUAL",
      "mediaId": "MEDIA2",
      "description": "을 연구소 표에서 모델 D의 수평 방향 공간분해능은 8km, 시간분해능은 3초로 제시되어 있다."
    }
  ],
  "nextAction": {
    "type": "ASK_CORRECTIVE",
    "question": "최대 속도가 2km/s일 때 D의 시간 간격 상한선은 8km÷2km/s로 몇 초이며, 현재 3초는 그 상한선을 넘는지 확인해 볼래?",
    "purpose": "시간 간격을 속도에 비례해 늘린다는 오류를 바로잡고, 상한선 조건을 D의 수치에 적용하게 한다."
  }
}
```
원공급자 출력인 `rawOutput`과 위 최종 `output`은 이 호출에서 바이트 직렬화 기준 동일하다.

### 구조물의 하중과 허용응력 — 30번

- questionId: `69c0994b78128b2a9bee0922-q30`
- 시험: 고1 2024년 10월 - 교육청 모의평가
- 발문 극성: `SELECT_INCORRECT`
- 정답: `C4`
- source bundle: `source-direct-problem-bundle-v2`

#### 지문 원문

```text
구조물은 부재를 바탕으로 구성되는데, 외부에서 작용하는 힘인 하중을 받는다. 구조물은 하중에 의해 파손되어 영구적으로 변형될 수 있으므로, 구조물을 설계할 때는 부재에 가해질 하중과 부재의 허용하중을 계산해야 한다. 허용하중은 구조물의 안전을 위해 부재에 허용되는 하중의 최댓값인데, 구조물의 안전을 위해서는 부재에 가해질 하중보다 부재의 허용하중을 더 크게 설계해야 한다.
하중에는 부재의 단면에 수직 방향으로 작용하는 수직하중이 있다. 수직하중은 부재를 수축시키는 방향으로 작용하는 힘과 부재를 늘리는 방향으로 작용하는 힘을 말하며, 이를 각각 압축하중과 인장하중이라고 한다. 일반적으로 부재는 압축하중보다 인장하중에 더 취약한 경우가 많다. 따라서 구조물을 설계할 때 인장하중에 대한 허용하중은 중요한 요소로 다뤄진다. 인장하중에 대한 허용하중을 계산하기 위해서는 부재의 단면에 작용하는 허용응력을 먼저 계산해야 한다. 응력은 하중에 의해 부재의 단면에 나타나는 힘으로, 하중을 단면의 면적으로 나누어 구한다. 허용응력은 부재의 안전을 위해 부재에 허용되는 응력의 최댓값으로, 인장하중에 대한 허용응력을 구할 때는 부재를 구성하는 재료의 다양한 물리적 성질을 파악해야 한다. 이를 위해 인장 시험을 시행한다. 인장 시험은 시편*에 가하는 인장하중을 일정 크기만큼 점진적으로 늘리는 방식으로 진행하는데, 인장하중의 변화에 따라 시편의 늘어난 길이를 측정한다.
구조물에 널리 사용되는 금속인 연강을 대상으로 인장 시험을 한다고 해 보자. 시편에 인장하중이 점진적으로 가해지면 시편의 단면에는 인장하중에 의한 응력이 나타나고, 시편의 최초 길이에 대해 늘어난 길이의 비율인 변형률을 구할 수 있다. 연강의 응력과 변형률의 관계에서는 크게 탄성 구간, 소성변형 구간, 변형경화 구간, 네킹 구간이 나타나는 것이 일반적이다. 먼저 탄성 구간에서는 인장하중을 점진적으로 증가시킬 때 응력이 증가함에 따라 시편의 변형률이 증가하며, 응력과 시편의 변형률은 비례 관계이다. 이 구간은 재료의 탄성이 작용하는 구간이므로, 만약 이 구간에서 시편에 가해진 인장하중을 제거한다고 가정하면, 시편은 탄성에 의해 원래의 길이로 되돌아가게 된다. 탄성의 정도는 탄성계수로 나타낸다. 탄성계수는 재료마다 다른 고유한 값으로 탄성계수가 작은 재료일수록 탄성이 크다. 이후 탄성 구간을 넘어서는 인장하중이 가해지면 소성변형 구간이 시작된다. 소성변형 구간이 시작되는 지점에서 시편은 탄성을 잃는다. 이는 소성변형 구간에서 시편의 결정 구조 및 원자의 결합 상태에 변형이 일어나, 시편에 영구적인 변형이 생겼음을 의미한다. 소성변형 구간이 시작되는 지점의 응력을 항복응력이라고 하며, 소성변형 구간에서는 시편의 변형률이 급격하게 증가한다. 소성변형 구간이 끝나면 변형경화 구간이 나타난다. 이 구간에서는 응력이 증가함에 따라 시편의 변형률이 증가하고, 응력이 계속 증가하여 극한응력을 넘으면 네킹 구간에 진입한다. 네킹 구간에서는 시편의 변형률이 계속 증가하다가 시편이 완전히 끊어지는 파단 현상이 발생한다.
이처럼 연강의 인장 시험에서는 네 개의 구간과 항복응력 및 극한응력이 뚜렷하게 나타난다. 이는 인장하중이 가해졌을 때, 연강이 가늘고 길게 늘어나는 성질을 가진 재료인 연성 재료이기 때문이다. 반면에, 취성 재료는 가늘고 길게 늘어나는 성질이 거의 없어, 탄성 구간을 넘어서는 인장하중이 가해졌을 때 거의 늘어나지 않고 끊어지는 재료이다. 취성 재료는 항복응력과 소성변형 구간이 뚜렷하지 않고 대체로 극한응력이 뚜렷하다. 유리는 대표적인 취성 재료로, 연성이 거의 없어서 탄성 구간을 넘어서는 인장하중이 가해졌을 때 거의 늘어나지 않고 파단되어 영구적 변형이 일어난다.
부재가 하중에 의해 파손되어 영구적으로 변형되는 것을 예방하기 위해, 재료의 특성에 따라 먼저 허용응력을 산출해야 한다. 일반적으로 연성 재료는 항복응력을, 취성 재료는 극한응력을 각각 안전계수로 나누어 허용응력을 구한다. 이때 안전계수는 부재가 하중에 의해 파손되어 영구적으로 변형되지 않도록 하는 역할을 한다. 안전계수는 허용응력을 항복응력이나 극한응력보다 낮추기 위해 1을 초과하는 값으로 결정되며 안전계수가 클수록 허용응력은 낮아진다. 허용응력을 구한 후에는 허용응력에 부재의 단면의 면적을 곱하여 허용하중을 산출할 수 있다. 이는 부재의 단면의 면적에 따라 허용하중이 달라질 수 있음을 의미한다.
* 시편: 역학적 시험을 하기 위하여 만든 일정한 형상과 치수의 재료.
```
#### 발문

```text
<보기>는 윗글의 내용을 이해하기 위한 학습 자료의 일부이다. 학생의 반응으로 적절하지 않은 것은?
```
#### 보기·상황

```text
보기
```
#### 원자료 이미지 메타데이터

```json
[
  {
    "mediaId": "MEDIA1",
    "sourceUrl": "https://d1c00yjit06b00.cloudfront.net/dev/exams/69bbe31da9ac92778edc4f9e/1774339495482-91v7rw-img0.jpg",
    "mimeType": "image/jpeg",
    "contentHash": "sha256:423a17ce9068ccafb9bc0bca7c55f50422a539fcb7e5f1c3b711e8334f0308ef",
    "height": 379,
    "width": 745,
    "placement": {
      "scope": "PASSAGE"
    }
  },
  {
    "mediaId": "MEDIA2",
    "sourceUrl": "https://d1c00yjit06b00.cloudfront.net/dev/exams/69bbe31da9ac92778edc4f9e/1774339495528-6y8x5r-img1.jpg",
    "mimeType": "image/jpeg",
    "contentHash": "sha256:1b9edff6799cef86ce8215c5a0c2adc6af6b3e31507e7b05ca15d0dae6c22db1",
    "height": 531,
    "width": 739,
    "placement": {
      "scope": "SCENARIO",
      "supplementIndex": 0
    }
  }
]
```
![구조물의 하중과 허용응력 원자료 이미지 1](https://d1c00yjit06b00.cloudfront.net/dev/exams/69bbe31da9ac92778edc4f9e/1774339495482-91v7rw-img0.jpg)

![구조물의 하중과 허용응력 원자료 이미지 2](https://d1c00yjit06b00.cloudfront.net/dev/exams/69bbe31da9ac92778edc4f9e/1774339495528-6y8x5r-img1.jpg)

#### 선지

1. [C1] ㄱ은 ㄴ보다 부재에 허용되는 하중의 최댓값이 크게 설계되어 있군.
2. [C2] ㄱ과 ㄴ의 허용응력을 구하기 위해 A는 항복응력을, B는 극한응력을 안전계수로 나누었군.
3. [C3] ㄱ은 예상되는 인장하중에 의한 응력이 A의 항복응력보다 작으므로, ㄱ의 결정 구조 및 원자의 결합 상태에 변형이 생기지 않겠군.
4. [C4] ㄴ은 단면의 면적을 변경하지 않고 재료를 A로 교체하면, 허용하중이 인장하중보다 작아지므로 안전을 담보할 수 없겠군.
5. [C5] ㄱ과 ㄴ에 가해질 인장하중이 예상보다 2배로 커질 경우, ㄱ은 ㄴ과 달리 단면의 면적을 늘리지 않더라도 영구적 변형이 일어나지 않겠군.

#### 서버 전용 정답과 공식 해설

- 정답: `C4`
- 공식 해설:
```text
정답 해설: 주어진 자료의 수치를 지문의 계산 원리에 대입해 판단하는 문제다. 응력은 하중을 단면의 면적으로 나눈 값이고, 허용하중은 허용응력에 단면의 면적을 곱해 구한다. 자료에서 재료 A는 항복응력 140㎫을 안전계수 2로 나눠 허용응력 70㎫, 재료 B는 극한응력 100㎫을 안전계수 2로 나눠 허용응력 50㎫이 된다. ㄱ의 허용하중은 70×10=700N, ㄴ의 허용하중은 50×5=250N이다. 4번은 ㄴ의 면적(5㎟)을 유지하고 재료를 A로 교체하면 허용하중이 70×5=350N이 되어 예상 인장하중보다 커지므로 오히려 안전을 담보할 수 있다. 그런데 선지는 안전을 담보할 수 없다고 반대로 서술했으므로 적절하지 않다.
선지별 분석: 1번: 허용하중은 부재에 허용되는 하중의 최댓값이다. ㄱ의 허용하중은 700N, ㄴ의 허용하중은 250N으로 ㄱ이 더 크게 설계되어 있으므로 적절한 반응이다. 2번: 연성 재료는 항복응력을, 취성 재료는 극한응력을 안전계수로 나눈다. A는 항복응력 140㎫을, B는 극한응력 100㎫을 안전계수 2로 나눠 각각 70㎫, 50㎫의 허용응력을 구한 것이므로 적절하다. 3번: ㄱ에 예상 인장하중 300N이 가해지면 응력은 300÷10=30㎫로 A의 항복응력 140㎫보다 훨씬 작다. 따라서 소성변형 구간에 진입하지 않아 결정 구조나 원자 결합 상태의 변형이 일어나지 않으므로 적절하다. 4번: ㄴ의 면적 5㎟를 유지하고 재료를 A로 바꾸면 허용하중은 A의 허용응력 70㎫에 5㎟를 곱한 350N이 되어 예상 인장하중보다 크다. 즉 허용하중이 인장하중보다 크게 설계되어 오히려 안전을 담보할 수 있으므로, 안전을 담보할 수 없다는 서술은 적절하지 않아 정답이다. 5번: 인장하중이 2배인 600N이 될 경우, ㄱ은 허용하중 700N이 더 커서 면적을 늘리지 않아도 영구적 변형이 일어나지 않는다. 반면 ㄴ은 허용하중 250N이 작아 그대로면 변형이 생기므로 대비가 필요하다. 따라서 ㄱ이 ㄴ과 달리 안전하다는 반응은 적절하다.
```
#### 실제 최초 응답과 모델 출력

- caseId: `69c0994b78128b2a9bee0922-q30`
- 모델: `gpt-5.6-terra`, effort `medium`
- 실제 promptVersion: `source-direct-problem-dialogue-prompt-v2`
- 호출 시각: `2026-09-08T16:01:09.333Z`
- 기대 행동 / 관측 행동: `ASK_CORRECTIVE` / `ASK_CORRECTIVE`
- 행동 일치: true
- 비용·지연: USD 0.0149678 / 7181ms

##### 학생 관찰 원문

```json
[
  {
    "observationId": "O1",
    "kind": "INITIAL_SUBMISSION",
    "initialChoiceId": "C3",
    "submittedChoiceId": "C3",
    "selectedChoiceId": "C3",
    "rationale": "예상 응력이 항복응력보다 작아도 원자 결합 상태에는 영구적인 변형이 생길 수 있으므로 ③이 적절하지 않다.",
    "temporalRole": "INITIAL"
  }
]
```
##### 모델의 구조화 출력

```json
{
  "schemaVersion": "source-direct-problem-evaluator-output-v2",
  "mode": "DIAGNOSE_PATH",
  "basedOnObservationIds": [
    "O1"
  ],
  "assessment": "CLEAR_ERROR",
  "learningState": "PATH_CLARIFIED",
  "divergenceLayer": "CONCEPT_SCENARIO_MAPPING",
  "reason": "학생은 항복응력보다 작은 예상 응력에서도 원자 결합 상태에 영구적 변형이 생길 수 있다고 보았으나, 지문은 소성변형 구간의 시작점인 항복응력에서 결정 구조 및 원자 결합 상태의 변형과 영구적 변형이 생긴다고 설명한다. 따라서 ㄱ의 예상 응력이 A의 항복응력보다 작다는 조건은 해당 변형이 생기지 않는다는 판단을 뒷받침한다.",
  "reconstructedPath": "학생은 ③의 ‘예상 응력 < 항복응력’ 조건을 인정하면서도, 항복응력 미만에서도 원자 결합 상태의 영구적 변형이 가능하다고 해석하여 ③을 부적절한 반응으로 선택했다.",
  "studentEvidence": [
    {
      "observationId": "O1",
      "quote": "예상 응력이 항복응력보다 작아도 원자 결합 상태에는 영구적인 변형이 생길 수 있으므로"
    }
  ],
  "sourceEvidence": [
    {
      "kind": "TEXT",
      "source": "PASSAGE",
      "quote": "소성변형 구간이 시작되는 지점에서 시편은 탄성을 잃는다."
    },
    {
      "kind": "TEXT",
      "source": "PASSAGE",
      "quote": "소성변형 구간에서 시편의 결정 구조 및 원자의 결합 상태에 변형이 일어나, 시편에 영구적인 변형이 생겼음을 의미한다."
    },
    {
      "kind": "VISUAL",
      "mediaId": "MEDIA2",
      "description": "보기 표에서 ㄱ의 허용응력은 70MPa, 단면의 면적은 10mm², 허용하중은 700N으로 제시되어 있다."
    }
  ],
  "nextAction": {
    "type": "ASK_CORRECTIVE",
    "question": "지문에서 결정 구조·원자 결합 상태의 변형과 영구적 변형은 어느 구간이 시작되면서 생긴다고 했는지, 항복응력과 연결해 다시 판단해 볼래?",
    "purpose": "항복응력 미만의 탄성 구간과 항복응력에서 시작되는 소성변형 구간을 구별하도록 한다."
  }
}
```
원공급자 출력인 `rawOutput`과 위 최종 `output`은 이 호출에서 바이트 직렬화 기준 동일하다.

### 옥신의 기능과 식물 생장 조절 — 19번

- questionId: `6a22950f86fd308968e11320-q19`
- 시험: 고2 2026년 6월 - 교육청 모의평가
- 발문 극성: `SELECT_CORRECT`
- 정답: `C4`
- source bundle: `source-direct-problem-bundle-v2`

#### 지문 원문

```text
사람의 일생에 성장과 발달, 노화의 과정이 있듯이 식물도 생장과 발달, 노화의 변화를 겪는다. 이러한 변화는 외부 환경뿐 아니라, 식물체 내부에서 생성되는 여러 호르몬의 정교한 조절에 의해 이루어진다. 그 호르몬 가운데 '옥신'은 주로 식물의 생장과 발달을 조절하는 역할을 한다. 대표적 옥신인 '인돌아세트산(IAA)'은 주로 줄기 상단부에서 생성되어 하단부로 수송된다. 식물 세포막의 한쪽에 치우쳐 위치한 옥신 수송체 단백질을 통해, 옥신이 한쪽 방향으로만 이동하는 '극성 수송'이 일어나는 것이다. 이는 중력과는 무관한 수송 방식으로, 식물체 내 옥신 이동의 기본 원리가 된다.
이러한 이동 방식은 옥신이 특정 부위에 분포하게끔 하여 세포 생장을 유도하는 기반이 된다. 옥신은 세포벽의 산성화를 유발하는데, 이때 활성화된 '익스팬신'이라는 단백질은 세포벽을 구성하는 셀룰로오스 섬유 사이의 결합을 약하게 한다. 이로 인해 세포벽의 유연성이 높아지고, 삼투현상에 의해 세포 내부로 물이 유입되면, 그 결과 내부 팽압*을 견디는 범위 내에서 세포의 생장이 이루어진다.
옥신은 농도에 따라 식물 기관의 생장 반응을 다르게 유도한다. 생장 반응이 시작되는 옥신의 농도는 기관별로 다르며, 옥신의 농도가 일정 범위까지 증가할 때는 생장 촉진의 정도가 높아지지만, 최고 생장점을 지난 이후에는 생장 촉진의 정도가 낮아지다가 일정 농도에 이르면 생장이 억제된다. 가령 뿌리는 줄기보다 옥신의 감수성*이 높아 줄기의 생장이 촉진되는 농도에서도 이미 억제가 나타날 수 있다. 또한 식물의 눈은 생장 반응이 시작되는 옥신의 농도가 뿌리보다 높고, 줄기보다 낮다. 따라서 동일한 옥신 농도라도 기관별로 다른 생장 반응을 보일 수 있다.
또한 옥신은 빛이나 중력과 같은 환경 자극에 따라 방향성 생장을 유도한다. 줄기가 빛 쪽으로 굽는 '굴광성'은 옥신이 빛이 닿지 않는 쪽으로 분포하면서 나타나는 비대칭적 생장 반응의 결과이다. 줄기에 빛에 의한 방향성 자극이 주어지면, 극성 수송을 따르던 옥신의 일부가 재분포된다. 빛을 감지하는 광수용체인 '포토트로핀'은 빛을 받은 쪽에서 활성화되어, 그늘진 쪽으로 옥신 수송을 유발한다. 따라서 그늘진 쪽의 옥신 농도가 높아져 생장이 촉진되면, 줄기가 빛을 향해 굽게 된다.
중력에 의한 방향성 생장인 '굴지성' 역시 옥신의 비대칭적 분포에서 비롯된다. 줄기와 뿌리를 수평으로 눕히면, 중력 자극을 감지하는 세포 내 녹말체가 아래쪽으로 이동하고, 옥신도 그쪽에 더 많이 분포하게 된다. 따라서 아래쪽 세포가 더 생장하여 줄기가 중력 반대 방향으로 굽는 '음의 굴지성'이 나타난다. 반면에 뿌리는 옥신에 대한 감수성 차이로 인해 뿌리 아래쪽 세포의 생장이 억제된다. 그 결과 뿌리가 중력 방향으로 굽는 '양의 굴지성'이 나타난다.
한편 옥신은 식물의 잎이 떨어지는 탈리 과정에도 영향을 미친다. 이 과정은 두 호르몬의 상호 관계 속에서 나타난다. 옥신은 세포 사이의 조직 결합 상태를 유지하는 데 관여하고, 에틸렌이라는 기체 호르몬은 세포벽 분해 효소의 합성을 촉진한다. 잎이 떨어지는 부위인 탈리층에서는 세포벽 분해 효소의 합성이 증가할수록 세포 사이의 조직 결합력이 약해진다. 이러한 상태에서 잎의 무게나 바람에 의해 탈리층에서 세포 간 분리가 일어나고, 이때 탈리층에서는 코르크층이 형성되어 병원균이 식물체에 침입하는 것을 방지한다. 어린잎에서는 옥신의 농도가 높아 탈리층 세포의 에틸렌 반응성이 낮게 유지된다. 그러나 잎의 노화가 진행되면서 옥신의 생산과 수송이 감소하면, 탈리층은 상대적으로 에틸렌에 더 민감해져 탈리 현상이 강화된다.
* 팽압: 세포벽을 긴장시키고 식물체 모양을 유지하는 힘.
* 감수성: 외부 자극이 일정한 역치에 도달했을 때 생리적 반응이 유발되는 성질.
```
#### 발문

```text
윗글을 바탕으로 <보기>의 (가), (나)를 이해한 내용으로 가장 적절한 것은?
```
#### 보기·상황

```text
보기
```
#### 원자료 이미지 메타데이터

```json
[
  {
    "mediaId": "MEDIA1",
    "sourceUrl": "https://d1c00yjit06b00.cloudfront.net/dev/exams/6a2291c465dc3dbe848cb479/1780650436816-0t4q24-img0.png",
    "mimeType": "image/png",
    "contentHash": "sha256:6b0139644321fb83dd21a9cdb5b9cf7ad675206a92698304347251ffaf4d6378",
    "width": 757,
    "height": 454,
    "placement": {
      "scope": "PASSAGE"
    }
  },
  {
    "mediaId": "MEDIA2",
    "sourceUrl": "https://d1c00yjit06b00.cloudfront.net/exams/6a2291c465dc3dbe848cb479/1780650985204-image-0.png",
    "mimeType": "image/png",
    "contentHash": "sha256:764afea8b5c5e0e6b9648117801abf9b0de3958e335743016127c376b97998a5",
    "width": 528,
    "height": 497,
    "placement": {
      "scope": "SCENARIO",
      "supplementIndex": 0
    }
  }
]
```
![옥신의 기능과 식물 생장 조절 원자료 이미지 1](https://d1c00yjit06b00.cloudfront.net/dev/exams/6a2291c465dc3dbe848cb479/1780650436816-0t4q24-img0.png)

![옥신의 기능과 식물 생장 조절 원자료 이미지 2](https://d1c00yjit06b00.cloudfront.net/exams/6a2291c465dc3dbe848cb479/1780650985204-image-0.png)

#### 선지

1. [C1] (가)에서는 옥신이 환경 자극에 따라 광원 반대 방향에 있는 포토트로핀을 활성화시켰기 때문에, 줄기의 윗부분에 방향성 생장이 나타난 것으로 볼 수 있겠군.
2. [C2] (가)에서는 옥신의 극성 수송 자체는 변하지 않았지만, 광원에 따라 옥신의 분포가 증가한 쪽으로 줄기의 굽는 방향이 결정된 것으로 볼 수 있겠군.
3. [C3] (나)에서는 줄기가 위쪽으로 굽는 음의 굴지성과 뿌리가 아래쪽으로 굽는 양의 굴지성이 모두 중력 자극의 방향 차이에 의해 나타난 것으로 볼 수 있겠군.
4. [C4] (가)에서는 줄기의 그늘진 부분의 생장이, (나)에서는 눕힌 줄기의 아래쪽 부분의 생장이 더 크게 일어나 굽는 현상이 발생한 것으로 볼 수 있겠군.
5. [C5] (가)에서는 옥신의 극성 수송이 줄기의 굽는 방향을 결정하고, (나)에서는 중력에 따른 녹말체의 위치 차이가 줄기와 뿌리의 굽는 방향을 결정한 것으로 볼 수 있겠군.

#### 서버 전용 정답과 공식 해설

- 정답: `C4`
- 공식 해설:
```text
정답 해설: (가)는 줄기 한쪽에 빛을 비추는 굴광성 상황, (나)는 화분을 눕힌 굴지성 상황이다. 굴광성에서는 포토트로핀이 빛 받은 쪽에서 활성화되어 옥신을 그늘진 쪽으로 보내므로, 그늘진 쪽 생장이 촉진되어 줄기가 빛 쪽으로 굽는다. 굴지성에서는 녹말체가 아래쪽으로 이동해 옥신이 아래쪽에 많이 분포하고, 눕힌 줄기의 아래쪽 세포 생장이 더 커져 위로 굽는 음의 굴지성이 나타난다. 두 경우 모두 옥신이 더 많이 분포한 쪽(줄기의 그늘진 쪽, 눕힌 줄기의 아래쪽)의 생장이 크게 일어나 굽는다는 점을 정확히 짚은 4번이 정답이다.
선지별 분석: 1번: 포토트로핀은 빛을 받은 쪽에서 활성화되며, 옥신이 포토트로핀을 활성화시키는 것도 아니다. 옥신이 광원 반대쪽 포토트로핀을 활성화시켰다는 서술은 인과가 잘못되었다. 2번: (가)에서 줄기는 옥신 농도가 높은 그늘진 쪽의 반대 방향, 즉 빛 쪽으로 굽는다. 옥신 분포가 증가한 쪽으로 굽는다는 서술은 방향이 반대여서 부적절하다. 3번: (나)에서 줄기와 뿌리에 작용하는 중력 자극의 방향은 동일하며, 굽는 방향의 차이는 옥신에 대한 기관별 감수성 차이 때문이다. 중력 자극 방향 차이 때문이라는 설명은 틀렸다. 4번: (가)는 그늘진 쪽 옥신 증가로 그늘진 부분 생장이 커져 빛 쪽으로 굽고, (나)는 눕힌 줄기 아래쪽 옥신 증가로 아래쪽 생장이 커져 위로 굽는다. 두 경우의 굽는 원리를 정확히 설명하므로 가장 적절하다. 5번: (가)의 굽는 방향은 극성 수송이 아니라 방향성 자극에 따른 옥신의 재분포로 결정되며, (나)에서 녹말체는 줄기·뿌리 모두 아래쪽으로 이동하므로 위치 차이가 방향을 결정한다고 볼 수 없다.
```
#### 실제 최초 응답과 모델 출력

- caseId: `6a22950f86fd308968e11320-q19`
- 모델: `gpt-5.6-terra`, effort `medium`
- 실제 promptVersion: `source-direct-problem-dialogue-prompt-v2`
- 호출 시각: `2026-09-08T16:04:21.799Z`
- 기대 행동 / 관측 행동: `ASK_CORRECTIVE` / `ASK_CORRECTIVE`
- 행동 일치: true
- 비용·지연: USD 0.0067824 / 7490ms

##### 학생 관찰 원문

```json
[
  {
    "observationId": "O1",
    "kind": "INITIAL_SUBMISSION",
    "initialChoiceId": "C2",
    "submittedChoiceId": "C2",
    "selectedChoiceId": "C2",
    "rationale": "빛을 받은 쪽의 옥신 농도가 높아지고 줄기도 그쪽으로 굽기 때문에 ②가 가장 적절하다.",
    "temporalRole": "INITIAL"
  }
]
```
##### 모델의 구조화 출력

```json
{
  "schemaVersion": "source-direct-problem-evaluator-output-v2",
  "mode": "DIAGNOSE_PATH",
  "basedOnObservationIds": [
    "O1"
  ],
  "assessment": "CLEAR_ERROR",
  "learningState": "PATH_CLARIFIED",
  "divergenceLayer": "CONCEPT_SCENARIO_MAPPING",
  "reason": "학생은 (가)에서 빛을 받은 쪽의 옥신 농도가 높다고 보았지만, 지문은 빛을 받은 쪽의 포토트로핀이 활성화되어 옥신이 그늘진 쪽으로 수송된다고 설명한다. 따라서 빛을 받은 쪽의 옥신 농도가 높아진다는 전제가 틀렸다.",
  "reconstructedPath": "빛을 받은 쪽의 옥신 농도가 높아지고 그쪽으로 줄기가 굽는다고 판단하여 ②를 선택했다.",
  "studentEvidence": [
    {
      "observationId": "O1",
      "quote": "빛을 받은 쪽의 옥신 농도가 높아지고 줄기도 그쪽으로 굽기 때문에"
    }
  ],
  "sourceEvidence": [
    {
      "kind": "TEXT",
      "source": "PASSAGE",
      "quote": "빛을 감지하는 광수용체인 '포토트로핀'은 빛을 받은 쪽에서 활성화되어, 그늘진 쪽으로 옥신 수송을 유발한다."
    },
    {
      "kind": "TEXT",
      "source": "PASSAGE",
      "quote": "따라서 그늘진 쪽의 옥신 농도가 높아져 생장이 촉진되면, 줄기가 빛을 향해 굽게 된다."
    },
    {
      "kind": "VISUAL",
      "mediaId": "MEDIA2",
      "description": "(가) 그림에서 빛은 줄기의 오른쪽에서 비추고, 줄기는 오른쪽인 빛 쪽으로 굽어 있다."
    }
  ],
  "nextAction": {
    "type": "ASK_CORRECTIVE",
    "question": "(가)에서 빛을 받은 쪽에서 활성화된 포토트로핀이 옥신을 어느 쪽으로 수송하게 하는지, 지문의 표현대로 답해 볼래?",
    "purpose": "빛을 받은 쪽의 옥신 농도가 높다는 오류를 그늘진 쪽으로의 옥신 재분포 관계로 교정한다."
  }
}
```
원공급자 출력인 `rawOutput`과 위 최종 `output`은 이 호출에서 바이트 직렬화 기준 동일하다.

## 8. 웹앱에 요청할 검토 질문

1. 각 단계에서 학생이 실제로 말한 내용만으로 `SUPPORTED/UNCERTAIN/CLEAR_ERROR` 또는 후속 상태를 판정했는가?
2. 모호함을 오류로 과잉 확정하거나, 반대로 명시적 오류를 불충분 근거로 놓친 사례가 있는가?
3. 진단 질문은 가능한 사고 경로를 구별하면서도 정답 방향을 먼저 제공하지 않는가?
4. 교정 질문은 오류 한 개를 정확히 겨냥하며 정답 문장을 대신 말하지 않는가?
5. 학생의 짧은 후속 답변을 누적 문맥 안에서 올바르게 해석했는가?
6. 수정이 실제로 확인되기 전에 재선택을 허용하거나, 수정 뒤에도 불필요하게 질문을 이어 간 사례가 있는가?
7. 정답 학생에게 요구하는 근거 수준이 너무 느슨하거나 과도하지 않은가?
8. `reason`과 `reconstructedPath`가 학생 발화에 없던 내용을 보충하지 않는가?
9. v1에서 v2로 추가된 규칙이 기존 전체 사이클의 좋은 동작을 훼손할 가능성이 있는가?
10. 실제 학생 대상 guarded pilot 전에 반드시 추가해야 할 최소 대조 사례는 무엇인가?

## 9. 알려진 미검증 경계

- “왠지 ② 같다”, “관련 있어 보인다”, “둘 중 헷갈렸다”처럼 판단 방향이 없는 진짜 모호한 오답에서의 과잉 교정률
- 실제 학생이 진단 질문에 회피, 부분 답변, 새 오류로 답할 때의 회복률
- 현재 v2 프롬프트의 완전한 다중 턴 회귀
- 비공개 새 문항과 실제 학생 집단에서의 일반화
- 도움 뒤 수행이 도움 없는 새 문항으로 전이되고 유지되는지 여부

## 10. 원본 산출물 경로

- v1 최초 전체 run: `docs/experiments/problem-source-direct-live-canary-2026-09-08/results.json`
- v1 수리 후 표적 재실행: `docs/experiments/problem-source-direct-live-canary-2026-09-08/repair-1/results.json`
- v1 최종 보고서: `docs/experiments/problem-source-direct-live-canary-2026-09-08/FINAL-REPORT.md`
- v2 다중 이미지 최초 run: `docs/experiments/problem-source-direct-multi-image-canary-2026-09-09/results.json`
- v2 다중 이미지 표적 재실행: `docs/experiments/problem-source-direct-multi-image-canary-2026-09-09/repair-1/results.json`
- v2 다중 이미지 최종 보고서: `docs/experiments/problem-source-direct-multi-image-canary-2026-09-09/FINAL-REPORT.md`
- 현행 운영 정책: `docs/PROBLEM-SOLVING-SOURCE-DIRECT-OPERATIONAL-POLICY-2026-09-08.md`
