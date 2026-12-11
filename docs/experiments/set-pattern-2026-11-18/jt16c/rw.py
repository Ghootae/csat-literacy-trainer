# jt16c (2026-12-09): jt16/rw.py 복사. 바꾼 곳 = find3()의 찾기만 codex → 솔(rwcall.mjs, gpt-6.2-sol high, 세 번 병렬). 경로·태그 jt16c, 작업 사본 WS 새로. 지시문 docs/handoffs/strategy/twin-gen/CLI-jt16c-sol-finder-rerun.md
# 원래 설명: jt16 (2026-12-08): 이미 통과한 쌍둥이 판 하나에 V5 §15-C(통째로 다시 쓰기)를 붙여 돌린다. 지시문 = docs/handoffs/strategy/twin-gen/CLI-jt16-whole-rewrite-api.md
# 사용(저장소 루트): python3 -u docs/experiments/set-pattern-2026-11-18/jt16c/rw.py GS12-v1 [--max-round N]
# 흐름: 찾기 세 번 → 묶기 → (고칠 곳 있으면) 전체 의도 → 통째로 다시 쓰기 → 새 시험지로 찾기 세 번·묶기·판정·블라인드 풀이 → 최대 2회 → 판 통과 다시 → 결과.
# 있는 산출물은 건너뛴다(이어 돌리기). 유료(생성 모델) = 전체 의도·다시 쓰기뿐(rwcall.mjs). 찾기·묶기·판정·풀이·판 통과 점검은 codex(무료, 잠금으로 한 번에 하나).
import os, re, sys, json, subprocess, shutil, difflib, fcntl, time
from concurrent.futures import ThreadPoolExecutor
ROOT = os.getcwd(); SP = 'docs/experiments/set-pattern-2026-11-18'; OUT = f'{SP}/jt16c'; TG = 'docs/handoffs/strategy/twin-gen'; RWQ = f'{TG}/jt15/rewrite-v2'
WS = '/private/tmp/claude-501/s/048042847256/scratchpad'   # 점검 스크립트 작업 사본(ws/jtN, 잠금 파일 하나로 통일). 원본 jt13~jt15 는 건드리지 않는다.
PAN = sys.argv[1]; MAXR = int(sys.argv[sys.argv.index('--max-round') + 1]) if '--max-round' in sys.argv else 2
CFG = {'GS12-v1': ('jt13', 'chosen.md'), 'GS12-v2': ('jt13', 'chosen.md'), 'BL-v1': ('jt13', 'final-r2.md'), 'PL10-v1': ('jt13', 'chosen.md'), 'PL10-v2': ('jt13', 'chosen.md'),
       'GM7-v1c': ('jt14', 'chosen.md'), 'AU17-v1b': ('jt14', 'chosen.md'), 'CS16-v1': ('jt15', 'chosen.md')}
JT, INFILE = CFG[PAN]; G = PAN.split('-')[0]; CI = '①②③④⑤'
WSJ = f'{WS}/ws/{JT}'; sys.path.insert(0, WSJ)
from common import codex, sec, answer_no, stem_choices, bogi, concl
P = f'{OUT}/{PAN}'; os.makedirs(P, exist_ok=True)
rd = lambda f, d=P: open(f'{d}/{f}', encoding='utf8').read()
ex = lambda f, d=P: os.path.exists(f'{d}/{f}')
def wr(f, t, d=P): open(f'{d}/{f}', 'w', encoding='utf8').write(t)
def log(*a):
    s = f'{time.strftime("%H:%M:%S")} [{PAN}] ' + ' '.join(str(x) for x in a); print(s, flush=True); open(f'{P}/rw.log', 'a', encoding='utf8').write(s + '\n')
class Halt(Exception): pass
def halt(why, code=1): wr('STOP.txt', why + '\n'); log('멈춤:', why); sys.exit(code)

# ── 자료 ──
def head_of(src):
    m = re.search(r'(?m)^## 지문\s*$', src); assert m, '## 지문 없음'; return src[m.start():]
def sheet_text(src):
    """시험지: '## 지문' ~ '## 정답' 앞, [n문단] 표시 지움((가)(나) 머리는 살림). 정답·해설·설계는 넣지 않는다."""
    s = head_of(src); m = re.search(r'(?m)^## 정답', s); s = s[:m.start()] if m else s
    return re.sub(r'(?m)^\[\d+문단\]\s*', '', s).strip() + '\n'
RWQ_ = {k: open(f'{RWQ}/{k}.md', encoding='utf8').read().strip() for k in ('QR2', 'QI-g', 'QW-g', 'QJ')}
ORIG = rd('orig-sheet.md', f'{SP}/{JT}/{G}'); BPH = rd('BPH.txt', f'{SP}/{JT}/{PAN}')
NOFILE = '\n\n다른 파일은 열지 말고 인터넷·API도 쓰지 마라. 쉬운 말로 한국어로 써라.\n'

# ── 찾기 세 번 + 묶기 ──
def find3(d, r, sheet, tag, who=None):
    # jt16c: 찾기만 솔(rwcall.mjs)로. 프롬프트는 jt16 그대로. 세 번 병렬. who = 장부에 적을 판 이름(기준선은 baseline-G).
    who = who or PAN; pf = f'{d}/find{r}-prompt.md'
    if not all(ex(f'find{r}-{x}.md', d) for x in 'abc'): wr(f'find{r}-prompt.md', RWQ_['QR2'] + NOFILE + '\n[시험지]\n' + sheet, d)
    def one(x):
        f = f'find{r}-{x}.md'
        if ex(f, d): return 0, ''
        r_ = subprocess.run(['node', f'{OUT}/rwcall.mjs'], env=dict(os.environ, PAN=who, NAME=f'find{r}-{x}', EST='0.1', PROMPT=pf, OUTFILE=f'{d}/{f}'), capture_output=True, text=True)
        log(f'찾기 {tag} {r}-{x}', (r_.stdout.strip().split('\n') or [''])[-1][:160]); return r_.returncode, r_.stdout.strip()[-150:] + ' ' + r_.stderr[-200:]
    rcs = list(ThreadPoolExecutor(3).map(one, 'abc'))
    for rc, msg in rcs:
        if rc == 3: halt('장부 멈춤선: ' + msg, 3)
        if rc == 5: halt('판당 상한: ' + msg, 5)
        if rc: halt(f'찾기 {tag} {r} 호출 rc={rc} {msg}', 2)
    return [rd(f'find{r}-{x}.md', d) for x in 'abc']
CL = ('아래 [찾기 A], [찾기 B], [찾기 C]는 같은 시험지를 세 명의 학생이 따로 읽고 쓴 \'걸리는 곳\' 목록이다. 인용이 겹치거나 같은 문장·같은 문장 관계를 가리키는 것을 **같은 곳**으로 묶어, 곳마다 아래 형식으로 써라(걸린 곳이 하나도 없으면 맨 끝 줄만).\n'
      '### S1 (번호는 차례로)\n- 인용: (시험지에서 그대로; 관계에서 생기면 " / "로 이어서)\n- 자리: ...\n- 읽은 이들의 말: (A·B·C 중 누가 무엇이라 했는지 한두 줄. 핵심/군더더기 표시 포함)\n- 핵심 횟수: k/3 (A·B·C 가운데 이 곳을 \'핵심\'으로 적은 사람 수)\n- 확신 높음 횟수: m\n'
      '- 분류: 고칠 곳 | 기록만-요건예외 | 기록만-한번핵심 | 기록만-군더더기\n분류 규칙: (1) 핵심 횟수가 2 이상이면 \'고칠 곳\'. (2) 단, 선지 판정을 미리 알려 주는 듯한 **요건·예외 문장**이 \'억지\'로 잡혔을 뿐인 곳은 핵심 횟수가 2 이상이어도 \'기록만-요건예외\'. 다만 같은 곳에 앞뒤 모순·장면 불가능·이해 안 됨이 함께 적혔으면 \'고칠 곳\'으로 둔다. '
      '(3) 핵심 횟수 1이면 \'기록만-한번핵심\', 0이면 \'기록만-군더더기\'.\n맨 마지막 줄은 형식 그대로: `고칠 곳: N개` (N은 분류가 \'고칠 곳\'인 개수).\n')
def parse_spots(t):
    blocks = re.split(r'(?m)^#{2,4}\s*S\d+[^\n]*\n', t)[1:]; out = []
    for b in blocks:
        k = re.search(r'핵심\s*횟수\s*[:：]\s*\**\s*(\d)\s*/\s*3', b); c = re.search(r'분류\s*[:：]\s*\**\s*([^\n]+)', b); q = re.search(r'인용\s*[:：]\s*([^\n]+)', b)
        if not k or not c: raise ValueError('묶음 형식 어긋남')
        k = int(k.group(1)); cls = c.group(1).replace('*', '').strip()
        if k >= 2 and not cls.startswith(('고칠 곳', '기록만-요건예외')): cls = '고칠 곳'   # 규칙 (1) 코드로 확인
        if k < 2 and cls.startswith('고칠 곳'): cls = '기록만-한번핵심' if k == 1 else '기록만-군더더기'
        out.append({'quote': q.group(1).strip() if q else '', 'k': k, 'cls': cls, 'body': b.strip()})
    m = re.findall(r'고칠 곳\s*[:：]\s*\**\s*(\d+)\s*개', t)
    if not blocks and not (m and int(m[-1]) == 0): raise ValueError('묶음 비어 있음')
    return out
def cluster(d, r, finds, sheet, tag):
    f = f'spots{r}.md'
    if not ex(f, d):
        for t in range(2):
            a = codex(CL + NOFILE + '\n[찾기 A]\n' + finds[0] + '\n\n[찾기 B]\n' + finds[1] + '\n\n[찾기 C]\n' + finds[2] + '\n\n[시험지]\n' + sheet, {}, f'jt16c{tag}c{r}.').strip() + '\n'
            try: parse_spots(a); break
            except ValueError as e:
                if t: halt(f'묶기 형식 실패 {tag} {r}: {e}')
        wr(f, a, d); log(f'묶기 {tag} {r} 끝')
    sp = parse_spots(rd(f, d)); fix = [s for s in sp if s['cls'].startswith('고칠 곳')]
    return sp, fix
def fix_text(fix):
    out = []
    for i, s in enumerate(fix, 1):
        body = '\n'.join(l for l in s['body'].split('\n') if not re.match(r'\s*-?\s*(분류|핵심 횟수|확신 높음 횟수)', l))
        out.append(f'- P{i} (세 번 중 {s["k"]}번 핵심)\n' + body)
    return '\n'.join(out) if out else '(없음)'
def overlap(a, b, n=10):
    norm = lambda s: re.sub(r'[\s“”‘’"\'「」\[\]()（）.,·?!]', '', s)
    for x in a.split(' / '):
        for y in b.split(' / '):
            x_, y_ = norm(x), norm(y)
            if not x_ or not y_: continue
            m = difflib.SequenceMatcher(None, x_, y_, autojunk=False).find_longest_match(0, len(x_), 0, len(y_))
            if m.size >= min(n, len(x_), len(y_)): return True
    return False

# ── 원본 기준선(기출당 한 번, 같은 기출 판끼리 공유) ──
def baseline():
    bd = f'{OUT}/baseline-{G}'; os.makedirs(bd, exist_ok=True)
    with open(f'{WS}/baseline-{G}.lock', 'w') as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        sh = sheet_text(ORIG); finds = find3(bd, 1, sh, f'{G}orig', f'baseline-{G}'); sp, fix = cluster(bd, 1, finds, sh, f'{G}orig')
    return len(fix), len([s for s in sp if s['cls'].startswith('기록만-요건예외') and s['k'] >= 2])

# ── 유료 호출 ──
def api(name, prompt, est, outfile):
    if ex(outfile): return
    wr(f'{name}-prompt.md', prompt)
    r = subprocess.run(['node', f'{OUT}/rwcall.mjs'], env=dict(os.environ, PAN=PAN, NAME=name, EST=str(est), PROMPT=f'{P}/{name}-prompt.md', OUTFILE=f'{P}/{outfile}'), capture_output=True, text=True)
    log((r.stdout.strip().split('\n') or [''])[-1][:200])
    if r.returncode == 3: halt('장부 멈춤선: ' + r.stdout.strip()[-120:], 3)
    if r.returncode == 5: halt('판당 상한: ' + r.stdout.strip()[-120:], 5)
    if r.returncode: halt(f'{name} 호출 rc={r.returncode} {r.stdout.strip()[-150:]} {r.stderr[-200:]}', 2)

# ── 작업 사본(ws)에서 기존 스크립트 부르기 ──
def wspy(script, *args):
    last = ''
    for t in range(2):
        r = subprocess.run(['python3', f'{WSJ}/{script}', PAN, *args], cwd=WSJ, env=dict(os.environ, LEVEL=(rd('level.txt', f'{SP}/{JT}/{PAN}').strip() if ex('level.txt', f'{SP}/{JT}/{PAN}') else 'L0')), capture_output=True, text=True)
        if r.returncode == 0: return r.stdout.strip()
        last = (r.stderr or r.stdout)[-300:]
    halt(f'{script} {args} 실패: {last}')
WP = f'{WSJ}/{PAN}'
def to_ws(name, text): wr(name, text, WP)

# ── 본문 ──
def validate(doc, prev):
    try:
        for h in ('## 지문', '## 문항', '## 정답', '## 경쟁 선지', '## 분해표'): assert sec(doc, h, required=False), h + ' 없음'
        stem_choices(sec(doc, '## 문항')); bogi(sec(doc, '## 문항'))
        assert answer_no(doc) == answer_no(prev), '정답 번호가 바뀜'
    except (AssertionError, IndexError) as e: return str(e)
    return ''
def cut_rewrite(t):
    m = re.search(r'(?m)^## 지문\s*$', t)
    if not m: return ''
    rest = t[m.start():]; e = re.search(r'(?m)^## (점검표|바뀐 곳)', rest)
    return (rest[:e.start()] if e else rest).strip() + '\n'
def comp_no(src): return CI.index(re.search(r'[①②③④⑤]', sec(src, '## 경쟁 선지')).group(0)) + 1

def run():
    src_in = head_of(rd(INFILE, f'{SP}/{JT}/{PAN}')); res = {'pan': PAN, 'input': INFILE, 'jt': JT}
    base_fix, base_ex = baseline(); res['baseline'] = base_fix; res['baseline_excluded'] = base_ex; log('원본 기준선 2/3 핵심', base_fix)
    sheets = {0: sheet_text(src_in)}; docs = {0: None}; fixes = {}; allfix = {}
    finds = find3(P, 1, sheets[0], PAN); sp, fix = cluster(P, 1, finds, sheets[0], PAN); fixes[1] = fix; allfix[1] = fix
    res['first'] = len(fix); res['first_excluded'] = len([s for s in sp if s['cls'].startswith('기록만-요건예외') and s['k'] >= 2]); counts = [len(fix)]; judges = []; solves = []
    log('처음 2/3 핵심', len(fix))
    if not fix:
        res.update(rounds=0, counts=counts, status='처음부터 0(다시 쓰기 없음)', final_source='input'); return res
    # 해설(입력 판에 없으면 만든다)
    if not ex('in0.md'):
        t = src_in
        if not re.search(r'(?m)^## 해설', t):
            to_ws('rwin.md', t); wspy('explain.py', 'rwin.md', 'rw-explain.md', str(comp_no(t))); t = t.rstrip() + '\n\n## 해설\n\n' + rd('rw-explain.md', WP).strip() + '\n'
        wr('in0.md', t); log('입력 판 + 해설 끝')
    docs[0] = rd('in0.md'); prev_intent = prev_judge = ''
    n = 0
    while fixes[n + 1] and n < 2:
        n += 1
        if n > MAXR: res.update(rounds=n - 1, counts=counts, status=f'--max-round {MAXR} 에서 멈춤'); return res
        extra = (f'\n[지난 회 전체 의도]\n{prev_intent}\n\n[지난 회 판정(해결된 곳은 되살리지 말 것)]\n{prev_judge}\n') if n > 1 else ''
        mat = f'\n\n[판]\n{docs[n - 1]}\n\n[원본 시험지]\n{ORIG}\n\n[설계도 H절]\n{BPH}\n\n[반복 문제]\n{fix_text(fixes[n])}\n{extra}'
        api(f'intent{n}', RWQ_['QI-g'] + mat, 0.12, f'intent{n}.md'); intent = rd(f'intent{n}.md')
        api(f'rewrite{n}', RWQ_['QW-g'] + mat + f'\n[전체 의도]\n{intent}\n', 0.22, f'rewrite{n}.md')
        newdoc = cut_rewrite(rd(f'rewrite{n}.md')); why = validate(newdoc, docs[n - 1]) if newdoc else '## 지문 없음'
        if why:
            log('다시 쓰기 형식 어긋남, 한 번 다시:', why); os.rename(f'{P}/rewrite{n}.md', f'{P}/rewrite{n}-fmt1.md')
            api(f'rewrite{n}b', RWQ_['QW-g'] + mat + f'\n[전체 의도]\n{intent}\n\n(앞 출력은 형식이 어긋났다: {why}. 출력 1의 고친 판 전체를 \'## 지문\'부터 \'## 해설\'까지 그대로 낸다.)\n', 0.22, f'rewrite{n}.md')
            newdoc = cut_rewrite(rd(f'rewrite{n}.md')); why = validate(newdoc, docs[n - 1]) if newdoc else '## 지문 없음'
            if why: halt(f'다시 쓰기 {n} 형식 실패: {why}')
        wr(f'doc{n}.md', newdoc); docs[n] = newdoc; sheets[n] = sheet_text(newdoc)
        r1 = n + 1; finds = find3(P, r1, sheets[n], PAN); sp, fix2 = cluster(P, r1, finds, sheets[n], PAN); fixes[r1] = fix2; allfix[r1] = fix2; counts.append(len(fix2))
        log(f'{n}회 뒤 2/3 핵심', len(fix2))
        jf = f'judge{n}.md'
        if not ex(jf):
            pj = RWQ_['QJ'] + NOFILE + f'\n[걸린 곳(처음 지적)]\n{fix_text(fixes[n])}\n\n[고치기 전 시험지]\n{sheets[n - 1]}\n\n[고친 뒤 시험지]\n{sheets[n]}\n'
            wr(jf, codex(pj, {}, f'jt16c{PAN}j{n}.').strip() + '\n'); log(f'판정 {n} 끝')
        jl = [l for l in rd(jf).replace('*', '').split('\n') if l.strip()][-1]; m = re.search(r'해결\s*(\d+)\s*개\s*/\s*일부\s*(\d+)\s*개\s*/\s*안\s*됨\s*(\d+)\s*개\s*/\s*나빠짐\s*(\d+)\s*개', jl)
        judges.append([int(x) for x in m.groups()] if m else None); prev_judge = rd(jf); prev_intent = intent
        to_ws(f'rw{n}.md', newdoc); wspy('check.py', f'rw{n}.md', f'solve-rw{n}.md', 'solve2'); k = json.loads(rd(f'solve-rw{n}.json', WP)); solves.append([bool(k['s1']), bool(k['s2'])])
        shutil.copy(f'{WP}/solve-rw{n}.md', f'{P}/solve{n}.md'); shutil.copy(f'{WP}/solve-rw{n}.json', f'{P}/solve{n}.json'); log(f'블라인드 풀이 {n}: {solves[-1]}')
    last = fixes[n + 1] if n + 1 in fixes else []
    res.update(rounds=n, counts=counts, judges=judges, solves=solves)
    # 설계로 되돌릴 곳: 마지막 회 뒤에도 2/3 핵심으로 남은 곳 가운데 앞서 고치려던 곳과 인용이 겹치는 것
    back = []
    if n >= 2 and last:
        earlier = [s['quote'] for r in range(1, n + 1) for s in allfix.get(r, [])]
        back = [s['quote'] for s in last if any(overlap(s['quote'], e) for e in earlier)]
    res['design_back'] = back; res['remaining_new'] = [s['quote'] for s in last if s['quote'] not in back]
    res['status'] = ('설계로 되돌릴 곳 있음' if back else '0' if not last else '새 곳만 남음') if n >= 1 else ''
    return res

def finish(res):
    n = res.get('rounds', 0)
    if n >= 1 and ex(f'doc{n}.md'):
        doc = rd(f'doc{n}.md'); to_ws('rwfinal.md', doc)
        res.update(passcheck(doc, n))
        if res['pass_ok']: wr('final.md', doc); res['final_source'] = f'doc{n}'
        else: wr('final.md', rd('in0.md')); res['final_source'] = 'input(다시 쓴 판 탈락)'
        a = re.sub(r'\s+', '', re.sub(r'(?m)^\[\d+문단\]\s*', '', sec(rd('in0.md'), '## 지문'))); b = re.sub(r'\s+', '', re.sub(r'(?m)^\[\d+문단\]\s*', '', sec(doc, '## 지문')))
        res['passage_changed'] = a != b
    elif res.get('final_source') is None: res['final_source'] = 'input'
    led = [json.loads(l) for l in open(f'{OUT}/cost-ledger.jsonl', encoding='utf8') if l.strip()] if os.path.exists(f'{OUT}/cost-ledger.jsonl') else []
    res['cost'] = round(sum(r['costUSD'] for r in led if r['pan'] == PAN), 3)
    c = res.get('counts', [res.get('first')]); res['path'] = f'{PAN}: 처음 {c[0]}' + ''.join(f' → {i}회 뒤 {x}' for i, x in enumerate(c[1:], 1)) + f' (원본 기준선 {res["baseline"]})'
    wr('path.txt', res['path'] + '\n'); wr('result.json', json.dumps(res, ensure_ascii=False, indent=1) + '\n'); log('끝:', res['path'], '| 판 통과', res.get('pass_ok'), '| 비용', res['cost'])

def passcheck(doc, n):
    """V5 판 통과 점검을 그 판이 처음 통과할 때 쓴 스크립트 그대로(작업 사본) 다시 돌린다: 7-1·7-3·7-4·7-5·7-6·7-7·7-11 (+ jt14·jt15: 7-12, 표 〈보기〉 7-14)."""
    S = '-rw'; gd = f'{WSJ}/{G}'; RULE = json.load(open(f'{gd}/gate-rules.json', encoding='utf8')); ext = JT != 'jt13'
    USE76, USE77, USE711 = RULE['use76'], RULE['use77'], RULE.get('use711', True); USE712, USE714 = RULE.get('use712', True), RULE.get('use714', True)
    USE712P = RULE['use712p'] if 'use712p' in RULE else not (os.path.exists(f'{gd}/orig-marks-jt14b.txt') and '지문 기호 반복' in open(f'{gd}/orig-marks-jt14b.txt', encoding='utf8').read())
    d = 'rwfinal.md'; wsr = lambda f: rd(f, WP)
    for out, args in ((f'check{S}.md', ('check.py', d, f'check{S}.md', 'full')), (f'struct-check{S}.md', ('struct.py', d, S)), (f'dispute{S}.md', ('dispute.py', d, S)), (f'bogi-conflict{S}.md', ('extra.py', d, f'bogi-conflict{S}.md', 'bogi')),
                      (f'depth{S}.md', ('extra.py', d, f'depth{S}.md', 'depth')), (f'b11{S}.md', ('b11.py', d, S))):
        if not ex(out, WP): wspy(*args)
    if ext: wspy('extra.py', d, f'r712{S}.txt', 'marks'); wspy('extra.py', d, f'r714{S}.txt', 'table')
    wspy('code-check.py', d, S)
    k = json.loads(wsr(f'check{S}.json')); dd = concl(wsr(f'dispute{S}.md')); bb = concl(wsr(f'bogi-conflict{S}.md')); c11 = concl(wsr(f'b11{S}.md')); s4 = concl(wsr(f'struct-check{S}.md')); dep = concl(wsr(f'depth{S}.md'))
    p = {'7-1': bool(k['s1'] and k['s2']), '7-3': k['틀림'] == 0, '7-5': dd.startswith('시비 없음'), '7-7': bb.startswith('충돌 없음') or not USE77, '7-11': not c11.startswith('정오가 갈리는 모호함') or not USE711, '7-4': s4.startswith('구조 통과')}
    if ext:
        a = wsr(f'r712{S}.txt').strip(); u = rp = ''
        if a.startswith('7-12: 실패'):
            for it in a.split('—', 1)[1].split(';'):
                it = it.strip()
                if it.startswith('안 쓰인 표시'): u = it[len('안 쓰인 표시'):].strip()
                elif it.startswith('지문 기호 반복'): rp = it[len('지문 기호 반복'):].strip()
        p['7-12'] = not ((u and USE712) or (rp and USE712P)); p['7-14'] = not wsr(f'r714{S}.txt').strip().startswith('7-14: 실패') or not USE714
    sv = json.loads(rd(f'solve{n}.json')); p['7-6'] = bool(sv['s1'] and sv['s2']) or not USE76
    os.makedirs(f'{P}/passcheck', exist_ok=True)
    for f in os.listdir(WP):
        if S in f or f.startswith(('solve-rw', 'rw1', 'rw2', 'rwfinal')): shutil.copy(f'{WP}/{f}', f'{P}/passcheck/{f}')
    ok = all(p.values()); line = ' / '.join(f'{x} {"통과" if v else "불통과"}' for x, v in sorted(p.items())) + f' / 7-8 {dep}(신호) / 7-3 틀림 {k["틀림"]} 확인못함 {k["확인못함"]} 과장 {k["과장"]}'
    wr('passcheck.txt', line + '\n'); log('판 통과 다시:', line)
    nums = len(re.findall(r'\d+', bogi(sec(doc, '## 문항'))))
    return {'pass_ok': ok, 'pass_detail': p, 'pass_line': line, 'has_numbers': nums >= 2}

if __name__ == '__main__':
    res = run()
    if res.get('status', '').startswith('--max-round'): wr('partial.json', json.dumps(res, ensure_ascii=False, indent=1) + '\n'); log('부분 실행 끝:', res['status'])
    else: finish(res)
