# CLI-jt23 — 비판 → 수정 → 일반 독자 판단 사이클, 두 갈래 맞붙이기 (2026-12-10 오후, 웹 작성)

## 무엇을
jt21 과학 1차 판(S12-v1 비누화, 지문 판정 "안 됨")을 두 갈래로 고쳐 본다.
- 갈래 ds: 비판·수정 모두 딥시크 V4-Pro, 최대 6바퀴 (Ghootae: "사이클 횟수가 모델 깊이보다 중요할 수 있다")
- 갈래 cs: 비판 Claude 소넷 5.5(API) + 수정 솔, 최대 3바퀴
- 두 갈래 모두 바퀴마다 일반 독자 판단자(제미나이 3.1 Pro)를 새로 두 번 부르고, 둘 다 OK·정답이면 멈춘다.
- 시작 전 판단자 보정: 원본(수소 저장 12)은 OK, 1차 판은 아님이 나와야 진행(못 가르면 멈춤).
- 끝에 모든 바퀴 판을 순서를 섞어 제미나이가 원본 기준으로 점수(두 번) → 바퀴가 늘수록 나아지는지 본다.
설계: docs/handoffs/strategy/twin-gen/adversarial/DESIGN-critic-reviser-v0.md. 프롬프트: docs/handoffs/strategy/twin-gen/jt23/prompts/.

## 추정 비용
약 $2.5~3.5 (보정 ~$0.3, 갈래 ds ~$1~1.5, 갈래 cs ~$1~1.5, 점수 ~$0.3). 일찍 OK 나면 더 적다.
상한: 합계 $5.5(멈춤선 $5.2), 갈래 ds $2.6, cs $2.2, 보정 $0.6, 점수 $0.9. 시간 약 30~60분.

```
저장소 루트에서 실행한다. 커밋하지 않는다.

1. 열쇠 확인(값은 출력하지 말 것): .env 에 OPENAI_API_KEY, DEEPSEEK_API_KEY, GEMINI_API_KEY, ANTHROPIC_API_KEY 네 이름이 있는지
   grep -c 로만 확인한다. 하나라도 없으면 멈추고 "없는 열쇠 이름"만 알린다.
   (ANTHROPIC 은 .env 대신 `ant auth login` 으로 로그인해 둔 상태여도 된다.)

2. 파일 확인: 아래가 있는지 본다. 없으면 멈추고 알린다.
   docs/experiments/set-pattern-2026-11-18/jt23/adv.py, call.mjs, mock.mjs
   docs/handoffs/strategy/twin-gen/jt23/prompts/CRIT.md, CRIT-BASE.md, REV.md, JUDGE.md, SCORE.md
   docs/experiments/set-pattern-2026-11-18/jt21/S12-v1/in0.md, BPH.txt / jt21/S12/orig-sheet.md

3. 가짜 시험(0원): MOCK=1 python3 -u docs/experiments/set-pattern-2026-11-18/jt23/adv.py
   → "끝 →" 줄이 나오고 jt23/mock/REPORT-jt23.md 가 생기면 통과. 통과하면 jt23/mock/ 폴더와 jt23/cost-ledger.jsonl 을 지운다.

4. 작은 실제 호출 시험(약 $0.01): 네 회사가 실제로 답하는지 짧은 프롬프트("한 단어로 답: 하늘 색은?")로 하나씩 부른다.
   예: printf '한 단어로 답: 하늘 색은?' > /tmp/p.md; 그리고 WHO 를 sol, deepseek, gemini, sonnet 으로 바꿔 가며
   WHO=<회사> PAN=ping NAME=<회사> EST=0.02 PANCAP=0.2 PROMPT=/tmp/p.md OUTFILE=/tmp/<회사>.md node docs/experiments/set-pattern-2026-11-18/jt23/call.mjs
   하나라도 실패하면 멈추고 그 오류 줄(OUTFILE.error.txt 끝 5줄, 열쇠 값 빼고)을 알린다.
   모델 이름 오류(없는 모델)면: 딥시크는 DS_MODEL, 제미나이는 GEMINI_MODEL 환경 변수로 공식 문서의 현재 이름을 넣어 한 번만 다시 시험하고, 바꾼 이름을 보고에 적는다.
   끝나면 jt23/cost-ledger.jsonl 은 그대로 둔다(핑 비용도 합계에 넣음).

5. 본 실행(백그라운드, 로그 남김):
   python3 -u docs/experiments/set-pattern-2026-11-18/jt23/adv.py > docs/experiments/set-pattern-2026-11-18/jt23/run.out 2>&1
   - 판단자 보정 실패로 멈추면(CALIB-FAIL.md 생김) 더 진행하지 말고 그 파일 내용을 그대로 알린다.
   - 상한·호출 실패로 멈추면 run.out 끝 20줄을 알린다. 다시 돌리면 있는 산출물은 건너뛴다.

6. 보고: docs/experiments/set-pattern-2026-11-18/jt23/REPORT-jt23.md 의 1~4절(보정, 바퀴별 흐름, 블라인드 점수, 비용)을
   그대로 보여 주고, 파일 경로를 알린다. 판단·해석은 하지 않는다(웹에서 함).
```

## 어떻게 (쉬운 설명)
- 한 바퀴 = 비판자가 원본과 견주어 "원본만 못한 곳"을 표로 적음(원본 인용 필수) → 수정자가 받아들이거나 반박하고, 받아들인 곳은 "원래 하려던 일"을 지키며 자연스러운 수단으로 고침(문단 다시 짜기 허용) → 판단자 둘이 쌍둥이만 보고 읽고 풀고 OK/아님.
- 판단자가 '아님'이면 그 이유가 다음 바퀴 비판자에게 '독자 지적'으로 넘어간다. 비판자는 매 바퀴 새로 부른다(지난 비판을 안 봄).
- 고친 판이 정답을 흔들면(두 판단자 모두 다른 답) 그 바퀴는 되돌린다.
- 원본 기준선: 비판자가 원본도 먼저 같은 눈으로 읽어, 원본도 쓰는 장치는 흠으로 치지 않는다.

## 왜
규칙을 더 쌓는 대신 호출 수를 늘려 "비판 ↔ 수정"을 맞붙이면, 지문 단위 문제(목적 없는 장면, 되풀이, 빠진 문단)도 고쳐지는지 본다.
그리고 싼 모델로 바퀴를 많이 도는 것(딥시크 6바퀴)과 비싼 모델로 적게 도는 것(소넷+솔 3바퀴) 중 어느 쪽이 나은지 같은 판으로 견준다.
