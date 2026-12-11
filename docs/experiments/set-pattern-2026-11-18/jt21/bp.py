# jt14 기출 하나의 설계도: bp1~bp3(유료, jt12 bp.py 방식) → 형식 확인(F절 '옮길 판단 구조'·'원본의 구현 사례' 표, H절 '비교 축'). 형식 실패면 고치기(bp3) 한 번 다시, 또 실패면 멈춤.
# 방식(닮은 짝 / 사슬)은 H절에서 읽어 {기출}/chain.flag 에 적는다(call.mjs·struct.py 가 읽음). 문 규칙(gate-rules)은 orig.py 가 쓴다.
# 사용(저장소 루트): python3 -u docs/experiments/set-pattern-2026-11-18/jt21/bp.py GM7|AU17
import os, sys, re, subprocess
J = 'docs/experiments/set-pattern-2026-11-18/jt21'; G = sys.argv[1]; D = f'{J}/{G}'
sys.path.insert(0, J); from common import *
log = lambda *a: print(*a, flush=True)
rd = lambda f: open(f'{D}/{f}', encoding='utf8').read()
ex = lambda f: os.path.exists(f'{D}/{f}')
def wr_(f, t): open(f'{D}/{f}', 'w', encoding='utf8').write(t)
def stop(why): wr_('STOP.txt', why + '\n'); log(f'[{G}] 멈춤: {why}'); sys.exit(1)
if ex('STOP.txt'): os.remove(f'{D}/STOP.txt')
def run(s, f, fix=''):
    r = subprocess.run(['node', f'{J}/call.mjs'], env=dict(os.environ, PAN=G, STEP=s, FMTFIX=fix), capture_output=True, text=True); log(r.stdout.strip()[-300:]); return r.returncode
def fmt_ok():
    """형식 확인. (통과 여부, 이유)"""
    if not ex('BP.md'): return False, 'BP.md 없음(bp3 형식 실패)'
    try: fh_parts(rd('BP.md')); H, AXIS = h_axis(rd('BP.md'))
    except (AssertionError, ValueError) as e: return False, str(e)
    if not (re.search(r'방식[^\n]*?(닮은\s*짝|사슬)', AXIS) or re.search(r'방식[^\n]*?(닮은\s*짝|사슬)', H)): return False, "H절 비교 축에 방식(닮은 짝 / 사슬)이 먼저 적혀 있지 않음"   # jt14 지시 4단계: H절 비교 축은 방식 먼저
    if '### (가)' in open(f'{J}/{G}/ORIG.txt', encoding='utf8').read():   # jt15 2-c(jt21: 원본이 (가)(나)일 때만, 한 편 지문은 건너뜀): G절 짜임 칸 두 줄
        Gs = rd('BP.md'); Gs = Gs[Gs.index('## G.'):Gs.index('## H.')]
        if not re.search(r'두\s*글의\s*관계', Gs): return False, "G절에 '두 글의 관계' 줄 없음"
        if not re.search(r'선지마다\s*(쓰는|어느)\s*글', Gs): return False, "G절에 '선지마다 쓰는 글' 줄 없음"
    return True, ''
for s, f in [('bp1', 'c1'), ('bp2', 'c2'), ('bp3', 'c3')]:
    if not ex(f'bp-api/{f}.md'):
        rc = run(s, f)
        if rc and s != 'bp3': stop(f'{s} rc={rc}')
        if rc and s == 'bp3': log(f'[{G}] bp3 형식 실패(rc={rc})')
ok, why = fmt_ok()
if not ok:
    log(f'[{G}] 설계도 형식 실패({why}) → 고치기(bp3) 한 번 다시')
    wr_('bp-format-retry.txt', f'1차 형식 실패: {why}\n')
    for x in ('bp-api/c3.md', 'BP.md', 'bp3-FORMAT-FAIL.txt', 'bp-api/bp3-FORMAT-FAIL.txt'):
        if ex(x): os.rename(f'{D}/{x}', f'{D}/{x}.fail1')
    rc = run('bp3', 'c3', why); ok, why = fmt_ok()
    if not ok: stop(f'설계도 형식 실패(고치기 다시 뒤에도): {why}')
H, AXIS = h_axis(rd('BP.md'))
m = re.search(r'방식[^\n]*?(닮은\s*짝|사슬)', AXIS) or re.search(r'방식[^\n]*?(닮은\s*짝|사슬)', H); assert m, 'H절에서 방식(닮은 짝/사슬)을 못 읽음'
meth = '사슬' if m.group(1) == '사슬' else '닮은 짝'; wr_('chain.flag', meth + '\n')   # fmt_ok 를 통과했으므로 m 이 있음
log(f'[{G}] 설계도 끝: 형식 통과, 방식 = {meth}')
