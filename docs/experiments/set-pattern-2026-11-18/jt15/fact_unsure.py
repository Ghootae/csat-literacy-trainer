# jt14c(V5 §14): 판 폴더의 '확인 못 함' 세부를 모아 FACT-UNSURE.md 를 만든다(0원, 코드). 7-3 '틀림'은 넣지 않는다(기존대로 실패).
# 사용: python3 fact_unsure.py GM7-v1c
import os, re, sys, glob
HERE = os.path.dirname(os.path.abspath(__file__)); PAN = sys.argv[1]; D = os.path.join(HERE, PAN)
rd = lambda f: open(os.path.join(D, f), encoding='utf8').read()
sq = lambda s: re.sub(r'[\s\W_]+', '', s)
def sec(t, h, nxt=r'\n#{2,3} '):
    i = t.rfind(h)
    if i < 0: return ''
    m = re.search(nxt, t[i + len(h):]); return t[i:i + len(h) + (m.start() if m else len(t))]
chosen = rd('chosen.md') if os.path.exists(os.path.join(D, 'chosen.md')) else ''
psg = sec(chosen, '## 지문', r'\n## ') if chosen else ''
# 분해표 근거 조각(정답·경쟁 선지 쪽): 표 줄 단위
bt = sec(chosen, '## 분해표', r'\n## ') if chosen else ''
rows = [l.strip() for l in bt.split('\n') if l.strip().startswith('|') and not re.match(r'^\|[\s:|-]+\|$', l.strip())]
def grams(s, n=4):
    s = sq(s); return {s[i:i + n] for i in range(len(s) - n + 1)}
paras = []; plab = []   # jt15: (가)(나) 머리 줄은 문단으로 세지 않고, 문단마다 (부분, 부분 안 번호)를 붙임
_cur = ''; _n = 0
for x in re.split(r'\n\s*\n', psg.replace('## 지문', '')):
    if not x.strip(): continue
    for ln_ in x.split('\n'):
        mh = re.match(r'^\s*(?:#{1,6}\s*)?\*{0,2}\(([가나])\)\*{0,2}\s*$', ln_)
        if mh: _cur = mh.group(1); _n = 0
    x2 = re.sub(r'(?m)^\s*(?:#{1,6}\s*)?\*{0,2}\([가나]\)\*{0,2}\s*$', '', x).strip()
    if x2: _n += 1; paras.append(x2); plab.append((_cur, _n))
def lean(quote):
    """인용 문장이 든 지문 문단 번호 → 분해표 '출처'가 그 문단(지문 N문단)을 쓰는 조각(선지·조각 기호)."""
    h = sq(quote.split('…')[0])[:12]; n = next((i + 1 for i, p in enumerate(paras) if h and h in sq(p)), None)
    if not n: return '(문단을 못 찾음)'
    hit = []
    for r in rows:
        c = [x.strip() for x in r.strip('|').split('|')]
        if len(c) >= 5 and re.search(r'지문\s*[^,|]*?%d\s*문단' % n, c[3]) or (len(c) >= 5 and re.search(r'지문[^|]*%d\s*문단' % n, c[3])): hit.append(f'{c[0]} {c[1][:1]}')
    pk, pn = plab[n - 1]
    if pk:   # (가)(나) 지문: 분해표 출처 칸의 '(가) 4문단' 꼴과 맞춘다
        hit = []
        for r in rows:
            c = [x.strip() for x in r.strip('|').split('|')]
            if len(c) >= 5 and re.search(r'\(%s\)\s*[^,|]*?%d\s*문단' % (pk, pn), c[3]): hit.append(f'{c[0]} {c[1][:1]}')
        return f'({pk}) {pn}문단 → ' + ('분해표 근거 조각: ' + ', '.join(hit) if hit else '분해표 근거 조각 없음(②·⑤ 밖: 나머지 선지·배경 설명일 수 있음)')
    return f'지문 {n}문단 → ' + ('분해표 근거 조각: ' + ', '.join(hit) if hit else '분해표 근거 조각 없음(②·⑤ 밖: 나머지 선지·배경 설명일 수 있음)')
items = []   # (지문 인용, 불확실 내용, 어느 선지, 어디서)
# 1) 개요 (1)절 '세부 미확인' 줄
for f in ('approved.md',):
    if os.path.exists(os.path.join(D, f)):
        t = rd(f); s1 = sec(t, '### (1)', r'\n### \(2\)')
        for l in s1.split('\n'):
            if '세부 미확인' in l and not re.search(r"'실제 원리' / '지문 가정'", l):
                items.append(('(개요 문장, 지문 인용 아님) ' + l.strip()[:200], '개요 (1)절이 "실제 분야, 세부 미확인"으로 표시', '개요 (9)·(10) 분해표 참조', f'{PAN}/{f} (1)절'))
# 2) 개요 검토·다시 검토 Q5·Q9 '확인 못 함'
for f in sorted(glob.glob(os.path.join(D, 'outline-review*.md')) + glob.glob(os.path.join(D, 'outline-rereview*.md'))):
    b = os.path.basename(f)
    if b == 'outline-rereview-L0.md' and os.path.exists(os.path.join(D, 'outline-rereview-L0-fact.md')): continue   # 같은 내용 사본
    t = open(f, encoding='utf8').read()
    for q in ('Q5', 'Q9'):
        s = sec(t, f'## {q}', r'\n## ')
        for sent in re.split(r'(?<=[.。])\s+|\n', s):
            if '확인 못 함' in sent or '확인하지 못' in sent or '확인되지 않' in sent:
                items.append(('(개요 단계, 지문 없음)', sent.strip()[:400], '개요 정답·경쟁 선지 연결(개요 (9) 참조)', f'{PAN}/{b} {q}'))
# 3) check*.md 7-3 '확인 못 함'·'과장'(틀림은 제외)
pat = re.compile(r'^\s*\d+\.\s*[“"‘\'](.+?)[”"’\']\s*(?:—|→|-)\s*(확인 못 함|과장·단순화|과장)\.?\s*(.*)$')   # 번호 줄: “인용” — 판정. 이유  /  “인용” → 판정. 이유
rowpat = re.compile(r'^\|\s*(?:지문|〈보기〉|보기)[^|]*\|\s*(.+?)\s*\|\s*(확인 못 함|과장·단순화|과장)\s*\|\s*(.*?)\s*\|?\s*$')   # 표 줄: | 지문 N | 인용 | 판정 | 이유 |
for f in sorted(glob.glob(os.path.join(D, 'check*.md'))):
    b = os.path.basename(f); t = open(f, encoding='utf8').read(); s = t[t.find('## 검사 3'):] if '## 검사 3' in t else ''
    for l in s.split('\n'):
        l2 = l.replace('**', ''); m = pat.match(l2) or rowpat.match(l2)
        if m:
            q = m.group(1).strip(' …“”"'); head = sq(q.split('…')[0])[:12]
            where = '현재 판 지문에 있음' if head and head in sq(psg) else '현재 판 지문에 없음(그 판에만)'
            items.append((q[:200], f'{m.group(2)} — {m.group(3).strip()[:300]}', lean(q) if where.startswith('현재 판 지문에 있음') else '(현재 판 지문에 없는 문장)', f'{PAN}/{b} 7-3 ({where})'))
out = [f'# FACT-UNSURE — {PAN} (V5 §14, 코드로 모음, 0원)\n', '판마다 "실제와 대조 안 된 세부"를 사람이 출판 전에 확인하도록 모은 목록이다. 줄마다 지문 인용 / 무엇이 불확실한가(점검기 말 그대로) / 어느 선지가 기대는가(인용 문장이 든 문단 번호와 분해표 출처 칸의 “지문 N문단”을 맞춤) / 어디서 표시됐나. 7-3 \'틀림\'은 넣지 않았다(기존대로 판 실패).\n',
       f'줄 수: {len(items)}\n', '| # | 지문 문장 인용 | 무엇이 불확실한가(점검기 말 그대로) | 어느 선지가 기대는가 | 어디서 표시됐나 |', '|---|---|---|---|---|']
for i, (a, b, c, d) in enumerate(items, 1): out.append('| %d | %s | %s | %s | %s |' % (i, *[x.replace('|', '/').replace('\n', ' ') for x in (a, b, c, d)]))
open(os.path.join(D, 'FACT-UNSURE.md'), 'w', encoding='utf8').write('\n'.join(out) + '\n'); print(PAN, 'FACT-UNSURE', len(items), '줄')
