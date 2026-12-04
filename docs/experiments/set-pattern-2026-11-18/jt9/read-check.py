# jt9(jt8 복사) 복사본(jt7 과 같음, 임시 폴더 접두사만 jt8)
# jt7 11단계 검사 R(읽기, 한 세션). jt5b/read-check.py 문구 그대로. 사용: python3 read-check.py <판> <new|orig>. new = 판/chosen.md 지문, orig = 판/ORIG.txt 지문 부분([n문단] 라벨·(가)(나) 표지 줄만 뺌). 지문만 줌(문항·정답 없음).
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *
PAN, W = sys.argv[1], sys.argv[2]; D = os.path.join(HERE, PAN)
if W == 'new': psg = sec(open(os.path.join(D, 'chosen.md'), encoding='utf8').read(), '## 지문')
else:
    o = open(os.path.join(D, 'ORIG.txt'), encoding='utf8').read(); a = o.index('### 지문') if '### 지문' in o else o.index('## 지문'); b = o.index('#### 문항') if '#### 문항' in o else o.index('## 문항')
    psg = re.sub(r'^#+ 지문\s*', '', o[a:b].strip()); psg = re.sub(r'^\s*\([가나]\)\s*$', '', psg, flags=re.M); psg = re.sub(r'^\[\d+문단\]\s*', '', psg, flags=re.M); psg = re.sub(r'\n{3,}', '\n\n', psg).strip()
PASSAGE = '## 지문\n\n' + psg + '\n'
HEAD = '작업 폴더의 PASSAGE.md(지문)를 보고 아래 검사를 한다. 지문을 고치지 마라. 이 폴더의 파일 말고 다른 파일은 열지 말고 인터넷·API도 쓰지 마라. 쉬운 말로 한국어로 써라.\n\n'
P = HEAD + '[검사 R 읽기]\n고등학생 독자로서 [지문]을 처음 읽는다. 뜻을 모르거나 무엇을 가리키는지 헷갈리거나 두 번 읽어야 한 문장을 모두 적고, 문장마다 이유 한 줄. 마지막에 그런 문장 수.\n'
a = codex(P, {'PASSAGE.md': PASSAGE}, f'jt9R{PAN}{W}.')
open(os.path.join(D, f'R-{W}.md'), 'w', encoding='utf8').write(f'# 검사 R 읽기 ({"새 쌍둥이 chosen" if W == "new" else "원본"} 지문, codex gpt-6.1-sol, 새 세션)\n\n' + a.strip() + '\n'); print(PAN, W, len(a))
