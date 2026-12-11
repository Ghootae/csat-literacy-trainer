# jt24 스크립트: jt21 에서 바뀐 곳 (CLI-jt24-science-experiment.md 2단계, 2026-12-11)

jt21 스크립트 전부를 복사(장부·판 폴더·로그·codex 잠금·end/·end-a/·end-b/·CHANGES·PICKS·READ 제외, cycle/ 은 건드리지 않음)하고 경로 `jt21` → `jt24` 로 바꿨다. 판 이름 = S11-v1, 기출 폴더 = `jt24/S11`. 장부 = `jt24/cost-ledger.jsonl`(새 장부, 싸이클 장부 `jt24/cycle/cost-ledger.jsonl` 와 따로).

- `common.py`: STEM 에 S11=pos(긍정 발문 "가장 적절한 것"), STYLEOF 에 S11=S.
- `call.mjs`: 판 이름 정규식·`CS`(v5.3 흐름 켬)에 S11 추가. FIELD S11=과학, `POS` 에 S11 포함, SL S11=S. LAW 는 GM7 에만 켜지므로 꺼짐. OSTEP(원본 주제의 교과 거리, 신호용) S11=3: CURRIC.md 의 과학 과목(통합과학·화학·물질과 에너지·화학 반응의 세계)에 압전 효과·진동 주파수·질량 측정 항목이 없고 기체 법칙(12물에01-01)에도 바로 닿지 않아 V5 1절 정의의 '3+(닿지 않음)'.
- `call.mjs`(새 상수 `EXPNOTE`, S11 만): 설계도 bp1 프롬프트(POSNOTE 뒤)와 개요 (3)절 뒤에 한 문장 — 원본 〈보기〉는 측정·관찰 서술, 연구자의 목적·개입 순서 없음, 수치 없음, 맨 끝 '(단, …)' 변인 고정 괄호가 원본의 특징이라 설계도 E·H절과 개요에 적는다(새 규칙 아님, CLI-jt24 1단계).
- `run.py`: `CS` 에 S11 추가(읽고 고치기·쓰기 다시 입력·7-15·shape-B·fact_unsure).
- `prep21.py`: SETS 에 S11(69bc23328937cf1455195b3f, 11번) 추가, 출력 경로 jt24. (jt21 로 잘못 한 번 써서 만든 jt21/S11 두 파일은 jt24/S11 로 옮기고 지움. jt21 기존 파일은 건드리지 않음.)
- `make_read.py`: 기출 목록 S11 하나, 경로 jt24(이번 지시 범위에서는 돌리지 않음).
- 상한: 1차 생성 장부 CAP=5, STOP_AT=4.8, PANCAP=5(환경 변수).
- 그 밖(V5 §1~§14, 단계 L0~L3)은 jt21 그대로.
