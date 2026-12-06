# jt13 원본 7-11(V5 2절): 원본에 b11 을 한 번 돌려 {기출}/orig-b11.md. 원본이 '정오가 갈리는 모호함'이면 gate-rules.json 에 "use711": false(그 기출의 7-11 은 보고만).
# 사용(저장소 루트): python3 -u docs/experiments/set-pattern-2026-11-18/jt13/orig-b11.py GS12 BL PL10   (codex, 이미 있으면 다시 부르지 않음)
import os, sys, json, subprocess
J = 'docs/experiments/set-pattern-2026-11-18/jt13'; sys.path.insert(0, J); from common import *
for G in sys.argv[1:] or ['GS12', 'BL', 'PL10']:
    D = f'{J}/{G}'; out = f'{D}/orig-b11.md'
    if not os.path.exists(out):
        r = subprocess.run(['python3', f'{J}/b11.py', G, 'orig-sheet.md', '-orig'], capture_output=True, text=True)
        if r.returncode: sys.exit(f'[{G}] 원본 7-11 실패 {(r.stderr or r.stdout)[-400:]}')
        os.rename(f'{D}/b11-orig.md', out)
    c = concl(open(out, encoding='utf8').read())
    if not c.startswith(('모호함 없음', '정오가 같은 모호함만', '정오가 갈리는 모호함')): sys.exit(f'[{G}] 원본 7-11 결론 형식: {c[:80]}')
    use = not c.startswith('정오가 갈리는 모호함')
    if not use:
        rule = json.loads(open(f'{D}/gate-rules.json', encoding='utf8').read()); rule['use711'] = False
        open(f'{D}/gate-rules.json', 'w', encoding='utf8').write(json.dumps(rule))
    line = f'원본 7-11: {c} → ' + ('문에 넣음' if use else '보고만(문에서 뺌)')
    t = open(f'{D}/gate-rules.txt', encoding='utf8').read()
    if line not in t: open(f'{D}/gate-rules.txt', 'a', encoding='utf8').write(line + '\n')
    print(f'[{G}] {line}')
