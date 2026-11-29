# CLI-hb7 — 혈액 응고 플라스틱형 비교 선지 긍정 발문판 단독 블라인드 (2026-11-30, 웹 작성)

- 근거: hb6(0f3643ea). 기출 긍정 발문이 2.00/1.88(오답이 〈보기〉 배정만 틀림)과 1.25/1.25(오답이 원리 문장을 틀림)로 갈림. 같은 구조로 만든 문제 = docs/handoffs/hard-review/TRIAL-blood-cmp-pos.md.
- **추정 비용: 0원** (codex 크레딧 5문항 × 8회 = 40회).

CLI에 붙여 넣을 한 줄:

```
docs/handoffs/hard-review/CLI-hb7-blood-cmp-blind.md 를 읽고 코드 블록 안의 지시를 그대로 실행해
```

---

```
[지시] hb7: 혈액 응고 비교 선지 긍정 발문판 단독 블라인드. 유료 API 없음. 판정 기준은 아래에 미리 적혀 있다. 고치지 마라.
이 지시문을 붙여 넣는 것이 스크립트 작성, codex 실행, 커밋·푸시의 승인이다.

약어: SP = docs/experiments/set-pattern-2026-11-18, HB6 = $SP/hb6, HR = docs/handoffs/hard-review, OUT = $SP/hb7

0. 전제: git log 에 0f3643ea(hb6). $HR/TRIAL-blood-cmp-pos.md, $HB6/make_blind.py, $HB6/aggregate.py 가 있다. 없으면 멈추고 보고.
   checkout / stash / restore / reset / force push 금지. 남의 미커밋 파일은 커밋에 넣지 않는다.

1. 문항 5개:
   - HB-blood-cmp: 새 시범. 지문 = 혈액 응고(gen31-T1-1) 원문(hb6 P01 과 같은 지문). 발문·〈보기〉·선지·정답 ③ 은 $HR/TRIAL-blood-cmp-pos.md 의 첫 "---" 와 둘째 "---" 사이에서 글자 그대로 옮긴다(** 와 "[3점]" 만 앞과 같은 방식으로 뺀다). 원문과 글자 단위 대조 "일치"를 보고서에 적는다.
   - G-플라스틱: hb6 P03 과 같은 문항(2.000)
   - G-블록체인: hb6 P06 과 같은 문항(1.250)
   - HB-blood-obs: hb6 P01 과 같은 문항(1.125/1.000)
   - HB-trial: hb5 N02 와 같은 문항(혈액 부정 발문판, 다섯 번 평균 1.775)

2. 블라인드: $HB6/make_blind.py 를 $OUT/make_blind.py 로 복사해 문항 목록만 바꾼다. 풀이지 머리말·CODEX-PROMPT·run_eval.sh 문안은 한 글자도 바꾸지 않는다. 폴더 Q01~Q05, random.seed(20261407). 키는 $OUT/KEY.* 에만. 출처 낱말 grep 0.
   Q01 먼저 8회 → 4개 이상 비면 멈추고 보고 → 나머지.

3. 집계: $HB6/aggregate.py 복사 → $OUT/aggregate-out.md. 문항별 평균·같음/중/아님·정답 일치·결함 표시·평가 이유 전부, 앞 점수와 나란히.

4. 미리 정한 판정(HB-blood-cmp)
   - 바닥: '수능 아님' 4/8 이상 또는 정답 일치 4/8 미만 → "미달(바닥)". ㉳ 4/8 이상이면 함께 표시.
   - 그 밖: ≥ 1.5 이고 ㉯ ≤ 2/8 → "기출 상위 구조 재현됨" / ≥ 1.5 이고 ㉯ > 2/8 → "점수는 됨, ㉯ 남음" / 1.25 초과 1.5 미만 → "앞 판보다 나음" / 1.25 이하 → "효과 없음".
   - 함께 적기: ㉯ 수(HB-blood-cmp vs HB-blood-obs vs G-플라스틱). 평가 이유에서 선지 번호를 짚어 "〈보기〉 없이"·"지문만으로"·"배제"가 나온 회차 수와 짚힌 번호. G-플라스틱·G-블록체인·HB-trial 이 앞 점수와 0.5 넘게 다르면 "채점기 흔들림". HB-trial 여섯 번 평균.

5. 보고서 $SP/REPORT-hb7.md(측정만) + REPORT-hb7-human.md(쉬운 말, 맨 위 판정 문구, HB-blood-cmp 평가 이유 대표 3개 이상 원문 인용).

6. 커밋·푸시(목록을 먼저 보여 준다): $HR/ (이 폴더의 새·바뀐 md), $OUT/, $SP/REPORT-hb7*.md.
   메시지: "고난도 보기: 혈액 비교 선지 긍정 발문판(배정만 뒤바꿈) + 단독 블라인드 (hb7)"
   push(force 금지). 거부되면 fetch 후 merge 하고 다시 push, 보고.

7. 보고하고 멈춘다: 문항별 점수표, 판정 문구, ㉯ 비교, HB-trial 여섯 번 평균, 채점기 흔들림 여부, git log -1 --oneline, 푸시 결과.
```
