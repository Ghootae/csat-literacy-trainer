# jt5b 4단계 읽기 묶음. 원본 → 가·나(고치기 전 SRC, 고친 rewrite.md; random.seed(20261204)). 각 문항 밑에 정답·경쟁 선지·해설. 키는 jt5b/KEY-read.md.
import random, re, sys, os
O = 'docs/experiments/set-pattern-2026-11-18/jt5b'; SP = 'docs/experiments/set-pattern-2026-11-18'; TG = 'docs/handoffs/strategy/twin-gen'
sys.path.insert(0, O); from common import sec, SRC_PATH
orig = open(SP + '/jt5/ORIG.txt', encoding='utf8').read().strip()
src = open(SRC_PATH, encoding='utf8').read(); new = open(O + '/rewrite.md', encoding='utf8').read()
rd = open(TG + '/jt5/READ-jt5-ghootae.md', encoding='utf8').read(); a = rd.index('#### 정답 · 경쟁 선지 · 해설'); orig_expl = rd[a:rd.index('\n---', a)].strip()
def tex(s):
    s = re.sub(r'\\mathrm\{([^}]*)\}', r'\1', s.replace('\\(', '').replace('\\)', '').replace('\\times', '×').replace('\\div', '÷').replace('\\ ', ' ').replace('^2', '²'))
    return re.sub(r'\s+', ' ', s).strip()
def nodan(s): return re.sub(r'(\d+[·,]\d+|\d+)문단(과|에|의|을|에서)?\s*', '', s)
def clean_row(l): return '|' + '|'.join(tex(c) for c in l.strip().strip('|').split('|')) + '|'
def expl(doc_for_calc, subst):
    ans = sec(src, '## 정답'); comp = sec(src, '## 경쟁 선지')
    calc = [clean_row(l) for l in sec(doc_for_calc, '## 계산표').split('\n') if l.startswith('|')]
    rest = [l for l in sec(src, '## 분해표').split('\n') if re.match(r'^\|\s*[②④⑤]\s*\|', l)]
    rest = ['| ' + ' | '.join(nodan(c.strip()) for c in l.strip().strip('|').split('|')) + ' |' for l in rest]
    t = ['#### 정답 · 경쟁 선지 · 해설\n', f'- **정답:** {nodan(ans)}', f'- **경쟁 선지:** {nodan(comp)}', '', '**해설 — 계산**\n'] + calc + ['', '**해설 — 나머지 선지**\n', '| 선지 | 사용 근거 | 판정 |', '|---|---|---|'] + rest
    s = '\n'.join(t)
    for o, n in subst: s = s.replace(o, n)
    return s
tab = sec(new, '## 낱말 대응표'); subst = []
for l in tab.split('\n'):
    c = [x.strip() for x in l.strip().strip('|').split('|')]
    if len(c) >= 3 and not set(c[0]) <= set('-') and c[0] != '지문 옛 낱말': subst.append((c[0], c[1]))
subst.append(('관 직결', '관 직통형'))  # 대응표에는 없지만 지문의 장치 이름이 바뀌어 해설도 맞춤
subst.sort(key=lambda p: -len(p[0]))
random.seed(20261204); pans = ['SRC', 'NEW']; random.shuffle(pans); lab = dict(zip(['가', '나'], pans))
out = ['# 읽기 묶음: 빗물 모형 지문 읽기 비교 (Ghootae 용, 블라인드, 정답·해설 포함판)\n',
       '맨 앞은 원본(수능 기출)입니다. 그 아래 가·나는 같은 주제로 새로 만든 문항입니다(순서는 섞음). 각 문항 바로 밑에 정답·경쟁 선지·해설을 붙였습니다(검사 결과·출처는 적지 않음). 다 읽고 맨 끝 빈 칸을 채워 주세요.\n', '---\n', '## 원본\n', orig, '\n' + orig_expl, '\n---\n']
for k, p in lab.items():
    d = src if p == 'SRC' else new
    out += [f'## {k}\n', '### 지문\n', sec(d, '## 지문'), '\n### 문항\n', sec(d, '## 문항'), '\n' + expl(d, [] if p == 'SRC' else subst), '\n---\n']
out += ['## 답하기\n', '- 읽기 쉬운 순서(쉬운 것부터): ___', '- 문항이 원본에 근접한 것: ___', '- 판마다 아직 걸리는 문장: 가 — ___ / 나 — ___', '- 한 줄 이유: ___\n']
open(SP + '/READ-jt5b-ghootae.md', 'w', encoding='utf8').write('\n'.join(out))
open(O + '/KEY-read.md', 'w', encoding='utf8').write('# KEY-read jt5b (seed 20261204) — Ghootae 읽은 뒤에만 열 것\n\n' + '\n'.join(f'- {k} = {"고치기 전(jt5 C2 chosen.md)" if p == "SRC" else "고친 판(jt5b/rewrite.md)"}' for k, p in lab.items()) + '\n')
t = open(SP + '/READ-jt5b-ghootae.md', encoding='utf8').read(); stem = '윗글을 바탕으로 〈보기〉를 탐구한 내용으로'
print('발문 수(원본+가+나=3 기대)', t.count(stem), '| 금칙어:', [w for w in ('jt5', 'VERDICT', 'NOTES', '고치기 전', '고친 판', 'rewrite', 'SRC', 'NEW') if w in t])
