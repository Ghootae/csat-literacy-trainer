# CLI-hb3 — 수돗물 시범 고친 판 단독 블라인드 (2026-11-30, 웹 작성)

- 근거: hb2(5e19ff90) 수돗물 시범 1.000, 결함 ㉯ 8/8(오답이 〈보기〉 없이 지워짐). 리포트 추천 "A(②·⑤ 손질)+B(규칙 보강)". 고친 문제 = docs/handoffs/hard-review/TRIAL-water-chainA-pos-v2.md, 새 규칙 CH10 = RULES-chain-draft.md.
- **추정 비용: 0원** (codex 크레딧 5문항 × 8회 = 40회).

CLI에 붙여 넣을 한 줄:

```
docs/handoffs/hard-review/CLI-hb3-water-fix-blind.md 를 읽고 코드 블록 안의 지시를 그대로 실행해
```

---

```
[지시] hb3: 수돗물 시범 고친 판 단독 블라인드. 유료 API 없음. 판정 기준은 아래에 미리 적혀 있다. 고치지 마라.
이 지시문을 붙여 넣는 것이 스크립트 작성, codex 실행, 커밋·푸시의 승인이다.

약어: SP = docs/experiments/set-pattern-2026-11-18, HB2 = $SP/hb2, HR = docs/handoffs/hard-review, OUT = $SP/hb3

0. 전제: git log 에 5e19ff90(hb2). $HR/TRIAL-water-chainA-pos-v2.md, $HB2/make_blind.py, $HB2/aggregate.py 가 있다. 없으면 멈추고 보고.
   checkout / stash / restore / reset / force push 금지. 남의 미커밋 파일은 커밋에 넣지 않는다.

1. 문항 5개:
   - HB-water2: 고친 판. 지문 = 수돗물 소독(gen31-T2-1) 원문. 발문·〈보기〉·선지·정답 ③ 은 $HR/TRIAL-water-chainA-pos-v2.md 의 첫 "---" 와 둘째 "---" 사이에서 글자 그대로 옮긴다(** 와 "[3점]" 만 hb2 와 같은 방식으로 뺀다). 원문과 글자 단위 대조 "일치"를 보고서에 적는다.
   - HB-water: hb2 J04 와 같은 문항(앞 판, 1.000) — 대조
   - TW-B-exp2: hb2 J01 과 같은 문항(1.000)
   - HB-trial: hb2 J03 과 같은 문항(혈액 시범, hb1 1.875 / hb2 1.500) — 세 번째 채점
   - KT-약물: hb2 J02 와 같은 문항(2.000)

2. 블라인드: $HB2/make_blind.py 를 $OUT/make_blind.py 로 복사해 문항 목록만 바꾼다. 풀이지 머리말·CODEX-PROMPT·run_eval.sh 문안은 한 글자도 바꾸지 않는다. 폴더 K01~K05, random.seed(20261403). 키는 $OUT/KEY.* 에만. 출처 낱말 grep 0.
   K01 먼저 8회 → 4개 이상 비면 멈추고 보고 → 나머지.

3. 집계: $HB2/aggregate.py 복사 → $OUT/aggregate-out.md. 문항별 평균·같음/중/아님·정답 일치·결함 표시·평가 이유 전부, 앞 점수(hb1/hb2)와 나란히.

4. 미리 정한 판정(HB-water2)
   - 바닥: '수능 아님' 4/8 이상 또는 정답 일치 4/8 미만 → "미달(바닥)". ㉳ 4/8 이상이면 함께 표시.
   - 그 밖: ≥ 1.5 → "재현됨(상위권 쪽)" / ≥ 1.25 → "앞 판보다 나음" / 그 밖 "효과 없음".
   - 함께 적기: ㉯ 표시 수(HB-water2 vs HB-water). HB-trial 은 hb1·hb2·hb3 세 번 평균. 약물이 2.000 에서 0.5 넘게 다르면 "채점기 흔들림". 평가 이유에서 선지 번호를 짚어 "〈보기〉 없이"·"지문만으로"·"배제"가 나온 회차 수와 짚힌 번호.

5. 보고서 $SP/REPORT-hb3.md(측정만) + REPORT-hb3-human.md(쉬운 말, 맨 위 판정 문구, HB-water2 평가 이유 대표 3개 이상 원문 인용).

6. 커밋·푸시(목록을 먼저 보여 준다): $HR/ (이 폴더의 새·바뀐 md), $OUT/, $SP/REPORT-hb3*.md.
   메시지: "고난도 보기: 수돗물 시범 고친 판(오답도 보기 조건 필요) + 단독 블라인드 (hb3)"
   push(force 금지). 거부되면 fetch 후 merge 하고 다시 push, 보고.

7. 보고하고 멈춘다: 문항별 점수표, 판정 문구, ㉯ 비교, 혈액 시범 세 번 평균, 채점기 흔들림 여부, git log -1 --oneline, 푸시 결과.
```
