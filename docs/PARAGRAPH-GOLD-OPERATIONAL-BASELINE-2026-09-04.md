# 문단 골드 운영 기준선: 배치004 생성 규칙 + 감사 v1

상태: `ACTIVE_OPERATIONAL_BASELINE`

기준선 ID: `PG-PROD-BATCH004-AUDIT-V1`

기준일: 2026-09-04 KST

현재 60개 자산의 배치별 생산 버전·승인 경로·정본 위치는
`docs/PARAGRAPH-GOLD-ASSET-REGISTER-2026-09-09.md`를 따른다. 이 기준선은 다음 생산에 사용할
현재 운영 스냅샷이며, 기존 60개가 모두 아래 해시로 생산됐다는 뜻은 아니다.

## 목적

통합 감사 v2와 후속 판정기 실험을 운영 경로에서 제외하고, 배치004까지 실제 생산에 사용한
단순한 경로를 다시 명확한 기준선으로 고정한다. 실험 코드와 산출물은 삭제하지 않지만, 이
문서에 적힌 경로만 다음 문단 골드 생산에 사용한다.

## 운영 경로

```text
v3.1 문단 분석
→ 중심축 무손실 분해
→ 중심축–핵심 관계 매핑
→ 코드 구조·참조 검사
→ 감사 v1 단일 호출
   ├─ PASS → AGENT_AUDITED + PRODUCTION_ELIGIBLE
   └─ REPAIR_REQUIRED → 전체 후보 수리 1회
                        → 같은 감사 v1로 재감사 1회
                           ├─ PASS → AGENT_AUDITED + PRODUCTION_ELIGIBLE
                           └─ 미통과 → REVIEW_REQUIRED 협업 수리
```

자동 수리는 문단당 최대 한 번이다. 재감사 뒤에도 문제가 남으면 추가 자동 호출을 반복하지
않고 예외 검토 대상으로 보낸다.

## 실제 실행 연결 확인

정식 실행 명령 `dialogue-gold:prospective-run`은
`run-prospective-paragraph-gold.ts`를 사용한다. 이 실행기는 현재 다음 함수를 직접 호출한다.

- 최초 감사와 재감사: `auditParagraphGoldWithOpenAI`
- 수리: `repairParagraphGoldWithOpenAI`
- 감사 프롬프트: `paragraph-gold-audit-prompt-v1`
- 수리 프롬프트 계약: `paragraph-gold-repair-prompt-v2`
  - 기본 수리 프롬프트 v1과 카나리·배치001 누적 사례를 결합한 운영 프롬프트다.

실행기는 감사 v2, 분리 감사, 원칙–예외 판정기 모듈을 import하거나 호출하지 않는다. 따라서
이번 복귀에서 생산 코드를 과거 파일로 되돌릴 필요는 없으며, 운영 선택을 이 기준선으로
확정하는 것으로 충분하다.

## 기준선 구성요소

| 역할 | 버전 또는 파일 | SHA-256 |
|---|---|---|
| 문단 분석 | `paragraph-analysis-prompt-v3.1.md` | `cd8edce49f25ce88b90c34aa254c24b7c9d124cac73b73b336b58d217e1ee19b` |
| 중심축 분해 | `central-axis-decomposition-prompt-v2.md` | `fd1db328ac36959556e1f2c43400c6fabf13965f823d53f11879fdc8191ae3f3` |
| 축–관계 매핑 | `axis-relation-mapping-prompt-v1.md` | `c491c542df09e98bbddc018e72b77af1177af6e342cbfb5453e00fb236ac261e` |
| 단일 감사 | `paragraph-gold-audit-prompt-v1.md` | `3daa332fa1654197e3d70058df4a9296d5617c83e434b96a2e1107f56fe3a4fb` |
| 결합된 수리 프롬프트 | `paragraph-gold-repair-prompt-v2` | `ff104f9f80e7b9d530fb5f000fc7419405f14e7d57bfd45a73181b88835dcd49` |
| 정식 실행기 | `run-prospective-paragraph-gold.ts` | `db472a09919e0af03c5a02c9295083e74de21f1a71a5daa6cc82ee17038de30f` |
| 감사·수리 런타임 | `production-runtime.ts` | `9bc4ac0a13406d426ebe9978944ebcaba0e827133237753c26de8c9f30ebc9b0` |

해시는 이 기준선을 기록한 시점의 파일 내용이다. 이후 프롬프트나 실행기를 바꾸면 새 기준선
문서와 비교 평가 없이 같은 기준선 ID를 재사용하지 않는다.

## 보존하지만 운영하지 않는 실험

다음은 연구 기록과 재현을 위해 남겨 두지만 정식 생산에는 사용하지 않는다.

- Local·Global 분리 감사
- 통합 감사 v2
- 통합 감사 v2 + 판정기 v4
- 원칙–예외 판정기 v1~v4
- v2 필드 패치 수리

이 실험들을 다시 운영 후보로 올리려면 배치004 표적 사례뿐 아니라 배치003 같은 별도 자료의
정상 대조군과 결함 대조군에서 기존 기준선보다 나은 결과를 보여야 한다.

## 현재 재개 지점

- 완료·승인: 60문단
  - `AUTOMATIC_AGENT_AUDITED`: 44문단
  - `SEMIAUTOMATIC_USER_AGENT_APPROVED`: 16문단
- 검토 대기: 0문단
- 미처리: 80문단
- 다음 유료 생산 작업: 원천 manifest 순서의 다음 미처리 지문 3개

이번 기준선 복귀 자체에는 API 호출도, 기존 골드 수정도 없다.
