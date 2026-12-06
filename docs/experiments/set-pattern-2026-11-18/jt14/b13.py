# v5.1 7-13: 함정 전용 문장(신호, codex 무료). b11.py 를 본뜸. 프롬프트는 v51-mock/MOCK-RESULT.md 끝 절 '7-13 질문' 그대로. 경쟁 선지 번호는 문서의 '## 경쟁 선지'(없으면 설계도 H절).
# 사용: python3 b13.py <판|기출> <문서> <접미사> [경쟁 선지 번호]   → {판}/b13{접미사}.md. 신호만: 판 통과에 넣지 않는다.
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *
PAN, DOC, suf = sys.argv[1], sys.argv[2], (sys.argv[3] if len(sys.argv) > 3 else ''); D = os.path.join(HERE, PAN)
src = open(os.path.join(D, DOC), encoding='utf8').read(); CI = '①②③④⑤'
if len(sys.argv) > 4: comp = int(sys.argv[4])
elif sec(src, '## 경쟁 선지', required=False): comp = CI.index(re.search(r'[①②③④⑤]', sec(src, '## 경쟁 선지')).group(0)) + 1
else:
    bp = open(os.path.join(HERE, base(PAN), 'BP.md'), encoding='utf8').read(); H = bp[bp.index('## H.'):bp.index('## I.')]
    m = re.search(r'^#{3,5}[^\n]*경쟁[^\n①-⑤]*([①②③④⑤])', H, re.M) or re.search(r'경쟁\s*(?:선지|오답)[^\n①-⑤]{0,20}([①②③④⑤])', H); assert m, '설계도 H절에서 경쟁 선지 번호를 못 읽음'; comp = CI.index(m.group(1)) + 1
P = ('작업 폴더의 SHEET.md(지문과 〈보기〉 문항)를 보고 검사한다. 문항을 고치지 마라. 이 폴더의 파일 말고 다른 파일은 열지 말고 인터넷·API도 쓰지 마라. 쉬운 말로 한국어로 써라.\n'
     f'이 문항의 경쟁 선지는 {CI[comp - 1]}번이다.\n'
     '점검 7-13 함정 전용 문장: 지문과 〈보기〉의 문장 가운데, 경쟁 선지 하나(위에 적힌 경쟁 선지)를 풀 때만 필요하고 다른 선지·앞뒤 설명·지문 흐름 어디에도 쓰이지 않는 문장이 있는가?\n'
     '- 각 후보 문장마다: 문장 인용, 그 문장이 쓰이는 선지 번호들, 지문 흐름(앞뒤 문단의 설명)에서 하는 역할이 있는지.\n'
     '- 마지막 줄에 결론 하나: "함정 전용 문장 있음: <문장>" 또는 "함정 전용 문장 없음".\n'
     '억지로 찾지 말고, 실제로 그 문장이 다른 곳에 쓰이면 \'없음\'으로 판정한다. 300단어 이내.\n')
a = codex(P, {'SHEET.md': sheet_of(src)}, f'jt14{PAN}b13{suf}.')
last = [l for l in a.strip().split('\n') if l.strip()][-1].replace('*', '').strip()
assert re.match(r'함정 전용 문장 (있음|없음)', last), '7-13 마지막 줄 형식: ' + last[:80]
open(os.path.join(D, f'b13{suf}.md'), 'w', encoding='utf8').write(f'# 7-13 함정 전용 문장(신호, 경쟁 선지 {CI[comp - 1]})\n\n' + a.strip() + '\n')
print(PAN, suf, last[:100])
