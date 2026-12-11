# CLI-jt23d — 싸이클 버전을 사회 L12에 (소넷 비판 + 솔 수정, 판단 순서대로·전 바퀴 판과 점수 견주기) (2026-12-10 밤 10시, 웹 작성)

## 무엇을
과학 S12에서 가장 나았던 싸이클 갈래(소넷 비판 + 솔 수정)를 다른 유형인 사회 L12(2026학년도 9월 평가원 12번, 공공 저널리즘 관점 〈보기〉)에 돌린다. 출발은 jt21 L12-v1의 1차 판(in0)이다. 다시쓰기 끝 단계가 고칠 곳 0으로 본 판이고, Claude 판정은 '아님'(축 없는 나열, 나머지 선지가 관점 적용형을 잃음)이었다. 최대 4바퀴.
Ghootae가 12-10 밤에 확정한 세 가지를 넣었다.
1. **판단 순서대로**: 판단 a가 '아님'(정답은 맞힘)이면 그 바퀴는 거기서 끝난다(b와 점수는 부르지 않음). a가 OK면 b를 부르고, 둘 다 OK·정답이면 점수를 매긴다.
2. **캐시 확인**: 판단 프롬프트는 지시문과 판단 예시를 앞에 고정했다. 장부에 캐시된 입력 토큰(cached_tokens)을 적는다. 실제로 깎이는지 보는 용도다.
3. **바퀴 점수 = 전 바퀴 판과 견주기**: 전 바퀴 판(1바퀴는 1차 판)과 이번 판을 나란히 4번 매긴다. 이번 판(지문+문항 평균)이 낮으면 그 바퀴를 되돌리고, 그 흠을 다음 비판자에게 넘긴다. 같거나 높으면 멈춘다.
판단 예시는 대상이 L12이므로 L12 예시를 빼고 과학 S12(1차 판, '아님')로 바꿨다(`docs/handoffs/strategy/twin-gen/jt23d/prompts/EXAMPLES-verdicts.md`). 시작할 때 출발 점검(원본을 쌍둥이 자리에 넣어 판단 둘, 1차 판에 판단 둘)을 기록한다. 원본이 둘 다 '아님'이면 멈춘다.

## 추정 비용
약 $1.8~2.8이다. 출발 점검 ~$0.4, 바퀴당 ~$0.45('아님' 바퀴)~$0.6(OK 바퀴), 끝 점수 ~$0.2. 상한은 합계 $4.5(멈춤선 $4.3), 갈래 $3.4, 출발 점검 $0.6, 끝 점수 $0.6이다. 시간은 약 40~60분이다.

```
저장소 루트에서 실행한다. 커밋하지 않는다.

1. 확인: 아래가 모두 있는지 본다. 하나라도 없으면 멈추고 알린다.
   docs/experiments/set-pattern-2026-11-18/jt21/L12/orig-sheet.md, jt21/L12-v1/in0.md, jt21/L12-v1/BPH.txt,
   jt21/H16/orig-sheet.md, jt21/end-b/H16-v1/final.md, jt21/S12/orig-sheet.md, jt21/S12-v1/in0.md,
   jt14/AU17/orig-sheet.md, jt14/AU17-v1b/chosen.md,
   docs/handoffs/strategy/twin-gen/jt23d/prompts/EXAMPLES-verdicts.md (=== H16 / S12 / AU17 셋),
   docs/handoffs/strategy/twin-gen/jt23/prompts/ (CRIT, CRIT-BASE, REV, SCORE), jt23b/prompts/JUDGE-STRICT.md·MATCH.md·KEYFLAWS-jt21.md, jt23c/prompts/CRIT-ADD.md,
   docs/experiments/set-pattern-2026-11-18/jt23d/adv.py·call.mjs·mock.mjs

2. 가짜 시험: MOCK=1 python3 -u docs/experiments/set-pattern-2026-11-18/jt23d/adv.py
   → jt23d/mock/REPORT-jt23d.md 2절에 "판단 a 아님, 이 바퀴 끝", "이번 판이 낮음 → 되돌림", "나빠지지 않음 → 멈춤" 세 줄이 다 있으면 통과.
   통과하면 jt23d/mock/, jt23d/cost-ledger.jsonl, jt23d/cost-reserved.json 을 지운다(가짜 장부가 본 장부에 섞이지 않게).

3. 본 실행(백그라운드, 로그 남김):
   python3 -u docs/experiments/set-pattern-2026-11-18/jt23d/adv.py > docs/experiments/set-pattern-2026-11-18/jt23d/run.out 2>&1
   - 상한·호출 실패로 멈추면 run.out 끝 20줄을 알린다. 다시 돌리면 있는 산출물은 건너뛴다.

4. 보고: docs/experiments/set-pattern-2026-11-18/jt23d/REPORT-jt23d.md 의 1~4절을 그대로 보여 준다.
   그리고 cost-ledger.jsonl 에서 gemini 줄의 cached_tokens 합과 input_tokens 합을 한 줄로 알린다. 판단·해석은 하지 않는다(웹에서 함).
```

## 어떻게 (쉬운 설명)
한 바퀴는 이렇게 돈다. 소넷이 원본과 견주어 못한 곳을 적고(선지 짜임 대조 포함), 솔이 고친다. 그다음 판단자가 한 번 읽는다. '아님'이면 바로 다음 바퀴로 간다. OK면 한 번 더 읽고, 둘 다 OK면 전 바퀴 판과 나란히 점수를 매긴다. 점수가 나빠지지 않았으면 멈추고, 나빠졌으면 그 바퀴를 버리고 다시 고친다.

## 왜
과학에서 통한 싸이클이 다른 유형에서도 통하는지 본다. 사회 L12는 1차 판이 '두 학자 나열'이라 S12와 같은 짜임 문제를 가졌다. 판단을 순서대로 부르면 제미나이 비용이 준다. 전 바퀴 판과 견주면, jt23c 딥시크 갈래처럼 바퀴마다 무관한 문단이 붙어 나빠지는 일을 막을 수 있다.
