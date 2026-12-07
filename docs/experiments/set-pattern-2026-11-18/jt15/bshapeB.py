# jt14b(V5 §11, J14CLI 2-n): 판단 모양 점검(신호, codex 무료). MOCK-judgment-shape.md '질문 B' 그대로 + (1) {기출}/H-SHAPE.md + (2) 판의 지문·문항·정답(분해표·설계도 빼고) → {판}/{출력}(기본 shape-B.md)
# 사용: python3 bshapeB.py <판> <문서파일명> [출력파일]
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *
PAN, DOC = sys.argv[1:3]; OUTP = sys.argv[3] if len(sys.argv) > 3 else 'shape-B.md'; D = os.path.join(HERE, PAN); TG = os.path.join(HERE, '..', '..', '..', 'handoffs', 'strategy', 'twin-gen', 'jt14')
mock = open(os.path.join(TG, 'MOCK-judgment-shape.md'), encoding='utf8').read()
QB = re.search(r'(?m)^## 질문 B\s*\n([\s\S]*?)(?=\n## )', mock).group(1).strip()
src = open(os.path.join(D, DOC), encoding='utf8').read()
twin = '## 지문\n\n' + sec(src, '## 지문') + '\n\n## 문항\n\n' + sec(src, '## 문항') + '\n\n## 정답\n\n' + sec(src, '## 정답') + '\n'
hs = open(os.path.join(HERE, base(PAN), 'H-SHAPE.md'), encoding='utf8').read()
P = '작업 폴더의 H-SHAPE.md가 (1) 원본의 선지별 판단 모양 기록이고, TWIN.md가 (2) 쌍둥이 지문·문항(정답 포함)이다. 이 폴더의 파일 말고 다른 파일은 열지 말고 인터넷·API도 쓰지 마라. 쉬운 말로 한국어로 써라.\n\n' + QB + '\n'
a = codex(P, {'H-SHAPE.md': hs, 'TWIN.md': twin}, f'jt14b{PAN}shapeB.')
open(os.path.join(D, OUTP), 'w', encoding='utf8').write(f'# 판단 모양 점검(신호, 질문 B, {DOC}, codex gpt-6.1-sol, 새 세션)\n\n' + a.strip() + '\n'); print(PAN, DOC, [l for l in a.strip().split('\n') if l.strip()][-1][:100])
