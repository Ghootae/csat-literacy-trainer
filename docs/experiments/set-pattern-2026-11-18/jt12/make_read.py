# jt12 읽기 묶음(블라인드). 기출마다 원본 → 판들. 8b 채택 판은 전·후를 가/나로 섞음(seed 20261212-판). VERS 에 있는 판만(1차 = v1 셋). 사용(저장소 루트): python3 docs/experiments/set-pattern-2026-11-18/jt12/make_read.py [v1 v2]
import os, re, sys, random, subprocess
SP = 'docs/experiments/set-pattern-2026-11-18'; O = SP + '/jt12'
sys.path.insert(0, O); from common import *
CI = '①②③④⑤'
VERS = sys.argv[1:] or ['v1']
rd = lambda p: open(p, encoding='utf8').read()
ex = os.path.exists
def explain(pan, doc, out, comp):
    if not ex(f'{O}/{pan}/{out}'):
        r = subprocess.run(['python3', f'{O}/explain.py', pan, doc, out, str(comp)], capture_output=True, text=True); print(r.stdout.strip()[-100:])
        assert r.returncode == 0, r.stderr[-500:]
    return rd(f'{O}/{pan}/{out}').strip()
def clean(p): return re.sub(r'^\[\d+문단\]\s*', '', p.strip(), flags=re.M)
def parts(src):
    p, q = sec(src, '## 지문'), sec(src, '## 문항'); q = re.sub(r'\n+정답:\s*[①②③④⑤]\s*$', '', q)
    sc = stem_choices(q); b = [l for l in bogi(q).split('\n') if not re.match(r'^[\s*#]*[〈<＜]\s*보\s*기\s*[〉>＞][\s*]*$', l)]
    stem = re.sub(r'^\**\[문항\s*\d*\]\**\s*', '', sc[0]).strip()
    quote = '\n'.join(('> ' + l).rstrip() for l in '\n'.join(b).strip().split('\n'))
    return clean(p), '> 〈보기〉\n>\n' + quote, stem + '\n\n' + '  \n'.join(sc[1:])
def comp_of(src): return CI.index(re.search(r'[①②③④⑤]', sec(src, '## 경쟁 선지')).group(0)) + 1
def orig_comp(g):
    bp = rd(f'{O}/{g}/BP.md'); H = bp[bp.index('## H.'):bp.index('## I.')]
    m = re.search(r'^#{3,5}[^\n]*경쟁[^\n①-⑤]*([①②③④⑤])', H, re.M) or re.search(r'경쟁\s*(?:선지|오답)[^\n①-⑤]{0,20}([①②③④⑤])', H); assert m, f'{g} BP 의 H절에서 경쟁 선지 번호를 못 읽음'
    return CI.index(m.group(1)) + 1
BLANK = '[원본 근접 / 쓸 만함 / 안 됨]'
NAMES = {'GS12': '기출 1 (인문)', 'BL': '기출 2 (사회·법)', 'PL10': '기출 3 (과학)'}
out = ['# 읽기 묶음 jt12: 기출 셋의 쌍둥이 (Ghootae 용, 블라인드)\n', "기출마다 원본이 한 번 나오고 그 뒤에 새로 만든 판들이 옵니다. 글이 가·나 둘인 판은 발문·선지가 같고 지문·〈보기〉만 다릅니다. 해설은 그 글로 따로 썼습니다. 판마다 끝의 빈칸을 채워 주세요.\n", '---\n']
key, missing = ['# jt12 읽기 묶음 키 (seed 20261212-판)\n'], []
for g in ['GS12', 'BL', 'PL10']:
    out.append(f'## {NAMES[g]}\n')
    os_ = rd(f'{O}/{g}/orig-sheet.md')
    p, b, q = parts(os_)
    oe = explain(g, 'orig-sheet.md', 'explain-orig.md', orig_comp(g))
    out += ['### 원본\n', '#### 지문\n', p + '\n', '#### 문항\n', b + '\n', q + '\n', '#### 정답 · 해설\n', oe + '\n']
    for v in VERS:
        n = int(v[1:]); pan = f'{g}-{v}'; D = f'{O}/{pan}'
        if not ex(f'{D}/chosen.md') or ex(f'{D}/STOP.txt'): missing.append(f'{NAMES[g]} 판 {n}'); continue
        src = rd(f'{D}/chosen.md'); adopted = ex(f'{D}/8b-result.txt') and rd(f'{D}/8b-result.txt').startswith('채택') and rd(f'{D}/chosen-source.txt').startswith('post8b')
        out.append(f'### 판 {n}\n')
        if adopted:
            docs = [('pre', 'pre8b.md'), ('post', 'chosen.md')]; random.Random(f'20261212-{pan}').shuffle(docs)
            items = []
            for lab, (kind, doc) in zip(['가', '나'], docs):
                s = rd(f'{D}/{doc}'); items.append((lab, parts(s), explain(pan, doc, f'explain-{lab}.md', comp_of(s))))
                key.append(f'- {NAMES[g]} 판 {n} ({pan}) {lab} = {"다시 쓰기 전(" + doc + ")" if kind == "pre" else "다시 쓴 뒤(" + doc + ")"}')
            assert items[0][1][2] == items[1][1][2], f'{pan} 가·나 발문·선지가 다름'
            for lab, (p, b, q), e in items: out += [f'#### {lab} — 지문\n', p + '\n', f'#### {lab} — 〈보기〉\n', b + '\n']
            out += ['#### 발문 · 선지 (가·나 공통)\n', items[0][1][2] + '\n']
            for lab, _, e in items: out += [f'#### {lab} — 정답 · 해설\n', e + '\n']
            out.append(f'**이 판 답하기:** 가: {BLANK} ___ · 나: {BLANK} ___ · 더 나은 쪽: 가 / 나 ___ · 한 줄 메모: ___\n')
        else:
            p, b, q = parts(src); e = explain(pan, 'chosen.md', 'explain.md', comp_of(src))
            key.append(f'- {NAMES[g]} 판 {n} ({pan}) 한 판 = chosen.md')
            out += ['#### 지문\n', p + '\n', '#### 문항\n', b + '\n', q + '\n', '#### 정답 · 해설\n', e + '\n', f'**이 판 답하기:** {BLANK} ___ · 한 줄 메모: ___\n']
    out.append('---\n')
out += ['## 실리지 않은 판\n', '\n'.join('- ' + x for x in missing) if missing else '- 없음']
t = '\n'.join(out) + '\n'
open(SP + '/READ-jt12-ghootae.md', 'w', encoding='utf8').write(t)
open(O + '/KEY-read.md', 'w', encoding='utf8').write('\n'.join(key) + '\n')
print('금칙어:', [w for w in ('jt1', 'jt9', 'pre8b', 'v4', 'V4', 'post8b', 'chosen', 'draft', 'final', '다시 쓰', 'codex', '설계도', 'H절', '시비', '8b') if w in t.split('\n', 1)[1]])  # 제목 줄(jt12)은 뺌
print('빈칸 수:', t.count('이 판 답하기'), '/ 실리지 않은 판:', len(missing))
