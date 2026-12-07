# jt14 7-9 코드 점검(0원, jt10 복사). 길이 0.9~1.1(원본 대비; 4번째 인자가 있으면 그 판 대비도), 문단 수는 승인된 개요의 쌍둥이 문단 수(paras.txt) 기준, 각주, 용어표 '남김', E-13, 〈보기〉 크기(원본 1.1배 상한, 공백 뺌). 표시는 flags<접미사>.txt, E-13 은 e13<접미사>.txt.
# 사용(저장소 루트): python3 docs/experiments/set-pattern-2026-11-18/jt15/code-check.py <판> <문서파일명> <접미사> [전 판]
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *
PAN, DOC = sys.argv[1:3]; SUF = sys.argv[3] if len(sys.argv) > 3 else ''; D = os.path.join(HERE, PAN)
new = open(os.path.join(D, DOC), encoding='utf8').read(); orig = open(os.path.join(HERE, base(PAN), 'ORIG.txt'), encoding='utf8').read()
PARAS = int(open(os.path.join(D, os.environ.get('PARASFILE', 'paras.txt'))).read())
PPF = os.path.join(D, os.environ.get('PARASFILE', 'paras.txt').replace('paras', 'paras-parts'))   # jt15: (가)(나) 따로 개요 문단 수 '가=4 나=4'
PPARTS = dict((x[0], int(x[2:])) for x in open(PPF, encoding='utf8').read().split()) if os.path.exists(PPF) else {}
FN = re.compile(r'^\s*([¹²³⁴⁵⁶⁷⁸⁹⁰]|\\?\*\s)')
def clean(t):
    t = re.sub(r'^\s*\([가나]\)\s*$', '', t, flags=re.M)
    return re.sub(r'^(\s*(?:[¹²³⁴⁵⁶⁷⁸⁹⁰]|\\?\*\s))', r'\n\1', t, flags=re.M)  # 각주 줄마다 따로 셈
def body(blocks):
    ps = [p.strip() for p in blocks if p.strip() and not FN.match(p)]
    ps = [re.sub(r'^\[\d+문단\]\s*', '', p) for p in ps]; return [p for p in ps if p]
def foot(blocks): return [p for p in blocks if p.strip() and FN.match(p)]
def nospace(ps): return len(re.sub(r'\s+', '', ''.join(ps)))
def pparas(psg):
    """jt15: 지문 → ({부분: 본문 문단 목록}, 각주 목록). (가)(나) 머리가 없으면 부분 ''."""
    d = {}; fo = []
    for k, t in split_parts(psg).items():
        bl = re.split(r'\n\s*\n', clean(t)); d[k] = body(bl); fo += foot(bl)
    return d, fo
a = orig.index('## 지문') if '## 지문' in orig and '### 지문' not in orig else orig.index('### 지문')
b = orig.index('## 문항') if '#### 문항' not in orig else orig.index('#### 문항')
o_psg = re.sub(r'^#+ 지문', '', orig[a:b].strip())
opd, of = pparas(o_psg); npd, nf = pparas(sec(new, '## 지문'))
ob = [p for v in opd.values() for p in v]; nb = [p for v in npd.values() for p in v]; PARTED = len(opd) > 1
lo, ln = nospace(ob), nospace(nb); ratio = ln / lo
flags = []
para_ok = len(nb) == PARAS; len_ok = 0.9 <= ratio <= 1.1
sig = []   # jt15: (가)(나) 따로 어긋남은 신호(표시 아님)
if PARTED:
    exp = {k: PPARTS.get(k, len(v)) for k, v in opd.items()}
    if set(npd) != set(opd): para_ok = False; flags.append(f'(가)(나) 머리: 원본 {sorted(opd)} / 새 {sorted(npd)}')
    else:
        pc = {k: len(v) for k, v in npd.items()}
        if pc != exp: para_ok = False; flags.append(f'문단 수 (가)(나) 따로: 개요 {exp} / 새 {pc}')
        for k in opd:
            r_ = nospace(npd[k]) / nospace(opd[k])
            if not 0.9 <= r_ <= 1.1: sig.append(f'({k}) 길이 새/원본 = {r_:.3f} (원본 {nospace(opd[k])}자 / 새 {nospace(npd[k])}자; 0.9~1.1 밖, 신호)')
if not len_ok: flags.append(f'길이: 새/원본 = {ratio:.3f} (원본 {lo}자 / 새 {ln}자, 공백 뺌; 허용 0.9~1.1배)')
if not para_ok: flags.append(f'문단 수: 개요 기능 구성표 {PARAS} / 새 {len(nb)}')
out = [f'# jt14 {PAN} 7-9 코드 점검 (0원, {DOC})\n', '## a) 길이·문단 수\n',
       f'- 지문 본문 글자 수(공백 뺌, 각주·[n문단] 라벨·(가)(나) 표지 제외): 원본 {lo} / 새 {ln}',
       f'- 새/원본 = {ratio:.3f} (0.9~1.1: ' + ('범위 안' if len_ok else '**벗어남**') + ')',
       f'- 문단 수: 원본 {len(ob)} / 개요 {PARAS} / 새 {len(nb)} → ' + ('개요와 같음' if para_ok else '**개요와 다름**')]
if PARTED:
    out.append('- (가)(나) 따로: ' + ' / '.join(f'({k}) 문단 원본 {len(opd[k])} 새 {len(npd.get(k, []))} · 글자 원본 {nospace(opd[k])} 새 {nospace(npd.get(k, []))}' for k in opd))
    out += ['- ' + x for x in sig] or ['- (가)(나) 따로 길이: 둘 다 0.9~1.1 안(신호 없음)']
bs = lambda q: len(re.sub(r'[\s|\-]', '', bogi(q)))
bo = bs(orig_parts(orig)[1]); bn = bs(sec(new, '## 문항'))
out.append(f'- 〈보기〉 크기(공백·표 선 뺌): 원본 {bo} / 새 {bn} = {bn / bo:.3f}' + ('' if bn <= bo * 1.1 else ' (**1.1배 넘음**)'))
if bn > bo * 1.1: flags.append(f'〈보기〉 크기: 새/원본 = {bn / bo:.3f} (상한 1.1배)')
if len(sys.argv) > 4:
    pv = open(os.path.join(D, sys.argv[4]), encoding='utf8').read(); pb = [p for v in pparas(sec(pv, '## 지문'))[0].values() for p in v]
    out.append(f'- 다시 쓰기 전 대비 지문 길이: {ln / nospace(pb):.3f} (전 {nospace(pb)}자), 문단 수 전 {len(pb)} / 후 {len(nb)}, 〈보기〉 크기 {bn / bs(sec(pv, "## 문항")):.3f}')
out += ['\n## c) 각주·용어표\n', f'- 새 지문 각주 수: {len(nf)} (원본 {len(of)}) → ' + ('4 이하' if len(nf) <= 4 else '**4 넘음**')]
rows = []
for l in sec(new, '## 용어표', required=False).split('\n'):
    c = [x.strip() for x in l.strip().strip('|').split('|')]
    if len(c) >= 5 and c[0] not in ('용어',) and not set(c[0]) <= set('-'): rows.append(c)
neg = lambda s: s.startswith('아니오') or s.startswith('없음')
fail = [r[0] for r in rows if neg(r[1]) and neg(r[2]) and neg(r[3]) and r[4].startswith('남김')]
out.append(f"- 용어표 {len(rows)}줄" + ('' if rows else '(용어표 없음 또는 형식 불일치)') + f". 사슬 값·선지·학생 앎이 셋 다 아니오/없음인데 '남김'인 줄: {len(fail)}" + (' → ' + '; '.join(fail) if fail else ''))
def e13_hits(qs):
    ql = qs.split('\n'); ch = re.sub(r'\s+', '', '\n'.join(l for l in ql if re.match(r'^[①②③④⑤]', l)))
    tl = [l for l in ql if re.match(r'^(>\s*)?\|', l)]; vals = set()
    for l in tl[2:]:
        cc = [x.strip() for x in re.sub(r'^>\s*', '', l.strip()).strip('|').split('|')]
        if len(cc) > 1 and cc[1] and not cc[1].startswith('[병합') and not re.match(r'\d', cc[1]) and len(re.sub(r'\s+', '', cc[1])) >= 2: vals.add(cc[1])   # jt15(jt14c 오탐 고침): 숫자로 시작하는 칸(숫자만 포함)·한 글자 낱말은 뺀다
    return tl, vals, [v for v in sorted(vals) if re.sub(r'\s+', '', v) in ch]
tl, vals, hit = e13_hits(sec(new, '## 문항'))
hit_orig = e13_hits(orig_parts(orig)[1])[2]   # jt14 해석: 원본도 같은 낱말에서 걸리면(행 이름이 선지에 쓰이는 표) 그 낱말은 표시하지 않고 보고만
hit_report = [v for v in hit if v in hit_orig]; hit = [v for v in hit if v not in hit_orig]
out += ['\n## d) E-13 (〈보기〉 표 유형 칸 낱말 vs 선지 분류 낱말)\n', ('- 〈보기〉에 표 없음 → 해당 없음' if not tl else f'- 유형 칸(두 번째 칸) 낱말: {sorted(vals)}; 선지에 그대로 나오는 것: ' + (str(hit) + ' → **표시**' if hit else '없음 → 통과') + (f'; 원본도 같아 보고만: {hit_report}' if hit_report else ''))]
if len(nf) > 4: flags.append(f'각주 수: {len(nf)} (4 넘음)')
if fail: flags.append("용어표 '남김' 위반: " + '; '.join(fail))
open(os.path.join(D, f'e13{SUF}.txt'), 'w', encoding='utf8').write(('E-13: 〈보기〉 표 유형 칸 낱말이 선지에 그대로 나옴: ' + ', '.join(hit) + '\n') if hit else '')
open(os.path.join(D, f'code-check{SUF}.md'), 'w', encoding='utf8').write('\n'.join(out) + '\n')
open(os.path.join(D, f'flags{SUF}.txt'), 'w', encoding='utf8').write(''.join(f + '\n' for f in flags)); print(PAN, DOC, '표시', len(flags))
