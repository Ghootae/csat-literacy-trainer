# jt4c 4단계 되돌림 규칙. draft 구조 통과 + final 구조 실패 → draft 가 최종. 그 외 final. chosen.md = 고정 지문 + 선택 문서의 나머지 구역.
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *
PAN = sys.argv[1]; D = os.path.join(HERE, PAN)
def concl(f):
    t = open(os.path.join(D, f), encoding='utf8').read(); m = re.search(r'## 결론\s*\n+([^\n]+)', t); return (m.group(1).strip() if m else '?')
cd, cf_ = concl('struct-check.md'), concl('struct-check-final.md')
passd, passf = cd.startswith('구조 통과'), cf_.startswith('구조 통과')
which = 'draft' if (passd and not passf) else 'final'
src = open(os.path.join(D, which + '.md'), encoding='utf8').read()
parts = ['## 지문\n\n' + PASSAGE] + [f'## {h}\n\n' + sec(src, '## ' + h) for h in ['문항', '정답', '경쟁 선지', '분해표', '사건표', '크기'] if sec(src, '## ' + h, required=False)]
open(os.path.join(D, 'chosen.md'), 'w', encoding='utf8').write('\n\n'.join(parts) + '\n')
note = f'draft 7b: {cd} / final 7b: {cf_} / 최종 = {which}' + (' (되돌림)' if which == 'draft' else '')
open(os.path.join(D, 'chosen-source.txt'), 'w', encoding='utf8').write(note + '\n'); print(PAN, note)
