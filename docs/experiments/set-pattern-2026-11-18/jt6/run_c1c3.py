# jt6a: c3 가 K1~K5 를 바꿨는지(c1.md vs BP-gen.md) codex 한 줄 대조. 사용: python3 run_c1c3.py <대상>
import sys, os, subprocess, tempfile, shutil, time
HERE = os.path.dirname(os.path.abspath(__file__)); T = sys.argv[1]; D = os.path.join(HERE, T)
Q = '작업 폴더에 C1.md(설계도 초안)와 C3.md(검토 뒤 고친 설계도)와 ORIG.md(원본 문항)가 있다. 이 폴더의 파일 말고 다른 파일은 열지 말고 인터넷·API도 쓰지 마라. 쉬운 말로 한국어로 써라.\nK1 정답 거짓 자리 / K2 거짓을 지우는 데 필요한 것 / K3 미끼 / K4 경쟁 선지 번호 / K5 경쟁 선지의 실제 판단 종류 — 칸마다 C1과 C3의 내용이 \'같음 / 바뀜\'인지 한 줄(바뀌었으면 무엇이 어떻게 바뀌었는지)로만 답하라.'
log = os.path.join(D, 'codex-runs.log')
for attempt in range(1, 4):
    tmp = tempfile.mkdtemp(prefix=f'jt6c13{T}.')
    shutil.copy(os.path.join(D, 'bp-api/c1.md'), tmp + '/C1.md'); shutil.copy(os.path.join(D, 'bp-api/BP-gen.md'), tmp + '/C3.md'); shutil.copy(os.path.join(D, 'ORIG.txt'), tmp + '/ORIG.md')
    open(tmp + '/PROMPT.md', 'w', encoding='utf8').write(Q)
    r = subprocess.run(f'codex exec -m gpt-6.1-sol -s read-only --skip-git-repo-check --ephemeral -C {tmp} -o {tmp}/answer.md - < {tmp}/PROMPT.md', shell=True, capture_output=True, text=True, cwd=tmp)
    ans = open(tmp + '/answer.md', encoding='utf8').read().strip() if os.path.exists(tmp + '/answer.md') else ''
    shutil.rmtree(tmp, ignore_errors=True)
    open(log, 'a', encoding='utf8').write(f'{time.strftime("%H:%M:%S")} c1-vs-c3 시도 {attempt} exit={r.returncode} 답 {len(ans)}자\n')
    if ans and r.returncode == 0:
        open(os.path.join(D, 'c1-vs-c3.md'), 'w', encoding='utf8').write(ans + '\n'); print(T, 'ok'); sys.exit(0)
    time.sleep(60)
sys.exit(5)
