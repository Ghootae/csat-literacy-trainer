# jt14b(V5 §12 단계 1·3): 읽고 고치기의 블라인드 읽기(codex, 무료). mock-readfix/QR.md 그대로 + 지문 본문과 〈보기〉만(발문·선지·설계도·판 이름 빼고). 마지막 줄 "걸리는 곳 있음: N개(확신 높음 M개)" 또는 "걸리는 곳 없음".
# 사용: python3 rf-read.py <판|기출> <문서파일명> <출력파일>   (원본은 orig-sheet.md)
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *
PAN, DOC, OUTP = sys.argv[1:4]; D = os.path.join(HERE, PAN); TG = os.path.join(HERE, '..', '..', '..', 'handoffs', 'strategy', 'twin-gen', 'jt14')
QR = open(os.path.join(TG, 'mock-readfix', 'QR.md'), encoding='utf8').read().strip()
src = open(os.path.join(D, DOC), encoding='utf8').read()
psg = re.sub(r'(?m)^\[\d+문단\]\s*', '', sec(src, '## 지문')).strip(); bg = bogi(sec(src, '## 문항'))
txt = '## 지문\n\n' + psg + '\n\n## 〈보기〉\n\n' + bg + '\n'
P = '작업 폴더의 TEXT.md(글과 〈보기〉)를 본다. 이 폴더의 파일 말고 다른 파일은 열지 말고 인터넷·API도 쓰지 마라. 쉬운 말로 한국어로 써라.\n\n' + QR + '\n\n(글과 〈보기〉는 TEXT.md 에 있다.)\n'
a = codex(P, {'TEXT.md': txt}, f'jt14b{PAN}rfread.')
last = [l for l in a.strip().split('\n') if l.strip()][-1].replace('*', '').strip()
assert re.match(r'걸리는 곳 (있음|없음)', last), '읽기 마지막 줄 형식: ' + last[:80]
open(os.path.join(D, OUTP), 'w', encoding='utf8').write(f'# 읽고 고치기 블라인드 읽기({DOC}, codex gpt-6.1-sol, 새 세션)\n\n' + a.strip() + '\n'); print(PAN, DOC, last[:100])
