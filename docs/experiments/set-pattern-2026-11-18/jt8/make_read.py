# jt8 12단계 읽기 묶음(0원). 판마다 원본 → 새 쌍둥이(블라인드 없음). 각 문항 밑에 정답·경쟁 선지·해설. 출처·검사 결과는 적지 않음.
import re, sys, os
O = 'docs/experiments/set-pattern-2026-11-18/jt8'; SP = 'docs/experiments/set-pattern-2026-11-18'; TG = 'docs/handoffs/strategy/twin-gen'
sys.path.insert(0, O); from common import sec
CI = '①②③④⑤'
def tex(s):
    s = re.sub(r'\\[dt]?frac\{?(\d)\}?\{?(\d)\}?', r'\1/\2', s)
    s = re.sub(r'\\mathrm\{([^}]*)\}', r'\1', s.replace('\\(', '').replace('\\)', '').replace('\\times', '×').replace('\\div', '÷').replace('\\ ', ' ').replace('^2', '²'))
    return re.sub(r'\s+', ' ', s).strip()
def clean_row(l): return '|' + '|'.join(tex(c) for c in l.strip().strip('|').split('|')) + '|'
def nolabel(s): return s.replace('(H절)', '').replace('H절', '원본')
def num(s):
    m = re.search(r'[①②③④⑤]', s); return m.group(0) if m else '?'
def split_orig(o):
    a = o.index('### 지문') if '### 지문' in o else o.index('## 지문'); b = o.index('#### 문항') if '#### 문항' in o else o.index('## 문항')
    psg = re.sub(r'^#+ 지문\s*', '', o[a:b].strip()); q = re.sub(r'^#+ 문항\s*', '', o[b:].strip())
    q = re.sub(r'\n+정답:\s*[①②③④⑤]\s*$', '', q).strip(); return psg, q
def table_rows(sectext, others):
    lines = sectext.split('\n'); out = []; hdr = None
    for i, l in enumerate(lines):
        if l.startswith('|') and ('판정' in l or '정오' in l) and i + 1 < len(lines) and set(lines[i + 1].replace('|', '').strip()) <= set('-: '): hdr = (l, lines[i + 1]); continue
        if hdr and l.startswith('|') and re.match(r'^\|\s*[①②③④⑤]\s*\|', l) and num(l.split('|')[1]) in others: out.append(l)
    return hdr, out
def new_expl(pan):
    d = open(f'{O}/{pan}/chosen.md', encoding='utf8').read(); ans = sec(d, '## 정답'); comp = sec(d, '## 경쟁 선지'); an = num(ans); cn = num(comp); others = [c for c in CI if c not in (an, cn)]
    bd = sec(d, '## 분해표'); hdr, rows = table_rows(bd, others)
    t = ['#### 정답 · 경쟁 선지 · 해설\n']
    if pan == 'D19':
        t += [f'- **정답:** {ans.strip()}', f'- **경쟁 선지:** {comp.strip()}', '', '**해설 — 계산**\n'] + [clean_row(l) for l in sec(d, '## 계산표').split('\n') if l.startswith('|')]
    else:
        def fl(secname, label):
            cand = [l for l in (sec(d, secname) + '\n' + bd).split('\n') if '거짓 자리' in l and (label in l or l in sec(d, secname))]
            own = [l for l in sec(d, secname).split('\n') if '거짓 자리' in l]
            return nolabel((own or cand or ['(거짓 자리 줄 없음)'])[0]).strip()
        t += [f'- **정답:** {an}', f'- **경쟁 선지:** {cn}', '', '**해설 — 거짓 자리**\n', f'- 정답 {an}: ' + re.sub(r'^-\s*', '', fl('## 정답', an)), f'- 경쟁 선지 {cn}: ' + re.sub(r'^-\s*', '', fl('## 경쟁 선지', cn))]
    t += ['', '**해설 — 나머지 선지**\n', hdr[0], hdr[1]] + rows
    return nolabel('\n'.join(t)), (hdr is not None and len(rows) == 3)
def n16_expl():
    d = open(f'{O}/N16/chosen.md', encoding='utf8').read(); an = num(sec(d, '## 정답')); cn = num(sec(d, '## 경쟁 선지')); bd = sec(d, '## 분해표'); lines = bd.split('\n')
    para = [l for l in lines if l.startswith(an + '의 거짓 자리')]; assert len(para) == 1
    a_part, c_part = para[0].split(cn + '에는', 1); c_part = cn + '에는' + c_part
    h = [i for i, l in enumerate(lines) if re.match(r'^\|\s*선지\s*\|\s*실제 판단', l)][0]
    rows = [l for l in lines[h + 2:] if re.match(r'^\|\s*[①②③④⑤]\s*\|', l) and num(l.split('|')[1]) not in (an, cn)]
    body = lambda x: re.sub(r'^\*\*[①②③④⑤][^*\n]*\*\*\s*', '', sec(d, x)).strip()
    t = ['#### 정답 · 경쟁 선지 · 해설\n', f'- **정답:** {an}', f'- **경쟁 선지:** {cn} (적절)', '', f'**해설 — 정답 {an}**\n', body('## 정답'), '', a_part.strip(), '',
         f'**해설 — 경쟁 선지 {cn}**\n', body('## 경쟁 선지'), '', c_part.strip(), '', '**해설 — 나머지 선지(모두 적절)**\n', lines[h], lines[h + 1]] + rows
    return nolabel('\n'.join(t)), len(rows) == 3
def orig_expl(pan):
    if pan == 'D19':
        rd = open(TG + '/jt5/READ-jt5-ghootae.md', encoding='utf8').read(); a = rd.index('#### 정답 · 경쟁 선지 · 해설'); return rd[a:rd.index('\n---', a)].strip()
    bp = open(f'{O}/{pan}/BP.md', encoding='utf8').read(); o = open(f'{O}/{pan}/ORIG.txt', encoding='utf8').read(); an = re.search(r'정답:\s*([①②③④⑤])', o).group(1)
    B = bp[bp.index('## B.'):bp.index('## C.')]; C = bp[bp.index('## C.'):bp.index('## D.')]
    ct = [l for l in C.split('\n') if l.startswith('|')]; comp = [l for l in ct if '경쟁 선지' in l]; cn = num(comp[0].split('|')[1]) if comp else '?'
    brow = [l for l in B.split('\n') if l.startswith('|') and re.match(r'^\|\s*(원본 재풀이|정답의 착각|정답의 오류|실제로 가르는 축|가르는 기준)\s*\|', l)]
    t = ['#### 정답 · 경쟁 선지 · 해설\n', f'- **정답:** {an}', f'- **경쟁 선지:** {cn}', '', '**해설 — 원본 풀이**\n', '| 항목 | 내용 |', '|---|---|'] + brow + ['', '**해설 — 선지 판정**\n'] + ct
    return '\n'.join(t)
PAN = [('N16', '노자 16(인문)'), ('D19', '약물 19(과학)')]
out = ['# 읽기 묶음 jt8: 두 유형 새 주제 쌍둥이 (Ghootae 용, 정답·해설 포함판)\n', '판마다 원본(수능 기출) 다음에 새로 만든 쌍둥이가 옵니다(블라인드 섞기 없음, 순서는 원본 → 새 쌍둥이). 각 문항 바로 밑에 정답·경쟁 선지·해설을 붙였습니다(검사 결과·출처는 적지 않음). 판마다 끝의 빈 칸을 채워 주세요.\n', '---\n']
ok_all = True
for pan, name in PAN:
    if not os.path.exists(f'{O}/{pan}/chosen.md'): out += [f'## {name}\n', '이 판은 점검에서 멈춤\n', '---\n']; continue
    o = open(f'{O}/{pan}/ORIG.txt', encoding='utf8').read(); op, oq = split_orig(o); d = open(f'{O}/{pan}/chosen.md', encoding='utf8').read()
    ne, ok = n16_expl() if pan == 'N16' else new_expl(pan); ok_all &= ok
    out += [f'## {name}\n', '### 원본\n', '#### 지문\n', op, '\n#### 문항\n', oq, '\n' + orig_expl(pan), '\n### 새 쌍둥이\n', '#### 지문\n', sec(d, '## 지문'), '\n#### 문항\n', sec(d, '## 문항'), '\n' + ne,
            '\n**이 판 답하기:** 원본 근접 / 쓸 만함 / 안 됨: ___ · 문항에서 걸린 곳: ___ · 지문에서 걸린 문장: ___\n', '---\n']
open(SP + '/READ-jt8-ghootae.md', 'w', encoding='utf8').write('\n'.join(out))
t = open(SP + '/READ-jt8-ghootae.md', encoding='utf8').read()
print('rest-rows ok(3줄·머리 있음):', ok_all, '| 발문 수(적절하지 않은 것은? 4 기대):', t.count('적절하지 않은 것은?'), '| 금칙어:', [w for w in ('jt1', 'jt5', 'jt6', 'jt7', 'jt8', '시비 점검', 'VERDICT', 'NOTES', 'KEY', 'H절', '설계도', 'chosen', 'codex', '검사 결과') if w in t])
for pan, name in PAN:
    d = open(f'{O}/{pan}/chosen.md', encoding='utf8').read(); first = sec(d, '## 지문').split('\n\n')[0][:40]; print(pan, '지문 첫 문단이 문항에 포함:', first in sec(d, '## 문항'))
