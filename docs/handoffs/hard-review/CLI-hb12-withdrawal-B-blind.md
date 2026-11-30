# CLI-hb12 — 청약 철회 방식 B 손 시범 단독 블라인드 (2026-11-30, 웹 작성)

- 근거: Ghootae 11-30 13:33 "청약 철회 지문(법)에 B 방식으로 손 시범을 만들어 채점기를 돌리자. 나도 따로 검토." 문제 = docs/handoffs/hard-review/TRIAL-withdrawal-B.md.
- 채점기는 보조(hb11: 실제 수능 문제에 0.13점). 같은 회차에 법 기출 기준 둘과 예전 청약 문항 둘을 넣어 상대 비교만 한다. 주 판정은 Ghootae 검토.
- **추정 비용: 0원** (codex 크레딧 5문항 × 8회 = 40회).

CLI에 붙여 넣을 한 줄:

```
docs/handoffs/hard-review/CLI-hb12-withdrawal-B-blind.md 를 읽고 코드 블록 안의 지시를 그대로 실행해
```

---

```
[지시] hb12: 청약 철회 방식 B 시범 단독 블라인드. 유료 API 없음. 판정 기준은 아래에 미리 적혀 있다. 고치지 마라.
이 지시문을 붙여 넣는 것이 스크립트 작성, codex 실행, 커밋·푸시의 승인이다.

약어: SP = docs/experiments/set-pattern-2026-11-18, HB10 = $SP/hb10, HR = docs/handoffs/hard-review, OUT = $SP/hb12

0. 전제: git log 에 3eec8b0f(hb11). $HR/TRIAL-withdrawal-B.md, $HB10/make_blind.py, $HB10/aggregate.py 가 있다. 지문 docs/experiments/deep-item-v5-2026-11-18/passages/gen32-T3-2/passage.txt 가 있다. 없으면 멈추고 보고.
   checkout / stash / restore / reset / force push 금지. 남의 미커밋 파일은 커밋에 넣지 않는다.

1. 문항 5개:
   - WD-B: $HR/TRIAL-withdrawal-B.md 의 "## 문항 (부정 발문)" 아래 발문·〈보기〉·선지·정답 ④ (다음 "---" 전까지). 지문 = 위 passage.txt 원문. 〈보기〉의 갑·을·병 세 줄은 줄바꿈을 살린다. 글자 그대로 옮긴다(** 와 "[3점]" 만 hb10 과 같은 방식으로 뺀다). 원문과 글자 단위 대조 "일치"를 보고서에 적는다.
   - K-top-gongsi12: $SP/case-check/a-recheck 의 같은 키 문항(단독 2.000)
   - K-mid-K21 과징금: 같은 폴더 같은 키 문항(단독 1.000)
   - CW-A-case: $SP/o5 의 같은 키 문항(같은 지문 예전 생성 사례, 1.000)
   - CW-B-case: $SP/o5 의 같은 키 문항(1.000)

2. 블라인드: $HB10/make_blind.py 를 $OUT/make_blind.py 로 복사해 문항 목록만 바꾼다. 풀이지 머리말·CODEX-PROMPT·run_eval.sh 문안은 한 글자도 바꾸지 않는다. 폴더 W01~W05, random.seed(20261412). 키는 $OUT/KEY.* 에만. 출처 낱말 grep 0.
   W01 먼저 8회 → 4개 이상 비면 멈추고 보고 → 나머지.

3. 집계: $HB10/aggregate.py 복사 → $OUT/aggregate-out.md. 문항별 평균·같음/중/아님·정답 일치·결함 표시·평가 이유 전부, 앞 점수와 나란히.

4. 미리 정한 판정 (WD-B)
   - 바닥: '수능 아님' 4/8 이상 또는 정답 일치 4/8 미만 → "미달(바닥)". ㉳ 4/8 이상이면 함께 표시.
   - 그 밖: ≥ 1.5 → "기준 위(공시 쪽)" / 1.25 초과 1.5 미만 → "경계" / 1.25 이하 → "기준 아래(과징금·예전 청약 쪽)".
   - 함께 적기: WD-B − 예전 청약 두 문항 평균. 고른 답이 ④ 가 아닌 회차는 번호와 이유. "방문판매"·"유인"·"광고"·"반환 비용"·"기산"·"서면"을 짚은 평가 이유를 모아 적는다. ㉲·㉯ 가 나온 회차 수와 짚은 선지 번호. 기준 문항(공시·과징금)이 앞 점수와 0.5 넘게 다르면 "채점기 흔들림".

5. 보고서 $SP/REPORT-hb12.md(측정만) + REPORT-hb12-human.md(쉬운 말, 맨 위 판정 문구, WD-B 평가 이유 대표 3개 이상 원문 인용).

6. 커밋·푸시(목록을 먼저 보여 준다): $HR/ (이 폴더의 새·바뀐 md), $OUT/, $SP/REPORT-hb12*.md.
   메시지: "고난도 보기: 청약 철회 방식 B(닮은 짝 가르기) 손 시범 + 단독 블라인드 (hb12)"
   push(force 금지). 거부되면 fetch 후 merge 하고 다시 push, 보고.

7. 보고하고 멈춘다: 문항별 점수표, 판정 문구, WD-B − 예전 청약 평균, git log -1 --oneline, 푸시 결과.
```
