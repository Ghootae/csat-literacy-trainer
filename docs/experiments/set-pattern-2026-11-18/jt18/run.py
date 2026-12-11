# jt18 (2026-12-09 밤 10시, 웹 작성): jt17/run.py 복사. 찾기 QR3b → QR3c(점검표에 ④ 상황이 그럴 법한가 칸), 고치기 FIX → FIX2(확인 (c) 고친 장면이 그럴 법한가).
#   찾기만 모드 추가: python3 -u $OUT/run.py find <이름> <판 파일>  → $OUT/<이름>/find0-a·b·c, grp0, path.txt
# (아래는 jt17 설명) 새 찾기(QR3b, 절차 20절) + 19절 고치기를 API(솔)로.
# 흐름(판 하나): 찾기 0회차 ×3 → 묶기 → 2/3 이상이면 고치기 → 고친 판 찾기 ×3 → 묶기 → (남으면 한 번 더, 최대 2회).
# 모든 호출 = 솔(rwcall.mjs, 장부 이 폴더, 상한 $2.5). 묶기도 솔(약 $0.03)로 해 codex 작업 사본에 기대지 않는다.
# 사용(저장소 루트): python3 -u docs/experiments/set-pattern-2026-11-18/jt17/run.py GM7-v1c   (DRY=1 이면 첫 호출 앞에서 멈춤)
# 있는 산출물은 건너뛴다(이어 돌리기).
import os, re, sys, json, subprocess, time
from concurrent.futures import ThreadPoolExecutor
SP = 'docs/experiments/set-pattern-2026-11-18'; OUT = f'{SP}/jt18'; TG = 'docs/handoffs/strategy/twin-gen'; PR = f'{TG}/jt18/prompts'
FINDONLY = sys.argv[1] == 'find'; PAN = sys.argv[2] if FINDONLY else sys.argv[1]; MAXR = 2; CI = '①②③④⑤'
P = f'{OUT}/{PAN}'; os.makedirs(P, exist_ok=True)
rd = lambda f: open(f, encoding='utf8').read()
ex = lambda f: os.path.exists(f'{P}/{f}')
def wr(f, t): open(f'{P}/{f}', 'w', encoding='utf8').write(t)
def log(*a):
    s = f'{time.strftime("%H:%M:%S")} [{PAN}] ' + ' '.join(str(x) for x in a); print(s, flush=True); open(f'{P}/run.log', 'a', encoding='utf8').write(s + '\n')
def halt(why, code=1): wr('STOP.txt', why + '\n'); log('멈춤:', why); sys.exit(code)
def path(line): open(f'{P}/path.txt', 'a', encoding='utf8').write(line + '\n'); log(line)

# ── 자료 ──
IN0 = rd(sys.argv[3] if FINDONLY else f'{SP}/jt16d/{PAN}/in0.md'); BP = '' if FINDONLY else rd(f'{SP}/jt16d/{PAN}/bp1-1-prompt.md')
def between(t, a, b):   # 줄 머리에 홀로 선 [a] ~ [b] 사이
    m = re.search(r'(?m)^' + re.escape(a) + r'\s*$', t); n = re.search(r'(?m)^' + re.escape(b) + r'\s*$', t[m.end():])
    return t[m.end():m.end() + n.start()].strip()
if not FINDONLY:
  ORIG = between(BP, '[원본 시험지]', '[설계도 H절]'); H = between(BP, '[설계도 H절]', '[반복 문제]')
  assert ORIG.startswith('## 지문') and H.startswith('## H'), '원본 시험지·H절 자르기 실패'
Q = {k: rd(f'{PR}/{k}.md').strip() for k in ('QR3c', 'GRP', 'FIX2')}
def board(t):
    m = re.search(r'(?m)^## 지문\s*$', t); assert m, '## 지문 없음'; return t[m.start():].strip() + '\n'
def sheet(t):
    s = board(t); m = re.search(r'(?m)^## 정답', s); s = s[:m.start()] if m else s
    return re.sub(r'(?m)^\[\d+문단\]\s*', '', s).strip() + '\n'
def answer_no(t):
    m = re.search(r'(?m)^## 정답\s*$', t); s = t[m.end():] if m else ''
    d = re.search(r'[①②③④⑤]', s); return CI.index(d.group(0)) + 1 if d else None
def validate(new, old):
    for h in ('## 지문', '## 문항', '## 정답', '## 해설'):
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
    r = subprocess.run(['node', f'{OUT}/rwcall.mjs'], env=dict(os.environ, PAN=PAN, NAME=name, EST=str(est), PROMPT=f'{P}/{name}-prompt.md', OUTFILE=f'{P}/{out}'), capture_output=True, text=True)
    log((r.stdout.strip().split('\n') or [''])[-1][:200])
    if r.returncode == 3: halt('장부 멈춤선: ' + r.stdout.strip()[-120:], 3)
    if r.returncode == 5: halt('판당 상한: ' + r.stdout.strip()[-120:], 5)
    if r.returncode: halt(f'{name} 호출 rc={r.returncode} {r.stdout.strip()[-150:]} {r.stderr[-200:]}', 2)
    return rd(f'{P}/{out}')

# ── 찾기 세 번 + 묶기 ──
def find3(r, sh):
    pr = Q['QR3c'] + '\n\n[시험지]\n' + sh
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

# ── 본 흐름 ──
cur = board(IN0); summary = {'pan': PAN, 'rounds': []}
sh = sheet(cur); finds = find3(0, sh); sp = group(0, finds, sh); fix = [s for s in sp if s['k'] >= 2]
summary['rounds'].append({'r': 0, 'answers': answers(finds), 'spots': [(s['k'], s['where'], s['quote'][:80]) for s in sp]})
path(f'0회차(고치기 전): 정답 {answer_no(cur)}, 읽기 답 {answers(finds)}, 걸린 곳 {len(sp)}(2/3 이상 {len(fix)}): ' + '; '.join(f"{s['where']} {s['k']}/3" for s in sp))
if FINDONLY:
    wr('summary.json', json.dumps(summary, ensure_ascii=False, indent=1)); log('끝(찾기만)'); sys.exit(0)
for r in range(1, MAXR + 1):
    if not fix: path(f'{r}회차: 고칠 곳 0 → 끝'); break
    pr = Q['FIX2'] + '\n\n[고칠 곳]\n' + fix_text(fix) + '\n\n[판]\n' + cur + '\n[원본 시험지]\n' + ORIG + '\n\n[원본 설계 H절]\n' + H + '\n'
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
    wr(f'board{r}.md', new); cur = new
    sh = sheet(cur); finds = find3(r, sh); sp = group(r, finds, sh); fix = [s for s in sp if s['k'] >= 2]
    summary['rounds'].append({'r': r, 'answers': answers(finds), 'spots': [(s['k'], s['where'], s['quote'][:80]) for s in sp]})
    path(f'{r}회차 고친 뒤: 읽기 답 {answers(finds)}, 걸린 곳 {len(sp)}(2/3 이상 {len(fix)}): ' + '; '.join(f"{s['where']} {s['k']}/3" for s in sp))
wr('final.md', cur); wr('summary.json', json.dumps(summary, ensure_ascii=False, indent=1)); log('끝')
