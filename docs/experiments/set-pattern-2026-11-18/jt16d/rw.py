# jt16d (2026-12-09): jt16c/rw.py 복사. 지시문 docs/handoffs/strategy/twin-gen/CLI-jt16d-blueprint-api.md (V5 §16 을 API 흐름에 넣음).
# 바꾼 곳: 회차마다 가르기(QT) → 미끼·정답/경쟁 설계는 기록만, 다른 선지 설계는 즉석 재생성(QQ·QQC·블라인드 한 번, 최대 2번),
#          표현은 전체 의도(QI-g+R-round+[가르기]) → 설계도(QB) → 설계도 검사(QBC, 새 세션, 최대 2번) → 다시 쓰기(QW-g+R-round+R-write+설계도).
#          첫 찾기·묶기(find1·spots1)·in0·원본 기준선은 jt16c 것을 복사해 쓴다. 장부 jt16d/cost-ledger.jsonl(상한 6.5, 멈춤선 6.3, 판당 1.6).
#          판 통과 점검 작업 사본 파일 이름은 jt16c 것과 섞이지 않게 'd16' 접두·'-d16' 꼬리.
# 사용(저장소 루트): python3 -u docs/experiments/set-pattern-2026-11-18/jt16d/rw.py GM7-v1c [--max-round N]
# 있는 산출물은 건너뛴다(이어 돌리기).
import os, re, sys, json, subprocess, shutil, difflib, fcntl, time
from concurrent.futures import ThreadPoolExecutor
ROOT = os.getcwd(); SP = 'docs/experiments/set-pattern-2026-11-18'; OUT = f'{SP}/jt16d'; C = f'{SP}/jt16c'; TG = 'docs/handoffs/strategy/twin-gen'; RWQ = f'{TG}/jt15/rewrite-v2'; NPD = f'{TG}/jt16d/prompts'
WS = '/private/tmp/claude-501/s/048042847256/scratchpad'   # 점검 스크립트 작업 사본(ws/jtN, 잠금 파일 하나로 통일). 원본 jt13~jt15 는 건드리지 않는다.
PAN = sys.argv[1]; MAXR = int(sys.argv[sys.argv.index('--max-round') + 1]) if '--max-round' in sys.argv else 2
CFG = {'GS12-v2': ('jt13', 'chosen.md'), 'BL-v1': ('jt13', 'final-r2.md'), 'PL10-v2': ('jt13', 'chosen.md'), 'GM7-v1c': ('jt14', 'chosen.md')}
JT, INFILE = CFG[PAN]; G = PAN.split('-')[0]; CI = '①②③④⑤'
WSJ = f'{WS}/ws/{JT}'; sys.path.insert(0, WSJ)
from common import codex, sec, answer_no, stem_choices, bogi, concl, STEM
P = f'{OUT}/{PAN}'; os.makedirs(P, exist_ok=True)
rd = lambda f, d=P: open(f'{d}/{f}', encoding='utf8').read()
ex = lambda f, d=P: os.path.exists(f'{d}/{f}')
def wr(f, t, d=P): open(f'{d}/{f}', 'w', encoding='utf8').write(t)
def log(*a):
    s = f'{time.strftime("%H:%M:%S")} [{PAN}] ' + ' '.join(str(x) for x in a); print(s, flush=True); open(f'{P}/rw.log', 'a', encoding='utf8').write(s + '\n')
def halt(why, code=1): wr('STOP.txt', why + '\n'); log('멈춤:', why); sys.exit(code)

# ── 자료 ──
def head_of(src):
    m = re.search(r'(?m)^## 지문\s*$', src); assert m, '## 지문 없음'; return src[m.start():]
def sheet_text(src):
    """시험지: '## 지문' ~ '## 정답' 앞, [n문단] 표시 지움((가)(나) 머리는 살림). 정답·해설·설계는 넣지 않는다."""
    s = head_of(src); m = re.search(r'(?m)^## 정답', s); s = s[:m.start()] if m else s
    return re.sub(r'(?m)^\[\d+문단\]\s*', '', s).strip() + '\n'
RWQ_ = {k: open(f'{RWQ}/{k}.md', encoding='utf8').read().strip() for k in ('QR2', 'QI-g', 'QW-g', 'QJ')}
NP = {k: open(f'{NPD}/{k}.md', encoding='utf8').read().strip() for k in ('QT', 'QQ', 'QQC', 'QB', 'QBC', 'R-round', 'R-write')}
ORIG = rd('orig-sheet.md', f'{SP}/{JT}/{G}'); BPH = rd('BPH.txt', f'{SP}/{JT}/{PAN}')
NOFILE = '\n\n다른 파일은 열지 말고 인터넷·API도 쓰지 마라. 쉬운 말로 한국어로 써라.\n'
def fill(t, **kw):
    for k, v in kw.items(): t = t.replace('{' + k + '}', v)
    return t

# ── 찾기 세 번 + 묶기 (jt16c 그대로, 태그만 jt16d) ──
def find3(d, r, sheet, tag, who=None):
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
        if k >= 2 and not cls.startswith(('고칠 곳', '기록만-요건예외')): cls = '고칠 곳'
        if k < 2 and cls.startswith('고칠 곳'): cls = '기록만-한번핵심' if k == 1 else '기록만-군더더기'
        out.append({'quote': q.group(1).strip() if q else '', 'k': k, 'cls': cls, 'body': b.strip()})
    m = re.findall(r'고칠 곳\s*[:：]\s*\**\s*(\d+)\s*개', t)
    if not blocks and not (m and int(m[-1]) == 0): raise ValueError('묶음 비어 있음')
    return out
def cluster(d, r, finds, sheet, tag):
    f = f'spots{r}.md'
    if not ex(f, d):
        for t in range(2):
            a = codex(CL + NOFILE + '\n[찾기 A]\n' + finds[0] + '\n\n[찾기 B]\n' + finds[1] + '\n\n[찾기 C]\n' + finds[2] + '\n\n[시험지]\n' + sheet, {}, f'jt16d{tag}c{r}.').strip() + '\n'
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

# ── 원본 기준선: jt16c 것을 복사해 둠(새로 부르지 않음) ──
def baseline():
    bd = f'{OUT}/baseline-{G}'; os.makedirs(bd, exist_ok=True)
    with open(f'{WS}/baseline-{G}.lock', 'w') as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        sh = sheet_text(ORIG); finds = find3(bd, 1, sh, f'{G}orig', f'baseline-{G}'); sp, fix = cluster(bd, 1, finds, sh, f'{G}orig')
    return len(fix), len([s for s in sp if s['cls'].startswith('기록만-요건예외') and s['k'] >= 2])

# ── 유료 호출 ──
def api(name, prompt, est, outfile):
    if ex(outfile): return
    if os.environ.get('DRY'): wr(f'{name}-prompt.md', prompt); halt(f'DRY: {name} 호출 앞에서 멈춤', 9)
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

# ── 본문 도우미 ──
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
    rest = t[m.start():]; e = re.search(r'(?m)^## (점검표|바뀐 곳|설계도와 달라진 곳)', rest)
    return (rest[:e.start()] if e else rest).strip() + '\n'
def comp_no(src): return CI.index(re.search(r'[①②③④⑤]', sec(src, '## 경쟁 선지')).group(0)) + 1
POS = STEM[PAN] == 'pos'; GOOD, BAD = ('적절', '부적절') if POS else ('부적절', '적절')
def truth(o, ans): return GOOD if o == ans else BAD

# ── 가르기(QT) ──
KINDS = (('미끼', 'decoy'), ('정답·경쟁', 'design'), ('정답', 'design'), ('경쟁', 'design'), ('다른 선지', 'other'), ('표현', 'expr'))
def parse_triage(t, n):
    rows = {}
    for l in t.split('\n'):
        if not l.strip().startswith('|'): continue
        c = [x.strip() for x in l.strip().strip('|').split('|')]
        if len(c) < 6 or re.match(r'^:?-+', c[0]) or '번호' in c[0]: continue
        m = re.search(r'(\d+)', c[0]); kind = None
        for key, v in KINDS:
            if key in c[2].replace('*', ''): kind = v; break
        if not m or not kind: raise ValueError(f'가르기 줄 읽기 실패: {l[:120]}')
        rows[int(m.group(1))] = {'kind': kind, 'kind_raw': c[2].replace('*', ''), 'opts': [CI.index(x) + 1 for x in re.findall(r'[①②③④⑤]', c[3])], 'orig': c[4], 'why': c[5], 'head': c[1]}
    miss = [i for i in range(1, n + 1) if i not in rows]
    if miss: raise ValueError(f'가르기 표에 빠진 곳 P{miss}')
    return [rows[i] for i in range(1, n + 1)]

# ── 즉석 재생성 적용 ──
def parse_quick(t):
    m = re.search(r'(?m)^\s*[-*]?\s*\**선지\**\s*[:：]\s*(.+)$', t)
    if not m: raise ValueError('새 선지 줄 없음')
    opt = re.sub(r'^[①②③④⑤]\s*', '', m.group(1).strip().strip('*').strip())
    dels = []
    s = re.search(r'(?ms)^##\s*지우거나 줄일 곳\s*\n(.*?)(?=^##\s|\Z)', t)
    if s:
        for l in s.group(1).split('\n'):
            if '원문' not in l: continue
            mm = re.search(r'원문\s*[:：]\s*["“](.*)["”]\s*→\s*바꿈\s*[:：]\s*["“](.*)["”]\s*$', l.strip())
            if not mm: raise ValueError(f'지울 곳 줄 읽기 실패: {l[:120]}')
            dels.append((mm.group(1), mm.group(2)))
    h = re.search(r'(?ms)^##\s*해설 한 줄\s*\n(.*?)(?=^##\s|\Z)', t)
    expl = re.sub(r'\s+', ' ', h.group(1)).strip().lstrip('-').strip() if h else ''
    return opt, dels, expl
def apply_quick(doc, o, opt, dels, expl, tr):
    """선지 o 줄을 바꾸고, 지울 원문을 지문·문항 안에서 글자 그대로 찾아 바꾸고, 해설·분해표의 그 선지 줄을 바꾼다. 실패하면 (None, 까닭)."""
    a = re.search(r'(?m)^## 지문\s*$', doc).start(); b = re.search(r'(?m)^## 정답', doc).start(); top, rest = doc[a:b], doc[b:]
    for old, new in dels:
        if not old or old not in top: return None, f'지울 원문을 판에서 글자 그대로 찾지 못함: "{old[:60]}"'
        top = top.replace(old, new, 1)
    top = re.sub(r'(?<=\S) {2,}(?=\S)', ' ', top); top = re.sub(r'(?m)(?<=[^ ]) $', '', top); top = re.sub(r'\n{3,}', '\n\n', top)
    X = CI[o - 1]; lines = top.split('\n'); hit = [i for i, l in enumerate(lines) if re.match(r'^(>\s*)?' + X, l)]
    if len(hit) != 1: return None, f'선지 {X} 줄을 하나로 찾지 못함'
    tail = '  ' if lines[hit[0]].endswith('  ') else ''; lines[hit[0]] = f'{X} {opt}{tail}'; top = '\n'.join(lines)
    if expl:   # '## 해설' 절의 나머지 선지 표(3칸) 줄, 그 앞(분해표 등)의 '| X | **적절.** …|' 2칸 판정 줄만 바꾼다
        h = re.search(r'(?m)^## 해설\s*$', rest); pre, post = (rest[:h.start()], rest[h.start():]) if h else (rest, '')
        post = re.sub(r'(?m)^\|\s*' + X + r'\s*\|\s*([^|\n]*?)\s*\|[^|\n]*\|[ \t]*$', lambda m: f'| {X} | {m.group(1)} | {expl} |', post)
        pre = re.sub(r'(?m)^\|\s*' + X + r'\s*\|\s*\*\*(적절|부적절)\.\*\*[^|\n]*\|[ \t]*$', lambda m: f'| {X} | **{tr}.** {expl} |', pre); rest = pre + post
    return top + rest, ''
def blind1(doc, tag):
    """블라인드 풀이 한 번(codex). 정답 그대로면 (True, 번호)."""
    sheet = '## 지문\n\n' + sec(doc, '## 지문') + '\n\n## 문항\n\n' + sec(doc, '## 문항') + '\n'; ans = answer_no(doc)
    HEAD = '작업 폴더의 SHEET.md(지문과 〈보기〉 문항)를 보고 아래 검사를 한다. 문항을 고치지 마라. 이 폴더의 파일 말고 다른 파일은 열지 말고 인터넷·API도 쓰지 마라. 쉬운 말로 한국어로 써라.\n\n'
    SOLVE = f'선지마다 \'적절/부적절/판정 불가\' + 근거 구절(지문·〈보기〉에서 그대로 인용). 이 문항의 발문은 ' + ('\'가장 적절한 것\'' if POS else '\'적절하지 않은 것\'') + f'을 묻는다. 통과 = {GOOD} 하나 + 나머지 넷 모두 {BAD}(판정 불가 하나라도 있으면 실패).'
    LINE = f'\n맨 마지막 줄은 아래 형식 그대로 적어라(코드가 읽는다): `판정=통과 ; 번호=③` 꼴. 판정은 통과 또는 실패, 번호는 네가 {GOOD}로 고른 선지(하나로 고를 수 없으면 `번호=없음`).'
    a = codex(HEAD + '[검사 1 독립 풀이]\n' + SOLVE + LINE, {'SHEET.md': sheet}, f'jt16d{PAN}{tag}.')
    m = re.findall(r'판정\s*=\s*(통과|실패)\s*;\s*번호\s*=\s*([①②③④⑤]|[1-5]|없음)', a)
    if not m: return a, False, '?'
    v, n_ = m[-1]; ok = n_ in (CI[ans - 1], str(ans)); return a, ok, f'{v} {n_}'

def quick(r, o, doc, why, ans, comp):
    """선지 o 즉석 재생성(최대 2번). 성공하면 (새 판, 기록), 실패하면 (None, 기록)."""
    X = CI[o - 1]; tr = truth(o, ans); prevfail = ''; recs = []
    for k in (1, 2):
        q = f'quick{r}-{o}-{k}'; qc = f'quickc{r}-{o}-{k}'
        pr = fill(NP['QQ'], OPT=X, REASON=why, TRUTH=tr, ANS=CI[ans - 1], COMP=CI[comp - 1]) + f'\n\n[판]\n{doc}\n' + (f'\n[이전 시도와 실패 까닭]\n{prevfail}\n' if prevfail else '')
        api(q, pr, 0.08, f'{q}.md'); qt = rd(f'{q}.md')
        try: opt, dels, expl = parse_quick(qt)
        except ValueError as e: halt(f'즉석 재생성 출력 꼴 어긋남 {q}: {e}')
        api(qc, fill(NP['QQC'], OPT=X, ANS=CI[ans - 1], COMP=CI[comp - 1]) + f'\n\n[판]\n{doc}\n\n[새 선지]\n{qt}\n', 0.05, f'{qc}.md'); ct = rd(f'{qc}.md')
        cm = re.findall(r'결론\s*[:：]\s*\**\s*(통과|다시)', ct)
        if not cm: halt(f'즉석 점검 결론 줄 없음 {qc}')
        rec = {'k': k, 'new': opt, 'dels': dels, 'expl': expl, 'check': cm[-1]}
        if cm[-1] == '다시':
            fails = [l.strip() for l in ct.split('\n') if re.match(r'\s*\d\.\s*\**\s*실패', l)]
            rec['fail'] = '간단 점검 다시: ' + ' / '.join(fails)[:600]
        else:
            nd, err = apply_quick(doc, o, opt, dels, expl, tr)
            if nd is None: rec['fail'] = '적용 실패: ' + err
            else:
                v = validate(nd, doc)
                if v: rec['fail'] = '적용 뒤 형식 어긋남: ' + v
                else:
                    bf = f'qblind{r}-{o}-{k}.md'
                    if not ex(bf):
                        a, ok, got = blind1(nd, f'q{r}{o}{k}'); wr(bf, a.strip() + f'\n\n<!-- 정답 그대로: {ok} ({got}) -->\n'); log(f'즉석 {X} {k}회 블라인드: {ok} ({got})')
                    bt = rd(bf); ok = '정답 그대로: True' in bt; got = re.search(r'\((.*?)\) -->', bt).group(1); rec['blind'] = got
                    if ok: wr(f'qdoc{r}-{o}-{k}.md', nd); rec['ok'] = True; recs.append(rec); log(f'즉석 재생성 {X} {k}회 통과:', opt[:80]); return nd, recs
                    rec['fail'] = f'블라인드 풀이 답이 바뀜({got})'
        log(f'즉석 재생성 {X} {k}회 실패:', rec['fail'][:160]); recs.append(rec)
        prevfail += f'- {k}회째 새 선지: {opt}\n  실패 까닭: {rec["fail"]}\n'
    return None, recs

# ── 회차 ──
def run():
    src_in = rd('in0.md'); res = {'pan': PAN, 'input': INFILE, 'jt': JT}
    base_fix, base_ex = baseline(); res['baseline'] = base_fix; res['baseline_excluded'] = base_ex; log('원본 기준선 2/3 핵심', base_fix)
    docs = {0: src_in}; sheets = {0: sheet_text(src_in)}
    ans = answer_no(src_in); comp = comp_no(src_in)
    finds = find3(P, 1, sheets[0], PAN); sp, fix = cluster(P, 1, finds, sheets[0], PAN)
    spots = {1: sp}; fixes = {1: fix}; counts = [len(fix)]; res['first'] = len(fix)
    decoys, design = [], []; rinfo = []; judges = []; solves = []; prev_intent = prev_judge = ''
    log('처음 2/3 핵심', len(fix))
    n = 0; stop_after = False
    while fixes[n + 1] and n < 2 and not stop_after:
        r = n + 1
        if r > MAXR: res.update(rounds=n, counts=counts, status=f'--max-round {MAXR} 에서 멈춤', rinfo=rinfo, decoys=decoys, design=design); return res
        fx = fixes[r]; cur = docs[n]; info = {'round': r, 'fix': len(fx), 'excluded': fixes.get(f'ex{r}', 0)}
        # b) 가르기
        tf = f'triage{r}.md'
        pr = fill(NP['QT'], ANS=CI[ans - 1], COMP=CI[comp - 1]) + f'\n\n[판]\n{cur}\n\n[원본 시험지]\n{ORIG}\n\n[설계도 H절]\n{BPH}\n\n[고칠 곳]\n{fix_text(fx)}\n'
        api(f'triage{r}', pr, 0.06, tf)
        try: rows = parse_triage(rd(tf), len(fx))
        except ValueError as e:
            log('가르기 표 읽기 실패, 한 번 다시:', e); os.rename(f'{P}/{tf}', f'{P}/triage{r}-fmt1.md')
            api(f'triage{r}b', pr + f'\n(앞 출력은 표를 읽을 수 없었다: {e}. 고칠 곳 P1~P{len(fx)} 모두를 표 한 줄씩, 번호 칸에 P번호를 적어 낸다.)\n', 0.06, tf)
            try: rows = parse_triage(rd(tf), len(fx))
            except ValueError as e2: halt(f'가르기 표 형식 실패 {r}: {e2}')
        kinds = {'decoy': 0, 'design': 0, 'other': 0, 'expr': 0}; expr = []; others = {}
        for s, row in zip(fx, rows):
            kd = row['kind']
            if kd == 'other':
                os_ = [o for o in row['opts'] if o not in (ans, comp)]
                if not os_: kd = 'design'; row['note'] = '다른 선지 설계로 갈렸으나 걸린 선지가 정답·경쟁뿐이라 설계로'
                else:
                    for o in os_: others.setdefault(o, []).append(row['why'])
            kinds[kd] += 1; row['final'] = kd
            if kd == 'decoy': decoys.append({'round': r, 'quote': s['quote'], 'k': s['k'], 'opts': row['opts'], 'orig': row['orig'], 'why': row['why']})
            elif kd == 'design': design.append({'round': r, 'from': '가르기', 'quote': s['quote'], 'k': s['k'], 'opts': row['opts'], 'why': row['why'] + (' / ' + row['note'] if row.get('note') else '')})
            elif kd == 'expr': expr.append(s)
        info['triage'] = kinds; log(f'{r}회 가르기:', kinds)
        # c) 즉석 재생성
        qres = {}
        for o in sorted(others):
            nd, recs = quick(r, o, cur, ' / '.join(others[o]), ans, comp); qres[CI[o - 1]] = recs
            if nd: cur = nd
            else:
                q = [s['quote'] for s, row in zip(fx, rows) if row['final'] == 'other' and o in row['opts']]
                design.append({'round': r, 'from': '즉석 재생성 두 번 실패', 'quote': ' / '.join(q), 'opts': [o], 'why': ' | '.join(x.get('fail', '') for x in recs)})
        info['quick'] = {k: ('성공 ' + str(v[-1]['k']) + '회째' if v and v[-1].get('ok') else '설계로') for k, v in qres.items()}; info['quick_detail'] = qres
        if qres: wr(f'q{r}doc.md', cur)
        # d~f) 표현 곳: 전체 의도 → 설계도 → 검사 → 다시 쓰기
        newdoc = None; bp_fail = False
        if expr:
            extra = (f'\n[지난 회 전체 의도]\n{prev_intent}\n\n[지난 회 판정(해결된 곳은 되살리지 말 것)]\n{prev_judge}\n') if r > 1 else ''
            mat = f'\n\n[판]\n{cur}\n\n[원본 시험지]\n{ORIG}\n\n[설계도 H절]\n{BPH}\n\n[반복 문제]\n{fix_text(fx)}\n{extra}\n[가르기]\n{rd(tf)}\n'
            api(f'intent{r}', RWQ_['QI-g'] + '\n' + NP['R-round'] + mat, 0.12, f'intent{r}.md'); intent = rd(f'intent{r}.md')
            allsp = f'\n[전체 걸린 곳 목록]\n{rd(f"spots{r}.md")}\n'
            bpok = None; bpc_prev = ''
            for t in (1, 2):
                api(f'bp{r}-{t}', NP['QB'] + mat + f'\n[전체 의도]\n{intent}\n' + allsp + (f'\n[설계도 검사]\n{bpc_prev}\n' if bpc_prev else ''), 0.15, f'bp{r}-{t}.md')
                api(f'bpc{r}-{t}', fill(NP['QBC'], ANS=CI[ans - 1], COMP=CI[comp - 1]) + f'\n\n[판]\n{cur}\n\n[설계도]\n{rd(f"bp{r}-{t}.md")}\n\n[가르기]\n{rd(tf)}\n\n[반복 문제]\n{fix_text(fx)}\n' + allsp, 0.08, f'bpc{r}-{t}.md')
                bpc_prev = rd(f'bpc{r}-{t}.md'); cm = re.findall(r'결론\s*[:：]\s*\**\s*`?\s*(통과|다시)', bpc_prev)
                if not cm: halt(f'설계도 검사 결론 줄 없음 bpc{r}-{t}')
                log(f'설계도 검사 {r}-{t}:', cm[-1])
                if cm[-1] == '통과': bpok = t; break
            info['bp'] = bpok or '통과 못 함'
            if bpok:
                bp = rd(f'bp{r}-{bpok}.md')
                pw = RWQ_['QW-g'] + '\n' + NP['R-round'] + '\n' + NP['R-write'] + mat + f'\n[전체 의도]\n{intent}\n\n[설계도]\n{bp}\n'
                api(f'rewrite{r}', pw, 0.22, f'rewrite{r}.md')
                newdoc = cut_rewrite(rd(f'rewrite{r}.md')); why = validate(newdoc, cur) if newdoc else '## 지문 없음'
                if why:
                    log('다시 쓰기 형식 어긋남, 한 번 다시:', why); os.rename(f'{P}/rewrite{r}.md', f'{P}/rewrite{r}-fmt1.md')
                    api(f'rewrite{r}b', pw + f'\n(앞 출력은 형식이 어긋났다: {why}. 출력 1의 고친 판 전체를 \'## 지문\'부터 \'## 해설\'까지 그대로 낸다.)\n', 0.22, f'rewrite{r}.md')
                    newdoc = cut_rewrite(rd(f'rewrite{r}.md')); why = validate(newdoc, cur) if newdoc else '## 지문 없음'
                    if why: halt(f'다시 쓰기 {r} 형식 실패: {why}')
                prev_intent = intent
            else:
                bp_fail = True; stop_after = True; log(f'{r}회 설계도 통과 못 함 — 이 회차 다시 쓰지 않고 판 끝')
        else: info['bp'] = '-'
        final_r = newdoc or (cur if qres and cur != docs[n] else None)
        if final_r is None:
            info['note'] = '이 회차에 바뀐 것 없음' + (' (설계도 통과 못 함)' if bp_fail else ' (모두 미끼/설계로)'); rinfo.append(info); log(info['note'])
            res['stopped_round'] = r; break
        n = r; wr(f'doc{n}.md', final_r); docs[n] = final_r; sheets[n] = sheet_text(final_r)
        # g) 다시 평가
        finds = find3(P, n + 1, sheets[n], PAN); sp2, fix2 = cluster(P, n + 1, finds, sheets[n], PAN); spots[n + 1] = sp2
        rec = decoys + design; keep = []; exn = []
        for s in fix2:
            hit = [x for x in rec if x['quote'] and overlap(s['quote'], x['quote'])]
            (exn if hit else keep).append(s)
        fixes[n + 1] = keep; fixes[f'ex{n + 1}'] = len(exn); counts.append(len(keep)); info['after'] = len(keep); info['after_raw'] = len(fix2); info['after_excluded'] = [s['quote'][:120] for s in exn]
        log(f'{n}회 뒤 2/3 핵심', len(fix2), '→ 미끼·설계로 뺀 뒤', len(keep))
        tg = [s for s, row in zip(fx, rows) if row['final'] in ('other', 'expr')]
        jf = f'judge{n}.md'
        if tg and not ex(jf):
            pj = RWQ_['QJ'] + NOFILE + f'\n[걸린 곳(처음 지적)]\n{fix_text(tg)}\n\n[고치기 전 시험지]\n{sheets[n - 1]}\n\n[고친 뒤 시험지]\n{sheets[n]}\n'
            wr(jf, codex(pj, {}, f'jt16d{PAN}j{n}.').strip() + '\n'); log(f'판정 {n} 끝')
        if ex(jf):
            jl = [l for l in rd(jf).replace('*', '').split('\n') if l.strip()][-1]; m = re.search(r'해결\s*(\d+)\s*개\s*/\s*일부\s*(\d+)\s*개\s*/\s*안\s*됨\s*(\d+)\s*개\s*/\s*나빠짐\s*(\d+)\s*개', jl)
            judges.append([int(x) for x in m.groups()] if m else None); prev_judge = rd(jf)
        else: judges.append(None)
        info['judge'] = judges[-1]
        to_ws(f'd16-{n}.md', final_r); wspy('check.py', f'd16-{n}.md', f'solve-d16-{n}.md', 'solve2'); k = json.loads(rd(f'solve-d16-{n}.json', WP)); solves.append([bool(k['s1']), bool(k['s2'])])
        shutil.copy(f'{WP}/solve-d16-{n}.md', f'{P}/solve{n}.md'); shutil.copy(f'{WP}/solve-d16-{n}.json', f'{P}/solve{n}.json'); log(f'블라인드 풀이 {n}: {solves[-1]}')
        info['blind'] = solves[-1]; rinfo.append(info)
        wr('path-rounds.json', json.dumps(rinfo, ensure_ascii=False, indent=1) + '\n')
    last = fixes.get(n + 1, [])
    res.update(rounds=n, counts=counts, judges=judges, solves=solves, rinfo=rinfo, decoys=decoys, design=design)
    res['remaining'] = [s['quote'] for s in last]
    res['status'] = ('설계도 통과 못 함' if stop_after else '0' if not last else f'남은 곳 {len(last)}') if n >= 1 else (rinfo[-1].get('note', '') if rinfo else '처음부터 0')
    return res

def finish(res):
    n = res.get('rounds', 0)
    if n >= 1 and ex(f'doc{n}.md'):
        doc = rd(f'doc{n}.md'); to_ws('d16final.md', doc)
        res.update(passcheck(doc, n))
        if res['pass_ok']: wr('final.md', doc); res['final_source'] = f'doc{n}'
        else: wr('final.md', rd('in0.md')); res['final_source'] = 'input(다시 쓴 판 탈락)'
    else: wr('final.md', rd('in0.md')); res['final_source'] = 'input'
    led = [json.loads(l) for l in open(f'{OUT}/cost-ledger.jsonl', encoding='utf8') if l.strip()] if os.path.exists(f'{OUT}/cost-ledger.jsonl') else []
    res['cost'] = round(sum(r['costUSD'] for r in led if r['pan'] == PAN), 3)
    lines = [f'{PAN}: 고칠 곳 ' + ' → '.join(str(x) for x in res.get('counts', [res.get('first')])) + f' (원본 기준선 {res["baseline"]})']
    for i in res.get('rinfo', []):
        t = i.get('triage', {})
        lines.append(f'- {i["round"]}회: 고칠 곳 {i["fix"]}' + (f'(미끼·설계로 뺀 것 {i["excluded"]})' if i.get('excluded') else '') + f' | 가르기 미끼 {t.get("decoy", 0)}/정답·경쟁 {t.get("design", 0)}/다른 선지 {t.get("other", 0)}/표현 {t.get("expr", 0)}'
                     + f' | 즉석 {i.get("quick") or "-"} | 설계도 {i.get("bp")}' + (f' | 다시 평가 2/3 핵심 {i["after_raw"]}(뺀 뒤 {i["after"]})' if 'after' in i else '') + (f' | QJ {i.get("judge")}' if 'after' in i else '')
                     + (f' | 블라인드 {i.get("blind")}' if 'blind' in i else '') + (f' | {i["note"]}' if i.get('note') else ''))
    lines.append(f'- 판 통과: {res.get("pass_line", "-")} | 최종 {res["final_source"]} | 비용 ${res["cost"]}')
    res['path'] = '\n'.join(lines); wr('path.txt', res['path'] + '\n'); wr('result.json', json.dumps(res, ensure_ascii=False, indent=1) + '\n'); log('끝:', lines[0], '| 판 통과', res.get('pass_ok'), '| 비용', res['cost'])

def passcheck(doc, n):
    """V5 판 통과 점검을 그 판이 처음 통과할 때 쓴 스크립트 그대로(작업 사본) 다시 돌린다(jt16c 그대로, 파일 이름만 -d16)."""
    S = '-d16'; gd = f'{WSJ}/{G}'; RULE = json.load(open(f'{gd}/gate-rules.json', encoding='utf8')); ext = JT != 'jt13'
    USE76, USE77, USE711 = RULE['use76'], RULE['use77'], RULE.get('use711', True); USE712, USE714 = RULE.get('use712', True), RULE.get('use714', True)
    USE712P = RULE['use712p'] if 'use712p' in RULE else not (os.path.exists(f'{gd}/orig-marks-jt14b.txt') and '지문 기호 반복' in open(f'{gd}/orig-marks-jt14b.txt', encoding='utf8').read())
    d = 'd16final.md'; wsr = lambda f: rd(f, WP)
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
        if S in f or f.startswith(('solve-d16', 'd16')): shutil.copy(f'{WP}/{f}', f'{P}/passcheck/{f}')
    ok = all(p.values()); line = ' / '.join(f'{x} {"통과" if v else "불통과"}' for x, v in sorted(p.items())) + f' / 7-8 {dep}(신호) / 7-3 틀림 {k["틀림"]} 확인못함 {k["확인못함"]} 과장 {k["과장"]}'
    wr('passcheck.txt', line + '\n'); log('판 통과 다시:', line)
    return {'pass_ok': ok, 'pass_detail': p, 'pass_line': line}

if __name__ == '__main__':
    res = run()
    if res.get('status', '').startswith('--max-round'): wr('partial.json', json.dumps(res, ensure_ascii=False, indent=1) + '\n'); log('부분 실행 끝:', res['status'])
    else: finish(res)
