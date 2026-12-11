# CLI-jt23b — jt23을 엄한 판단자로 다시, 판단 예시(jt21·AU17 판정)를 맥락에 넣음 (2026-12-10 오후, 웹 작성)

## 무엇을
jt23과 같은 실험(과학 1차 판 비누화를 두 갈래로 비판 → 수정)을 처음부터 다시 돌린다. 바뀌는 것은 **판단자(멈춤 조건)** 하나다.
- jt23 판단자: 쌍둥이만 보고 "모의고사에 내놓아도 되나" → 원본엔 OK 1/2, 고친 판엔 2/2를 줘 두 갈래가 1바퀴에 멈췄다(`twin-gen/jt23/VERDICT-jt23.md`).
- jt23b 판단자: 쌍둥이를 먼저 풀고, **원본과 나란히 놓고 "원본보다 못한 곳"을 적는다.** 문단·설정을 바꿔야 하는 곳(큼)이 0개일 때만 OK. 두 번 모두 OK + 정답이면 멈춘다.
- **판단 예시를 판단자 맥락에 넣는다(Ghootae 12-10 15:30: 판단 준거를 컨텍스트로, 원본은 모범 답안).** 판단자 호출마다 앞에 예시 셋을 붙인다.
  - 인문 H16(b판)·사회 L12: 원본 + 쌍둥이 + Claude의 jt21 판정 = **아님**(큰 곳 셋씩).
  - 과학 AU17 역삼투(12-07): 원본 + 쌍둥이 + Ghootae 판정 = **OK(원본 근접)**. OK 예시가 없으면 판단자가 쌍둥이엔 늘 아님을 줄 수 있어서 넣었다.
  - 판단문: `jt23b/prompts/EXAMPLES-verdicts.md`.
- **보정 = 예시에 없는 과학 S12**(jt23이 고치는 바로 그 판, 그래서 예시에서 뺌): 원본은 OK(두 번 중 한 번 이상), 1차 판은 두 번 모두 아님 + 정답, Claude가 적은 S12 핵심 흠 셋(기름 4/5 덜기, 정의 모음, 몰 과설명)을 잡은 비율 평균 0.5 이상(솔이 대조). jt23의 두 마지막 판도 참고로 보인다(멈춤 조건 아님).
- 갈래는 그대로: 딥시크만 최대 6바퀴 / 소넷 비판 + 솔 수정 최대 3바퀴. 끝 블라인드 점수는 네 번 읽어 평균과 폭(jt23 판도 함께).
- **이번 지시는 보정까지만 돌리고 멈춘다.** 판단자가 Claude 판정과 맞는지 웹에서 확인한 뒤, 갈래 실행을 따로 알린다.

## 추정 비용
- 이번(보정만): 약 $0.7. 상한 보정 $1.2. (판단자 한 번에 예시 글이 붙어 호출 값이 jt23의 2~3배)
- 나중 갈래 실행까지 합치면: 약 $4~5.5, 상한 합계 $7.5(멈춤선 $7.2), 딥시크 갈래 $3.6, 소넷+솔 갈래 $2.8, 점수 $1.2.

```
저장소 루트에서 실행한다. 커밋하지 않는다.

1. 파일 확인: 아래가 있는지 본다. 없으면 멈추고 알린다.
   docs/experiments/set-pattern-2026-11-18/jt23b/adv.py, call.mjs, mock.mjs
   docs/handoffs/strategy/twin-gen/jt23b/prompts/JUDGE-STRICT.md, EXAMPLES-verdicts.md, KEYFLAWS-jt21.md, MATCH.md
   docs/handoffs/strategy/twin-gen/jt23/prompts/CRIT.md, CRIT-BASE.md, REV.md, SCORE.md
   docs/experiments/set-pattern-2026-11-18/jt21/H16/orig-sheet.md, jt21/end-b/H16-v1/final.md,
   jt21/L12/orig-sheet.md, jt21/end-a/L12-v1/final.md, jt21/S12/orig-sheet.md, jt21/S12-v1/in0.md,
   jt14/AU17/orig-sheet.md, jt14/AU17-v1b/chosen.md
   docs/experiments/set-pattern-2026-11-18/jt23/ds/final.md, jt23/cs/final.md
   (열쇠는 jt23에서 이미 확인됨. .env 는 그대로 쓴다.)

2. 가짜 시험(0원): MOCK=1 python3 -u docs/experiments/set-pattern-2026-11-18/jt23b/adv.py
   → "끝 →" 줄이 나오고 jt23b/mock/REPORT-jt23b.md 가 생기면 통과. 통과하면 jt23b/mock/ 폴더와
   jt23b/cost-ledger.jsonl, jt23b/cost-reserved.json, jt23b/run.log 를 지운다.

3. 보정만 실행:
   CALIB_ONLY=1 python3 -u docs/experiments/set-pattern-2026-11-18/jt23b/adv.py > docs/experiments/set-pattern-2026-11-18/jt23b/run-calib.out 2>&1
   - 끝에 "CALIB_ONLY=1 → 보정까지만" 줄이 나오면 정상이다(보정 통과).
   - 보정 실패면 jt23b/CALIB-FAIL.md 가 생긴다.

4. 보고: jt23b/REPORT-jt23b.md 의 1절(보정 표)과 run-calib.out 의 [calib] 줄, 그리고 CALIB-FAIL.md 가 있으면 그 내용을
   그대로 보여 주고 파일 경로를 알린다. 판단·해석은 하지 않는다(웹에서 함). 갈래 실행은 하지 않는다.
```

## 갈래 실행(나중, 웹에서 보정 확인 뒤)
`python3 -u docs/experiments/set-pattern-2026-11-18/jt23b/adv.py > docs/experiments/set-pattern-2026-11-18/jt23b/run.out 2>&1` — 보정은 건너뛰고 갈래부터 돈다. 보고는 REPORT-jt23b.md 1~4절.

## 어떻게 (쉬운 설명)
- 판단자는 "처음 받은 시험지"가 아니라 **원본 옆에 놓고 비교하는 교사**다. 먼저 쌍둥이만 풀고(정답 확인), 원본을 읽고, 처지는 곳마다 큼(문단·설정을 바꿔야 함) / 작음(문장 하나 다듬기)을 매긴다. 원본도 가진 흠은 세지 않는다.
- 판단 예시는 "무엇이 큰 흠이고 어느 수준이면 OK인지"의 높이를 맞춘다. 보정은 그 높이로 예시에 없는 S12를 봤을 때 Claude와 같은 흠(기름 4/5 덜기 등)을 스스로 찾는지 확인한다.
- 판단자가 '아님'이면 큰 곳 목록이 다음 바퀴 비판자에게 넘어간다.

## 왜
jt23은 판단자 문턱이 낮아 1바퀴에 멈췄다. 문턱을 원본 수준으로 올리되, 그 문턱이 이미 사람이 보고 동의한 판정(jt21)과 같은 곳을 보는지 먼저 확인한다.
보정이 맞으면 갈래를 돌려 (1) 바퀴가 늘수록 판이 나아지는지, (2) 싼 모델 많이 vs 비싼 모델 적게 중 어느 쪽이 나은지를 본다.
