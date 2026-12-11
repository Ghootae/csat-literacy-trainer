# jt16b (2026-12-08): 생성 모델(솔)로 찾기만 세 번 + codex 묶기. 지시문 docs/handoffs/strategy/twin-gen/CLI-jt16b-sol-finder-check.md
# 사용(저장소 루트): python3 -u docs/experiments/set-pattern-2026-11-18/jt16b/find.py T1
# 프롬프트는 jt16/rw.py 찾기와 같은 식(QR2 + NOFILE + '\n[시험지]\n' + sheet_text). 묶기는 jt16/rw.py 의 cluster() 그대로.
import os, sys, subprocess, json, time
from concurrent.futures import ThreadPoolExecutor
SP = 'docs/experiments/set-pattern-2026-11-18'; TG = 'docs/handoffs/strategy/twin-gen'; OUT = f'{SP}/jt16b'
CASES = {'T1': f'{SP}/jt15/CS16-v1/chosen.md', 'T2': f'{SP}/jt13/BL-v1/final-r2.md', 'T3': f'{TG}/jt15/whole-intent/rewrite3.md',
         'O1': f'{SP}/jt13/BL/orig-sheet.md', 'O2': f'{SP}/jt15/CS16/orig-sheet.md'}
CASE = sys.argv[1]; D = f'{OUT}/{CASE}'; os.makedirs(D, exist_ok=True)
sys.argv = ['rw.py', 'CS16-v1']; sys.path.insert(0, f'{SP}/jt16')
import rw   # 함수만 쓴다(rw.py 본문은 __main__ 일 때만 돈다)
def log(*a):
    s = f'{time.strftime("%H:%M:%S")} [{CASE}] ' + ' '.join(str(x) for x in a); print(s, flush=True); open(f'{D}/run.log', 'a', encoding='utf8').write(s + '\n')
class Halt(Exception): pass
def halt(why, code=1): raise Halt(why)
rw.log, rw.halt = log, halt   # jt16 판 폴더에 기록하지 않게
sheet = rw.sheet_text(open(CASES[CASE], encoding='utf8').read())
prompt = rw.RWQ_['QR2'] + rw.NOFILE + '\n[시험지]\n' + sheet
open(f'{D}/find-prompt.md', 'w', encoding='utf8').write(prompt)
def one(x):
    f = f'{D}/find-{x}.md'
    if os.path.exists(f): return 0
    r = subprocess.run(['node', f'{OUT}/rwcall.mjs'], env=dict(os.environ, PAN=CASE, NAME=f'find-{x}', EST='0.1', PROMPT=f'{D}/find-prompt.md', OUTFILE=f), capture_output=True, text=True)
    log(f'find-{x}', (r.stdout.strip().split('\n') or [''])[-1][:160]); return r.returncode
rcs = list(ThreadPoolExecutor(3).map(one, 'abc'))
if any(rcs): log('찾기 실패 rc', rcs); open(f'{D}/STOP.txt', 'w').write(f'찾기 rc {rcs}\n'); sys.exit(1)
finds = [open(f'{D}/find-{x}.md', encoding='utf8').read() for x in 'abc']
try:
    sp, fix = rw.cluster(D, '', finds, sheet, f'b{CASE}')
    log('끝: 2/3 핵심', len(fix))
except Halt as e:
    open(f'{D}/STOP.txt', 'w').write(f'묶기 파싱 실패 2번: {e}\n'); log('묶기 실패', e)
