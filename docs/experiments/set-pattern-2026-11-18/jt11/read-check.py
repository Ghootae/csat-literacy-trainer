# jt11 검사 R(읽기, 새 세션). jt9/read-check.py 문구 그대로. 사용: python3 read-check.py <판> <문서파일명(## 지문)> <출력파일>
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *
PAN, DOC, OUTP = sys.argv[1:4]; D = os.path.join(HERE, PAN)
psg = sec(open(os.path.join(D, DOC), encoding='utf8').read(), '## 지문')
HEAD = '작업 폴더의 PASSAGE.md(지문)를 보고 아래 검사를 한다. 지문을 고치지 마라. 이 폴더의 파일 말고 다른 파일은 열지 말고 인터넷·API도 쓰지 마라. 쉬운 말로 한국어로 써라.\n\n'
P = HEAD + '[검사 R 읽기]\n고등학생 독자로서 [지문]을 처음 읽는다. 뜻을 모르거나 무엇을 가리키는지 헷갈리거나 두 번 읽어야 한 문장을 모두 적고, 문장마다 이유 한 줄. 마지막에 그런 문장 수.\n'
a = codex(P, {'PASSAGE.md': '## 지문\n\n' + psg + '\n'}, f'jt11R{PAN}.')
open(os.path.join(D, OUTP), 'w', encoding='utf8').write(f'# 검사 R 읽기 ({DOC} 지문, codex gpt-6.1-sol, 새 세션)\n\n' + a.strip() + '\n'); print(PAN, DOC, len(a))
