# CLI-hb11 — 사슬 규칙 점검표로 기출 점수 미리 맞히기 (2026-11-30, 웹 작성)

- 근거: Ghootae 11-30 11:24 "사슬 규칙이 일반 규칙인가, 지문 유형을 나눠야 하나" → 11:31 "다음 스텝은?" → 웹 안: 점수를 가린 채 점검표로 예측하고 유형별로 맞혀 보기.
- 점검표·판정 기준 = docs/handoffs/hard-review/CHECKLIST-chain-predict.md (점수 보기 전에 고정).
- **추정 비용: 0원** (codex 크레딧만: 점검 52문항 × 2회 = 104회 + 인문 새 기출 4문항 단독 채점 × 8회 = 32회, 합계 약 136회. 시간이 꽤 걸림).

CLI에 붙여 넣을 한 줄:

```
docs/handoffs/hard-review/CLI-hb11-chain-predict.md 를 읽고 코드 블록 안의 지시를 그대로 실행해
```

---

```
[지시] hb11: 사슬 규칙 점검표로 점수 미리 맞히기. 유료 API 없음. 점검표·판정 기준은 고치지 마라.
이 지시문을 붙여 넣는 것이 스크립트 작성, codex 실행, 커밋·푸시의 승인이다.

약어: SP = docs/experiments/set-pattern-2026-11-18, HR = docs/handoffs/hard-review, OUT = $SP/hb11

0. 전제: git log 에 e11dad40(hb10). $HR/CHECKLIST-chain-predict.md 가 있다. 없으면 멈추고 보고.
   checkout / stash / restore / reset / force push 금지. 남의 미커밋 파일은 커밋에 넣지 않는다.

1. 인문 기출 보충(먼저, 단독 채점):
   - 기출 원본(~/Projects/suneung_db/output 의 questions·passages)에서 인문 지문의 〈보기〉 3점 문항 4개를 고른다. 아래 2절 목록에 이미 있는 문항(공손룡, 노자)은 뺀다. 서로 다른 시험에서 고르고, 고른 기준·출처를 보고서에 적는다. 점수를 짐작해 고르지 마라(앞에서부터 조건에 맞는 것 4개).
   - $SP/hb10/make_blind.py 를 $OUT/humanities/make_blind.py 로 복사해 문항 목록만 바꾼다. 풀이지 머리말·CODEX-PROMPT·run_eval.sh 문안은 한 글자도 바꾸지 않는다. 폴더 H01~H04, random.seed(20261411). 8회씩. aggregate.py 도 hb10 것을 복사.
   - 4개를 못 찾으면 찾은 만큼만 하고 보고서에 적는다.

2. 점검 대상 목록과 점수(점수는 채점기에게 절대 보여 주지 않는다. $OUT/SCORES.json 에만 둔다):
   기출 (출처 폴더 / 키 / 단독 점수)
   - $SP/o5: KG-열팽창 2.000, KT-약물 2.000, KX-수소 1.875, KT-이중편파 1.625, KX-표면장력 1.563(o5 1.500·o5c 1.625 평균), KX-연소 1.000
   - $SP/calib-judge: audio-17 2.000, auxin-17 1.000, diffusion-13 1.750, gongsun-12 2.000, infoasym-13 1.125, laozi-16 2.000, piezo-11 1.125(calib 1.000·hb6 1.250 평균), plastic-10 2.000, tax-incidence-12 1.750
   - $SP/hb6: G-과두제 1.875, G-블록체인 1.250
   - $SP/cells-rejudge: KG-관세 0.875, KG-소비 1.000, KV-방송법 1.000, KV-신문사 1.750, KV-하딘 1.125
   - $SP/case-check/a-recheck: K-mid-K21 과징금 1.000, K-mid-K41 집합건물 1.000, K-top-K37 건축 1.625, K-mid-K07 상계 1.000, K-top-gongsi12 2.000
   - $SP/case-check/lure-check(같은 키의 단독 점수 a-recheck 보고서 LC 표): P-K12 전지 1.750, N-K16 데이터 1.500, P-K01 보증 1.375, P-K42 선거공보 1.000, N-K04 허가 1.375, P-K08 재판매 1.000, N-K24 공유물 1.000, P-K22 표현대리 1.250
   - 1절 인문 새 기출 4개: 1절 단독 점수
   우리 문제 (생성·시범)
   - $SP/o5: BL-A-table 1.000, TW-A-table 1.000, CW-A-case 1.000, CW-A-view 0.875
   - $SP/cells-rejudge: SG-A2 1.625, SV-rA1 1.375
   - $SP/hb10: PC-neg2 1.000, T5-B-V2 1.938(hb9 1.875·hb10 2.000 평균), HB-trial 1.839(일곱 번 평균 그대로)
   - $SP/hb9: PC-pos 1.000
   - $SP/hb8: HB-blood-cmp2 1.813(hb8 1.625·hb9 2.000 평균), HB-water-cmp 1.000
   빼는 것(정답 시비·자료 오류라 사슬과 무관): 고체 촉매, KV-효율성, KT-수치예보.
   - 문항 글은 각 출처 폴더의 KEY.json 으로 폴더를 찾아 BLIND.md 에서 지문과 문항만 잘라 쓴다(머리말의 등급·결함 표시 안내와 정답표는 뺀다). 그림 〈보기〉는 그 실험에서 쓴 읽기 판 글을 그대로 쓴다. 출처 폴더에서 키를 못 찾으면 그 문항만 빼고 보고서에 적는다.

3. 점검 풀이지: 폴더 Q01~Qnn, random.seed(20261412) 로 순서를 섞는다. 각 폴더 CHECK.md = 지문 + 문항 + 아래 CHECK-PROMPT. 키는 $OUT/KEY.* 에만. 출처 낱말(기출, 생성, 시범, 연도, 키 이름) grep 0.
   CHECK-PROMPT 문안(그대로):
   "작업 폴더의 CHECK.md 에 지문 하나와 〈보기〉 문항 1개가 있어. 출처는 가렸어. 이 폴더 밖 파일은 열지 말고 인터넷도 쓰지 마. 문항이 좋은지 나쁜지는 판정하지 말고, 아래 질문에만 답해." + CHECKLIST-chain-predict.md 의 "## 질문" 절 Q1~Q6 전문 + "출력: 마지막에 ```json 블록 하나: {\"answer\":\"③\",\"steps\":[{\"step\":\"...\",\"basis\":\"지문직접|보기직접|학생연결\"}],\"L\":2,\"S\":\"아니오\",\"S_para\":\"5문단\",\"M\":\"아니오\",\"M_para\":\"\",\"K\":\"의미|계산|대응\",\"distractors\":{\"①\":{\"kind\":\"배정|오독|원리|기타\",\"noBogi\":false,\"numberOnly\":false}},\"field\":\"과학·기술|경제·사회|법|인문\"}. 파일은 쓰지 마."
   폴더마다 2회(독립 실행). Q01 먼저 2회 → JSON 못 읽으면 멈추고 보고 → 나머지.

4. 집계 $OUT/aggregate.py → $OUT/aggregate-out.md:
   - 문항별: 키, 기출/우리, 분야(2회 중 같은 값, 갈리면 둘 다), 점수, 회차별 L·S·M·K·N·지킴 여부, 문항 판정(지킴/안 지킴/반), 예측 맞음 여부, 정답 일치(점검기 answer = 정답).
   - CHECKLIST 의 "예측과 판정" 절을 그대로 계산: 전체(기출만 / 우리만 / 합쳐서 세 줄), 유형별(기출+우리), 조건별 보조 표, 지문 쪽 질문(S = 예 비율 기출 vs 우리).
   - 판정 문구는 CHECKLIST 문구 그대로 쓴다.

5. 보고서 $SP/REPORT-hb11.md(측정만) + REPORT-hb11-human.md(쉬운 말: 맨 위에 전체 판정 문구와 유형별 문구, 예측이 빗나간 문항마다 키·점수·점검 결과 한 줄, 인문 새 기출 4개 점수).

6. 커밋·푸시(목록을 먼저 보여 준다): $HR/ (이 폴더의 새·바뀐 md), $OUT/, $SP/REPORT-hb11*.md.
   메시지: "고난도 보기: 사슬 규칙 점검표로 기출·우리 문항 점수 예측 (hb11)"
   push(force 금지). 거부되면 fetch 후 merge 하고 다시 push, 보고.

7. 보고하고 멈춘다: 전체 판정 문구, 유형별 문구, 조건별 표, 지문 쪽 비교, git log -1 --oneline, 푸시 결과.
```
