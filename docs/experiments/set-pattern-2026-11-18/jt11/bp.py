# jt11 기출 하나의 설계도(bp1~bp3) → 형식 확인 → 원본의 '건너뛰는 길' 대조 → 문 규칙. 원본 7-6·7-7·읽기는 jt9 결과 재사용.
# 사용(저장소 루트): python3 -u docs/experiments/set-pattern-2026-11-18/jt11/bp.py GS12|BL|PL10
import os, sys, json, subprocess
J = 'docs/experiments/set-pattern-2026-11-18/jt11'; G = sys.argv[1]; D = f'{J}/{G}'
sys.path.insert(0, J); from common import *
log = lambda *a: print(*a, flush=True)
rd = lambda f: open(f'{D}/{f}', encoding='utf8').read()
ex = lambda f: os.path.exists(f'{D}/{f}')
def wr_(f, t): open(f'{D}/{f}', 'w', encoding='utf8').write(t)
def stop(why): wr_('STOP.txt', why + '\n'); log(f'[{G}] 멈춤: {why}'); sys.exit(1)
for s, f in [('bp1', 'c1'), ('bp2', 'c2'), ('bp3', 'c3')]:
    if not ex(f'bp-api/{f}.md'):
        r = subprocess.run(['node', f'{J}/call.mjs'], env=dict(os.environ, PAN=G, STEP=s), capture_output=True, text=True); log(r.stdout.strip()[-300:])
        if r.returncode: stop(f'{s} rc={r.returncode} {r.stderr[-300:]}')
try: mv, H = fh_parts(rd('BP.md'))
except (AssertionError, ValueError) as e: stop(f'설계도 형식 실패: {e}')
wr_('FH.md', "## F절 '옮길 판단 구조'\n\n" + mv + '\n\n' + H + '\n')
if not ex('orig-skip.md'):
    r = subprocess.run(['python3', f'{J}/extra.py', G, 'orig-sheet.md', 'orig-skip.md', 'skip'], capture_output=True, text=True); log(r.stdout.strip()[-200:])
    if r.returncode: stop(f'orig-skip {(r.stderr or r.stdout)[-300:]}')
o = json.loads(rd('orig-solve.json')); use76 = bool(o['s1'] and o['s2']); c77 = concl(rd('orig-bogi-conflict.md')); use77 = c77.startswith('충돌 없음'); sk = flag(rd('orig-skip.md'), '건너뛰는길'); useSk = sk == '없음'
w = lambda b: '문에 넣음' if b else '보고만(문에서 뺌)'
wr_('gate-rules.txt', f'원본 7-6: s1={o["s1"]} s2={o["s2"]} → {w(use76)}\n원본 7-7: {c77} → {w(use77)}\n원본 7-4 건너뛰는 길: {sk} → {w(useSk)}\n')
wr_('gate-rules.json', json.dumps({'use76': use76, 'use77': use77, 'useSkip': useSk}))
log(f'[{G}] 설계도 끝: 7-6 {use76}, 7-7 {use77}, 건너뛰는 길 {useSk}')
