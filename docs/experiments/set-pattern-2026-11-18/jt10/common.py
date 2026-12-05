# jt10 공용(jt8/common.py 복사: 잠금 파일 jt10/codex.lock). codex 는 한 번에 한 세션만(파일 잠금). 빈 응답·429·오류면 60초 쉬고 같은 검사만 다시(최대 3번). 그래도 비면 예외(그 판 멈춤).
import os, re, subprocess, time, tempfile, shutil, fcntl
HERE = os.path.dirname(os.path.abspath(__file__))
LOCK = os.path.join(HERE, 'codex.lock')
class EmptyCodex(Exception): pass
def sec(src, h, required=True):
    ms = list(re.finditer(re.escape(h) + r'\s*\n([\s\S]*?)(?=\n## |\Z)', src))
    if not ms:
        assert not required, h; return ''
    return ms[-1].group(1).strip()
def answer_no(src):
    m = re.search(r'[①②③④⑤]|[1-5]', sec(src, '## 정답')); return '①②③④⑤'.index(m.group(0)) + 1 if m and m.group(0) in '①②③④⑤' else (int(m.group(0)) if m else 0)
STEM = {'GS12': 'neg', 'BL': 'neg', 'PL10': 'pos'}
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
