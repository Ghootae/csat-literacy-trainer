# jt9 공용(jt8/common.py 복사: 잠금 파일 jt9/codex.lock). codex 는 한 번에 한 세션만(파일 잠금). 빈 응답·429·오류면 60초 쉬고 같은 검사만 다시(최대 3번). 그래도 비면 예외(그 판 멈춤).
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
