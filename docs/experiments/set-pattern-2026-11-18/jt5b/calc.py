# jt5b 복사본: 단위 환산(L→m³, cm→m 등) 뒤 같으면 일치로 보도록 대조 보강. D=jt5b 폴더.
# jt5 검사 5 계산 검산. 사용: python3 calc.py <판> <문서파일명> <접미사: ''|-final>. 풀이지(지문·문항)만 새 세션에 줌, 코드로 draft 의 '## 계산표' 숫자와 대조.
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *
PAN, DOC, suf = sys.argv[1], sys.argv[2], (sys.argv[3] if len(sys.argv) > 3 else ''); D = HERE
src = open(os.path.join(D, DOC), encoding='utf8').read(); tab = sec(src, '## 계산표', required=False)
if not re.search(r'\d', tab):
    open(os.path.join(D, f'calc{suf}.md'), 'w', encoding='utf8').write('# 검사 5 계산 검산\n\n(계산표 없음 → 검사 건너뜀)\n'); print(PAN, suf, '계산표 없음'); sys.exit(0)
SHEET = '## 지문\n\n' + sec(src, '## 지문') + '\n\n## 문항\n\n' + sec(src, '## 문항') + '\n'
HEAD = '작업 폴더의 SHEET.md(지문과 〈보기〉 문항)를 보고 아래 검사를 한다. 문항을 고치지 마라. 이 폴더의 파일 말고 다른 파일은 열지 말고 인터넷·API도 쓰지 마라. 쉬운 말로 한국어로 써라.\n\n'
P5 = HEAD + '[검사 5 계산 검산]\n〈보기〉의 값으로 지문의 정의식을 따라 대상마다 중간값과 결과값을 계산하고, 결과값의 뜻(지문 표현)으로 대상을 순서 지어라.\n마지막에 아래 형식의 요약 블록을 이 형식 그대로 적어라(코드가 읽는다). 시작 줄은 "### 계산 요약", 이어서 대상마다 한 줄: `대상=<이름> ; 중간값=<수, 여러 개면 쉼표로> ; 결과값=<수>` (수는 숫자만, 단위·설명 없이). 그 아래 한 줄: `순서: <지문 표현으로 대상을 순서 지은 결과>`.'
a = codex(P5, {'SHEET.md': SHEET}, f'jt5b{PAN}calc.')
def nums(t):
    o = []
    for m in re.finditer(r'(\d+(?:,\d{3})*(?:\.\d+)?)\s*/\s*(\d+(?:\.\d+)?)|(\d+(?:,\d{3})*(?:\.\d+)?)', t):
        if m.group(1): x, y = float(m.group(1).replace(',', '')), float(m.group(2)); o += [x / y if y else x, x, y]
        else: o.append(float(m.group(3).replace(',', '')))
    return o
tn = nums(tab); cl = []; blk = a[a.rfind('### 계산 요약'):] if '### 계산 요약' in a else ''
for l in blk.split('\n'):
    if l.strip().startswith('대상='):
        for key in ('중간값', '결과값'):
            m = re.search(key + r'=([^;]*)', l)
            if m: cl += [(l.split(';')[0].strip(), key, v) for v in nums(m.group(1))]
UNIT = [10.0 ** e for e in range(-3, 4)]  # 단위 환산(L↔m³ 1000배, cm↔m 100배 등): 10의 거듭제곱 배 뒤 같으면 같은 값
bad = [f'{t} {k} {v:g} 이(가) 초안 계산표에 없음' for t, k, v in cl if not any(abs(v * u - x) <= 1e-3 * max(1, abs(x)) for x in tn for u in UNIT)]
if not blk or not cl: bad = ['검산 요약 블록을 읽지 못함(codex 출력 형식)'] 
open(os.path.join(D, f'calc{suf}.md'), 'w', encoding='utf8').write('# 검사 5 계산 검산 (codex gpt-6.1-sol, 새 세션)\n\n' + a.strip() + '\n\n## 코드 대조 (' + DOC + ' 의 ## 계산표 숫자와)\n\n' + ('계산 불일치: ' + '; '.join(bad) if bad else '일치(검산 값 %d개 모두 계산표에 있음)' % len(cl)) + '\n')
mf = os.path.join(D, f'calc-mismatch{suf}.txt')
if bad: open(mf, 'w', encoding='utf8').write('; '.join(bad))
elif os.path.exists(mf): os.remove(mf)
print(PAN, suf, '계산 불일치' if bad else '계산 일치', bad[:2])
