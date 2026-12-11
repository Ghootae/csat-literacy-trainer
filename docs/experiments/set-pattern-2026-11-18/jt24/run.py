# jt14 판 하나(기준 절차 v5.1: V5 + 7-12·7-13·7-14·쓰기 지시·표 〈보기〉): 단계 L0~L3 마다 주제·개요 → 개요 검토(고치기·다시 검토·주제 교체는 L0 만) → 쓰기·점검(7-11 포함)·표현 다듬기·돌려보내기 → 8b 문체 다시 쓰기 → 9 마지막 풀이.
# 사용(저장소 루트): python3 -u docs/experiments/set-pattern-2026-11-18/jt24/run.py GM7-v1
# 이미 있는 산출물은 건너뛴다(이어 돌리기). 종료 10 = 사람이 파일을 옮겨 적어야 이어감(PAUSE.txt), 1 = 판 멈춤.
import os, re, sys, json, subprocess, shutil, fcntl, time
J = 'docs/experiments/set-pattern-2026-11-18/jt24'; PAN = sys.argv[1]; D = f'{J}/{PAN}'
sys.path.insert(0, J); from common import *
G, VER = PAN.split('-'); GD = f'{J}/{G}'
V1B = VER in ('v1b', 'v1c'); V1C = VER == 'v1c'; CS = G in ('CS16', 'H16', 'L12', 'S12', 'S11'); V52 = V1B or CS   # jt15: CS16 은 주제를 고르되(V1B 아님) v5.2 읽고 고치기·7-15·shape-B·판단 모양을 켠다(V52)   # jt14b: v1 을 v5.2(판단 모양·E-17·읽고 고치기)로 같은 주제로 다시. 바뀐 곳은 CHANGES-jt14b.md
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
RULE = json.loads(open(f'{GD}/gate-rules.json').read()); USE76, USE77, USE711 = RULE['use76'], RULE['use77'], RULE.get('use711', True)
USE712, USE714 = RULE.get('use712', True), RULE.get('use714', True)   # 원본이 걸린 점검은 그 기출에서 보고만(V5 9·10절)
USE712P = RULE['use712p'] if 'use712p' in RULE else not (os.path.exists(f'{GD}/orig-marks-jt14b.txt') and '지문 기호 반복' in open(f'{GD}/orig-marks-jt14b.txt', encoding='utf8').read())   # jt14b: 원본 지문이 기호를 두 번 쓰면 그 부분만 보고만(7-12 의 안 쓰인 표시와 따로)
level = 'L0'
def api(step, tr='', wr='', cand='', env=None):
    r = subprocess.run(['node', f'{J}/call.mjs'], env=dict(os.environ, PAN=PAN, STEP=step, TR=tr, WR=wr, CAND=cand, LEVEL=level, **(env or {})), capture_output=True, text=True); log((r.stdout.strip().split('\n') or [''])[-1][:230])
    if r.returncode == 5: raise Capped(r.stdout.strip().split('\n')[-1])
    if r.returncode: stop(f'{step}{tr}{wr} 호출 rc={r.returncode}(형식 실패 4, 장부 멈춤 3, API 실패 2) {r.stdout.strip()[-200:]} {r.stderr[-300:]}')
def py(script, *args):
    r = subprocess.run(['python3', f'{J}/{script}', PAN, *args], env=dict(os.environ, LEVEL=level), capture_output=True, text=True)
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
        with open(f'{D}/outline.lock' if V1B else f'{GD}/outline.lock', 'w') as lk:   # 같은 기출의 개요 첫 호출은 한 번에 하나(주제 겹침 막기). jt14b 는 주제 고정이라 판 폴더 안 잠금(기출 폴더는 건드리지 않음)
            fcntl.flock(lk, fcntl.LOCK_EX)
            if not ex(f'outline{tr}.md'): api('o', tr)
            name = topic_of(rd(f'outline{tr}.md'))
            if not name: pause(f'TOPICNAME: outline{tr}.md 에서 주제 이름을 못 읽음 → topic{tr}.txt 에 한 줄, {G}/topics.md 에 "- 이름({PAN})"')
            wr_(f'topic{tr}.txt', name + '\n')
            old = open(f'{GD}/topics.md', encoding='utf8').read() if os.path.exists(f'{GD}/topics.md') else ''
            line = f'- {name}({PAN})\n'
            if not V1B and line not in old: open(f'{GD}/topics.md', 'a', encoding='utf8').write(line)   # jt14b 는 기출 폴더 topics.md 를 고치지 않음
def verdict(f):
    t = rd(f); m = re.findall(r'우선순위\s*판정\**\s*[:：]\s*1\s*=\s*(통과|불통과)\s*;\s*2\s*=\s*(통과|불통과)\s*;\s*3\s*=\s*(통과|불통과)\s*;\s*금지\s*목록\s*=\s*(통과|위반)', t)
    if not m: pause(f'REVIEWLINE: {f} 에 우선순위판정 줄이 없음')
    p1, p2, p3, ban = m[-1]
    q10 = re.search(r'(?m)^[ \t*]*(Q10 표 설계:[^\n]*)', t); c = concl(re.sub(r'(?m)^[ \t*]*Q10 표 설계:[^\n]*\n', '', t))   # Q10 줄이 '## 결론' 바로 밑에 와도 결론 첫 줄은 기존 형식의 줄(V5.1 10절: Q10 은 판정에 안 들어감)
    p1ok = p1 == '통과' and ban == '통과'; p23 = p2 == '통과' and p3 == '통과'
    table = '주제를 바꿔야 함' if not p1ok else '고친 뒤(다시 검토)' if not p23 else '그대로' if '그대로' in c else '고친 뒤(다시 검토 없음)'
    gline(f'{f}: 우선순위 1={p1} 2={p2} 3={p3} 금지목록={ban} / 검토 결론 "{c[:40]}" / {q10.group(1)[:60] if q10 else "Q10 줄 없음"} → 표: {table}')
    return p1ok, p23, c
if VER == 'v2':
    while not os.path.exists(f'{J}/{G}-v1/topic.txt'):
        if os.path.exists(f'{J}/{G}-v1/STOP.txt') or os.path.exists(f'{J}/{G}-v1/PAUSE.txt'): pause('v1 이 첫 개요 전에 멈춤')
        time.sleep(30)
def plan(trs):
    """한 단계의 주제·개요. 통과한 개요 파일 이름 또는 None."""
    for tr in trs:
        if tr == '-r2': route.append('주제 다시')
        outline(tr)
        if not ex(f'outline-review{tr}.md'): api('r', tr)
        p1ok, p23, c = verdict(f'outline-review{tr}.md')
        if p1ok and p23:
            if '그대로' in c: return tr, f'outline{tr}.md'
            if not ex(f'outline2{tr}.md'): api('o2', tr)
            return tr, f'outline2{tr}.md'
        if p1ok:
            if not ex(f'outline2{tr}.md'): api('o2', tr, env={'NEEDRR': '1'})
            if not ex(f'outline-rereview{tr}.md'): api('rr', tr)
            q1, q23, _ = verdict(f'outline-rereview{tr}.md')
            if q1 and q23: route.append('개요 다시 검토(통과)'); return tr, f'outline2{tr}.md'
            route.append('개요 다시 검토(실패)')
    return None, None
def approve(tr, approved):
    """승인 개요 → approved.md(단계마다 덮어씀, 사본 approved{tr}.md · L0 첫 주제는 approved-L0.md)·paras.txt·BPH.txt·axis.md."""
    ap = rd(approved); ap = ap[ap.rfind('## 개요'):]
    try: outline_sec(ap, 1), outline_sec(ap, 13)
    except AssertionError as e: pause(f'OUTLINESEC: {approved} {e}')
    wr_('approved.md', ap.strip() + '\n'); wr_(f'approved{tr or "-L0"}.md', ap.strip() + '\n')
    m = re.findall(r'쌍둥이\s*문단\s*수\**\s*[:：]\s*\**\s*(\d+)', ap) or re.findall(r'쌍둥이\s*문단\s*수\**\s*[:：]\s*\**\s*(\d+)', rd(approved.replace('outline2', 'outline')))
    pp = re.findall(r'쌍둥이\s*문단\s*수\s*\(([가나])\)\**\s*[:：]\s*\**\s*(\d+)', ap)   # jt15: (가)(나) 따로 개요 문단 수
    if pp: wr_('paras-parts.txt', ' '.join(f'{k}={n}' for k, n in dict(pp).items()) + '\n')
    manual = f'paras-in{tr}.txt'
    if ex(manual): wr_('paras.txt', rd(manual).strip() + '\n')
    elif m: wr_('paras.txt', m[-1] + '\n')
    else: pause(f'PARAS: 승인된 개요({approved})의 쌍둥이 문단 수를 {manual} 에 숫자로')
    H, AXIS = h_axis(open(f'{GD}/BP.md', encoding='utf8').read())
    wr_('BPH.txt', H + '\n'); wr_('axis.md', '[비교 축]\n\n' + AXIS + '\n')  # jt9 와 같음: 7b·7-8 은 설계도 H절

# ── 7 점검 ──
def checks(doc, suf, pre=None):
    if not ex(f'check{suf}.md'): py('check.py', f'{doc}.md', f'check{suf}.md', 'full')
    if not ex(f'struct-check{suf}.md'): py('struct.py', f'{doc}.md', suf)
    if not ex(f'dispute{suf}.md'): py('dispute.py', f'{doc}.md', suf)
    if not ex(f'bogi-conflict{suf}.md'): py('extra.py', f'{doc}.md', f'bogi-conflict{suf}.md', 'bogi')
    if not ex(f'depth{suf}.md'): py('extra.py', f'{doc}.md', f'depth{suf}.md', 'depth')
    if not ex(f'b11{suf}.md'): py('b11.py', f'{doc}.md', suf)
    py('extra.py', f'{doc}.md', f'r712{suf}.txt', 'marks'); py('extra.py', f'{doc}.md', f'r714{suf}.txt', 'table')
    py('code-check.py', f'{doc}.md', suf, *([pre] if pre else []))
    nonempty(f'check{suf}.md', f'struct-blind{suf}.md', f'struct-check{suf}.md', f'dispute{suf}.md', f'bogi-conflict{suf}.md', f'depth{suf}.md')
    mk = [l for l in rd(f'flags{suf}.txt').split('\n') if l.strip()]; d = concl(rd(f'depth{suf}.md'))
    if d.startswith('얕아짐'): mk.append('정답 깊이: ' + d)
    c = b11(suf)
    if USE711 and c.startswith('정오가 갈리는 모호함'): mk += marks711(c)
    mk += marks712714(suf)
    wr_(f'marks{suf}.txt', ' / '.join(mk) if mk else '표시 없음')
def r712(suf): return rd(f'r712{suf}.txt').strip()
def r714(suf): return rd(f'r714{suf}.txt').strip()
def r712parts(suf):
    """7-12 실패 줄 → (안 쓰인 표시, 지문 기호 반복). 없으면 ''."""
    a = r712(suf); u = rp = ''
    if a.startswith('7-12: 실패'):
        for it in a.split('—', 1)[1].split(';'):
            it = it.strip()
            if it.startswith('안 쓰인 표시'): u = it[len('안 쓰인 표시'):].strip()
            elif it.startswith('지문 기호 반복'): rp = it[len('지문 기호 반복'):].strip()
    return u, rp
def ok712(suf):
    u, rp = r712parts(suf); return not ((u and USE712) or (rp and USE712P))
def marks712714(suf):
    """7-12·7-14 실패면 8 표현 다듬기에 넘길 줄(원본이 걸린 기출은 보고만이라 넣지 않음)."""
    out = []; a, b = r712(suf), r714(suf)
    u, rp = r712parts(suf)
    if USE712 and u: out.append('7-12: 표시 ' + u + ' 가 선지에 안 쓰임 → 〈보기〉에서 그 표시만 지우거나 그 표시를 쓰는 선지 표현으로(정오·판단·번호 그대로)')
    if USE712P and rp: out.append('7-12: 지문 기호 ' + rp + ' 가 지문에서 두 번 이상 나옴 → 두 번째부터는 그 대상의 이름이나 \'이 ~\' 같은 말로(선지·정오·판단 그대로)')
    if USE714 and b.startswith('7-14: 실패'): out.append('7-14: 표 형식만 고칠 것(' + b.split('—', 1)[1].strip() + ')')
    return out
def b11(suf): return C(f'b11{suf}.md', r'(모호함 없음|정오가 같은 모호함만|정오가 갈리는 모호함)')
def marks711(c):
    """'정오가 갈리는 모호함: ③ '낱말' …' → 선지마다 한 줄. 번호·낱말을 못 가르면 결론 글을 그대로 넣는다."""
    rest = re.split(r'/\s*정오가 같은', c[len('정오가 갈리는 모호함'):])[0].strip(' :：')
    pairs = re.findall(r'([①②③④⑤])[^①②③④⑤\'‘"“]*[\'‘"“]([^\'’"”]+)[\'’"”]', rest)
    tail = ' 두 갈래로 읽혀 정오가 갈림 → 그 선지의 그 낱말만 한 읽기로 좁힐 것(정오·판단·번호는 그대로)'
    if not pairs: return [f'7-11: {rest} —' + tail]
    return [f"7-11: 선지 {n} 의 '{w}'이(가)" + tail for n, w in pairs]
def signals(suf):
    t = rd(f'struct-check{suf}.md'); out = []
    for k in ('보기없이둘', '같은판단둘'):
        m = re.findall(k + r'\s*=\s*\**\s*(없음|있음)', t); out.append(f'{k}={m[-1] if m else "?"}')
    return ' '.join(out)
def judge(suf, with74=True):
    k = json.loads(rd(f'check{suf}.json'))
    d = C(f'dispute{suf}.md', r'시비 (없음|있음)'); b = C(f'bogi-conflict{suf}.md', r'충돌 (없음|있음)')
    c11 = b11(suf)
    p = {'7-1': bool(k['s1'] and k['s2']), '7-3': k['틀림'] == 0, '7-5': d.startswith('시비 없음'), '7-7': b.startswith('충돌 없음') or not USE77, '7-11': not c11.startswith('정오가 갈리는 모호함') or not USE711,
         '7-12': ok712(suf), '7-14': not r714(suf).startswith('7-14: 실패') or not USE714}
    line = f'7-1 s1={k["s1"]} s2={k["s2"]} / 7-3 틀림 {k["틀림"]} 확인못함 {k["확인못함"]} 과장 {k["과장"]} / 7-5 {d} / 7-7 {b}' + ('' if USE77 else '(보고만)') + f' / 7-11 {c11}' + ('' if USE711 else '(보고만)') + f' / {r712(suf)}' + ('' if USE712 and USE712P else '(안 쓰인 표시 보고만)' if not USE712 else '(지문 기호 반복 보고만)') + f' / {r714(suf)}' + ('' if USE714 else '(보고만)')
    z = ''
    if with74:
        s = C(f'struct-check{suf}.md', r'구조 (통과|실패)'); z = C(f'depth{suf}.md', r'(깊이 유지|얕아짐)')
        p['7-4'] = s.startswith('구조 통과')
        line += f' / 7-4 {s} · S3 신호 {signals(suf)} / 7-8 {z}(신호)'
    return p, line + ' → ' + ('통과' if all(p.values()) else '불통과(' + ', '.join(x for x in p if not p[x]) + ')')
def sufof(doc):
    m = re.match(r'(draft|final|ground|post8b|rfix)((?:-L[123])?(?:-r2)?)$', doc); return {'draft': '', 'final': '-final', 'ground': '-ground', 'post8b': '-8b', 'rfix': '-rf'}[m.group(1)] + (m.group(2) or '')
def solve(doc):
    f = f'solve-{doc}.md'
    if not ex(f): py('check.py', f'{doc}.md', f, 'solve2')
    nonempty(f); k = json.loads(rd(f'solve-{doc}.json')); ok = bool(k['s1'] and k['s2'])
    gline(f'7-6 {doc}: s1={k["s1"]} s2={k["s2"]} → ' + ('통과' if ok else '불통과' if USE76 else '불통과(보고만)'))
    return ok or not USE76

DEEP_V52 = '정답이 얕아졌다는 표시가 있으면 [H절 판단 모양]의 근거의 꼴대로 비교 축이 드러나게 표현을 고친다. 새 판별 절차·시험·계산 걸음을 들이지 않는다. 표현으로 안 되면 고치지 않는다(7-8 은 신호).'
def build_rewrite_input(wbase, rin):
    """jt14b: 쓰기부터 다시 하기 입력(실패 항목 줄)을 점검 파일에서 자동으로 만든다(jt14 v1 은 사람이 옮겨 적었음). 7-4·7-8 실패 요약 끝에 V5 §11 의 바꾼 문장을 붙인다(L3 은 H절에 묶이지 않아 뺌)."""
    out = [f'[이 단계({level}) 지난 판 점검 결과] 초고와 다듬은 판 둘 다의 실패 항목이다. 정답·경쟁 선지 번호와 정오는 그대로 두고, 같은 자리가 걸리지 않게 쓴다.']; has74 = False
    for doc, label in ((f'draft{wbase}', '초고(draft)'), (f'final{wbase}', '다듬은 판(final)')):
        suf = sufof(doc); p, line = judge(suf); d = concl(rd(f'depth{suf}.md'))
        out.append(f'\n## {label} — ' + ('통과' if all(p.values()) else '불통과(' + ', '.join(x for x in p if not p[x]) + ')')); out.append('- 점검 결과 줄: ' + line)
        sc = [l.strip() for l in rd(f'struct-check{suf}.md').split('\n') if re.search(r'S[1-5]', l) and '실패' in l]; out += ['- ' + l[:500] for l in sc[:6]]
        dp = [l.strip() for l in rd(f'dispute{suf}.md').split('\n') if '성립' in l and '불성립' not in l and '|' not in l]; out += ['- 7-5 ' + l[:300] for l in dp[:4]]
        if not p['7-7']: out.append('- 7-7 충돌: ' + concl(rd(f'bogi-conflict{suf}.md'))[:300])
        if not p['7-11']: out.append('- 7-11: ' + concl(rd(f'b11{suf}.md'))[:300])
        out.append('- 정답 깊이(7-8, 신호): ' + d[:300]); has74 = has74 or not p.get('7-4', True) or d.startswith('얕아짐')
    out.append('\n[이 단계 게이트 기록 끝부분]\n' + '\n'.join(rd('gate.txt').strip().split('\n')[-8:]))
    if has74 and level != 'L3': out.append('\n' + DEEP_V52)
    if V1C and ex('rewrite-input-extra.txt'): out.append('\n' + rd('rewrite-input-extra.txt').strip())   # jt14c: 사용자가 지시한 7-5 원인을 그대로 덧붙임
    wr_(rin, '\n'.join(out) + '\n')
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
    checks(doc, sufof(doc)); p, line = judge(sufof(doc)); gline(f'{doc}: {line}')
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
def fmt8b(cand, wr):
    """8b 출력의 형식 검사(2차 지시). 어긋난 이유 목록."""
    try: body_, pre_ = sec(rd(f'rw{wr}.md'), '## 지문'), sec(rd(f'{cand}.md'), '## 지문')
    except AssertionError: return ['지문 절 없음']
    why = []
    if re.search(r'(?m)^\s*[-*] ', body_): why.append('지문에 글머리표 줄')
    if '→' in body_: why.append('지문에 →')
    ln = lambda t: len(re.sub(r'\s', '', re.sub(r'\[\d+문단\]', '', t))); r = ln(body_) / ln(pre_)
    if not 0.8 <= r <= 1.25: why.append(f'지문 길이 전 대비 {r:.3f}')
    return why
def call_rw(cand, wr, fix):
    r = subprocess.run(['node', f'{J}/call.mjs'], env=dict(os.environ, PAN=PAN, STEP='rw', WR=wr, CAND=cand, LEVEL=level, RWFIX='1' if fix else ''), capture_output=True, text=True); log((r.stdout.strip().split('\n') or [''])[-1][:230])
    if r.returncode == 5: return '상한 도달(부르지 않음)'
    if r.returncode == 4: return '형식 실패'
    if r.returncode: stop(f'rw 호출 rc={r.returncode} {r.stdout.strip()[-200:]} {r.stderr[-300:]}')
def rewrite8b(cand, wr):
    used['8b'] = True
    def back(why):
        wr_('8b-result.txt', f'되돌림: {why}\n'); route.append(f'8b 되돌림({why})'); gline(f'8b({cand}) 채택 불가 → 다시 쓰기 전 판: {why}'); return None
    wr_('pre8b.md', rd(f'{cand}.md')); wr_('pre8b-source.txt', cand + '\n')
    if not ex(f'rw{wr}.md') or ex(f'rw{wr}-FORMAT-FAIL.txt'):
        if ex(f'rw{wr}-FORMAT-FAIL.txt'): return back('형식 실패')
        err = call_rw(cand, wr, False)
        if err: return back(err)
    why = fmt8b(cand, wr)
    if why and not ex(f'rw{wr}-fmt1.md'):   # 형식 실패면 문장을 덧붙여 한 번만 다시
        shutil.copy(f'{D}/rw{wr}.md', f'{D}/rw{wr}-fmt1.md'); shutil.copy(f'{D}/rw{wr}-prompt.md', f'{D}/rw{wr}-fmt1-prompt.md')
        open(f'{D}/8b-format.txt', 'a', encoding='utf8').write(f'1차 형식 실패(rw{wr}): ' + ', '.join(why) + '\n'); gline(f'8b 형식 실패({cand}): ' + ', '.join(why) + ' → 한 번 다시')
        err = call_rw(cand, wr, True)
        if err: return back(err)
        why = fmt8b(cand, wr)
    if why:
        if ex(f'rw{wr}-fmt1.md'): open(f'{D}/8b-format.txt', 'a', encoding='utf8').write(f'재실행 형식 실패(rw{wr}): ' + ', '.join(why) + '\n')
        return back('형식 실패: ' + ', '.join(why))
    pre, new = rd(f'{cand}.md'), rd(f'rw{wr}.md'); doc = f'post8b{wr}'; suf = sufof(doc)
    mile = sec(new, '## 이정표 대조', required=False)   # V5 8절: 다시 쓰기 전 판의 이정표 문장이 빠지면 신호('이정표 빠짐', 되돌림 사유 아님)
    gone_m = [l.strip() for l in mile.split('\n') if '빠짐' in l and '빠짐 없음' not in l]
    if gone_m: route.append('이정표 빠짐'); gline(f'8b 신호({cand}): 이정표 빠짐 {len(gone_m)}곳 — ' + ' | '.join(x[:80] for x in gone_m[:3]))
    elif not mile.strip(): gline(f'8b 신호({cand}): 이정표 대조 출력 없음')
    try:
        parts = [f'## {x}\n\n' + sec(new, '## ' + x) for x in ['지문', '문항']] + [f'## {x}\n\n' + sec(pre, '## ' + x) for x in ['정답', '경쟁 선지', '분해표', '용어표'] if sec(pre, '## ' + x, required=False)]
        a, b = stem_choices(sec(pre, '## 문항')), stem_choices(sec(new, '## 문항')); bogi(sec(new, '## 문항'))
    except (AssertionError, IndexError) as e: return back(f'출력에서 지문·문항·선지를 못 읽음')
    wr_(f'{doc}.md', '\n\n'.join(parts) + '\n')
    bad = []
    if a != b: bad.append('발문·선지 글자가 달라짐')
    lost = sorted(nums(pb(pre)) - nums(pb(rd(f'{doc}.md')))); added = sorted(nums(pb(rd(f'{doc}.md'))) - nums(pb(pre)))
    if lost or added: bad.append('수치 달라짐: 사라짐 ' + (', '.join(lost) or '없음') + ' / 새로 생김 ' + (', '.join(added) or '없음'))
    # 8b 점검(V5 2절): 7-1·7-3·7-5·7-7·7-11 만
    if not ex(f'check{suf}.md'): py('check.py', f'{doc}.md', f'check{suf}.md', 'full')
    if not ex(f'dispute{suf}.md'): py('dispute.py', f'{doc}.md', suf)
    if not ex(f'bogi-conflict{suf}.md'): py('extra.py', f'{doc}.md', f'bogi-conflict{suf}.md', 'bogi')
    if not ex(f'b11{suf}.md'): py('b11.py', f'{doc}.md', suf)
    py('extra.py', f'{doc}.md', f'r712{suf}.txt', 'marks'); py('extra.py', f'{doc}.md', f'r714{suf}.txt', 'table')
    nonempty(f'check{suf}.md', f'dispute{suf}.md', f'bogi-conflict{suf}.md')
    py('code-check.py', f'{doc}.md', suf, f'{cand}.md')
    p, line = judge(suf, with74=False); gline(f'{doc}: {line}')
    bad += [x + ' 불통과' for x in p if not p[x]]
    # 신호(채택에 영향 없음): 새 과장·확인 못 함, 용어 사라짐, 길이
    k0 = json.loads(rd(f'check{sufof(cand)}.json')); k1 = json.loads(rd(f'check{suf}.json'))
    sq = lambda s: re.sub(r'\s', '', s)
    terms = kept_terms(pre); gone = [w for w in terms if sq(w) in sq(pb(pre)) and sq(w) not in sq(pb(rd(f'{doc}.md')))]
    ln = lambda t: len(re.sub(r'\s', '', re.sub(r'\[\d+문단\]', '', sec(t, '## 지문'))))
    r = ln(rd(f'{doc}.md')) / ln(pre)
    sig = [f'7-3 과장 {k0["과장"]}→{k1["과장"]}, 확인 못 함 {k0["확인못함"]}→{k1["확인못함"]}(개수)',
           '용어 사라짐: ' + (', '.join(gone) or '없음') if terms else '용어 사라짐: 확인 못 함(다시 쓰기 전 판에 용어표 낱말 없음)',
           f'지문 길이 전 대비 {r:.3f}' + ('' if 0.9 <= r <= 1.1 else '(0.9~1.1 밖)')]
    gline(f'8b 신호({cand} → {doc}): ' + ' / '.join(sig))
    wr_(f'code8b{wr}.md', f'# 8b 코드 점검 ({cand} → {doc})\n\n- 발문·선지 글자 같음: {"예" if a == b else "아니오"}\n- 사라진 수치: {lost or "없음"} / 새로 생긴 수치: {added or "없음"}\n- 용어표 남김 낱말 {len(terms)}개\n' + ''.join(f'- 신호: {x}\n' for x in sig))
    if bad: return back('; '.join(bad))
    return doc
rfbase = {}
def basedoc(c):
    while c in rfbase: c = rfbase[c]
    return c
def rf_high(f):
    """읽기 결과 파일 → (N, M) = 걸리는 곳 수, 확신 높음 수."""
    last = [l for l in rd(f).strip().split('\n') if l.strip()][-1].replace('*', '')
    m = re.match(r'걸리는 곳 있음\s*[:：]\s*(\d+)개\s*\(\s*확신\s*높음\s*(\d+)개', last)
    if m: return int(m.group(1)), int(m.group(2))
    if last.startswith('걸리는 곳 없음'): return 0, 0
    stop(f'읽기 마지막 줄 형식: {f} {last[:80]}')
def readfix(doc, wr):
    """V5 §12(jt14b): 8b 채택/되돌림 뒤 판마다 한 번. 읽기(무료) → 높음 M≥1 이면 고치기(유료 한 번) → 다시 읽기 + 판 통과 점검 전부 → 높음이 줄고 나빠진 점검이 없을 때만 채택. 고친 문서 이름 또는 doc."""
    if not V52: return doc
    rf = f'rf-read{wr}.md'
    if not ex(rf): py('rf-read.py', f'{doc}.md', rf)
    N, M = rf_high(rf)
    def done(res, why, adopt, M2='-', worse='없음'):
        wr_('rf-result.txt', f'{"채택" if adopt else "되돌림" if res != "해당 없음" else "해당 없음"} — 높음 {M}→{M2}, 나빠진 점검: {worse}' + (f' ({why})' if why else '') + f' [읽기 1: {N}개(높음 {M}개)]\n')
        route.append('읽고 고치기: ' + ('채택' if adopt else '해당 없음(높음 0)' if res == '해당 없음' else f'되돌림({why})')); gline(f'읽고 고치기({doc}): ' + open(f'{D}/rf-result.txt', encoding='utf8').read().strip())
        return res
    if M == 0: done('해당 없음', '', False); return doc
    new = f'rfix{wr}'
    if not ex(f'rf-fix{wr}.md') or ex(f'rf-fix{wr}-FORMAT-FAIL.txt'):
        if ex(f'rf-fix{wr}-FORMAT-FAIL.txt'): return done(doc, '고치기 형식 실패', False)
        r = subprocess.run(['node', f'{J}/call.mjs'], env=dict(os.environ, PAN=PAN, STEP='rfx', WR=wr, CAND=doc, LEVEL=level), capture_output=True, text=True); log((r.stdout.strip().split('\n') or [''])[-1][:230])
        if r.returncode == 5: return done(doc, '상한 도달(부르지 않음)', False)
        if r.returncode == 4: return done(doc, '고치기 형식 실패', False)
        if r.returncode: stop(f'rfx 호출 rc={r.returncode} {r.stdout.strip()[-200:]} {r.stderr[-300:]}')
    pre, fx = rd(f'{doc}.md'), rd(f'rf-fix{wr}.md')
    try:
        parts = [f'## {x}\n\n' + sec(fx, '## ' + x) for x in ['지문', '문항']] + [f'## {x}\n\n' + sec(pre, '## ' + x) for x in ['정답', '경쟁 선지', '분해표', '용어표'] if sec(pre, '## ' + x, required=False)]
        a, b = stem_choices(sec(pre, '## 문항')), stem_choices(sec(fx, '## 문항')); bogi(sec(fx, '## 문항'))
    except (AssertionError, IndexError): return done(doc, '출력에서 지문·문항·선지를 못 읽음', False)
    wr_(f'{new}.md', '\n\n'.join(parts) + '\n'); rfbase[new] = doc
    bad = []
    if a != b: bad.append('발문·선지 글자가 달라짐')
    lost = sorted(nums(pb(pre)) - nums(pb(rd(f'{new}.md')))); added = sorted(nums(pb(rd(f'{new}.md'))) - nums(pb(pre)))
    if lost: bad.append('수치 사라짐 ' + ', '.join(lost))
    if added: gline(f'읽고 고치기 신호: 새로 생긴 수치 {", ".join(added)}(7-3 으로 확인)')
    ln = lambda t: len(re.sub(r'\s', '', re.sub(r'\[\d+문단\]', '', sec(t, '## 지문'))))
    rr = ln(rd(f'{new}.md')) / ln(pre)
    if not 0.8 <= rr <= 1.25: bad.append(f'지문 길이 전 대비 {rr:.3f}')
    mile = sec(fx, '## 이정표 대조', required=False)
    if [l for l in mile.split('\n') if '빠짐' in l and '빠짐 없음' not in l]: route.append('이정표 빠짐(읽고 고치기)'); gline('읽고 고치기 신호: 이정표 빠짐')
    if bad: return done(doc, '; '.join(bad), False)
    # 다시 점검: 새 세션 읽기 + 판 통과 점검 전부(7-1·7-3·7-4·7-5·7-6·7-7·7-11·7-12·7-14)
    s0, s1 = sufof(doc), sufof(new)
    checks(doc, s0, f'{rd("pre8b-source.txt").strip()}.md' if doc.startswith('post8b') else None)
    checks(new, s1, f'{doc}.md')
    p0, l0 = judge(s0); p1, l1 = judge(s1); gline(f'{doc}(읽고 고치기 전): {l0}'); gline(f'{new}(읽고 고친 뒤): {l1}')
    p0['7-6'] = True; p1['7-6'] = solve(new)   # 전 판은 finalize 에서 7-6 을 통과했다
    worse = [x for x in p1 if p0.get(x, True) and not p1[x]]
    rf2 = f'rf-read2{wr}.md'
    if not ex(rf2): py('rf-read.py', f'{new}.md', rf2)
    N2, M2 = rf_high(rf2)
    if worse: return done(doc, '점검이 나빠짐', False, M2, ', '.join(worse))
    if not M2 < M: return done(doc, f'높음이 줄지 않음(읽기 2: {N2}개 중 높음 {M2}개)', False, M2)
    return done(new, '', True, M2)
def finalize(cand, wr):
    """고른 판 → 8b(판마다 한 번) → [jt14b: 읽고 고치기] → 9 마지막 확인. 통과한 문서 이름 또는 None."""
    if not used['8b']:
        post = rewrite8b(cand, wr)
        if post:
            if solve(post): wr_('8b-result.txt', '채택\n'); route.append('8b 채택'); return readfix(post, wr)
            wr_('8b-result.txt', '되돌림: 9 마지막 풀이 실패\n'); route.append('8b 되돌림(9 마지막 풀이 실패)')
    if solve(cand): return readfix(cand, wr)
    x = ground(cand, wr)
    if x and solve(x): return readfix(x, wr)
    return None

# ── 2~8 단계적 풀기(V5 4절): 단계마다 주제·개요 → 쓰기와 돌려보내기. 정답 근거 다듬기·8b 는 판마다 한 번 ──
def write(wbase):
    """한 단계의 쓰기(쓰기 다시 한 번까지). 통과한 문서 이름 또는 None."""
    for wr in [wbase, wbase + '-r2']:
        if wr.endswith('-r2'):
            rin = f'rewrite-input{wbase}.txt'
            if not ex(rin) and V52: build_rewrite_input(wbase, rin)
            if not ex(rin): pause(f'REWRITE: 이 단계({level}) 초고·다듬은 판(과 근거·마지막 풀이)의 실패 항목 줄(7b 실패 줄, 7-5 성립 선지·이의, 7-7 충돌 줄, 7-11 갈리는 선지·낱말, 7-1·7-6·정답 근거 결과, 7-3 틀림)을 {rin} 에')
            route.append('쓰기 다시')
        if not ex(f'draft{wr}.md'): api('w', wr=wr)
        checks(f'draft{wr}', wr)
        if not ex(f'final{wr}.md'): api('f', wr=wr)
        checks(f'final{wr}', '-final' + wr)
        pd, ld = judge(wr); pf, lf = judge('-final' + wr)
        for k in ('7-11', '7-12', '7-14'):
            if not pd[k]: route.append(f'{k} 초고 실패→' + ('다듬어 고침' if pf[k] else '다듬은 판도 실패'))
        gline(f'draft{wr}: {ld}'); gline(f'final{wr}: {lf}')
        e13 = [s for s in (wr, '-final' + wr) if rd(f'e13{s}.txt').strip()]
        if e13 and not ex(f'e13-handled{wr}'): pause(f'E13: {e13} 에 E-13 표시 → 개요 〈보기〉 계획으로 돌려보낼지 처리 후 e13-handled{wr} 파일')
        cand = f'final{wr}' if all(pf.values()) else f'draft{wr}' if all(pd.values()) else None
        res = None
        if cand: res = finalize(cand, wr)
        elif not pf['7-1']:
            x = ground(f'final{wr}', wr)
            if x: res = finalize(x, wr)
        if res: return res
    return None
chosen = None
try:
    for level, trs, wbase in [('L0', [''] if V1B else ['', '-r2'], ''), ('L1', ['-L1'], '-L1'), ('L2', ['-L2'], '-L2'), ('L3', ['-L3'], '-L3')]:
        route.append(level); wr_('level.txt', level + '\n')
        if V1C and level == 'L0' and ex('outline-rereview-L0-fact.md') and ex('outline2.md') and ex('L0-PRESET.txt'):   # jt14c 2단계: jt14b 의 L0 고친 개요가 §14 다시 검토를 통과해 그 개요로 쓰기부터
            route.append('L0 개요(jt14b) → §14 다시 검토 통과'); tr, approved = '', 'outline2.md'; gline('L0: jt14b 의 L0 고친 개요를 §14 다시 검토(outline-rereview-L0-fact.md)로 승인')
        else: tr, approved = plan(trs)
        if not approved: gline(f'{level}: 개요 통과 판 없음'); continue
        approve(tr, approved)
        chosen = write(wbase)
        if chosen: break
        gline(f'{level}: 통과 판 없음(쓰기 다시까지)')
except Capped as e: stop(str(e), '상한 도달')
if not chosen: stop('통과 판 없음 (L3 까지, gate.txt)')

def secs(src): return '\n\n'.join(f'## {x}\n\n' + sec(src, '## ' + x) for x in ['지문', '문항', '정답', '경쟁 선지', '분해표', '용어표', '문장표'] if sec(src, '## ' + x, required=False)) + '\n'
wr_('chosen.md', secs(rd(f'{chosen}.md'))); shutil.copy(f'{D}/solve-{chosen}.md', f'{D}/final-solve.md')
at = route.index(level) + 1   # 통과한 단계 안의 길
if all(r.startswith('8b') or r.startswith('개요 다시 검토') or r.startswith('읽고 고치기') or r.startswith('이정표 빠짐') for r in route[at:]):
    bd = basedoc(chosen); route.insert(at, '한 번에' if bd.startswith('draft') or (bd.startswith('post8b') and rd('pre8b-source.txt').startswith('draft')) else '표현만')
# 7-13 함정 전용 문장(V5 9절, 신호): 판의 마지막 채택본(8b 채택이면 8b 판)에만 한 번
if not ex('b13-chosen.md'):
    r = subprocess.run(['python3', f'{J}/b13.py', PAN, 'chosen.md', '-chosen'], env=dict(os.environ), capture_output=True, text=True); log((r.stdout.strip().split('\n') or [''])[-1][:200])
    if r.returncode: gline('7-13(신호) 실행 실패: ' + (r.stderr or r.stdout)[-200:])
if ex('b13-chosen.md'):
    c13 = [l for l in rd('b13-chosen.md').split('\n') if l.strip()][-1].replace('*', '').strip(); gline('7-13(신호): ' + c13[:200]); route.append('7-13 신호: ' + c13[:60])
if V52:   # jt14b: 7-15 억지 문장(신호)·판단 모양 점검 B(신호). 둘 다 codex 무료, 판 통과·채택에 넣지 않음
    for sc, outn, tag in (('b15.py', 'b15-chosen.md', '7-15'), ('bshapeB.py', 'shape-B.md', '판단 모양 B')):
        if not ex(outn):
            r = subprocess.run(['python3', f'{J}/{sc}', PAN, 'chosen.md', outn], env=dict(os.environ), capture_output=True, text=True); log((r.stdout.strip().split('\n') or [''])[-1][:200])
            if r.returncode: gline(f'{tag}(신호) 실행 실패: ' + (r.stderr or r.stdout)[-200:])
        if ex(outn):
            c = [l for l in rd(outn).split('\n') if l.strip()][-1].replace('*', '').strip(); gline(f'{tag}(신호): ' + c[:200])
            if tag == '7-15': route.append('7-15 신호: ' + c[:60])
save_route(); wr_('chosen-source.txt', chosen + '\n')
if CS and not ex('FACT-UNSURE.md'): py('fact_unsure.py')   # jt15: V5 §14 따로 기록(0원, 코드)
if not ex('R-new.md'): py('read-check.py', 'chosen.md', 'R-new.md')
nonempty('R-new.md')
log(f'[{PAN}] 끝: 통과')
