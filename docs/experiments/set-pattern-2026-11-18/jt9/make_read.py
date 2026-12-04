# jt9 11단계 읽기 묶음(0원). 판마다 원본 → 새 쌍둥이(블라인드 없음). 각 문항 밑에 정답·경쟁 선지·해설. 출처·검사 결과는 적지 않음.
import re, sys, os
SP = 'docs/experiments/set-pattern-2026-11-18'; O = SP + '/jt9'
sys.path.insert(0, O); from common import sec
CI = '①②③④⑤'
def rd(p): return open(p, encoding='utf8').read()
def tex(s):
    s = s.replace('\\(', '').replace('\\)', '').replace('\\times', '×').replace('\\div', '÷').replace('^2', '²').replace('\\le ', '≤ ').replace('\\ge ', '≥ ')
    return s
def num(s):
    m = re.search(r'[①②③④⑤]', s); return m.group(0) if m else '?'
def cells(l): return len(re.sub(r'\\\|', '', l.strip().strip('|')).split('|'))
def nolabel(s): return s.replace('(H절)', '').replace('H절', '원본')
def split_orig(o):
    a = o.index('## 지문'); b = o.index('## 문항')
    psg = o[a:b].strip()[len('## 지문'):].strip(); q = o[b:].strip()[len('## 문항'):].strip()
    return psg, re.sub(r'\n+정답:\s*[①②③④⑤]\s*$', '', q).strip()
# 원본 해설: 설계도 B절(원본 재풀이) + C절 표
BKEY = {'GS12': ['필수 대조', '정답의 착각', '착각이 자연스러운 이유', '최소 판정 과정'], 'BL': ['가르는 축', '정답의 착각', '판정 과정'], 'PL10': ['방식', '건너뛰면 안 되는 고리', '정답의 성립']}
TABLES = []
def orig_expl(pan):
    bp = rd(f'{O}/{pan}/BP.md'); an = re.search(r'정답:\s*([①②③④⑤])', rd(f'{O}/{pan}/ORIG.txt')).group(1)
    B = bp[bp.index('## B.'):bp.index('## C.')]; C = bp[bp.index('## C.'):bp.index('## D.')]
    brow = [l for l in B.split('\n') if l.startswith('|') and l.split('|')[1].strip() in BKEY[pan]]; assert len(brow) == len(BKEY[pan]), (pan, len(brow))
    tail = [l for l in B.split('\n')[1:] if l.strip() and not l.startswith('|') and not l.startswith('##')]
    ct = [l for l in C.split('\n') if l.startswith('|')]; comp = [l for l in ct[2:] if '경쟁' in l.split('|')[2]]; assert len(comp) == 1, (pan, comp); cn = num(comp[0].split('|')[1])
    t = ['#### 정답 · 경쟁 선지 · 해설\n', f'- **정답:** {an}', f'- **경쟁 선지:** {cn}', '', '**해설 — 원본 풀이**\n', '| 항목 | 내용 |', '|---|---|'] + brow + [''] + ['\n'.join(tail), '', '**해설 — 선지 판정**\n'] + ct
    TABLES.extend([['| 항목 | 내용 |'] + brow, ct])
    return nolabel(tex('\n'.join(t)))
# 새 쌍둥이 해설: chosen 의 정답·경쟁 선지 절 + 분해표의 거짓 자리 줄 + 나머지 선지 판정표
FALSE = {'GS12': ['- **④ 역할 문장:**', '- **③ 역할 문장:**'], 'BL': ['**① 역할·비교 축:**', '**④ 역할·비교 축:**'], 'PL10': ['**공통 중간 고리:**']}
def body(d, x): return re.sub(r'^\*\*[①②③④⑤][^*\n]*\*\*[ \t]*', '', sec(d, x).strip()).strip()
def new_expl(pan):
    d = rd(f'{O}/{pan}/chosen.md'); an = num(sec(d, '## 정답')); cn = num(sec(d, '## 경쟁 선지')); others = [c for c in CI if c not in (an, cn)]
    lines = sec(d, '## 분해표').split('\n')
    fl = []
    for k in FALSE[pan]:
        m = [l for l in lines if l.startswith(k)]; assert len(m) == 1, (pan, k); fl.append(m[0] if m[0].startswith('-') else '- ' + m[0])
    h = [i for i, l in enumerate(lines) if re.match(r'^\|\s*선지\s*\|\s*(정오\s*\||실제 판단)', l)][-1]
    rows = []
    for l in lines[h + 2:]:
        if not l.startswith('|'): break
        if num(l.split('|')[1]) in others: rows.append(l)
    assert len(rows) == 3, (pan, rows)
    pos = pan == 'PL10'
    t = ['#### 정답 · 경쟁 선지 · 해설\n', f'- **정답:** {an}', f'- **경쟁 선지:** {cn} ({"부적절" if pos else "적절"})', '', f'**해설 — 정답 {an}**\n', body(d, '## 정답'), '', f'**해설 — 경쟁 선지 {cn}**\n', body(d, '## 경쟁 선지'), '',
         '**해설 — 거짓 자리**\n'] + fl
    if pan == 'BL':
        L = [l for l in lines if re.match(r'^\|\s*①\s*\|\s*L\s*\|', l)]; assert len(L) == 1; t.append(f'- (위의 L = “{L[0].split("|")[3].strip()}”)')
    t += ['', f'**해설 — 나머지 선지(모두 {"부적절" if pos else "적절"})**\n', lines[h], lines[h + 1]] + rows
    TABLES.append([lines[h], lines[h + 1]] + rows)
    return nolabel(tex('\n'.join(t)))
PAN = [('GS12', '공손룡·후기 묵가(인문)'), ('BL', '건축법(사회·법)'), ('PL10', '플라스틱(과학)')]
STEM = {'GS12': '적절하지 않은 것은?', 'BL': '적절하지 않은 것은?', 'PL10': '가장 적절한 것은?'}
out = ['# 읽기 묶음: 처음 보는 기출 셋의 쌍둥이 (Ghootae 용, 정답·해설 포함판)\n', '판마다 원본(수능 기출) 다음에 새로 만든 쌍둥이가 옵니다(블라인드 섞기 없음, 순서는 원본 → 새 쌍둥이). 각 문항 바로 밑에 정답·경쟁 선지·해설을 붙였습니다(검사 결과·출처는 적지 않음). 판마다 끝의 빈 칸을 채워 주세요.\n', '---\n']
verify = []
for pan, name in PAN:
    if not os.path.exists(f'{O}/{pan}/chosen.md'): out += [f'## {name}\n', '이 판은 점검에서 멈춤\n', '---\n']; continue
    op, oq = split_orig(rd(f'{O}/{pan}/ORIG.txt')); d = rd(f'{O}/{pan}/chosen.md'); np_, nq = sec(d, '## 지문').strip(), sec(d, '## 문항').strip()
    for lab, p, q in (('원본', op, oq), ('새', np_, nq)):
        first = p.split('\n\n')[0].strip()
        first = re.sub(r'^\[\d문단\]\s*', '', first)[:40]
        verify.append((pan, lab, '발문 수', q.count(STEM[pan]), '첫 문단 문항에 중복', first in q, '지문 글자', len(re.sub(r'\s', '', p))))
    out += [f'## {name}\n', '### 원본\n', '#### 지문\n', op, '\n#### 문항\n', oq, '\n' + orig_expl(pan), '\n### 새 쌍둥이\n', '#### 지문\n', np_, '\n#### 문항\n', nq, '\n' + new_expl(pan),
            '\n**이 판 답하기:** 원본 근접 / 쓸 만함 / 안 됨: ___ · 문항에서 걸린 곳: ___ · 지문에서 걸린 문장: ___\n', '---\n']
open(SP + '/READ-jt9-ghootae.md', 'w', encoding='utf8').write('\n'.join(out))
t = rd(SP + '/READ-jt9-ghootae.md')
for v in verify: print(*v)
print('표 칸 수 어긋난 표:', sum(1 for tb in TABLES if len({cells(l) for l in tb}) != 1), '/', len(TABLES))
print('금칙어:', [w for w in ('jt1', 'jt5', 'jt7', 'jt8', 'jt9', '시비 점검', 'VERDICT', 'NOTES', 'KEY', 'H절', '설계도', 'chosen', 'codex', '검사 결과', 'BLIND') if w in t])
print('빈칸 수:', t.count('이 판 답하기'))
