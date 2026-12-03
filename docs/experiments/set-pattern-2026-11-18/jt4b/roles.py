# jt4b 12단계 "개요 (9) 역할 유지" 대조(codex 새 세션, 코드 에이전트가 직접 판정하지 않기 위함). 사용: python3 roles.py
import re, os, subprocess, tempfile, shutil, concurrent.futures as cf
H = os.path.dirname(os.path.abspath(__file__)); BPH = open(H + '/BPH.txt', encoding='utf8').read()
def s9(t):
    i = t.rfind('(9)'); j = t.find('(10)', i); return t[i:j if j > 0 else None].strip()
def run(p):
    D = f'{H}/{p}'; T = tempfile.mkdtemp(prefix=f'jt4broles{p}.')
    open(T + '/BPH.md', 'w', encoding='utf8').write(BPH)
    open(T + '/A_outline.md', 'w', encoding='utf8').write(s9(open(D + '/outline.md', encoding='utf8').read()))
    open(T + '/B_outline2.md', 'w', encoding='utf8').write(s9(open(D + '/outline2.md', encoding='utf8').read()))
    t = open(D + '/chosen.md', encoding='utf8').read(); m = re.search(r'## 분해표\s*\n([\s\S]*?)(?=\n## |\Z)', t)
    open(T + '/C_chosen_table.md', 'w', encoding='utf8').write(m.group(1).strip() if m else '(분해표 없음)')
    pr = '작업 폴더에 BPH.md(원본 정답·경쟁 선지 역할), A_outline.md(개요 (9) 초안), B_outline2.md(수정한 개요 (9)), C_chosen_table.md(최종판의 분해표)가 있다. 이 폴더 파일만 보고 인터넷·API 쓰지 마라. 쉬운 한국어. 묻는 것: 정답과 경쟁 선지의 역할 문장·거짓 자리·거짓을 지우는 데 필요한 것(지문만/〈보기〉만/둘 다)이 A→B→C 로 가며 유지됐는가(유지/바뀜)? 바뀌었다면 어느 단계에서 무엇이 바뀌었는지, 거짓이 생기는 자리(조각/평가 연결)가 바뀌었는지, BPH 의 원본 역할과 C 가 같은지. 맨 위 한 줄: "유지" 또는 "바뀜: 단계".'
    open(T + '/PROMPT.md', 'w', encoding='utf8').write(pr)
    subprocess.run(f'codex exec -m gpt-6.1-sol -s read-only --skip-git-repo-check --ephemeral -C {T} -o {T}/answer.md - < {T}/PROMPT.md', shell=True, capture_output=True, text=True, cwd=T)
    a = open(T + '/answer.md', encoding='utf8').read() if os.path.exists(T + '/answer.md') else '(빈 응답)'; shutil.rmtree(T, ignore_errors=True)
    open(D + '/roles-check.md', 'w', encoding='utf8').write('# 개요 (9) 역할 유지 대조 (codex gpt-6.1-sol, 새 세션)\n\n' + a); return p, a.strip().split('\n')[0][:150]
with cf.ThreadPoolExecutor(2) as ex:
    for r in ex.map(run, ['L1b', 'L2b']): print(r)
