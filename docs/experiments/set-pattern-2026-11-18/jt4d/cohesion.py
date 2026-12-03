# jt4d 1단계 응집 점검. 사용: python3 cohesion.py <문서경로> <출력경로>. 재료 = 〈보기〉만(선지는 주지 않는다).
import sys, re, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *
doc, outp = sys.argv[1], sys.argv[2]; src = open(doc, encoding='utf8').read()
body, ch = bogi_and_choices(sec(src, '## 문항')); assert body
Q = ('아래 글만 읽고 답하라. 작업 폴더의 SHEET.md 가 그 글이다. 이 폴더의 파일 말고 다른 파일은 열지 말고 인터넷·API도 쓰지 마라. 쉬운 말로 한국어로 써라.\n'
     '(1) 누가 누구에게 왜 무엇을 했는지 세 줄로 다시 말하라. (2) 등장하는 사람·회사마다: 정체(무엇 하는 누구인지), 다른 인물과의 관계, 이 장면에 있는 까닭이 글에 적혀 있는가(있음/없음, 없으면 무엇이 빠졌나). (3) 행동마다 그럴 만한 까닭이 보이는가(안 보이는 행동 목록). (4) 따옴표 대사가 있는가. (5) 한 낱말이 두 뜻으로 읽히는 곳(예: 수치와 대금). (6) 한 문장에 판정 재료가 될 사실이 둘 이상 묶인 곳. (7) 이야기와 상관없이 특이한 장소·직업·물건. (8) 글을 처음 읽는 고등학생이 상황을 한 번에 따라갈 수 있는가(예/아니오, 한 줄 이유).\n'
     '맨 마지막 줄에 정확히 "요약: (2)없음=N (4)있음=예|아니오 (8)=예|아니오" 형식으로 적어라(N은 (2)에서 "없음"으로 답한 칸의 수).')
a = codex(Q, {'SHEET.md': body + '\n'}, 'jt4dcoh.')
m = re.search(r'요약:\s*\(2\)\s*없음\s*=\s*(\d+)\s*\(4\)\s*있음\s*=\s*(예|아니오)\s*\(8\)\s*=\s*(예|아니오)', a)
if m: n2, q4, q8 = int(m.group(1)), m.group(2), m.group(3); fail = n2 > 0 or q4 == '예' or q8 == '아니오'; why = f'(2)없음 {n2}칸, (4)따옴표 대사 {q4}, (8)따라갈 수 있음 {q8}'
else: fail = None; why = '요약 줄을 읽지 못함'
verdict = {True: '응집 점검 실패', False: '응집 점검 통과', None: '판정 불가(요약 줄 없음)'}[fail]
open(outp, 'w', encoding='utf8').write(f'# 응집 점검 ({os.path.relpath(doc)}) — codex gpt-6.1-sol 새 세션, 〈보기〉만\n\n- 기준(미리 정함): (2)에 없음이 하나라도, 또는 (4) 있음, 또는 (8) 아니오 → 실패\n- 읽은 값: {why}\n- **결론: {verdict}**\n\n## 〈보기〉 ({len(body)}자)\n\n{body}\n\n## codex 응답\n\n{a.strip()}\n')
print(os.path.basename(os.path.dirname(doc)), verdict, why)
