# jt14 공용(jt12/common.py 복사: 잠금 파일 jt14/codex.lock). codex 는 한 번에 한 세션만(파일 잠금). 빈 응답·429·오류면 60초 쉬고 같은 검사만 다시(최대 3번). 그래도 비면 예외(그 판 멈춤).
import os, re, subprocess, time, tempfile, shutil, fcntl
HERE = os.path.dirname(os.path.abspath(__file__))
LOCK = os.path.join(HERE, 'codex.lock')
class EmptyCodex(Exception): pass
def sec(src, h, required=True):
    ms = list(re.finditer(r'(?m)^[ \t]*' + re.escape(h) + r'\s*\n([\s\S]*?)(?=\n## |\Z)', src))   # 제목은 줄 맨 앞만(2차: '### 지문' 을 '## 지문' 으로 읽던 오류)
    if not ms:
        assert not required, h; return ''
    return ms[-1].group(1).strip()
def answer_no(src):
    m = re.search(r'[①②③④⑤]|[1-5]', sec(src, '## 정답')); return '①②③④⑤'.index(m.group(0)) + 1 if m and m.group(0) in '①②③④⑤' else (int(m.group(0)) if m else 0)
class _Stem(dict):
    def __getitem__(self, pan): return dict.__getitem__(self, base(pan))
def base(pan): return pan.split('-')[0]
STEM = _Stem({'GM7': 'neg', 'AU17': 'pos', 'CS16': 'neg', 'H16': 'neg', 'L12': 'neg', 'S12': 'pos', 'S11': 'pos'})   # jt24: S11(압전 11번, 긍정 발문 '가장 적절한 것')  # jt21: 새 기출 셋(H16·L12 부정 발문, S12 긍정 발문)
STYLEOF = {'GM7': 'L', 'AU17': 'S', 'CS16': 'H', 'H16': 'H', 'L12': 'L', 'S12': 'S', 'S11': 'S'}
def is_chain(pan):
    """설계도 H절 방식이 사슬이면 True(bp.py 가 {기출}/chain.flag 에 '사슬' 또는 '닮은 짝'을 적음)."""
    p = os.path.join(HERE, base(pan), 'chain.flag'); return os.path.exists(p) and open(p, encoding='utf8').read().strip() == '사슬'
PART_HDR = re.compile(r'^[ \t]*(?:#{1,6}[ \t]*)?\*{0,2}\(([가나])\)\*{0,2}[ \t]*$', re.M)   # jt15: (가)(나) 머리 줄('### (가)', '**(가)**', '(가)')
def split_parts(t):
    """지문 본문을 (가)(나) 머리로 나눈다. {'가': 글, '나': 글}; 머리가 없으면 {'': t}. (jt15)"""
    ms = list(PART_HDR.finditer(t))
    if not ms: return {'': t}
    return {m.group(1): t[m.end(): ms[i + 1].start() if i + 1 < len(ms) else len(t)] for i, m in enumerate(ms)}
def sheet_of(src): return '## 지문\n\n' + sec(src, '## 지문') + '\n\n## 문항\n\n' + sec(src, '## 문항') + '\n'
def rtxt(*p): return open(os.path.join(HERE, *p), encoding='utf8').read()
def concl(text):
    m = re.search(r'## 결론[ \t:]*\s*([^\n]+)', text); return m.group(1).replace('*', '').strip(' -') if m else '?'
def codex(prompt, files, prefix):
    os.makedirs(os.path.dirname(LOCK), exist_ok=True)
    with open(LOCK, 'w') as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        for t in range(5):  # 4번(사이 60초) 뒤에도 비면 5분 쉬고 한 번 더
            T = tempfile.mkdtemp(prefix=prefix)
            for n, c in files.items(): open(os.path.join(T, n), 'w', encoding='utf8').write(c)
            pf = T + '/PROMPT.md'; open(pf, 'w', encoding='utf8').write(prompt)
            subprocess.run(f'codex exec -m gpt-6.1-sol -s read-only --skip-git-repo-check --ephemeral -C {T} -o {T}/answer.md - < {pf}', shell=True, capture_output=True, text=True, cwd=T)
            a = open(T + '/answer.md', encoding='utf8').read() if os.path.exists(T + '/answer.md') else ''
            shutil.rmtree(T, ignore_errors=True)
            if a.strip(): open(os.path.join(HERE, 'codex-runs.log'), 'a', encoding='utf8').write(f'{time.strftime("%H:%M:%S")} {prefix} ok 시도 {t+1}\n'); return a
            open(os.path.join(HERE, 'codex-retries.log'), 'a', encoding='utf8').write(f'{time.strftime("%H:%M:%S")} {prefix} 빈 응답, 시도 {t+1}/5\n')
            if t < 3: time.sleep(60)
            elif t == 3: time.sleep(300)
        raise EmptyCodex(prefix)

def outline_sec(outline_text, n):
    """마지막 '## 개요' 안의 (n) 절."""
    ol = outline_text[outline_text.rfind('## 개요'):]
    m = re.search(r'^#{2,5}[^\n]*\(%d\)[^\n]*\n' % n, ol, re.M); assert m, f'개요 ({n}) 절 없음'
    rest = ol[m.end():]; e = re.search(r'^#{2,3}[ \t]+\**\((?:\d+)\)|^## ', rest, re.M)
    return (m.group(0) + (rest[:e.start()] if e else rest)).strip()
def bogi(question):
    """문항 절에서 발문 다음 줄부터 ① 앞까지(〈보기〉)."""
    ls = question.strip().split('\n'); s = [i for i, l in enumerate(ls) if '?' in l][0]; e = [i for i, l in enumerate(ls) if re.match(r'^(>\s*)?①', l)][0]
    b = '\n'.join(re.sub(r'^>\s?', '', l) for l in ls[s + 1:e]).strip(); assert len(b) > 50; return b
def stem_choices(question):
    ls = [l.rstrip() for l in question.strip().split('\n')]; s = [l for l in ls if '?' in l][0]; ch = [l for l in ls if re.match(r'^[①②③④⑤]', l)]; assert len(ch) == 5, len(ch); return [s.strip()] + ch
def orig_parts(orig):
    a = orig.index('## 지문'); b = orig.index('## 문항'); p = orig[a:b].strip()[len('## 지문'):].strip(); q = orig[b:].strip()[len('## 문항'):].strip()
    return re.sub(r'^\[\d+문단\]\s*', '', p, flags=re.M), re.sub(r'\n+정답:\s*[①②③④⑤]\s*$', '', q).strip()
def flag(text, key):
    m = re.findall(key + r'\s*=\s*\**\s*(없음|있음)', text); return m[-1] if m else '?'
def fh_parts(bp):
    """설계도 형식 확인(새로 만든 설계도만). (F절 '옮길 판단 구조' 부분, H절). 형식이 아니면 AssertionError."""
    F = bp[bp.index('## F.'):bp.index('## G.')]; H = bp[bp.index('## H.'):bp.index('## I.')]
    m = re.search(r'^(#{3,5}|[-*]*[ \t]*\*\*|\d\.)[^\n|]*원본의 구현 사례', F, re.M); assert m, "F절에 '원본의 구현 사례' 부분 머리 없음"
    assert '옮길 판단 구조' in F[:m.start()], "F절에 '옮길 판단 구조' 부분 없음"
    assert re.search(r'^\s*\|.*\|\s*$', F[m.start():], re.M), "'원본의 구현 사례' 표 없음"
    assert '비교 축' in H, "H절에 '비교 축' 없음"
    return F[:m.start()].strip(), H.strip()
def h_axis(bp):
    """설계도에서 (H절, H절 '비교 축' 부분). jt9/run.py 와 같은 방식."""
    h = bp[bp.index('## H.'):bp.index('## I.')]; assert '비교 축' in h, "H절에 '비교 축' 없음"
    hl = h.split('\n'); ids = [i for i, l in enumerate(hl) if '비교 축' in l]; heads = [i for i in ids if re.match(r'^\s*(#{2,5}|[-*]*\s*\*\*)', hl[i])]
    return h.strip(), '\n'.join(hl[(heads or ids)[-1]:]).strip()
