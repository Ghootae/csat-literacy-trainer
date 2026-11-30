# CLI-hb10 — 가격 상한제 부정 발문 다시 만든 판 단독 블라인드 (2026-11-30, 웹 작성)

- 근거: Ghootae 11-30 11:15 "오케이"(가격 상한제 부정 발문을 규칙대로 다시). 문제 = docs/handoffs/hard-review/TRIAL-price-ceiling-neg2.md.
- **추정 비용: 0원** (codex 크레딧 4문항 × 8회 = 32회).

CLI에 붙여 넣을 한 줄:

```
docs/handoffs/hard-review/CLI-hb10-price-ceiling-neg2-blind.md 를 읽고 코드 블록 안의 지시를 그대로 실행해
```

---

```
[지시] hb10: 가격 상한제 부정 발문 새 판 단독 블라인드. 유료 API 없음. 판정 기준은 아래에 미리 적혀 있다. 고치지 마라.
이 지시문을 붙여 넣는 것이 스크립트 작성, codex 실행, 커밋·푸시의 승인이다.

약어: SP = docs/experiments/set-pattern-2026-11-18, HB9 = $SP/hb9, HR = docs/handoffs/hard-review, OUT = $SP/hb10

0. 전제: git log 에 d08fe1e8(hb9). $HR/TRIAL-price-ceiling-neg2.md, $HB9/make_blind.py, $HB9/aggregate.py 가 있다. 없으면 멈추고 보고.
   checkout / stash / restore / reset / force push 금지. 남의 미커밋 파일은 커밋에 넣지 않는다.

1. 문항 4개:
   - PC-neg2: $HR/TRIAL-price-ceiling-neg2.md 의 "## 문항 (부정 발문)" 아래 발문·〈보기〉·선지·정답 ③ (다음 "---" 전까지). 지문 = hb9 와 같은 gen32-o4-T5-1 passage.txt. 〈보기〉의 갑·을 두 줄과 "단," 줄은 줄바꿈을 살린다. 글자 그대로 옮긴다(** 와 "[3점]" 만 hb9 와 같은 방식으로 뺀다). 원문과 글자 단위 대조 "일치"를 보고서에 적는다.
   - PC-neg: hb9 의 PC-neg 와 같은 문항(1.000, 비교용)
   - T5-B-V2: hb9 의 T5-B-V2 와 같은 문항(단독 1.875)
   - HB-trial: hb9 의 HB-trial 과 같은 문항(혈액 부정판, 일곱 번 평균 1.839)

2. 블라인드: $HB9/make_blind.py 를 $OUT/make_blind.py 로 복사해 문항 목록만 바꾼다. 풀이지 머리말·CODEX-PROMPT·run_eval.sh 문안은 한 글자도 바꾸지 않는다. 폴더 U01~U04, random.seed(20261410). 키는 $OUT/KEY.* 에만. 출처 낱말 grep 0.
   U01 먼저 8회 → 4개 이상 비면 멈추고 보고 → 나머지.

3. 집계: $HB9/aggregate.py 복사 → $OUT/aggregate-out.md. 문항별 평균·같음/중/아님·정답 일치·결함 표시·평가 이유 전부, 앞 점수와 나란히.

4. 미리 정한 판정 (PC-neg2)
   - 바닥: '수능 아님' 4/8 이상 또는 정답 일치 4/8 미만 → "미달(바닥)". ㉳ 4/8 이상이면 함께 표시.
   - 그 밖: ≥ 1.5 이고 ㉲ ≤ 2/8 → "재현됨" / ≥ 1.5 이고 ㉲ > 2/8 → "점수는 됨, ㉲ 남음" / 1.25 초과 1.5 미만 → "경계" / 1.25 이하 → "안 됨".
   - 함께 적기: PC-neg2 − PC-neg. "계산"·"수학"·"산수" 계열이 나온 회차 수와 그 평가 이유 원문(계산만 시킨다는 지적 확인용). "지문 문장"·"그대로 대입"·"한 문장" 계열 회차 수. 정답 시비(㉳)나 "탄력성"·"구간"을 짚은 평가 이유는 전부 따로 모아 적는다. 고른 답이 ③ 이 아닌 회차는 고른 번호와 이유를 따로 적는다. HB-trial·T5-B-V2 가 앞 점수와 0.5 넘게 다르면 "채점기 흔들림".

5. 보고서 $SP/REPORT-hb10.md(측정만) + REPORT-hb10-human.md(쉬운 말, 맨 위 판정 문구, PC-neg2 평가 이유 대표 3개 이상 원문 인용).

6. 커밋·푸시(목록을 먼저 보여 준다): $HR/ (이 폴더의 새·바뀐 md), $OUT/, $SP/REPORT-hb10*.md.
   메시지: "고난도 보기: 가격 상한제 부정 발문 새 판(거꾸로 계산 사슬) + 단독 블라인드 (hb10)"
   push(force 금지). 거부되면 fetch 후 merge 하고 다시 push, 보고.

7. 보고하고 멈춘다: 문항별 점수표, 판정 문구, PC-neg2 − PC-neg, git log -1 --oneline, 푸시 결과.
```
