# jt14b(J14CLI 2-m): 7-15 억지 문장 블라인드 점검(신호, codex 무료). MOCK-7-15.md '질문 (b15.py 프롬프트에 그대로, 2차 질문)' 절 그대로 + 줄 '## 글' + 지문 본문만([n문단] 표지 지움).
# 사용: python3 b15.py <판|기출> <문서파일명> <출력파일>   (원본은 orig-sheet.md)
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *
PAN, DOC, OUTP = sys.argv[1:4]; D = os.path.join(HERE, PAN); TG = os.path.join(HERE, '..', '..', '..', 'handoffs', 'strategy', 'twin-gen', 'jt14')
mock = open(os.path.join(TG, 'MOCK-7-15.md'), encoding='utf8').read()
Q = re.search(r'(?m)^## 질문 \(b15\.py[^\n]*\n([\s\S]*)$', mock).group(1).strip()
psg = re.sub(r'(?m)^\[\d+문단\]\s*', '', sec(open(os.path.join(D, DOC), encoding='utf8').read(), '## 지문')).strip()
P = '작업 폴더의 TEXT.md를 본다. 이 폴더의 파일 말고 다른 파일은 열지 말고 인터넷·API도 쓰지 마라. 쉬운 말로 한국어로 써라.\n\n' + Q + '\n\n## 글\n\n(글은 TEXT.md 에 있다.)\n'
a = codex(P, {'TEXT.md': psg + '\n'}, f'jt14b{PAN}b15.')
last = [l for l in a.strip().split('\n') if l.strip()][-1].replace('*', '').strip()
assert re.match(r'억지 문장 (있음|없음)', last), '7-15 마지막 줄 형식: ' + last[:80]
open(os.path.join(D, OUTP), 'w', encoding='utf8').write(f'# 7-15 억지 문장 블라인드 점검(신호, {DOC} 지문 본문만, codex gpt-6.1-sol, 새 세션)\n\n' + a.strip() + '\n'); print(PAN, DOC, last[:100])
