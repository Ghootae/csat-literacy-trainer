# CLI-jt16b: 6.2 솔이 고칠 곳을 제대로 찾는지 확인 (2026-12-08)

## 왜
jt16에서 찾기(QR2 세 번)는 codex가 맡았는데, 웹(Claude) 읽기보다 훨씬 적게 잡았다(중복보험 판: Claude ④·4문단·5문단 → codex ④ 1/3).
찾는 눈을 6.2 솔로 바꾸면 제대로 잡는지, 답을 아는 사례 5개로 먼저 확인한다. **다시 쓰기는 하지 않는다. 찾기만.**

## 사례 (시험지 5개 × 세 번 = 솔 15회)
| 이름 | 시험지 원천 | 이미 아는 답 |
|---|---|---|
| T1 CS16-v1 판 | SP/jt15/CS16-v1/chosen.md | 선생님 판정: 〈보기〉 색판 장면 심각(고칠 곳). Claude 3/3, codex 3/3 |
| T2 BL-v1 판 | SP/jt13/BL-v1/final-r2.md | Claude: ④ 3/3, 4문단 덧셈 가정 2/3, 5문단 건너뜀 2/3 (선생님이 이 셋 보고 "진행"). codex ④ 1/3 |
| T3 CS16 고친 판 (대조군) | TG/jt15/whole-intent/rewrite3.md | 선생님 "괜찮음"(통과). Claude 2/3 핵심 0 → **잡으면 안 됨** |
| O1 건축법 원본 | SP/jt13/BL/orig-sheet.md | Claude 2/3 핵심 4곳, codex 0 |
| O2 의식16 원본 | SP/jt15/CS16/orig-sheet.md | Claude 2/3 핵심 2곳, codex 1 |

SP = docs/experiments/set-pattern-2026-11-18, TG = docs/handoffs/strategy/twin-gen. 경로가 다르면 jt16/rw.py의 CFG·ORIG 읽는 방식대로 찾는다.
시험지는 jt16/rw.py의 `sheet_text()`로 만든다(원본은 orig-sheet.md 그대로). 정답·해설·설계는 넣지 않는다.

## 할 일
0. 결과 폴더 SP/jt16b/. 비용 장부는 jt16b/cost-ledger.jsonl 따로(jt16 장부와 섞지 않음). **예상 약 $1.2, 상한 $2** — 넘으면 모두 멈춤.
1. jt16/rwcall.mjs를 jt16b/로 복사해 장부 경로·상한(CAP 2, STOP_AT 1.9, PANCAP 0.5)만 바꾼다. 모델 gpt-6.2-sol, effort high 그대로.
2. 사례마다 프롬프트 = `RWQ_['QR2'] + NOFILE + '\n[시험지]\n' + 시험지` (jt16 찾기와 **글자까지 같게**). 솔로 세 번 → jt16b/<사례>/find-a·b·c.md. 사례 5개는 백그라운드 병렬, 사례 안 세 번도 병렬 가능.
3. 묶기는 jt16/rw.py의 `cluster()` 그대로(codex, 무료, 잠금 하나씩) → jt16b/<사례>/spots.md. 파싱 실패 2번이면 그 사례만 표시하고 계속.
4. 보고서 jt16b/REPORT-jt16b.md:
   - 사례별 표: 2/3 이상 핵심 곳(인용 앞 40자, k/3, 분류), 솔 vs Claude vs codex 개수.
     Claude 파일: T1 TG/jt15/rw2-subagent/find1a·find1b.md(+whole-intent/spots.md '원래 판' 줄; Claude는 이 판을 두 번만 읽었을 수 있음), T2 TG/jt15/whole-intent-law/find1-a·b·c.md(+spots.md), O1 …/whole-intent-law/orig-find-a·b·c.md, O2 …/orig2-find-a·b·c.md. T3는 find3-a·b·c.md(whole-intent).
     codex: SP/jt16/CS16-v1/spots1.md, BL-v1/spots1.md, baseline-BL/spots1.md, baseline-CS16/spots1.md (T3 codex 없음 = 빈칸).
   - 아는 답과 맞는지: T1 〈보기〉 잡음? T2 ④·4문단·5문단 각각 잡음? T3 고칠 곳 0? O1·O2 개수.
   - 솔 찾기 한 번당 평균 비용·시간, "걸리는 곳 없음"만 쓴 횟수.
5. 보고서와 find·spots 파일을 docs/handoffs/strategy/twin-gen/jt16b/에도 복사. 커밋·푸시는 하지 않는다(로컬 저장 규칙).

## 하지 말 것
다시 쓰기·판정·풀이·판 통과 점검. 프롬프트 손보기(QR2 그대로여야 비교가 됨).
