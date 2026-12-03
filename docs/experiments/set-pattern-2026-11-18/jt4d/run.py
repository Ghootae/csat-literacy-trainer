# jt4d 전체 사슬. 저장소 루트에서: python3 -u docs/experiments/set-pattern-2026-11-18/jt4d/run.py
# codex 는 한 번에 한 세션(common.py 잠금). 검사가 3번 쉬고도 비면 그 판을 멈추고, 빈 결과는 유료 단계에 넘기지 않는다.
import os, re, sys, json, shutil, subprocess, concurrent.futures as cf
J = 'docs/experiments/set-pattern-2026-11-18/jt4d'; C4 = 'docs/experiments/set-pattern-2026-11-18/jt4c'
sys.path.insert(0, J); from common import PASSAGE, sec, EmptyCodex
R_ARM, S_ARM = ['K1r', 'K2r'], ['S1', 'S2']; ALL = R_ARM + S_ARM
stopped = {}; log = lambda *a: print(*a, flush=True)
def stop(p, why): stopped[p] = why; open(f'{J}/{p}/STOP.txt', 'a', encoding='utf8').write(why + '\n'); log(f'[{p}] 멈춤: {why}')
def py(p, script, *args):
    r = subprocess.run(['python3', f'{J}/{script}', *args], capture_output=True, text=True)
    if r.returncode: raise EmptyCodex(f'{script} rc={r.returncode} {r.stderr[-300:]}')
    log(r.stdout.strip().split('\n')[-1][:160])
def api(p, step):
    env = dict(os.environ, PAN=p, STEP=step); r = subprocess.run(['node', f'{J}/call.mjs'], env=env, capture_output=True, text=True); log((r.stdout.strip().split('\n') or [''])[-1][:200])
    return r.returncode
def concl(f):
    m = re.search(r'## 결론\s*\n+([^\n]+)', open(f, encoding='utf8').read()); return m.group(1).strip() if m else '?'
def build_chosen(p, which):
    src = open(f'{J}/{p}/{which}.md', encoding='utf8').read()
    parts = ['## 지문\n\n' + PASSAGE] + [f'## {h}\n\n' + sec(src, '## ' + h) for h in ['문항', '정답', '경쟁 선지', '분해표', '사건표', '크기'] if sec(src, '## ' + h, required=False)]
    open(f'{J}/{p}/chosen.md', 'w', encoding='utf8').write('\n\n'.join(parts) + '\n')
def guarded(p, fn):
    if p in stopped: return
    try: fn()
    except (EmptyCodex, AssertionError, Exception) as e: stop(p, f'{type(e).__name__}: {str(e)[:200]}')
for p in ALL: os.makedirs(f'{J}/{p}', exist_ok=True)
for p, k in zip(R_ARM, ['K1', 'K2']): shutil.copy(f'{C4}/{k}/chosen.md', f'{J}/{p}/base.md')
# 1. R팔 응집 점검(수정 전)
for p in R_ARM: guarded(p, lambda p=p: py(p, 'cohesion.py', f'{J}/{p}/base.md', f'{J}/{p}/cohesion-before.md'))
# 2. 유료 호출 병렬: R팔 응집 수정 2, S팔 쓰기 2
jobs = [(p, 'rev') for p in R_ARM if p not in stopped] + [(p, 'w') for p in S_ARM]
with cf.ThreadPoolExecutor(4) as ex: rcs = list(ex.map(lambda x: api(*x), jobs))
for (p, st), rc in zip(jobs, rcs):
    if rc: stop(p, f'{st} 호출 rc={rc}(형식 실패 4, 비용 멈춤 3, API 실패 2)')
# 3. 점검(수정·쓰기 직후): codex 한 세션씩
def first_checks(p):
    doc = 'revised.md' if p in R_ARM else 'draft.md'; d = f'{J}/{p}/'; coh = 'cohesion-after.md' if p in R_ARM else 'cohesion.md'
    py(p, 'cohesion.py', d + doc, d + coh); py(p, 'size.py', d + doc, d + 'size.md'); py(p, 'check.py', d + doc, d + 'check.md', 'full'); py(p, 'struct.py', p, doc, '')
for p in ALL: guarded(p, lambda p=p: first_checks(p))
# 3d. R팔 결정: 구조 실패 또는 풀이 실패면 revised 를 쓰지 않고 기록
for p in R_ARM:
    if p in stopped: continue
    sc = concl(f'{J}/{p}/struct-check.md'); ck = json.load(open(f'{J}/{p}/check.json'))
    if sc.startswith('구조 통과') and ck.get('s1') and ck.get('s2'): build_chosen(p, 'revised'); log(f'[{p}] 구조 통과·풀이 통과 → revised 채택')
    else: why = f'7b={sc}, 풀이 s1={ck.get("s1")} s2={ck.get("s2")}'; open(f'{J}/{p}/REJECTED.txt', 'w', encoding='utf8').write('revised 를 쓰지 않음(구조 또는 풀이 실패): ' + why + '\n'); stop(p, 'REJECTED ' + why)
# 4. S팔 응집 수정(f)
fj = [p for p in S_ARM if p not in stopped]
with cf.ThreadPoolExecutor(2) as ex: rcs = list(ex.map(lambda p: api(p, 'f'), fj))
for p, rc in zip(fj, rcs):
    if rc: stop(p, f'f 호출 rc={rc}')
# 5. S팔 final 점검 + 되돌림 규칙
def final_checks(p):
    d = f'{J}/{p}/'; py(p, 'cohesion.py', d + 'final.md', d + 'cohesion-final.md'); py(p, 'size.py', d + 'final.md', d + 'size-final.md'); py(p, 'check.py', d + 'final.md', d + 'check-final.md', 'full'); py(p, 'struct.py', p, 'final.md', '-final')
    cd, cf_ = concl(d + 'struct-check.md'), concl(d + 'struct-check-final.md'); which = 'draft' if (cd.startswith('구조 통과') and not cf_.startswith('구조 통과')) else 'final'
    build_chosen(p, which); open(d + 'chosen-source.txt', 'w', encoding='utf8').write(f'draft 7b: {cd} / final 7b: {cf_} / 최종 = {which}' + (' (되돌림)' if which == 'draft' else '') + '\n'); log(p, open(d + 'chosen-source.txt', encoding='utf8').read().strip())
for p in S_ARM: guarded(p, lambda p=p: final_checks(p))
# 6. 마지막 풀이
for p in ALL:
    if os.path.exists(f'{J}/{p}/chosen.md'): guarded(p, lambda p=p: py(p, 'check.py', f'{J}/{p}/chosen.md', f'{J}/{p}/final-solve.md', 'solve2'))
json.dump(stopped, open(f'{J}/stopped.json', 'w'), ensure_ascii=False, indent=1); log('사슬 끝, 멈춘 판:', stopped)
