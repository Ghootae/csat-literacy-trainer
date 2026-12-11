# jt21 재료 조립(0원): 새 기출 셋(H16·L12·S12)의 ORIG.txt·orig-sheet.md. jt15 prep15.py 를 일반화(CHANGES-from-jt15.md).
# 지문은 passages json 의 sections[].paragraphs[].text 에 밑줄 기호(annotations 의 marker: ⓐ~ⓔ·㉠·㉡·Ⓐ 등)를 원본 자리(start)에 넣는다. 섹션이 둘 이상이고 label 이 (가)(나)면 '### (가)' 머리로 나누고 부분마다 [1문단]부터 센다.
# 문항 〈보기〉 안의 기호(supplement elements 의 phrase symbol, 예 Ⓑ)도 원본 자리에 넣는다. '* ' 각주 문단은 [n문단] 없이 본문 뒤에 따로(윗첨자는 유니코드).
# 사용(저장소 루트): python3 docs/experiments/set-pattern-2026-11-18/jt24/prep21.py S11
import json, re, sys
SP = 'docs/experiments/set-pattern-2026-11-18'; O = SP + '/jt24'; DB = '/Users/mac/Projects/suneung_db/output/'; CIRC = '①②③④⑤'
SETS = {'H16': ('69bffc0178128b2a9bedcfe6', 16), 'L12': ('69bbf8c9a029f488d9e5217f', 12), 'S12': ('69bc9e5c76ad66e59a724b37', 12), 'S11': ('69bc23328937cf1455195b3f', 11)}
G = sys.argv[1]; sid, num = SETS[G]
d = json.load(open(DB + f'passages/{sid}.json', encoding='utf8'))
SUP = dict(zip('0123456789', '⁰¹²³⁴⁵⁶⁷⁸⁹'))
def ptext(p):
    t = p['text']; sup = [a for a in p['annotations'] if a.get('superscript')]
    for a in sorted(sup, key=lambda a: -a['start']): t = t[:a['start']] + ''.join(SUP.get(c, c) for c in t[a['start']:a['end']]) + t[a['end']:]   # 윗첨자(6.02×10²³)
    ms = sorted([a for a in p['annotations'] if a.get('marker')], key=lambda a: -a['start'])
    for a in ms:
        assert t[a['start']:a['start'] + len(a['text'])] == a['text'], (p['paragraph_id'], a['marker'])
        t = t[:a['start']] + a['marker'] + t[a['start']:]
    return t.strip()
secs = d['sections']; multi = len(secs) > 1
blocks, notes_all = [], []
for s in secs:
    body = [ptext(p) for p in s['paragraphs'] if not p['text'].lstrip().startswith('* ')]
    notes = [ptext(p) for p in s['paragraphs'] if p['text'].lstrip().startswith('* ')]
    head = f"### {s['label']}\n\n" if multi else ''
    blocks.append(head + '\n\n'.join(f'[{i + 1}문단] {p}' for i, p in enumerate(body)) + ('\n\n' + '\n'.join(notes) if notes else ''))
    print(s['label'] or '한 편', len(body), '문단', len(notes), '각주')
psg = '\n\n'.join(blocks)
q = json.load(open(f'{SP}/data/questions/{sid}.json', encoding='utf8')); it = [x for x in q['questions'] if x['number'] == num][0]
a = json.load(open(f'{SP}/data/answers/{sid}.json', encoding='utf8')); an = [x for x in a['questions'] if x['question_number'] == num][0]; ans = an['correct_choice']
fix = lambda s: s.replace('<보기>', '〈보기〉')
stem = fix([b for b in it['prompt_blocks'] if b['type'] == 'stem'][0]['text'])
sb = [b for b in it['prompt_blocks'] if b['type'] == 'supplement'][0]; bg = sb['text']
for e in sorted([e for e in sb['elements'] if e.get('kind') == 'phrase' and e.get('symbol')], key=lambda e: -e['start']):
    assert bg[e['start']:e['start'] + len(e['text'])] == e['text'], e; bg = bg[:e['start']] + e['symbol'] + bg[e['start']:]   # 〈보기〉 밑줄 기호(Ⓑ)
bg = fix(bg)
def chfix(s):   # 데이터 결함: 선지의 '<보기>' 가 태그로 지워져 '… 다는 의 주장과' 로 남은 것(H16 다섯 선지 모두)을 원문 자리로
    s = fix(s); return re.sub(r'(?<=다는) 의 (주장|견해)', r' 〈보기〉의 \1', s) if G == 'H16' else s
ch = [f"{c['label']} {chfix(c['text'])}" for c in it['choices']]
bogi = '> 〈보기〉\n>\n' + '\n'.join('> ' + l for l in bg.split('\n') if l.strip())
item = f"**[문항 1]** {stem}\n\n{bogi}\n\n" + '  \n'.join(ch) + '  \n'
title = d['exam']['title']
body = f"# 지문: {title}\n\n## 지문\n{psg}\n\n## 문항\n{item}"
import os; os.makedirs(f'{O}/{G}', exist_ok=True)
open(f'{O}/{G}/ORIG.txt', 'w', encoding='utf8').write(body.rstrip() + f'\n\n정답: {CIRC[ans - 1]}\n')
open(f'{O}/{G}/orig-sheet.md', 'w', encoding='utf8').write(f'## 지문\n\n{psg}\n\n## 문항\n\n{item}\n\n## 정답\n\n{CIRC[ans - 1]}\n')
print(G, '정답', CIRC[ans - 1], '기호', re.findall(r'[ⓐ-ⓩ㉠-㉭Ⓐ-Ⓩ]', psg), '〈보기〉 기호', re.findall(r'[ⓐ-ⓩ㉠-㉭Ⓐ-Ⓩ]', bg))
