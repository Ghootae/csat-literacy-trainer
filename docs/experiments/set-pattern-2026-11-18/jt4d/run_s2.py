# jt4d S2 재개: run.py 에서 S2 가 cohesion.py 의 〈보기〉 추출 실패(인용 없는 형식)로 멈췄다. 추출기를 고친 뒤 S2 의 draft.md(이미 생성, 다시 쓰지 않음)부터 S팔 나머지 단계만 같은 순서로 진행.
import os, re, sys, json
J = 'docs/experiments/set-pattern-2026-11-18/jt4d'; sys.path.insert(0, J)
src = open(f'{J}/run.py', encoding='utf8').read()
head = src[:src.index("for p in ALL: os.makedirs")]
exec(head)
p = 'S2'
def first():
    d = f'{J}/{p}/'; py(p, 'cohesion.py', d + 'draft.md', d + 'cohesion.md'); py(p, 'size.py', d + 'draft.md', d + 'size.md'); py(p, 'check.py', d + 'draft.md', d + 'check.md', 'full'); py(p, 'struct.py', p, 'draft.md', '')
guarded(p, first)
if p not in stopped:
    rc = api(p, 'f')
    if rc: stop(p, f'f 호출 rc={rc}')
def final_checks(p):
    d = f'{J}/{p}/'; py(p, 'cohesion.py', d + 'final.md', d + 'cohesion-final.md'); py(p, 'size.py', d + 'final.md', d + 'size-final.md'); py(p, 'check.py', d + 'final.md', d + 'check-final.md', 'full'); py(p, 'struct.py', p, 'final.md', '-final')
    cd, cf_ = concl(d + 'struct-check.md'), concl(d + 'struct-check-final.md'); which = 'draft' if (cd.startswith('구조 통과') and not cf_.startswith('구조 통과')) else 'final'
    build_chosen(p, which); open(d + 'chosen-source.txt', 'w', encoding='utf8').write(f'draft 7b: {cd} / final 7b: {cf_} / 최종 = {which}' + (' (되돌림)' if which == 'draft' else '') + '\n'); log(p, open(d + 'chosen-source.txt', encoding='utf8').read().strip())
guarded(p, lambda: final_checks(p))
if os.path.exists(f'{J}/{p}/chosen.md'): guarded(p, lambda: py(p, 'check.py', f'{J}/{p}/chosen.md', f'{J}/{p}/final-solve.md', 'solve2'))
log('S2 재개 끝, 멈춤:', stopped)
