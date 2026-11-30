# CLI-hb15 — 공시 12번 쌍둥이 고친 판(⑤ 과태료, ④ 반환) 단독 블라인드 (2026-11-30, 웹 작성)

- 근거: Ghootae 11-30 20:47 카드 선택 "고친 판으로 재채점". 문항 = docs/handoffs/strategy/twin-gongsi12/STEP5-item-v2.md. 지문은 1판과 같음(STEP4-passage.md).
- 바꾼 점: 1판(1.00)은 정답 ⑤가 4문단 규정 조건을 풀어 말해 한 문장 대입으로 풀렸다. 고친 판 ⑤는 을을 틀린 제재 갈래("과태료")에 넣어, 4문단(직접 받은 기준) + 3문단(100만 원 초과 = 형사)을 이어야 틀림이 드러난다.
- 채점기는 보조, 주 판정은 Ghootae 검토.
- **추정 비용: 0원** (codex 크레딧 4문항 × 8회 = 32회).

CLI에 붙여 넣을 한 줄:

```
docs/handoffs/strategy/twin-gongsi12/CLI-hb15-twin-v2-blind.md 를 읽고 코드 블록 안의 지시를 그대로 실행해
```

---

```
[지시] hb15: 공시 12번 쌍둥이 고친 판 단독 블라인드. 유료 API 없음. 판정 기준은 아래에 미리 적혀 있다. 고치지 마라.
이 지시문을 붙여 넣는 것이 스크립트 작성, codex 실행, 커밋·푸시의 승인이다.

약어: SP = docs/experiments/set-pattern-2026-11-18, HB14 = $SP/hb14, TW = docs/handoffs/strategy/twin-gongsi12, OUT = $SP/hb15

0. 전제: git log 에 hb14 커밋. $TW/STEP5-item-v2.md, $HB14/make_blind.py, $HB14/aggregate.py 가 있다. 없으면 멈추고 보고.
   checkout / stash / restore / reset / force push 금지. 남의 미커밋 파일은 커밋에 넣지 않는다.

1. 문항 4개:
   - TW2-cheongtak: 지문 = hb14 TW-cheongtak 과 같은 지문. 문항 = $TW/STEP5-item-v2.md 의 "## 문항 (3점)" 아래 발문·〈보기〉·선지 ①~⑤ ("**정답 ⑤**" 줄 전까지), hb14 twin() 과 같은 방식으로 옮긴다(파일 경로만 바꿈). 정답 ⑤.
   - TW-cheongtak: hb14 와 같은 문항(1판, 1.000)
   - K-top-gongsi12: hb14 와 같은 문항(원본, 2.000)
   - CW-A-case: hb14 와 같은 문항(1.000)

2. 블라인드: $HB14/make_blind.py 를 $OUT/make_blind.py 로 복사해 문항 목록만 바꾼다. 풀이지 머리말·CODEX-PROMPT·run_eval.sh 문안은 한 글자도 바꾸지 않는다. 폴더 Z01~Z04, random.seed(20261415). 키는 $OUT/KEY.* 에만. 출처 낱말 grep 은 hb14 와 같은 목록(원본 지문 본문의 "공시"는 hb14 처럼 예외로 적는다).
   Z01 먼저 8회 → 4개 이상 비면 멈추고 보고 → 나머지.

3. 집계: $HB14/aggregate.py 복사 → $OUT/aggregate-out.md. 문항별 평균·같음/중/아님·정답 일치·결함 표시·평가 이유 전부, 앞 점수와 나란히.

4. 미리 정한 판정 (TW2-cheongtak)
   - 바닥: '수능 아님' 4/8 이상 또는 정답 일치 4/8 미만 → "미달(바닥)". ㉳ 4/8 이상이면 함께 표시.
   - 그 밖 (G = 이번 회차 K-top-gongsi12 평균):
     TW2 ≥ 1.5 이고 G − TW2 ≤ 0.4 → "쌍둥이 성공(원본 수준)"
     TW2 ≥ 1.5 이고 G − TW2 > 0.4 → "기준 위, 원본과 차이 큼"
     1.25 < TW2 < 1.5 → "경계"
     TW2 ≤ 1.25 → "기준 아래"
   - 함께 적기: G − TW2, TW2 − TW(같은 회차). "한 문장"·"한 규정"·"바로"·"직접" 계열 회차 수와 원문. "과태료"·"형사"·"100만"·"같은 기준"·"반환"을 짚은 평가 이유 모음. 고른 답이 ⑤ 가 아닌 회차는 번호와 이유(특히 ④ 를 고른 회차). ㉳ 가 나오면 이유 전부. 기준 문항 셋 중 앞 점수와 0.5 넘게 다른 것이 있으면 "채점기 흔들림".

5. 보고서 $SP/REPORT-hb15.md(측정만) + REPORT-hb15-human.md(쉬운 말, 맨 위 판정 문구, TW2 평가 이유 대표 3개 이상 원문 인용).

6. 커밋·푸시(목록을 먼저 보여 준다): $TW/ (이 폴더의 새·바뀐 md), $OUT/, $SP/REPORT-hb15*.md, docs/handoffs/ROADMAP-generation.md 가 바뀌어 있으면 그것도.
   메시지: "고난도 보기: 공시 12번 쌍둥이 고친 판(정답을 틀린 제재 갈래로) + 단독 블라인드 (hb15)"
   push(force 금지). 거부되면 fetch 후 merge 하고 다시 push, 보고.

7. 보고하고 멈춘다: 문항별 점수표, 판정 문구, G − TW2, TW2 − TW, git log -1 --oneline, 푸시 결과.
```
