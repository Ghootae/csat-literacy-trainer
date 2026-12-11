# jt22 끝 단계(jt21/end/end.py 복사, OUT 만 jt22) ← jt21 끝 단계 (2026-12-09 밤, 웹 작성): jt20/run.py 를 일반화. 절차 PROCEDURE-twin-v5.md 21절.
#   찾기 QR3d ×3 → 묶기 GRP → 2/3 이상만 고치기 FIX3 → 다시 찾기, 최대 2회 + 선지별 정오 점검(21-3, tools/option_check.py).
# 사용(저장소 루트): python3 -u docs/experiments/set-pattern-2026-11-18/jt21/end/end.py <판> <회 a|b>   (DRY=1 이면 첫 호출 앞에서 멈춤)
#   스크립트·호출기·장부: $OUT/end/. 입력: $OUT/<판>/in0.md(1차 채택본, ## 지문 ~ ## 해설), $OUT/<기출>/orig-sheet.md, $OUT/<판>/BPH.txt. 출력: $OUT/end-<회>/<판>/.
#   같은 입력을 회 a·b 로 두 번 돌려 끝 단계가 한결같은지 본다. 있는 산출물은 건너뛴다(이어 돌리기).
import os, re, sys, json, subprocess, time
from concurrent.futures import ThreadPoolExecutor
SP = 'docs/experiments/set-pattern-2026-11-18'; OUT = f'{SP}/jt22'; TG = 'docs/handoffs/strategy/twin-gen'; PR = f'{TG}/jt20/prompts'
sys.path.insert(0, f'{SP}/tools'); import option_check as OC
PAN = sys.argv[1]; TAG = sys.argv[2]; assert TAG in ('a', 'b'), '회는 a 또는 b'; MAXR = 2; CI = '①②③④⑤'
E = f'{OUT}/end-{TAG}'; P = f'{E}/{PAN}'; os.makedirs(P, exist_ok=True); KEYPAN = f'{PAN}-{TAG}'
rd = lambda f: open(f, encoding='utf8').read()
ex = lambda f: os.path.exists(f'{P}/{f}')
def wr(f, t): open(f'{P}/{f}', 'w', encoding='utf8').write(t)
def log(*a):
    s = f'{time.strftime("%H:%M:%S")} [{PAN}] ' + ' '.join(str(x) for x in a); print(s, flush=True); open(f'{P}/run.log', 'a', encoding='utf8').write(s + '\n')
def halt(why, code=1): wr('STOP.txt', why + '\n'); log('멈춤:', why); sys.exit(code)
def path(line): open(f'{P}/path.txt', 'a', encoding='utf8').write(line + '\n'); log(line)

# ── 자료 ──
G = PAN.split('-')[0]; INFILE = f'{OUT}/{PAN}/in0.md'
IN0 = rd(INFILE)
ORIG = rd(f'{OUT}/{G}/orig-sheet.md').strip(); H = rd(f'{OUT}/{PAN}/BPH.txt').strip()
assert ORIG and H and '## 지문' in IN0, '입력 자르기 실패'
Q = {k: rd(f'{PR}/{k}.md').strip() for k in ('QR3d', 'GRP', 'FIX3')}
def board(t):
    m = re.search(r'(?m)^## 지문\s*$', t); assert m, '## 지문 없음'; return t[m.start():].strip() + '\n'
def sheet(t):
    s = board(t); m = re.search(r'(?m)^## 정답', s); s = s[:m.start()] if m else s
    return re.sub(r'(?m)^\[\d+문단\]\s*', '', s).strip() + '\n'
def answer_no(t):
    m = re.search(r'(?m)^## 정답\s*$', t); s = t[m.end():] if m else ''
    d = re.search(r'[①②③④⑤]', s); return CI.index(d.group(0)) + 1 if d else None
def validate(new, old):
    for h in ('## 지문', '## 문항', '## 정답') + (('## 해설',) if re.search(r'(?m)^## 해설\s*$', old) else ()):
        if not re.search(r'(?m)^' + h + r'\s*$', new): return h + ' 없음'
    q = re.search(r'(?ms)^## 문항\s*$(.*?)^## 정답', new)
    if not q or any(c not in q.group(1) for c in CI): return '선지 다섯 개가 다 있지 않음'
    if answer_no(new) != answer_no(old): return f'정답 번호가 바뀜 {answer_no(old)} → {answer_no(new)}'
    return ''

# ── 솔 호출 ──
def api(name, prompt, est):
    out = f'{name}.md'
    if ex(out): return rd(f'{P}/{out}')
    wr(f'{name}-prompt.md', prompt)
    if os.environ.get('DRY'): halt(f'DRY: {name} 호출 앞에서 멈춤', 9)
    r = subprocess.run(['node', f'{OUT}/end/rwcall.mjs'], env=dict(os.environ, PAN=KEYPAN, NAME=name, EST=str(est), PROMPT=f'{P}/{name}-prompt.md', OUTFILE=f'{P}/{out}'), capture_output=True, text=True)
    log((r.stdout.strip().split('\n') or [''])[-1][:200])
    if r.returncode == 3: halt('장부 멈춤선: ' + r.stdout.strip()[-120:], 3)
    if r.returncode == 5: halt('판당 상한: ' + r.stdout.strip()[-120:], 5)
    if r.returncode: halt(f'{name} 호출 rc={r.returncode} {r.stdout.strip()[-150:]} {r.stderr[-200:]}', 2)
    return rd(f'{P}/{out}')

# ── 찾기 세 번 + 묶기 ──
def find3(r, sh):
    pr = Q['QR3d'] + '\n\n[시험지]\n' + sh
    if os.environ.get('DRY') and not ex(f'find{r}-a.md'): api(f'find{r}-a', pr, 0.08)
    return list(ThreadPoolExecutor(3).map(lambda x: api(f'find{r}-{x}', pr, 0.08), 'abc'))
def answers(finds):
    out = []
    for f in finds:
        m = re.findall(r'답\s*[:：]\s*\**\s*([1-5①②③④⑤])', f)
        out.append((CI.index(m[-1]) + 1 if m[-1] in CI else int(m[-1])) if m else None)
    return out
def parse_grp(t):
    blocks = re.split(r'(?m)^#{2,4}\s*S\d+[^\n]*\n', t)[1:]; out = []
    for b in blocks:
        b = re.split(r'(?m)^##\s*C 기록 겹침', b)[0]
        k = re.search(r'횟수\s*[:：]\s*\**\s*(\d)\s*/\s*3', b)
        if not k: raise ValueError('횟수 줄 없음')
        g = lambda key: (re.search(key + r'\s*[:：]\s*([^\n]+)', b) or [None, ''])[1].strip()
        out.append({'k': int(k.group(1)), 'quote': g('인용'), 'where': g('자리'), 'kind': g('종류'), 'body': b.strip()})
    m = re.findall(r'고칠 곳\s*[:：]\s*\**\s*(\d+)\s*개', t)
    if not blocks and not (m and int(m[-1]) == 0): raise ValueError('묶음 비어 있음')
    return out
def group(r, finds, sh):
    pr = Q['GRP'] + '\n\n' + '\n\n'.join(f'[읽기 {x}]\n{f}' for x, f in zip('ABC', finds)) + '\n\n[시험지]\n' + sh
    for t in range(2):
        name = f'grp{r}' if t == 0 else f'grp{r}-retry'
        try: return parse_grp(api(name, pr, 0.04))
        except ValueError as e:
            if t: halt(f'묶기 형식 실패 {r}: {e}')
            log('묶기 형식 어긋남, 한 번 더:', e)
def fix_text(fix):
    out = []
    for i, s in enumerate(fix, 1):
        body = '\n'.join(l for l in s['body'].split('\n') if not re.match(r'\s*-?\s*(횟수|확신)', l))
        out.append(f'P{i} (세 번 중 {s["k"]}번, {s["kind"]})\n{body}')
    return '\n\n'.join(out)

# ── 선지별 정오 점검 (21-3) ──
def optcheck(r, finds, base):
    fl, mm = OC.flags(cur, finds, base)
    s = ' '.join(f"{CI[i-1]}{b}/3" for i, (b, _) in mm.items() if b) or '어긋남 없음'
    miss = sum(m for _, m in mm.values())
    path(f'{r}회차 선지별 정오: {s}' + (f' (못 읽은 판정 {miss}개)' if miss else '') + (f' → 새로 흔들린 선지 {[CI[i-1] for i in fl]}' if fl else ''))
    return fl, mm

# ── 본 흐름 ──
cur = board(IN0); summary = {'pan': PAN, 'tag': TAG, 'rounds': []}
sh = sheet(cur); finds = find3(0, sh); sp = group(0, finds, sh); fix = [s for s in sp if s['k'] >= 2]
_, base = optcheck(0, finds, None)
summary['rounds'].append({'r': 0, 'answers': answers(finds), 'spots': [(s['k'], s['where'], s['quote'][:80]) for s in sp], 'option_mismatch': {CI[i-1]: b for i, (b, _) in base.items()}})
path(f'0회차(고치기 전): 정답 {answer_no(cur)}, 읽기 답 {answers(finds)}, 걸린 곳 {len(sp)}(2/3 이상 {len(fix)}): ' + '; '.join(f"{s['where']} {s['k']}/3" for s in sp))
flags_left = []
for r in range(1, MAXR + 1):
    if not fix: path(f'{r}회차: 고칠 곳 0 → 끝'); break
    pr = Q['FIX3'] + '\n\n[고칠 곳]\n' + fix_text(fix) + '\n\n[판]\n' + cur + '\n[원본 시험지]\n' + ORIG + '\n\n[원본 설계 H절]\n' + H + '\n'
    new = None
    for t in range(2):
        out = api(f'fix{r}' if t == 0 else f'fix{r}-retry', pr if t == 0 else pr + f'\n\n[이전 시도 실패 까닭]\n{why}\n', 0.25)
        m = re.search(r'(?m)^##\s*고친 판\s*$', out)
        cand = out[m.end():] if m else ''
        cand = re.split(r'(?m)^##\s*바뀐 곳\s*$', cand)[0]
        why = validate(board(cand), cur) if '## 지문' in cand else '## 고친 판 아래 ## 지문 없음'
        if not why: new = board(cand); break
        log(f'고친 판 검사 실패({t + 1}): {why}')
    if new is None: path(f'{r}회차: 고친 판이 검사를 두 번 통과 못 함 → 고치기 전 판 유지, 끝'); break
    if re.sub(r'\s+', '', sheet(new)) == re.sub(r'\s+', '', sheet(cur)): path(f'{r}회차: 고친 판의 지문·문항이 그대로(고치지 않음) → 끝'); break
    wr(f'board{r}.md', new); cur = new
    sh = sheet(cur); finds = find3(r, sh); sp = group(r, finds, sh); fix = [s for s in sp if s['k'] >= 2]
    fl, mm = optcheck(r, finds, base)
    for i in fl:
        if not any(s['where'] == f'선지 {CI[i-1]}' for s in fix): fix.append(OC.spot(i, mm[i][0], 3, cur))
    flags_left = fl
    summary['rounds'].append({'r': r, 'answers': answers(finds), 'spots': [(s['k'], s['where'], s['quote'][:80]) for s in sp], 'option_mismatch': {CI[i-1]: b for i, (b, _) in mm.items()}, 'option_flags': [CI[i-1] for i in fl]})
    path(f'{r}회차 고친 뒤: 읽기 답 {answers(finds)}, 걸린 곳 {len(sp)}(2/3 이상 {len(fix)}): ' + '; '.join(f"{s['where']} {s['k']}/3" for s in sp))
    if r == MAXR and fix: path(f'{r}회차 뒤에도 고칠 곳 {len(fix)} 남음(최대 2회) → 끝, 사람 판정 때 먼저 볼 것')
summary['option_flags_left'] = [CI[i-1] for i in flags_left] if fix else []
wr('final.md', cur); wr('summary.json', json.dumps(summary, ensure_ascii=False, indent=1)); log('끝')
