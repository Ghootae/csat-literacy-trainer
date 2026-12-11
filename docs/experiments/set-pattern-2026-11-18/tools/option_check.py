# 선지별 정오 점검 (절차 21-3, 0원). 찾기 세 번의 '## 풀이'에 적힌 선지별 판정을
# 발문('적절한 것'/'적절하지 않은 것') + 정답 번호로 정해지는 원래 정오와 맞대어, 선지마다 어긋난 읽기 수를 센다.
# 사용: from option_check import expected, judged, mismatch
#       python3 option_check.py <판.md> <find-a.md> <find-b.md> <find-c.md>   (점검만)
import re, sys
CI = '①②③④⑤'
def _sec(t, h):
    m = re.search(r'(?ms)^##\s*' + h + r'\s*$(.*?)(?=^##\s|\Z)', t); return m.group(1) if m else ''
def stem_negative(board):
    """발문이 '적절하지 않은 것'을 묻는가. 〈보기〉·선지 앞의 첫 물음 줄만 본다."""
    q = _sec(board, '문항')
    for line in q.split('\n'):
        s = line.strip()
        if not s or s.startswith('>') or s.startswith('|'): continue
        if '?' in s or s.endswith('것은'):
            return bool(re.search(r'(적절하지\s*않은|옳지\s*않은|알맞지\s*않은|맞지\s*않는)', s))
    raise ValueError('발문 줄을 못 찾음')
def answer_no(board):
    d = re.search(r'[①②③④⑤]', _sec(board, '정답')); return CI.index(d.group(0)) + 1 if d else None
def expected(board):
    """선지 번호 → True(적절) / False(적절하지 않음)"""
    neg, a = stem_negative(board), answer_no(board)
    if a is None: raise ValueError('정답 번호 없음')
    return {i: ((i != a) if neg else (i == a)) for i in range(1, 6)}
def judged(find):
    """찾기 출력 '## 풀이' → 선지 번호 → True/False (못 읽은 선지는 빠짐)"""
    out = {}
    for line in _sec(find, '풀이').split('\n'):
        m = re.match(r'\s*[-*]?\s*\**\s*([①②③④⑤])\s*\**\s*[:：.]?\s*\**\s*(적절하지\s*않음|적절하지\s*않다|부적절|적절함|적절하다|적절)', line)
        if m: out[CI.index(m.group(1)) + 1] = not re.search(r'않|부적절', m.group(2))
    return out
def mismatch(board, finds):
    """선지 번호 → (어긋난 읽기 수, 못 읽은 읽기 수)"""
    exp = expected(board); js = [judged(f) for f in finds]; out = {}
    for i in range(1, 6):
        bad = sum(1 for j in js if i in j and j[i] != exp[i]); miss = sum(1 for j in js if i not in j)
        out[i] = (bad, miss)
    return out
def flags(board, finds, base=None, k=2):
    """새로 k번 이상 어긋난 선지 목록. base = 고치기 전 mismatch 결과(그때 이미 k번 이상이던 선지는 뺌)."""
    mm = mismatch(board, finds)
    return [i for i, (b, _) in mm.items() if b >= k and not (base and base[i][0] >= k)], mm
def spot(i, b, n, board):
    exp = expected(board)
    return {'k': b, 'where': f'선지 {CI[i-1]}', 'kind': 'B 논리 연결', 'quote': f'선지 {CI[i-1]}',
            'body': f'- 인용: 선지 {CI[i-1]}\n- 자리: 선지 {CI[i-1]}\n- 종류: B 논리 연결\n- 읽은 이들의 말: 고친 뒤 세 읽기 중 {b}번이 이 선지를 원래 정오({"적절" if exp[i] else "적절하지 않음"})와 반대로 판정했다. 고치다 이 선지가 기대던 근거가 흔들렸는지 보고, 원래 정오가 한 갈래로 나오게 고친다.'}
if __name__ == '__main__':
    b = open(sys.argv[1], encoding='utf8').read(); fs = [open(f, encoding='utf8').read() for f in sys.argv[2:]]
    print('원래 정오:', {CI[i-1]: ('적절' if v else '부적절') for i, v in expected(b).items()})
    for i, (bad, miss) in mismatch(b, fs).items(): print(f'{CI[i-1]} 어긋남 {bad}/{len(fs)}' + (f' (못 읽음 {miss})' if miss else ''))
