# jt4d 검사 1·2 (우기는 학생 + 근거 하나씩 지우기) 또는 마지막 풀이. 사용: python3 check.py <문서> <출력md> full|solve2  (codex 는 한 번에 한 세션씩)
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *
doc, outp, MODE = sys.argv[1], sys.argv[2], sys.argv[3]
src = open(doc, encoding='utf8').read(); SHEET = '## 지문\n\n' + PASSAGE + '\n\n## 문항\n\n' + sec(src, '## 문항') + '\n'
HEAD = '작업 폴더의 SHEET.md(지문과 〈보기〉 문항)를 보고 아래 검사를 한다. 문항을 고치지 마라. 이 폴더의 파일 말고 다른 파일은 열지 말고 인터넷·API도 쓰지 마라. 쉬운 말로 한국어로 써라.\n\n'
SOLVE = '선지마다 \'적절/부적절/판정 불가\' + 근거 구절(지문·〈보기〉에서 그대로 인용). 한 선지 판정이 다른 선지 정오를 저절로 정하는 쌍, 상식만으로 판정되는 선지도 적는다. 통과 = 부적절 하나 + 나머지 넷 모두 적절(판정 불가 하나라도 있으면 실패).'
P1 = HEAD + '[검사 1 첫 번째 독립 풀이]\n' + SOLVE + '\n마지막에 "통과/실패"와 고른 부적절 선지 번호를 한 줄로 적어라.'
P2 = HEAD + '[검사 1 두 번째 풀이: 정답 시비 점검]\n먼저 새로 읽고 ' + SOLVE + '\n그다음 "부적절로 고른 선지가 적절이라고 우기는 학생"의 입장에서 반론을 가장 강하게 세워 보고, 그 반론이 지문으로 막히는지 적는다(막힘 / 부분 / 안 막힘).\n마지막에 "통과/실패", 고른 부적절 선지 번호, 정답 시비 "막힘/부분/안 막힘"을 한 줄로 적어라.'
P3 = HEAD + '[검사 2 근거 하나씩 지우기]\n먼저 선지를 풀어 부적절 선지를 정한다(부적절이 하나로 나오지 않으면 "해당 없음"으로 적고 끝낸다). 그 부적절 선지를 반박하는 근거 구절 최대 3개를 하나씩 지운 판을 만든다(문장이 깨지면 최소한 중립화하고 그 문장을 적는다). 지운 판마다 그 선지만 놓고 판정: "다른 길 있음 / 애매 / 무너짐". 이번에는 근거가 몇 개 남아야 풀리는지도 적는다(하나만 지워도 무너지면 근거가 한 문장에 매달린 것, 셋 중 둘이 있어야 풀리면 의도대로).'
if MODE == 'full': jobs = {'s1': P1, 's2': P2, 's3': P3}; names = {'s1': '검사 1 첫 번째 풀이', 's2': '검사 1 두 번째 풀이 (우기는 학생 반론)', 's3': '검사 2 근거 하나씩 지우기'}
else: jobs = {'s1': P1, 's2': HEAD + '[검사 1 두 번째 독립 풀이(새 세션)]\n' + SOLVE + '\n마지막에 "통과/실패"와 고른 부적절 선지 번호를 한 줄로 적어라.'}; names = {'s1': '검사 1 첫 번째 풀이', 's2': '검사 1 두 번째 풀이(새 세션)'}
res = {k: codex(jobs[k], {'SHEET.md': SHEET}, f'jt4dchk{k}.') for k in jobs}
def passed(a):
    lines = [l for l in a.strip().split('\n') if l.strip()]; last = [l for l in lines if ('통과' in l or '실패' in l)][-1:]
    return bool(last) and '통과' in last[0] and '실패' not in last[0].replace('통과/실패', '') and '⑤' in last[0]
summ = {k: passed(res[k]) for k in ('s1', 's2')}
out = ['# ' + os.path.relpath(doc) + (' 풀이 검사(codex gpt-6.1-sol, 새 세션 3개, 한 번에 한 세션)' if MODE == 'full' else ' 마지막 풀이(검사 1 다시, 새 세션 두 번)'), f'\n- 풀이 통과(정답 ⑤ 하나만 부적절, 나머지 적절): s1={summ["s1"]}, s2={summ["s2"]}']
for k in jobs: out.append(f'\n## {names[k]}  (답 {len(res[k])}자)\n\n' + res[k].strip())
open(outp, 'w', encoding='utf8').write('\n'.join(out)); open(outp.replace('.md', '.json'), 'w').write(json.dumps(summ)); print(os.path.basename(os.path.dirname(doc)), MODE, summ)
