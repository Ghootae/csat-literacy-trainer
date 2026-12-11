# jt23 (2026-12-10, 웹 작성): 비판 → 수정 → 일반 독자 판단 사이클, 두 갈래 맞붙이기.
#   갈래 ds = 비판·수정 모두 딥시크 V4-Pro, 최대 6바퀴 / 갈래 cs = 비판 Claude 소넷 5.5 + 수정 솔, 최대 3바퀴.
#   판단자(일반 독자) = 제미나이 3.1 Pro, 바퀴마다 새로 두 번. 둘 다 OK + 둘 다 정답 → 멈춤.
#   시작 전 판단자 보정(원본 OK, 1차 판 아님이어야 함), 끝에 블라인드 점수(제미나이, 순서 섞어 두 번).
# 설계: docs/handoffs/strategy/twin-gen/adversarial/DESIGN-critic-reviser-v0.md (v0 + v1)
# 사용(저장소 루트): python3 -u docs/experiments/set-pattern-2026-11-18/jt23/adv.py   (MOCK=1 이면 API 없이 흐름만 시험)
#   있는 산출물은 건너뛴다(이어 돌리기). 보정 실패면 멈춤(FORCE=1 이면 무시하고 진행).
import os, re, sys, json, subprocess, time, random
from concurrent.futures import ThreadPoolExecutor
SP = 'docs/experiments/set-pattern-2026-11-18'; OUT = f'{SP}/jt23'; IN = f'{SP}/jt21'; PR = 'docs/handoffs/strategy/twin-gen/jt23/prompts'
MOCK = bool(os.environ.get('MOCK')); CI = '①②③④⑤'
if MOCK: OUT = f'{OUT}/mock'
os.makedirs(OUT, exist_ok=True)
ARMS = {'ds': dict(crit='deepseek', rev='deepseek', N=6, cap=2.6, ec=0.06, er=0.12),
        'cs': dict(crit='sonnet', rev='sol', N=3, cap=2.2, ec=0.15, er=0.35)}
CAPS = {'calib': 0.6, 'score': 0.9}; EJ = 0.12
rd = lambda f: open(f, encoding='utf8').read()
def wr(f, t):
    os.makedirs(os.path.dirname(f), exist_ok=True); open(f, 'w', encoding='utf8').write(t)
def log(pan, *a):
    s = f'{time.strftime("%H:%M:%S")} [{pan}] ' + ' '.join(str(x) for x in a); print(s, flush=True)
    open(f'{OUT}/run.log', 'a', encoding='utf8').write(s + '\n')
class Halt(Exception): pass

# ── 자료 ──
T0 = rd(f'{IN}/S12-v1/in0.md'); ORIGF = rd(f'{IN}/S12/orig-sheet.md'); H = rd(f'{IN}/S12-v1/BPH.txt').strip()
Q = {k: rd(f'{PR}/{k}.md').strip() for k in ('CRIT', 'CRIT-BASE', 'REV', 'JUDGE', 'SCORE')}
def board(t):
    m = re.search(r'(?m)^## 지문\s*$', t); assert m, '## 지문 없음'; return t[m.start():].strip() + '\n'
def sheet(t):  # 학생이 받는 시험지: 지문 + 문항 (정답 아래는 뺌, 문단 번호 뺌)
    s = board(t); m = re.search(r'(?m)^## 정답', s); s = s[:m.start()] if m else s
    return re.sub(r'(?m)^\[\d+문단\]\s*', '', s).strip() + '\n'
def answer_no(t):
    m = re.search(r'(?m)^## 정답\s*$', t); s = t[m.end():] if m else ''
    d = re.search(r'[①②③④⑤]', s); return CI.index(d.group(0)) + 1 if d else None
def upto_answer(t):  # 점수용: 지문·문항·정답·경쟁 선지까지(분해표·용어표 뺌)
    s = board(t); m = re.search(r'(?m)^## (분해표|용어표)', s); return (s[:m.start()] if m else s).strip() + '\n'
ORIG = ORIGF.strip(); ORIG_SHEET = sheet(ORIGF); KEY = answer_no(T0); OKEY = answer_no(ORIGF)
assert KEY == 4 and OKEY == 4 and '## 문항' in T0, '입력 확인 실패'
def validate(new, old):
    for h in ('## 지문', '## 문항', '## 정답'):
        if not re.search(r'(?m)^' + h + r'\s*$', new): return h + ' 없음'
    q = re.search(r'(?ms)^## 문항\s*$(.*?)^## 정답', new)
    if not q or any(c not in q.group(1) for c in CI): return '선지 다섯 개가 다 있지 않음'
    if answer_no(new) != answer_no(old): return f'정답 번호가 바뀜 {answer_no(old)} → {answer_no(new)}'
    n0, n1 = len(re.sub(r'\s', '', sheet(old))), len(re.sub(r'\s', '', sheet(new)))
    if n1 < 0.6 * n0: return f'시험지가 너무 짧아짐({n0}자 → {n1}자)'
    return ''

# ── 호출 ──
def api(who, pan, d, name, prompt, est):
    out = f'{d}/{name}.md'
    if os.path.exists(out): return rd(out)
    wr(f'{d}/{name}-prompt.md', prompt)
    cap = ARMS[pan]['cap'] if pan in ARMS else CAPS[pan]
    r = subprocess.run(['node', f'{SP}/jt23/call.mjs'], env=dict(os.environ, WHO=who, PAN=pan, NAME=name, EST=str(est), PANCAP=str(cap), PROMPT=f'{d}/{name}-prompt.md', OUTFILE=out), capture_output=True, text=True)
    log(pan, (r.stdout.strip().split('\n') or [''])[-1][:200])
    if r.returncode in (3, 5): raise Halt(('장부 멈춤선' if r.returncode == 3 else '갈래 상한') + ': ' + r.stdout.strip()[-150:])
    if r.returncode: raise Halt(f'{name} 호출 실패 rc={r.returncode} {r.stdout.strip()[-150:]} {r.stderr[-300:]}')
    return rd(out)

# ── 판단자 ──
def parse_judge(t):
    g = lambda pat: (re.search(pat, t) or [None, None])[1]
    v = g(r'판정\s*[:：]\s*\**\s*(OK|아님)'); s = g(r'점수\s*[:：]\s*\**\s*(\d)\s*/\s*5'); a = g(r'(?m)^\**답\s*[:：]\s*\**\s*([1-5①②③④⑤])')
    c = g(r'답 후보\s*[:：]\s*([^\n]+)')
    m = re.search(r'(?ms)이유\s*[:：]\s*\n?(.*)', t); why = m.group(1).strip() if m else ''
    a = (CI.index(a) + 1 if a in CI else int(a)) if a else None
    single = c is None or len(re.findall(r'[1-5①②③④⑤]', c)) <= 1
    return {'v': v, 'score': int(s) if s else None, 'ans': a, 'single': single, 'why': why[:1500]}
def judge2(pan, d, tag, text):
    pr = Q['JUDGE'] + '\n\n[시험지]\n' + text
    outs = list(ThreadPoolExecutor(2).map(lambda x: api('gemini', pan, d, f'{tag}-judge-{x}', pr, EJ), 'ab'))
    js = []
    for x, o in zip('ab', outs):
        j = parse_judge(o)
        if j['v'] is None:  # 형식 어긋남 → 한 번 더
            o = api('gemini', pan, d, f'{tag}-judge-{x}-retry', pr + '\n\n(출력 형식의 "판정: OK | 아님" 줄을 꼭 적는다.)', EJ); j = parse_judge(o)
        js.append(j)
    return js
def jline(js): return ' / '.join(f"{j['v']} {j['score']}/5 답{j['ans']}{'' if j['single'] else '(후보 여럿)'}" for j in js)

# ── 1) 판단자 보정 ──
def calib():
    d = f'{OUT}/calib'
    jo = judge2('calib', d, 'orig', ORIG_SHEET); jt = judge2('calib', d, 't0', sheet(T0))
    ok_o = sum(j['v'] == 'OK' for j in jo); ok_t = sum(j['v'] == 'OK' for j in jt)
    passed = ok_o >= 1 and ok_t == 0
    res = {'orig': jo, 't0': jt, 'passed': passed}
    wr(f'{d}/calib.json', json.dumps(res, ensure_ascii=False, indent=1))
    log('calib', f'원본: {jline(jo)} | 1차 판: {jline(jt)} → ' + ('통과' if passed else '실패'))
    if not passed:
        wr(f'{OUT}/CALIB-FAIL.md', f'# 판단자 보정 실패\n\n원본 OK {ok_o}/2(1 이상이어야 함), 1차 판 OK {ok_t}/2(0이어야 함).\n원본: {jline(jo)}\n1차 판: {jline(jt)}\n\n판단자 지시(JUDGE.md)를 고친 뒤 calib/ 를 지우고 다시 돌린다. 무시하고 진행하려면 FORCE=1.\n')
        if not os.environ.get('FORCE'): raise Halt('판단자 보정 실패 → CALIB-FAIL.md')
    return jt

# ── 2) 갈래 사이클 ──
def reasons(js):
    rs = [f"(독자 {x}, {j['v']}, {j['score']}/5) " + j['why'] for x, j in zip('AB', js) if j['v'] != 'OK' and j['why']]
    return '\n\n'.join(rs) if rs else '없음'
def run_arm(arm, j0):
    A = ARMS[arm]; d = f'{OUT}/{arm}'; os.makedirs(d, exist_ok=True)
    path = lambda line: (open(f'{d}/path.txt', 'a', encoding='utf8').write(line + '\n'), log(arm, line))
    base = api(A['crit'], arm, d, 'base', Q['CRIT-BASE'] + '\n\n[시험지]\n' + ORIG_SHEET, A['ec'] * 0.7)
    nb = re.findall(r'기준선 개수\s*[:：]\s*(\d+)', base)
    path(f'원본 기준선: {nb[-1] if nb else "?"}곳')
    cur = board(T0); js = j0; rounds = []; extra = ''
    for r in range(1, A['N'] + 1):
        cp = (Q['CRIT'] + '\n\n[원본 시험지]\n' + ORIG + '\n\n[쌍둥이 시험지]\n' + sheet(cur) + '\n[원본 기준선]\n' + base.strip()
              + '\n\n[독자 지적]\n' + reasons(js) + extra + '\n')
        crit = api(A['crit'], arm, d, f'r{r}-crit', cp, A['ec'])
        m = re.findall(r'핵심 개수\s*[:：]\s*\**\s*(\d+)', crit); nk = int(m[-1]) if m else len(re.findall(r'심각도\s*[:：]\s*\**\s*핵심', crit))
        nall = len(re.findall(r'(?m)^#{2,4}\s*C\d+', crit))
        row = {'r': r, 'crit_core': nk, 'crit_all': nall}
        if nk == 0 and nall == 0:
            path(f'{r}바퀴: 비판자가 걸린 곳 0 → 끝'); rounds.append(row | {'end': '비판 0'}); break
        rp = Q['REV'] + '\n\n[비판]\n' + crit + '\n\n[쌍둥이 판]\n' + cur + '\n[원본 시험지]\n' + ORIG + '\n\n[설계 H절]\n' + H + '\n'
        new = None; why = ''
        for t in range(2):
            out = api(A['rev'], arm, d, f'r{r}-rev' if t == 0 else f'r{r}-rev-retry', rp if t == 0 else rp + f'\n\n[이전 시도 실패 까닭]\n{why}\n', A['er'])
            mm = re.search(r'(?m)^##\s*고친 판\s*$', out); cand = re.split(r'(?m)^##\s*바뀐 곳\s*$', out[mm.end():] if mm else '')[0]
            why = validate(board(cand), cur) if re.search(r'(?m)^## 지문\s*$', cand) else '## 고친 판 아래 ## 지문 없음'
            if not why: new = board(cand); break
            log(arm, f'{r}바퀴 고친 판 검사 실패({t + 1}): {why}')
        acc = len(re.findall(r'(?m)^-\s*C\d+\s*[:：]\s*받아들임', out)); rej = len(re.findall(r'(?m)^-\s*C\d+\s*[:：]\s*반박', out))
        row |= {'accept': acc, 'reject': rej}
        if new is None:
            path(f'{r}바퀴: 고친 판이 형식 검사를 두 번 통과 못 함 → 그 전 판 유지, 끝'); rounds.append(row | {'end': '수정 실패'}); break
        js_new = judge2(arm, d, f'r{r}', sheet(new)); row['judge'] = js_new
        wrong = [j for j in js_new if j['ans'] != KEY or not j['single']]
        if len(wrong) == 2:
            path(f'{r}바퀴: 비판 핵심 {nk}/전체 {nall}, 받아들임 {acc}·반박 {rej} → 판단 {jline(js_new)} → 두 독자 모두 정답 흔들림, 이 바퀴 되돌림')
            wr(f'{d}/board{r}-reverted.md', new); rounds.append(row | {'end': '되돌림'})
            extra = f'\n\n[지난 바퀴 메모]\n지난 바퀴에 고친 판은 두 독자 모두 정답({KEY}번)을 고르지 못해 되돌렸다. 정답·경쟁 선지 판단을 흐리지 않는 쪽으로만 고칠 방향을 적는다.'
            continue
        extra = ''; cur = new; js = js_new; wr(f'{d}/board{r}.md', cur)
        path(f'{r}바퀴: 비판 핵심 {nk}/전체 {nall}, 받아들임 {acc}·반박 {rej} → 판단 {jline(js_new)}')
        if all(j['v'] == 'OK' and j['ans'] == KEY and j['single'] for j in js_new):
            path(f'{r}바퀴: 두 독자 모두 OK·정답 → 멈춤'); rounds.append(row | {'end': '독자 OK'}); break
        rounds.append(row)
    else:
        path(f'{A["N"]}바퀴를 다 씀 → 끝')
    wr(f'{d}/final.md', cur); wr(f'{d}/rounds.json', json.dumps(rounds, ensure_ascii=False, indent=1))
    return rounds

# ── 3) 블라인드 점수 ──
def versions():
    vs = [('t0', board(T0))]
    for arm in ARMS:
        for r in range(1, ARMS[arm]['N'] + 1):
            f = f'{OUT}/{arm}/board{r}.md'
            if os.path.exists(f): vs.append((f'{arm}-r{r}', rd(f)))
    return vs
def score():
    d = f'{OUT}/score'; vs = versions(); res = {}
    def one(x, seed):
        order = vs[:]; random.Random(seed).shuffle(order); keymap = {f'V{i + 1}': name for i, (name, _) in enumerate(order)}
        wr(f'{d}/key-{x}.json', json.dumps(keymap, ensure_ascii=False))
        pr = Q['SCORE'] + '\n\n[원본 시험지]\n' + ORIG + '\n\n' + '\n\n'.join(f'[판 V{i + 1}]\n' + upto_answer(t) for i, (_, t) in enumerate(order))
        o = api('gemini', 'score', d, f'score-{x}', pr, 0.4)
        for b in re.split(r'(?m)^##\s*(?=V\d+)', o)[1:]:
            v = re.match(r'V(\d+)', b); p = re.search(r'지문\s*[:：]\s*\**\s*(\d+)', b); q = re.search(r'문항\s*[:：]\s*\**\s*(\d+)', b); f = re.search(r'흠\s*[:：]\s*([^\n]+)', b)
            if v and f'V{v.group(1)}' in keymap: res.setdefault(keymap[f'V{v.group(1)}'], []).append({'p': int(p.group(1)) if p else None, 'q': int(q.group(1)) if q else None, 'flaw': f.group(1).strip()[:200] if f else ''})
    list(ThreadPoolExecutor(2).map(lambda a: one(*a), [('a', 23), ('b', 2310)]))
    wr(f'{d}/scores.json', json.dumps(res, ensure_ascii=False, indent=1)); return res

# ── 4) 보고서 ──
def report(cal, arms, sc, err):
    L = ['# REPORT-jt23 — 비판 → 수정 → 일반 독자 판단 사이클, 두 갈래 맞붙이기', '',
         f'대상: jt21 과학 S12-v1(비누화) 1차 판, 원본 2026학년도 6월 평가원 12번(수소 저장). 정답 {KEY}번.', '']
    if err: L += [f'**멈춤:** {err}', '']
    if cal:
        L += ['## 1. 판단자 보정 (원본은 OK, 1차 판은 아님이어야 함)', f"- 원본: {jline(cal['orig'])}", f"- 1차 판: {jline(cal['t0'])}", f"- 결과: {'통과' if cal['passed'] else '실패'}", '']
    names = {'ds': '갈래 ds (비판·수정 딥시크, 최대 6바퀴)', 'cs': '갈래 cs (비판 소넷 + 수정 솔, 최대 3바퀴)'}
    L += ['## 2. 바퀴별 흐름']
    for arm in ARMS:
        p = f'{OUT}/{arm}/path.txt'
        L += ['', f'### {names[arm]}', '```', rd(p).strip() if os.path.exists(p) else '(없음)', '```']
    if sc:
        L += ['', '## 3. 블라인드 점수 (제미나이, 순서 섞어 두 번, 원본 기준 10점)', '', '| 판 | 지문 | 문항 | 가장 큰 흠(첫 번째 읽기) |', '|---|---|---|---|']
        for name, _ in versions():
            a = sc.get(name, []); mp = [x['p'] for x in a if x['p']]; mq = [x['q'] for x in a if x['q']]
            avg = lambda v: f'{sum(v) / len(v):.1f}' if v else '?'
            L.append(f"| {name} | {avg(mp)} | {avg(mq)} | {(a[0]['flaw'] if a else '').replace('|', '/')} |")
    L += ['', '## 4. 비용', '']
    lf = f'{SP}/jt23/cost-ledger.jsonl'
    if os.path.exists(lf) and not MOCK:
        rows = [json.loads(l) for l in open(lf, encoding='utf8') if l.strip()]; by = {}
        for x in rows: by[(x['pan'], x['who'])] = by.get((x['pan'], x['who']), 0) + x['costUSD']
        L += [f'- {p} / {w}: ${c:.3f}' for (p, w), c in sorted(by.items())] + [f"- 합계: ${sum(x['costUSD'] for x in rows):.3f} (딥시크는 붐비는 시간 값으로 셈, 실제는 더 쌀 수 있음)"]
    L += ['', '## 5. 판 원문 (원본 → 1차 판 → 갈래별 마지막 판, 각 문항 밑에 정답·경쟁 선지·풀이)', '', '### 원본', '', ORIG, '', '### 1차 판 (jt21 S12-v1)', '', upto_answer(T0)]
    for arm in ARMS:
        f = f'{OUT}/{arm}/final.md'
        if os.path.exists(f): L += ['', f'### {names[arm]} 마지막 판', '', upto_answer(rd(f))]
    L += ['', '## 6. 1바퀴 비판(무엇을 잡았나)']
    for arm in ARMS:
        f = f'{OUT}/{arm}/r1-crit.md'
        if os.path.exists(f):
            m = re.search(r'(?ms)^## 걸린 곳\s*$(.*?)(^## 독자 지적 처리|\Z)', rd(f))
            L += ['', f'### {arm}', (m.group(1).strip() if m else rd(f)[-3000:])]
    wr(f'{OUT}/REPORT-jt23.md', '\n'.join(L) + '\n')

cal = arms = sc = None; err = ''
try:
    if os.path.exists(f'{OUT}/calib/calib.json') and json.load(open(f'{OUT}/calib/calib.json'))['passed']: cal = json.load(open(f'{OUT}/calib/calib.json')); j0 = cal['t0']
    else: j0 = calib(); cal = json.load(open(f'{OUT}/calib/calib.json'))
    with ThreadPoolExecutor(2) as ex:
        fut = {arm: ex.submit(run_arm, arm, j0) for arm in ARMS}
        arms = {}
        for arm, f in fut.items():
            try: arms[arm] = f.result()
            except Halt as e: err += f'[{arm}] {e} '; log(arm, '멈춤:', e)
    sc = score()
except Halt as e:
    err += str(e); log('main', '멈춤:', e)
report(cal, arms, sc, err.strip()); log('main', '끝 → ' + f'{OUT}/REPORT-jt23.md')
