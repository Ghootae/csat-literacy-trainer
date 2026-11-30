# CLI-hb16 — 공시 12번 쌍둥이 3판(을 = 신문사 기자) 단독 블라인드 (2026-11-30, 웹 작성)

- 근거: Ghootae 11-30 21:17 카드 "3판: 을을 기자로". 문항 = docs/handoffs/strategy/twin-gongsi12/STEP5-item-v3.md. 지문은 1·2판과 같음(STEP4-passage.md).
- 바꾼 점: 2판(1.63)은 직함 분류가 공짜였다. 3판은 을을 신문사 기자로 바꿔 "언론사 임직원 = 공직자등" 분류가 정답에 필요하게 했다.
- 채점기는 보조, 주 판정은 Ghootae 검토.
- **추정 비용: 0원** (codex 크레딧 4문항 × 8회 = 32회).

CLI에 붙여 넣을 한 줄:

```
docs/handoffs/strategy/twin-gongsi12/CLI-hb16-twin-v3-blind.md 를 읽고 코드 블록 안의 지시를 그대로 실행해
```

---

```
[지시] hb16: 공시 12번 쌍둥이 3판 단독 블라인드. 유료 API 없음. 판정 기준은 아래에 미리 적혀 있다. 고치지 마라.
이 지시문을 붙여 넣는 것이 스크립트 작성, codex 실행, 커밋·푸시의 승인이다.

약어: SP = docs/experiments/set-pattern-2026-11-18, HB15 = $SP/hb15, TW = docs/handoffs/strategy/twin-gongsi12, OUT = $SP/hb16

0. 전제: git log 에 hb15 커밋. $TW/STEP5-item-v3.md, $HB15/make_blind.py, $HB15/aggregate.py 가 있다. 없으면 멈추고 보고.
   checkout / stash / restore / reset / force push 금지. 남의 미커밋 파일은 커밋에 넣지 않는다.

1. 문항 4개:
   - TW3-cheongtak: 지문 = hb15 TW2 와 같은 지문. 문항 = $TW/STEP5-item-v3.md 의 "## 문항 (3점)" 아래 발문·〈보기〉·선지 ①~⑤ ("**정답 ⑤**" 줄 전까지), hb15 twin() 과 같은 방식(파일 인자만 바꿈). 정답 ⑤.
   - TW2-cheongtak: hb15 와 같은 문항(2판, 1.625)
   - K-top-gongsi12: hb15 와 같은 문항(원본, 2.000)
   - CW-A-case: hb15 와 같은 문항(1.000)

2. 블라인드: $HB15/make_blind.py 를 $OUT/make_blind.py 로 복사해 문항 목록만 바꾼다. 풀이지 머리말·CODEX-PROMPT·run_eval.sh 문안은 한 글자도 바꾸지 않는다. 폴더 V01~V04, random.seed(20261416). 키는 $OUT/KEY.* 에만. 출처 낱말 grep 은 hb15 와 같은 목록(원본 지문 본문의 "공시"는 예외로 적는다).
   TW3 가 들어간 폴더 먼저 8회 → 4개 이상 비면 멈추고 보고 → 나머지.

3. 집계: $HB15/aggregate.py 복사 → $OUT/aggregate-out.md. 문항별 평균·같음/중/아님·정답 일치·결함 표시·평가 이유 전부, 앞 점수와 나란히.

4. 미리 정한 판정 (TW3-cheongtak)
   - 바닥: '수능 아님' 4/8 이상 또는 정답 일치 4/8 미만 → "미달(바닥)". ㉳ 4/8 이상이면 함께 표시.
   - 그 밖 (G = 이번 회차 K-top-gongsi12 평균, T2 = 이번 회차 TW2-cheongtak 평균):
     TW3 ≥ 1.5 이고 G − TW3 ≤ 0.4 → "쌍둥이 성공(원본 수준)". 이때 TW3 − T2 ≥ 0.25 이면 "3판이 2판보다 나음", |TW3 − T2| < 0.25 이면 "2판과 비슷", TW3 − T2 ≤ −0.25 이면 "2판보다 못함"을 함께 적는다.
     TW3 ≥ 1.5 이고 G − TW3 > 0.4 → "기준 위, 원본과 차이 큼"
     1.25 < TW3 < 1.5 → "경계"
     TW3 ≤ 1.25 → "기준 아래"
   - 함께 적기: G − TW3, TW3 − T2. "한 문장"·"한 규정"·"바로"·"직접"·"대입" 계열 회차 수와 원문. "언론"·"기자"·"민간"·"공직자등"·"분류"·"과태료"·"형사"를 짚은 평가 이유 모음. 고른 답이 ⑤ 가 아닌 회차는 번호와 이유. ㉳ 가 나오면 이유 전부. 기준 문항 셋 중 앞 점수와 0.5 넘게 다른 것이 있으면 "채점기 흔들림".

5. 보고서 $SP/REPORT-hb16.md(측정만) + REPORT-hb16-human.md(쉬운 말, 맨 위 판정 문구, TW3 평가 이유 대표 3개 이상 원문 인용).

6. 커밋·푸시(목록을 먼저 보여 준다): $TW/ (이 폴더의 새·바뀐 md), $OUT/, $SP/REPORT-hb16*.md, docs/handoffs/ROADMAP-generation.md 가 바뀌어 있으면 그것도.
   메시지: "고난도 보기: 공시 12번 쌍둥이 3판(직함 분류 단계 추가) + 단독 블라인드 (hb16)"
   push(force 금지). 거부되면 fetch 후 merge 하고 다시 push, 보고.

7. 보고하고 멈춘다: 문항별 점수표, 판정 문구, G − TW3, TW3 − T2, git log -1 --oneline, 푸시 결과.
```
