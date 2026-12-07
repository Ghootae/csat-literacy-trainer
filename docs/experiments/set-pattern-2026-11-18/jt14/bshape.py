# jt14b(V5 §11, J14CLI 2-n): 원본 판단 모양 뽑기(codex, 무료). 원본 orig-sheet.md 만 보고 MOCK-judgment-shape.md '질문 A' 그대로 → {기출}/H-SHAPE.md, 정답·경쟁 선지(설계도 H절의 두 선지) 몫만 {기출}/H-SHAPE-lock.txt.
# 사용(저장소 루트): python3 docs/experiments/set-pattern-2026-11-18/jt14/bshape.py GM7|AU17
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *
G = sys.argv[1]; D = os.path.join(HERE, G); TG = os.path.join(HERE, '..', '..', '..', 'handoffs', 'strategy', 'twin-gen', 'jt14')
mock = open(os.path.join(TG, 'MOCK-judgment-shape.md'), encoding='utf8').read()
QA = re.search(r'(?m)^## 질문 A\s*\n([\s\S]*?)(?=\n## )', mock).group(1).strip()
src = open(os.path.join(D, 'orig-sheet.md'), encoding='utf8').read()
P = '작업 폴더의 SHEET.md(지문과 〈보기〉 문항, 정답 포함)만 본다. 이 폴더의 파일 말고 다른 파일은 열지 말고 인터넷·API도 쓰지 마라. 쉬운 말로 한국어로 써라.\n\n' + QA + '\n'
a = codex(P, {'SHEET.md': src}, f'jt14b{G}shapeA.')
open(os.path.join(D, 'H-SHAPE.md'), 'w', encoding='utf8').write(f'# {G} 원본 판단 모양(codex gpt-6.1-sol, 원본만 보고, MOCK-judgment-shape.md 질문 A)\n\n' + a.strip() + '\n')
bp = open(os.path.join(D, 'BP.md'), encoding='utf8').read(); H = bp[bp.index('## H.'):bp.index('## I.')]
ans = re.search(r'(?m)^###\s*정답\s*([①②③④⑤])', H).group(1); comp = re.search(r'(?m)^###\s*경쟁[^\n①-⑤]*([①②③④⑤])', H).group(1)
blocks = {}; cur = None
for l in a.strip().split('\n'):
    m = re.match(r'^\W*([①②③④⑤])\W*(.*)$', l.strip())   # '①' 한 줄 뒤 줄들, 또는 '① 근거의 꼴: …' 한 줄 머리 둘 다
    if m: cur = m.group(1); blocks[cur] = [m.group(2)] if m.group(2) else []
    elif cur: blocks[cur].append(l)
assert ans in blocks and comp in blocks, f'선지 블록 못 읽음: {list(blocks)}'
lock = f'[정답 {ans}]\n' + '\n'.join(blocks[ans]).strip() + f'\n[경쟁 선지 {comp}]\n' + '\n'.join(blocks[comp]).strip() + '\n'
open(os.path.join(D, 'H-SHAPE-lock.txt'), 'w', encoding='utf8').write(lock); print(G, '정답', ans, '경쟁', comp, len(lock))
