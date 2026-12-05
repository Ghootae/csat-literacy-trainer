# jt10 새 점검(codex, 새 세션). 사용: python3 extra.py <판> <문서파일명> <출력파일> bogi|depth|ground
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *
PAN, DOC, OUTP, KIND = sys.argv[1:5]; D = os.path.join(HERE, PAN)
src = open(os.path.join(D, DOC), encoding='utf8').read(); SHEET = '## 지문\n\n' + sec(src, '## 지문') + '\n\n## 문항\n\n' + sec(src, '## 문항') + '\n'; ANS = answer_no(src); assert ANS, '정답 번호 없음'
HEAD = '작업 폴더의 SHEET.md(지문과 〈보기〉 문항)를 보고 아래 검사를 한다. 문항을 고치지 마라. 이 폴더의 파일 말고 다른 파일은 열지 말고 인터넷·API도 쓰지 마라. 쉬운 말로 한국어로 써라.\n\n'
stem = "이 문항의 발문은 " + ("'가장 적절한 것'" if STEM[PAN] == 'pos' else "'적절하지 않은 것'") + "을 묻는다. 출제자가 정한 정답은 " + str(ANS) + "번이다.\n"
files = {'SHEET.md': SHEET}
if KIND == 'bogi':
    P = HEAD + stem + "〈보기〉의 문장마다 (가) 그 문장을 쓰는 선지 번호 (나) 출제자가 정답이 아니라고 본 선지 가운데, 이 문장 때문에 정답과 같은 판정(발문 조건에 맞음)으로 읽힐 수 있는 선지가 있는지(있음/없음, 있으면 이유 한 줄)를 표로 적어라. 맨 위 '## 결론'(충돌 없음 / 충돌 있음: 문장과 선지).\n"
    title, pat = '7-7 〈보기〉 문장 충돌', r'충돌 (없음|있음)'
elif KIND == 'depth':
    files['AXIS.md'] = open(os.path.join(D, 'axis.md'), encoding='utf8').read()
    P = HEAD.replace('SHEET.md(지문과 〈보기〉 문항)를 보고', 'SHEET.md(지문과 〈보기〉 문항)와 AXIS.md([비교 축])를 보고') + stem + "[비교 축]은 출제자가 이 문항의 정답 판정에 필요하다고 정한 대조(또는 중간 고리)다. (1) 이 문항의 정답을 판정할 때 그 대조(중간 고리)를 실제로 거쳐야 하는가, 아니면 더 짧은 길(한 문장, 낱말 대조, 겉모양)로 정해지는가? (2) 닮은 짝이면 두 대상의 겉으로 같은 점이 이 문항에도 실제로 있는가? (3) 정답 판정과 경쟁 선지 판정 중 어느 쪽이 더 많은 단계를 거치는가? 맨 위 '## 결론'(깊이 유지 / 얕아짐: 이유).\n"
    title, pat = '7-8 정답 깊이(신호)', r'(깊이 유지|얕아짐)'
else:
    P = HEAD + stem + f"출제자가 정한 정답은 {ANS}번이다. 지문·〈보기〉 문장을 그대로 인용해 정답이 왜 발문 조건에 맞는지 보여라. 인용만으로 정해지지 않으면 '근거 부족'이라고 적어라. 맨 위 '## 결론'(근거 충분 / 근거 부족).\n"
    title, pat = '정답 근거 재확인', r'근거 (충분|부족)'
import re
a = codex(P, files, f'jt10{PAN}{KIND}.')
assert re.match(pat, concl(a)), KIND + ' 결론 형식: ' + concl(a)[:80]
open(os.path.join(D, OUTP), 'w', encoding='utf8').write(f'# {title} ({DOC}, 의도 정답 {ANS}번, codex gpt-6.1-sol, 새 세션)\n\n' + a.strip() + '\n'); print(PAN, DOC, KIND, concl(a)[:90])
