# 문항 골드 자산 원장

- 원장 기준일: 2026-09-09 KST
- 대상: 2026-09-03에 실행한 prospective 문항 골드 표본 24문항
- 표본 버전: `problem-gold-prospective-sample-v1`
- 생성 스키마: `problem-solving-gold-v2`
- 현재 자산 상태: 원천 입력 24개, API 원응답 24개, 스키마 유효 후보 23개,
  사람 승인 0개, 운영 승격 0개
- 현재 웹앱 배포 상태: **미연결**. 이 실험의 후보 파일을 웹앱이 운영 골드로 읽지 않는다.

이 문서는 원문·문항·정답이 확보된 상태, 모델이 만든 후보, 사람이 승인한 골드, 실제 운영 자산을
서로 구분하기 위한 원장이다. 현 시점에 **승인된 문항 골드는 0개**다. 아래의 23개를 편의상
“후보 골드”라고 부를 수는 있지만, 검토가 끝난 정본이나 운영 골드라고 부르면 안 된다.

## 1. 현재 수량과 상태

| 항목 | 수량 | 의미 |
|---|---:|---|
| 전체 원천 answer record | 713 | 표본 추출 전 원천 레코드 |
| 필터 통과 후보군 | 451 | 기존 실험 문항 제외 등 선택 정책을 통과한 후보 |
| 고정 표본 | 24지문 / 24문항 | 한 지문당 한 문항으로 고정한 생성 대상 |
| 원천 입력 스냅샷 | 24 | 지문·문항·선지·정답·미디어를 보존 |
| API 생성 응답 | 24 | 모든 표본에 대해 1회씩 응답 수신; API 실패 0 |
| 원응답 스키마 통과 | 2 | 모델 원출력을 그대로 검증한 결과 |
| 결정론적 정규화 후 스키마 통과 | 23 | 자동 정규화 75건을 적용한 후보 |
| 후보 생성 실패 | 1 | 볼록 렌즈 11번; 복수 정답이 생기는 의미 오류 |
| 사람 검토 파일 | 23 | 모두 `PENDING`; 후보·충분근거 파일 해시를 고정 |
| 사람 승인 / 기각 | 0 / 0 | reviewer와 reviewedAt도 모두 비어 있음 |
| 승인 승격 파일 | 0 | `approved-blind-gold.json`이 존재하지 않음 |
| 운영 사용 가능 | 0 | 승인 및 안전 게이트를 통과한 자산 없음 |
| 기존 문단 골드 11지문과 연결 | 11문항 | 원문 문항 11, 후보 10, 후보 실패 1, 승인 0 |

24문항 구성은 인문 8, 사회 8, 과학 8이며, 정문항 12와 부정문항 12로 균형을 맞췄다.
시나리오형 13, 계산형 6, 표본 선택기 기준 시각 자료 포함 10, 복수 조건형 21이다. 이 수치는
표본의 구성 특성이지 골드 품질의 승인 결과가 아니다.

## 2. 상태 용어

| 상태 | 이 원장에서의 의미 |
|---|---|
| 원천 입력 | 생성에 실제 투입한 지문, 발문, 선지, 정답, 미디어의 스냅샷 |
| API 원응답 | 모델 공급자의 첫 구조화 응답. 스키마나 의미 정확성을 보장하지 않음 |
| 후보 골드 | 원응답에 결정론적 정규화를 적용하고 스키마 검증을 통과한 `candidate-gold.json` |
| 검토 대기 | 후보와 충분근거 후보의 해시는 고정됐지만 사람이 아직 승인하지 않은 상태 |
| 승인 골드 | 사람이 주장·추론·필수 전제·정답 제약·시각 자료를 검토하고 승인한 자산 |
| 운영 골드 | 승인본을 승격한 뒤 prospective 안전 게이트까지 통과해 런타임에 연결한 자산 |

스키마 통과는 JSON 구조와 교차 필드 제약이 맞는다는 뜻이다. 지문의 의미, 추론 방향,
충분근거 집합, 시각 자료 해석이 맞다는 보증은 아니다.

## 3. 생성 및 승인 단계

현재 구현된 전체 경로는 다음과 같다.

```text
713개 answer record
→ 기존 실험 제외·분야/문항 특성 기준 필터링
→ 451개 후보에서 24개 고정 표본 선택
→ 원천 result + enrichment + 문항 번호의 sourceHash 검증
→ 지문·발문·선지·정답·미디어 추출 및 source-input 저장
→ 문항별 API 1회 생성
→ 공급자 원응답 선저장
→ source fidelity 주입 및 원응답 스키마 검증
→ 결정론적 교차 필드 정규화
→ 재검증
→ candidate-gold + sufficient-ground-candidates 생성
→ 사람 검토 파일 생성(PENDING)
→ 사람 승인
→ approved-blind-gold 승격
→ prospective blind 안전 게이트
→ 운영 연결
```

현재 도달한 지점은 사람 검토 파일 생성까지다. 사람 승인부터 운영 연결까지는 실행되지 않았다.

### 단계별 판단 원칙

1. **표본 고정**: 문항마다 원천 경로와 해시를 고정해 생성 이후 원문이 바뀌는 일을 막는다.
2. **원응답 보존**: 정규화보다 먼저 공급자 응답을 저장해 모델 출력과 사후 보정을 구분한다.
3. **결정론적 정규화**: 누락된 answer 필드 정렬, premise reference 재구축,
   decisive/conclusion 분리 등 구조적 정합성을 보정한다. 의미 오류를 사람이 대신 고치는 단계가
   아니다.
4. **후보 생성**: 스키마를 통과한 경우에만 후보 골드와 충분근거 후보를 만든다.
5. **사람 검토**: 모든 주장과 추론 방향, 최소 전제, 정답표에 끌려간 추론, 시각 자료 의미를
   확인하고 사용할 충분근거 집합을 승인한다.
6. **승격**: 검토 파일의 해시와 현재 후보 파일이 일치하고 상태가 승인일 때만 승인본을 만든다.
7. **안전 게이트**: 실제 관측값이 있으며 일곱 유해 사건이 모두 0이어야 prospective 사용을
   허용한다.

## 4. 원천과 표본 고정 상태

- 표본 manifest:
  `packages/pipeline/experiments/problem-solving/prospective-gold-sample-v1.json`
- manifestVersion: `problem-gold-prospective-sample-v1`
- 선택 seed: `prospective-gold-sample-2026-09-03-v1`
- 원천 root: `/Users/mac/Projects/csat-literacy-trainer/data`
- 표본 manifest 파일 바이트 SHA-256:
  `0ad2f6f91082e0b2118e16053598ae82e32548e6eea4203bf19ea5934a954bba`
- 선택 정책: 기존 14문항 제외, 지문당 최대 한 문항, 분야와 정·부정 발문 균형,
  시나리오·계산·시각·복수 조건 및 `CONTRADICTS`·`DOES_NOT_JUSTIFY` 포함

manifest의 `createdAt`은 `2026-09-03T00:00:00.000Z`로 기록돼 있다. 그러나 개별 API
메타데이터의 실제 호출 범위는 `2026-09-02T15:52:51.850Z`부터
`2026-09-02T16:06:00.675Z`, 즉 2026-09-03 00:52:51~01:06:00 KST다. manifest의 선언 시각은
실제 실행보다 뒤이므로 실제 생성 시각으로 사용할 수 없다. 표본의 논리적 기준일 또는 사후
기록값으로만 취급한다.

각 `source-input.json`에는 표본 메타데이터와 함께 생성에 투입한 지문, 발문, 선지, 정답,
미디어 정보가 들어 있다. 실행 코드는 원천 result JSON, enrichment JSON, 문항 번호를 결합한
해시를 manifest의 `sourceHash`와 비교한 뒤 생성했다.

## 5. 실제 생성 조건과 비용

| 항목 | 기록값 |
|---|---|
| 실행 기준 커밋 | `d4391fc` |
| 모델 | `gpt-5.6-terra` |
| reasoning effort | `medium` |
| 프롬프트 버전명 | `problem-gold-generation-prompt-v2` |
| 출력 스키마 | `problem-solving-gold-v2` |
| 호출 수 | 24 |
| 실행 시간 합계 | 1,333,054ms |
| input / cached input / output tokens | 144,862 / 85,836 / 150,415 |
| 적용 가격 스냅샷 | 2026-09-02; input $2/M, cached $0.2/M, output $12/M |
| 추정 비용 | USD 1.940190; 문항당 평균 USD 0.080841 |
| API 저장 옵션 | `store: false` |

개별 `generation-metadata.json`에는 고유 response ID, 호출 시각, 모델, effort, 프롬프트·스키마
버전명과 사용량이 남아 있다. 기준 커밋 `d4391fc`의 프롬프트 파일
`packages/pipeline/experiments/problem-solving/problem-gold-generation-prompt-v2.md`의 파일 바이트
SHA-256은 `99b3caf3616dd8600c79c81cf1e2ef61c5adeb1c89f97ad919b3ba281cdf25ad`다.
원장 기준일의 현재 파일도 기준 커밋의 파일과 바이트 단위로 같다.

다만 개별 실행 메타데이터에는 프롬프트 **버전명만** 있고 본문 해시나 커밋이 직접 기록돼 있지
않다. 실행 보고서가 기준 커밋을 선언하고 그 커밋의 파일을 복원할 수 있으므로 프롬프트 본문은
간접적으로 재구성할 수 있지만, 각 API 호출 레코드가 그 해시를 직접 증명하는 구조는 아니다.
향후에는 호출 메타데이터 자체에 프롬프트 본문 해시를 기록해야 한다.

## 6. 자동 정규화와 품질 상태

원응답 24개 중 스키마를 그대로 통과한 것은 2개였다. 75건의 결정론적 정규화 뒤 23개가
통과했다.

| 정규화 종류 | 건수 |
|---|---:|
| 누락된 정답 필드 정렬 | 32 |
| premise reference 재구축 | 23 |
| decisive step과 conclusion step 분리 | 17 |
| 오답 경로에서 실제 정답 제거 | 2 |
| 사용되지 않은 supplement policy 제거 | 1 |

유효 후보 23개에는 문항 추론 139개가 있으며 `SUPPORTS` 76, `CONTRADICTS` 40,
`DOES_NOT_JUSTIFY` 23개다. 충분근거 후보는 115개다.

생산 요약의 위험 집계는 24개 중 HIGH 11개다. 이는 후보 자체가 없는 한 문항을 HIGH로 포함한
값이다. 실제 후보 23개의 사람 검토 파일에서는 HIGH 10, MEDIUM 6, LOW 7이다. 검토 파일에
기록된 위험 사유는 `ANSWER_KEY_CONSTRAINED` 10, `DOES_NOT_JUSTIFY` 10,
`MULTIPLE_INFERENCES` 8, `VISUAL_REQUIRED` 3이다. 이 위험도는 승인 판정이 아니라 사람이
집중 검토할 우선순위다.

## 7. 문항 후보에 포함된 내용

유효한 23개 `candidate-gold.json`은 모두 `problem-solving-gold-v2`이며
`reviewStatus: candidate`다. 주요 내용은 다음과 같다.

- 원천 식별 및 발문: `source`, `passageId`, `questionId`, `stem`, `stemPolarity`, `scenario`
- 선지와 정답: `choices`, `answerChoiceId`
- 지문 세부 골드와 선지 주장: `passageDetailGold`, `optionClaims`
- 시각 자료: `mediaAssets`, `visualAssertions`
- 추론 그래프: `itemInferences`
- 정답 경로: `requiredPathStepIds`, `decisivePathStepIds`, `conclusionStepIds`
- 대표 오답 경로: `representativeWrongPaths`
- 참조 풀이: `referencePath`, `finalAnswerExplanation`
- 보조 해설 추론: `supplementalExplanationInferences`
- 검토 정보: `reviewNotes`

`sufficient-ground-candidates.json`은 학생의 근거가 정답 판단에 충분한지 판정할 수 있도록 추론
단계 집합의 후보를 기록한다. 사람이 승인한 집합은 아직 없다.

## 8. 문항별 산출물과 무결성

산출물 root는 다음과 같다.

`docs/experiments/problem-gold-prospective-blind-2026-09-03/gold-production/artifacts`

| 문항별 파일 | 수량 | 역할 |
|---|---:|---|
| `source-input.json` | 24 | 생성 입력과 원천 스냅샷 |
| `first-generation-response.json` | 24 | 공급자 원응답 |
| `generation-metadata.json` | 24 | 실행 조건·response ID·사용량 |
| `initial-validation.json` | 24 | 원응답 검증과 정규화 내역 |
| `production-measurement.json` | 24 | 문항별 비용·지연·품질 측정 |
| `production-status.json` | 24 | 최종 생산 상태 |
| `candidate-gold.json` | 23 | 스키마 유효 후보 |
| `sufficient-ground-candidates.json` | 23 | 충분근거 집합 후보 |
| `human-review.json` | 23 | 사람 검토 상태와 대상 해시 |
| 입력 미디어 파일 | 15 | 생성 API에 `detail: high`로 전달한 이미지 |

23개 `human-review.json`의 `goldHash`와
`sufficientGroundCandidatesHash`를 정규화 JSON 해시 방식으로 다시 계산한 결과 각각 23/23
일치했다. 따라서 검토 대상 파일의 연결 무결성은 유지된다. 그러나 23개 모두 `PENDING`이며
`reviewerId`, `reviewedAt`, `approvedCandidateIds`는 비어 있다.

집계 정본은 다음 두 파일이다.

- 생산 집계:
  `docs/experiments/problem-gold-prospective-blind-2026-09-03/gold-production/production-summary.json`
  - 파일 바이트 SHA-256:
    `a0450c03eef8f142d76121de6835e091102d788f9a8318bdbec4ba92fcd36f65`
- 승인 집계:
  `docs/experiments/problem-gold-prospective-blind-2026-09-03/gold-production/approval-summary.json`
  - 파일 바이트 SHA-256:
    `faad1c21c2aba5455061a6340a0aa447695d366751c55ee2d6082e9012360057`

## 9. 후보 생성 실패 1문항

- caseId: `prospective-69fd388386fd308968e0b9f4-q11`
- 지문: 볼록 렌즈와 비점 수차
- 문항: 11번, 부정 발문, 공식 정답 C3
- 상태: `REQUIRES_HUMAN_CORRECTION`
- 실패 내용: 정규화 후에도 모델의 의미 구조에서는 C2와 C3가 모두 거짓이 되어 유일 정답
  조건을 충족하지 못함
- 존재하는 파일: 원천 입력, 원응답, 메타데이터, 검증, 측정, 상태
- 존재하지 않는 파일: 후보 골드, 충분근거 후보, 사람 검토 파일

이 실패는 JSON 형식을 고치는 것으로 해결할 수 없는 의미 오류다. 원문과 시각 자료를 다시 보고
추론 구조를 사람 검토 또는 재생성해야 한다.

## 10. 공식 해설의 실제 포함 상태

원천 enrichment 24개에는 모두 EBSi 해설 PDF의 URL, 페이지, 섹션, 정답 일치 여부 같은
`official_explanation` **참조 메타데이터**가 있었다. 정답 일치는 24/24였다.

그러나 다음 제한이 있다.

- 공식 해설 PDF 본문이나 요약문은 로컬 자산에 저장되지 않았다.
- 생성 로더는 문항 번호와 정답 선지·정답 텍스트만 유지하고 공식 해설 참조 메타데이터를
  생성 입력에서 제외했다.
- 24개 `source-input.json` 어디에도 공식 해설 본문이 없다.
- 따라서 `supplementalExplanationInferences`는 비어 있고, 후보는 공식 해설과 대조 검증되지
  않았다.

즉 이 실험은 **지문 원문 + 문항 원문 + 공식 정답 + 미디어를 이용한 answer-key/source 기반
후보 생성**이다. 사용자가 처음 구상한 “원문·정답·공식 해설을 모두 입력한 골드 생성”과는
다르다. 공식 해설 교차 검증을 완료하기 전에는 이 23개를 공식 해설 기반 골드라고 기록하면 안
된다.

상세 감사 문서:
`docs/experiments/problem-gold-prospective-blind-2026-09-03/OFFICIAL-EXPLANATION-AUDIT.md`

## 11. 시각 자료 상태

표본 선택기는 지문에 이미지가 하나라도 있으면 시각 문항으로 표시했기 때문에 manifest상
시각 자료 문항은 10개다. 실제 이미지 파일은 15개이며 파일과 내용 해시는 15/15 확보됐다.

사람이 다시 본 결과, 문제 해결에 시각 자료가 실제로 필요한 것은 10개 중 5개였다. 이 가운데
4개는 후보가 생성됐고 볼록 렌즈 1개는 후보 생성에 실패했다. 단순 표·도식은 대체로 해석했지만
다음 한계가 확인됐다.

- 볼록 렌즈의 복잡한 공간 관계를 놓쳐 의미 검증 실패
- 옥신 문항은 의미는 맞았으나 시각 근거가 일반 원문 근거로 기록돼 provenance가 소실됨
- 10개 후보에 시각 주장 17개를 기록했고 기록된 주장 자체는 맞았지만, 시각 정보의 완전한
  coverage는 보장되지 않음

따라서 manifest의 `VISUAL` 표시는 실제 시각 추론 필요 여부가 아니며, LOW 위험 표기도 시각
근거의 출처와 누락을 모두 보증하지 않는다.

상세 감사 문서:
`docs/experiments/problem-gold-prospective-blind-2026-09-03/VISUAL-RECOGNITION-AUDIT.md`

## 12. 문단 골드 11지문과의 연결

현재 승인된 문단 골드 60개가 속한 11개 지문은 모두 24문항 표본과 교집합이 있다. 여기서
“연결”은 각 지문에 딸린 모든 문항을 확보했다는 뜻이 아니라, **표본으로 선택한 한 문항**의
원천 입력이 연결됐다는 뜻이다.

| sourceId | 지문 | 표본 문항 | 원천 입력 | 후보 | 승인 |
|---|---|---:|---|---|---|
| `6a2294f386fd308968e10e95` | 나미브 사막 딱정벌레의 수분 획득 원리와 방법 | 19 | 있음 | PENDING | 없음 |
| `69c0186c78128b2a9bede0c8` | 수치예보와 수치예보 모델의 원리 | 25 | 있음 | PENDING | 없음 |
| `69c0994b78128b2a9bee0922` | 구조물의 하중과 허용응력 | 30 | 있음 | PENDING | 없음 |
| `69fd388386fd308968e0b9f4` | 볼록 렌즈와 비점 수차 | 11 | 있음 | 생성 실패 | 없음 |
| `6a22950f86fd308968e11320` | 옥신의 기능과 식물 생장 조절 | 19 | 있음 | PENDING | 없음 |
| `69bcae308095df3b8c53d9a2` | 블록체인 기술의 특성 | 11 | 있음 | PENDING | 없음 |
| `69c0961c78128b2a9bee0717` | 지진파의 특성과 내진설계 | 32 | 있음 | PENDING | 없음 |
| `69c006f178128b2a9bedd2f3` | 데이터의 결측치와 이상치 처리 | 10 | 있음 | PENDING | 없음 |
| `69c0ad79fa5063deffe1e90b` | 유동성과 금리의 관계 | 22 | 있음 | PENDING | 없음 |
| `69c09163fa5063deffe1c180` | 준거가격과 거래효용 | 15 | 있음 | PENDING | 없음 |
| `69bffa62fa5063deffe19c88` | 법 모델과 임대차 보호 제도 | 8 | 있음 | PENDING | 없음 |

합계는 원천 문항 연결 11/11, 후보 생성 10/11, 승인 0/11이다. 분야 구성은 과학 8,
사회 3, 인문 0이므로 이 교집합만으로 세 분야의 문제 풀이 품질을 일반화할 수 없다.

문단 골드의 상태와 생산 계보는
`docs/PARAGRAPH-GOLD-ASSET-REGISTER-2026-09-09.md`를 정본으로 사용한다.

## 13. 현재 운영 자산과의 구분

저장소에는 별도의 과거 문항 풀이 fixture가 있으며 일부는 `human_reviewed` 상태다. 그것들은
이 prospective 24문항 실험과 다른 자산이다. 또한 이후 비교 실험이 23개 후보를 입력 자료로
읽거나 실험용으로 상태를 변환해 사용했더라도, 그것은 사람 승인이나 운영 승격을 뜻하지 않는다.

이 실험 폴더와 저장소 전체에서 이 24문항에 대한 `approved-blind-gold.json`은 0개다. 따라서
현재 문항 골드 자산을 집계할 때는 다음처럼 말해야 한다.

> 원천이 고정된 24문항과 모델 생성 후보 23개가 있다. 23개는 전부 사람 검토 대기이며,
> 승인·운영 문항 골드는 아직 없다.

## 14. 승인 자산으로 만들기 위해 남은 작업

1. 공식 해설 PDF 본문을 추출하고 문항별 해설 출처·페이지·본문 해시를 생성 입력과 연결한다.
2. 공식 해설을 포함한 재생성 또는 기존 후보와의 교차 검증 중 하나를 명시적으로 선택한다.
3. 볼록 렌즈 실패를 의미 수준에서 수리하고, 실제 시각 추론 필요 여부와 시각 provenance를
   바로잡는다.
4. 24문항 전체의 주장, 추론 방향, 충분근거 후보, 정답표 제약, 시각 자료를 사람이 검토한다.
5. 승인자, 승인 시각, 승인한 충분근거 집합, 수정 내역과 위험도를 기록한다.
6. 해시 검증을 거쳐 승인본으로 승격한다.
7. 수정에 사용하지 않은 문항과 실제 관측값으로 prospective blind 안전 게이트를 실행한다.
8. 게이트 통과 후에만 웹앱 런타임에 연결하고 배포 버전을 별도로 기록한다.

공식 해설 없이 source-only 후보를 별도 실험 자산으로 유지하려면, 공식 해설 기반 골드와 다른
버전·상태명을 사용해야 한다. 두 계보를 같은 “문항 골드”로 합치면 이후 비교 결과를 해석할 수
없다.

## 15. 정본 파일과 구현 경로

### 정본·감사 문서

- 표본 manifest:
  `packages/pipeline/experiments/problem-solving/prospective-gold-sample-v1.json`
- 전체 실험 보고서:
  `docs/experiments/problem-gold-prospective-blind-2026-09-03/REPORT.md`
- 생산 요약:
  `docs/experiments/problem-gold-prospective-blind-2026-09-03/gold-production/production-summary.json`
- 승인 요약:
  `docs/experiments/problem-gold-prospective-blind-2026-09-03/gold-production/approval-summary.json`
- 공식 해설 감사:
  `docs/experiments/problem-gold-prospective-blind-2026-09-03/OFFICIAL-EXPLANATION-AUDIT.md`
- 시각 자료 감사:
  `docs/experiments/problem-gold-prospective-blind-2026-09-03/VISUAL-RECOGNITION-AUDIT.md`

### 실행 구현

- 표본 준비: `packages/pipeline/src/cli/prepare-prospective-gold-sample.ts`
- 생성 실행: `packages/pipeline/src/cli/run-prospective-gold-production.ts`
- 생성 런타임: `packages/pipeline/src/problem-solving/gold-generation-runtime.ts`
- 골드 구조·검증: `packages/pipeline/src/problem-solving/gold-generation.ts`
- 검토·승격 무결성: `packages/pipeline/src/problem-solving/prospective-gold-experiment.ts`
- 사람 승인본 승격: `packages/pipeline/src/cli/promote-prospective-reviewed-gold.ts`
- prospective 안전 게이트:
  `packages/pipeline/src/cli/evaluate-prospective-blind-safety-gate.ts`

## 16. 기록 규칙

- `candidate`, `PENDING`, `APPROVED`, `production`, `deployed`를 서로 바꾸어 쓰지 않는다.
- 스키마 통과 수와 의미 승인 수를 별도로 기록한다.
- 정답만 입력한 생성과 공식 해설까지 검증한 생성을 다른 계보로 기록한다.
- 모델 원출력과 정규화 후 결과를 함께 보존한다.
- 사람이 승인할 때 후보와 충분근거 후보의 해시, 승인자, 시각, 수정량을 반드시 기록한다.
- 프롬프트 버전명뿐 아니라 실제 본문 해시를 실행 메타데이터에 기록한다.
- manifest의 논리적 생성일과 실제 API 호출 시각을 구분한다.
- 실험에서 후보를 사용했다는 사실을 운영 승인으로 간주하지 않는다.
- 웹앱 연결 시 자산 버전, 배포 커밋, 활성화 시각, 롤백 대상을 별도 원장에 추가한다.
