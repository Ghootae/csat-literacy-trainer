# 결정 색인

현재 효력이 있는 결정과 의도적으로 보류·폐기한 선택을 찾는 색인이다. 상세 근거와 재검토
조건은 각 레코드에 있다.

| ID | 상태 | 범위 | 결정 |
|---|---|---|---|
| [`D-0001`](./decisions/D-0001-semantic-relation-verdict.md) | accepted | 문단 평가 | 핵심 의미 관계 보존을 기본 채점축으로 사용 |
| [`D-0002`](./decisions/D-0002-problem-source-direct-runtime.md) | accepted | 문제 풀이 | 전체 런타임을 원문 직접 방식으로 운영 |
| [`D-0003`](./decisions/D-0003-problem-gold-offline-only.md) | accepted | 문제 골드 | 구조화 문제 골드를 오프라인 자산으로 제한 |
| [`D-0004`](./decisions/D-0004-paragraph-selective-dialogue-v2.md) | superseded | 문단 대화 | 간결 판정과 선택적 상세 진단을 결합; D-0010으로 범위 명확화 |
| [`D-0005`](./decisions/D-0005-paragraph-gold-audit-baseline.md) | accepted | 문단 골드 | 단일 감사 v1 생산 기준선을 유지 |
| [`D-0006`](./decisions/D-0006-title-abstraction-reward-deferred.md) | accepted | 표제 평가 | 추상화 보상 판정을 보류 |
| [`D-0007`](./decisions/D-0007-problem-dialogue-v3-candidate.md) | superseded | 문제 풀이 | 학생 발화 보존 v3 후보를 운영 v2와 분리해 검증 |
| [`D-0008`](./decisions/D-0008-problem-dialogue-v3-operational-default.md) | superseded | 문제 풀이 | v3를 운영 기본값으로 고정하고 실제 학생 경험·세트 확장으로 검증 |
| [`D-0009`](./decisions/D-0009-paragraph-gate-contract-retry.md) | accepted | 문단 대화 | 근거 없는 축 상태 변경을 조용히 되돌리지 않고 학생 답변 보존 계약 재시도로 처리 |
| [`D-0010`](./decisions/D-0010-paragraph-axis-scope-v3.md) | accepted | 문단 대화 | 중심축을 유일한 통과 기준으로 제한; V3 구현의 의미 검증은 아직 실패 |
| [`D-0011`](./decisions/D-0011-paragraph-student-controlled-progression.md) | accepted | 문단 진행 | 모든 판정에서 학생의 진행 선택 허용; D-0013에서 구현 |
| [`D-0012`](./decisions/D-0012-paragraph-compression-measurement-deferred.md) | accepted | 문단 압축 | 청킹·압축 측정과 보상·처벌은 보류하고 새 판정 규칙 논의에 집중 |
| [`D-0013`](./decisions/D-0013-paragraph-optional-revision-v4.md) | superseded | 문단 V4 | 축별 공개·OK 선택적 보완·모든 판정에서 진행 허용을 구현; 의미 품질 검증은 별도 |
| [`D-0014`](./decisions/D-0014-current-claims-recording.md) | accepted | 문단 기록 | 현재 주장과 수정·철회 이력을 분리하고 현재 목록만 2차로 전달; 원문·과거 발화 보존 |
| [`D-0015`](./decisions/D-0015-explicit-error-quotations.md) | accepted | 문단 오류 기록 | 오류 구절을 현재 주장에서 별도 지정·검증·저장; 축 첫 근거를 오류 인용으로 대체하지 않음 |
| [`D-0016`](./decisions/D-0016-personal-reading-workbench.md) | accepted | 개인 테스트 UI | 개발자 3단·자유 탐색 맵, 학생 2단, SERIOUS 원문 위치 안내; 평가 범위와 진행 선택 유지 |
| [`D-0017`](./decisions/D-0017-axis-core-filter-experiment.md) | accepted | 축 필터 실험 | 1차 골드 유지·직접 2차 필터 비교 완료, 공손룡 핵심 손실·보류 악화로 운영 미승격 |
| [`D-0018`](./decisions/D-0018-axis-function-filter-experiment.md) | accepted | 축 기능 필터 실험 | 중심 대상→설명 기능→정제 후보 구현·API 비교 승인, 기능은 감사 기록으로만 보존 |
| [`D-0019`](./decisions/D-0019-axis-meaning-filter-only-experiment.md) | accepted | 축 의미 필터 실험 | 내부 required/optional 분해·필터 단독10호출, 학생 평가0; 공손룡 핵심 손실로 운영 미승격 |
| [`D-0020`](./decisions/D-0020-axis-relation-decomposition-experiment.md) | accepted | 축 관계 추출 실험 | 축 문장만으로 관계 추출10호출, 중요도·학생 평가0; 관계·위상 미분리와 조건 범위 문제로 미승격 |
| [`D-0021`](./decisions/D-0021-single-call-materiality-experiment.md) | accepted | 동일 호출 중요도 실험 | 골드·호출 수 유지한 후보40호출 비교; 경계 개선·엄격화 공존으로 운영 미적용 |
| [`D-0022`](./decisions/D-0022-axis-direct-judgment-experiment.md) | accepted | 최소 출력 직접 판정 실험 | 같은20응답×2조건×3회120호출; 속도·반복 일치 개선과 핵심 누락 과수용 공존, 운영 미적용 |
| [`D-0023`](./decisions/D-0023-direct-relational-boundary-design.md) | accepted | 직접 판정 관계 누락 경계 시험 | 120호출 완료·부분 개선이나 도파민 과수용 유지·공손룡 충분 축 보류 재현, 운영 미승격 |
| [`D-0024`](./decisions/D-0024-axis-context-isolation-diagnostic.md) | accepted | 축 범위 격리 진단 | 기존 두 프롬프트 고정·60호출 완료, 범위 영향 관측이나 완전 해결·운영 승격 아님 |
| [`D-0025`](./decisions/D-0025-counterfactual-context-and-conditional-benchmark.md) | accepted | 반사실 맥락·조건부 병렬 시험 | v1 고정180호출 완료, 도파민1문단 차이·충분보류0; 진입 기준 미달로 병렬 측정 건너뜀 |
| [`D-0026`](./decisions/D-0026-natural-response-disagreement-mining.md) | accepted | 자연 응답 오프라인 비교 | 전송 명시 승인·90호출 완료,14불일치·질문 후보4→11; 사람 검토20건 대기·운영 유지 |
| [`D-0027`](./decisions/D-0027-v4-light-output-experiment.md) | accepted | V4 최소 출력 실험 | 90호출 완료·속도/비용 개선, OK 양극화·질문 후보4→9로 품질 보존 실패; 미승격·운영 유지 |
| [`D-0028`](./decisions/D-0028-v4-output-optimization-human-policy.md) | superseded | V4 출력 최적화 | 불일치15건 각각 V4 표시 결과 승인; 단계적 절삭 탐색은 D-0030에서 보류 |
| [`D-0029`](./decisions/D-0029-v4-output-ablation-interpretation-correction.md) | accepted | V4 출력 절삭 해석 | 첫 실행을 주 지표로 고정하고 계약 재시도·연구 재실행 비용을 분리; S2 안정 통과 표현 철회·B1 실익 미입증·N03 인용 문제 분리 |
| [`D-0030`](./decisions/D-0030-v4-operational-output-ablation-paused.md) | accepted | 문단 V4 운영·출력 절삭 | 운영 V4 유지; 모든 절삭 결과 보존·B2 및 추가 절삭 보류; 실제 사용 병목이 확인될 때만 재개 |
| [`D-0031`](./decisions/D-0031-developer-ui-url-only.md) | accepted | 개인 테스트 UI 안내 | URL은 개발자용 `/dialogue/dev`만 제시; 학생용 UI는 개발자 화면 확정 전 수정·안내하지 않음 |
| [`D-0032`](./decisions/D-0032-developer-dialogue-thread-ui.md) | accepted | 개인 개발자 대화 UI | 오른쪽 현재 이해·골드·평가, 고정 입력창, 선택적 질문 전 피드백을 보존하는 누적 스레드 구현; 학생용 UI 유지 |
| [`D-0033`](./decisions/D-0033-jev-semantic-measurement-layer.md) | superseded | JEV 의미 측정 연구 | 단일 분류 대신 다중 의미 센서 연구 후보로 채택했으나 D-0036에서 제품 적용 연구 보류 |
| [`D-0034`](./decisions/D-0034-korean-default-for-prompts.md) | accepted | 프로젝트 프롬프트 언어 | 별도 지시가 없으면 새 프롬프트를 한글로 작성하고 기존 실행본은 재현성을 위해 보존 |
| [`D-0035`](./decisions/D-0035-jev-mr-gauge-ui-prototype.md) | superseded | JEV 개인 UI 프로토타입 | MR 게이지·학생 선택 UI 후보였으나 D-0036에서 구현·검증 보류 |
| [`D-0036`](./decisions/D-0036-jev-product-work-parked.md) | accepted | JEV 제품 적용 | 자동 PASS·MR 게이지·추가 rubric·collision 확장과 추가 호출을 보류하고 운영 V4 유지 |
| [`D-0037`](./decisions/D-0037-concrete-meaning-realization-candidate.md) | accepted | 구체적 의미 실현 판정 | `v4-concrete-meaning-v1`을 개선 후보로 보존; 4문단 개선 신호·누락/오류 보호, 일반화 대기·운영 미적용 |
| [`D-0038`](./decisions/D-0038-functional-meta-axis-generation-pilot.md) | accepted | 기능적 메타 축 생성 시험 | 법인4문단 기존/후보6호출·형식유효, 메타1방향누락·메타2위험약화와조건잔존; 생성물검토대기·학생평가/운영변경없음 |
| [`D-0039`](./decisions/D-0039-two-level-meta-axis-evaluation-pilot.md) | accepted | 기능적 메타 축 이중 판정 시험 | 차이만표현시기본PASS 기준승인; 반복2골드36호출·35유효, L2구별관측이나L1도PASS하여보상경계미분리·운영미적용 |
| [`D-0040`](./decisions/D-0040-low-intervention-dual-routing.md) | accepted | 비개입 우선 이중 판정 기준 | L1 PASS/OK는 L2와 무관하게 보완 표시 없이 통과, SERIOUS는 L2로 질문/선택적 보완 구분, ERROR는 질문 제시 필수·응답 없이 진행 가능; 기준 확정·운영 미적용 |
| [`D-0041`](./decisions/D-0041-regenerated-dual-sensitive-expansion.md) | accepted | 민감 문단 이중 판정 확대 | 기존 방식대로 구체 축·메타 축 공동 재생성6회와 판정180회 일괄 승인; 같은 새 축의 L1-only와 이중 정책 비교, 운영 변경 없음 |

| [`D-0042`](./decisions/D-0042-gongsun-ambiguous-error-accepted.md) | accepted | 공손룡 사례 검토 | 생략 표현의 ERROR 처리 사용자 허용; 일반 중의문 규칙·프롬프트 변경으로 확대하지 않음 |

| [`D-0043`](./decisions/D-0043-natural-eight-human-routing.md) | superseded | 실제 응답8건 최초 기준 | 최초 통과4·선택적보완3·질문1; D-0044에서7·8번정정 |
| [`D-0044`](./decisions/D-0044-natural-eight-acceptable-routes.md) | accepted | 실제 응답8건 허용 처리 | 8번선택적보완, 7번질문/선택적보완모두허용; 과거V4처리8/8허용범위·독립정확도아님 |
| [`D-0045`](./decisions/D-0045-conditional-meta-natural-eight-experiment.md) | accepted | 실제8응답 조건부 메타 판정 시험 | L1 각3회 후 SERIOUS 축만 L2; 기존 공동생성6문단 재사용·미보유2문단 생성. D-0040 정책·운영 미변경 |
| [`D-0046`](./decisions/D-0046-conditional-meta-results-accepted.md) | accepted | 조건부 메타8 결과 수용 | OK무보완통과·관대한 결과 수용. 사전 경로차이9회를 실패로 간주하지 않음; 원자료·집계 보존·운영미승격 |
| [`D-0047`](./decisions/D-0047-conditional-meta-developer-mode.md) | accepted | 조건부 메타 개발자 연결 | 6지문30문단 축준비·개발자 실험모드 연결 승인 및 구현. L1 SERIOUS만 L2, 원판정/정책 분리·학생 기본 V4 유지 |
| [`D-0048`](./decisions/D-0048-student-state-model-next-goal.md) | superseded | 학생 상태·정기 피드백 | 현재 문단·문제 기록 기반의 증거·불확실성 보존 다차원 상태 모델을 다음 개발 목표로 설정; 난이도 보정 전 단일 능력 점수·적응형 제시 미승인 |
| [`D-0049`](./decisions/D-0049-stem-polarity-normalization-deferred.md) | accepted | 문제 풀이 선택 의미 | 발문 극성을 한 번 정규화하고 선택 의미·학생 추론·파생 결론·내용 정확성을 분리하는 설계 승인; 다른 수정 사안과 함께 구현할 때까지 현행 v3 유지 |
| [`D-0050`](./decisions/D-0050-reasoning-reconstructability-gate-deferred.md) | accepted | 문제 풀이 추론 재구성 | 근거 제출과 추론 가능성을 구분하고 파편·모순·과소결정 발화의 선지 결론을 보류하는 게이트를 후속 구현 후보로 채택; D-0049와 함께 구현 대기 |
| [`D-0051`](./decisions/D-0051-bounded-problem-feedback-flow-deferred.md) | accepted | 문제 풀이 개입·종료 후보 | 근거 기본·답만 제출 선택, 교정 1회·성공 시 재선택 1회, 추론 불가능·교정 실패·최종 오답은 코칭 종료; 후보 기록만 승인·개발 실제 차감 없음·운영 미변경 |
| [`D-0052`](./decisions/D-0052-correction-vs-historical-selection-deferred.md) | accepted | 문제 풀이 교정 판정 시점 | 교정 답변은 기존 오류 수정으로 평가하고 과거 선택과의 불일치를 새 실행 오류로 만들지 않음; 설계 합의·구현 보류 |
| [`D-0053`](./decisions/D-0053-global-unknown-priority-deferred.md) | accepted | 문제 풀이 게이트 우선순위 | 전체 결론 확인 불가이면 국소 오류가 명확해도 확인불가 우선; 최초 오답은 코칭 종료·정답 분기 적용 범위 확인 필요·구현 보류 |
| [`D-0054`](./decisions/D-0054-insufficient-wrong-rationale-exit-deferred.md) | accepted | 문제 풀이 불충분 오답 근거 | 사실은 참이나 선지 판단 연결이 불충분한 최초 오답은 확인 불가·코칭 종료; 명시적 잘못된 연결과 구별·구현 보류 |
| [`D-0055`](./decisions/D-0055-multiple-error-correction-batch-deferred.md) | accepted | 문제 풀이 복수 오류 교정 | 최초 오답의 오류별 순차 질문 후 누적 최종 판정; 중간 실패로 종료하지 않음·모두 수정 시만 재선택·기존 총 1회 제한 부분 대체·구현 보류 |
| [`D-0056`](./decisions/D-0056-question-count-per-error-deferred.md) | accepted | 문제 풀이 교정 질문 수 | 한 응답의 오류 N개에 오류별 1회씩 N개 질문·별도 총수 상한 없음·누적 최종 판정 유지·구현 보류 |
| [`D-0057`](./decisions/D-0057-explicit-rationale-submission-deferred.md) | accepted | 문제 풀이 근거 제출 경계 | 명시적 근거 미제출/입력 후 제출과 입력 대기 구분; 최초 오답의 근거 확인 불가 답변은 코칭 종료·구현 보류 |
| [`D-0058`](./decisions/D-0058-terminal-coaching-answer-reveal-deferred.md) | accepted | 문제 풀이 코칭 종료 | 선택 회차와 무관하게 코칭 종료 시 정답 공개·재선택 없음; 설계 확정·구현 보류 |
| [`D-0059`](./decisions/D-0059-problem-feedback-clarifications-consolidated.md) | accepted | 문제 풀이 통합 설계 | 마지막 네 명료화 승인·D-0049~D-0058 통합·저장 가능한 수형도 작성; 학습 분기 설계 합의 완료·운영 구현 보류 |
| [`D-0060`](./decisions/D-0060-problem-feedback-v4-headless-implementation.md) | accepted | 문제 피드백 UI 제외 구현 | 사용자 구현 승인·D-0059를 별도 v4 코어/판정기/로컬 개발자 API/저장으로 구현; UI·실제 차감·운영 전환 미포함·실모델 의미 검증 대기 |
| [`D-0061`](./decisions/D-0061-problem-feedback-v4-synthetic-test.md) | accepted | 문제 피드백 가상 응답 시험 | 시험 방향 승인·4문항24응답/추가8반복/후속8경로 동결; 외부 전송 명시 승인 부족으로 API 실행 차단·호출0 |

| [`D-0062`](./decisions/D-0062-problem-feedback-v4-external-transfer-approved.md) | accepted | 가상 응답 시험 외부 전송 | 4문항 원자료·가상 응답·후속 대화의 OpenAI API 전송 명시 승인; 최대64요청·추정3달러, 운영 미변경 |

| [`D-0063`](./decisions/D-0063-problem-feedback-v4-hardening.md) | accepted | 문제 피드백 네 실패 보완 | 학생 결론 확인·최신 응답 인용·공개 코칭 검증·제한적 원문 복원과 오류별 재시도 구현 및 같은 4문항 재검증 승인; 교육 정책·UI·운영 전환 미변경 |

| [`D-0064`](./decisions/D-0064-developer-response-evaluation-drawer.md) | accepted | 개발자 응답 평가 서랍 | 현행 v3 평가 이력·학생 발화·모델 재구성·정오와 근거 검증을 읽기 전용 서랍에 분리; 전체 PPT UI/v4 연결 미포함 |

| [`D-0065`](./decisions/D-0065-developer-problem-v4-workbench-and-tunnel.md) | accepted | 개발자 v4 UI·터널 | PPT 구조 기반 3단·평가 서랍·v4 연결, 지정 공개 터널 opt-in 승인; 학생용 유지·기존 문단 세션 보존 |

| [`D-0066`](./decisions/D-0066-offline-axis-candidate-jev-pilot.md) | accepted | 오프라인 축 후보 JEV 시험 | 사용자 승인8문단·2/3/4축3회·고유 경계 후보·JEV5회 평균 선택; 제품 적용 보류 유지 |

| [`D-0067`](./decisions/D-0067-mrna-passage-axis-l1-l2-pilot.md) | accepted | mRNA 지문1/2/3/4축+별도L2 시험 | 전체문맥·문단별3회·JEV5회선택·L2별도생성, 단일지문오프라인승인·운영미변경 |

| [`D-0068`](./decisions/D-0068-near-score-fewer-axes-next-test.md) | accepted | 다음시험근소점수적은축우선 | 1/2위평균점수차≤0.10/4점이면적은축선택·과거결과유지 |

| [`D-0069`](./decisions/D-0069-clarify-user-instructions-before-work.md) | accepted | 프로젝트 작업 전 지시 확인 | 이해 불충분한 부분 목록 제시 → 하나씩 질문 → 사용자 답변으로 해소 여부 확인 후 작업 |

| [`D-0070`](./decisions/D-0070-v3-based-problem-prompt-draft-review.md) | accepted | v3 기반 문제 프롬프트 초안 | v3 판정·질문 지침 기반으로 합의한 v4 변경만 반영한 후보 작성·중요 포인트 검토. 실제 적용·재평가 미승인 |

| [`D-0071`](./decisions/D-0071-mrna-p4-l2-duplicate-merge-pilot.md) | accepted | mRNA4문단 L2 중복 병합 시험 | 원문·L1/L2 외부전송3호출 승인, 중복 확인 후 기존2축후보 선택·오프라인 한정 |

| [`D-0073`](./decisions/D-0073-current-gold-generation-name.md) | accepted | 현재 골드 생성 명칭 | 중심 이야기 기반 L1·L2 공동 생성; 자산버전·판정기·후속실험과 구분 |

| [`D-0072`](./decisions/D-0072-v3-based-problem-candidate-accepted-test-requested.md) | accepted | 문제 v3 기반 후보 승인·시험 | 후보 검토 완료·공손룡 포함 소규모 시험 요청. 3문항 준비 완료, 자동 승인 검토의 구체적 외부 전송 승인 요구로 API0 |

| [`D-0074`](./decisions/D-0074-problem-candidate-smoke-transfer-approved.md) | accepted | 문제 후보 외부 전송 시험 | 3문항·고정 응답의 API 전송 승인. 18요청 시험 완료, 공손룡 의미 판정 문제 잔존·후보 추가 수정/UI 교체 없음 |

| [`D-0075`](./decisions/D-0075-five-passage-source-axis-jev-comparison.md) | accepted | UI5지문 원문 골드 후보 비교 시험 | mRNA만 제외·OpenAI/Playground 전송 승인·근소 규칙/L2 병합 적용·오프라인 한정 |

| [`D-0076`](./decisions/D-0076-l2-suspected-duplicate-auto-merge.md) | accepted | 다음시험 L2 의심 자동 병합 | 의심 그룹을 재확인 없이 병합·FA 회피 우선·기존 시험 보존 |

| [`D-0077`](./decisions/D-0077-post-merge-axis-auditor.md) | accepted | 자동 병합 뒤 전체 축 감사 | 병합 후 과분해·불필요한 축·문구 결함 감사, 허용된 L2 추상화 유지·후속 D-0080 시험 완료 |

| [`D-0078`](./decisions/D-0078-gongsun-marker-ab-transfer-approved.md) | accepted | 공손룡 기호 보완 A/B 외부 전송 | 15요청 완료·분기7/7·후속1통과이나 내부 의미 오류 잔존·운영 미승격 |

## 상태 의미

| [`D-0085`](./decisions/D-0085-relation-only-rationale-sufficient.md) | accepted | 문제 근거 충분성 | 선지 핵심 전제를 정확히 부정한 관계 진술은 앞선 모순 없으면 근거 충분, 대응 채워넣기 금지 |

| [`D-0084`](./decisions/D-0084-local-marker-gloss-direction.md) | accepted | 기호 지칭 국소 해석본 | 기호·도표 지칭에 한해 문항별 해석본(기호 해석만)+인용 형식 규칙 방향, D-0002·D-0003 부분 대체, 운영 미연결 |

| [`D-0083`](./decisions/D-0083-inline-marker-interpretation-modes-pilot.md) | accepted | 기호 표시와 해석 표 두 방식 시험 | 한 호출/학생 응답 없는 별도 호출·대조 포함 각3반복·운영 미변경 |

| [`D-0082`](./decisions/D-0082-inline-source-marker-pilot.md) | accepted | 원문 내 기호 범위 표시 시험 | 동일 v3/응답·각3반복·외부 전송 승인, 의미 해석 규칙·제품 변경 제외 |

| [`D-0081`](./decisions/D-0081-original-v3-gongsun-transfer-approved.md) | accepted | 원래 v3 공손룡 역전 응답 외부 전송 | 같은 수정 기호 입력·3반복/최대6요청·추정1달러 승인, 운영 전환 제외 |

- `proposed`: 검토 중이며 정본 설계가 아님
- `accepted`: 현재 효력이 있음
- `rejected`: 검토했으나 채택하지 않음
- `superseded`: 더 최신 결정이 대체함
- `deprecated`: 역사적 호환 때문에 남아 있으나 새 작업에 적용하지 않음

| [`D-0079`](./decisions/D-0079-auto-merge-auditor-execution.md) | accepted | 자동 병합·감사 수정 실행 | 기존25문단에 직접 수정 감사 승인·준비 검증, 후속 D-0080 전송 승인/실행 완료 |

| [`D-0080`](./decisions/D-0080-auto-merge-audit-external-transfer-approved.md) | accepted | 병합·감사 외부 전송 | 25문단 원문/축→OpenAI 최대37회 명시 승인·37회 완료/71→60→46축·품질 검토 잔존 |

| [`D-0086`](./decisions/D-0086-auditor-min-two-axes-and-merge-contract.md) | accepted | 감사기 v2 최소 2축·병합 기록 | 도입·정리 외 일반 문단은 감사 후 최소2축(감사기만·예외 없음), FA 문구 수정·관계 중심 기준·병합 기록 계약 수용, 구현 준비·API0 |

| [`D-0087`](./decisions/D-0087-axis-audit-v2-transfer-approved.md) | accepted | 감사기 v2 외부 전송 | 25문단 원문/60축→OpenAI gpt-5.6-terra 최대25회·재시도0 명시 승인 |

| [`D-0088`](./decisions/D-0088-substantive-axis-minimum-two.md) | accepted | 감사기 v3 실질 설명 최소 2축 | D-0086 규칙2 수정: 원문 한 문장 소개·연결 축은 흡수·삭제 가능(코드 검사), 실질 설명 2개 이상이면 최소2축, 준비·API0 |

| [`D-0089`](./decisions/D-0089-axis-audit-v3-transfer-approved.md) | accepted | 감사기 v3 외부 전송 | 25문단 원문/60축→OpenAI gpt-5.6-terra 최대25회·재시도0 명시 승인 |
| [`D-0090`](./decisions/D-0090-problem-evaluator-v5-naming.md) | accepted | 문제 판정기 명칭 | 'v3 기반 v4 후보'를 v5로 부름(대화·문서만). v4는 운영 후보로 쓰지 않음 |
| [`D-0091`](./decisions/D-0091-v3-marker-phase-closed-port-to-v5.md) | accepted | 기호 실험 단계 | v3 기호 실험 마무리. 주장 분리·인용 규칙·승인 해석본을 v5로 옮김, 미해결 과제는 v5에서 |
| [`D-0092`](./decisions/D-0092-claude-codex-work-division.md) | superseded | 클로드·코덱스 업무 분장 | 클로드=주 사고 파트너, 코덱스=명시 시 보조 논의·확정 설계 실행. 인계 문서·중단 보고·diff 검토; D-0128로 대체 |
| [`D-0093`](./decisions/D-0093-v5-composition-auto-gloss-pipeline.md) | accepted | v5 구성·자동 해석본 | v5 규칙 + 자동 중간안 해석본(독립 재도출 대조, 최대 3회차, 실패 시 해석본 없이) + v3 판정 방법. 사람 승인 해석본 미사용. 해석본 사용(2번)은 [D-0114](./decisions/D-0114-v5-current-composition-methods-without-gloss.md)로 보류 |

| [`D-0094`](./decisions/D-0094-source-jev-gold-flow-stopped.md) | accepted | 원문 분할·JEV 골드 흐름 중단 | 골드 생성 방향에서 제외·결과 보존. 최소2축(실질)·문단 기능·관계 기준은 새 방향으로 계승 |
| [`D-0095`](./decisions/D-0095-central-story-two-stage-generation.md) | accepted | 중심 이야기 두 단계 생성 실험 | 보강(원문 대조·덧붙이기만·문장 배정)→축 생성(최소2축 우선), 25문단·최대50회·별도 실험, Codex 인계 |

| [`D-0096`](./decisions/D-0096-central-story-two-stage-transfer-approved.md) | accepted | 두 단계 생성 외부 전송 | 25문단 원문·중심 이야기→OpenAI gpt-5.6-terra 최대50회·재시도0 명시 승인 |

| [`D-0097`](./decisions/D-0097-central-story-two-stage-v2.md) | accepted | 두 단계 생성 v2 | CONNECTIVE에 개관·요약 문장 포함, CONNECTIVE 내용·부수 정의 보충 금지(근거 인용 코드 검사), 1단계 centralStory 필드 제거, 25문단 재실행 |

| [`D-0098`](./decisions/D-0098-central-story-two-stage-v2-transfer-approved.md) | accepted | 두 단계 생성 v2 외부 전송 | 25문단 원문·중심 이야기→OpenAI gpt-5.6-terra 최대50회·재시도0, 검토 통과 후 실행 |

| [`D-0099`](./decisions/D-0099-central-story-two-stage-v3-no-role-exemption.md) | accepted | 두 단계 생성 v3 | 최소 축 수에서 도입·정리 문단 면제 제거(설명 단위≥2면 2), v2 1단계 재사용·4문단 2단계만 재실행 |

| [`D-0100`](./decisions/D-0100-central-story-two-stage-v3-transfer-approved.md) | accepted | 두 단계 생성 v3 외부 전송 | 4문단 2단계 입력(원문 미포함)→OpenAI gpt-5.6-terra 최대4회·재시도0 |

| [`D-0101`](./decisions/D-0101-holistic-verdict-shadow-experiment.md) | accepted | 문단 전체 판정 그림자 실험 | 운영 V4 유지, 실데이터 72시점·탐침 13개에 문단 전체 판정 H0/H1 오프라인 비교, 성공 규칙 사전 확정 |

| [`D-0102`](./decisions/D-0102-holistic-verdict-shadow-transfer-approved.md) | accepted | 그림자 실험 1차 외부 전송 | 원문·학생 발화72·탐침13·gold-v2 축→OpenAI gpt-5.6-terra 최대353회·재시도0 |

| [`D-0103`](./decisions/D-0103-holistic-verdict-axis-recording-direction.md) | accepted | 문단 판정 방향 | 질문 여부는 H0 전체 판정, 미확인 기록·질문 생성은 축 근거. 철회 규칙의 누락 통과 결함 확인. 운영 미변경 |

| [`D-0104`](./decisions/D-0104-problem-evaluator-model-routing-by-choice.md) | accepted | 문제 판정기 모델 라우팅 | 정답 선택 gpt-6-luna, 오답 선택 gpt-6.1-sol(둘 다 medium). 운영 코드 미변경, REPAIR 미검증 |

| [`D-0105`](./decisions/D-0105-correction-question-covers-choice-deciding-relation.md) | accepted | 교정 질문 규칙 방향 | 오류가 여러 관계를 담으면 선지 정오를 가르는 관계까지 한 질문으로 묻는 것을 권장(D-0106 뒤 필수→권장, 질문 수 늘리지 않음). 지시문 미변경 |

| [`D-0106`](./decisions/D-0106-post-repair-choice-reselect-or-coaching.md) | accepted | 교정 성공 뒤 흐름 | 오답: [다시 선택]/[코칭 보기], 정답·틀린 근거: [설명 보기]/[마치기]. 교정 실패는 설명 후 종료. 구현 미착수 |

| [`D-0107`](./decisions/D-0107-session-model-routing-repair-reselect-coaching.md) | accepted | 세션 안 모델 배정 | 모든 선택 판정은 그 선택의 정오(정답 luna·오답 sol), REPAIR는 luna 고정, 공개 코칭은 세션 정오 모델(오답 세션 sol은 별도 코칭 호출). 구현 미착수 |

| [`D-0108`](./decisions/D-0108-repair-judges-local-error-only.md) | accepted | 교정 판정 범위 | 질문이 겨냥한 국소 오류만 판정, 전역 이해는 학생이 재선택 여부로 판단. 짧은·일부 칸 답과 '아니요'는 고쳤음, 새 오류는 기록만. 지시문·서버 미변경 |

| [`D-0109`](./decisions/D-0109-trap-map-v0-external-rate-experiment.md) | accepted | 사고 추적기 함정 지도 실험 | 6문항 LLM 함정 지도(sol·luna 각3회, 상한3.5달러)를 메가스터디 선지별 선택 비율과 대조. 분석층 전용·모델은 비율 비공개. Codex 인계 |
| [`D-0110`](./decisions/D-0110-public-coaching-format-haeyo-and-markdown.md) | accepted | 공개 설명 형식 | 정답 세션 설명은 luna가 해요체 지시문으로 따로 생성(36칸 형식·내용 문제 0). 코칭 마크다운은 유지하고 화면이 렌더링. 운영 미반영 |

| [`D-0111`](./decisions/D-0111-thought-diagnosis-v0-experiment.md) | accepted | 사고 진단 v0 실험 | 가상 풀이 30개의 결과 유형·단계별 성공/실패·함정 유형 분류를 Claude·Codex 독립 라벨(불일치는 사용자 판정)과 대조. sol·luna 각3회, 상한4.5달러. Codex 인계 |
| [`D-0112`](./decisions/D-0112-v5-developer-path-connection-end-states.md) | accepted | v5 개발자 경로 종료 상태 | 정답·교정 실패는 정답·근거 미확인+luna 설명만, 오답 모든 종료 지점에 sol 해요체 코칭(공식 해설 제거, 정답 번호 유지) |
| [`D-0113`](./decisions/D-0113-work-tree-entry-map.md) | accepted | 메모리 진입점 | 제품 기능 단위 작업 수형도 `memory/WORK_TREE.md`를 작업 시작 때 먼저 읽고, 갈래 상태가 바뀐 작업 끝에 갱신. 검증기가 필수 파일·링크 검사 |
| [`D-0114`](./decisions/D-0114-v5-current-composition-methods-without-gloss.md) | accepted | v5 실제 구성 | 현재 v5는 해석본 없는 methods(규칙+주장 분리+인용 규칙). D-0093의 해석본 사용은 luna·sol 기호 오독 확인 전까지 보류 |

| [`D-0115`](./decisions/D-0115-thought-diagnosis-periodic-sol.md) | accepted | 사고 진단 운영 | 사고 진단은 주기 실행, 모델 sol 고정. 진단 결과는 실시간 판정기 입력 아님 |
| [`D-0116`](./decisions/D-0116-student-facing-tone-banmal.md) | accepted | 학생용 말투 | 고정 문구·교정 질문·종료 설명 모두 반말로 통일(D-0110 해요체 대체), 선지 조사 "①번을"(D-0112 3항 대체). 미반영 |
| [`D-0117`](./decisions/D-0117-end-coaching-sectioned-sequence.md) | accepted | 마지막 설명 구조 | 선지별 칸 → 정답 이유 → 이해 확인, 코드 연결 문장+[다음], 시작 확인 뒤 백그라운드 생성, 자기 보고 이해는 증거 아님. 미반영 |
| [`D-0118`](./decisions/D-0118-direct-correction-questions-and-highlight.md) | accepted | 교정 질문 직접성 | 학생 주장 직접 겨냥, 구체 사실로, 두 갈래 또는 짧은 직접 질문. 근거 구절 지문 표시. 미반영 |
| [`D-0119`](./decisions/D-0119-answer-path-elements-and-depth.md) | accepted | 문항 지도 정답 경로 | 요구 요소 E1~E10·선지별 연산 사슬(깊이) 추가, sol 1회 생성·동결. 채점: 정답=사슬 전체 성공, 오답=끊긴 고리 기록, 확인 질문 없음. 정답·오답 지표 분리. 실행 보류 |
| [`D-0120`](./decisions/D-0120-omitted-conclusion-reconstruction.md) | accepted | 결론 생략 재구성 | 사실이 선지 핵심 전제를 직접 다루고 판정이 한 방향이면 결론 생략도 재구성(D-0054 보완). 미반영 |
| [`D-0121`](./decisions/D-0121-answer-path-layers-and-failed-operation.md) | accepted | 정답 경로 깊이·오답 지표 | D-0119 일부 대체: 깊이=의존 층수(READ/LINK/APPLY), 오답=실패 노드 종류(위치 % 폐지), 정답 꼬리표(찍음·근거 오류), 오답 분모, 독립 재채점 일관성 |
| [`D-0122`](./decisions/D-0122-answer-path-depth-node-count.md) | accepted | 정답 경로 깊이 | D-0121 깊이 정의 대체: 깊이=선지 노드 수(READ+LINK+APPLY). 층은 지도 구조로만, 지표 아님 |
| [`D-0123`](./decisions/D-0123-answer-path-explicit-misstatement-priority.md) | accepted | 오답 실패 종류 귀속 | 지문과 어긋나는 사실 진술이 있으면 그 사실의 READ 노드 실패로 기록, 없을 때만 LINK·APPLY |
| [`D-0124`](./decisions/D-0124-answer-path-element-override-on-evidence.md) | accepted | 오답 실패 요소 | 기본은 실패 노드 요소, 풀이에 다른 요소 오류가 말로 드러날 때만 덮어쓰고 원래 요소·인용 보존 |
| [`D-0125`](./decisions/D-0125-first-target-top-tier-middle-school.md) | accepted | 제품 타겟 | 첫 집중 타겟은 상위권 중등. 지문 레벨을 고1 학평까지 넓힐 필요 합의(작업 시점 미정) |
| [`D-0126`](./decisions/D-0126-answer-path-element-metric-failure-distribution.md) | accepted | 요소 누적 지표 | 리포트 요소 지표는 오답의 요소별 실패 분포만, 요소별 성공·실패 비율은 쓰지 않음(정답 수의 재표현) |
| [`D-0127`](./decisions/D-0127-section-lead-sentence-fixed-by-code.md) | accepted | 마지막 설명 첫 판정 문장 | 선지 칸 첫 문장(정답 인정·오답 판정)은 코드가 틀로 쓰고 모델은 다음 문장부터 씀. 학생 입장은 근거가 같은 방향일 때만 말함 |
| [`D-0128`](./decisions/D-0128-claude-subagent-work-division.md) | accepted | 클로드 단독 업무 분장 | 챗GPT 종료로 D-0092 대체. 확정 설계(인계 문서) 실행은 executor 하위 에이전트(sonnet)에 자동 위임, 중단 보고·diff 검토·커밋 확인 유지 |
| [`D-0129`](./decisions/D-0129-keep-luna-sol-over-gemini-after-price-check.md) | accepted | 판정기 모델 유지 | Gemini 4 출시 뒤 가격 재확인: 3.8 Flash(2027 두 배)·4 Argon(12월 두 배) 모두 sol 대비 가격 이점 없어 D-0104 luna·sol 유지, Gemini 재시험 안 함 |
| [`D-0130`](./decisions/D-0130-choice-target-error-first.md) | accepted | 선지 대상 혼동 | 선지와 다른 대상을 판단한 주장은 OFF_TARGET → 대상 오류 하나로 묶어 먼저 묻고, 엉뚱한 대상의 내용 오류·선택 불일치 질문은 내지 않음 |
| [`D-0131`](./decisions/D-0131-selection-mismatch-one-slot-truth-repair.md) | accepted | 선택 불일치 교정 | 질문은 적절/부적절 한 칸, 원문상 참·거짓과 같게 답하면 교정 성공, 다시 고르기 안내는 코드, 정답 선택 뒤 번호 인용 허용 |
| [`D-0132`](./decisions/D-0132-paragraph-judge-keep-v4.md) | accepted | 문단 판정기 V4 유지 | D-0103의 "판정은 H0"를 대체. C1(중심 이야기 판정) 진행 안 함. 경계 보여 주기 계산: (나) FA 7→2·질문 필요 8/11 강등, (가) 질문 불변. 사람 재판정 32/33 일관 |
| [`D-0133`](./decisions/D-0133-paragraph-boundary-rule-na-double-prime.md) | accepted | 문단 경계 처리 규칙 (나″) | ERROR·전체 SERIOUS → 질문, 일부 SERIOUS → 문단 끝 중심 이야기 보여 주기, OK만·PASS → 통과. 33시점: 질문 17→9·FA 7→2·질문 필요 7/11 질문. 새 응답 검증·UI는 별도 |
| [`D-0134`](./decisions/D-0134-boundary-show-dev-mode-central-object.md) | accepted | (나″) 사용감 시험 | 개발자 모드만, 질문 최대 1회, 2차 뒤 미해결은 보여 주기 종료. 보여 주기는 centralObject+놓친 축 구간 밑줄(손 연결 3지문), 반말, 고쳐 쓰기는 기록만. 만족 시 별도·지문 단위 API 생성 |
| [`D-0135`](./decisions/D-0135-boundary-show-error-question-per-axis.md) | accepted | 보여 주기 모드 오류 축마다 질문 | D-0134 질문 1회 상한 대체: 상한=1차 ERROR 축 수, 축마다 한 번(재질문 없음), 실패는 고정 문구로 알리고 다음 오류 축, 끝나면 남은 ERROR·SERIOUS 모두 표시. 오류 없으면 기존 (나″) |
| [`D-0136`](./decisions/D-0136-boundary-show-banmal-question-feedback.md) | accepted | 보여 주기 모드 질문·피드백 반말 | 개발자 모드 전용 피드백 프롬프트 변형으로 질문·피드백 반말, 코드 고정 문구도 모드별 반말. 운영 V4는 그대로, 시험 후 같은 버전 운영 반영은 별도 승인 |
| [`D-0137`](./decisions/D-0137-boundary-show-effective-response-restatement.md) | accepted | 보여 주기 모드 재구성 응답 | 피드백의 학생 응답 재진술과 "내 요약"은 그 시점 게이트 `effectiveResponse`(추가 호출 없음). 그림 문구는 예시. 3인칭 보고체·빠진 내용 언급은 시험에서 관찰 |
| [`D-0138`](./decisions/D-0138-paragraph-fundamental-review-question-quality-first.md) | accepted | 문단 요약 근본 검토 | 축 구조 전제를 검토 대상으로 둠. 보여 주기 모드(D-0134~0137) 구현 중지·기록 보존. 첫 확인은 H0 대 V4 질문 10쌍 블라인드 비교(API 0) |
| [`D-0139`](./decisions/D-0139-paragraph-simple-format-question-rules.md) | accepted | 문단 질문 생성 방향 | D-0103 "질문 생성은 축 근거" 대체. 단순 형식(전체 판정+질문 하나), 가장 큰 구멍=전체 관계의 빈 곳, 질문 규칙 4(전체 관계·답 미노출·반복 금지·하나만). 새 응답 검증 뒤 채택 |
| [`D-0140`](./decisions/D-0140-paragraph-simple-holistic-dev-mode.md) | accepted | 단순 형식 개발자 모드 | 엄밀 실험 대신 사용자 직접 사용감 기록. `/dialogue/dev/simple`, 기존 6지문, 골드 미사용, 칭찬/재시도 1회/구멍 1/교정 1/오류2+ 즉시 공개, 마무리만 미색, D-0116 말투, 서랍 단계·문단 메모, 학생 상태·문제 판정 미연결 |
| [`D-0141`](./decisions/D-0141-paragraph-analysis-map-direction.md) | accepted | 문단 분석 지도 방향 | Q-0037 브레인스토밍 합의: 대화용 골드와 분리한 상향 위계 지도(명제→관계→층별 합성), 하향 적용·누적, 1회 생성 후 동결, 분야별 지문 단위 샘플링으로 닫힌 라벨 목록, 생성형 모델 판정(JEV 미사용). 구현 미정 |
| [`D-0142`](./decisions/D-0142-paragraph-simple-v2-restated-summary-attempts.md) | accepted | 단순 형식 개발자 모드 v2 | 재구성 응답(학생 누적 발화만, 원문 덧붙임·오류 수정 없음)을 대화창 밖 칸에 판정마다 갱신, 문단 반복 시도·시도별 메모, CLOSE_ERRORS 말풍선 분리·상태 표시, sourceQuote 문장 전체 인용(프롬프트 v2) |
| [`D-0143`](./decisions/D-0143-analysis-map-gongsun-pilot.md) | accepted | 분석 지도 공손룡 실험 | 1지문 실험(스크립트만). 1단계 sol 지도 3회→사용자 동결, 2단계 판정은 별도 승인. 노드별 독립 판정(위계 정보 없음)·코드 결합(포섭/불일치/나열형)·가지치기 없음·순서형 라벨+학생 발화 인용·3회·luna·sol. 2차 입력은 첫 응답+질문+답. 기존 기록만. 1단계 원문 전송·3요청·$2 승인 |
| [`D-0144`](./decisions/D-0144-paragraph-simple-v3-closing-bubbles-highlights.md) | accepted | 단순 형식 개발자 모드 v3 | 문단 핵심 = 모델 도입 문장(coreIntro)+옅은 상자, 오류별 말풍선(학생 인용+feedback), 표시는 가장 직접 담은 한 문장, 칭찬 외 마무리는 항상 표시(응답 없음은 coreSourceQuote), CLOSE_GAP은 빠진 핵심만 판단으로 짚고 targetGap 입력으로 같은 구멍 유지 |
| [`D-0145`](./decisions/D-0145-paragraph-simple-multi-gap-questions.md) | accepted | 단순 형식 구멍 번호 질문 | D-0139 질문 하나·D-0144 빠진 내용 틀 대체. 찾은 구멍 모두 한 말풍선 번호 질문(최대 2, 방향만), 핵심 아닌 응답은 아니라고 명시, 답은 항목별 판정, 마무리는 핵심 공개+평가(모두 채움=칭찬, 일부=인정+불분명, 오류=기존 바로잡기). 사용자 예시는 방향 예시 |
| [`D-0146`](./decisions/D-0146-analysis-map-dopamine-generalization.md) | accepted | 분석 지도 일반화 확인: 도파민 | 공손룡 기준선(지도·입장·판정 v3, 무수정)을 도파민 4문단에 적용. 사전 기준 ① 지도 3회 큰 묶음 2/3 일치 ② 입장 수정 ≤10% ③ 대조군 모순 0·DIRECT ≥85%, 심은 오류 ≥80% 검출, 오탐 ≤25%. 결과 모두 통과(지도 r1=r3, 입장 전부 필자 서술, DIRECT 97.5%, 11/11). 전송 승인 3단계 |
| [`D-0147`](./decisions/D-0147-relation-vocabulary-sampling.md) | accepted | 관계 유형 목록은 표본 확대 뒤 | 2지문 초안은 메모로 강등. 나머지 5지문 지도 3회씩(원문만, sol, $3) → 지문·분야별 정리 후 묶어 1차 목록 → 새 지문으로 기타 비율·일치율 검증 |
| [`D-0148`](./decisions/D-0148-paragraph-simple-v44-intended-operational.md) | accepted | 단순 형식 v4.4 운영 예정 | v4.4를 운영 예정 형식으로 지정, V4 블라인드 비교 생략(D-0139 채택 조건 대체), 학생 화면 전환은 추가 검토 후. 다음: 다른 문단 시뮬레이션 일치도 |
| [`D-0149`](./decisions/D-0149-paragraph-simple-v45-central-operational.md) | accepted | 단순 형식 v4.5 중심 운영 | v4.5(서버 결정적 복사 감지 + 핵심 부분 범위 규칙)를 중심 운영 버전으로(D-0148 버전 지정 대체). 핵심 경계는 명시화가 어려워 일치도 조정은 멈추고 명백한 실패만 부분 수정 |
| [`D-0150`](./decisions/D-0150-error-hypothesis-first-for-wrong-choice.md) | accepted | 오답 오류 가설 먼저 | 오답 첫 선택에서 명시 오류가 없으면 가장 그럴듯한 생각 하나를 가설로 세우고, 말하지 않은 한 단계가 원문과 어긋나면 추정 오류(INFERRED)로 질문. 후보 여럿·느낌만·무관 근거는 확인 불가. D-0120 정리를 오답에 한해 보완 |
| [`D-0151`](./decisions/D-0151-analysis-gold-standard-procedure.md) | accepted | 분석 골드 절차 표준화 | 동결 선택·입장 확정을 Claude 점검표 검토로(고르기만, 입장은 이유 단 덮어쓰기), 넘김 조건. 자동화 전 새 3지문 맞춰 보기(동결 "써도 됨" 전부, 입장 95%·귀속 불일치 0). 복합 지문 (가)(나) 분리·통합 안 함, 다리 층은 선지 연결 때 |
| [`D-0152`](./decisions/D-0152-end-explanation-guess-and-step-style.md) | accepted | 마지막 설명 짐작·단계 문체 | 추정 오류는 짐작이라고 밝히고 생각을 따옴표로 직접 풀기(D-0150 가정 표현 대체), 한 단계씩·원문 밖 개념 부정 금지, 정답 칸은 판정과 문제 목표로 끝내기, 선지 칸 끝 문구는 칸이 다룬 내용(잘못된 생각/빈 곳/선지 내용)으로 |
| [`D-0153`](./decisions/D-0153-section-lead-content-verdict-and-goal.md) | accepted | 오답 칸 첫 문장 내용 판정+목표 대조 | "너는 ①이 적절하지 않은 내용이라고 봤지만, ①의 내용은 적절해. 적절하지 않은 것을 고르는 문제니까 ①은 정답이 아니야." 학생 판단은 같은 방향일 때만, 다시 고른 칸은 괄호, 판정어는 발문 술어. D-0127 문구 변경, 짐작 도입 끊기·판정 무관 대비 금지 |
| [`D-0154`](./decisions/D-0154-gate-note-after-failed-repair-and-reselection.md) | accepted | 교정 실패·재선택 오답 안내 문장 | REPAIR_FAILED(오답/정답 선택별)와 RESELECTION_WRONG에도 정답 공개 앞 안내 문장을 코드로 둔다. D-0117 5항(판단 불가에만) 확장 |
| [`D-0155`](./decisions/D-0155-analysis-gold-checklist-v2-and-prompt-v2.md) | accepted | 분석 골드 점검표 v2·지시문 v2 | 첫 묶음 결과(동결 통과·입장 실패)로 동결 점검표는 원문 흐름·쪼개기 먼저(다수안은 동점만), 입장 점검표에 목적·부각 내용·관형절 전제·빠짐 점검. 지도·입장 지시문 v2(v1 보존), 새 지문 2개로 다시 맞춰 보기 |
| [`D-0156`](./decisions/D-0156-self-contradiction-unknown-via-claim-conflicts.md) | accepted | 학생 진술 모순은 판정 불가 | 한 제출 안의 진술끼리 모순되면 보태 읽거나 오류로 잡지 않고 UNKNOWN. 출력 칸 `claimConflicts`와 서버 검증(UI 메모장 23번) |
| [`D-0157`](./decisions/D-0157-rationale-sufficient-needs-single-student-quote.md) | accepted | 교정 뒤 근거 확인 기준 | `rationaleSufficient`는 핵심 관계를 혼자 담은 학생 발화 인용 하나(`sufficiencyEvidence`)로만. 평가자가 이은 관계·오류 인용 불가(UI 메모장 24번) |
| [`D-0158`](./decisions/D-0158-analysis-gold-claude-review-without-further-calibration.md) | accepted | 분석 골드 맞춰 보기 종료 | 둘째 묶음 동결 통과·입장 1건 불일치(관형절 전제 경계). 학생 대화 자료가 아니므로 더 맞추지 않고 동결·입장 모두 Claude 검토로 운용. 입장 점검표에 "예를 들어" 예시·표지 없는 문장 규칙 추가 |
| [`D-0159`](./decisions/D-0159-correct-unverified-judgment-method-note.md) | accepted | 정답·근거 미확인의 판단 방식 | 판정에 `insufficiencyKind`(판단 방식/연결 빠짐)를 두고, 판단 방식이면 마지막 설명이 그 방식을 인정하지 않고 까닭을 말한다(UI 메모장 25번) |
| [`D-0160`](./decisions/D-0160-student-fingerprint-aggregation.md) | accepted | 학생 이해 지문 집계 방식 | 층·갈래·유형 칸에 포착률·정밀도·오류율을 따로(오류율 우선), 세션 묶음, 첫 라운드 기본, 문단 넘는 관계 제외, 관계는 자체 오류만(끝 노드 ✕는 물려받은 오류로 따로), N<10 표본 적음 |
| [`D-0161`](./decisions/D-0161-supported-needs-key-relation-coverage.md) | superseded | 정답 선택 근거 충분 기준 | 핵심 관계를 조각으로 나눠 조각마다 학생 인용(`keyRelationCoverage`). 정답 SUPPORTED는 모든 조각·2개 이상·겹치지 않는 인용일 때만(UI 메모장 29번) |
| [`D-0162`](./decisions/D-0162-choice-link-layer-direction.md) | accepted | 선지 연결 층 방향 | 선지마다 정오·지도 단위·비틂. 오프라인 진단용 먼저, 피드백 런타임 미사용(D-0002 유지). 비틂 목록은 UI 6지문 문항으로 만들고 맞춰 보기 6지도로 검증. UI 4지문 분석 골드 완료 |
| [`D-0163`](./decisions/D-0163-two-format-task-reports.md) | accepted | 과제 결과 보고 두 형식 | 실험·생성 결과 해석, 설계 판단 필요, 큰 작업 단위 종료 때만 Desktop용(정확·빠짐없음)과 인간용(개요: 목적·결과·다음 스텝 + 사례 본문, 해결/미해결/판단 필요 표시) 두 파일로 남기고 채팅엔 인간용 출력. 작은 작업은 채팅에 짧게. AGENTS.md "결과 보고 형식" 절 |
| [`D-0164`](./decisions/D-0164-selection-mismatch-quote-allowed-as-sufficiency.md) | accepted | 선택 충돌 인용은 충분성 인용 가능 | D-0157 오류 인용 금지에서 선택 충돌 항목(`SELECTION_EXECUTION`) 인용을 뺀다. 내용 오류 인용 금지는 그대로. 48세션 회귀 B3 막힘·G-B3 잘못된 교정 실패 해소 |
| [`D-0165`](./decisions/D-0165-keep-luna-sol-over-deepseek-1017.md) | accepted | DeepSeek 1017 재시험 뒤 luna·sol 유지 | 공손룡 33칸 현재 v5 재실행: 통과 low 28·high 26·Gemini 30·sol 30·luna 29, low만 S7 오류 놓침, 지연 2배. 정답 자리 luna 우위, 오답 자리 추가 시험 안 함(재검토: sol 비용 부담·DeepSeek 지연 개선) |
| [`D-0166`](./decisions/D-0166-absence-rationale-by-refutation.md) | accepted | "원문에 없음" 근거 판정 | 선지가 원문·보기 사실로 반박되지 않고 뒷받침만 없을 때 그 덧붙인 부분을 짚은 "없음"은 핵심 관계(판단 방식 아님), 반박되는 선지의 "없음"은 판단 방식(D-0159), 있는 내용을 없다고 하면 오류·교정 질문(UI 메모장 36번) |
| [`D-0167`](./decisions/D-0167-choice-link-end-explanation-comparison.md) | accepted | 선지 연결 좌표를 마지막 설명에만 넣는 비교 실험 | 골드 첫 쓰임은 피드백 비교(오프라인 진단은 실학생 답안 뒤). v5 오답 종료 30세션 마지막 설명을 기존·좌표 조건으로 다시 생성, Claude 블라인드 판정 + 사용자 6쌍. 교정 질문·판정에는 넣지 않음(D-0002 유지) |
| [`D-0168`](./decisions/D-0168-reuse-existing-data-in-comparison-experiments.md) | accepted | 비교 실험 전 기존 자료 재활용 검토 | 전송 계획 전에 저장된 요청·응답·출력·동결 자료 재사용 여부를 먼저 검토. 같은 지시문·모델·입력이면 기준 조건으로 재사용, 확인 방법·미재사용 이유를 승인 요청에 적음 |
| [`D-0169`](./decisions/D-0169-actor-names.md) | accepted | 실행 주체 명칭 | 호출 모델(API)·코드 에이전트(Claude Code 메인 세션)·하위 에이전트(executor 등)·웹 에이전트(claude.ai 웹·데스크톱, 기존 "Desktop Claude"). `-desktop.md` 파일명 유지 |
| [`D-0170`](./decisions/D-0170-optional-examiner-strategy-feedback.md) | accepted | 선택형 출제자 전략 피드백 | 동결본 truth FALSE 선지 57개(부정 발문 정답·긍정 발문 오답 4개)에 매력 요인 포함 고정 글. 호출 모델 오프라인 생성 → 코드 에이전트 정확성 검토 → 사용자 표본 이해 용이성. 세션 종료 뒤 [출제자 전략 보기] 버튼, 즉석 생성 안 함 |
| [`D-0171`](./decisions/D-0171-session-usage-rules.md) | accepted | 사용량 절감 규칙 | 구현 외부 모델 전환 안 함(Sonnet 구현 몫 약 4~5%, 비용 약 2/3는 메인 캐시 읽기). 과제 종료 때 커밋·세션 재시작 여부 질문, 하위 에이전트 모델 배분(sonnet·haiku·opus)·메인 모델 권고, 긴 산출물 검토 하위 에이전트 위임, INDEX 구역 읽기, CURRENT_STATE 20KB 이하 |
| [`D-0172`](./decisions/D-0172-problem-ui-choice-direct-select.md) | accepted | 문제 화면 선지 직접 누르기 | 개발자 문제 화면에서 선지를 제출 칸 번호 버튼 대신 가운데 문제 칸 선지를 눌러 고름. 풀이 첫 선택·재선택·출제자 전략 선지 고르기 모두 같은 조작. 세부 화면은 따로 확정 |
| [`D-0173`](./decisions/D-0173-problem-lab-version-free-code-names.md) | accepted | 개발자 문제 경로 이름에서 버전 제거 | 주소 `/problem/lab`(옛 `/problem/dev/v4` 넘김), 파일·타입·API·환경변수에서 v4·v5 제거(옛 API 접두·환경변수 호환), 버전은 프롬프트 파일·promptVersion에만. 저장 값(세션 version·schemaVersion·로그 경로) 유지. 학생용 v3 범위 밖 |
| [`D-0174`](./decisions/D-0174-paragraph-simple-v47-operating-candidate.md) | accepted | 문단 운영 후보 단순 형식 v4.7 | 근본 검토(D-0138) 종료, 단순 형식 v4.7·luna를 운영 후보로. 개발자 주소 `/dialogue/lab`(옛 주소 넘김), 판정 모델 코드 기본값 luna. 학생용 `/dialogue` V4 미변경, 축 기반 경로 처리는 미포함 |
| [`D-0175`](./decisions/D-0175-paragraph-simple-correction-hint-during-question.md) | accepted | 문단 교정 질문 중 근거 문장 힌트 | 교정 질문 대기 중에만 그 오류의 근거 문장 하나를 미색 힌트로 표시, 빈 곳 질문 중에는 표시 안 함, 베끼기 허용. D-0140·D-0144의 "질문 중 표시 안 함·보류"를 교정 질문에 한해 대체(2026-10-22 사용자 결정을 기록으로 올림) |
| [`D-0176`](./decisions/D-0176-student-switch-roadmap-pilot-before-expansion.md) | accepted | 학생용 전환 순서 | 6지문으로 개발자 경로 알려진 문제 0건 → 얇은 학생판 준비 → 방식 무관 원자료 확대만 먼저 → 실제 학생 확인 → 운영 방식 확정 → 부가 자산 확대 → 정식 전환. 섭외처 없음, 대리 테스터 병행 |
| [`D-0177`](./decisions/D-0177-problem-feedback-v51-drop-unused-coaching.md) | accepted | 문제 판정 v5.1: 쓰이지 않는 `coaching` 제거 | M1·M3 스키마·지시문에서 `coaching`, M5 재요청 제거, 지시문 v5.1, 서버 평가 루프 단일 실행. 18세션 회귀로 결과 유지 확인 |
| [`D-0178`](./decisions/D-0178-partial-refutation-v52-parked.md) | rejected | 부분 반박 근거 판정 (v5.2) 보관·미채택 | `wip/partial-refutation-v52` 운영 미반영, P4(선지에 쓰인 주장만) 폐기. E1·E3·E4·E5는 새 설계 v5.3이 가져감, `point` 칸은 안 가져감 |
| [`D-0179`](./decisions/D-0179-explain-abbreviations-on-first-use.md) | accepted | 보고 속 약어는 첫 사용에 설명 | 한 보고 안에서 약어(P4, K4, 결정 번호 등)를 처음 쓸 때만 괄호로 짧은 설명, 이후는 약어만 |
| [`D-0180`](./decisions/D-0180-student-state-model-v1-discarded.md) | accepted | 학생 상태 모델 V1 폐기 | D-0048 대체. V1을 폐기하고 사고 패턴 분석 논의에서 제외. Q-0027 닫음, Q-0037은 분석 자료 결합 문제로만 남김. 구현 코드는 그대로 둠 |
| [`D-0181`](./decisions/D-0181-problem-error-taxonomy-two-axes-later.md) | accepted | 문제 풀이 오류 분류 대응표·두 축 | 함정 태그·요구 요소·비틂 14종을 지금은 대응표로 묶고, 실제 학생 풀이 재검증 때 내용 축(비틂 14종)·과정 축(읽기 과정 7가지) 두 축으로 재구성 |
| [`D-0182`](./decisions/D-0182-problem-feedback-v53-three-cell-adopted.md) | accepted | 문제 판정 운영 후보 v5.3 보강판(재구성 세 칸) | D-0161 대체. 지시문 v5.3, 세 칸(선지 이해·근거·판단)에서 서버가 결론 확정, 인용 분리 제거, 오답 READING 오류. K4는 현재 동작(근거 미확인) 수용, 확인 단계 (나) 미연결 |
| [`D-0183`](./decisions/D-0183-paragraph-analysis-ui-tree-and-relation-graphs.md) | accepted | 문단 분석 화면: 수형도(보상)·관계 유형 그래프(진단) | 수형도는 마지막 차례·밝기 3단계·CROSS/TOP 계산값·완료 테두리, 그래프는 첫 차례·갈래 개수 막대·오류율 추이·틀린 관계. 1단계 개발자 화면 `/dialogue/lab/analysis`, 2단계 요약 직후 판정은 시간·비용 승인 뒤 |
| [`D-0184`](./decisions/D-0184-end-explanation-layout-v1-adopted.md) | accepted | 마지막 설명(M4) 칸 유형 레이아웃 v1 | 판정기 진단 글(reason·judgment.contradiction)과 서버가 정한 칸 유형(ERROR·GAP·UNVERIFIABLE)을 넘기고, 지시문은 정답·오답 공통 한 벌(유형별 순서·풀어 쓰기·학생 말 풀어 말하기). 근거 부족 여섯 경우 문단 제거, v5.3 지시문은 재현용 |
| [`D-0185`](./decisions/D-0185-judge-reading-added-vs-stronger-v56.md) | accepted | 판정 지시문 v5.6: 선지 읽기 덧붙임 대 세기, 오답 READING 정규화 | relation은 읽은 뜻만으로, ADDED·STRONGER 경합은 덧붙인 내용 대 정도·범위·확실성(둘 다면 ADDED), 풀어 쓰기는 EXACT. 오답 READING 오류는 서버가 ERROR로 맞춤. 회귀 8/8 유지, v5.3~v5.5 재현용 |
| [`D-0186`](./decisions/D-0186-binary-relation-one-word-answer-counts.md) | accepted | 이분 관계 핵심 부분은 낱말 하나 답도 담음 | 결과 자체가 핵심인 둘 중 하나 관계(막는다/통과시킨다)는 빈 곳 질문에 낱말 하나("차단")로 답해도 담음. 별도 질문 점검 호출 없음, v4.9 자기 점검 칸 givesRelation(0/38)은 v4.10에서 정리 |
| [`D-0187`](./decisions/D-0187-keep-highlight-and-guess-repair.md) | accepted | 교정 질문의 지문 표시와 추측 답 고침 인정 유지 | v5.7 재실행 5세션 사용자 판정: 답이 든 문장 표시는 수용, "중성 되나 봄" 같은 추측 답 REPAIRED 유지(미확인으로 몰아세우는 위험이 더 큼). v5.8 후보는 인계 4번만 |
| [`D-0188`](./decisions/D-0188-problem-feedback-v57-2-direct-questions.md) | accepted | 판정 지시문 v5.7-2: 내용 오류 교정 질문은 답을 주지 않는 직접 질문 | 원문 답 표현 금지, CONTENT·INFERRED는 사실 하나를 묻는 직접 질문(판단 방법·예/아니오 금지), 두 갈래는 TARGET·READING만. v5.7 회귀 18세션 중 16 같음·2 흔들림, v5.7·v5.7-1 재현용 |
| [`D-0189`](./decisions/D-0189-server-never-raises-insufficient.md) | accepted | 서버는 판정기 INSUFFICIENT를 SUPPORTED로 올리지 않음, 19번 ⑤ 정의 부정 추론은 연결 부족 수용 | 세 칸이 충족이어도 판정기 INSUFFICIENT 유지(내리기만 허용, D-0182 좁힘). prob-11식 뒤집기 2건 재생 해소. v5.8 지시문(ground 넓힘·holds 논리·정의 한 번 적용) 작성, ground "첫 단계까지"는 역효과로 미채택, 기본값 전환은 별도 |
| [`D-0190`](./decisions/D-0190-problem-feedback-v58-default.md) | accepted | 문제 판정 기본 지시문 v5.8 | v5.7-2 대비 ground를 반박 단계까지, holds는 논리만, 정의 한 번 적용 규칙. 회귀 17/18 같음(1 흔들림), 정답 8세션 같음. v5.7-2 재현용 |
| [`D-0191`](./decisions/D-0191-paragraph-gap-answer-lenient-judgment-accepted.md) | accepted | 문단 빈 곳 답: 질문 전제를 이어받은 답·덜 말한 답 충족 수용 | 학생 시뮬레이션(v4.8) 사용자 판정. 질문이 원인을 주고 학생이 결과를 말한 답, 원문 정리 수준·요건 일부만 말한 답도 충족(빠진 것은 마무리 상자가 공개). v4.9 질문 규칙 6은 유지, 교정 질문 힌트는 D-0175 그대로 |
| [`D-0192`](./decisions/D-0192-keep-luna-sol-over-deepseek-pro.md) | accepted | DeepSeek V4-Pro·Flash 시험 뒤 luna·sol 유지 | 19번 ⑤ P1 SUPPORTED Pro 3/10·Flash 0/10(sol 4/10). Pro는 출력 토큰이 sol의 5.5배라 피크에 sol보다 비싸고(세션 약 $0.074 대 $0.051), 지연 중앙 173초. DeepSeek 대체 종결 |
| [`D-0193`](./decisions/D-0193-end-explanation-paragraph-steps-with-marks.md) | accepted | 마지막 설명: 요점 문단 단위로 넘기고 문단마다 지문·〈보기〉 한 곳 칠하기 | 기존 글 FIXTURE 미리보기로 사용자 사용 판정 "매우 좋아짐". 칠할 곳 없는 문단은 칠하기 지움, 선지는 칠하지 않음. 모델 생성(지시문·형식)은 다음 단계 |
| [`D-0194`](./decisions/D-0194-end-explanation-layout-v22-default.md) | accepted | 마지막 설명 기본값 layout v2.2(문단 목록 + 칠할 곳) 실제 생성 연결 | v2.2 24/24 생성, 판정 22/24(회사법 ② 제외) 통과, 메모 42번 asked 문장 추가, 인용 실패 시 따옴표 벗기기. 회사법 ②·XS-r1 선지 읽기 문제는 K4 작업으로 |
| [`D-0195`](./decisions/D-0195-judge-format-slip-normalization.md) | accepted | 판정기 형식 실수(결론 문장 표시, 줄인 인용)는 서버가 기계적으로 고침 | v5.8 재작성 5/86 중 3건 재작성 불필요, 기존 통과 66건 결과 변화 0(재생) |
| [`D-0196`](./decisions/D-0196-corporate-law-q13-c2-defective-choice.md) | accepted | 회사법 13번 ②는 선지 결함 문항, 선지 읽기 작업 보류, K4 확인 단계 닫음 | 사용자 판단. 선지 읽기 문제 12칸 중 10칸이 이 문항. 회사법 밖 재발 시 재개 |
| [`D-0197`](./decisions/D-0197-luna-marker-misread-observe.md) | accepted | luna 기호 오독(Q-0030)은 고치지 않고 관찰, 후보 ①·② 불채택 | 사용자 판단. 확정 6건(공손룡 ⓓ), v5.8 재현 학생 노출 0/20, 마지막 설명 오독 0/2 |
| [`D-0198`](./decisions/D-0198-teacher-demo-pilot.md) | accepted | 중학교 국어 교사 2~3명 원격 시연을 학생 확인 앞 사전 점검으로, 튜토리얼 후 자유 사용·사용 후 짧은 설문 | 사용자 판단. 각본 최종 칸 3/3 기대 반응, 판정별 의견은 받지 않음 |
| [`D-0199`](./decisions/D-0199-keep-sol-over-terra-61.md) | accepted | gpt-6.1-terra 시험 뒤에도 오답 경로 sol 유지, terra는 대체 후보로 기록 | 사용자 판단. 판정 13/13 같음·기호 오독 0, P1 SUPPORTED terra 0/10 대 sol 4/10, 설명 압축 1건, 비용 절반 |
| [`D-0200`](./decisions/D-0200-sns-diagnostic-mode-result-screen-direction.md) | accepted | SNS 독해력 진단평가 모드를 따로 두고 결과 화면(내 위치 → 풀이 결과 → 독해 패턴)과 맛보기 추천에 사고 패턴 분석을 씀, 방향만 | 웹 에이전트 논의·사용자 승인. 설계 전 조건: 선택률 출처·이용 범위(Q-0042), 지문 범위(Q-0043), 위치 폭, 추천 최소 근거, 비용, 개인정보 |
| [`D-0201`](./decisions/D-0201-sns-diagnostic-set-e.md) | accepted | SNS 진단평가 기본 세트는 조합 E(의식과 인지·경마식 보도·플라스틱·오디오, 16문항), UI 6지문은 추가 문항·확장 시험으로 | 사용자 판단. 고3 수능·평가원 30세트·2,042조합, 지문마다 난이도가 퍼짐, 구간 1·4·4·6·1 |
| [`D-0202`](./decisions/D-0202-current-student-version-discarded.md) | accepted | 지금의 학생용(문단 V4·문제 v3·학생용 화면) 폐기, 학생용은 확정된 개발자용을 고쳐 새로 만듦. 기록 수준, 코드는 학생용 새로 만들 때 정리 | 사용자 지시("현재 학생용은 폐기하면 돼", "(가)로 기록해줘"). D-0008·D-0013 학생용 기본값 지위 대체 |
| [`D-0203`](./decisions/D-0203-megastudy-rates-public-display-and-calibration.md) | accepted | SNS 진단 화면에 메가스터디 정답률·선지 비율을 원래 수치 그대로 출처 표기해 공개, 위치 추정만 시험 단위로 평가원 분포에 맞춰 보정, 참가자 재추정은 자리만 | 사용자 선택 (가)·(C)(코드 에이전트 권고 (나)와 다름). 약관 제24조 ② 위험 감수, 출시 전 전문가 확인. Q-0042 닫음 |
| [`D-0204`](./decisions/D-0204-sns-diagnostic-keeps-service-feedback.md) | accepted | SNS 진단평가도 본 서비스 피드백(교정·요약 대화) 유지, 지문 단위로 답을 다 입력한 뒤 하나씩 피드백, 분석은 첫 응답만. 근거 생략 허용, 지문 결과 정리, 문항 건너뛰기, 교정 결과는 카드 안 표시만 | 사용자 판단(웹 에이전트 대화). D-0200의 "교정 대화 없음"·"요약 대화 없이 1회 판정" 대체 |
| [`D-0205`](./decisions/D-0205-sns-diagnostic-design-issues-2-5.md) | accepted | SNS 진단 설계 문제점 2~5: 사고 진단은 오답·근거 부족 정답만, 공용 읽기 함수 그대로, 로컬 시범 저장, 결과 화면 한 페이지 배치(샘플 캔버스), 공유는 열린 항목 | 사용자 판단 |
| [`D-0207`](./decisions/D-0207-sns-diagnostic-position-calibration-method.md) | accepted | SNS 진단 위치 보정: 기준 시험 하나(2026 수능)의 45문항 예상 원점수 → 원점수 등급컷(종로학원) 보간, 화작·언매 백분위 평균 | 사용자 판단 + 계산 확인(기준 시험 바꿔도 백분위 차 3~5). D-0203 2 구체화 |
| [`D-0208`](./decisions/D-0208-sns-diagnostic-skip-item-review-rationale-prompt.md) | accepted | SNS 진단: 건너뛰기는 새 종료 사유 SKIPPED(근거 요청·교정 질문·다시 고르기에서), 문항 검토 문항은 고정 문장 뒤 넘어감·boundary는 확인 중, 근거 요청 문구에서 감점 안내 제거, 답은 answers-done까지 고치고 판정은 그때 시작, 문항 검토 문항은 결과에서도 정답 비공개 | 사용자 판단(백엔드 인계 작성 중 코드 대조) + 웹 에이전트 검토 동의. D-0204 보충 |
| [`D-0206`](./decisions/D-0206-gold-based-item-generation-experiment-design.md) | accepted | 골드 기반 문항 생성 E1(4지문 10문항 자리, A·A′·B 조건, 주 비교 A′ 대 B, sol 생성·luna·Gemini·DeepSeek Pro 선지별 풀이 검사, 지문 없음 기준선은 기출, 역연결은 관찰, 사용자 블라인드 40문항, 출처 추측 없음)과 E2 기준(원문 회차 간 범위 비교, T1 조합, 출처 묶음 먼저) 확정 | 사용자 "권고대로 진행". 지도 회차 간 천장 측정(b322269f) |
| [`D-0209`](./decisions/D-0209-sns-diagnostic-student-wording.md) | accepted | SNS 진단 학생용 표현: 비틂 14종 이름·반말 한 줄 설명(6개 이름 변경), 기타는 "그 밖의 함정"으로 숨김, 관계 4갈래 학생용 이름·개수 표현, 바뀐 내용 문장은 한 번 생성·사람 손질 | 사용자 판정(1판 의견 → 2판 "확정") |
| [`D-0210`](./decisions/D-0210-close-e1-hold-e2.md) | accepted | E1 골드 기반 문항 생성 닫음(정확성 천장, 골드의 문항 수준 이점 없음, 기출 차이는 원리 적용 추론), E2 보류, 원리 적용형 선지 생성은 차후 별도 과제 | 사용자 결정(v3 사전 성립 기준 미달 보고 뒤) |
| [`D-0211`](./decisions/D-0211-ground-choice-reading-excluded-from-consistent.md) | accepted | 서버 충족 검사: 근거 인용 안 선지 읽기(CHOICE_READING)는 원문 대조 요구에서 빼고, 사실 주장 1개 이상·모두 CONSISTENT만 요구 | 사용자 결정(판정 원인 실험 보고 뒤, 방안 A) |
| [`D-0212`](./decisions/D-0212-question-rules-quote-two-way-by-source-no-marked-media.md) | accepted | 교정 질문 규칙 방향(v5.9 후보, 기본값 채택은 회귀 뒤) | D-0188 2번 일부 대체: 두 갈래 질문 오류 종류 제한 삭제, 보기는 학생 말·선지·발문의 말에서만, 1·3·4번 유지. 학생 말 인용+틀린 칸 하나(오타 그대로), 그림·표 근거엔 "표시한" 금지(서버는 기록만) |
| [`D-0213`](./decisions/D-0213-diagnostic-judgment-split-option-na.md) | accepted | 진단 판정 흐름 (나): 정답의 질 3단계(2단계 전환 설정), 리뷰는 오답·근거 틀린 정답(불일치 포함)만, 판정 불가 정답은 '확인 못 함', 버튼 "확실해요"/"잘은 모르겠지만"(범주 4·5는 숫자에서 빼고 개수만, 5는 sol 힌트 뒤 근거), 정답 판정 sol은 진단에서만 시험, 문항별 피드백 열기·결과 카드 즉시 표시 | 사용자 결정(웹 인계 문서 코드 대조 검토 뒤). D-0104·D-0107 정답 쪽 배정은 진단에서만 대체 |
| [`D-0214`](./decisions/D-0214-lenient-items-choice-restatement.md) | accepted | 관대 문항(정답 선지 골드 part가 모두 RESTATE·INFER 1개; 세트 E는 경마 4·오디오 15)에서 선지 전체를 되풀이한 근거는 서버가 충분으로 올림. 판정기는 근거 형태(evidenceForm)만 출력, 붙여 넣기는 기록만 | 사용자 결정(웹 논의 뒤). D-0189 1번에 좁은 예외 |
| [`D-0215`](./decisions/D-0215-principle-application-structure-review-and-pilot.md) | accepted (P1 부분은 D-0230으로 중단) | 원리 적용형: 기출 구조 분류 검토(8지문 31문항, opus 2명 블라인드, 〈보기〉 유무 분리, E1 v3 20문항 섞음)와 생성 파일럿 P1(4지문×a·b 8문항, sol 3단계) 병행. 공통 기준표: APPLIED = 값 대입으로 안 쓰인 결과 도출 + 값이 다르면 결과 달라짐, DERIVED_LOGIC 별도·본 집계 제외, INHERIT·PASSAGE_SETUP·onItemSituation | 사용자 결정(웹 검토·웹 제안 P1 검토 뒤). D-0206 14′(〈보기〉 문항 생성)를 P1 범위에서 엶 |
| [`D-0216`](./decisions/D-0216-v510-single-candidate-diagnostic-first-lab-held.md) | accepted | 판정 지시문 채택 후보는 v5.10 하나(v5.9 별도 채택 없음). 질문 블라인드 판정 뒤 진단평가 기본값 v5.10, lab은 v5.8 보류·진단 사용 뒤 진단 방식으로 고침 | 사용자 결정. D-0213·D-0214의 채택 순서 대체 |
| [`D-0217`](./decisions/D-0217-diagnostic-dev-navigation.md) | accepted | 진단평가 개발자 이동 지도: `?dev=1`·`CSAT_DIAGNOSTIC_DEV=1` 전용, 앞으로 건너뛰기(빈 단계는 비움, 가짜 판정 없음), 지나온 화면 읽기 전용 + 지문 초기화, 이전·다음은 전체 흐름 한 줄, 지도에 위치·상태 | 사용자 결정(질문 1~5) |
| [`D-0218`](./decisions/D-0218-diagnostic-passage-result-review-select.md) | accepted | 진단 지문 결과 화면: 결과 가려 두고 문제 버튼으로 공개, 정오·근거 강도 색, 리뷰 대상(오답·근거 오류)만 골라 검토·완료 표시, 범주 5는 힌트 흐름 전까지 비대상, 결과를 다 보면 확률 최대 등급과 등급별 확률 띠, 다음 지문은 리뷰 완료 뒤 | 사용자 결정(메모 6·시안). D-0213 7번 순차 피드백 화면 흐름 대체 |
| [`D-0219`](./decisions/D-0219-diagnostic-grade-continuous-gradient.md) | accepted | 진단 등급 띠: 9개 등급 확률을 부드럽게 이은 그라데이션(같은 날 실수 등급 축에서 변경), 커서를 대면 그 등급의 확률, 큰 글씨는 최빈 등급과 "n등급일 확률이 p%로 가장 높아"(실수 범위 표기 안 함) | 사용자 결정(질문 1~3) |
| [`D-0220`](./decisions/D-0220-principle-application-is-one-type-of-many.md) | accepted | 원리 적용형은 생성 유형 중 하나: 8지문 구조 분류는 P1 목표 확인용, 유형 범주화는 나중에 큰 표본(정답률 있는 문항)으로 귀납적으로, P1 완료 뒤 다른 유형 생성기, 난이도 축은 Q-0046 | 사용자 결정 |
| [`D-0221`](./decisions/D-0221-diagnostic-confirm-each-item-judge-immediately.md) | accepted | 진단 답 입력: 문항마다 답을 내면 확정·바로 판정, 답 고치기 없음(이전 문항 읽기 전용), 순서대로 풀기, 답을 내야 다음 문항. D-0208 4번·D-0213 7번 일부 대체 | 사용자 결정(질문 1~6) |
| [`D-0222`](./decisions/D-0222-diagnostic-set-result-match-passage-result.md) | accepted | 진단 세트 결과를 지문 결과와 맞춤: 큰 글씨 최빈 등급과 "n등급일 확률이 p%로 가장 높아", 그라데이션 등급 띠 + 작은 전국 분포 곡선(최빈 등급 구간·전국 비율), 지문별 누적 작은 띠, 문항 칸 색 규칙 통일 | 사용자 결정(질문 1~4) |
| [`D-0223`](./decisions/D-0223-judge-structure-v1-1-situation-definition.md) | accepted | 구조 판정 기준표 v1.1: onItemSituation의 '상황'은 조건·값을 가진 구체적 사례·현상(개념·중심 대상·개념 틀은 아님), 개발자 4지문 v1.1로 처음부터 재판정, v1 결과는 기록 | 사용자 결정. D-0215 9항 보완 |
| [`D-0224`](./decisions/D-0224-judge-structure-v1-2-and-aggregation.md) | accepted | 구조 판정 v1.2: 상황은 밑줄이 가리키는 것으로(확인 질문 그때 무슨 일/왜, 원인 발문 현상도 상황), 거짓 선지는 문장과 직접 어긋나면 STATED·COMBINED. E1 4지문·P1부터 적용, 개발자 4지문 재판정 없음. 키에 발문 방향 FORWARD/REVERSE. 주 지표는 엄격·관대·실행 간 범위로. P1 a 유지 | 사용자 결정(웹 검토 동의). D-0223 보완 |
| [`D-0225`](./decisions/D-0225-diagnostic-grade-bar-probability-curve.md) | accepted | 진단 등급 띠 위 확률 곡선(선만): 전국 분포 곡선·전국 비율 문장 제거, 지문 결과·세트 결과 큰 띠 모두, 작은 누적 띠 제외. D-0222 2·2-1번 대체(옮김 오류 정정) | 사용자 결정(질문 1~3) |
| [`D-0226`](./decisions/D-0226-diagnostic-answer-submit-buttons-conclusion.md) | accepted | 진단 답 입력: 입력창 안 [제출]·[근거 미입력(확실)]·[근거 미입력(잘 모르겠음)]으로 바로 확정, "다음 문항"은 제출 뒤 이동만, 마지막 문항은 그 자리에 "이 지문 답 다 냈어", 결론 버튼(교정 답 제외). 소거법 판정은 차후. D-0221 2번 일부 대체 | 사용자 결정(메모 1~4, 질문 1~4) |
| [`D-0227`](./decisions/D-0227-p1-rules-v2-gate-in-passage-only.md) | superseded (D-0230) | P1 1차 실행 관문 정지(4요청 $0.11, 법인·오디오 열린 자리 0) → RULES v2(다른 규칙에서 다룬 대상도 이 규칙의 열린 자리), 관문은 a 문항만 막고 b는 진행, runs-v2에서 처음부터 | 사용자 결정(C) |
| [`D-0228`](./decisions/D-0228-diagnostic-elimination-button.md) | accepted | 진단 소거법: 입력창 안 [소거법] 버튼으로 근거 없이 확정, 판정기 호출 없음, 정답은 근거 약한 정답(WEAK_CORRECT)·소거법 표시 기록(개발자 모드만 보임), 마지막 설명 없음, 오답은 근거 미입력 오답과 같음. 판정 규칙 그대로(직접 쓴 소거 근거는 관찰) | 사용자 결정(질문 1~5, 3번 정정 뒤 (가′)) |
| [`D-0229`](./decisions/D-0229-deep-bogi-item-generation-gold-map-search.md) | accepted | 깊은 〈보기〉 문항 생성 = 골드 지도 탐색 → 선별 → 〈보기〉 조립. API(gpt-6.1-sol, 선별도 모델) 법인 2문항 vs 웹 하위 에이전트 2문항 블라인드 비교 차이 없음, 4문항 모두 사용 가능. 〈보기〉는 짧게·풀어쓰기는 핵심 개념만. 출제 양식 = 개념 연결+적용(범용)/계산(과학)/관점 비교(인문 후보) | 사용자 결정(웹 스레드) |
| [`D-0230`](./decisions/D-0230-p1-principle-application-generation-stopped.md) | accepted | 원리 적용형 P1 생성 방식 중단(중단된 실험): 상황이 변수·값을 직접 줘 개념 옮기기 단계가 빠지고 산수가 되며 a·b가 겹침. 법인 a만 판정(사용 가능, 품질 중하). 새 갈래 = 출제자 시뮬레이션 규칙 + 골드 지도 탐색 → 선별 → 〈보기〉 조립 → 풀이 검증 API 파이프라인(D-0229). D-0227 대체 | 사용자 결정 |
| [`D-0231`](./decisions/D-0231-deep-item-generation-api-pipeline-confirmed.md) | accepted | 깊은 문항 생성 방향 확정: 출제자 시뮬레이션 규칙 → 골드 지도 탐색 → 선별 → 〈보기〉 조립 → 독립 풀이 검증 API 파이프라인(판정 promising). 근거: 법인 블라인드(웹·API 차이 없음, 모두 사용 가능), 표면 장력 A/B 블라인드(라>다>가>나, 라는 기출 16번보다 깊은 3단계 연결). 계산 양식 규칙은 후보. 다음: 지시문 v3 → 새 과학 지문 → 스크립트화 | 사용자 결정 |
| [`D-0232`](./decisions/D-0232-bogi-term-rule-and-readability-guide.md) | accepted | 〈보기〉는 지문 용어를 그대로 쓰고 선지가 붙일 판정 라벨 1~2개만 숨기며, 라벨은 정의문 대신 장면으로 보여 준다(기출 〈보기〉 122문항 검토: 선지 지문 용어 중 〈보기〉에도 나오는 비율 33%). 교정 가이드는 넓은 원칙 + 시험 지문 밖 예시 | 사용자 결정 |
| [`D-0233`](./decisions/D-0233-passage-gen-pilot-round1-closed.md) | accepted | 지문 생성 파일럿 1차 종료: 인지 강화 지문 v4에서 다듬기 중단, 검토 반복은 정확도만 올림. 다음 검증은 문항 파이프라인(D-0231)으로 | 사용자 결정 |
| [`D-0234`](./decisions/D-0234-restated-summary-corrections-card.md) | accepted | 오류가 남은 단계의 요약 카드는 "피드백을 반영한 정리"로 표시: 틀린 구절 취소선·교정 목록, 판정 지시문·모델 출력은 불변(Q-0050 방안 B) | 사용자 결정 |
| [`D-0235`](./decisions/D-0235-deep-item-v52-baseline.md) | accepted | 깊은 〈보기〉 v5.3 블라인드 기준 미달로 비교 종료, 기준 v5.2 유지 | 사용자 사전 결정 |
| [`D-0236`](./decisions/D-0236-rule-audit-conclusion-v62-adopted.md) | accepted | 규칙 감사 결론: 생성 규칙 v6.2 채택(다섯 층 + 생성 기준 GN1), 검사기 v6.1(관점 수리 끔), 칸 생성 재개 | 사용자 결정(사전 기준 충족) |
| [`D-0237`](./decisions/D-0237-hard-cells-l4-five.md) | accepted | 어려운 문제 다섯 칸(인문 사례·관점, 사회 사례·표·그래프) L4 확정: v6.2·검사기 v6.1·수리 v6.3, 사례 B형 lever 자동 기본값, A형 옛 순서. 세트 조립기는 이 설정을 부른다 | 사용자 결정 |
| [`D-0238`](./decisions/D-0238-match-items-rules-v3.md) | accepted | 내용 일치 문항 생성 규칙 v3 확정: gpt-6.2-sol + rules-match-v3(맞는 선지 다시 말하기, 오답 한 곳 비틀기, '적절한 것' 오답 관계 비틀기 ≥2). 우리 지문 1.97 vs 기출 1.80. 세트 조립기는 이 설정을 부른다 | 사용자 결정 |
| [`D-0239`](./decisions/D-0239-underline-items-rules-v3.md) | accepted | 밑줄 대상 이해 문항 생성 규칙 v3 확정: gpt-6.2-sol + rules-underline-v3(밑줄은 한 번 나오는 정의·설명 구절, 정답은 원리 한 번 적용, '적절한 것' 오답은 문장 끝 반전 ≤1). 우리 지문 2.00 vs 기출 1.84. 세트 조립기는 이 설정을 부른다 | 사용자 결정 |
| [`D-0240`](./decisions/D-0240-vocab-items-rules-v3.md) | accepted | 어휘 문항 생성 규칙 v3 확정: gpt-6.2-sol + rules-vocab-v3(꼴 A 문맥적 의미: 같은 말 묶음 금지 / 꼴 B 바꿔 쓰기: 안 맞는 낱말은 다른 뜻 짝). 꼴 A 우리 지문 1.94, 꼴 B 0.88~1.00(기출 1.84) → 꼴 B는 세트 시험 때 사람 확인 | 사용자 결정 |
| [`D-0241`](./decisions/D-0241-remaining-hard-cells.md) | accepted | 남은 어려운 칸 정리: 사회 관점·과학 실험 확정(KX6), 과학 그래프·표·사례는 세트에 씀 | 사용자 결정 |
