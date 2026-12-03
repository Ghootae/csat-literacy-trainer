# jt4d 공용. codex 는 한 번에 한 세션만(파일 잠금). 빈 응답·429·오류면 60초 쉬고 같은 검사만 다시(최대 3번). 그래도 비면 예외(그 판 멈춤).
import os, re, subprocess, time, tempfile, shutil, fcntl
HERE = os.path.dirname(os.path.abspath(__file__))
PASSAGE = open(os.path.join(HERE, 'PASSAGE.txt'), encoding='utf8').read().strip()
class EmptyCodex(Exception): pass
def sec(src, h, required=True):
    m = re.search(re.escape(h) + r'\s*\n([\s\S]*?)(?=\n## |\Z)', src)
    if not m:
        assert not required, h; return ''
    return m.group(1).strip()
def bogi_and_choices(item):
    # 〈보기〉 본문: 인용(>) 줄이 있으면 그것, 없으면 '〈보기〉' 표시 줄 뒤 첫 선지 줄 앞의 비어 있지 않은 줄들(S2 가 인용 없이 씀: 12-03 수정). 선지 줄 ①~⑤.
    lines = item.split('\n'); body = []; ch = [l.strip() for l in lines if re.match(r'^[①②③④⑤]', l.strip())]
    for l in lines:
        if l.startswith('>'):
            t = l.lstrip('>').strip().replace('**', '')
            if t and t != '〈보기〉': body.append(t)
    if not body:
        on = False
        for l in lines:
            if re.match(r'^[①②③④⑤]', l.strip()): break
            if on and l.strip(): body.append(l.strip().replace('**', ''))
            if '〈보기〉' in l and not l.startswith('윗글'): on = True
    return ' '.join(body), ch
def codex(prompt, files, prefix):
    with open('/tmp/jt4d-codex.lock', 'w') as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        for t in range(4):
            T = tempfile.mkdtemp(prefix=prefix)
            for n, c in files.items(): open(os.path.join(T, n), 'w', encoding='utf8').write(c)
            pf = T + '/PROMPT.md'; open(pf, 'w', encoding='utf8').write(prompt)
            subprocess.run(f'codex exec -m gpt-6.1-sol -s read-only --skip-git-repo-check --ephemeral -C {T} -o {T}/answer.md - < {pf}', shell=True, capture_output=True, text=True, cwd=T)
            a = open(T + '/answer.md', encoding='utf8').read() if os.path.exists(T + '/answer.md') else ''
            shutil.rmtree(T, ignore_errors=True)
            if a.strip(): return a
            open(os.path.join(HERE, 'codex-retries.log'), 'a', encoding='utf8').write(f'{time.strftime("%H:%M:%S")} {prefix} 빈 응답, 시도 {t+1}/4\n')
            if t < 3: time.sleep(60)
        raise EmptyCodex(prefix)
