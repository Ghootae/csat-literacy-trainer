# jt10 2·3단계: 인문 GS12·법 BL 지문 다시 쓰기(유료 1) → 코드 확인 → 점검(7-1·7-5·7-7·7-3) → 말투 검사 → 읽기 걸림(전·후). 사용(저장소 루트): python3 -u .../jt10/run_rw.py GS12|BL
import os, re, sys, json, subprocess
J = 'docs/experiments/set-pattern-2026-11-18/jt10'; PAN = sys.argv[1]; D = f'{J}/{PAN}'
sys.path.insert(0, J); from common import sec, concl, stem_choices
log = lambda *a: print(*a, flush=True)
rd = lambda f: open(f'{D}/{f}', encoding='utf8').read()
ex = lambda f: os.path.exists(f'{D}/{f}')
def wr_(f, t): open(f'{D}/{f}', 'w', encoding='utf8').write(t)
def stop(why): open(f'{D}/STOP.txt', 'a', encoding='utf8').write(why + '\n'); log(f'[{PAN}] 멈춤: {why}'); sys.exit(1)
def gate():
    if os.path.exists(f'{J}/STOP'): stop('공유 STOP(비용)')
def py(script, *args):
    gate(); r = subprocess.run(['python3', f'{J}/{script}', PAN, *args], capture_output=True, text=True)
    if r.returncode: stop(f'{script} {args} rc={r.returncode} {(r.stderr or r.stdout)[-400:]}')
    log((r.stdout.strip().split('\n') or [''])[-1][:200])
def nonempty(*fs):
    for f in fs:
        if not ex(f) or len(rd(f).strip()) < 50 or '(빈 응답)' in rd(f): stop(f'빈 검사 결과: {f}')
if not ex('rewrite.md'):
    gate(); r = subprocess.run(['node', f'{J}/call.mjs'], env=dict(os.environ, PAN=PAN, STEP='rw'), capture_output=True, text=True); log((r.stdout.strip().split('\n') or [''])[-1][:230])
    if r.returncode: stop(f'rw 호출 rc={r.returncode} {r.stderr[-300:]}')
prev, new = rd('prev.md'), rd('rewrite.md')
# 코드 확인
a, b = stem_choices(sec(prev, '## 문항')), stem_choices(sec(new, '## 문항'))
diff = [(x, y) for x, y in zip(a, b) if x != y]
paras = lambda s: [p for p in re.split(r'\n\s*\n', s.strip()) if p.strip() and not re.match(r'^\s*(\\?\*\s|[¹²³⁴⁵])', p.strip())]
pa, pb = paras(sec(prev, '## 지문')), paras(sec(new, '## 지문')); n = lambda ps: len(re.sub(r'\s', '', ''.join(ps)))
ratio = n(pb) / n(pa)
wr_('code-check.md', f'# jt10 {PAN} 다시 쓰기 코드 확인\n\n- 발문·①~⑤ 선지 문장이 jt9 chosen 과 글자 그대로 같음: {"예" if not diff else "아니오"}\n- 문단 수: 고치기 전 {len(pa)} / 다시 쓴 판 {len(pb)}\n- 길이(공백 뺀 글자, 각주 제외): 고치기 전 {n(pa)} / 다시 쓴 판 {n(pb)} = {ratio:.3f} (0.9~1.1: {"범위 안" if 0.9 <= ratio <= 1.1 else "벗어남"})\n' + ''.join(f'\n- 전: {x}\n- 후: {y}\n' for x, y in diff))
log(f'[{PAN}] 코드 확인: 선지 같음 {not diff}, 문단 {len(pa)}/{len(pb)}, 길이 {ratio:.3f}')
if diff: stop('발문·선지 문장이 달라짐 (code-check.md)')
wr_('rw.md', '## 지문\n\n' + sec(new, '## 지문') + '\n\n## 문항\n\n' + sec(new, '## 문항') + '\n\n## 정답\n\n' + sec(prev, '## 정답') + '\n')
if not ex('check-rw.md'): py('check.py', 'rw.md', 'check-rw.md', 'rw')
if not ex('dispute-rw.md'): py('dispute.py', 'rw.md', '-rw')
if not ex('bogi-conflict-rw.md'): py('extra.py', 'rw.md', 'bogi-conflict-rw.md', 'bogi')
nonempty('check-rw.md', 'dispute-rw.md', 'bogi-conflict-rw.md')
k = json.loads(rd('check-rw.json')); d = concl(rd('dispute-rw.md')); bg = concl(rd('bogi-conflict-rw.md'))
assert re.match(r'시비 (없음|있음)', d) and re.match(r'충돌 (없음|있음)', bg), (d, bg)
ok = k['s1'] and k['s2'] and d.startswith('시비 없음') and bg.startswith('충돌 없음') and k['틀림'] == 0
line = f'다시 쓴 판: 7-1 s1={k["s1"]} s2={k["s2"]} / 7-5 {d} / 7-7 {bg} / 7-3 틀림 {k["틀림"]} 확인못함 {k["확인못함"]} 과장 {k["과장"]} → ' + ('통과' if ok else '다시 쓴 판 점검 실패')
wr_('gate.txt', line + '\n'); log(f'[{PAN}] {line[:300]}')
if not ex('style-check.md'): py('style.py', 'rw.md', 'prev.md')
if not ex('R-prev.md'): py('read-check.py', 'prev.md', 'R-prev.md')
if not ex('R-rw.md'): py('read-check.py', 'rw.md', 'R-rw.md')
nonempty('style-check.md', 'R-prev.md', 'R-rw.md')
log(f'[{PAN}] 끝')
