# CLI-hb13 — 청약 철회 방식 B 2판 단독 블라인드 (2026-11-30, 웹 작성)

- 근거: Ghootae 11-30 13:55 "여기까지 해보고, 개선이 안 되더라도 멈춰도 상관없음." 문제 = docs/handoffs/hard-review/TRIAL-withdrawal-B2.md.
- 바꾼 점: 1판(WD-B 1.375)은 "누가 어느 쪽인가"가 〈보기〉 겉에서 바로 보였다. 2판은 같은 날·같은 판매원·같은 의자의 두 사람을 신청 과정으로만 가르게 했다.
- 채점기는 보조, 주 판정은 Ghootae 검토.
- **추정 비용: 0원** (codex 크레딧 4문항 × 8회 = 32회).

CLI에 붙여 넣을 한 줄:

```
docs/handoffs/hard-review/CLI-hb13-withdrawal-B2-blind.md 를 읽고 코드 블록 안의 지시를 그대로 실행해
```

---

```
[지시] hb13: 청약 철회 방식 B 2판 단독 블라인드. 유료 API 없음. 판정 기준은 아래에 미리 적혀 있다. 고치지 마라.
이 지시문을 붙여 넣는 것이 스크립트 작성, codex 실행, 커밋·푸시의 승인이다.

약어: SP = docs/experiments/set-pattern-2026-11-18, HB12 = $SP/hb12, HR = docs/handoffs/hard-review, OUT = $SP/hb13

0. 전제: git log 에 cfa26696(hb12). $HR/TRIAL-withdrawal-B2.md, $HB12/make_blind.py, $HB12/aggregate.py 가 있다. 없으면 멈추고 보고.
   checkout / stash / restore / reset / force push 금지. 남의 미커밋 파일은 커밋에 넣지 않는다.

1. 문항 4개:
   - WD-B2: $HR/TRIAL-withdrawal-B2.md 의 "## 문항 (부정 발문)" 아래 발문·〈보기〉·선지·정답 ④ (다음 "---" 전까지). 지문 = 같은 파일 "## 지문" 절(= gen32-T3-2 passage.txt 원문; 글자 단위 대조해 "일치"를 보고서에 적는다). 〈보기〉의 네 줄은 줄바꿈을 살린다. 글자 그대로 옮긴다(** 와 "[3점]" 만 hb12 와 같은 방식으로 뺀다).
   - WD-B: hb12 의 WD-B 와 같은 문항(1.375)
   - K-top-gongsi12: hb12 와 같은 문항(1.875)
   - CW-A-case: hb12 와 같은 문항(1.000)

2. 블라인드: $HB12/make_blind.py 를 $OUT/make_blind.py 로 복사해 문항 목록만 바꾼다. 풀이지 머리말·CODEX-PROMPT·run_eval.sh 문안은 한 글자도 바꾸지 않는다. 폴더 X01~X04, random.seed(20261413). 키는 $OUT/KEY.* 에만. 출처 낱말 grep 0.
   X01 먼저 8회 → 4개 이상 비면 멈추고 보고 → 나머지.

3. 집계: $HB12/aggregate.py 복사 → $OUT/aggregate-out.md. 문항별 평균·같음/중/아님·정답 일치·결함 표시·평가 이유 전부, 앞 점수와 나란히.

4. 미리 정한 판정 (WD-B2)
   - 바닥: '수능 아님' 4/8 이상 또는 정답 일치 4/8 미만 → "미달(바닥)". ㉳ 4/8 이상이면 함께 표시.
   - 그 밖: ≥ 1.5 → "기준 위(공시 쪽)" / 1.25 초과 1.5 미만 → "경계" / 1.25 이하 → "기준 아래".
   - 함께 적기: WD-B2 − WD-B. "한 문장"·"한 규정"·"바로"·"직접" 계열 회차 수와 원문. "통신판매"·"방문판매"·"유인"·"장소"·"기산"·"7일"을 짚은 평가 이유 모음. 고른 답이 ④ 가 아닌 회차는 번호와 이유. ㉳ 가 나오면 이유 전부. 기준 문항이 앞 점수와 0.5 넘게 다르면 "채점기 흔들림".

5. 보고서 $SP/REPORT-hb13.md(측정만) + REPORT-hb13-human.md(쉬운 말, 맨 위 판정 문구, WD-B2 평가 이유 대표 3개 이상 원문 인용).

6. 커밋·푸시(목록을 먼저 보여 준다): $HR/ (이 폴더의 새·바뀐 md), $OUT/, $SP/REPORT-hb13*.md.
   메시지: "고난도 보기: 청약 철회 방식 B 2판(과정으로 배정) + 단독 블라인드 (hb13)"
   push(force 금지). 거부되면 fetch 후 merge 하고 다시 push, 보고.

7. 보고하고 멈춘다: 문항별 점수표, 판정 문구, WD-B2 − WD-B, git log -1 --oneline, 푸시 결과.
```
