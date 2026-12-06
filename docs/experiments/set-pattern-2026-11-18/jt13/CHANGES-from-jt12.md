# jt13 스크립트: jt12 에서 바꾼 곳 (2026-12-06)

기준 절차 v5. V5 에 없는 것은 V4. '해석'은 지시 문장에 없어 문서의 뜻으로 정한 것.

## 파일
- jt12 스크립트·재료를 복사(장부·산출물·topics.md·codex 로그·KEY-read.md·CHANGES 는 제외). 이름 jt12 → jt13(경로, codex 접두사, 출력 제목).
- 새로: CURRIC.md(CURRICULUM-concepts-2022.md 복사), MAP-{H,L,S}.txt(topic-map/TOPIC-MAP-{hum,law,sci}.md 복사), b11.py(v5-mock/run/b11.py, 접두사 jt13), orig-b11.py, cost-plan.md.
- {기출}/: jt12 의 BP.md·ORIG.txt·banned-own.md·orig-sheet.md·orig-solve.md·orig-solve.json·orig-bogi-conflict.md·R-orig.md·gate-rules.{txt,json} 복사.
- banned-topics.md: jt12 것 전부 + jt12 여섯 판의 주제 이름 9개(각 기출 topics.md) + v5 무료 시험 주제 셋.
- 그대로: CHAIN.txt, E.txt, EX1~3.txt, RULES.txt, RULES8.txt, TITLES-*.txt, V4-*.txt, style-*, v4-extract.py. check.py·code-check.py·dispute.py·explain.py·extra.py·read-check.py 는 이름만.

## call.mjs
- 상한: CAP 12, STOP_AT 11.6, PANCAP 3.0(1차는 환경 변수 CAP=6 STOP_AT=6). 예약액은 jt12 값 그대로(o-L1 등은 STEP 이 o 라 같은 값).
- CURRIC·MAP·OSTEP(GS12 2, BL 2, PL10 0)·STEPDEF 상수, 개요 (0)절, 개요 끝의 [교과 개념표]·[주제 지도], r·rr 의 Q9(나) 덧붙임과 [교과 개념표](v5-mock/run/call.mjs 그대로).
- (0)절 단계 한도 문장을 V5 1절 문장으로 바꿈("설계도 F절 '옮길 판단 구조'를 옮길 수 있는 후보만 남기고 … 단계 한도는 없다 …").
- 환경 변수 LEVEL(L0~L3).
- L1 이상: 개요의 [주제 지도]와 (0)절 지도 문장을 빼고 '지도 밖이어도 된다' 문장. 해석: 지도가 없으므로 후보 표의 '지도 번호' 칸도 뺌. 단계 정의·고르는 순서는 L0 과 같음.
- L2 이상: LOCK 끝에 "'실제 판단 종류'는 정답에만 적용" 문장(o2·w·f·g). 개요 (6)과 r·rr Q4 의 H절 판단 종류 요구를 L2 경쟁 선지 문장으로. 2번 범위(SCOPE) 끝에 같은 문장.
- 해석: o 프롬프트에는 LOCK 상수가 없어 L2 는 (6) 교체로 적용. (6)·Q4 의 "경쟁 선지 판정이 정답 판정을 대신하지 않는/드러나지 않는" 부분은 남김.
- 해석: L2 Q8 은 역할 문장·거짓 자리(두 선지)·정답의 실제 판단 종류·비교 축은 H절과 같아야 하고, 경쟁 선지 판단 종류만 L2 문장으로.
- L3: LOCK 을 문항 유형·발문 방향 LOCK 으로(L3 문장 + "문항 유형과 발문 방향, 정답·경쟁 선지 번호, 〈보기〉의 값은 바꾸지 않는다" + D절 문장). r·rr Q1·Q2·Q3·Q8 은 L3 문장으로 판정, Q8 에 "'H절과 같은지'는 판정하지 않음".
- 해석(L3 가 L2 와 같아지지 않게): 개요 (5)·(7)·(13)의 H절과 같게 하라는 요구를 L3 문장으로, (9)·(13)의 'H절과 같은지'는 적되 판정하지 않음. (6)은 L2 문장 그대로(H절 요구가 이미 없음).
- 해석: L3 의 2번 범위(SCOPE) = V5 4절 표 L3 칸(문항 유형·발문 방향·분야·난도 + 〈보기〉 적용 + L2 경쟁 선지) + V4 의 '나머지 세 선지' 문장.
- 해석: L3 의 f·g "H절 '비교 축'이 정답 판정에 필요하도록" 문장을 L3 문장으로. 다시 쓰기(w -r2)의 "설계도 H절과 LOCK 은 그대로 지킨다"는 "LOCK 은 그대로 지킨다"로.
- 쓰기: '다시 쓰기' 문장과 지난 판 점검 재료는 WR 이 -r2 로 끝날 때만(-L1 은 그 단계의 첫 쓰기). 재료 파일은 단계마다 rewrite-input.txt, rewrite-input-L1.txt, -L2, -L3.

## run.py
- 단계 고리 L0(tr ''·'-r2', wr ''·'-r2') → L1·L2·L3(tr '-Ln', wr '-Ln'·'-Ln-r2'). 개요 통과 판이 없거나 쓰기 다시까지 통과 판이 없으면 다음 단계, L3 에서도 없으면 멈춤. LEVEL 을 call.mjs·점검 스크립트에 넘김.
- level.txt(지금 단계), path.txt 에 단계 이름. '한 번에/표현만'은 통과한 단계 안의 길로 정함. gate.txt 에 단계마다 '통과 판 없음' 한 줄.
- sufof 정규식이 -L1~-L3, -Ln-r2 를 받음. REWRITE 대기 파일은 단계마다(위).
- approved.md·paras.txt 는 단계마다 덮어씀. 해석: 승인 개요 사본은 approved-L0.md(L0 첫 주제)·approved-r2.md·approved-L1.md …. 문단 수를 못 읽을 때 사람이 적는 파일은 paras-in{tr}.txt(paras.txt 는 앞 단계 값이 남을 수 있어서).
- 정답 근거 다듬기·8b 는 판마다 한 번(단계가 바뀌어도 다시 열지 않음).
- 앞 단계 주제는 {기출}/topics.md 에 쌓이므로 다음 단계 금지 목록에 들어감(jt12 방식 그대로).
- 7-11: checks()·8b 점검에 b11.py, judge() 에 '7-11'(결론이 '정오가 갈리는 모호함'으로 시작하면 실패), 점검 줄에 결론. gate-rules.json 의 use711(없으면 true)이 false 면 줄에만 적음.
- 정오가 갈리면 marks 에 선지·낱말마다 한 줄(번호·낱말을 못 가르면 결론 글 그대로). 해석: use711 이 false 인 기출은 marks 에도 넣지 않음(보고만).

## struct.py (7-4)
- LEVEL. L2·L3: S2 첫 질문을 L2 경쟁 선지 문장으로(정답 판정을 대신하지 않았는가는 그대로). L3: S1·S2·S5 는 신호(실패 아님), '구조 통과/실패'는 S3·S4 만.

## bp.py · orig-b11.py · make_read.py
- bp.py: 설계도 생성과 gate-rules 새로 쓰기를 뺌. BP.md 의 H절 비교 축 확인만(gate-rules 는 jt12 복사본).
- orig-b11.py: 원본에 b11 → {기출}/orig-b11.md, 정오가 갈리면 gate-rules.json 에 "use711": false, gate-rules.txt 에 한 줄.
- make_read.py: seed 20261213-{판}-{k}. 가/나 판이 둘 이상인데 '가'가 한쪽만이면 k 를 올림(k=0 뒤 최대 20번), 그래도면 판 순서대로 번갈아. 순서는 해설을 부르기 전에 정함. 키에 판마다 seed. 출력 READ-jt13-ghootae.md. 금칙어에 v5·L0~L3·단계.
- (메인 세션, 해석) call.mjs PRIORITYL: L2·L3 의 o·r·o2 [조건 우선순위] 2번 줄을 V5 4절 표에 맞춤(L2 덧붙임, L3 바꿈). 이유: V4 원문의 "경쟁 선지(설계도 H절)"가 남으면 단계 풀기와 어긋남. V5 머리말 "어긋나면 이 문서가 앞선다".
