# jt16c (2026-12-09): 결과 모으기 → REPORT-jt16c.md, READ-jt16c-ghootae.md. 지시문 docs/handoffs/strategy/twin-gen/CLI-jt16c-sol-finder-rerun.md 4항.
# 사용(저장소 루트): python3 docs/experiments/set-pattern-2026-11-18/jt16c/make_report.py
import os, re, sys, json
SP = 'docs/experiments/set-pattern-2026-11-18'; OUT = f'{SP}/jt16c'
PANS = ['GS12-v1', 'GS12-v2', 'BL-v1', 'PL10-v1', 'PL10-v2', 'GM7-v1c', 'AU17-v1b', 'CS16-v1']
CFG = {'GS12-v1': 'jt13', 'GS12-v2': 'jt13', 'BL-v1': 'jt13', 'PL10-v1': 'jt13', 'PL10-v2': 'jt13', 'GM7-v1c': 'jt14', 'AU17-v1b': 'jt14', 'CS16-v1': 'jt15'}
JT16 = {p: (open(f'{SP}/jt16/{p}/path.txt', encoding='utf8').read().strip() if os.path.exists(f'{SP}/jt16/{p}/path.txt') else '?') for p in PANS}
rd = lambda p: open(p, encoding='utf8').read()
ex = os.path.exists
def parse_spots(t):
    src = rd(f'{OUT}/rw.py'); ns = {}
    exec(compile(src[src.index('def parse_spots'):src.index('def cluster')], 'rw.py', 'exec'), {'re': re}, ns)
    return ns['parse_spots'](t)
def sec(src, h):
    ms = list(re.finditer(r'(?m)^[ \t]*' + re.escape(h) + r'\s*\n([\s\S]*?)(?=\n## |\Z)', src)); return ms[-1].group(1).strip() if ms else ''
led = [json.loads(l) for l in open(f'{OUT}/cost-ledger.jsonl', encoding='utf8') if l.strip()] if ex(f'{OUT}/cost-ledger.jsonl') else []
cost = lambda who: round(sum(r['costUSD'] for r in led if r['pan'] == who), 3)
total = round(sum(r['costUSD'] for r in led), 3)

def spots_lines(d, r):
    f = f'{d}/spots{r}.md'
    if not ex(f): return None, []
    sp = parse_spots(rd(f)); return sp, [s for s in sp if s['cls'].startswith('고칠 곳')]
def q40(s): return s['quote'].replace('|', '/')[:40]

R = ['# jt16c 결과: 찾기만 솔(gpt-6.2-sol high)로 바꿔 jt16 다시 돌리기 (2026-12-09)', '',
     '지시문 `docs/handoffs/strategy/twin-gen/CLI-jt16c-sol-finder-rerun.md`. 바꾼 곳은 `find3()`의 찾기(QR2 세 번)뿐 — codex → 솔(rwcall.mjs, 세 번 병렬). 묶기·판정(QJ)·블라인드 풀이·판 통과 점검은 codex, 전체 의도·다시 쓰기는 솔(jt16 그대로). 최대 2회.', '',
     f'**총비용 ${total}** (상한 $7, 멈춤선 $6.8, 판당 $1.2). 장부 `jt16c/cost-ledger.jsonl`.', '',
     '## 한눈에', '', '| 판 | 원본 기준선(2/3 핵심) | 처음 고칠 곳 | 회차별 개수 | 판정 해결/일부/안 됨/나빠짐 | 블라인드 풀이(s1,s2) | 판 통과 | 최종 | 비용 | jt16(codex 찾기) |', '|---|---|---|---|---|---|---|---|---|---|']
design_back = []; stopped = []; detail = []
for p in PANS:
    d = f'{OUT}/{p}'; res = json.loads(rd(f'{d}/result.json')) if ex(f'{d}/result.json') else None
    stop = rd(f'{d}/STOP.txt').strip() if ex(f'{d}/STOP.txt') else ''
    if stop: stopped.append((p, stop))
    _, fix1 = spots_lines(d, 1)
    if res:
        counts = ' → '.join(str(x) for x in res.get('counts', [])); jd = '; '.join('/'.join(map(str, j)) if j else '?' for j in res.get('judges', [])) or '-'
        sv = '; '.join(str(tuple(s)) for s in res.get('solves', [])) or '-'; pc = ('통과' if res.get('pass_ok') else '불통과') if 'pass_ok' in res else '-'
        if res.get('design_back'): design_back.append((p, res['design_back']))
        fin = res.get('final_source', '?'); st = res.get('status', '')
        R.append(f'| {p} | {res.get("baseline")} | {res.get("first")} | {counts} | {jd} | {sv} | {pc} | {fin} ({st}) | ${cost(p)} | {JT16[p]} |')
    else:
        R.append(f'| {p} | ? | {len(fix1) if fix1 is not None else "?"} | - | - | - | - | 멈춤: {stop[:60]} | ${cost(p)} | {JT16[p]} |')
    D = [f'### {p}', '']
    if ex(f'{d}/COPIED-FROM.txt'): D += [f'- 복사: {rd(f"{d}/COPIED-FROM.txt").strip()}']
    r = 1
    while ex(f'{d}/spots{r}.md'):
        sp, fx = spots_lines(d, r)
        D += [f'- {"처음" if r == 1 else f"{r-1}회 뒤"} 고칠 곳 {len(fx)}개' + (' — ' + '; '.join(f'「{q40(s)}」 {s["k"]}/3' for s in fx) if fx else '')]
        ex_ = [s for s in sp if s['cls'].startswith('기록만-요건예외') and s['k'] >= 2]
        if ex_: D += [f'  - 기록만-요건예외(2/3 이상): ' + '; '.join(f'「{q40(s)}」 {s["k"]}/3' for s in ex_)]
        r += 1
    for n in (1, 2):
        if ex(f'{d}/judge{n}.md'):
            last = [l for l in rd(f'{d}/judge{n}.md').replace('*', '').split('\n') if l.strip()][-1]; D += [f'- 판정 {n}(QJ): {last.strip()}']
    if res and 'pass_line' in res: D += [f'- 판 통과 점검: {res["pass_line"]}']
    if res and res.get('rounds'): D += [f'- 지문 바뀜: {res.get("passage_changed")}; 최종 출처: {res.get("final_source")}']
    if res: D += [f'- 설계로 되돌림: {res.get("design_back") or "없음"}; 남은 새 곳: {res.get("remaining_new") or "없음"}']
    if stop: D += [f'- **멈춤**: {stop}']
    D += [f'- 비용 ${cost(p)}', '']; detail += D
R += ['', '## 원본 기준선', '', '| 기출 | 2/3 핵심 | 출처 | 비용 |', '|---|---|---|---|']
for g in ['GS12', 'BL', 'PL10', 'GM7', 'AU17', 'CS16']:
    bd = f'{OUT}/baseline-{g}'; sp, fx = spots_lines(bd, 1)
    src = 'jt16b 복사' if ex(f'{bd}/COPIED-FROM.txt') else '솔 새로'
    R.append(f'| {g} | {len(fx) if sp is not None else "?"}' + (' — ' + '; '.join(f'「{q40(s)}」 {s["k"]}/3' for s in fx) if fx else '') + f' | {src} | ${cost("baseline-" + g)} |')
R += ['', '## 판별 자세히', ''] + detail
R += ['## 설계로 되돌림 판', ''] + ([f'- {p}: ' + '; '.join(x[:60] for x in b) for p, b in design_back] or ['- 없음']) + ['']
R += ['## 멈춘 판', ''] + ([f'- {p}: {s}' for p, s in stopped] or ['- 없음']) + ['']
R += ['## 비용(장부)', '', '| 대상 | 호출 수 | 비용 |', '|---|---|---|'] + [f'| {w} | {len([r for r in led if r["pan"] == w])} | ${cost(w)} |' for w in sorted({r['pan'] for r in led})] + [f'| 합계 | {len(led)} | ${total} |', '']
open(f'{OUT}/REPORT-jt16c.md', 'w', encoding='utf8').write('\n'.join(R) + '\n')

# ── READ ──
SPL = re.compile(r'(?<=[.?!。])\s+')
def norm(s): return re.sub(r'[\s*]', '', s)
def sents(t): return {norm(x) for l in t.split('\n') for x in SPL.split(re.sub(r'^\s*(>\s*)*([①②③④⑤]\s*)?', '', l)) if norm(x)}
def bold(t, other):
    out = []
    for l in t.split('\n'):
        m = re.match(r'^(\s*(?:>\s*)*(?:[①②③④⑤]\s*)?)(.*)$', l); pre, body = m.group(1), m.group(2)
        if not body.strip() or body.startswith('#') or body.strip() in ('〈보기〉',): out.append(l); continue
        parts = SPL.split(body); sepd = re.findall(r'(?<=[.?!。])\s+', body)
        mk = lambda x: x if not norm(x) or norm(x) in other else (f'{x.strip()} ◀바뀜' if '**' in x else f'**{x.strip()}**')   # 문장 안에 원래 굵은 표시가 있으면 겹치지 않게 ◀바뀜 표시
        nb = ''.join(mk(x) + (sepd[i] if i < len(sepd) else '') for i, x in enumerate(parts))
        out.append(pre + nb)
    return '\n'.join(out)
def demote(t): return re.sub(r'(?m)^#{1,5} ', '##### ', t)
def body_of(doc): return '#### 지문\n\n' + demote(sec(doc, '## 지문')) + '\n\n#### 문항\n\n' + demote(sec(doc, '## 문항'))
def ans_block(doc):
    h = sec(doc, '## 해설')
    if h: return demote(h)
    a = sec(doc, '## 정답'); c = sec(doc, '## 경쟁 선지')
    return f'- **정답:** {a}' + (f'\n- **경쟁 선지:** {c}' if c else '')
M = ['# 읽기 묶음 jt16c: 찾기만 솔로 바꿔 다시 쓴 판 (Ghootae 용, 블라인드 아님)', '',
     '고친 판마다 원본(기출) → 고치기 전 판 → 고친 뒤 판 순서입니다. 각 문항 바로 밑에 정답·경쟁 선지·해설을 두었습니다. 고치기 전 판과 고친 뒤 판에서 서로 다른 문장은 **굵게** 표시했습니다(앞뒤 판끼리 비교, 문장 단위 자동 표시). 문장 안에 원래 굵은 글씨(〈보기〉의 표시된 표현 등)가 있는 문장은 겹치지 않게 굵게 대신 끝에 ◀바뀜을 붙였습니다.', '']
for p in PANS:
    d = f'{OUT}/{p}'; res = json.loads(rd(f'{d}/result.json')) if ex(f'{d}/result.json') else None
    if not res or not res.get('rounds'):
        why = '고칠 곳 없음' if res else '멈춤(보고서 참고)'
        if not res and not ex(f'{d}/doc1.md'): M += [f'## {p}', '', why, '', '---', '']; continue
        if res: M += [f'## {p}', '', why, '', '---', '']; continue
    n = res['rounds'] if res else max(i for i in (1, 2) if ex(f'{d}/doc{i}.md'))
    g = p.split('-')[0]; jt = CFG[p]; orig = rd(f'{SP}/{jt}/{g}/orig-sheet.md'); ex_o = f'{SP}/{jt}/{g}/explain-orig.md'
    before = rd(f'{d}/in0.md'); after = rd(f'{d}/doc{n}.md')
    fs = res.get('final_source', '') if res else ''
    tag = f'{n}회 다시 쓰기' + ('' if not res or fs.startswith('doc') else ', 판 통과 점검 탈락 → 최종은 고치기 전 판')
    ob = demote(rd(ex_o).strip()) if ex(ex_o) else f'- **정답:** {sec(orig, "## 정답")}\n\n(원본 해설 파일 없음: {jt}/{g}/explain-orig.md)'
    bb, ab = sents(sec(before, '## 지문') + '\n' + sec(before, '## 문항')), sents(sec(after, '## 지문') + '\n' + sec(after, '## 문항'))
    M += [f'## {p}', '', f'### 원본(기출)', '', body_of(orig), '', '#### 정답 · 해설', '', ob, '', '---', '',
          f'### 고치기 전 판', '', bold(body_of(before), ab), '', '#### 정답 · 경쟁 선지 · 해설', '', ans_block(before), '', '---', '',
          f'### 고친 뒤 판({tag})', '', bold(body_of(after), bb), '', '#### 정답 · 경쟁 선지 · 해설', '', ans_block(after), '', '---', '']
open(f'{OUT}/READ-jt16c-ghootae.md', 'w', encoding='utf8').write('\n'.join(M) + '\n')
print('total', total, 'stopped', stopped, 'design_back', design_back)
