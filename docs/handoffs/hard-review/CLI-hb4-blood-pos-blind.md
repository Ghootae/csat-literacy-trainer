# CLI-hb4 — 혈액 응고 사슬 시범 긍정 발문판 단독 블라인드 (2026-11-30, 웹 작성)

- 근거: hb3(eba9f1cb) 수돗물 고친 판 1.000 "효과 없음". 혈액 부정 발문판은 세 번 평균 1.750. 실패 원인이 발문(B형)인지 지문인지 가르려고, 혈액과 같은 〈보기〉·같은 사슬로 발문만 바꾼 문제를 채점한다. 문제 = docs/handoffs/hard-review/TRIAL-blood-chainA-pos.md.
- **추정 비용: 0원** (codex 크레딧 5문항 × 8회 = 40회).

CLI에 붙여 넣을 한 줄:

```
docs/handoffs/hard-review/CLI-hb4-blood-pos-blind.md 를 읽고 코드 블록 안의 지시를 그대로 실행해
```

---

```
[지시] hb4: 혈액 응고 사슬 시범 긍정 발문판 단독 블라인드. 유료 API 없음. 판정 기준은 아래에 미리 적혀 있다. 고치지 마라.
이 지시문을 붙여 넣는 것이 스크립트 작성, codex 실행, 커밋·푸시의 승인이다.

약어: SP = docs/experiments/set-pattern-2026-11-18, HB3 = $SP/hb3, HR = docs/handoffs/hard-review, OUT = $SP/hb4

0. 전제: git log 에 eba9f1cb(hb3). $HR/TRIAL-blood-chainA-pos.md, $HB3/make_blind.py, $HB3/aggregate.py 가 있다. 없으면 멈추고 보고.
   checkout / stash / restore / reset / force push 금지. 남의 미커밋 파일은 커밋에 넣지 않는다.

1. 문항 5개:
   - HB-blood-pos: 새 시범. 지문 = 혈액 응고(gen31-T1-1) 원문(hb1 H04 와 같은 지문). 발문·〈보기〉·선지·정답 ③ 은 $HR/TRIAL-blood-chainA-pos.md 의 첫 "---" 와 둘째 "---" 사이에서 글자 그대로 옮긴다(** 와 "[3점]" 만 hb3 과 같은 방식으로 뺀다). 원문과 글자 단위 대조 "일치"를 보고서에 적는다.
   - HB-trial: hb3 K01 과 같은 문항(혈액 부정 발문판, 1.875/1.500/1.875) — 네 번째 채점
   - BL-B-exp: hb1 H02 와 같은 문항(같은 지문의 지금 긍정 발문 문제, hb1 1.625 / o5 1.500)
   - HB-water2: hb3 K03 과 같은 문항(1.000)
   - KT-약물: hb3 K04 와 같은 문항(2.000)

2. 블라인드: $HB3/make_blind.py 를 $OUT/make_blind.py 로 복사해 문항 목록만 바꾼다. 풀이지 머리말·CODEX-PROMPT·run_eval.sh 문안은 한 글자도 바꾸지 않는다. 폴더 M01~M05, random.seed(20261404). 키는 $OUT/KEY.* 에만. 출처 낱말 grep 0.
   M01 먼저 8회 → 4개 이상 비면 멈추고 보고 → 나머지.

3. 집계: $HB3/aggregate.py 복사 → $OUT/aggregate-out.md. 문항별 평균·같음/중/아님·정답 일치·결함 표시·평가 이유 전부, 앞 점수(hb1/hb2/hb3/o5)와 나란히.

4. 미리 정한 판정(HB-blood-pos)
   - 바닥: '수능 아님' 4/8 이상 또는 정답 일치 4/8 미만 → "미달(바닥)". ㉳ 4/8 이상이면 함께 표시.
   - 그 밖: ≥ 1.5 → "긍정 발문에서도 됨(실패 원인은 지문 쪽)" / 1.25 이상 1.5 미만 → "경계" / 1.25 미만 → "긍정 발문에서 약함(발문 쪽 원인 의심)".
   - 함께 적기: HB-blood-pos 와 BL-B-exp(같은 지문·같은 발문의 지금 문제) 점수 차. HB-trial 네 번 평균. 약물이 2.000 에서 0.5 넘게 다르면 "채점기 흔들림". 평가 이유에서 선지 번호를 짚어 "〈보기〉 없이"·"지문만으로"·"배제"가 나온 회차 수와 짚힌 번호.

5. 보고서 $SP/REPORT-hb4.md(측정만) + REPORT-hb4-human.md(쉬운 말, 맨 위 판정 문구, HB-blood-pos 평가 이유 대표 3개 이상 원문 인용).

6. 커밋·푸시(목록을 먼저 보여 준다): $HR/ (이 폴더의 새·바뀐 md), $OUT/, $SP/REPORT-hb4*.md.
   메시지: "고난도 보기: 혈액 사슬 시범 긍정 발문판 + 단독 블라인드 (hb4)"
   push(force 금지). 거부되면 fetch 후 merge 하고 다시 push, 보고.

7. 보고하고 멈춘다: 문항별 점수표, 판정 문구, BL-B-exp 대비 차, 혈액 부정 발문판 네 번 평균, 채점기 흔들림 여부, git log -1 --oneline, 푸시 결과.
```
