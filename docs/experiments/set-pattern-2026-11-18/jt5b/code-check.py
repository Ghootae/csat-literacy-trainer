# jt5b 2단계 코드 점검(0원). 사용(저장소 루트): python3 docs/experiments/set-pattern-2026-11-18/jt5b/code-check.py <rewrite 파일명=rewrite.md>
# a) 길이·문단 수 b) 문항 고정(〈보기〉 숫자 집합, 선지·〈보기〉 낱말 diff 가 낱말 대응표에 있는지) c) 각주 수·용어표 d) E-13
import sys, os, re, difflib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *
DOC = sys.argv[1] if len(sys.argv) > 1 else 'rewrite.md'
J5 = os.path.join(os.path.dirname(HERE), 'jt5')
new = open(os.path.join(HERE, DOC), encoding='utf8').read(); srct = open(SRC_PATH, encoding='utf8').read(); orig = open(os.path.join(J5, 'ORIG.txt'), encoding='utf8').read()
FN = re.compile(r'^\s*([¹²³⁴⁵⁶⁷⁸⁹⁰]|\*\s)')
def body(lines):  # 각주 줄·문단 라벨 뺀 본문 문단들
    ps = [p.strip() for p in lines if p.strip() and not FN.match(p)]
    return [re.sub(r'^\[\d+문단\]\s*', '', p) for p in ps]
def foot(lines): return [p for p in lines if p.strip() and FN.match(p)]
def nospace(ps): return len(re.sub(r'\s+', '', ''.join(ps)))
o_psg = orig[orig.index('### 지문'):orig.index('#### 문항')].replace('### 지문', '')
o_lines = re.split(r'\n\s*\n', o_psg); n_lines = re.split(r'\n\s*\n', sec(new, '## 지문')); s_lines = re.split(r'\n\s*\n', sec(srct, '## 지문'))
ob, nb, sb = body(o_lines), body(n_lines), body(s_lines)
lo, ln, ls = nospace(ob), nospace(nb), nospace(sb); lof = nospace(ob + foot(o_lines)); lnf = nospace(nb + foot(n_lines))
ratio = ln / lo; ok_len = 0.85 <= ratio <= 1.05
out = ['# jt5b 2단계 코드 점검 (0원)\n', '## a) 길이·문단 수\n',
       f'- 지문 본문 글자 수(공백 뺌, 각주·[n문단] 라벨 제외): 원본 {lo} / 고치기 전(SRC) {ls} / 새 지문 {ln}',
       f'- 새/원본 = {ratio:.3f} (허용 0.85~1.05) → ' + ('범위 안' if ok_len else '**길이 벗어남**') + f'; 고치기 전/원본 = {ls/lo:.3f}',
       f'- 참고(각주 포함 글자 수): 원본 {lof} / 새 {lnf} = {lnf/lof:.3f}',
       f'- 문단 수: 원본 {len(ob)} / 고치기 전 {len(sb)} / 새 {len(nb)} → ' + ('통과(원본과 같거나 하나 적음)' if len(ob) - 1 <= len(nb) <= len(ob) else '**문단 수 벗어남**')]
# b)
def qsec(t): return sec(t, '## 문항')
def nums(t): return sorted(set(re.findall(r'\d+(?:\.\d+)?', ' '.join(l for l in qsec(t).split('\n') if l.startswith('>')))))
ns, ss = nums(new), nums(srct)
out += ['\n## b) 문항 고정\n', f'- 〈보기〉 숫자 집합: 새 {ns} / SRC {ss} → ' + ('같음' if ns == ss else '**다름(문항 변경 실패)**')]
tab = sec(new, '## 낱말 대응표'); pairs = []
for l in tab.split('\n'):
    c = [x.strip() for x in l.strip().strip('|').split('|')]
    if len(c) >= 3 and not set(c[0]) <= set('-') and c[0] != '지문 옛 낱말': pairs.append((re.sub(r'\s+', '', c[0]), re.sub(r'\s+', '', c[1])))
def toks(t): return re.sub(r'[|>*]', ' ', qsec(t).replace('〈보기〉', ' 〈보기〉 ')).replace('---', ' ').split()
tn, ts = toks(new), toks(srct)
sm = difflib.SequenceMatcher(None, ts, tn, autojunk=False); bad = []; allch = []
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal': continue
    o, n = re.sub(r'\s+', '', ''.join(ts[i1:i2])), re.sub(r'\s+', '', ''.join(tn[j1:j2])); allch.append((o, n))
    ov = lambda a, b: bool(a) and bool(b) and (a in b or b in a)
    cov = any((ov(o, po) or not o) and (ov(n, pn) or not n) and (o or n) for po, pn in pairs)
    # 한쪽이 빈 경우(삽입·삭제)는 상대편 쪽만 대응표에 있으면 인정
    if not cov: bad.append((o, n))
out.append(f'- SRC 와 달라진 선지·〈보기〉 낱말 구간 {len(allch)}곳: ' + '; '.join(f'`{o}`→`{n}`' for o, n in allch))
out.append('- 낱말 대응표에 없는 변경: ' + ('없음 → 통과' if not bad else '**있음 → 문항 변경 실패**: ' + '; '.join(f'`{o}`→`{n}`' for o, n in bad)))
# c)
fn_new = len(foot(n_lines)); out += ['\n## c) 각주·용어표\n', f'- 새 지문 각주 수: {fn_new} → ' + ('4 이하' if fn_new <= 4 else '**4 넘음**')]
rows = []
for l in sec(new, '## 용어표').split('\n'):
    c = [x.strip() for x in l.strip().strip('|').split('|')]
    if len(c) >= 5 and c[0] not in ('용어',) and not set(c[0]) <= set('-'): rows.append(c)
neg = lambda s: s.startswith('아니오') or s.startswith('없음')
fail = [r[0] for r in rows if neg(r[1]) and neg(r[2]) and neg(r[3]) and r[4].startswith('남김')]
out.append(f'- 용어표 {len(rows)}줄. 사슬 값·선지·학생 앎이 셋 다 아니오/없음인데 \'남김\'인 줄: {len(fail)}' + (' → ' + '; '.join(fail) if fail else ''))
# d)
ch = '\n'.join(l for l in qsec(new).split('\n') if re.match(r'^[①②③④⑤]', l)); chs = re.sub(r'\s+', '', ch)
tl = [l for l in qsec(new).split('\n') if re.match(r'^>\s*\|\s*[㉮㉯㉰]', l)]; vals = sorted({[x.strip() for x in l.strip('> ').strip('|').split('|')][1] for l in tl})
hit = [v for v in vals if v and re.sub(r'\s+', '', v) in chs]
out += ['\n## d) E-13 (〈보기〉 표 유형 칸 낱말 vs 선지 분류 낱말)\n', f'- 유형 칸 낱말: {vals}; 선지에 그대로 나오는 것: ' + (str(hit) + ' → **표시**' if hit else '없음 → 통과')]
open(os.path.join(HERE, 'code-check.md'), 'w', encoding='utf8').write('\n'.join(out) + '\n'); print('\n'.join(out))
open(os.path.join(HERE, 'code-check.status'), 'w').write('FAIL_B' if (ns != ss or bad) else 'OK_B')
