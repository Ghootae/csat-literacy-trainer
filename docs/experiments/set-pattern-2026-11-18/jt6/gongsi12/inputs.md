# gongsi12 호출별 들어간 파일 (jt6a)
- 공통 규칙: docs/handoffs/strategy/twin-gen/jt6/RULES-8-general.md (제목 1행만 제거, 나머지 전문) → gongsi12/RULES.txt
- 원본: gongsi12/ORIG.txt
- 형식 예시: docs/handoffs/strategy/twin-noja16/BP-gen.md, docs/handoffs/strategy/twin-drug19/BP-gen.md (대상 기출 이름 줄 제거) → gongsi12/EX1.txt, EX2.txt (줄 제거 기록: cuts.md)
- c1: 위 + 지시문 → bp-api/prompt-c1.txt (실제 전송본)
- c2: bp-api/c1.md + ORIG.txt (bp-api/prompt-c2.txt)
- c3: ORIG.txt + RULES.txt + bp-api/c1.md + bp-api/c2.md (bp-api/prompt-c3.txt)
- 넣지 않음: 대상 기출 손 설계도·STEP*.md, jt1~jt4d 출력, 이전 쌍둥이, Ghootae 시뮬레이션 노트
