# jt11 판 하나(기준 절차 v3): 주제·개요 → 개요 검토(고치기·다시 검토·주제 교체) → 쓰기·점검·표현 다듬기·돌려보내기 → 8b 문체 다시 쓰기 → 9 마지막 풀이.
# 사용(저장소 루트): python3 -u docs/experiments/set-pattern-2026-11-18/jt11/run.py GS12-v1
# 이미 있는 산출물은 건너뛴다(이어 돌리기). 종료 10 = 사람이 파일을 옮겨 적어야 이어감(PAUSE.txt), 1 = 판 멈춤.
import os, re, sys, json, subprocess, shutil, fcntl, time
J = 'docs/experiments/set-pattern-2026-11-18/jt11'; PAN = sys.argv[1]; D = f'{J}/{PAN}'
sys.path.insert(0, J); from common import *
G, VER = PAN.split('-'); GD = f'{J}/{G}'
log = lambda *a: print(*a, flush=True)
rd = lambda f: open(f'{D}/{f}', encoding='utf8').read()
ex = lambda f: os.path.exists(f'{D}/{f}')
def wr_(f, t): open(f'{D}/{f}', 'w', encoding='utf8').write(t)
route = []   # 지나간 길(다시 돌리면 같은 차례로 다시 만들어진다)
class Capped(Exception): pass
def save_route(extra=None): wr_('path.txt', ' → '.join(route + ([extra] if extra else [])) + '\n')
def stop(why, kind='멈춤'):
    wr_('STOP.txt', why + '\n'); save_route(kind); log(f'[{PAN}] {kind}: {why}'); sys.exit(1)
def pause(why): wr_('PAUSE.txt', why + '\n'); log(f'[{PAN}] 대기: {why}'); sys.exit(10)
os.makedirs(D, exist_ok=True)
for f in ('PAUSE.txt', 'STOP.txt'):
    if ex(f): os.remove(f'{D}/{f}')
RULE = json.loads(open(f'{GD}/gate-rules.json').read()); USE76, USE77, USESK = RULE['use76'], RULE['use77'], RULE['useSkip']
def api(step, tr='', wr='', cand='', env=None):
    r = subprocess.run(['node', f'{J}/call.mjs'], env=dict(os.environ, PAN=PAN, STEP=step, TR=tr, WR=wr, CAND=cand, **(env or {})), capture_output=True, text=True); log((r.stdout.strip().split('\n') or [''])[-1][:230])
    if r.returncode == 5: raise Capped(r.stdout.strip().split('\n')[-1])
    if r.returncode: stop(f'{step}{tr}{wr} 호출 rc={r.returncode}(형식 실패 4, 장부 멈춤 3, API 실패 2) {r.stdout.strip()[-200:]} {r.stderr[-300:]}')
def py(script, *args):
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
def gline(l):
    old = rd('gate.txt') if ex('gate.txt') else ''
    if l not in old: open(f'{D}/gate.txt', 'a', encoding='utf8').write(l + '\n')
    log(f'[{PAN}]', l[:300])

# ── 2~5 주제·개요 ──
def topic_of(text):
    m = re.search(r'주제\s*이름\**\s*[:：]\s*([^\n]+)', text[text.rfind('## 개요'):])
    return m.group(1).replace('*', '').replace('|', '').strip(' .') if m else ''
def outline(tr):
    if not ex(f'outline{tr}.md') or not ex(f'topic{tr}.txt'):
        with open(f'{GD}/outline.lock', 'w') as lk:   # 같은 기출의 개요 첫 호출은 한 번에 하나(주제 겹침 막기)
            fcntl.flock(lk, fcntl.LOCK_EX)
            if not ex(f'outline{tr}.md'): api('o', tr)
            name = topic_of(rd(f'outline{tr}.md'))
            if not name: pause(f'TOPICNAME: outline{tr}.md 에서 주제 이름을 못 읽음 → topic{tr}.txt 에 한 줄, {G}/topics.md 에 "- 이름({PAN})"')
            wr_(f'topic{tr}.txt', name + '\n')
            old = open(f'{GD}/topics.md', encoding='utf8').read() if os.path.exists(f'{GD}/topics.md') else ''
            line = f'- {name}({PAN})\n'
            if line not in old: open(f'{GD}/topics.md', 'a', encoding='utf8').write(line)
def verdict(f):
    t = rd(f); m = re.findall(r'우선순위\s*판정\**\s*[:：]\s*1\s*=\s*(통과|불통과)\s*;\s*2\s*=\s*(통과|불통과)\s*;\s*3\s*=\s*(통과|불통과)\s*;\s*금지\s*목록\s*=\s*(통과|위반)', t)
    if not m: pause(f'REVIEWLINE: {f} 에 우선순위판정 줄이 없음')
    p1, p2, p3, ban = m[-1]; c = concl(t)
    p1ok = p1 == '통과' and ban == '통과'; p23 = p2 == '통과' and p3 == '통과'
    table = '주제를 바꿔야 함' if not p1ok else '고친 뒤(다시 검토)' if not p23 else '그대로' if '그대로' in c else '고친 뒤(다시 검토 없음)'
    gline(f'{f}: 우선순위 1={p1} 2={p2} 3={p3} 금지목록={ban} / 검토 결론 "{c[:40]}" → 표: {table}')
    return p1ok, p23, c
if VER == 'v2':
    while not os.path.exists(f'{J}/{G}-v1/topic.txt'):
        if os.path.exists(f'{J}/{G}-v1/STOP.txt') or os.path.exists(f'{J}/{G}-v1/PAUSE.txt'): pause('v1 이 첫 개요 전에 멈춤')
        time.sleep(30)
approved = None
try:
    for tr in ['', '-r2']:
        if tr: route.append('주제 다시')
        outline(tr)
        if not ex(f'outline-review{tr}.md'): api('r', tr)
        p1ok, p23, c = verdict(f'outline-review{tr}.md')
        if p1ok and p23:
            if '그대로' in c: approved = f'outline{tr}.md'
            else:
                if not ex(f'outline2{tr}.md'): api('o2', tr)
                approved = f'outline2{tr}.md'
            break
        if p1ok:
            if not ex(f'outline2{tr}.md'): api('o2', tr, env={'NEEDRR': '1'})
            if not ex(f'outline-rereview{tr}.md'): api('rr', tr)
            q1, q23, _ = verdict(f'outline-rereview{tr}.md')
            if q1 and q23: route.append('개요 다시 검토(통과)'); approved = f'outline2{tr}.md'; break
            route.append('개요 다시 검토(실패)')
except Capped as e: stop(str(e), '상한 도달')
if not approved: stop('주제·개요 실패(두 번째 주제까지)')
ap = rd(approved); ap = ap[ap.rfind('## 개요'):]
try: c1_, c13 = outline_sec(ap, 1), outline_sec(ap, 13)
except AssertionError as e: pause(f'OUTLINESEC: {approved} {e}')
wr_('approved.md', ap.strip() + '\n')
m = re.findall(r'쌍둥이\s*문단\s*수\**\s*[:：]\s*\**\s*(\d+)', ap) or re.findall(r'쌍둥이\s*문단\s*수\**\s*[:：]\s*\**\s*(\d+)', rd(approved.replace('outline2', 'outline')))
if not ex('paras.txt'):
    if not m: pause('PARAS: 승인된 개요의 쌍둥이 문단 수를 paras.txt 에 숫자로')
    wr_('paras.txt', m[-1] + '\n')
bp = open(f'{GD}/BP.md', encoding='utf8').read(); mv, H = fh_parts(bp)
BPH = H + "\n\n## 새 주제의 대응(개요 (1))\n\n" + c1_ + "\n\n## 새 주제의 비교 축(개요 (13))\n\n" + c13 + '\n'
wr_('BPH.txt', BPH); wr_('FH.md', "## F절 '옮길 판단 구조'\n\n" + mv + '\n\n' + BPH); wr_('axis.md', '[비교 축]\n\n' + c13 + '\n')

# ── 7 점검 ──
def checks(doc, suf, pre=None):
    if not ex(f'check{suf}.md'): py('check.py', f'{doc}.md', f'check{suf}.md', 'full')
    if not ex(f'struct-check{suf}.md'): py('struct.py', f'{doc}.md', suf)
    if not ex(f'skip{suf}.md'): py('extra.py', f'{doc}.md', f'skip{suf}.md', 'skip')
    if not ex(f'dispute{suf}.md'): py('dispute.py', f'{doc}.md', suf)
    if not ex(f'bogi-conflict{suf}.md'): py('extra.py', f'{doc}.md', f'bogi-conflict{suf}.md', 'bogi')
    if not ex(f'depth{suf}.md'): py('extra.py', f'{doc}.md', f'depth{suf}.md', 'depth')
    py('code-check.py', f'{doc}.md', suf, *([pre] if pre else []))
    nonempty(f'check{suf}.md', f'struct-blind{suf}.md', f'struct-check{suf}.md', f'skip{suf}.md', f'dispute{suf}.md', f'bogi-conflict{suf}.md', f'depth{suf}.md')
    mk = [l for l in rd(f'flags{suf}.txt').split('\n') if l.strip()]; d = concl(rd(f'depth{suf}.md'))
    if d.startswith('얕아짐'): mk.append('정답 깊이: ' + d)
    wr_(f'marks{suf}.txt', ' / '.join(mk) if mk else '표시 없음')
def state(suf):
    k = json.loads(rd(f'check{suf}.json'))
    s = C(f'struct-check{suf}.md', r'구조 (통과|실패)'); sk = flag(rd(f'skip{suf}.md'), '건너뛰는길'); d = C(f'dispute{suf}.md', r'시비 (없음|있음)'); b = C(f'bogi-conflict{suf}.md', r'충돌 (없음|있음)'); z = C(f'depth{suf}.md', r'(깊이 유지|얕아짐)')
    p = {'7-1': bool(k['s1'] and k['s2']), '7-3': k['틀림'] == 0, '7-4': s.startswith('구조 통과') and (sk == '없음' or not USESK), '7-5': d.startswith('시비 없음'), '7-7': b.startswith('충돌 없음') or not USE77}
    line = f'7-1 s1={k["s1"]} s2={k["s2"]} / 7-3 틀림 {k["틀림"]} 확인못함 {k["확인못함"]} 과장 {k["과장"]} / 7-4 {s} · 건너뛰는 길 {sk}' + ('' if USESK else '(보고만)') + f' / 7-5 {d} / 7-7 {b}' + ('' if USE77 else '(보고만)') + f' / 7-8 {z} → ' + ('통과' if all(p.values()) else '불통과(' + ', '.join(x for x in p if not p[x]) + ')')
    return p, line, z.startswith('얕아짐')
def sufof(doc):
    m = re.match(r'(draft|final|ground|post8b)(-r2)?$', doc); return {'draft': '', 'final': '-final', 'ground': '-ground', 'post8b': '-8b'}[m.group(1)] + (m.group(2) or '')
def solve(doc):
    f = f'solve-{doc}.md'
    if not ex(f): py('check.py', f'{doc}.md', f, 'solve2')
    nonempty(f); k = json.loads(rd(f'solve-{doc}.json')); ok = bool(k['s1'] and k['s2'])
    gline(f'7-6 {doc}: s1={k["s1"]} s2={k["s2"]} → ' + ('통과' if ok else '불통과' if USE76 else '불통과(보고만)'))
    return ok or not USE76

used = {'ground': False, '8b': False}
def ground(cand, wr):
    if used['ground']: gline(f'정답 근거 다듬기 한도(1) 이미 씀 → {cand} 는 근거 다듬기로 못 감'); return None
    used['ground'] = True
    if not ex(f'answer-ground{wr}.md'): py('extra.py', f'{cand}.md', f'answer-ground{wr}.md', 'ground')
    g = C(f'answer-ground{wr}.md', r'근거 (충분|부족)'); gline(f'정답 근거 재확인({cand}): {g}')
    if not g.startswith('근거 충분'): return None
    doc = f'ground{wr}'
    if not ex(f'{doc}.md'): api('g', wr=wr, cand=cand)
    route.append('정답 근거 다듬기')
    checks(doc, sufof(doc)); p, line, _ = state(sufof(doc)); gline(f'{doc}: {line}')
    return doc if all(p.values()) else None

# ── 8b 문체 다시 쓰기 ──
def nums(s): return set(re.findall(r'\d+(?:[.,]\d+)*', re.sub(r'\[\d+문단\]', '', s)))
def pb(src): return sec(src, '## 지문') + '\n' + bogi(sec(src, '## 문항'))
def kept_terms(src):
    out = []
    for l in sec(src, '## 용어표', required=False).split('\n'):
        c = [x.strip() for x in l.strip().strip('|').split('|')]
        if len(c) >= 5 and c[0] != '용어' and not set(c[0]) <= set('-: ') and c[4].replace('*', '').startswith('남김'):
            out += [w.strip(' *`\'"‘’“”') for w in re.split(r'[·/,()（）]', c[0]) if len(w.strip(' *`\'"‘’“”')) >= 2]
    return out
def runs4(a, b):
    tok = lambda s: [w for w in (re.sub(r'[^\w]', '', x) for x in s.split()) if w]
    A, B = tok(a), tok(b); grams = {tuple(B[i:i + 4]) for i in range(len(B) - 3)}
    out, i = [], 0
    while i < len(A) - 3:
        if tuple(A[i:i + 4]) in grams:
            j = i + 4
            while j < len(A) and tuple(A[j - 3:j + 1]) in grams: j += 1
            out.append(' '.join(A[i:j])); i = j
        else: i += 1
    return out
def rewrite8b(cand, wr):
    used['8b'] = True
    def back(why):
        wr_('8b-result.txt', f'되돌림: {why}\n'); route.append(f'8b 되돌림({why})'); gline(f'8b({cand}) 채택 불가 → 다시 쓰기 전 판: {why}'); return None
    wr_('pre8b.md', rd(f'{cand}.md')); wr_('pre8b-source.txt', cand + '\n')
    if not ex(f'rw{wr}.md') or ex(f'rw{wr}-FORMAT-FAIL.txt'):
        if ex(f'rw{wr}-FORMAT-FAIL.txt'): return back('형식 실패')
        r = subprocess.run(['node', f'{J}/call.mjs'], env=dict(os.environ, PAN=PAN, STEP='rw', WR=wr, CAND=cand), capture_output=True, text=True); log((r.stdout.strip().split('\n') or [''])[-1][:230])
        if r.returncode == 5: return back('상한 도달(부르지 않음)')
        if r.returncode == 4: return back('형식 실패')
        if r.returncode: stop(f'rw 호출 rc={r.returncode} {r.stdout.strip()[-200:]} {r.stderr[-300:]}')
    pre, new = rd(f'{cand}.md'), rd(f'rw{wr}.md'); doc = f'post8b{wr}'; suf = sufof(doc)
    try:
        parts = [f'## {x}\n\n' + sec(new, '## ' + x) for x in ['지문', '문항']] + [f'## {x}\n\n' + sec(pre, '## ' + x) for x in ['정답', '경쟁 선지', '분해표', '용어표'] if sec(pre, '## ' + x, required=False)]
        a, b = stem_choices(sec(pre, '## 문항')), stem_choices(sec(new, '## 문항')); bogi(sec(new, '## 문항'))
    except (AssertionError, IndexError) as e: return back(f'출력에서 지문·문항·선지를 못 읽음')
    wr_(f'{doc}.md', '\n\n'.join(parts) + '\n')
    bad = []
    if a != b: bad.append('발문·선지 글자가 달라짐')
    lost = sorted(nums(pb(pre)) - nums(pb(rd(f'{doc}.md')))); added = sorted(nums(pb(rd(f'{doc}.md'))) - nums(pb(pre)))
    if lost: bad.append('수치 훼손: ' + ', '.join(lost))
    terms = kept_terms(pre)
    if not sec(pre, '## 용어표', required=False): pause(f'TERMS: {cand}.md 에 용어표가 없음 → 지문·〈보기〉·선지의 법률·학술 용어와 제도 이름을 용어표(처리 칸 남김)로 더하기')
    sq = lambda s: re.sub(r'\s', '', s)
    gone = [w for w in terms if sq(w) in sq(pb(pre)) and sq(w) not in sq(pb(rd(f'{doc}.md')))]
    if gone: bad.append('용어 사라짐: ' + ', '.join(gone))
    style = rtxt(f'style-{STYLEOF[G]}.md'); rs = runs4(pb(rd(f'{doc}.md')), style)
    wr_(f'runs{suf}.md', '# 연속 4어절 이상 같은 구간\n\n' + ('\n'.join('- ' + x for x in rs) if rs else '(없음)') + '\n')
    wr_(f'code8b{wr}.md', f'# 8b 코드 점검 ({cand} → {doc})\n\n- 발문·선지 글자 같음: {"예" if a == b else "아니오"}\n- 사라진 수치: {lost or "없음"} / 새로 생긴 수치(표시): {added or "없음"}\n- 용어표 남김 낱말 {len(terms)}개, 사라진 것: {gone or "없음"}\n- 견본과 연속 4어절 같은 구간: {len(rs)}\n')
    checks(doc, suf, f'{cand}.md')
    if not ex(f'fact8b{wr}.md'): py('extra.py', f'{doc}.md', f'fact8b{wr}.md', 'fact8b', f'{cand}.md', f'check{suf}.md')
    if not ex(f'copy8b{wr}.md'): py('extra.py', f'{doc}.md', f'copy8b{wr}.md', 'copy8b', f'{cand}.md', f'runs{suf}.md')
    if not ex('style-check.md'): py('style.py', f'{doc}.md', f'{cand}.md')
    if not ex(f'R-pre8b{wr}.md'): py('read-check.py', f'{cand}.md', f'R-pre8b{wr}.md')
    if not ex(f'R-post8b{wr}.md'): py('read-check.py', f'{doc}.md', f'R-post8b{wr}.md')
    p, line, _ = state(suf); gline(f'{doc}: {line}')
    bad += [x + ' 불통과' for x in p if not p[x]]
    if flag(rd(f'fact8b{wr}.md'), '뜻바뀜') != '없음': bad.append('7-3 전후 대응: 뜻 바뀜')
    if flag(rd(f'copy8b{wr}.md'), '견본전재') != '없음': bad.append('견본 전재')
    if bad: return back('; '.join(bad))
    return doc
def finalize(cand, wr):
    """고른 판 → 8b(판마다 한 번) → 9 마지막 확인. 통과한 문서 이름 또는 None."""
    if not used['8b']:
        post = rewrite8b(cand, wr)
        if post:
            if solve(post): wr_('8b-result.txt', '채택\n'); route.append('8b 채택'); return post
            wr_('8b-result.txt', '되돌림: 9 마지막 풀이 실패\n'); route.append('8b 되돌림(9 마지막 풀이 실패)')
    if solve(cand): return cand
    x = ground(cand, wr)
    if x and solve(x): return x
    return None

# ── 6~8 쓰기와 돌려보내기 ──
chosen, fallback = None, None
try:
    for wr in ['', '-r2']:
        if wr:
            if not ex('rewrite-input.txt'): pause('REWRITE: 초고·다듬은 판(과 근거·마지막 풀이)의 실패 항목 줄(7b 실패 줄, 7-4 건너뛰는 길, 7-5 성립 선지·이의, 7-7 충돌 줄, 7-1·7-6·정답 근거 결과, 7-3 틀림, 7-8 얕아짐 이유)을 rewrite-input.txt 에')
            route.append('쓰기 다시')
        if not ex(f'draft{wr}.md'): api('w', wr=wr)
        checks(f'draft{wr}', wr)
        if not ex(f'final{wr}.md'): api('f', wr=wr)
        checks(f'final{wr}', '-final' + wr)
        pd, ld, zd = state(wr); pf, lf, zf = state('-final' + wr)
        gline(f'draft{wr}: {ld}'); gline(f'final{wr}: {lf}')
        e13 = [s for s in (wr, '-final' + wr) if rd(f'e13{s}.txt').strip()]
        if e13 and not ex(f'e13-handled{wr}'): pause(f'E13: {e13} 에 E-13 표시 → 개요 〈보기〉 계획으로 돌려보낼지 처리 후 e13-handled{wr} 파일')
        cand, shallow = (f'final{wr}', zf) if all(pf.values()) else (f'draft{wr}', zd) if all(pd.values()) else (None, False)
        res = None
        if cand:
            if wr == '' and shallow:
                fallback = (cand, wr); gline(f'{cand} 통과, 정답 얕아짐(신호) → 남은 쓰기 다시로(통과 판 없으면 이 판)'); continue
            if wr and fallback and shallow: gline('다시 쓴 판도 정답 얕아짐 → 앞의 통과 판을 씀'); break
            res = finalize(cand, wr)
        elif not pf['7-1']:
            x = ground(f'final{wr}', wr)
            if x: res = finalize(x, wr)
        if res: chosen = res; break
except Capped as e:
    if not fallback: stop(str(e), '상한 도달')
    route.append('상한 도달(다시 쓰기 중)'); gline(str(e))
if not chosen and fallback:
    gline(f'앞의 통과 판 {fallback[0]} 로 마지막 확인'); chosen = finalize(*fallback)
if not chosen: stop('통과 판 없음 (gate.txt)')

def secs(src): return '\n\n'.join(f'## {x}\n\n' + sec(src, '## ' + x) for x in ['지문', '문항', '정답', '경쟁 선지', '분해표', '용어표', '문장표'] if sec(src, '## ' + x, required=False)) + '\n'
wr_('chosen.md', secs(rd(f'{chosen}.md'))); shutil.copy(f'{D}/solve-{chosen}.md', f'{D}/final-solve.md')
if not (set(route) - {r for r in route if r.startswith('8b') or r.startswith('개요 다시 검토')}):
    route.insert(0, '한 번에' if chosen.startswith('draft') or (chosen.startswith('post8b') and rd('pre8b-source.txt').startswith('draft')) else '표현만')
save_route(); wr_('chosen-source.txt', chosen + '\n')
if not ex('R-new.md'): py('read-check.py', 'chosen.md', 'R-new.md')
nonempty('R-new.md')
log(f'[{PAN}] 끝: 통과')
