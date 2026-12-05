# jt10 7-9 코드 점검(0원, jt8/code-check.py 복사. 〈보기〉 문장표 점검 뺌). 길이 0.9~1.1, 문단 수, 각주 수, 용어표 '남김', E-13. 표시 줄은 flags<접미사>.txt.
# 사용(저장소 루트): python3 docs/experiments/set-pattern-2026-11-18/jt10/code-check.py <판> <문서파일명> <접미사>
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *
PAN, DOC = sys.argv[1:3]; SUF = sys.argv[3] if len(sys.argv) > 3 else ''; D = os.path.join(HERE, PAN)
new = open(os.path.join(D, DOC), encoding='utf8').read(); orig = open(os.path.join(D, 'ORIG.txt'), encoding='utf8').read()
FN = re.compile(r'^\s*([¹²³⁴⁵⁶⁷⁸⁹⁰]|\\?\*\s)')
def clean(t):
    t = re.sub(r'^\s*\([가나]\)\s*$', '', t, flags=re.M)
    return re.sub(r'^(\s*(?:[¹²³⁴⁵⁶⁷⁸⁹⁰]|\\?\*\s))', r'\n\1', t, flags=re.M)  # 각주 줄마다 따로 셈
def body(blocks):
    ps = [p.strip() for p in blocks if p.strip() and not FN.match(p)]
    ps = [re.sub(r'^\[\d+문단\]\s*', '', p) for p in ps]; return [p for p in ps if p]
def foot(blocks): return [p for p in blocks if p.strip() and FN.match(p)]
def nospace(ps): return len(re.sub(r'\s+', '', ''.join(ps)))
a = orig.index('## 지문') if '## 지문' in orig and '### 지문' not in orig else orig.index('### 지문')
b = orig.index('## 문항') if '#### 문항' not in orig else orig.index('#### 문항')
o_psg = re.sub(r'^#+ 지문', '', orig[a:b].strip())
ob = body(re.split(r'\n\s*\n', clean(o_psg))); of = foot(re.split(r'\n\s*\n', clean(o_psg)))
nl = re.split(r'\n\s*\n', clean(sec(new, '## 지문'))); nb = body(nl); nf = foot(nl)
lo, ln = nospace(ob), nospace(nb); ratio = ln / lo
flags = []
para_ok = len(nb) == len(ob); len_ok = 0.9 <= ratio <= 1.1
if not len_ok: flags.append(f'길이: 새/원본 = {ratio:.3f} (원본 {lo}자 / 새 {ln}자, 공백 뺌; 허용 0.9~1.1배)')
if not para_ok and PAN != 'PL10': flags.append(f'문단 수: 원본 {len(ob)} / 새 {len(nb)}')
out = [f'# jt10 {PAN} 7-9 코드 점검 (0원, {DOC})\n', '## a) 길이·문단 수\n',
       f'- 지문 본문 글자 수(공백 뺌, 각주·[n문단] 라벨·(가)(나) 표지 제외): 원본 {lo} / 새 {ln}',
       f'- 새/원본 = {ratio:.3f} (0.9~1.1: ' + ('범위 안' if len_ok else '**벗어남**') + ')',
       f'- 문단 수: 원본 {len(ob)} / 새 {len(nb)} → ' + ('원본과 같음' if para_ok else '**다름**')]
out += ['\n## c) 각주·용어표\n', f'- 새 지문 각주 수: {len(nf)} (원본 {len(of)}) → ' + ('4 이하' if len(nf) <= 4 else '**4 넘음**')]
rows = []
for l in sec(new, '## 용어표', required=False).split('\n'):
    c = [x.strip() for x in l.strip().strip('|').split('|')]
    if len(c) >= 5 and c[0] not in ('용어',) and not set(c[0]) <= set('-'): rows.append(c)
neg = lambda s: s.startswith('아니오') or s.startswith('없음')
fail = [r[0] for r in rows if neg(r[1]) and neg(r[2]) and neg(r[3]) and r[4].startswith('남김')]
out.append(f"- 용어표 {len(rows)}줄" + ('' if rows else '(용어표 없음 또는 형식 불일치)') + f". 사슬 값·선지·학생 앎이 셋 다 아니오/없음인데 '남김'인 줄: {len(fail)}" + (' → ' + '; '.join(fail) if fail else ''))
qs = sec(new, '## 문항'); ql = qs.split('\n')
ch = re.sub(r'\s+', '', '\n'.join(l for l in ql if re.match(r'^[①②③④⑤]', l)))
tl = [l for l in ql if re.match(r'^(>\s*)?\|', l)]; vals = set()
for l in tl[2:]:
    cc = [x.strip() for x in re.sub(r'^>\s*', '', l.strip()).strip('|').split('|')]
    if len(cc) > 1 and cc[1]: vals.add(cc[1])
hit = [v for v in sorted(vals) if re.sub(r'\s+', '', v) in ch]
out += ['\n## d) E-13 (〈보기〉 표 유형 칸 낱말 vs 선지 분류 낱말)\n', ('- 〈보기〉에 표 없음 → 해당 없음' if not tl else f'- 유형 칸(두 번째 칸) 낱말: {sorted(vals)}; 선지에 그대로 나오는 것: ' + (str(hit) + ' → **표시**' if hit else '없음 → 통과'))]
if len(nf) > 4: flags.append(f'각주 수: {len(nf)} (4 넘음)')
if fail: flags.append("용어표 '남김' 위반: " + '; '.join(fail))
if hit: flags.append('E-13: 〈보기〉 표 유형 칸 낱말이 선지에 그대로 나옴: ' + ', '.join(hit))
open(os.path.join(D, f'code-check{SUF}.md'), 'w', encoding='utf8').write('\n'.join(out) + '\n')
open(os.path.join(D, f'flags{SUF}.txt'), 'w', encoding='utf8').write(''.join(f + '\n' for f in flags)); print(PAN, DOC, '표시', len(flags))
