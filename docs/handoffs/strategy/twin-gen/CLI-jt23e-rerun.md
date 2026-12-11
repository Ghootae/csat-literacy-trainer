# CLI-jt23e-rerun — 인문 H16 싸이클 다시 돌리기 (2026-12-11, 웹)

## 왜 다시 돌리나
첫 실행(12-11)에서 1바퀴 비판자(소넷) 답이 길이 한도에서 잘렸다(생각에 한도를 다 써서 본문 914바이트).
스크립트가 이것을 "비판 0 → 끝"으로 읽어 고치기 없이 끝났다($0.80 씀).
웹이 고친 것(jt23e·jt24/cycle 둘 다):
- call.mjs: 소넷 출력 한도 32000 → 64000. 잘린 답은 결과 파일(.md)로 저장하지 않고 `.cut.md`로 남기고 rc 6으로 끝냄.
- adv.py: rc 6이면 한 번 더 부름, 또 잘리면 멈춤. 비판 답에 "핵심 개수" 줄이 없으면 "비판 0"으로 보지 않고 멈춤.
- 가짜 시험(MOCK=1) 통과: 세 길(판단 a 아님 끝 / 되돌림 / 멈춤) + 일부러 자른 r1-crit가 한 번 더 불려 통과.

## 추정 비용
이미 쓴 $0.80(시작 점검·기준선 그대로 다시 씀) + 남은 바퀴 약 $1.5~2.4 → 합계 약 $2.3~3.2. 상한 $5(멈춤선 $4.8) 그대로.

```
0. 저장소 루트에서. git checkout·stash·restore로 파일을 되돌리지 않는다. 커밋하지 않는다.
   전제 확인(하나라도 없으면 멈추고 보고):
   grep -c "max_tokens: 64000" docs/experiments/set-pattern-2026-11-18/jt23e/call.mjs   # 1
   grep -c "returncode == 6" docs/experiments/set-pattern-2026-11-18/jt23e/adv.py       # 1
   grep -c "핵심 개수\" 줄 없음" docs/experiments/set-pattern-2026-11-18/jt23e/adv.py     # 1
1. 첫 실행 결과 중 다시 만들 것만 치운다(지우지 말고 옮긴다):
   D=docs/experiments/set-pattern-2026-11-18/jt23e; mkdir -p $D/first-run
   mv $D/cs/r1-crit.md $D/cs/path.txt $D/cs/final.md $D/cs/rounds.json $D/score $D/REPORT-jt23e.md $D/run.out $D/run.log $D/first-run/
   (calib/, cs/base.md, cs/r1-crit-prompt.md, cost-ledger.jsonl 은 그대로 둔다 — 장부가 이미 쓴 $0.80을 기억해야 상한이 맞다.)
2. 가짜 시험: MOCK=1 python3 -u $D/adv.py 가 세 길을 모두 보이는지 확인하고 $D/mock 를 지운다.
3. 실제 실행: python3 -u $D/adv.py 2>&1 | tee $D/run.out
   시작 점검·기준선은 저장된 답을 다시 쓴다(새 비용 없음). 1바퀴 비판부터 새로 부른다.
4. 끝나면 보고: REPORT-jt23e.md 경로, 바퀴 수·멈춘 까닭(path.txt), 실제 비용(장부 합계), 잘림이 또 났는지(.cut.md 있는지).
   결과는 커밋하지 않는다.
```
