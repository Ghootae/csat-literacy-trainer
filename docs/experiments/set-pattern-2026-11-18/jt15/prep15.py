# jt15 재료 조립(0원): 의식 16번((가)(나)) ORIG.txt·orig-sheet.md. 지문은 suneung_db 의 full_text 에 밑줄 기호(ⓐ~ⓔ·㉠·㉡)를 원본 자리(phrase start)에 넣고, (가)·(나) 머리(paragraph_block)로 나눠 문단을 부분마다 [1문단]부터 센다.
# 사용(저장소 루트): python3 docs/experiments/set-pattern-2026-11-18/jt15/prep15.py
import json, re
SP = 'docs/experiments/set-pattern-2026-11-18'; O = SP + '/jt15'; DB = '/Users/mac/Projects/suneung_db/output/'
sid = '69c0114f78128b2a9bedd8fc'; num = 16; CIRC = '①②③④⑤'
d = json.load(open(DB + f'passages/{sid}.json', encoding='utf8')); t = d['full_text']
blocks = sorted([(e['start'], e['symbol']) for e in d['elements'] if e['kind'] == 'paragraph_block'])   # [(0,'(가)'), (1328,'(나)')]
assert [b[1] for b in blocks] == ['(가)', '(나)'], blocks
for s, sym in sorted([(e['start'], e['symbol']) for e in d['elements'] if e['kind'] == 'phrase' and e.get('symbol')], reverse=True): t = t[:s] + sym + t[s:]
shift = lambda pos: pos + sum(len(sym) for s, sym in [(e['start'], e['symbol']) for e in d['elements'] if e['kind'] == 'phrase' and e.get('symbol')] if s < pos)
cut = shift(blocks[1][0]); parts = [t[:cut], t[cut:]]
out = []
for (st, name), txt in zip(blocks, parts):
    ps = [l.strip() for l in txt.split('\n') if l.strip()]
    out.append(f'### {name}\n\n' + '\n\n'.join(f'[{i + 1}문단] {p}' for i, p in enumerate(ps)))
    print(name, len(ps), '문단')
psg = '\n\n'.join(out)
q = json.load(open(f'{SP}/data/questions/{sid}.json', encoding='utf8')); it = [x for x in q['questions'] if x['number'] == num][0]
a = json.load(open(f'{SP}/data/answers/{sid}.json', encoding='utf8')); an = [x for x in a['questions'] if x['question_number'] == num][0]; ans = an['correct_choice']
fix = lambda s: s.replace('<보기>', '〈보기〉')
stem = fix([b for b in it['prompt_blocks'] if b['type'] == 'stem'][0]['text'])
bg = fix([b for b in it['prompt_blocks'] if b['type'] == 'supplement'][0]['text'])
ch = [f"{c['label']} {fix(c['text'])}" for c in it['choices']]
bogi = '> 〈보기〉\n>\n> ' + bg
item = f"**[문항 1]** {stem}\n\n{bogi}\n\n" + '  \n'.join(ch) + '  \n'
body = f"# 지문: {a['title']}\n\n## 지문\n{psg}\n\n## 문항\n{item}"
open(f'{O}/CS16/ORIG.txt', 'w', encoding='utf8').write(body.rstrip() + f'\n\n정답: {CIRC[ans - 1]}\n')
open(f'{O}/CS16/orig-sheet.md', 'w', encoding='utf8').write(f'## 지문\n\n{psg}\n\n## 문항\n\n{item}\n\n## 정답\n\n{CIRC[ans - 1]}\n')
print('CS16 정답', CIRC[ans - 1], '기호', re.findall(r'[ⓐ-ⓩ㉠-㉭]', psg))
