# jt14 재료 조립(0원): 두 기출의 ORIG.txt·orig-sheet.md. GM7 지문·문항은 suneung_db + data(7번), 〈보기〉는 그림을 직접 열어 옮긴 표(GM7_TABLE). AU17 은 calib-judge/audio-17/BLIND.md 에서 자르고 표 읽기 판을 마크다운 표로.
# 사용(저장소 루트): python3 docs/experiments/set-pattern-2026-11-18/jt14/prep.py
import json, re, os
SP = 'docs/experiments/set-pattern-2026-11-18'; O = SP + '/jt14'; DB = '/Users/mac/Projects/suneung_db/output/'
CIRC = '①②③④⑤'
def passage_db(sid):  # calib-judge/make_blind.py 의 passage_db 와 같음(그 파일은 import 하면 산출물을 쓰므로 함수만 복사)
    d = json.load(open(DB + f'passages/{sid}.json', encoding='utf8')); t = d['full_text']
    marks = sorted([(e['start'], e['symbol']) for e in d['elements'] if e['kind'] == 'phrase' and e.get('symbol')], reverse=True)
    for s, sym in marks: t = t[:s] + sym + t[s:]
    out = []; n = 0
    for l in t.split('\n'):
        l = l.strip()
        if not l: continue
        if l.startswith('*'): out.append(l)
        else: n += 1; out.append(f'[{n}문단] {l}')
    return '\n\n'.join(out)
def write(g, body, ans):
    open(f'{O}/{g}/ORIG.txt', 'w', encoding='utf8').write(body.rstrip() + f'\n\n정답: {ans}\n')
    psg = body[body.index('## 지문') + len('## 지문'):body.index('## 문항')].strip(); item = body[body.index('## 문항') + len('## 문항'):].strip()
    open(f'{O}/{g}/orig-sheet.md', 'w', encoding='utf8').write(f'## 지문\n\n{psg}\n\n## 문항\n\n{item}\n\n## 정답\n\n{ans}\n')
# ── GM7 ──
GM7_TABLE = open(f'{O}/GM7/table-transcribed.md', encoding='utf8').read().strip()   # 그림에서 옮긴 〈보기〉(머리 문장 + 표). 줄마다 '> ' 는 아래에서 붙임
sid = '69c0041afa5063deffe1a036'; num = 7
q = json.load(open(f'{SP}/data/questions/{sid}.json', encoding='utf8')); it = [x for x in q['questions'] if x['number'] == num][0]
a = json.load(open(f'{SP}/data/answers/{sid}.json', encoding='utf8')); ans = [x for x in a['questions'] if x['question_number'] == num][0]['correct_choice']
stem = [b for b in it['prompt_blocks'] if b['type'] == 'stem'][0]['text'].replace('<보기>', '〈보기〉')
ch = [f"{c['label']} {c['text'].replace('<보기>', '〈보기〉')}" for c in it['choices']]
bogi = '\n'.join(('> ' + l).rstrip() for l in ('〈보기〉\n\n' + GM7_TABLE).split('\n'))
body = f"# 지문: {a['title']}\n\n## 지문\n{passage_db(sid)}\n\n## 문항\n**[문항 1]** {stem}\n\n{bogi}\n\n" + '  \n'.join(ch) + '  \n'
write('GM7', body, CIRC[ans - 1]); print('GM7 정답', CIRC[ans - 1])
# ── AU17 ──
L = open(f'{SP}/calib-judge/audio-17/BLIND.md', encoding='utf8').read().split('\n')
s = [i for i, l in enumerate(L) if l.startswith('# 지문:')][0]; q0 = [i for i in range(s, len(L)) if L[i].startswith('## 문항')][0]; e = [i for i in range(q0, len(L)) if L[i].startswith('⑤')][0]
au = L[s:e + 1]
i0 = [i for i, l in enumerate(au) if l.startswith('> (그림: pic-1.png)')][0]; assert au[i0 + 1] == '>'; del au[i0:i0 + 2]
r0 = [i for i, l in enumerate(au) if l.startswith('> [표 읽기 판]')][0]; r1 = [i for i, l in enumerate(au) if l.startswith('> 소리 D:')][0]
rows = [l[2:].split(':', 1) for l in au[r0 + 2:r1 + 1]]   # '소리 A' , ' 150 / 30 / 38 / 38'
assert len(rows) == 4 and au[r0 + 1].startswith('> 행: 소리 / 주파수(Hz) / 소리 크기(dB) / 최소가청강도(dB) / 차폐 문턱값(dB)')
tbl = ['>', '> | 소리 | 주파수(Hz) | 소리 크기(dB) | 최소가청강도(dB) | 차폐 문턱값(dB) |', '> |---|---|---|---|---|'] + ['> | ' + n.strip() + ' | ' + ' | '.join(v.strip() for v in vs.split('/')) + ' |' for n, vs in rows]
au[r0:r1 + 1] = tbl
body = '\n'.join(au).rstrip() + '\n'
assert '결함 표시' not in body and '블라인드' not in body and 'pic-1' not in body and '읽기 판' not in body
write('AU17', body, '⑤'); print('AU17 정답 ⑤')
