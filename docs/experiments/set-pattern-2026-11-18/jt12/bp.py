# jt12 기출 하나의 설계도: BP.md 가 없으면(PL10) bp1~bp3 → 형식 확인. 문 규칙(7-6·7-7)은 jt9 원본 대조 재사용.
# 사용(저장소 루트): python3 -u docs/experiments/set-pattern-2026-11-18/jt12/bp.py GS12|BL|PL10
import os, sys, json, subprocess
J = 'docs/experiments/set-pattern-2026-11-18/jt12'; G = sys.argv[1]; D = f'{J}/{G}'
sys.path.insert(0, J); from common import *
log = lambda *a: print(*a, flush=True)
rd = lambda f: open(f'{D}/{f}', encoding='utf8').read()
ex = lambda f: os.path.exists(f'{D}/{f}')
def wr_(f, t): open(f'{D}/{f}', 'w', encoding='utf8').write(t)
def stop(why): wr_('STOP.txt', why + '\n'); log(f'[{G}] 멈춤: {why}'); sys.exit(1)
if ex('STOP.txt'): os.remove(f'{D}/STOP.txt')
new = not ex('BP.md') or ex('bp-api/c1.md')  # GS12·BL 은 jt9 BP.md 를 복사해 그대로 씀(F절 형식 확인 없음)
if new:
    for s, f in [('bp1', 'c1'), ('bp2', 'c2'), ('bp3', 'c3')]:
        if not ex(f'bp-api/{f}.md'):
            r = subprocess.run(['node', f'{J}/call.mjs'], env=dict(os.environ, PAN=G, STEP=s), capture_output=True, text=True); log(r.stdout.strip()[-300:])
            if r.returncode: stop(f'{s} rc={r.returncode} {r.stderr[-300:]}')
    if ex('bp-api/bp3-FORMAT-FAIL.txt') or ex('bp3-FORMAT-FAIL.txt') or not ex('BP.md'): stop('설계도 형식 실패: BP.md 없음 또는 bp3 형식 실패')
try:
    if new: fh_parts(rd('BP.md'))
    h_axis(rd('BP.md'))
except (AssertionError, ValueError) as e: stop(f'설계도 형식 실패: {e}')
o = json.loads(rd('orig-solve.json')); use76 = bool(o['s1'] and o['s2']); c77 = concl(rd('orig-bogi-conflict.md')); use77 = c77.startswith('충돌 없음')
w = lambda b: '문에 넣음' if b else '보고만(문에서 뺌)'
wr_('gate-rules.txt', f'원본 7-6: s1={o["s1"]} s2={o["s2"]} → {w(use76)}\n원본 7-7: {c77} → {w(use77)}\n')
wr_('gate-rules.json', json.dumps({'use76': use76, 'use77': use77}))
log(f'[{G}] 설계도 끝({"새로 만듦" if new else "jt9 복사"}): 7-6 {use76}, 7-7 {use77}')
