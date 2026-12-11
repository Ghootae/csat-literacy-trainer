# CLI-jt24: 안 해 본 칸 '과학 실험' — 압전 11번으로 1차 생성 + 싸이클 (2026-12-11 새벽, 웹 작성)

- 근거: Ghootae 12-11 0시 7분 "2번으로(H16은 그대로 돌리고 그사이 남은 유형 지시문)". 안 해 본 칸 셋(과학 실험·과학 그래프·사회 그래프, `TYPES-tested-untested-2026-12-10.md`) 가운데 그림이 필요 없어 지금 흐름에 바로 들어가는 칸이다. 그래프 두 칸은 그래프 넣기 설계가 먼저라 이 지시문에 없다.
- **대상(웹이 고름):** **S11 = 평가원 2024학년도 9월 11번 「압전 효과」** (set `69bc23328937cf1455195b3f`, 3점, 정답 ②, "가장 적절한 것"). 〈보기〉는 그림 없는 측정 서술 184자이다. 알코올 감지기 A·B, 주파수가 줄다가 일정해짐, 맨 끝에 "(단, …)" 변인 고정 괄호가 있다(BOGI-ANATOMY D1). 실험 기출은 압전 11·표면 장력 16 둘뿐인데, 표면 장력 16은 11월 평가에서 깊이가 낮게(1.00) 나와 압전을 골랐다.
- **흐름:** ① jt21 흐름으로 1차 판 하나 → ② 끝 단계는 건너뜀(싸이클이 대신함) → ③ 싸이클(jt23d와 같은 설정: 소넷 비판 + 솔 수정, 판단 순서대로, 전 바퀴 판과 점수 견주기, 최대 4바퀴).
- **추정 비용: 약 $5.5 (상한 $9).** 1차 생성 약 $3.2(jt21 실측 $1.2~4.6, 상한 $5) + 싸이클 약 $2.3(jt23d 실측 $2.12, 상한 $4). 장부는 둘로 따로 둔다.
- 걸리는 시간: 약 1시간 반(1차 생성 40분~1시간 + 싸이클 40분). `caffeinate -dimsu`. H16 실행(jt23e)과 동시에 돌려도 된다(장부·폴더가 다름). codex 는 잠금으로 하나씩.

붙여 넣을 한 줄:

```
docs/handoffs/strategy/twin-gen/CLI-jt24-science-experiment.md 를 읽고 코드 블록 안의 지시를 실행해
```

---

```
[지시] jt24: 과학 실험 기출 S11(압전 11번)로 쌍둥이 한 판을 1차 생성(jt21 흐름)하고, 끝 단계 대신 싸이클(jt23d 설정)을 돌린다. 유료 API 상한 $9(1차 $5 + 싸이클 $4).
이 지시문을 붙여 넣는 것이 아래 API 실행과 codex 실행의 승인이다. 커밋·푸시는 하지 않는다(로컬 저장).

약어: SP = docs/experiments/set-pattern-2026-11-18, J21 = $SP/jt21, OUT = $SP/jt24, CY = $OUT/cycle, TG = docs/handoffs/strategy/twin-gen, DB = /Users/mac/Projects/suneung_db/output,
V5 = $TG/PROCEDURE-twin-v5.md, J21CLI = $TG/CLI-jt21-new-gichul-end-to-end.md

0. 전제와 규칙
   - 있어야 할 것: $J21 1차 생성 스크립트 전부와 $J21/CHANGES-from-jt15.md, J21CLI, V5, $SP/data/questions/69bc23328937cf1455195b3f.json 과 answers 의 같은 이름 파일, $DB/passages/69bc23328937cf1455195b3f.json,
     $CY/adv.py·call.mjs·mock.mjs(웹이 넣어 둠), $TG/jt23d/prompts/EXAMPLES-verdicts.md(=== H16 / S12 / AU17), $TG/jt23/prompts/(CRIT, CRIT-BASE, REV, SCORE), $TG/jt23b/prompts/JUDGE-STRICT.md·MATCH.md·KEYFLAWS-jt21.md, $TG/jt23c/prompts/CRIT-ADD.md,
     $J21/H16/orig-sheet.md, $J21/end-b/H16-v1/final.md, $J21/S12/orig-sheet.md, $J21/S12-v1/in0.md, $SP/jt14/AU17/orig-sheet.md, $SP/jt14/AU17-v1b/chosen.md, .env(OPENAI·ANTHROPIC·GEMINI 키), node, `codex --version`.
     하나라도 없으면 멈추고 보고. grep 으로 $CY/adv.py 안에 "jt24 싸이클" 이 있는지 본다(없으면 옛 사본이니 멈추고 보고).
   - checkout / stash / restore / reset 금지. jt1~jt23e 산출물, V5, 프롬프트, $CY 의 세 파일은 고치지 않는다(읽기만). 형식 문제로 멈추면 까닭을 보고하고, 고친 뒤 이어 돌린다.

1. 기출 (0원, 웹이 고름 — 다시 고르지 않는다)
   - S11: set 69bc23328937cf1455195b3f, 11번, 정답 ②, 발문 "가장 적절한 것". 과학기술(S), LAW 끔. 기출 폴더 = $OUT/S11, 판 이름 S11-v1.
   - 〈보기〉는 실험(측정 서술) 갈래다. 설계도 H절·개요에 "〈보기〉 = 측정·관찰 서술, 연구자의 목적·개입 순서 없음, 수치 없음, 맨 끝에 (단, …) 변인 고정 괄호"를 원본 특징으로 적게 한다(원본이 그러하므로. 규칙을 새로 만들지 않는다).
   - $OUT/PICKS.md 에 위 내용과 "웹이 고름(Ghootae 12-11 '남은 유형')"을 적는다.

2. 1차 생성: $J21 의 1차 생성 스크립트 전부를 $OUT/ 로 복사(장부·판 폴더·로그·end/·end-a/·end-b/ 제외, $CY 는 건드리지 않음)하고 아래만 바꾼다. 바꾼 곳은 $OUT/CHANGES-from-jt21.md 에 한 줄씩.
   a) 판 목록 = S11-v1 하나. SL = S, LAW 끔.
   b) 원본 ORIG.txt·orig-sheet.md: J21CLI 2-b 와 같게(지문 = DB paragraphs, 각주·밑줄 기호는 원본 자리에, 문항 = questions 의 11번, 정답 = answers).
   c) 상한: 1차 생성 장부($OUT/cost-ledger.jsonl) CAP=5, STOP_AT=4.8, PANCAP=5.
   d) 그 밖(V5 §1~§14, 단계 L0~L3)은 jt21 그대로.
   이어서 J21CLI 2단계와 같이: 원본 무료 점검 → 설계도(BP.md, H절) + bshape → 판 만들기. path.txt 에 지나간 길.
   끝나면 $OUT/S11-v1/in0.md, $OUT/S11-v1/BPH.txt, $OUT/S11/orig-sheet.md 를 J21CLI 2단계 끝과 같은 꼴로 만든다($J21/L12-v1/in0.md 와 같은 꼴: '## 지문' / '## 문항' / '## 정답' / '## 경쟁 선지' / '## 분해표' / '## 용어표').
   두 파일의 '## 정답' 아래 첫 번호가 둘 다 ② 인지 확인한다. 1차 생성이 멈추면(L3 까지 실패 등) 3단계로 가지 않고 보고한다.

3. 싸이클 (끝 단계는 돌리지 않는다)
   a) 가짜 시험: MOCK=1 python3 -u $CY/adv.py
      → $CY/mock/REPORT-jt24-cycle.md 2절에 "판단 a 아님, 이 바퀴 끝", "이번 판이 낮음 → 되돌림", "나빠지지 않음 → 멈춤" 세 줄이 다 있으면 통과.
      통과하면 $CY/mock/, $CY/cost-ledger.jsonl, $CY/cost-reserved.json, $CY/run.log 를 지운다.
   b) 본 실행(백그라운드, 로그 남김): python3 -u $CY/adv.py > $CY/run.out 2>&1
      - 상한·호출 실패로 멈추면 run.out 끝 20줄을 알린다. 다시 돌리면 있는 산출물은 건너뛴다.

4. 보고서 $SP/REPORT-jt24.md (쉬운 말):
   - 머리: 추산 vs 실제(1차·싸이클 따로), 걸린 시간, 고른 기출.
   - 1차 생성: 지나간 길(path.txt 요약), 판 통과 점검.
   - 싸이클: $CY/REPORT-jt24-cycle.md 1~4절 그대로, 그리고 $CY/cost-ledger.jsonl 의 gemini cached_tokens 합 / input_tokens 합 한 줄.
   - **실험 〈보기〉 칸**(새로): 원본과 1차 판·마지막 판 각각에 대해 (1) 〈보기〉에 연구자의 목적·의도 문장이 있나 (2) 수치가 있나 (3) 맨 끝 "(단, …)" 변인 고정이 있나 (4) 정답이 지문 원리 둘 이상(원본: 3문단 질량↔주파수 + 5문단 혼합 기체)을 묶어야 풀리나. 판단은 하지 말고 사실만.
   - 원본 전체, 1차 판 전체, 마지막 판 전체. 각 문항 바로 밑에 정답·경쟁 선지(있으면)·선지별 해설(원본은 answers json 의 해설을 쉬운 말로).
   - $OUT/ 전체(장부 둘 포함, .omc 제외)와 REPORT-jt24.md 를 $TG/jt24/ 아래 같은 이름으로 복사.

5. 보고(채팅, 쉬운 말): 1차 생성 통과 여부 → 싸이클 바퀴별 한 줄 → 끝 점수, 정답 유지, 실험 〈보기〉 칸 네 줄, 비용·시간. 판단·해석은 하지 않는다(웹에서 함).
```

## 쉬운 설명

**무엇을:** 아직 한 번도 안 해 본 '과학 실험' 〈보기〉 칸이에요. 평가원 압전 효과 11번으로 쌍둥이를 처음부터 만들어요.

**어떻게:** 1차 생성은 jt21과 같은 방법으로 해요. 그다음 예전 끝 단계 대신, 사회·과학에서 통과한 싸이클(비판 → 고치기 → 판단, 최대 4바퀴)을 바로 붙여요. 1차 생성과 싸이클을 하나로 이은 첫 실행이에요.

**왜:** 남은 칸 셋 중 그림이 필요 없는 칸이라 지금 흐름에 바로 들어가요. 실험 〈보기〉는 "목적 없이 관찰만 서술하고, 끝에 (단, …)로 변인을 고정하는" 독특한 꼴이에요. 싸이클이 이 꼴을 지키면서 고치는지 봐요.

**비용:** 약 $5.5(상한 $9)예요. 1차 생성 약 $3.2, 싸이클 약 $2.3이에요. H16(jt23e)과 장부·폴더가 달라서 동시에 돌려도 돼요.
