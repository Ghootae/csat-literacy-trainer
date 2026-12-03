# jt6a 대조: 대상마다 새 codex 세션 둘(한 번에 하나). 빈 응답·오류면 60초 쉬고 같은 검사만 다시(최대 3번). 사용: python3 run_diff.py <대상> <1|2>
import sys, os, subprocess, tempfile, shutil, time, json
HERE = os.path.dirname(os.path.abspath(__file__)); T, K = sys.argv[1], sys.argv[2]; D = os.path.join(HERE, T)
Q = ('두 설계도(API / 손)를 원본 문항에 비추어 비교하라. 작업 폴더에 API.md(API 설계도 전문), HAND.md(손 설계도 B·C·F·H절), ORIG.md(원본 문항)가 있다. 이 폴더의 파일 말고 다른 파일은 열지 말고 인터넷·API도 쓰지 마라. 쉬운 말로 한국어로 써라.\n'
 '아래 칸마다 두 설계도가 적은 것을 한 줄씩 옮기고, \'같음 / 다름\'과 다름이면 어느 쪽이 원본에 더 맞는지(API / 손 / 둘 다 맞음 / 판단 못 함)와 이유 한 줄.\n'
 'K1 정답 거짓 자리 / K2 거짓을 지우는 데 필요한 것 / K3 미끼(정답 착각이 자연스러운 이유, 둘 이상이면 모두) / K4 경쟁 선지 번호 / K5 경쟁 선지의 실제 판단 종류.\n'
 '그 밖에 F절(옮길 뼈대)·D절(지문 금지)에서 한쪽에만 있는 중요한 항목을 최대 3개.')
log = os.path.join(D, 'codex-runs.log'); tries = 0
for attempt in range(1, 4):
    tmp = tempfile.mkdtemp(prefix=f'jt6{T}{K}.')
    shutil.copy(os.path.join(D, 'bp-api/BP-gen.md'), tmp + '/API.md'); shutil.copy(os.path.join(D, 'HAND-BCFH.txt'), tmp + '/HAND.md'); shutil.copy(os.path.join(D, 'ORIG.txt'), tmp + '/ORIG.md')
    open(tmp + '/PROMPT.md', 'w', encoding='utf8').write(Q)
    r = subprocess.run(f'codex exec -m gpt-6.1-sol -s read-only --skip-git-repo-check --ephemeral -C {tmp} -o {tmp}/answer.md - < {tmp}/PROMPT.md', shell=True, capture_output=True, text=True, cwd=tmp)
    ans = open(tmp + '/answer.md', encoding='utf8').read().strip() if os.path.exists(tmp + '/answer.md') else ''
    shutil.rmtree(tmp, ignore_errors=True)
    open(log, 'a', encoding='utf8').write(f'{time.strftime("%H:%M:%S")} diff-{K} 시도 {attempt} exit={r.returncode} 답 {len(ans)}자 {r.stderr[-200:].strip()!r}\n')
    if ans and r.returncode == 0:
        open(os.path.join(D, f'diff-{K}.md'), 'w', encoding='utf8').write(ans + '\n'); print(T, K, 'ok', len(ans), '시도', attempt); sys.exit(0)
    time.sleep(60)
print(T, K, '빈 응답/오류 3번 → 멈춤'); sys.exit(5)
