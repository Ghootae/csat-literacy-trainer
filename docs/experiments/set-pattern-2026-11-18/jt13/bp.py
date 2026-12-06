# jt13 기출 하나의 설계도: jt12 BP.md 복사본을 그대로 씀(새로 만들지 않음, 유료 호출 없음). H절 비교 축 확인만. 문 규칙 gate-rules.* 는 jt12 복사본 재사용.
# 사용(저장소 루트): python3 -u docs/experiments/set-pattern-2026-11-18/jt13/bp.py GS12|BL|PL10
import os, sys
J = 'docs/experiments/set-pattern-2026-11-18/jt13'; G = sys.argv[1]; D = f'{J}/{G}'
sys.path.insert(0, J); from common import *
log = lambda *a: print(*a, flush=True)
rd = lambda f: open(f'{D}/{f}', encoding='utf8').read()
ex = lambda f: os.path.exists(f'{D}/{f}')
def wr_(f, t): open(f'{D}/{f}', 'w', encoding='utf8').write(t)
def stop(why): wr_('STOP.txt', why + '\n'); log(f'[{G}] 멈춤: {why}'); sys.exit(1)
if ex('STOP.txt'): os.remove(f'{D}/STOP.txt')
try: h_axis(rd('BP.md'))
except (AssertionError, ValueError, OSError) as e: stop(f'설계도 형식 실패: {e}')
log(f'[{G}] 설계도 확인(jt12 복사): H절 비교 축 있음')
