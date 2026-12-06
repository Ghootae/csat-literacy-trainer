# jt13 읽기 묶음용 정답·해설(codex, 새 세션). 판 글마다 같은 문구 틀로 따로 쓴다. 사용: python3 explain.py <판|기출> <문서> <출력> <경쟁 선지 번호 1~5>
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *
PAN, DOC, OUTP, COMP = sys.argv[1:5]; D = os.path.join(HERE, PAN)
src = open(os.path.join(D, DOC), encoding='utf8').read(); SHEET = sheet_of(src); ANS = answer_no(src); C = '①②③④⑤'
a_, c_ = C[ANS - 1], C[int(COMP) - 1]; POS = STEM[PAN] == 'pos'; good, bad = ('적절', '부적절') if POS else ('부적절', '적절')
P = ('작업 폴더의 SHEET.md(지문과 〈보기〉 문항)를 보고 해설을 쓴다. 문항을 고치지 마라. 이 폴더의 파일 말고 다른 파일은 열지 말고 인터넷·API도 쓰지 마라. 쉬운 말로 한국어로 써라.\n\n'
     f'정답은 {a_}({good}), 경쟁 선지는 {c_}({bad})이다. 이 글과 문항 안의 내용만으로 해설한다. 글이나 문항의 품질에 대한 평가, 아쉬운 점, 다른 판에 대한 말은 쓰지 않는다. 아래 틀을 그대로 따르고 다른 말은 덧붙이지 않는다.\n\n'
     f'**해설 — 정답 {a_}**\n\n(3~5문장. 지문·〈보기〉의 어느 말을 어떻게 이어 판정하는지)\n\n**해설 — 경쟁 선지 {c_}**\n\n(3~5문장. 왜 끌리는지와 왜 {bad}인지)\n\n**해설 — 나머지 선지**\n\n| 선지 | 판정 | 근거(한두 문장) |\n|---|---|---|\n(나머지 세 선지 세 줄)\n')
a = codex(P, {'SHEET.md': SHEET}, f'jt13{PAN}explain.').strip()
assert a.startswith('**해설 — 정답') and '**해설 — 나머지 선지**' in a, '해설 틀 어긋남: ' + a[:100]
open(os.path.join(D, OUTP), 'w', encoding='utf8').write(f'- **정답:** {a_}\n- **경쟁 선지:** {c_} ({bad})\n\n' + a + '\n'); print(PAN, DOC, '해설', len(a))
