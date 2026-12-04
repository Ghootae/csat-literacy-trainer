# jt9 판 하나의 전 과정(H 원본 대조 → A 설계도 → B·C 주제·개요 → 쓰기·점검(F) → 문과 다시 하기(G) → 마지막 풀이·읽기 걸림). 사용(저장소 루트): python3 -u docs/experiments/set-pattern-2026-11-18/jt9/run.py GS12|BL|PL10
# 이미 있는 산출물은 건너뛴다(이어 돌리기). 종료 10 = 주제 이름(banned-extra.md)이나 지난 판 점검 줄(rewrite-input.txt)을 옮겨 적어야 이어감(PAUSE.txt).
import os, re, sys, json, subprocess, shutil
J = 'docs/experiments/set-pattern-2026-11-18/jt9'; PAN = sys.argv[1]; D = f'{J}/{PAN}'
sys.path.insert(0, J); from common import sec, concl
log = lambda *a: print(*a, flush=True)
rd = lambda f: open(f'{D}/{f}', encoding='utf8').read()
ex = lambda f: os.path.exists(f'{D}/{f}')
def wr_(f, t): open(f'{D}/{f}', 'w', encoding='utf8').write(t)
def route(extra):
    p = []
    if ex('outline-r2.md'): p.append('주제 다시')
    if ex('ground.md'): p.append('정답 근거 다듬기')
    if ex('draft-r2.md'): p.append('쓰기 다시')
    if ex('ground-r2.md'): p.append('정답 근거 다듬기')
    return p + ([extra] if extra else [])
def stop(why):
    open(f'{D}/STOP.txt', 'a', encoding='utf8').write(why + '\n'); wr_('path.txt', ' → '.join(route('멈춤')) + '\n'); log(f'[{PAN}] 멈춤: {why}'); sys.exit(1)
def pause(why): wr_('PAUSE.txt', why + '\n'); log(f'[{PAN}] 대기: {why}'); sys.exit(10)
def gate():
    if os.path.exists(f'{J}/STOP'): stop('공유 STOP(비용)')
def api(step, tr='', wr='', cand=''):
    gate()
    r = subprocess.run(['node', f'{J}/call.mjs'], env=dict(os.environ, PAN=PAN, STEP=step, TR=tr, WR=wr, CAND=cand), capture_output=True, text=True); log((r.stdout.strip().split('\n') or [''])[-1][:230])
    if r.returncode: stop(f'{step}{tr}{wr} 호출 rc={r.returncode}(형식 실패 4, 비용 멈춤 3, API 실패 2) {r.stderr[-300:]}')
def py(script, *args):
    gate()
    r = subprocess.run(['python3', f'{J}/{script}', PAN, *args], capture_output=True, text=True)
    if r.returncode: stop(f'{script} {args} rc={r.returncode} {(r.stderr or r.stdout)[-400:]}')
    log((r.stdout.strip().split('\n') or [''])[-1][:200])
def nonempty(*fs):
    for f in fs:
        if not ex(f) or len(rd(f).strip()) < 50 or '(빈 응답)' in rd(f): stop(f'빈 검사 결과: {f}')
def C(f, pat):
    c = concl(rd(f))
    if not re.match(pat, c): stop(f'결론 형식: {f} {c[:80]}')
    return c
os.makedirs(D, exist_ok=True)
if ex('PAUSE.txt'): os.remove(f'{D}/PAUSE.txt')
# H 원본 대조(생성보다 먼저)
if not ex('orig-solve.md'): py('check.py', 'orig-sheet.md', 'orig-solve.md', 'solve2')
if not ex('orig-bogi-conflict.md'): py('extra.py', 'orig-sheet.md', 'orig-bogi-conflict.md', 'bogi')
if not ex('R-orig.md'): py('read-check.py', 'orig')
nonempty('orig-solve.md', 'orig-bogi-conflict.md', 'R-orig.md')
os_ = json.loads(rd('orig-solve.json')); USE76 = bool(os_['s1'] and os_['s2']); USE77 = C('orig-bogi-conflict.md', r'충돌 (없음|있음)').startswith('충돌 없음')
wr_('gate-rules.txt', f'원본 7-6: s1={os_["s1"]} s2={os_["s2"]} → ' + ('문에 넣음' if USE76 else '보고만(문에서 뺌)') + f'\n원본 7-7: {concl(rd("orig-bogi-conflict.md"))} → ' + ('문에 넣음' if USE77 else '보고만(문에서 뺌)') + '\n')
log(f'[{PAN}] 문 규칙: 7-6 {USE76}, 7-7 {USE77}')
# A 설계도
for s, f in [('bp1', 'c1'), ('bp2', 'c2'), ('bp3', 'c3')]:
    if not ex(f'bp-api/{f}.md'): api(s)
bp = rd('bp-api/BP-gen.md'); h = bp[bp.index('## H.'):bp.index('## I.')]
if '비교 축' not in h: stop("설계도 형식 실패: H절에 '비교 축' 없음")
hl = h.split('\n'); ids = [i for i, l in enumerate(hl) if '비교 축' in l]; heads = [i for i in ids if re.match(r'^\s*(#{2,5}|[-*]*\s*\*\*)', hl[i])]
axis = '\n'.join(hl[(heads or ids)[-1]:]).strip()
wr_('BP.md', bp); wr_('BPH.txt', h.strip() + '\n'); wr_('axis.md', '[비교 축]\n\n' + axis + '\n')
# B·C 주제·개요
if not ex('outline.md'): api('o')
if not ex('outline-review.md'): api('r')
c = C('outline-review.md', r'.'); log(f'[{PAN}] 개요 검토 결론:', c); tr = ''
if '바꿔야' in c:
    if not ex('banned-extra.md'): pause('TOPIC: 개요 검토 "주제를 바꿔야 함" → outline.md 의 주제 이름을 banned-extra.md 에 "- 이름" 으로')
    tr = '-r2'
    if not ex('outline-r2.md'): api('o', tr)
    if not ex('outline-review-r2.md'): api('r', tr)
    c = C('outline-review-r2.md', r'.'); log(f'[{PAN}] 개요 검토(r2) 결론:', c)
    if '바꿔야' in c: stop('주제 실패')
if not re.search(r'고친 뒤|그대로', c): stop(f'개요 검토 결론 형식: {c}')
if not ex('outline2.md'): api('o2', tr)
# F 점검
def marks(suf):
    m = [l for l in rd(f'flags{suf}.txt').split('\n') if l.strip()]
    d = concl(rd(f'depth{suf}.md'))
    if d.startswith('얕아짐'): m.append('정답 깊이: ' + d)
    wr_(f'marks{suf}.txt', ' / '.join(m) if m else '표시 없음')
def checks(doc, suf):
    if not ex(f'check{suf}.md'): py('check.py', doc, f'check{suf}.md', 'full')
    if not ex(f'struct-check{suf}.md'): py('struct.py', doc, suf)
    if not ex(f'dispute{suf}.md'): py('dispute.py', doc, suf)
    if not ex(f'bogi-conflict{suf}.md'): py('extra.py', doc, f'bogi-conflict{suf}.md', 'bogi')
    if not ex(f'depth{suf}.md'): py('extra.py', doc, f'depth{suf}.md', 'depth')
    py('code-check.py', doc, suf)
    nonempty(f'check{suf}.md', f'struct-blind{suf}.md', f'struct-check{suf}.md', f'dispute{suf}.md', f'bogi-conflict{suf}.md', f'depth{suf}.md')
    marks(suf)
def judge(suf):
    k = json.loads(rd(f'check{suf}.json'))
    s = C(f'struct-check{suf}.md', r'구조 (통과|실패)'); d = C(f'dispute{suf}.md', r'시비 (없음|있음)'); b = C(f'bogi-conflict{suf}.md', r'충돌 (없음|있음)'); z = C(f'depth{suf}.md', r'(깊이 유지|얕아짐)')
    p71 = bool(k['s1'] and k['s2'])
    ok = p71 and s.startswith('구조 통과') and d.startswith('시비 없음') and (b.startswith('충돌 없음') or not USE77) and k['틀림'] == 0
    return ok, f'7-1 s1={k["s1"]} s2={k["s2"]} / 7b {s} / 7-5 {d} / 7-7 {b}' + ('' if USE77 else '(보고만)') + f' / 틀림 {k["틀림"]} / 7-8 {z} → ' + ('통과' if ok else '불통과')
def gline(l):
    old = rd('gate.txt') if ex('gate.txt') else ''
    if l not in old: open(f'{D}/gate.txt', 'a', encoding='utf8').write(l + '\n')
    log(f'[{PAN}]', l[:300])
def solve(doc):
    f = f'solve-{doc}.md'
    if not ex(f): py('check.py', f'{doc}.md', f, 'solve2')
    nonempty(f); k = json.loads(rd(f'solve-{doc}.json')); return bool(k['s1'] and k['s2']), k
chosen = None
for wr in ['', '-r2']:
    if wr and not ex('rewrite-input.txt'): pause('REWRITE: 통과 판 없음 → 초고·다듬은 판의 실패 항목 줄(7b 실패 줄, 7-5 성립 선지·이의, 7-7 충돌 줄, 7-6·정답 근거 결과, 7-1·사실 틀림 실패)을 rewrite-input.txt 에')
    if not ex(f'draft{wr}.md'): api('w', wr=wr)
    checks(f'draft{wr}.md', wr)
    if not ex(f'final{wr}.md'): api('f', wr=wr)
    checks(f'final{wr}.md', '-final' + wr)
    pd, ld = judge(wr); pf, lf = judge('-final' + wr)
    gline(f'draft{wr}: {ld}'); gline(f'final{wr}: {lf}')
    cand = f'final{wr}' if pf else f'draft{wr}' if pd else None
    if not cand: continue
    ok, k = solve(cand); gline(f'7-6 {cand}: s1={k["s1"]} s2={k["s2"]} → ' + ('통과' if ok else ('불통과' if USE76 else '불통과(보고만)')))
    if ok or not USE76: chosen = cand; break
    used = ex('ground.md') and wr != ''
    if used: gline(f'정답 근거 다듬기 한도(1) 이미 씀 → 후보 {cand} 버림'); continue
    if not ex(f'answer-ground{wr}.md'): py('extra.py', f'{cand}.md', f'answer-ground{wr}.md', 'ground')
    g = C(f'answer-ground{wr}.md', r'근거 (충분|부족)'); gline(f'정답 근거 재확인({cand}): {g}')
    if not g.startswith('근거 충분'): continue
    doc = f'ground{wr}'; suf = '-ground' + wr
    if not ex(f'{doc}.md'): api('g', wr=wr, cand=cand)
    if not ex(f'check{suf}.md'): py('check.py', f'{doc}.md', f'check{suf}.md', 'p71')
    if not ex(f'dispute{suf}.md'): py('dispute.py', f'{doc}.md', suf)
    py('code-check.py', f'{doc}.md', suf)
    nonempty(f'check{suf}.md', f'dispute{suf}.md')
    k1 = json.loads(rd(f'check{suf}.json')); d = C(f'dispute{suf}.md', r'시비 (없음|있음)')
    ok6, k = solve(doc); ok = bool(k1['s1'] and k1['s2']) and d.startswith('시비 없음') and ok6
    gline(f'{doc}: 7-1 s1={k1["s1"]} s2={k1["s2"]} / 7-5 {d} / 7-6 s1={k["s1"]} s2={k["s2"]} → ' + ('통과' if ok else '불통과'))
    if ok: chosen = doc; break
if not chosen: stop('통과 판 없음 (gate.txt)')
src = rd(f'{chosen}.md')
parts = [f'## {x}\n\n' + sec(src, '## ' + x) for x in ['지문', '문항', '정답', '경쟁 선지', '분해표', '용어표', '문장표'] if sec(src, '## ' + x, required=False)]
wr_('chosen.md', '\n\n'.join(parts) + '\n')
shutil.copy(f'{D}/solve-{chosen}.md', f'{D}/final-solve.md')
csuf = {'draft': '', 'draft-r2': '-r2', 'final': '-final', 'final-r2': '-final-r2', 'ground': '-ground', 'ground-r2': '-ground-r2'}[chosen]
shutil.copy(f'{D}/code-check{csuf}.md', f'{D}/code-check-chosen.md')
p = route(None) or ['한 번에' if chosen == 'draft' else '표현만']
wr_('path.txt', ' → '.join(p) + '\n'); wr_('chosen-source.txt', rd('gate.txt') + f'최종 = {chosen}\n')
if not ex('R-new.md'): py('read-check.py', 'new')
nonempty('R-new.md')
log(f'[{PAN}] 끝: chosen = {chosen}, 길 = {" → ".join(p)}')
