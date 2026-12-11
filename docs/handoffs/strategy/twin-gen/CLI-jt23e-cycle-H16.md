# CLI-jt23e — 싸이클 버전을 인문 H16((가)(나))에 (jt23d와 같은 방식) (2026-12-11 새벽, 웹 작성)

## 무엇을
과학(S12)·사회(L12)에서 통과한 싸이클 갈래(소넷 비판 + 솔 수정)를 그대로 인문 H16에 돌린다. 원본은 (가) 에이어 정서주의 · (나) 행크스, 쌍둥이 1차 판(jt21 H16-v1 in0)은 (가) 뷜러·야콥슨 말의 기능 · (나) 파스칼·콘 자유 간접 화법이다. 정답 ①, 경쟁 선지 ②. Claude 옛 판정은 '아님'이었다. (가)에 예시만 되풀이되고 논증이 없음, (가)(나)가 하나의 논쟁 축으로 묶이지 않음, ③~⑤가 '상충한다/하지 않는다' 꼴을 잃음.
jt23d에서 바꾼 것은 넷뿐이다.
1. 대상을 H16으로 바꿈.
2. 판단 예시에서 H16을 빼고 사회 L12(아님)를 다시 넣음 → L12 아님 · S12 아님 · AU17 OK(`docs/handoffs/strategy/twin-gen/jt23e/prompts/EXAMPLES-verdicts.md`).
3. 비판자·수정자에 "(가)(나) 두 글로 쓰고, 두 글이 무엇으로 이어지는지 원본과 견준다"는 한 줄을 붙임.
4. 고친 판에 `### (가)`, `### (나)` 제목이 없으면 형식 검사에서 떨어뜨림.
판단 순서대로 부르기, 전 바퀴 판과 점수 견주기(낮으면 되돌림, 같거나 높으면 멈춤), 최대 4바퀴, 출발 점검은 jt23d와 같다.

## 추정 비용
약 $2.2~3.2이다. jt23d 실측은 $2.12였고, H16은 원본·쌍둥이 글이 약 1.2배 길어서 조금 더 든다. 상한은 합계 $5(멈춤선 $4.8), 갈래 $3.8, 출발 점검 $0.6, 끝 점수 $0.6이다. 시간은 약 40~60분 걸린다.

```
저장소 루트에서 실행한다. 커밋하지 않는다. git checkout·stash·restore로 파일을 되돌리지 않는다.

1. 확인: 아래가 모두 있는지 본다. 하나라도 없으면 멈추고 알린다.
   docs/experiments/set-pattern-2026-11-18/jt21/H16/orig-sheet.md, jt21/H16-v1/in0.md, jt21/H16-v1/BPH.txt,
   jt21/L12/orig-sheet.md, jt21/L12-v1/in0.md, jt21/S12/orig-sheet.md, jt21/S12-v1/in0.md,
   jt14/AU17/orig-sheet.md, jt14/AU17-v1b/chosen.md,
   docs/handoffs/strategy/twin-gen/jt23e/prompts/EXAMPLES-verdicts.md (=== L12 / S12 / AU17 셋),
   docs/handoffs/strategy/twin-gen/jt23/prompts/ (CRIT, CRIT-BASE, REV, SCORE), jt23b/prompts/JUDGE-STRICT.md·MATCH.md·KEYFLAWS-jt21.md, jt23c/prompts/CRIT-ADD.md,
   docs/experiments/set-pattern-2026-11-18/jt23e/adv.py·call.mjs·mock.mjs
   그리고 grep으로 jt23e/adv.py 안에 "jt23e" 와 "(가)(나) 두 글 제목" 이 있는지 본다(없으면 옛 사본이니 멈추고 알린다).

2. 가짜 시험: MOCK=1 python3 -u docs/experiments/set-pattern-2026-11-18/jt23e/adv.py
   → jt23e/mock/REPORT-jt23e.md 2절에 "판단 a 아님, 이 바퀴 끝", "이번 판이 낮음 → 되돌림", "나빠지지 않음 → 멈춤" 세 줄이 다 있으면 통과.
   통과하면 jt23e/mock/, jt23e/cost-ledger.jsonl, jt23e/cost-reserved.json, jt23e/run.log 를 지운다(가짜 장부가 본 장부에 섞이지 않게).

3. 본 실행(백그라운드, 로그 남김):
   python3 -u docs/experiments/set-pattern-2026-11-18/jt23e/adv.py > docs/experiments/set-pattern-2026-11-18/jt23e/run.out 2>&1
   - 상한이나 호출 실패로 멈추면 run.out 끝 20줄을 알린다. 다시 돌리면 이미 있는 산출물은 건너뛴다.

4. 보고: docs/experiments/set-pattern-2026-11-18/jt23e/REPORT-jt23e.md 의 1~4절을 그대로 보여 준다.
   그리고 cost-ledger.jsonl 에서 gemini 줄의 cached_tokens 합과 input_tokens 합을 한 줄로 알린다. 판단·해석은 하지 않는다(웹에서 함).
```

## 어떻게 (쉬운 설명)
한 바퀴는 이렇게 돈다. 소넷이 원본과 나란히 놓고 못한 곳을 적고, 솔이 고친다. 판단자가 한 번 읽어 '아님'이면 그 바퀴는 끝나고 다음 바퀴로 간다. OK면 한 번 더 읽고, 둘 다 OK면 전 바퀴 판과 나란히 점수를 매긴다. 나빠지지 않았으면 멈추고, 나빠졌으면 그 바퀴를 버리고 다시 고친다.

## 왜
과학·사회에 이어 세 번째 칸인 인문, 그중에서도 (가)(나) 두 글 짜임에서 통하는지 본다. H16은 1차 판의 가장 큰 흠이 "두 글이 소재로만 이어짐"이다. 원본은 (나)가 (가)의 견해를 논리학으로 문제 삼고 행크스가 답한다. 싸이클이 이 '두 글 사이의 축'까지 세우는지가 핵심이다. 여기서도 통하면 싸이클을 절차 문서로 굳힌다.
