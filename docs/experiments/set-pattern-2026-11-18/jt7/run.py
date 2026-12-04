# jt7 판 하나의 2→9단계(jt5/run.py 복사: 판 N16|G12|D19, 계산 검사는 D19 만). 사용(저장소 루트): python3 -u docs/experiments/set-pattern-2026-11-18/jt7/run.py N16
# 유료 호출은 call.mjs, 검사는 codex(한 번에 한 세션). 형식 실패·빈 검사·비용 멈춤이면 그 판을 멈추고 STOP.txt 에 적는다(빈 검사 결과를 유료 단계에 넘기지 않음).
import os, re, sys, json, subprocess
J = 'docs/experiments/set-pattern-2026-11-18/jt7'; PAN = sys.argv[1]; D = f'{J}/{PAN}'; CALC = PAN == 'D19'
sys.path.insert(0, J); from common import sec, EmptyCodex
log = lambda *a: print(*a, flush=True)
def stop(why): open(f'{D}/STOP.txt', 'a', encoding='utf8').write(why + '\n'); log(f'[{PAN}] 멈춤: {why}'); sys.exit(1)
def api(step):
    r = subprocess.run(['node', f'{J}/call.mjs'], env=dict(os.environ, PAN=PAN, STEP=step), capture_output=True, text=True); log((r.stdout.strip().split('\n') or [''])[-1][:230])
    if r.returncode: stop(f'{step} 호출 rc={r.returncode}(형식 실패 4, 비용 멈춤 3, API 실패 2) {r.stderr[-200:]}')
def py(script, *args):
    r = subprocess.run(['python3', f'{J}/{script}', *args], capture_output=True, text=True)
    if r.returncode: stop(f'{script} {args} rc={r.returncode} {r.stderr[-300:]}')
    log(r.stdout.strip().split('\n')[-1][:200])
def concl(f):
    m = re.search(r'## 결론\s*\n+([^\n]+)', open(f, encoding='utf8').read()); return m.group(1).strip() if m else '?'
def nonempty(*fs):
    for f in fs:
        if not os.path.exists(f) or len(open(f, encoding='utf8').read().strip()) < 50 or '(빈 응답)' in open(f, encoding='utf8').read(): stop(f'빈 검사 결과: {f}')
os.makedirs(D, exist_ok=True)
for s in ['o', 'r', 'o2']:
    if not os.path.exists(f'{D}/' + {'o': 'outline.md', 'r': 'outline-review.md', 'o2': 'outline2.md'}[s]): api(s)
log(f'[{PAN}] 개요 검토 결론:', concl(f'{D}/outline-review.md'))
if not os.path.exists(f'{D}/draft.md'): api('w')
py('check.py', PAN, 'draft.md', 'check.md', 'full')
if CALC: py('calc.py', PAN, 'draft.md', '')
py('struct.py', PAN, 'draft.md', '')
nonempty(f'{D}/check.md', f'{D}/struct-blind.md', f'{D}/struct-check.md', *([f'{D}/calc.md'] if CALC else []))
if not os.path.exists(f'{D}/final.md'): api('f')
if CALC: py('calc.py', PAN, 'final.md', '-final')
py('struct.py', PAN, 'final.md', '-final')
nonempty(f'{D}/struct-blind-final.md', f'{D}/struct-check-final.md', *([f'{D}/calc-final.md'] if CALC else []))
cd, cf = concl(f'{D}/struct-check.md'), concl(f'{D}/struct-check-final.md'); which = 'draft' if (cd.startswith('구조 통과') and not cf.startswith('구조 통과')) else 'final'
src = open(f'{D}/{which}.md', encoding='utf8').read()
parts = [f'## {h}\n\n' + sec(src, '## ' + h) for h in ['지문', '문항', '정답', '경쟁 선지', '분해표', '계산표', '용어표', '문장표'] if sec(src, '## ' + h, required=False)]
open(f'{D}/chosen.md', 'w', encoding='utf8').write('\n\n'.join(parts) + '\n')
open(f'{D}/chosen-source.txt', 'w', encoding='utf8').write(f'draft 7b: {cd} / final 7b: {cf} / 최종 = {which}' + (' (되돌림)' if which == 'draft' and not cf.startswith('구조 통과') else '') + '\n'); log(open(f'{D}/chosen-source.txt', encoding='utf8').read().strip())
py('check.py', PAN, 'chosen.md', 'final-solve.md', 'solve2'); nonempty(f'{D}/final-solve.md')
log(f'[{PAN}] 끝')
