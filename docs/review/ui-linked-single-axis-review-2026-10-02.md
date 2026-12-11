# UI 연결 문단 골드의 단일 축 검토 — 2026-10-02

## 범위와 검토 수준

연결 가능한 정확 원문 6지문·30문단 전체에서 원문, 기존 골드, 조건부 L1/L2 자산의 구체 축을 대조했다. 단일 축 전부를 상세 검토했다. 저장된 사용자의 현재 모드는 확인하지 않았으므로 두 모드를 구분한다. 아래 의미 판정은 Codex의 원문 대조 검토이며 독립 사람 승인이나 실모델 평가 결과가 아니다. API 호출·골드 수정·UI 변경은 없다.

## 확인된 수치와 연결

- 기존 V4: 30문단·48축. 단일 축 14문단, 2축 14문단, 3축 2문단.
- 개발자 조건부 L1/L2: 30문단·51축. 단일 축 12문단, 2축 15문단, 3축 3문단.
- 연결 근거: `packages/app/src/server/content.ts`의 `loadDialoguePassages`, `loadDialogueGold`, `loadConditionalMetaGold`; `packages/app/src/server/dialogue.ts`의 `listPassages`, `createParagraphRuntime`.
- 학생 기본은 V4, 개발자는 저장된 모드를 재사용한다: `packages/app/src/client/DialogueApp.tsx`.

## 핵심 판단

사용자의 우려는 일부 사례에서 타당하다. 다만 두 문제를 구분해야 한다.

1. **내용은 남지만 평가 단위가 너무 큼**: mRNA 5문단처럼 전달·방출·면역의 여러 단계가 하나의 긴 description에 모두 남아 있다. 무손실일 수 있어도 부분 이해의 위치를 축별로 공개하기 어렵다. 이것이 단일 축의 가장 분명한 문제다.
2. **내용 자체가 추상화되거나 빠짐**: 기존 법인 1문단은 분류가 축에서 빠지고, 기존 법인 5문단은 어느 쪽이 어떤 요건인지 방향이 description에 없다. 축 개수만 늘려서는 해결되지 않는다. 조건부 자산은 두 사례의 해당 내용을 복원했다.

분해 프롬프트 `packages/pipeline/experiments/dialogue/central-axis-decomposition-prompt-v2.md`는 인과사슬·대조·분류·원리와 적용·정책 대응 및 범위 논쟁을 한 축으로 묶도록 명시한다. 이는 거시 이야기 구성 원칙으로는 이해할 수 있으나, 학생의 부분 이해 판정·질문·공개의 단위로 그대로 쓰면 너무 큰 축을 만들 수 있다. 원문이 아니라 centralStory만 입력하므로 중심 이야기 단계에서 빠진 내용은 분해 단계에서 복원하지 못한다.

## 우선 재검토 후보 (제안, 미승인)

### mRNA 5문단 — 최우선, 두 모드 모두 1축

현행 AX1은 pH에 따른 복합체 형성·흡착 회피 → 내포 작용 → 엔도솜 산성화·방출 → 단백질 합성·면역을 모두 묶는다. 각 단계의 성립 조건과 기능이 다르고, 복합체 형성을 정확히 설명하면서 방출 기전을 놓치는 학생을 구분할 실익이 크다.

제안하는 3축:
- 낮은 pH에서 결합하고 pH를 높이면 중성 복합체를 형성하여 혈장 단백질 흡착을 피한다.
- 복합체가 수용체 결합·내포 작용으로 진입하고, 엔도솜 산성화로 막이 불안정해져 mRNA가 세포질에 방출된다.
- 방출된 mRNA가 바이러스 단백질 합성과 기억 세포 생성으로 이어져 감염에 대비하게 한다.

원인과 결과 연결은 각 축 안에 보존한다. 모든 MR을 별도 축으로 만들자는 제안은 아니다.

### 정보 비대칭 2문단 — 우선, 두 모드 모두 1축

정보 문제 발생과 표시 의무 대응, 그리고 **누구에게까지 의무를 부과할지**라는 범위 논쟁이 묶여 있다. 정책 존재를 이해하는 것과 현재 대상/확대 주장 대상을 구별하는 것은 다른 진단 질문이다.

제안하는 2축:
- AI 허위·과장 광고의 정보 비대칭에 정부가 제품·서비스 제공 사업자의 사용 여부 표시 의무로 대응한다.
- 광고 정보 제공자·플랫폼 사업자까지 같은 의무를 확대할지를 두고 개입 범위가 논쟁된다.

이는 현행 프롬프트의 정책 전개 결합 원칙에 대한 수정 후보이므로 바로 자산에 반영하지 않는다.

### mRNA 3문단 — 우선 경계 후보, 두 모드 모두 1축

양친매성 → 막 배열·형성 → 친수성 물질 투과 차단이 한 축이다. 단일 인과 설명으로 읽을 수 있으나, 막을 이루는 원리와 그 막이 만드는 전달 장벽을 따로 확인할 필요가 있다면 2축이 낫다. 후보 경계는 ‘양친매성과 배열에 따른 막 형성’ / ‘그 구조에 따른 친수성 물질 투과 차단’. 과도한 결합이라는 확정 판정은 유보한다.

## 단일 축 전체 사례 판단

아래는 분해 개수의 정답표가 아니라 다음 수정 범위를 고르기 위한 검토다.

| 문단 | 기존→조건부 축 수 | 원문 대조 판단 |
|---|---:|---|
| mRNA 1 | 1→2 | 감염·면역 기전과 백신의 예방 적용이 분리된 조건부 자산이 진단에 더 적합 |
| mRNA 3 | 1→1 | 막 형성과 투과 장벽을 2축으로 나눌 경계 후보 |
| mRNA 4 | 1→2 | 실험실의 반발 억제와 체내의 흡착 한계가 조건부 자산에서 분리됨 |
| mRNA 5 | 1→1 | 여러 기능 단계의 과결합, 우선 3축 후보 |
| 표면 장력 3 | 1→1 | 하나의 기포 합체 현상·적용, 유지 타당. 원문에 없는 공기 이동 방향은 추가하지 않음 |
| 표면 장력 4 | 1→1 | 구형 잉크 방울의 내외 압력 관계 하나, 유지 타당 |
| 표면 장력 6 | 1→1 | 적정 범위와 양쪽 이탈 결과라는 하나의 조건 대조, 유지 타당. 기존 description의 ‘서로 다른 문제’보다 조건부의 분사 실패/오염 명시가 구체적 |
| 법인 1 | 1→3 | 기존 축의 분류 누락·소유와 운용 통제 결합. 조건부는 분류/소유/운용 통제로 보완 |
| 법인 5 | 1→1 | 한 기준에 따른 비교이므로 단일 축 타당. 기존은 방향이 추상적, 조건부는 외부 유출과 의결 요건의 구체 대응 보존 |
| 도파민 3 | 1→1 | 직접/간접 경로가 만드는 반대 결과를 하나의 대조로 유지 가능. 중간 기전의 필수 범위는 개수와 별개로 검토 |
| 도파민 4 | 1→1 | 두 경로의 상반 조절이 같은 운동 촉진에 기여하는 종합 구조, 유지 가능 |
| 정보 비대칭 2 | 1→1 | 정책 대응과 적용 대상 범위 논쟁을 분리할 우선 후보 |
| 정보 비대칭 3 | 1→2 | 이론과 제도적 반영을 조건부에서 분리. 추가된 필수 범위의 타당성은 별도 사람 검토 필요 |
| 정보 비대칭 5 | 1→2 | 기존 대조는 유지 가능. 조건부의 오늘날 되새길 필요 AX2는 독립 핵심인지 의문: 축을 늘리는 것이 항상 개선은 아님 |
| 공손룡 1 | 2→1 | 명실 문제의 철학적 독립과 대표 논쟁은 짧은 역사적 도입으로 통합 가능 |
| 공손룡 3 | 2→1 | 형체/색과 요구 대상 차이는 같은 주장의 두 근거. 진단상 2축도 가능하지만 현행 결합을 과압축으로 단정하기 어려움 |
| 공손룡 5 | 2→1 | 외연에 따른 분류 체계와 상황에 따라 유명도 사명이 되는 사용 조건. 후자를 놓치는 사례가 있으면 2축 재검토 후보 |

## 제안의 적용 경계

현재 D-0010/D-0013의 축 description만을 통과 기준으로 삼는 원칙과 D-0047의 별도 실험 모드 결정을 유지한다. 축 분리는 질문·PASS 범위를 바꾸는 변경이므로 아직 승인 정책으로 기록하지 않는다. 우선 mRNA 5와 정보 비대칭 2의 기존 의미를 보존한 분리 후보를 검토하고, 부분 누락·충분 응답·명시적 오류에서 질문 위치와 최종 판정을 대조하는 것이 적절하다. 이번 정적 검토만으로 실제 과수용·과개입 발생률이나 분리 효과를 주장하지 않는다.

## 자산별 추적 경로


### 법인의 종류와 자산 운용의 법적 통제

원문: `packages/pipeline/fixtures/experiments/dialogue/passages/corporate-law.json`

- 1문단: 1→3축. 기존 `packages/pipeline/fixtures/experiments/dialogue/gold-v2/corporate-law-p1.json`; 조건부 `packages/pipeline/fixtures/experiments/dialogue/conditional-meta-v1/corporate-law-p1.json`
- 2문단: 3→3축. 기존 `packages/pipeline/fixtures/experiments/dialogue/gold-v2/corporate-law-p2.json`; 조건부 `packages/pipeline/fixtures/experiments/dialogue/conditional-meta-v1/corporate-law-p2.json`
- 3문단: 2→2축. 기존 `packages/pipeline/fixtures/experiments/dialogue/gold-v2/corporate-law-p3.json`; 조건부 `packages/pipeline/fixtures/experiments/dialogue/conditional-meta-v1/corporate-law-p3.json`
- 4문단: 2→2축. 기존 `packages/pipeline/fixtures/experiments/dialogue/gold-v2/corporate-law-p4.json`; 조건부 `packages/pipeline/fixtures/experiments/dialogue/conditional-meta-v1/corporate-law-p4.json`
- 5문단: 1→1축. 기존 `packages/pipeline/fixtures/experiments/dialogue/gold-v2/corporate-law-p5.json`; 조건부 `packages/pipeline/fixtures/experiments/dialogue/conditional-meta-v1/corporate-law-p5.json`

### 도파민의 합성, 수용체, 수의적 운동 조절

원문: `packages/pipeline/fixtures/experiments/dialogue/passages/dopamine-motor-control.json`

- 1문단: 2→2축. 기존 `packages/pipeline/fixtures/experiments/dialogue/gold-v2/dopamine-motor-control-p1.json`; 조건부 `packages/pipeline/fixtures/experiments/dialogue/conditional-meta-v1/dopamine-motor-control-p1.json`
- 2문단: 3→3축. 기존 `packages/pipeline/fixtures/experiments/dialogue/gold-v2/dopamine-motor-control-p2.json`; 조건부 `packages/pipeline/fixtures/experiments/dialogue/conditional-meta-v1/dopamine-motor-control-p2.json`
- 3문단: 1→1축. 기존 `packages/pipeline/fixtures/experiments/dialogue/gold-v2/dopamine-motor-control-p3.json`; 조건부 `packages/pipeline/fixtures/experiments/dialogue/conditional-meta-v1/dopamine-motor-control-p3.json`
- 4문단: 1→1축. 기존 `packages/pipeline/fixtures/experiments/dialogue/gold-v2/dopamine-motor-control-p4.json`; 조건부 `packages/pipeline/fixtures/experiments/dialogue/conditional-meta-v1/dopamine-motor-control-p4.json`

### 공손룡과 후기 묵가의 명실론

원문: `packages/pipeline/fixtures/experiments/dialogue/passages/gongsun-long-later-mohists.json`

- 1문단: 2→1축. 기존 `packages/pipeline/fixtures/experiments/dialogue/gold-v2/gongsun-long-later-mohists-p1.json`; 조건부 `packages/pipeline/fixtures/experiments/dialogue/conditional-meta-v1/gongsun-long-later-mohists-p1.json`
- 2문단: 2→2축. 기존 `packages/pipeline/fixtures/experiments/dialogue/gold-v2/gongsun-long-later-mohists-p2.json`; 조건부 `packages/pipeline/fixtures/experiments/dialogue/conditional-meta-v1/gongsun-long-later-mohists-p2.json`
- 3문단: 2→1축. 기존 `packages/pipeline/fixtures/experiments/dialogue/gold-v2/gongsun-long-later-mohists-p3.json`; 조건부 `packages/pipeline/fixtures/experiments/dialogue/conditional-meta-v1/gongsun-long-later-mohists-p3.json`
- 4문단: 2→2축. 기존 `packages/pipeline/fixtures/experiments/dialogue/gold-v2/gongsun-long-later-mohists-p4.json`; 조건부 `packages/pipeline/fixtures/experiments/dialogue/conditional-meta-v1/gongsun-long-later-mohists-p4.json`
- 5문단: 2→1축. 기존 `packages/pipeline/fixtures/experiments/dialogue/gold-v2/gongsun-long-later-mohists-p5.json`; 조건부 `packages/pipeline/fixtures/experiments/dialogue/conditional-meta-v1/gongsun-long-later-mohists-p5.json`

### 정보 비대칭과 사상의 자유 시장 이론

원문: `packages/pipeline/fixtures/experiments/dialogue/passages/information-asymmetry-free-marketplace.json`

- 1문단: 2→2축. 기존 `packages/pipeline/fixtures/experiments/dialogue/gold-v2/information-asymmetry-free-marketplace-p1.json`; 조건부 `packages/pipeline/fixtures/experiments/dialogue/conditional-meta-v1/information-asymmetry-free-marketplace-p1.json`
- 2문단: 1→1축. 기존 `packages/pipeline/fixtures/experiments/dialogue/gold-v2/information-asymmetry-free-marketplace-p2.json`; 조건부 `packages/pipeline/fixtures/experiments/dialogue/conditional-meta-v1/information-asymmetry-free-marketplace-p2.json`
- 3문단: 1→2축. 기존 `packages/pipeline/fixtures/experiments/dialogue/gold-v2/information-asymmetry-free-marketplace-p3.json`; 조건부 `packages/pipeline/fixtures/experiments/dialogue/conditional-meta-v1/information-asymmetry-free-marketplace-p3.json`
- 4문단: 2→2축. 기존 `packages/pipeline/fixtures/experiments/dialogue/gold-v2/information-asymmetry-free-marketplace-p4.json`; 조건부 `packages/pipeline/fixtures/experiments/dialogue/conditional-meta-v1/information-asymmetry-free-marketplace-p4.json`
- 5문단: 1→2축. 기존 `packages/pipeline/fixtures/experiments/dialogue/gold-v2/information-asymmetry-free-marketplace-p5.json`; 조건부 `packages/pipeline/fixtures/experiments/dialogue/conditional-meta-v1/information-asymmetry-free-marketplace-p5.json`

### mRNA 백신과 지질 나노 입자

원문: `packages/pipeline/fixtures/experiments/dialogue/passages/mrna-vaccine-lipid-nanoparticle.json`

- 1문단: 1→2축. 기존 `packages/pipeline/fixtures/experiments/dialogue/gold-v2/mrna-vaccine-lipid-nanoparticle-p1.json`; 조건부 `packages/pipeline/fixtures/experiments/dialogue/conditional-meta-v1/mrna-vaccine-lipid-nanoparticle-p1.json`
- 2문단: 2→2축. 기존 `packages/pipeline/fixtures/experiments/dialogue/gold-v2/mrna-vaccine-lipid-nanoparticle-p2.json`; 조건부 `packages/pipeline/fixtures/experiments/dialogue/conditional-meta-v1/mrna-vaccine-lipid-nanoparticle-p2.json`
- 3문단: 1→1축. 기존 `packages/pipeline/fixtures/experiments/dialogue/gold-v2/mrna-vaccine-lipid-nanoparticle-p3.json`; 조건부 `packages/pipeline/fixtures/experiments/dialogue/conditional-meta-v1/mrna-vaccine-lipid-nanoparticle-p3.json`
- 4문단: 1→2축. 기존 `packages/pipeline/fixtures/experiments/dialogue/gold-v2/mrna-vaccine-lipid-nanoparticle-p4.json`; 조건부 `packages/pipeline/fixtures/experiments/dialogue/conditional-meta-v1/mrna-vaccine-lipid-nanoparticle-p4.json`
- 5문단: 1→1축. 기존 `packages/pipeline/fixtures/experiments/dialogue/gold-v2/mrna-vaccine-lipid-nanoparticle-p5.json`; 조건부 `packages/pipeline/fixtures/experiments/dialogue/conditional-meta-v1/mrna-vaccine-lipid-nanoparticle-p5.json`

### 표면 장력과 라플라스 식

원문: `packages/pipeline/fixtures/experiments/dialogue/passages/surface-tension-laplace.json`

- 1문단: 2→2축. 기존 `packages/pipeline/fixtures/experiments/dialogue/gold-v2/surface-tension-laplace-p1.json`; 조건부 `packages/pipeline/fixtures/experiments/dialogue/conditional-meta-v1/surface-tension-laplace-p1.json`
- 2문단: 2→2축. 기존 `packages/pipeline/fixtures/experiments/dialogue/gold-v2/surface-tension-laplace-p2.json`; 조건부 `packages/pipeline/fixtures/experiments/dialogue/conditional-meta-v1/surface-tension-laplace-p2.json`
- 3문단: 1→1축. 기존 `packages/pipeline/fixtures/experiments/dialogue/gold-v2/surface-tension-laplace-p3.json`; 조건부 `packages/pipeline/fixtures/experiments/dialogue/conditional-meta-v1/surface-tension-laplace-p3.json`
- 4문단: 1→1축. 기존 `packages/pipeline/fixtures/experiments/dialogue/gold-v2/surface-tension-laplace-p4.json`; 조건부 `packages/pipeline/fixtures/experiments/dialogue/conditional-meta-v1/surface-tension-laplace-p4.json`
- 5문단: 2→2축. 기존 `packages/pipeline/fixtures/experiments/dialogue/gold-v2/surface-tension-laplace-p5.json`; 조건부 `packages/pipeline/fixtures/experiments/dialogue/conditional-meta-v1/surface-tension-laplace-p5.json`
- 6문단: 1→1축. 기존 `packages/pipeline/fixtures/experiments/dialogue/gold-v2/surface-tension-laplace-p6.json`; 조건부 `packages/pipeline/fixtures/experiments/dialogue/conditional-meta-v1/surface-tension-laplace-p6.json`
