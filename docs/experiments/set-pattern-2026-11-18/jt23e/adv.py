# jt23e (2026-12-11 새벽, 웹 작성): jt23d 그대로(소넷 비판 + 솔 수정, 판단 순서대로, 전 바퀴 판과 점수 견주기, 최대 4바퀴)를 인문 H16((가)(나), 원본 = jt21/H16 에이어·행크스)에.
#   바꾼 것만: 대상 H16(1차 판 jt21 H16-v1 in0, 정답 ①·경쟁 ②), 판단 예시는 H16을 빼고 사회 L12(아님)를 다시 넣음 → L12 아님·S12 아님·AU17 OK(jt23e/prompts/EXAMPLES-verdicts.md),
#   고친 판이 (가)(나) 두 글 짜임을 지키는지 형식 검사에 더함, 수정자에 (가)(나) 유지 한 줄 덧붙임. 장부 = jt23e 폴더, 상한 $5.
# jt23d (2026-12-10 밤, 웹 작성): 싸이클 버전을 다른 유형(사회 L12, 공공 저널리즘 관점 〈보기〉)에 — 소넷 비판 + 솔 수정만, 최대 4바퀴.
#   Ghootae 12-10 21:45 확정 셋: (1) 판단 순서 부르기: 판단 a가 '아님'·오답이면 그 바퀴는 거기서 끝(b·점수 안 부름), a OK면 b, 둘 다 OK·정답이면 점수.
#     (2) 캐시: 판단 프롬프트 앞부분(지시문+판단 예시)은 고정, 쌍둥이·원본은 뒤. 장부에 캐시 토큰을 적어 실제로 깎이는지 확인.
#     (3) 바퀴 점수 = 전 바퀴 판(1바퀴는 1차 판)과 나란히 4번. 이번 판 평균(지문+문항)이 전 판보다 낮으면 그 바퀴 되돌림(전 판 유지, 점수 흠을 다음 비판에 넘김),
#         같거나 높으면 멈춤. 즉 멈춤 = 판단 OK 2/2·정답 + 전 판보다 나빠지지 않음.
#   판단 예시: 대상이 L12라 L12 예시는 빼고 과학 S12(1차 판, Claude 판정 아님)로 바꿈 → H16 아님·S12 아님·AU17 OK. 판단문 jt23d/prompts/EXAMPLES-verdicts.md.
#   출발 점검(멈춤 조건 아님, 기록만): 원본을 쌍둥이 자리에 → 판단 a·b, 1차 판 → 판단 a·b. 원본이 아님 2/2면 멈춤(판단자가 이 유형에 안 맞음).
#   끝 블라인드 점수 = 1차 판 + 바퀴별 판(되돌린 판 포함), 순서 섞어 4번.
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
# 사용(저장소 루트): python3 -u docs/experiments/set-pattern-2026-11-18/jt23e/adv.py   (MOCK=1 이면 API 없이 흐름만 시험)
#   있는 산출물은 건너뛴다(이어 돌리기). 보정 실패면 멈춤(FORCE=1 이면 무시하고 진행).
import os, re, sys, json, subprocess, time, random
from concurrent.futures import ThreadPoolExecutor
SP = 'docs/experiments/set-pattern-2026-11-18'; OUT = f'{SP}/jt23e'; IN = f'{SP}/jt21'; PR = 'docs/handoffs/strategy/twin-gen/jt23/prompts'; PR2 = 'docs/handoffs/strategy/twin-gen/jt23b/prompts'; REF = f'{SP}/jt23b'; PR3 = 'docs/handoffs/strategy/twin-gen/jt23c/prompts'; PR4 = 'docs/handoffs/strategy/twin-gen/jt23e/prompts'
MOCK = bool(os.environ.get('MOCK')); CI = '①②③④⑤'
if MOCK: OUT = f'{OUT}/mock'
os.makedirs(OUT, exist_ok=True)
ARMS = {'cs': dict(crit='sonnet', rev='sol', N=4, cap=3.8, ec=0.15, er=0.35)}
CAPS = {'calib': 0.6, 'score': 0.6}; EJ = 0.15; NSCORE = 4; THR = float(os.environ.get('THR', 7.5)); ES = 0.04
rd = lambda f: open(f, encoding='utf8').read()
def wr(f, t):
    os.makedirs(os.path.dirname(f), exist_ok=True); open(f, 'w', encoding='utf8').write(t)
def log(pan, *a):
    s = f'{time.strftime("%H:%M:%S")} [{pan}] ' + ' '.join(str(x) for x in a); print(s, flush=True)
    open(f'{OUT}/run.log', 'a', encoding='utf8').write(s + '\n')
class Halt(Exception): pass

# ── 자료 ──
T0 = rd(f'{IN}/H16-v1/in0.md'); ORIGF = rd(f'{IN}/H16/orig-sheet.md'); H = rd(f'{IN}/H16-v1/BPH.txt').strip()
Q = {k: rd(f'{PR}/{k}.md').strip() for k in ('CRIT', 'CRIT-BASE', 'REV', 'SCORE')}
Q['CRIT'] += '\n\n' + rd(f'{PR3}/CRIT-ADD.md').strip()
GANA = '\n\n[짜임 메모]\n이 원본은 (가)(나) 두 글이다. 고친 판도 "### (가)", "### (나)" 제목을 그대로 두고 두 글로 쓴다. 두 글이 무엇으로 이어지는지(한 글이 다른 글의 견해를 문제 삼거나 받아 잇는지)를 원본과 견준다.'
Q['CRIT'] += GANA; Q['REV'] += GANA
Q['JUDGE'] = rd(f'{PR2}/JUDGE-STRICT.md').strip(); Q['MATCH'] = rd(f'{PR2}/MATCH.md').strip(); KF = rd(f'{PR2}/KEYFLAWS-jt21.md')
EXV = {m.group(1): m.group(2).strip() for m in re.finditer(r'(?ms)^=== (\w+) ===\s*$(.*?)(?=^=== |\Z)', rd(f'{PR4}/EXAMPLES-verdicts.md'))}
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
assert KEY and KEY == OKEY and '## 문항' in T0, f'입력 확인 실패 {KEY} {OKEY}'
def validate(new, old):
    for h in ('## 지문', '## 문항', '## 정답'):
        if not re.search(r'(?m)^' + h + r'\s*$', new): return h + ' 없음'
    q = re.search(r'(?ms)^## 문항\s*$(.*?)^## 정답', new)
    if not q or any(c not in q.group(1) for c in CI): return '선지 다섯 개가 다 있지 않음'
    if answer_no(new) != answer_no(old): return f'정답 번호가 바뀜 {answer_no(old)} → {answer_no(new)}'
    n0, n1 = len(re.sub(r'\s', '', sheet(old))), len(re.sub(r'\s', '', sheet(new)))
    if n1 < 0.6 * n0: return f'시험지가 너무 짧아짐({n0}자 → {n1}자)'
    if '### (가)' in ORIGF and not all(re.search(r'(?m)^###\s*\(' + x + r'\)\s*$', new) for x in ('가', '나')): return '(가)(나) 두 글 제목(### (가), ### (나))이 없음'
    return ''

# ── 판단 예시 묶음 ──
EXS = [('L12', f'{IN}/L12/orig-sheet.md', f'{IN}/L12-v1/in0.md', '사회, 사람 판단 = 아님'),
       ('S12', f'{IN}/S12/orig-sheet.md', f'{IN}/S12-v1/in0.md', '과학, 사람 판단 = 아님'),
       ('AU17', f'{SP}/jt14/AU17/orig-sheet.md', f'{SP}/jt14/AU17-v1b/chosen.md', '과학, 사람 판단 = OK(원본 근접)')]
assert set(EXV) == {'L12', 'S12', 'AU17'}, f'판단문 묶음 확인 실패 {list(EXV)}'
EXBLOCK = '[판단 예시]\n' + '\n\n'.join(f'### 예시 {i + 1} ({note})\n\n[예시 {i + 1} 원본 시험지]\n' + sheet(rd(o)) + f'\n[예시 {i + 1} 쌍둥이 시험지]\n' + sheet(rd(w)) + f'\n[예시 {i + 1} 사람 판단]\n' + EXV[k] for i, (k, o, w, note) in enumerate(EXS)) + '\n[판단 예시 끝]'

# ── 호출 ──
def api(who, pan, d, name, prompt, est):
    out = f'{d}/{name}.md'
    if os.path.exists(out): return rd(out)
    wr(f'{d}/{name}-prompt.md', prompt)
    cap = ARMS[pan]['cap'] if pan in ARMS else CAPS[pan]
    for t in range(2):  # 12-11 수리: 답이 길이 한도에서 잘리면(rc 6) 한 번 더 부르고, 또 잘리면 멈춤
        r = subprocess.run(['node', f'{SP}/jt23e/call.mjs'], env=dict(os.environ, WHO=who, PAN=pan, NAME=name, EST=str(est), PANCAP=str(cap), PROMPT=f'{d}/{name}-prompt.md', OUTFILE=out), capture_output=True, text=True)
        log(pan, (r.stdout.strip().split('\n') or [''])[-1][:200])
        if r.returncode == 6:
            if t == 0: log(pan, f'{name} 답이 잘림 → 한 번 더'); continue
            raise Halt(f'{name} 답이 두 번 잘림')
        if r.returncode in (3, 5): raise Halt(('장부 멈춤선' if r.returncode == 3 else '갈래 상한') + ': ' + r.stdout.strip()[-150:])
        if r.returncode: raise Halt(f'{name} 호출 실패 rc={r.returncode} {r.stdout.strip()[-150:]} {r.stderr[-300:]}')
        break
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
def judge1(pan, d, tag, x, text, orig=None):
    pr = Q['JUDGE'] + '\n\n' + EXBLOCK + '\n\n[쌍둥이 시험지]\n' + text + '\n\n[원본 시험지]\n' + (orig or ORIG_SHEET)
    o = api('gemini', pan, d, f'{tag}-judge-{x}', pr, EJ); j = parse_judge(o)
    if j['v'] is None:
        o = api('gemini', pan, d, f'{tag}-judge-{x}-retry', pr + '\n\n(출력 형식의 "판정: OK | 아님" 줄을 꼭 적는다.)', EJ); j = parse_judge(o)
    j['raw'] = o; return j
def ok1(j): return j['v'] == 'OK' and j['ans'] == KEY and j['single']
def judge2(pan, d, tag, text, orig=None, gate=True):  # jt23d: 순서대로 — a가 OK·정답일 때만 b
    a = judge1(pan, d, tag, 'a', text, orig)
    if gate and not ok1(a): return [a]
    return [a, judge1(pan, d, tag, 'b', text, orig)]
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
def round_score(arm, d, r, prev, text):  # jt23d: 전 바퀴 판(prev)과 이번 판(cur)을 나란히 4번
    vs = [('prev', prev), ('cur', text)]
    def one(x, seed):
        order = vs[:]; random.Random(seed).shuffle(order); keymap = {f'V{i + 1}': n for i, (n, _) in enumerate(order)}
        pr = Q['SCORE'] + '\n\n[원본 시험지]\n' + ORIG + '\n\n' + '\n\n'.join(f'[판 V{i + 1}]\n' + upto_answer(t) for i, (_, t) in enumerate(order))
        return parse_scores(api('gemini', arm, d, f'r{r}-score-{x}', pr, ES), keymap)
    outs = [o for o in ThreadPoolExecutor(4).map(lambda a: one(*a), [(x, 7 + 100 * r + 1000 * i) for i, x in enumerate('abcd'[:NSCORE])]) if o.get('cur') and o.get('prev')]
    avg = lambda k, f: round(sum(o[k][f] or 0 for o in outs) / len(outs), 2) if outs else 0
    res = {k: {'p': avg(k, 'p'), 'q': avg(k, 'q')} for k in ('prev', 'cur')}
    tot = lambda k: res[k]['p'] + res[k]['q']
    res['n'] = len(outs); res['better'] = len(outs) >= 3 and tot('cur') >= tot('prev')
    res['pass'] = res['better']; res['reads'] = [o['cur'] for o in outs]
    return res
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
        if nk == 0 and nall == 0 and not re.search(r'핵심 개수\s*[:：]', crit):  # 12-11 수리: '핵심 개수' 줄이 없으면 비판 0이 아니라 형식 실패
            raise Halt(f'{r}바퀴 비판 답에 "핵심 개수" 줄 없음(잘렸거나 형식 어긋남) → {d}/r{r}-crit.md 확인')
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
        ja = judge1(arm, d, f'r{r}', 'a', sheet(new))
        js_new = [ja] if (not ok1(ja) and ja['ans'] == KEY and ja['single']) else [ja, judge1(arm, d, f'r{r}', 'b', sheet(new))]
        row['judge'] = [{k: v for k, v in j.items() if k != 'raw'} for j in js_new]
        wrong = [j for j in js_new if j['ans'] != KEY or not j['single']]
        head = f'{r}바퀴: 비판 핵심 {nk}/전체 {nall}, 받아들임 {acc}·반박 {rej} → 판단 {jline(js_new)}'
        if len(wrong) == 2:
            path(head + ' → 두 독자 모두 정답 흔들림, 이 바퀴 되돌림')
            wr(f'{d}/board{r}-reverted.md', new); rounds.append(row | {'end': '되돌림(정답)'})
            extra = f'\n\n[지난 바퀴 메모]\n지난 바퀴에 고친 판은 두 독자 모두 정답({KEY}번)을 고르지 못해 되돌렸다. 정답·경쟁 선지 판단을 흐리지 않는 쪽으로만 고칠 방향을 적는다.'
            continue
        if not (len(js_new) == 2 and all(ok1(j) for j in js_new)):
            cur = new; js = js_new; sc = None; extra = ''; wr(f'{d}/board{r}.md', cur)
            path(head + (' → 판단 a 아님, 이 바퀴 끝(b·점수 안 부름)' if len(js_new) == 1 else ' → OK 2/2 아님'))
            rounds.append(row); continue
        prev = cur; sc = round_score(arm, d, r, prev, new); row['score'] = {k: sc[k] for k in ('prev', 'cur', 'better')}
        line = head + f" → 점수(전 판과 나란히) 전 판 {sc['prev']['p']:.1f}/{sc['prev']['q']:.1f} · 이번 판 {sc['cur']['p']:.1f}/{sc['cur']['q']:.1f}"
        if sc['better']:
            extra = ''; cur = new; js = js_new; wr(f'{d}/board{r}.md', cur)
            path(line + ' → 나빠지지 않음 → 멈춤'); rounds.append(row | {'end': '판단 OK·점수 유지'}); break
        wr(f'{d}/board{r}-scorerev.md', new); fl = '\n'.join('- ' + a['flaw'] for a in sc['reads'] if a['flaw']); sc = None
        extra = '\n\n[지난 바퀴 메모]\n지난 바퀴에 고친 판은 판단자는 통과했지만, 전 판과 나란히 매긴 점수가 더 낮아 되돌렸다(아래 쌍둥이 시험지는 전 판). 고친 판을 읽은 이들이 적은 가장 큰 흠:\n' + fl + '\n같은 쪽으로 다시 고치지 않도록 고칠 방향을 적는다.'
        path(line + ' → 이번 판이 낮음 → 되돌림(전 판 유지), 점수 흠을 다음 비판에 넘김'); rounds.append(row | {'end': '되돌림(점수)'})
    else:
        path(f'{A["N"]}바퀴를 다 씀 → 끝')
    wr(f'{d}/final.md', cur); wr(f'{d}/rounds.json', json.dumps(rounds, ensure_ascii=False, indent=1))
    return rounds

# ── 3) 블라인드 점수 ──
def versions():
    vs = [('t0', board(T0))]
    for arm in ARMS:
        for r in range(1, ARMS[arm]['N'] + 1):
            for suf, lab in (('', ''), ('-scorerev', '(점수로 되돌림)')):
                f = f'{OUT}/{arm}/board{r}{suf}.md'
                if os.path.exists(f): vs.append((f'{arm}-r{r}{lab}', rd(f)))
    return vs
def score():
    d = f'{OUT}/score'; vs = versions(); res = {}
    def one(x, seed):
        order = vs[:]; random.Random(seed).shuffle(order); keymap = {f'V{i + 1}': name for i, (name, _) in enumerate(order)}
        wr(f'{d}/key-{x}.json', json.dumps(keymap, ensure_ascii=False))
        pr = Q['SCORE'] + '\n\n[원본 시험지]\n' + ORIG + '\n\n' + '\n\n'.join(f'[판 V{i + 1}]\n' + upto_answer(t) for i, (_, t) in enumerate(order))
        o = api('gemini', 'score', d, f'score-{x}', pr, 0.1)
        for b in re.split(r'(?m)^##\s*(?=V\d+)', o)[1:]:
            v = re.match(r'V(\d+)', b); p = re.search(r'지문\s*[:：]\s*\**\s*(\d+)', b); q = re.search(r'문항\s*[:：]\s*\**\s*(\d+)', b); f = re.search(r'흠\s*[:：]\s*([^\n]+)', b)
            if v and f'V{v.group(1)}' in keymap: res.setdefault(keymap[f'V{v.group(1)}'], []).append({'p': int(p.group(1)) if p else None, 'q': int(q.group(1)) if q else None, 'flaw': f.group(1).strip()[:200] if f else ''})
    list(ThreadPoolExecutor(4).map(lambda a: one(*a), [(x, 23 + 1000 * i) for i, x in enumerate('abcd'[:NSCORE])]))
    wr(f'{d}/scores.json', json.dumps(res, ensure_ascii=False, indent=1)); return res

# ── 4) 보고서 ──
def report(cal, arms, sc, err):
    L = ['# REPORT-jt23e — 싸이클 버전을 인문 H16((가)(나))에: 비판(소넷, +선지 짜임 대조) → 수정(솔) → 판단(순서대로) → 전 바퀴 판과 점수 견주기', '',
         f'대상: jt21 인문 H16-v1 1차 판(말의 기능 (가) · 자유 간접 화법 (나)), 원본 = jt21/H16(에이어 정서주의 (가) · 행크스 (나)). 정답 {KEY}번, 경쟁 선지 ②.', '']
    if err: L += [f'**멈춤:** {err}', '']
    if cal:
        L += ['## 1. 출발 점검 (판단 예시 = 사회 L12·과학 S12 아님, 과학 AU17 OK)', '', f"- 원본을 쌍둥이 자리에: {jline(cal['orig'])} (OK가 하나 이상이어야 함)", f"- 1차 판: {jline(cal['t0'])} (아님이 기대)", '']
    names = {'cs': '갈래 cs (비판 소넷 + 수정 솔, 최대 4바퀴)'}
    L += ['## 2. 바퀴별 흐름 (판단 a가 아님이면 그 바퀴 끝 / OK 2/2·정답이면 전 바퀴 판과 점수 견주기: 낮으면 되돌림, 같거나 높으면 멈춤)']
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
    L += ['', '## 5. 판 원문 (원본 → 1차 판 → 갈래별 마지막 판, 각 문항 밑에 정답·경쟁 선지·풀이)', '', '### 원본', '', ORIG, '', '### 1차 판 (jt21 H16-v1)', '', upto_answer(T0)]
    L += ['', '']
    for arm in ARMS:
        f = f'{OUT}/{arm}/final.md'
        if os.path.exists(f): L += ['', f'### {names[arm]} 마지막 판', '', upto_answer(rd(f))]
    L += ['', '## 6. 1바퀴 비판(무엇을 잡았나)']
    for arm in ARMS:
        f = f'{OUT}/{arm}/r1-crit.md'
        if os.path.exists(f):
            m = re.search(r'(?ms)^## 걸린 곳\s*$(.*?)(^## 독자 지적 처리|\Z)', rd(f))
            L += ['', f'### {arm}', (m.group(1).strip() if m else rd(f)[-3000:])]
    wr(f'{OUT}/REPORT-jt23e.md', '\n'.join(L) + '\n')

cal = arms = sc = None; err = ''
try:
    cf = f'{OUT}/calib/start.json'
    if os.path.exists(cf): cal = json.load(open(cf))
    else:
        d = f'{OUT}/calib'; os.makedirs(d, exist_ok=True)
        jo = judge2('calib', d, 'orig', ORIG_SHEET, gate=False); jt = judge2('calib', d, 't0', sheet(T0), gate=False)
        cal = {'orig': [{k: v for k, v in j.items() if k != 'raw'} for j in jo], 't0': [{k: v for k, v in j.items() if k != 'raw'} for j in jt]}
        wr(cf, json.dumps(cal, ensure_ascii=False, indent=1))
    log('calib', f"출발 점검: 원본 {jline(cal['orig'])} | 1차 판 {jline(cal['t0'])}")
    if all(j['v'] == '아님' for j in cal['orig']): raise Halt('출발 점검: 원본을 쌍둥이 자리에 넣었는데 판단 둘 다 아님 → 판단자가 이 유형에 맞지 않음')
    j0 = cal['t0']
    with ThreadPoolExecutor(1) as ex:
        fut = {arm: ex.submit(run_arm, arm, j0) for arm in ARMS}
        arms = {}
        for arm, f in fut.items():
            try: arms[arm] = f.result()
            except Halt as e: err += f'[{arm}] {e} '; log(arm, '멈춤:', e)
    sc = score()
except Halt as e:
    err += str(e); log('main', '멈춤:', e)
    if cal is None and os.path.exists(f'{OUT}/calib/calib.json'): cal = json.load(open(f'{OUT}/calib/calib.json'))
report(cal, arms, sc, err.strip()); log('main', '끝 → ' + f'{OUT}/REPORT-jt23e.md')
