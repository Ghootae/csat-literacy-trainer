# jt4c 공용: 문서 구역 읽기, 〈보기〉 추출, codex 실행(새 세션, 빈 응답이면 기다렸다 최대 5번)
import os, re, subprocess, time, tempfile, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
PASSAGE = open(os.path.join(HERE, 'PASSAGE.txt'), encoding='utf8').read().strip()
def sec(src, h, required=True):
    m = re.search(re.escape(h) + r'\s*\n([\s\S]*?)(?=\n## |\Z)', src)
    if not m:
        assert not required, h; return ''
    return m.group(1).strip()
def bogi_and_choices(item):
    # item = '## 문항' 구역 본문. 〈보기〉 본문(인용 줄)과 선지 줄들을 돌려준다.
    lines = item.split('\n'); body = []; ch = []
    for l in lines:
        if l.startswith('>'):
            t = l.lstrip('>').strip()
            if t and t != '〈보기〉': body.append(t)
        elif re.match(r'^[①②③④⑤]', l.strip()): ch.append(l.strip())
    return ' '.join(body), ch
def codex(prompt, files, prefix):
    for t in range(5):
        T = tempfile.mkdtemp(prefix=prefix)
        for n, c in files.items(): open(os.path.join(T, n), 'w', encoding='utf8').write(c)
        pf = T + '/PROMPT.md'; open(pf, 'w', encoding='utf8').write(prompt)
        subprocess.run(f'codex exec -m gpt-6.1-sol -s read-only --skip-git-repo-check --ephemeral -C {T} -o {T}/answer.md - < {pf}', shell=True, capture_output=True, text=True, cwd=T)
        a = open(T + '/answer.md', encoding='utf8').read() if os.path.exists(T + '/answer.md') else ''
        shutil.rmtree(T, ignore_errors=True)
        if a.strip(): return a
        time.sleep(30 * (t + 1))
    return ''
