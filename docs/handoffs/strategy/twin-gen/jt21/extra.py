# jt14 점검(codex, 새 세션). 사용: python3 extra.py <판|기출> <문서파일명> <출력파일> bogi|depth|ground|marks|table   (marks = 7-12 〈보기〉 표시 모두 쓰기, table = 7-14 표 형식: 둘 다 스크립트, 0원)
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *
PAN, DOC, OUTP, KIND = sys.argv[1:5]; D = os.path.join(HERE, PAN)
rd = lambda f: open(os.path.join(D, f), encoding='utf8').read()

def _marks_of(bg):
    """〈보기〉에서 표시를 모은다(7-12): 기호 ⓐ-ⓩ ㉠-㉭ ㉮-㉻, 단독 대문자(앞뒤가 영문자가 아닌 것), 표 첫 열의 행 이름(머리 줄·[병합…] 칸 제외). [(표시, 찾을 후보들, 종류)]"""
    out, seen = [], set()
    for m in re.finditer(r'[\u24b6-\u24e9\u3260-\u327b]', bg):
        if m.group(0) not in seen: seen.add(m.group(0)); out.append((m.group(0), [m.group(0)], 'sym'))
    for m in re.finditer(r'(?<![A-Za-z])[A-Z](?![A-Za-z])', bg):
        if m.group(0) not in seen: seen.add(m.group(0)); out.append((m.group(0), [m.group(0)], 'cap'))
    rows = [l for l in bg.split('\n') if l.strip().startswith('|')]
    for l in rows[2:]:
        c0 = l.strip().strip('|').split('|')[0].strip()
        if not c0 or c0.startswith('[') or c0 in seen: continue
        seen.add(c0); toks = c0.split(); cands = [c0]
        if len(toks) > 1 and not re.fullmatch(r'[가-힣]+', toks[-1]): cands.append(toks[-1])   # '소리 A' -> 'A'
        if len(toks) > 1 and re.match(r'\d', toks[0]): cands.append(toks[0])                      # '1차 조사' -> '1차'
        out.append((c0, cands, 'row'))
    return out
def passage_repeats(src):
    """jt14b(V5 §13, E-17): 지문 본문(〈보기〉·문항 제외)에서 같은 기호(ⓐ-ⓩ ㉠-㉭ ㉮-㉻)가 두 번 이상 나오면 ['㉯(2회)', …].
    jt15: (가)(나) 지문이면 (가)·(나) 각각 안에서 센다('(가) ㉯(2회)'). 같은 기호가 (가)와 (나)에 하나씩 있으면: 원본에도 그런 기호가 있으면 보고만(반환에 안 넣음, cross_note 가 적음), 원본에 없으면 실패('(가)(나) 공통 ㉠')."""
    SYM = r'[\u24b6-\u24e9\u3260-\u327b]'; ps = split_parts(sec(src, '## 지문')); out = []
    for k, t in ps.items():
        for m in dict.fromkeys(re.findall(SYM, t)):
            n = t.count(m)
            if n >= 2: out.append((f'({k}) ' if k else '') + f'{m}({n}회)')
    if len(ps) > 1:
        sets = [set(re.findall(SYM, t)) for t in ps.values()]; common_ = sorted(set.intersection(*sets))
        if common_:
            op = os.path.join(HERE, base(PAN), 'ORIG.txt'); osets = [set(re.findall(SYM, t)) for t in split_parts(sec(open(op, encoding='utf8').read(), '## 지문')).values()] if os.path.exists(op) else []
            oc = set.intersection(*osets) if len(osets) > 1 else set()
            out += [f'(가)(나) 공통 {m}' for m in common_ if m not in oc]
    return out
def bogi_marks(src):
    """7-12 결과 줄: '7-12: 통과' 또는 '7-12: 실패 — 안 쓰인 표시 …' 또는 '… — 지문 기호 반복 ㉯(2회)'(둘 다면 '; ' 로 이음)"""
    q = sec(src, '## 문항'); bg = bogi(q); sc = '\n'.join(stem_choices(q)); miss = []; rep = passage_repeats(src)
    for mk, cands, kind in _marks_of(bg):
        if kind == 'cap': ok = bool(re.search(r'(?<![A-Za-z])' + mk + r'(?![A-Za-z])', sc))
        else: ok = any(c in sc for c in cands)
        if not ok: miss.append(mk)
    parts = (['안 쓰인 표시 ' + ', '.join(miss)] if miss else []) + (['지문 기호 반복 ' + ', '.join(rep)] if rep else [])
    return '7-12: 통과' if not parts else '7-12: 실패 — ' + '; '.join(parts)
def table_check(src):
    """7-14 결과 줄: '7-14: 통과' / '7-14: 실패 — 이유' / '7-14: 해당 없음(표 아님)'"""
    tl = [re.sub(r'^>\s*', '', l).strip() for l in bogi(sec(src, '## 문항')).split('\n') if re.match(r'^(>\s*)?\|', l.strip())]
    if len(tl) < 2: return '7-14: 해당 없음(표 아님)'
    cells = [[x.strip() for x in l.strip('|').split('|')] for l in tl]
    if not all(re.fullmatch(r'\s*:?-{3,}:?\s*', c) for c in cells[1]): return '7-14: 실패 — 머리 줄 다음 구분 줄(|---|)이 없음'
    n = len(cells[0])
    if any(len(c) != n for c in cells): return '7-14: 실패 — 줄마다 칸 수가 다름(' + ', '.join(str(len(c)) for c in cells) + ')'
    num = re.compile(r'[±+\-\u2212~]?\d[\d,]*(?:\.\d+)?\s*(?:%P|%p|%|[A-Za-z가-힣°℃/·²³()]+(?:\s+[A-Za-z가-힣°℃/·²³()]+)*)?')
    bad = [c for r in cells for c in r[1:] if re.match(r'[±+\-\u2212~]?\d', c) and not num.fullmatch(c)]
    return '7-14: 통과' if not bad else '7-14: 실패 — 수로 읽히지 않는 칸 ' + ', '.join(repr(b) for b in bad)
src = rd(DOC); SHEET = sheet_of(src); ANS = answer_no(src); assert ANS, '정답 번호 없음'
HEAD = '작업 폴더의 SHEET.md(지문과 〈보기〉 문항)를 보고 아래 검사를 한다. 문항을 고치지 마라. 이 폴더의 파일 말고 다른 파일은 열지 말고 인터넷·API도 쓰지 마라. 쉬운 말로 한국어로 써라.\n\n'
stem = "이 문항의 발문은 " + ("'가장 적절한 것'" if STEM[PAN] == 'pos' else "'적절하지 않은 것'") + "을 묻는다. 출제자가 정한 정답은 " + str(ANS) + "번이다.\n"
files = {'SHEET.md': SHEET}
if KIND in ('marks', 'table'):
    r = bogi_marks(src) if KIND == 'marks' else table_check(src); open(os.path.join(D, OUTP), 'w', encoding='utf8').write(r + '\n'); print(PAN, DOC, r); raise SystemExit(0)
if KIND == 'bogi':
    P = HEAD + stem + "〈보기〉의 문장마다 (가) 그 문장을 쓰는 선지 번호 (나) 출제자가 정답이 아니라고 본 선지 가운데, 이 문장 때문에 정답과 같은 판정(발문 조건에 맞음)으로 읽힐 수 있는 선지가 있는지(있음/없음, 있으면 이유 한 줄)를 표로 적어라. 맨 위 '## 결론'(충돌 없음 / 충돌 있음: 문장과 선지).\n"
    title, pat = '7-7 〈보기〉 문장 충돌', r'충돌 (없음|있음)'
elif KIND == 'depth':
    files['AXIS.md'] = rd('axis.md')
    P = HEAD.replace('SHEET.md(지문과 〈보기〉 문항)를 보고', 'SHEET.md(지문과 〈보기〉 문항)와 AXIS.md([비교 축])를 보고') + stem + "[비교 축]은 출제자가 이 문항의 정답 판정에 필요하다고 정한 대조(또는 중간 고리)다. (1) 이 문항의 정답을 판정할 때 그 대조(중간 고리)를 실제로 거쳐야 하는가, 아니면 더 짧은 길(한 문장, 낱말 대조, 겉모양)로 정해지는가? (2) 닮은 짝이면 두 대상의 겉으로 같은 점이 이 문항에도 실제로 있는가? (3) 정답 판정과 경쟁 선지 판정 중 어느 쪽이 더 많은 단계를 거치는가? 맨 위 '## 결론'(깊이 유지 / 얕아짐: 이유).\n"
    title, pat = '7-8 정답 깊이(신호)', r'(깊이 유지|얕아짐)'
elif KIND == 'ground':
    P = HEAD + stem + f"출제자가 정한 정답은 {ANS}번이다. 지문·〈보기〉 문장을 그대로 인용해 정답이 왜 발문 조건에 맞는지 보여라. 인용만으로 정해지지 않으면 '근거 부족'이라고 적어라. 맨 위 '## 결론'(근거 충분 / 근거 부족).\n"
    title, pat = '정답 근거 재확인', r'근거 (충분|부족)'
else: raise SystemExit('KIND')
a = codex(P, files, f'jt14{PAN}{KIND}.')
assert re.match(pat, concl(a)), KIND + ' 결론 형식: ' + concl(a)[:80]
open(os.path.join(D, OUTP), 'w', encoding='utf8').write(f'# {title} ({DOC}, 의도 정답 {ANS}번, codex gpt-6.1-sol, 새 세션)\n\n' + a.strip() + '\n'); print(PAN, DOC, KIND, concl(a)[:90])
