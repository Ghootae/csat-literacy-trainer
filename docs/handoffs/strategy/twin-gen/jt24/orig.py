# jt14 원본 대조(V5 9·10절 + J9CLI H): 원본(orig-sheet.md)에 7-6 마지막 풀이(새 세션 둘), 7-7 〈보기〉 문장 충돌, 7-10 읽기 걸림(R), 7-11(b11), 7-12(표시), 7-14(표 형식)를 한 번씩, 7-13(b13)은 경쟁 선지 번호가 설계도 H절에 있어 --b13 로 설계도 뒤에.
# 원본이 걸린 점검은 그 기출에서 보고만: gate-rules.json 의 use76·use77·use711·use712·use714 를 false 로(7-14 는 '실패'일 때만). 7-13·7-10 은 신호라 규칙 없음.
# 사용(저장소 루트): python3 -u docs/experiments/set-pattern-2026-11-18/jt24/orig.py GM7 [--b13]   (이미 있는 산출물은 다시 부르지 않음)
import os, sys, json, subprocess
J = 'docs/experiments/set-pattern-2026-11-18/jt24'; sys.path.insert(0, J); from common import *
G = sys.argv[1]; D = f'{J}/{G}'; B13 = '--b13' in sys.argv
ex = lambda f: os.path.exists(f'{D}/{f}'); rd = lambda f: open(f'{D}/{f}', encoding='utf8').read()
def py(script, *args):
    r = subprocess.run(['python3', f'{J}/{script}', G, *args], capture_output=True, text=True)
    if r.returncode: sys.exit(f'[{G}] {script} {args} 실패: {(r.stderr or r.stdout)[-400:]}')
    print(f'[{G}]', (r.stdout.strip().split('\n') or [''])[-1][:200], flush=True)
if B13:
    if not ex('orig-b13.md'): py('b13.py', 'orig-sheet.md', '-orig'); os.rename(f'{D}/b13-orig.md', f'{D}/orig-b13.md')
    sys.exit(0)
if not ex('orig-solve.md'): py('check.py', 'orig-sheet.md', 'orig-solve.md', 'solve2')
if not ex('orig-bogi-conflict.md'): py('extra.py', 'orig-sheet.md', 'orig-bogi-conflict.md', 'bogi')
if not ex('R-orig.md'): py('read-check.py', 'orig-sheet.md', 'R-orig.md')
if not ex('orig-b11.md'): py('b11.py', 'orig-sheet.md', '-orig'); os.rename(f'{D}/b11-orig.md', f'{D}/orig-b11.md')
py('extra.py', 'orig-sheet.md', 'orig-marks.txt', 'marks'); py('extra.py', 'orig-sheet.md', 'orig-table.txt', 'table')
# jt15: 7-12 의 두 부분(안 쓰인 표시 / 지문 기호 반복)을 따로 규칙으로, 7-15(b15)·읽고 고치기 읽기(rf-read)·코드 점검(문단 수·길이 자기 대비)도 원본에 한 번씩(신호·보고)
if not ex('orig-b15.md'): py('b15.py', 'orig-sheet.md', 'orig-b15.md')
if not ex('orig-rf-read.md'): py('rf-read.py', 'orig-sheet.md', 'orig-rf-read.md')
import re as _re
_n = len(_re.findall(r'(?m)^\[\d+문단\]', sec(rd('orig-sheet.md'), '## 지문'))); _parts = {k: len(_re.findall(r'(?m)^\[\d+문단\]', t)) for k, t in split_parts(sec(rd('orig-sheet.md'), '## 지문')).items()}
open(f'{D}/paras-orig.txt', 'w').write(str(_n) + '\n')
if '' not in _parts: open(f'{D}/paras-parts-orig.txt', 'w').write(' '.join(f'{k}={v}' for k, v in _parts.items()) + '\n')   # jt21: 한 편 지문({'': n})은 (가)(나) 따로 파일을 쓰지 않는다(jt15 는 '=4' 를 써 code-check 가 int('') 로 터졌다)
if not ex('orig-code-check.md'):
    r = subprocess.run(['python3', f'{J}/code-check.py', G, 'orig-sheet.md', '-orig-self'], env=dict(os.environ, PARASFILE='paras-orig.txt'), capture_output=True, text=True)
    if r.returncode: sys.exit(f'[{G}] code-check 원본 실패: {(r.stderr or r.stdout)[-400:]}')
    os.rename(f'{D}/code-check-orig-self.md', f'{D}/orig-code-check.md'); [os.remove(f'{D}/{x}') for x in ('flags-orig-self.txt', 'e13-orig-self.txt') if ex(x)]
o = json.loads(rd('orig-solve.json')); use76 = bool(o['s1'] and o['s2']); c77 = concl(rd('orig-bogi-conflict.md')); use77 = c77.startswith('충돌 없음')
c11 = concl(rd('orig-b11.md')); assert c11.startswith(('모호함 없음', '정오가 같은 모호함만', '정오가 갈리는 모호함')), c11[:80]; use711 = not c11.startswith('정오가 갈리는 모호함')
m12 = rd('orig-marks.txt').strip(); m12u = m12.split('—', 1)[1] if '—' in m12 else ''; use712 = '안 쓰인 표시' not in m12u; use712p = '지문 기호 반복' not in m12u and '(가)(나) 공통' not in m12u; m14 = rd('orig-table.txt').strip(); use714 = not m14.startswith('7-14: 실패')
w = lambda b: '문에 넣음' if b else '보고만(문에서 뺌)'
open(f'{D}/gate-rules.txt', 'w', encoding='utf8').write(f'원본 7-6: s1={o["s1"]} s2={o["s2"]} → {w(use76)}\n원본 7-7: {c77} → {w(use77)}\n원본 7-11: {c11} → {w(use711)}\n원본 {m12} → 안 쓰인 표시 {w(use712)} / 지문 기호 반복 {w(use712p)}\n원본 {m14} → {w(use714)}\n')
open(f'{D}/gate-rules.json', 'w', encoding='utf8').write(json.dumps({'use76': use76, 'use77': use77, 'use711': use711, 'use712': use712, 'use712p': use712p, 'use714': use714}))
print(f'[{G}] 원본 대조 끝: 7-6 {use76}, 7-7 {use77}, 7-11 {use711}, 7-12 {use712}, 7-14 {use714}')
