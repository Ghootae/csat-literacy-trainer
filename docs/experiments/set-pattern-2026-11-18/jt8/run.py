# jt8 판 하나의 2→9단계(jt7/run.py 바탕 + A 주제 다시 고르기, C 7c 시비 점검, E 멈추는 문·다시 쓰기). 사용(저장소 루트): python3 -u docs/experiments/set-pattern-2026-11-18/jt8/run.py N16|D19
# 이미 있는 산출물은 건너뛴다(이어 돌리기). 종료 10 = 주제 이름(banned-extra.md)이나 지난 판 점검 줄(rewrite-input.txt)을 옮겨 적어야 이어감(PAUSE.txt).
import os, re, sys, json, subprocess
J = 'docs/experiments/set-pattern-2026-11-18/jt8'; PAN = sys.argv[1]; D = f'{J}/{PAN}'; CALC = PAN == 'D19'
sys.path.insert(0, J); from common import sec
log = lambda *a: print(*a, flush=True)
def stop(why): open(f'{D}/STOP.txt', 'a', encoding='utf8').write(why + '\n'); log(f'[{PAN}] 멈춤: {why}'); sys.exit(1)
def pause(why): open(f'{D}/PAUSE.txt', 'w', encoding='utf8').write(why + '\n'); log(f'[{PAN}] 대기: {why}'); sys.exit(10)
def gate():
    if os.path.exists(f'{J}/STOP'): stop('공유 STOP(비용)')
def api(step, tr='', wr=''):
    gate()
    r = subprocess.run(['node', f'{J}/call.mjs'], env=dict(os.environ, PAN=PAN, STEP=step, TR=tr, WR=wr), capture_output=True, text=True); log((r.stdout.strip().split('\n') or [''])[-1][:230])
    if r.returncode: stop(f'{step}{tr}{wr} 호출 rc={r.returncode}(형식 실패 4, 비용 멈춤 3, API 실패 2) {r.stderr[-200:]}')
def py(script, *args):
    gate()
    r = subprocess.run(['python3', f'{J}/{script}', *args], capture_output=True, text=True)
    if r.returncode: stop(f'{script} {args} rc={r.returncode} {r.stderr[-300:]}')
    log(r.stdout.strip().split('\n')[-1][:200])
def concl(f):
    m = re.search(r'## 결론[ \t:]*\s*([^\n]+)', open(f, encoding='utf8').read()); return m.group(1).replace('*', '').strip(' -') if m else '?'
def nonempty(*fs):
    for f in fs:
        if not os.path.exists(f) or len(open(f, encoding='utf8').read().strip()) < 50 or '(빈 응답)' in open(f, encoding='utf8').read(): stop(f'빈 검사 결과: {f}')
def judge(suf):
    s, d = concl(f'{D}/struct-check{suf}.md'), concl(f'{D}/dispute{suf}.md')
    if not re.match(r'구조 (통과|실패)', s): stop(f'7b 결론 형식: {suf} {s}')
    if not re.match(r'시비 (없음|있음)', d): stop(f'7c 결론 형식: {suf} {d}')
    return s.startswith('구조 통과') and d.startswith('시비 없음'), s, d
def checks(doc, suf):
    if CALC and not os.path.exists(f'{D}/calc{suf}.md'): py('calc.py', PAN, doc, suf)
    if not os.path.exists(f'{D}/struct-check{suf}.md'): py('struct.py', PAN, doc, suf)
    if not os.path.exists(f'{D}/dispute{suf}.md'): py('dispute.py', PAN, doc, suf)
    nonempty(f'{D}/struct-blind{suf}.md', f'{D}/struct-check{suf}.md', f'{D}/dispute{suf}.md', *([f'{D}/calc{suf}.md'] if CALC else []))
os.makedirs(D, exist_ok=True)
if os.path.exists(f'{D}/PAUSE.txt'): os.remove(f'{D}/PAUSE.txt')
# 2~3단계 + A
if not os.path.exists(f'{D}/outline.md'): api('o')
if not os.path.exists(f'{D}/outline-review.md'): api('r')
c = concl(f'{D}/outline-review.md'); log(f'[{PAN}] 개요 검토 결론:', c); tr = ''
if '바꿔야' in c:
    if not os.path.exists(f'{D}/banned-extra.md'): pause('TOPIC: 개요 검토 "주제를 바꿔야 함" → outline.md 의 주제 이름을 banned-extra.md 에 "- 이름" 으로')
    tr = '-r2'
    if not os.path.exists(f'{D}/outline-r2.md'): api('o', tr)
    if not os.path.exists(f'{D}/outline-review-r2.md'): api('r', tr)
    c = concl(f'{D}/outline-review-r2.md'); log(f'[{PAN}] 개요 검토(r2) 결론:', c)
    if '바꿔야' in c: stop('주제 실패')
if not re.search(r'고친 뒤|그대로', c): stop(f'개요 검토 결론 형식: {c}')
if not os.path.exists(f'{D}/outline2.md'): api('o2', tr)
# 5~8단계 + 7c + E
chosen = None
for wr in ['', '-r2']:
    if wr:
        if not os.path.exists(f'{D}/rewrite-input.txt'): pause('REWRITE: draft·final 모두 통과 아님 → struct-check-final.md 실패 줄과 dispute-final.md 성립 선지·이의 한 줄을 rewrite-input.txt 에')
    if not os.path.exists(f'{D}/draft{wr}.md'): api('w', wr=wr)
    if not os.path.exists(f'{D}/check{wr}.md'): py('check.py', PAN, f'draft{wr}.md', f'check{wr}.md', 'full')
    nonempty(f'{D}/check{wr}.md')
    checks(f'draft{wr}.md', wr)
    if not os.path.exists(f'{D}/final{wr}.md'): api('f', wr=wr)
    checks(f'final{wr}.md', '-final' + wr)
    pd, sd, dd = judge(wr); pf, sf, df = judge('-final' + wr)
    line = f'draft{wr}: 7b {sd} / 7c {dd} / {"통과" if pd else "불통과"} | final{wr}: 7b {sf} / 7c {df} / {"통과" if pf else "불통과"}'
    log(f'[{PAN}]', line)
    h = f'{D}/gate.txt'; old = open(h, encoding='utf8').read() if os.path.exists(h) else ''
    if line not in old: open(h, 'a', encoding='utf8').write(line + '\n')
    if pf or pd: chosen = f'final{wr}' if pf else f'draft{wr}'; break
if not chosen: stop('구조·시비 실패 (gate.txt)')
src = open(f'{D}/{chosen}.md', encoding='utf8').read()
parts = [f'## {h}\n\n' + sec(src, '## ' + h) for h in ['지문', '문항', '정답', '경쟁 선지', '분해표', '계산표', '용어표', '문장표', '〈보기〉 문장표'] if sec(src, '## ' + h, required=False)]
open(f'{D}/chosen.md', 'w', encoding='utf8').write('\n\n'.join(parts) + '\n')
open(f'{D}/chosen-source.txt', 'w', encoding='utf8').write(open(f'{D}/gate.txt', encoding='utf8').read() + f'최종 = {chosen}\n')
log(f'[{PAN}] chosen = {chosen}')
# 9~11단계
if not os.path.exists(f'{D}/final-solve.md'): py('check.py', PAN, 'chosen.md', 'final-solve.md', 'solve2')
nonempty(f'{D}/final-solve.md')
py('code-check.py', PAN)
if not os.path.exists(f'{D}/R-new.md'): py('read-check.py', PAN, 'new')
nonempty(f'{D}/R-new.md')
if not os.path.exists(f'{D}/R-orig.md'):
    p = J.replace('jt8', 'jt7') + f'/{PAN}/R-orig.md'
    if os.path.exists(p): open(f'{D}/R-orig.md', 'w', encoding='utf8').write(open(p, encoding='utf8').read()); log(f'[{PAN}] R-orig: jt7 결과 재사용')
    else: py('read-check.py', PAN, 'orig')
log(f'[{PAN}] 끝')
