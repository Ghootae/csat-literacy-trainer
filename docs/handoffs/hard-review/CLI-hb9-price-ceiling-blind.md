# CLI-hb9 — 세 번째 지문(가격 상한제) 부정·긍정 시범 단독 블라인드 (2026-11-30, 웹 작성)

- 근거: Ghootae 11-30 10:15 카드 "세 번째 지문 손 시범 먼저". hb8(619a7289)까지 성공은 혈액 응고 지문뿐. 문제 = docs/handoffs/hard-review/TRIAL-price-ceiling.md.
- **추정 비용: 0원** (codex 크레딧 5문항 × 8회 = 40회).

CLI에 붙여 넣을 한 줄:

```
docs/handoffs/hard-review/CLI-hb9-price-ceiling-blind.md 를 읽고 코드 블록 안의 지시를 그대로 실행해
```

---

```
[지시] hb9: 가격 상한제 시범 2문항 단독 블라인드. 유료 API 없음. 판정 기준은 아래에 미리 적혀 있다. 고치지 마라.
이 지시문을 붙여 넣는 것이 스크립트 작성, codex 실행, 커밋·푸시의 승인이다.

약어: SP = docs/experiments/set-pattern-2026-11-18, HB8 = $SP/hb8, HR = docs/handoffs/hard-review, OUT = $SP/hb9

0. 전제: git log 에 619a7289(hb8). $HR/TRIAL-price-ceiling.md, $HB8/make_blind.py, $HB8/aggregate.py 가 있다. 지문 docs/experiments/deep-item-v5-2026-11-18/passages/gen32-o4-T5-1/passage.txt 가 있다. 없으면 멈추고 보고.
   checkout / stash / restore / reset / force push 금지. 남의 미커밋 파일은 커밋에 넣지 않는다.

1. 문항 5개:
   - PC-neg: $HR/TRIAL-price-ceiling.md 의 "## 문항 A" 아래 발문·〈보기〉·선지·정답 ⑤ (다음 "---" 전까지).
   - PC-pos: 같은 파일 "## 문항 B" 아래 발문·〈보기〉·선지·정답 ③.
     지문 = 위 passage.txt 원문. 〈보기〉의 A·B·C 세 줄은 줄바꿈을 살린다. 두 문항 모두 글자 그대로 옮긴다(** 와 "[3점]" 만 앞과 같은 방식으로 뺀다). 원문과 글자 단위 대조 "일치"를 보고서에 적는다.
   - T5-B-V2: 같은 지문의 지금 생성 긍정 문제. docs/experiments/deep-item-v5-2026-11-18/out-o4/gen32-o4-T5-1-B/leakfix/items-leakfix.json 의 V2(o4 묶음 블라인드 2.00) — o4/make_blind.py 가 읽은 방식 그대로. 〈보기〉가 표 그림이면 o4 때와 같은 읽기 판을 쓴다. 정답 ②.
   - HB-blood-cmp2: hb8 R04 와 같은 문항(1.625)
   - HB-trial: hb7 Q05 와 같은 문항(혈액 부정판, 여섯 번 평균 1.812)

2. 블라인드: $HB8/make_blind.py 를 $OUT/make_blind.py 로 복사해 문항 목록만 바꾼다. 풀이지 머리말·CODEX-PROMPT·run_eval.sh 문안은 한 글자도 바꾸지 않는다. 폴더 S01~S05, random.seed(20261409). 키는 $OUT/KEY.* 에만. 출처 낱말 grep 0.
   S01 먼저 8회 → 4개 이상 비면 멈추고 보고 → 나머지.

3. 집계: $HB8/aggregate.py 복사 → $OUT/aggregate-out.md. 문항별 평균·같음/중/아님·정답 일치·결함 표시·평가 이유 전부, 앞 점수와 나란히(T5-B-V2 는 o4 묶음 점수 2.00 을 "묶음" 이라고 표시해 나란히).

4. 미리 정한 판정 (PC-neg, PC-pos 각각)
   - 바닥: '수능 아님' 4/8 이상 또는 정답 일치 4/8 미만 → "미달(바닥)". ㉳ 4/8 이상이면 함께 표시.
   - 그 밖: ≥ 1.5 이고 ㉯ ≤ 2/8 → "재현됨" / ≥ 1.5 이고 ㉯ > 2/8 → "점수는 됨, ㉯ 남음" / 1.25 초과 1.5 미만 → "경계" / 1.25 이하 → "안 됨".
   - 함께 적기: PC-pos − T5-B-V2(단독). 선지 번호를 짚어 "〈보기〉 없이"·"지문만으로"·"배제"가 나온 회차 수와 짚힌 번호. "반복"·"같은 ~를 묻"·"폭이 좁"·"단순" 계열이 나온 회차 수. 정답 시비(㉳)나 "하락률"·"거래량"을 짚은 평가 이유는 전부 따로 모아 적는다. HB-blood-cmp2·HB-trial 이 앞 점수와 0.5 넘게 다르면 "채점기 흔들림".

5. 보고서 $SP/REPORT-hb9.md(측정만) + REPORT-hb9-human.md(쉬운 말, 맨 위 판정 문구 두 개, 새 문항 각각 평가 이유 대표 3개 이상 원문 인용).

6. 커밋·푸시(목록을 먼저 보여 준다): $HR/ (이 폴더의 새·바뀐 md), $OUT/, $SP/REPORT-hb9*.md.
   메시지: "고난도 보기: 세 번째 지문(가격 상한제) 부정·긍정 시범 + 단독 블라인드 (hb9)"
   push(force 금지). 거부되면 fetch 후 merge 하고 다시 push, 보고.

7. 보고하고 멈춘다: 문항별 점수표, 판정 문구 두 개, PC-pos − T5-B-V2, git log -1 --oneline, 푸시 결과.
```
