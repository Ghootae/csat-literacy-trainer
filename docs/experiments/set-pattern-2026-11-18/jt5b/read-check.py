# jt5b 검사 R(읽기, 한 세션). 사용: python3 read-check.py <src|new> . src = jt5/C2/chosen.md(고치기 전), new = rewrite.md. 지문만 줌(문항·정답 없음).
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *
W = sys.argv[1]; doc = open(SRC_PATH if W == 'src' else os.path.join(HERE, 'rewrite.md'), encoding='utf8').read()
PASSAGE = '## 지문\n\n' + sec(doc, '## 지문') + '\n'
HEAD = '작업 폴더의 PASSAGE.md(지문)를 보고 아래 검사를 한다. 지문을 고치지 마라. 이 폴더의 파일 말고 다른 파일은 열지 말고 인터넷·API도 쓰지 마라. 쉬운 말로 한국어로 써라.\n\n'
P = HEAD + '[검사 R 읽기]\n고등학생 독자로서 [지문]을 처음 읽는다. 뜻을 모르거나 무엇을 가리키는지 헷갈리거나 두 번 읽어야 한 문장을 모두 적고, 문장마다 이유 한 줄. 마지막에 그런 문장 수.\n'
a = codex(P, {'PASSAGE.md': PASSAGE}, f'jt5bR{W}.')
open(os.path.join(HERE, f'R-{W}.md'), 'w', encoding='utf8').write(f'# 검사 R 읽기 ({"고치기 전 SRC" if W == "src" else "고친 rewrite"} 지문, codex gpt-6.1-sol, 새 세션)\n\n' + a.strip() + '\n'); print(W, len(a))
