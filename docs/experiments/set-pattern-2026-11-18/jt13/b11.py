# v5 B: 7-11 선지 낱말 두 갈래 읽기. 사용: python3 b11.py <판> <문서> <접미사>
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *
PAN, DOC, suf = sys.argv[1], sys.argv[2], (sys.argv[3] if len(sys.argv) > 3 else ''); D = os.path.join(HERE, PAN)
src = open(os.path.join(D, DOC), encoding='utf8').read()
P = '작업 폴더의 SHEET.md(지문과 〈보기〉 문항)를 보고 검사한다. 문항을 고치지 마라. 이 폴더의 파일 말고 다른 파일은 열지 말고 인터넷·API도 쓰지 마라. 쉬운 말로 한국어로 써라.\n다섯 선지마다: 두 가지로 무리 없이 읽히는 낱말·구절이 있는가? 있으면 그 낱말, 두 읽기, 그리고 지문·〈보기〉에 비추어 두 읽기에서 그 선지의 정오(적절/부적절)가 달라지는가를 적어라. 억지스러운 읽기(평범한 수험생이 떠올리지 않을 읽기)는 적지 마라.\n맨 위 \'## 결론\'(모호함 없음 / 정오가 같은 모호함만: 선지 번호 / 정오가 갈리는 모호함: 선지 번호와 낱말).\n'
a = codex(P, {'SHEET.md': sheet_of(src)}, f'jt13{PAN}b11{suf}.')
open(os.path.join(D, f'b11{suf}.md'), 'w', encoding='utf8').write('# 7-11 선지 낱말 두 갈래\n\n' + a.strip())
print(PAN, suf, concl(a))
