# jt23c (2026-12-10, 웹 작성): jt23b와 같되 멈춤 기준에 블라인드 점수를 더하고, 비판자에 선지 짜임 대조를 더한다(Ghootae 12-10 16:24 동의).
#   멈춤 = 엄한 판단자 OK 2/2·정답 + 그 바퀴 판의 블라인드 점수(제미나이 4번, 1차 판과 함께 섞어 매김) 지문·문항 평균 모두 THR(7.5) 이상.
#   판단자 OK인데 점수가 모자라면 점수 읽기의 '가장 큰 흠'을 다음 바퀴 비판자에게 독자 지적으로 넘긴다. 바퀴마다 점수를 남겨 바퀴 효과를 본다.
#   비판자 = jt23 CRIT + jt23c/prompts/CRIT-ADD.md(작업 1-2 선지 짜임 대조). 판단자·예시는 jt23b 그대로 → 보정은 jt23b calib.json을 가져다 씀(다시 안 돌림).
#   끝 블라인드 점수 = 1차 판 + jt23b 두 마지막 판 + jt23c 바퀴별 판, 순서 섞어 4번.
# jt23b (2026-12-10, 웹 작성): jt23과 같되 판단자를 엄하게 — 원본과 나란히 보고 '원본보다 못한 곳(큼)' 0개일 때만 OK.
#   jt23에선 일반 독자 판단자가 원본엔 OK 1/2, 고친 판엔 2/2를 줘 1바퀴에 멈췄다(VERDICT-jt23.md).
#   판단 예시(Ghootae 12-10 15:30: 판단 준거를 맥락으로 넣음, 원본 = 모범 답안): 판단자 호출마다 [판단 예시] 셋을 앞에 붙인다 —
#     인문 H16(b판)·사회 L12 = Claude jt21 판정 '아님', 과학 AU17-v1b = Ghootae 12-07 '원본 근접 → OK'. 판단문 = EXAMPLES-verdicts.md.
#   보정 = 예시에 없는 과학 S12(jt23 시작 판): 원본을 쌍둥이 자리에 넣어 OK 1/2 이상, 1차 판 아님 2/2(정답 맞힘),
#     Claude가 적은 S12 핵심 흠 셋(KEYFLAWS-jt21.md)을 잡은 비율 평균 0.5 이상(대조는 솔). jt23 두 마지막 판은 참고(멈춤 조건 아님).
#   끝 블라인드 점수는 네 번 읽어 평균(jt23은 두 번, 흔들림 큼). jt23 두 마지막 판도 점수에 넣어 견준다.
# (아래는 jt23 원래 설명)
# jt23 (2026-12-10, 웹 작성): 비판 → 수정 → 일반 독자 판단 사이클, 두 갈래 맞붙이기.
#   갈래 ds = 비판·수정 모두 딥시크 V4-Pro, 최대 6바퀴 / 갈래 cs = 비판 Claude 소넷 5.5 + 수정 솔, 최대 3바퀴.
#   판단자 = 제미나이 3.1 Pro, 바퀴마다 새로 두 번. 둘 다 OK + 둘 다 정답 → 멈춤. (jt23b: 엄한 판단자)
#   시작 전 판단자 보정(원본 OK, 1차 판 아님이어야 함), 끝에 블라인드 점수(제미나이, 순서 섞어 두 번).
# 설계: docs/handoffs/strategy/twin-gen/adversarial/DESIGN-critic-reviser-v0.md (v0 + v1)
# 사용(저장소 루트): python3 -u docs/experiments/set-pattern-2026-11-18/jt23c/adv.py   (MOCK=1 이면 API 없이 흐름만 시험)
#   있는 산출물은 건너뛴다(이어 돌리기). 보정 실패면 멈춤(FORCE=1 이면 무시하고 진행).
import os, re, sys, json, subprocess, time, random
from concurrent.futures import ThreadPoolExecutor
SP = 'docs/experiments/set-pattern-2026-11-18'; OUT = f'{SP}/jt23c'; IN = f'{SP}/jt21'; PR = 'docs/handoffs/strategy/twin-gen/jt23/prompts'; PR2 = 'docs/handoffs/strategy/twin-gen/jt23b/prompts'; REF = f'{SP}/jt23b'; PR3 = 'docs/handoffs/strategy/twin-gen/jt23c/prompts'
MOCK = bool(os.environ.get('MOCK')); CI = '①②③④⑤'
if MOCK: OUT = f'{OUT}/mock'
os.makedirs(OUT, exist_ok=True)
ARMS = {'ds': dict(crit='deepseek', rev='deepseek', N=6, cap=2.6, ec=0.06, er=0.12),
        'cs': dict(crit='sonnet', rev='sol', N=3, cap=2.4, ec=0.15, er=0.35)}
ARMS['ds']['cap'] = 4.0; ARMS['cs']['cap'] = 2.6
CAPS = {'calib': 0.01, 'score': 0.8}; EJ = 0.15; NSCORE = 4; THR = float(os.environ.get('THR', 7.5)); ES = 0.04
rd = lambda f: open(f, encoding='utf8').read()
def wr(f, t):
    os.makedirs(os.path.dirname(f), exist_ok=True); open(f, 'w', encoding='utf8').write(t)
def log(pan, *a):
    s = f'{time.strftime("%H:%M:%S")} [{pan}] ' + ' '.join(str(x) for x in a); print(s, flush=True)
    open(f'{OUT}/run.log', 'a', encoding='utf8').write(s + '\n')
class Halt(Exception): pass

# ── 자료 ──
T0 = rd(f'{IN}/S12-v1/in0.md'); ORIGF = rd(f'{IN}/S12/orig-sheet.md'); H = rd(f'{IN}/S12-v1/BPH.txt').strip()
Q = {k: rd(f'{PR}/{k}.md').strip() for k in ('CRIT', 'CRIT-BASE', 'REV', 'SCORE')}
Q['CRIT'] += '\n\n' + rd(f'{PR3}/CRIT-ADD.md').strip()
Q['JUDGE'] = rd(f'{PR2}/JUDGE-STRICT.md').strip(); Q['MATCH'] = rd(f'{PR2}/MATCH.md').strip(); KF = rd(f'{PR2}/KEYFLAWS-jt21.md')
EXV = {m.group(1): m.group(2).strip() for m in re.finditer(r'(?ms)^=== (\w+) ===\s*$(.*?)(?=^=== |\Z)', rd(f'{PR2}/EXAMPLES-verdicts.md'))}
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

# ── 판단 예시 묶음 ──
EXS = [('H16', f'{IN}/H16/orig-sheet.md', f'{IN}/end-b/H16-v1/final.md', '인문, 사람 판단 = 아님'),
       ('L12', f'{IN}/L12/orig-sheet.md', f'{IN}/end-a/L12-v1/final.md', '사회, 사람 판단 = 아님'),
       ('AU17', f'{SP}/jt14/AU17/orig-sheet.md', f'{SP}/jt14/AU17-v1b/chosen.md', '과학, 사람 판단 = OK(원본 근접)')]
assert set(EXV) == {'H16', 'L12', 'AU17'}, f'판단문 묶음 확인 실패 {list(EXV)}'
EXBLOCK = '[판단 예시]\n' + '\n\n'.join(f'### 예시 {i + 1} ({note})\n\n[예시 {i + 1} 원본 시험지]\n' + sheet(rd(o)) + f'\n[예시 {i + 1} 쌍둥이 시험지]\n' + sheet(rd(w)) + f'\n[예시 {i + 1} 사람 판단]\n' + EXV[k] for i, (k, o, w, note) in enumerate(EXS)) + '\n[판단 예시 끝]'

# ── 호출 ──
def api(who, pan, d, name, prompt, est):
    out = f'{d}/{name}.md'
    if os.path.exists(out): return rd(out)
    wr(f'{d}/{name}-prompt.md', prompt)
    cap = ARMS[pan]['cap'] if pan in ARMS else CAPS[pan]
    r = subprocess.run(['node', f'{SP}/jt23c/call.mjs'], env=dict(os.environ, WHO=who, PAN=pan, NAME=name, EST=str(est), PANCAP=str(cap), PROMPT=f'{d}/{name}-prompt.md', OUTFILE=out), capture_output=True, text=True)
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
    nb = g(r'큰 곳 개수\s*[:：]\s*\**\s*(\d+)')
    return {'v': v, 'score': int(s) if s else None, 'ans': a, 'single': single, 'big': int(nb) if nb else None, 'why': why[:1500]}
def judge2(pan, d, tag, text, orig=None):
    pr = Q['JUDGE'] + '\n\n' + EXBLOCK + '\n\n[쌍둥이 시험지]\n' + text + '\n\n[원본 시험지]\n' + (orig or ORIG_SHEET)
    outs = list(ThreadPoolExecutor(2).map(lambda x: api('gemini', pan, d, f'{tag}-judge-{x}', pr, EJ), 'ab'))
    js = []
    for x, o in zip('ab', outs):
        j = parse_judge(o)
        if j['v'] is None:  # 형식 어긋남 → 한 번 더
            o = api('gemini', pan, d, f'{tag}-judge-{x}-retry', pr + '\n\n(출력 형식의 "판정: OK | 아님" 줄을 꼭 적는다.)', EJ); j = parse_judge(o)
        j['raw'] = o; js.append(j)
    return js
def jline(js): return ' / '.join(f"{j['v']} {j['score']}/5 큰곳{j.get('big')} 답{j['ans']}{'' if j['single'] else '(후보 여럿)'}" for j in js)

# ── 1) 판단자 보정: 예시에 없는 과학 S12(원본 = 모범 답안, 1차 판 = Claude 판정 '안 됨') ──
CAL = {'S12': dict(orig=f'{IN}/S12/orig-sheet.md', twin=f'{IN}/S12-v1/in0.md', key=4, name='과학 S12 (jt23의 1차 판)')}
def keyflaws(k):
    m = re.search(r'(?ms)^## ' + k + r'\s*$(.*?)(?=^## |\Z)', KF); return [l.strip() for l in m.group(1).strip().split('\n') if l.strip().startswith('- K')]
def match(d, tag, k, raw):
    kf = keyflaws(k)
    o = api('sol', 'calib', d, f'{tag}-match', Q['MATCH'] + '\n\n[기준 흠]\n' + '\n'.join(kf) + '\n\n[판단자 출력]\n' + raw, 0.04)
    core = [re.match(r'- (K\d+) \[핵심\]', l).group(1) for l in kf if '[핵심]' in l]
    hit = {mm.group(1): mm.group(2) for mm in re.finditer(r'(?m)^-\s*(K\d+)\s*[:：]\s*(잡음 큼|잡음 작음|잡음 모름|잡음|못 잡음)', o)}
    ch = [c for c in core if hit.get(c, '').startswith('잡음')]; cb = [c for c in core if hit.get(c) == '잡음 큼']
    allk = [re.match(r'- (K\d+)', l).group(1) for l in kf]; ah = [c for c in allk if hit.get(c, '').startswith('잡음')]
    return {'core': len(core), 'core_hit': len(ch), 'core_big': len(cb), 'all': len(allk), 'all_hit': len(ah), 'detail': hit}
def calib():
    d = f'{OUT}/calib'; res = {'sets': {}}; ok = True; rates = []
    def one(k):
        c = CAL[k]; o = sheet(rd(c['orig'])); tw = sheet(rd(c['twin']))
        assert answer_no(rd(c['orig'])) == c['key'] and answer_no(rd(c['twin'])) == c['key'], f'{k} 정답 확인 실패'
        jo = judge2('calib', d, f'{k}-orig', o, orig=o); jt = judge2('calib', d, f'{k}-twin', tw, orig=o)
        ms = [match(d, f'{k}-twin-{x}', k, j['raw']) for x, j in zip('ab', jt)]
        return k, jo, jt, ms
    for k, jo, jt, ms in ThreadPoolExecutor(1).map(one, CAL):
        okc = CAL[k]['key']
        o_ok = sum(j['v'] == 'OK' for j in jo) >= 1; t_no = all(j['v'] == '아님' and j['ans'] == okc for j in jt)
        rates += [m['core_hit'] / m['core'] for m in ms if m['core']]
        res['sets'][k] = {'orig': [{x: j[x] for x in j if x != 'raw'} for j in jo], 'twin': [{x: j[x] for x in j if x != 'raw'} for j in jt], 'match': ms, 'orig_ok': o_ok, 'twin_no': t_no}
        ok = ok and o_ok and t_no
        log('calib', f"{CAL[k]['name']}: 원본 {jline(jo)} | 쌍둥이 {jline(jt)} | 핵심 흠 잡음 " + ', '.join(f"{m['core_hit']}/{m['core']}(큼 {m['core_big']})" for m in ms))
    rate = sum(rates) / len(rates) if rates else 0; passed = ok and rate >= 0.5
    res |= {'core_rate': rate, 'passed': passed, 't0': res['sets']['S12']['twin']}
    for arm in ('ds', 'cs'):  # 참고: jt23 마지막 판을 엄한 판단자가 보면? (멈춤 조건 아님)
        f = f'{REF}/{arm}/final.md'
        if os.path.exists(f) and passed: res[f'jt23-{arm}'] = [{x: j[x] for x in j if x != 'raw'} for j in judge2('calib', d, f'jt23-{arm}', sheet(rd(f)))]
    wr(f'{d}/calib.json', json.dumps(res, ensure_ascii=False, indent=1))
    log('calib', f'핵심 흠 잡은 비율 평균 {rate:.2f} (0.5 이상이어야 함) → ' + ('통과' if passed else '실패'))
    for k in ('jt23-ds', 'jt23-cs'):
        if k in res: log('calib', f'참고 {k} 마지막 판: {jline(res[k])}')
    if not passed:
        L = ['# 판단자 보정 실패', '', '기준(과학 S12, 판단 예시에 없는 판): 원본 OK 1/2 이상, 1차 판 아님 2/2(정답 맞힘), 핵심 흠 셋 잡은 비율 평균 0.5 이상.', f'핵심 흠 잡은 비율 평균: {rate:.2f}', '']
        for k, s in res['sets'].items():
            L += [f"## {CAL[k]['name']}", f"- 원본: {jline(s['orig'])} → {'통과' if s['orig_ok'] else '실패'}", f"- 쌍둥이: {jline(s['twin'])} → {'통과' if s['twin_no'] else '실패'}"]
            L += [f"- 기준 흠 대조({x}): {m['detail']}" for x, m in zip('ab', s['match'])] + ['']
        L += ['판단자 지시(jt23b/prompts/JUDGE-STRICT.md)를 고친 뒤 calib/ 를 지우고 다시 돌린다. 무시하고 진행하려면 FORCE=1.']
        wr(f'{OUT}/CALIB-FAIL.md', '\n'.join(L) + '\n')
        if not os.environ.get('FORCE'): raise Halt('판단자 보정 실패 → CALIB-FAIL.md')
    return res['t0']

# ── 2) 갈래 사이클 ──
def reasons(js, sc=None):
    rs = [f"(독자 {x}, {j['v']}, {j['score']}/5) " + j['why'] for x, j in zip('AB', js) if j['v'] != 'OK' and j['why']]
    if sc and not sc['pass']: rs += [f"(점수 읽기 {i + 1}, 지문 {a['p']}/10 문항 {a['q']}/10) 가장 큰 흠: " + a['flaw'] for i, a in enumerate(sc['reads']) if a['flaw']]
    return '\n\n'.join(rs) if rs else '없음'
# ── 바퀴 점수: 이 바퀴 판을 1차 판과 섞어 4번 매김(원본 = 10점 기준) ──
def parse_scores(o, keymap):
    res = {}
    for b in re.split(r'(?m)^##\s*(?=V\d+)', o)[1:]:
        v = re.match(r'V(\d+)', b); p = re.search(r'지문\s*[:：]\s*\**\s*(\d+)', b); q = re.search(r'문항\s*[:：]\s*\**\s*(\d+)', b); f = re.search(r'흠\s*[:：]\s*([^\n]+)', b)
        if v and f'V{v.group(1)}' in keymap: res[keymap[f'V{v.group(1)}']] = {'p': int(p.group(1)) if p else None, 'q': int(q.group(1)) if q else None, 'flaw': f.group(1).strip()[:300] if f else ''}
    return res
def round_score(arm, d, r, text):
    vs = [('t0', board(T0)), ('cur', text)]
    def one(x, seed):
        order = vs[:]; random.Random(seed).shuffle(order); keymap = {f'V{i + 1}': n for i, (n, _) in enumerate(order)}
        pr = Q['SCORE'] + '\n\n[원본 시험지]\n' + ORIG + '\n\n' + '\n\n'.join(f'[판 V{i + 1}]\n' + upto_answer(t) for i, (_, t) in enumerate(order))
        return parse_scores(api('gemini', arm, d, f'r{r}-score-{x}', pr, ES), keymap).get('cur')
    reads = [a for a in ThreadPoolExecutor(4).map(lambda a: one(*a), [(x, 7 + 100 * r + 1000 * i) for i, x in enumerate('abcd'[:NSCORE])]) if a]
    mp = [a['p'] for a in reads if a['p']]; mq = [a['q'] for a in reads if a['q']]
    p = sum(mp) / len(mp) if mp else 0; q = sum(mq) / len(mq) if mq else 0
    return {'p': round(p, 2), 'q': round(q, 2), 'pass': len(reads) >= 3 and p >= THR and q >= THR, 'reads': reads}
def run_arm(arm, j0):
    A = ARMS[arm]; d = f'{OUT}/{arm}'; os.makedirs(d, exist_ok=True)
    path = lambda line: (open(f'{d}/path.txt', 'a', encoding='utf8').write(line + '\n'), log(arm, line))
    base = api(A['crit'], arm, d, 'base', Q['CRIT-BASE'] + '\n\n[시험지]\n' + ORIG_SHEET, A['ec'] * 0.7)
    nb = re.findall(r'기준선 개수\s*[:：]\s*(\d+)', base)
    path(f'원본 기준선: {nb[-1] if nb else "?"}곳')
    cur = board(T0); js = j0; sc = None; rounds = []; extra = ''
    for r in range(1, A['N'] + 1):
        cp = (Q['CRIT'] + '\n\n[원본 시험지]\n' + ORIG + '\n\n[쌍둥이 시험지]\n' + sheet(cur) + '\n[원본 기준선]\n' + base.strip()
              + '\n\n[독자 지적]\n' + reasons(js, sc) + extra + '\n')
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
        js_new = judge2(arm, d, f'r{r}', sheet(new)); row['judge'] = [{k: v for k, v in j.items() if k != 'raw'} for j in js_new]
        wrong = [j for j in js_new if j['ans'] != KEY or not j['single']]
        if len(wrong) == 2:
            path(f'{r}바퀴: 비판 핵심 {nk}/전체 {nall}, 받아들임 {acc}·반박 {rej} → 판단 {jline(js_new)} → 두 독자 모두 정답 흔들림, 이 바퀴 되돌림')
            wr(f'{d}/board{r}-reverted.md', new); rounds.append(row | {'end': '되돌림'})
            extra = f'\n\n[지난 바퀴 메모]\n지난 바퀴에 고친 판은 두 독자 모두 정답({KEY}번)을 고르지 못해 되돌렸다. 정답·경쟁 선지 판단을 흐리지 않는 쪽으로만 고칠 방향을 적는다.'
            continue
        extra = ''; cur = new; js = js_new; wr(f'{d}/board{r}.md', cur)
        sc = round_score(arm, d, r, cur); row['score'] = {k: sc[k] for k in ('p', 'q', 'pass')}
        jok = all(j['v'] == 'OK' and j['ans'] == KEY and j['single'] for j in js_new)
        path(f'{r}바퀴: 비판 핵심 {nk}/전체 {nall}, 받아들임 {acc}·반박 {rej} → 판단 {jline(js_new)} → 점수 지문 {sc["p"]:.1f}·문항 {sc["q"]:.1f} (기준 {THR})')
        if jok and sc['pass']:
            path(f'{r}바퀴: 판단자 OK 2/2·정답 + 점수 기준 넘음 → 멈춤'); rounds.append(row | {'end': '판단 OK·점수 넘음'}); break
        if jok: path(f'{r}바퀴: 판단자는 OK지만 점수 모자람 → 점수 읽기의 흠을 다음 비판에 넘김')
        rounds.append(row)
    else:
        path(f'{A["N"]}바퀴를 다 씀 → 끝')
    wr(f'{d}/final.md', cur); wr(f'{d}/rounds.json', json.dumps(rounds, ensure_ascii=False, indent=1))
    return rounds

# ── 3) 블라인드 점수 ──
def versions():
    vs = [('t0', board(T0))]
    for arm in ('ds', 'cs'):
        f = f'{REF}/{arm}/final.md'
        if os.path.exists(f): vs.append((f'jt23b-{arm}', rd(f)))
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
        o = api('gemini', 'score', d, f'score-{x}', pr, 0.3)
        for b in re.split(r'(?m)^##\s*(?=V\d+)', o)[1:]:
            v = re.match(r'V(\d+)', b); p = re.search(r'지문\s*[:：]\s*\**\s*(\d+)', b); q = re.search(r'문항\s*[:：]\s*\**\s*(\d+)', b); f = re.search(r'흠\s*[:：]\s*([^\n]+)', b)
            if v and f'V{v.group(1)}' in keymap: res.setdefault(keymap[f'V{v.group(1)}'], []).append({'p': int(p.group(1)) if p else None, 'q': int(q.group(1)) if q else None, 'flaw': f.group(1).strip()[:200] if f else ''})
    list(ThreadPoolExecutor(4).map(lambda a: one(*a), [(x, 23 + 1000 * i) for i, x in enumerate('abcd'[:NSCORE])]))
    wr(f'{d}/scores.json', json.dumps(res, ensure_ascii=False, indent=1)); return res

# ── 4) 보고서 ──
def report(cal, arms, sc, err):
    L = ['# REPORT-jt23c — 비판(+선지 짜임 대조) → 수정 → 엄한 판단 + 바퀴 점수(둘 다 넘어야 멈춤), 두 갈래', '',
         f'대상: jt21 과학 S12-v1(비누화) 1차 판, 원본 2026학년도 6월 평가원 12번(수소 저장). 정답 {KEY}번.', '']
    if err: L += [f'**멈춤:** {err}', '']
    if cal:
        L += ['## 1. 판단자 보정 (jt23b 결과 그대로 씀; 판단 예시 = 인문 H16·사회 L12 아님, 과학 AU17 OK / 시험 = 예시에 없는 과학 S12: 원본은 OK, 1차 판은 아님 + Claude가 적은 핵심 흠을 잡나)', '', '| 쌍 | 원본(모범 답안) | 쌍둥이 | 핵심 흠 잡음(읽기 a / b, 괄호는 큼으로 매김) | 기준 흠 전체 잡음 |', '|---|---|---|---|---|']
        for k, s in cal.get('sets', {}).items():
            L.append(f"| {CAL[k]['name']} | {jline(s['orig'])} | {jline(s['twin'])} | " + ' / '.join(f"{m['core_hit']}/{m['core']}({m['core_big']})" for m in s['match']) + ' | ' + ' / '.join(f"{m['all_hit']}/{m['all']}" for m in s['match']) + ' |')
        L += ['', f"- 핵심 흠 잡은 비율 평균: {cal.get('core_rate', 0):.2f} (0.5 이상이어야 함)", f"- 결과: {'통과' if cal['passed'] else '실패'}"]
        L += [f"- 참고 {k} 마지막 판(jt23): {jline(cal[k])}" for k in ('jt23-ds', 'jt23-cs') if k in cal] + ['']
    names = {'ds': '갈래 ds (비판·수정 딥시크, 최대 6바퀴)', 'cs': '갈래 cs (비판 소넷 + 수정 솔, 최대 3바퀴)'}
    L += [f'## 2. 바퀴별 흐름 (멈춤 = 판단자 OK 2/2·정답 + 바퀴 점수 지문·문항 모두 {THR} 이상; 바퀴 점수는 1차 판과 섞어 4번 매긴 평균)']
    for arm in ARMS:
        p = f'{OUT}/{arm}/path.txt'
        L += ['', f'### {names[arm]}', '```', rd(p).strip() if os.path.exists(p) else '(없음)', '```']
    if sc:
        L += ['', f'## 3. 블라인드 점수 (제미나이, 순서 섞어 {NSCORE}번, 원본 기준 10점, 괄호는 가장 낮은~높은)', '', '| 판 | 지문 | 문항 | 가장 큰 흠(첫 번째 읽기) |', '|---|---|---|---|']
        for name, _ in versions():
            a = sc.get(name, []); mp = [x['p'] for x in a if x['p']]; mq = [x['q'] for x in a if x['q']]
            avg = lambda v: f'{sum(v) / len(v):.1f}' if v else '?'
            rg = lambda v: f' ({min(v)}~{max(v)})' if v else ''
            L.append(f"| {name} | {avg(mp)}{rg(mp)} | {avg(mq)}{rg(mq)} | {(a[0]['flaw'] if a else '').replace('|', '/')} |")
    L += ['', '## 4. 비용', '']
    lf = f'{OUT}/cost-ledger.jsonl'
    if os.path.exists(lf) and not MOCK:
        rows = [json.loads(l) for l in open(lf, encoding='utf8') if l.strip()]; by = {}
        for x in rows: by[(x['pan'], x['who'])] = by.get((x['pan'], x['who']), 0) + x['costUSD']
        L += [f'- {p} / {w}: ${c:.3f}' for (p, w), c in sorted(by.items())] + [f"- 합계: ${sum(x['costUSD'] for x in rows):.3f} (딥시크는 붐비는 시간 값으로 셈, 실제는 더 쌀 수 있음)"]
    L += ['', '## 5. 판 원문 (원본 → 1차 판 → 갈래별 마지막 판, 각 문항 밑에 정답·경쟁 선지·풀이)', '', '### 원본', '', ORIG, '', '### 1차 판 (jt21 S12-v1)', '', upto_answer(T0)]
    L += ['', '(jt23b 마지막 판 둘은 jt23b/REPORT-jt23b.md 5절)']
    for arm in ARMS:
        f = f'{OUT}/{arm}/final.md'
        if os.path.exists(f): L += ['', f'### {names[arm]} 마지막 판', '', upto_answer(rd(f))]
    L += ['', '## 6. 1바퀴 비판(무엇을 잡았나)']
    for arm in ARMS:
        f = f'{OUT}/{arm}/r1-crit.md'
        if os.path.exists(f):
            m = re.search(r'(?ms)^## 걸린 곳\s*$(.*?)(^## 독자 지적 처리|\Z)', rd(f))
            L += ['', f'### {arm}', (m.group(1).strip() if m else rd(f)[-3000:])]
    wr(f'{OUT}/REPORT-jt23c.md', '\n'.join(L) + '\n')

cal = arms = sc = None; err = ''
try:
    cf = f'{REF}/calib/calib.json'
    if not os.path.exists(cf) or not json.load(open(cf))['passed']: raise Halt(f'jt23b 보정 결과 {cf} 없음(또는 실패) → jt23b 먼저')
    cal = json.load(open(cf)); j0 = cal['t0']; log('main', 'jt23b 보정 결과를 가져다 씀(판단자·예시 같음)')
    if os.environ.get('CALIB_ONLY'): raise Halt('CALIB_ONLY=1 → 보정까지만 하고 멈춤(다음은 CALIB_ONLY 없이 다시 돌리면 보정은 건너뛰고 갈래부터)')
    with ThreadPoolExecutor(2) as ex:
        fut = {arm: ex.submit(run_arm, arm, j0) for arm in ARMS}
        arms = {}
        for arm, f in fut.items():
            try: arms[arm] = f.result()
            except Halt as e: err += f'[{arm}] {e} '; log(arm, '멈춤:', e)
    sc = score()
except Halt as e:
    err += str(e); log('main', '멈춤:', e)
    if cal is None and os.path.exists(f'{OUT}/calib/calib.json'): cal = json.load(open(f'{OUT}/calib/calib.json'))
report(cal, arms, sc, err.strip()); log('main', '끝 → ' + f'{OUT}/REPORT-jt23c.md')
