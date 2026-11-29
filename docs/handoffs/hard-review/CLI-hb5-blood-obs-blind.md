# CLI-hb5 — 혈액 응고 관찰형 〈보기〉 긍정 발문판 단독 블라인드 (2026-11-30, 웹 작성)

- 근거: hb4(3acbbd7a) 혈액 긍정판 1.250. 기출 긍정 발문 11문항 분석(ANALYSIS-positive-stem-options.md) → 〈보기〉가 원인 대신 관찰을 주게 다시 만든 문제 = docs/handoffs/hard-review/TRIAL-blood-obs-pos.md. Ghootae 11-30 02:33 "오케이".
- **추정 비용: 0원** (codex 크레딧 5문항 × 8회 = 40회).

CLI에 붙여 넣을 한 줄:

```
docs/handoffs/hard-review/CLI-hb5-blood-obs-blind.md 를 읽고 코드 블록 안의 지시를 그대로 실행해
```

---

```
[지시] hb5: 혈액 응고 관찰형 〈보기〉 긍정 발문판 단독 블라인드. 유료 API 없음. 판정 기준은 아래에 미리 적혀 있다. 고치지 마라.
이 지시문을 붙여 넣는 것이 스크립트 작성, codex 실행, 커밋·푸시의 승인이다.

약어: SP = docs/experiments/set-pattern-2026-11-18, HB4 = $SP/hb4, HR = docs/handoffs/hard-review, OUT = $SP/hb5

0. 전제: git log 에 3acbbd7a(hb4). $HR/TRIAL-blood-obs-pos.md, $HB4/make_blind.py, $HB4/aggregate.py 가 있다. 없으면 멈추고 보고.
   checkout / stash / restore / reset / force push 금지. 남의 미커밋 파일은 커밋에 넣지 않는다.

1. 문항 5개:
   - HB-blood-obs: 새 시범. 지문 = 혈액 응고(gen31-T1-1) 원문(hb4 M02 와 같은 지문). 발문·〈보기〉·선지·정답 ③ 은 $HR/TRIAL-blood-obs-pos.md 의 첫 "---" 와 둘째 "---" 사이에서 글자 그대로 옮긴다(** 와 "[3점]" 만 hb4 와 같은 방식으로 뺀다). 〈보기〉의 ㉮·㉯·㉰ 관찰 세 줄은 줄바꿈을 살린다. 원문과 글자 단위 대조 "일치"를 보고서에 적는다.
   - HB-blood-pos: hb4 M02 와 같은 문항(앞 판, 1.250) — 대조
   - BL-B-exp: hb4 M01 과 같은 문항(같은 지문 지금 긍정 문제, 1.500/1.625/1.625)
   - HB-trial: hb4 M03 과 같은 문항(혈액 부정 발문판, 네 번 평균 1.750)
   - KT-약물: hb4 M04 와 같은 문항(2.000/1.875)

2. 블라인드: $HB4/make_blind.py 를 $OUT/make_blind.py 로 복사해 문항 목록만 바꾼다. 풀이지 머리말·CODEX-PROMPT·run_eval.sh 문안은 한 글자도 바꾸지 않는다. 폴더 N01~N05, random.seed(20261405). 키는 $OUT/KEY.* 에만. 출처 낱말 grep 0.
   N01 먼저 8회 → 4개 이상 비면 멈추고 보고 → 나머지.

3. 집계: $HB4/aggregate.py 복사 → $OUT/aggregate-out.md. 문항별 평균·같음/중/아님·정답 일치·결함 표시·평가 이유 전부, 앞 점수(hb1~hb4/o5)와 나란히.

4. 미리 정한 판정(HB-blood-obs)
   - 바닥: '수능 아님' 4/8 이상 또는 정답 일치 4/8 미만 → "미달(바닥)". ㉳ 4/8 이상이면 함께 표시.
   - 그 밖: ≥ 1.5 → "관찰형 〈보기〉로 긍정 발문도 됨" / 1.25 초과 1.5 미만 → "앞 판보다 나음" / 1.25 이하 → "효과 없음".
   - 함께 적기: HB-blood-obs − BL-B-exp, HB-blood-obs − HB-blood-pos. 결함 ㉯ 수 비교(HB-blood-obs vs HB-blood-pos). HB-trial 다섯 번 평균. 약물이 2.000 에서 0.5 넘게 다르면 "채점기 흔들림". 평가 이유에서 선지 번호를 짚어 "〈보기〉 없이"·"지문만으로"·"배제"가 나온 회차 수와 짚힌 번호. 평가 이유에 "대응"·"추론"·"역추론"·"관찰" 같은 말이 나온 회차 수(HB-blood-obs).

5. 보고서 $SP/REPORT-hb5.md(측정만) + REPORT-hb5-human.md(쉬운 말, 맨 위 판정 문구, HB-blood-obs 평가 이유 대표 3개 이상 원문 인용).

6. 커밋·푸시(목록을 먼저 보여 준다): $HR/ (이 폴더의 새·바뀐 md), $OUT/, $SP/REPORT-hb5*.md.
   메시지: "고난도 보기: 혈액 관찰형 보기 긍정 발문판 + 단독 블라인드 (hb5)"
   push(force 금지). 거부되면 fetch 후 merge 하고 다시 push, 보고.

7. 보고하고 멈춘다: 문항별 점수표, 판정 문구, BL-B-exp·앞 판 대비 차, ㉯ 비교, 혈액 부정판 다섯 번 평균, 채점기 흔들림 여부, git log -1 --oneline, 푸시 결과.
```
