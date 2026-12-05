# jt12 스크립트: jt11 에서 바꾼 곳 (2026-12-05)

기준 절차 v4. 이번 실행 범위는 v1 판 셋(GS12-v1, BL-v1, PL10-v1)만.

## 파일
- 복사해 수정: call.mjs, common.py, bp.py, run.py, check.py, code-check.py, dispute.py, extra.py, explain.py, make_read.py, read-check.py.
- struct.py 는 jt11 것이 아니라 jt9 것을 복사해 수정.
- 그대로 복사: CHAIN.txt, E.txt, EX1~3.txt, RULES.txt, RULES8.txt, TITLES-{H,L,S}.txt, style-{H,L,S}.md, style-sources.md, {기출}/banned-own.md.
- 가져오지 않음: V3-*.txt, style.py(말투 검사), jt11 의 장부·산출물·topics.md.
- 새로: v4-extract.py(V4 원문 단락을 글자 그대로 떼어 V4-*.txt 로 저장·확인), V4-{F,T1,LAW,PRIORITY,TABLE,SCOPE,8B}.txt.
- 재사용 자료: jt9/{기출}/ORIG.txt·orig-sheet.md·orig-solve.md·orig-solve.json·orig-bogi-conflict.md·R-orig.md, jt9/{GS12,BL}/BP.md.

## call.mjs
- 상한: 전체 $8.5, 장부 멈춤선 $8.2, 판당 $1.8. 호출별 예약액은 jt11 값 그대로.
- bp1: jt9 프롬프트 + V4 5절 F절 단락(V4-F.txt). V3 F절·H절 안내, F절 제목 형식 지정, "형식 예시의 F절은 옛 꼴" 줄을 뺌.
- bp2·bp3: jt9 프롬프트 그대로(bp2 는 P1~P7). F절 검토 질문과 '## F절 검토'를 뺌.
- 긍정 발문의 경쟁 선지 문구: V3 의 바꾼 문구를 버리고 jt9 문구로 되돌림.
- 사슬 규칙의 예외(V3-CHEX)를 o·o2·w 에서 뺌.
- T-1·우선순위·개요 검토 결론 표: V4 원문(V4-T1, V4-PRIORITY, V4-TABLE)으로 바꿈.
- BL: 주제 고르기(o)와 개요 검토 Q9 에 V4 5절 '법 주제' 줄(V4-LAW)을 그대로 넣음.
- 개요 검토(r·rr): V4 2절 '2번(문항 짜임)이 보는 범위' 문장을 넣음. Q1·Q7 을 지시문 문장으로 바꾸고 Q9 에 (라)를 덧붙임. "1번의 경계" 줄(V4 에 없음)을 뺌.
- F절 설명 한 줄(FSPLIT)을 V4 의 두 부분 이름으로 바꿈.
- f·g: 건너뛰는 길 점검 재료를 뺌. 얕아짐 표시의 비교 축을 개요 (13)에서 설계도 H절 '비교 축'으로.
- rw(8b): V4 부록 A 원문(V4-8B)으로 바꾸고 [표현 규칙] E 를 넣음.

## common.py · bp.py
- q_skip(V3 질문 읽기)을 뺌. h_axis(H절과 그 비교 축, jt9 방식)를 더함. F절 형식 확인의 머리 꼴을 목록 기호까지 허용.
- bp.py: BP.md 가 이미 있으면(GS12·BL) 호출·F절 형식 확인 없이 H절 비교 축만 확인. 새로 만들면(PL10) F절 두 부분·표·H절 비교 축 확인. orig-skip 을 돌리지 않음. 문 규칙은 jt9 원본 7-6·7-7.

## struct.py (7-4)
- jt9 문안(7a, 7b S1~S5, S1 은 H절 '비교 축', 사슬 판 S3 은 J9CLI E)에서 시작. jt11 의 새 주제 대응 안내·개요 (13) 치환은 쓰지 않음.
- S3 두 조항을 '신호로 적음(실패 아님)'으로 바꾸고 S3 실패 기준 한 문장을 더함.
- 두 신호를 코드가 읽도록 마지막 줄 형식(S3신호 보기없이둘 / 같은판단둘)을 더함.

## run.py
- BPH.txt = 설계도 H절, axis.md = H절 '비교 축'(7-4·7-8, jt9 방식).
- 7-4 '건너뛰는 길' 점검을 모두 뺌.
- 판 통과 = 7-1·7-3·7-4·7-5·7-7, 이어서 7-6(마지막 풀이). 7-8 '얕아짐'은 신호만(쓰기 다시로 보내지 않음, 앞 판 보관 규칙 삭제). 점검 줄에 S3 신호를 적음.
- 8b: 점검은 7-1·7-3·7-5·7-7 과 코드(발문·선지 글자, 수치 달라짐: 사라짐·새로 생김)만. 7-4·7-8, 전후 대응, 견본 전재, 연속 4어절, 말투 검사, 전후 읽기 걸림을 뺌.
- 8b 신호(gate.txt, code8b.md): 7-3 과장·확인 못 함 개수 전→후, 사라진 용어(용어표 '남김' 낱말), 길이 비율. 용어 사라짐은 채택 불가에서 신호로. 용어표가 없으면 멈추지 않고 '확인 못 함'.

## extra.py · make_read.py · 기타
- extra.py: skip·fact8b·copy8b 종류를 뺌.
- make_read.py: 인자로 준 판 번호만(기본 v1), seed 20261212, 출력 READ-jt12-ghootae.md. 경쟁 선지 번호 읽기에 보조 패턴, 금칙어에 v4 추가.
- check.py·dispute.py·read-check.py·explain.py·code-check.py: 이름(jt12)만.

## 금지 목록
- banned-topics.md = jt11/banned-topics.md 전부 + jt11 여섯 판의 주제 12개. 기출별 banned-own.md(jt9·jt10 주제)는 jt11 것 그대로.
- (메인 세션) call.mjs 의 CAP·STOP_AT 을 환경 변수로 덮을 수 있게 함. 1차는 CAP=4.5 STOP_AT=4.5(지시문 "1차 끝" 상한), 2차는 기본값(8.5·8.2).

## 2차(2026-12-05)
- common.py `sec`, call.mjs `part`: 제목을 줄 맨 앞의 것만 읽도록 고침(Ghootae A 선택). 이유: 1차 BL-v1 8b 출력의 '## 바꾼 곳' 아래 '### 지문' 을 '## 지문' 으로 읽어 바꾼 곳 목록이 지문 자리에 조립됨. 1차 BL-v1 8b 되돌림은 읽기 오류 때문이었다(모델의 '## 지문' 은 정상 문단 글).
- BL-v1: 1차 8b 조립·점검 산출물을 BL-v1/round1-8b-misread/ 로 옮기고, 받은 rw.md 를 다시 조립해 점검만 다시 함(8b 재호출 없음, 지시문의 '8b 만 한 번 다시' 대신 A).
- run.py 8b 형식 검사(지시문 2차): '## 지문' 의 글머리표 줄·'→'·길이 전 대비 0.8~1.25 밖이면 문장을 덧붙여(call.mjs RWFIX) 한 번만 다시. 기록 8b-format.txt, 첫 출력 rw-fmt1.md.
- call.mjs bp3: V4 F절 단락과 "검토 제안이 이 F절 규칙…맨 끝에 적는다." 를 덧붙임(지시문 2차). PL10 은 1차 c1·c2 를 두고 고치기만 다시. 1차 것은 PL10/*-round1*.
- 긍정 발문의 경쟁 선지 문구는 바꾸지 않음(지시문에 없음).
