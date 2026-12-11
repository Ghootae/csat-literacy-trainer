# CLI: 남은 미커밋 286개 정리 (2026-12-11 저녁 7시 반, 웹 작성) — API 비용 없음

```
[지시] 남은 미커밋 파일 286개를 아래 규칙으로 정리하고 커밋·푸시한다. API 호출 없음.
checkout / stash / restore / reset / clean 금지. 파일은 지우지 않는다. 커밋 전마다 git status 로 대상만 들어갔는지 확인.

1. 커밋 A "docs: jt25 지시문·사례 파일, 그래프 설계 초안, 로드맵"
   - docs/handoffs/ROADMAP-generation.md, docs/handoffs/CLI-ignore-oct-experiments.md, docs/handoffs/CLI-leftover-286.md,
     docs/handoffs/strategy/twin-gen/CLI-jt25-new-gichul-cycle-v1.md, docs/handoffs/strategy/twin-gen/graph/DESIGN-graph-cells-cycle-v0.md,
     docs/experiments/set-pattern-2026-11-18 의 새 파일 3개(cycle/cases/S10.json·L13.json·P8.json 일 것 — 다르면 이름을 보고하고 그 셋만 넣지 말고 멈춤).
   - 커밋 전 grep: ROADMAP 에 "12-11 오후 7시" 줄, cases/P8.json 에 "cycle-P8".
2. 커밋 B "chore: 9월 시험 종합 문서" — docs/experiments/TEST-SYNTHESIS-2026-09-09.md 하나.
3. 10월 폴더 9개(examiner-strategy-2026-10-23, relation-classify-2026-10-19, choice-link-2026-10-22, analysis-gold-calibration-2026-10-20, analysis-gold-ui-2026-10-21, analysis-gold-calibration-2-2026-10-21, student-fingerprint-2026-10-21, passage-gen-pilot-2026-11-13, choice-link-end-explanation-compare-2026-10-23)의 새 파일 278개:
   - 폴더마다 새 파일 합계 크기를 잰다.
   - 폴더 합계가 5MB 이하이고 10MB 넘는 파일이 없으면 → 커밋(이미 같은 폴더의 형제 파일이 추적 중이므로 폴더를 온전하게 맞춤). 커밋 C "chore: 10월 실험 폴더의 남은 산출물" 하나로 묶는다.
   - 넘는 폴더는 커밋하지 않고, 그 폴더의 새 파일 경로를 .gitignore 끝 "# 10월 실험 남은 산출물(Mac에만)" 아래에 한 줄씩 적는다(폴더 통째 무시 금지 — 추적 파일이 있으므로). 커밋 D "chore: 큰 10월 산출물은 Mac에만".
4. git push. 끝에 git status --porcelain 줄 수를 보고(목표 0).
5. 보고(쉬운 말): 커밋 해시와 묶음별 파일 수, 폴더별 크기와 커밋/무시 갈림, 남은 줄 수.
```

## 쉬운 설명
**무엇을:** 남은 286개를 세 갈래로 나눠요. 이번 작업 문서 8개는 바로 커밋, 9월 문서 1개도 커밋, 10월 폴더 9곳의 새 파일 278개는 크기를 보고 정해요.
**왜:** 그 10월 폴더들은 이미 파일 일부가 git에 올라가 있어요. 그래서 폴더째 무시할 수 없어요. 작으면 형제 파일과 같이 올려 폴더를 온전하게 맞추고, 크면 이름을 하나씩 적어 무시해요.
**비용:** API 비용 없음.
