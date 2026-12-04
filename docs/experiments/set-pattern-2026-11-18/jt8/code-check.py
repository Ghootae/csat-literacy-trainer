# jt8 10단계 코드 점검(0원, chosen 기준, e) 〈보기〉 문장표 추가). jt5b/code-check.py 의 a(길이·문단 수), c(각주·용어표 '남김'), d(E-13)만. 멈추지 않고 표시만.
# 사용(저장소 루트): python3 docs/experiments/set-pattern-2026-11-18/jt8/code-check.py <N16|D19>
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *
PAN = sys.argv[1]; D = os.path.join(HERE, PAN)
new = open(os.path.join(D, 'chosen.md'), encoding='utf8').read(); orig = open(os.path.join(D, 'ORIG.txt'), encoding='utf8').read()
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
out = [f'# jt8 {PAN} 10단계 코드 점검 (0원, chosen 기준)\n', '## a) 길이·문단 수\n',
       f'- 지문 본문 글자 수(공백 뺌, 각주·[n문단] 라벨·(가)(나) 표지 제외): 원본 {lo} / 새 {ln}',
       f'- 새/원본 = {ratio:.3f} (jt5b 허용 0.85~1.05: ' + ('범위 안' if 0.85 <= ratio <= 1.05 else '**길이 벗어남**') + '; jt7 쓰기 지시 0.9~1.1: ' + ('범위 안' if 0.9 <= ratio <= 1.1 else '**벗어남**') + ')',
       f'- 문단 수: 원본 {len(ob)} / 새 {len(nb)} → ' + ('통과(원본과 같거나 하나 적음)' if len(ob) - 1 <= len(nb) <= len(ob) else '**문단 수 벗어남**')]
if PAN == 'D19': out.append(f'- 참고(D19 쓰기 지시 공백 포함 1,600~2,100자): 새 지문 공백 포함 글자 수 {len(re.sub(chr(10), "", "".join(nb)))}')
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
bt = sec(new, '## 〈보기〉 문장표', required=False)
out += ['\n## e) 〈보기〉 문장표']
if not bt: out.append('- **〈보기〉 문장표 없음 → 표시**')
else:
    tabs, cur = [], []
    for l in bt.split('\n') + ['']:
        if l.strip().startswith('|'): cur.append(l.strip())
        elif cur: tabs.append(cur); cur = []
    rows = [l for l in (tabs[-1][1:] if tabs else bt.split('\n')) if not set(l) <= set('|-: ')]
    left = [l for l in rows if re.search(r'있음', l.replace('있음/없음', ''))]
    out.append(f'- 문장표 있음(표 {len(tabs)}개, 마지막 표 {len(rows)}줄). 마지막 표에 \'있음\'이 남은 줄: {len(left)}' + (' → **표시**: ' + ' / '.join(left) if left else ''))
open(os.path.join(D, 'code-check.md'), 'w', encoding='utf8').write('\n'.join(out) + '\n'); print('\n'.join(out))
