# jt14(jt11 복사). 7-2(근거 지우기)·문단 구성 검사는 돌리지 않음(V4). 모드 full(7-1 둘 + 7-3) | solve2(7-6)
# jt7 6단계(jt5/check.py 복사: 설계도 D절은 판 폴더 BP.md, 검사 3 은 판 분야에 맞춤) 풀이 검사(jt4b run_check.py·jt4d check.py 문구, 사실·짜임만 과학용). 사용: python3 check.py <판> <문서파일명> <출력md> full|solve2  (codex 는 한 번에 한 세션)
import sys, os, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *
PAN, DOC, OUTP, MODE = sys.argv[1:5]; D = os.path.join(HERE, PAN)
src = open(os.path.join(D, DOC), encoding='utf8').read(); SHEET = '## 지문\n\n' + sec(src, '## 지문') + '\n\n## 문항\n\n' + sec(src, '## 문항') + '\n'; ANS = answer_no(src)
HEAD = '작업 폴더의 SHEET.md(지문과 〈보기〉 문항)를 보고 아래 검사를 한다. 문항을 고치지 마라. 이 폴더의 파일 말고 다른 파일은 열지 말고 인터넷·API도 쓰지 마라. 쉬운 말로 한국어로 써라.\n\n'
POS = STEM[PAN] == 'pos'; GOOD, BAD = ('적절', '부적절') if POS else ('부적절', '적절')
SOLVE = f'선지마다 \'적절/부적절/판정 불가\' + 근거 구절(지문·〈보기〉에서 그대로 인용). 한 선지 판정이 다른 선지 정오를 저절로 정하는 쌍, 상식만으로 판정되는 선지도 적는다. 이 문항의 발문은 ' + ('\'가장 적절한 것\'' if POS else '\'적절하지 않은 것\'') + f'을 묻는다. 통과 = {GOOD} 하나 + 나머지 넷 모두 {BAD}(판정 불가 하나라도 있으면 실패).'
LINE = f'\n맨 마지막 줄은 아래 형식 그대로 적어라(코드가 읽는다): `판정=통과 ; 번호=③` 꼴. 판정은 통과 또는 실패, 번호는 네가 {GOOD}로 고른 선지(하나로 고를 수 없으면 `번호=없음`).'
P1 = HEAD + '[검사 1 첫 번째 독립 풀이]\n' + SOLVE + LINE
P2 = HEAD + '[검사 1 두 번째 풀이: 정답 시비 점검]\n먼저 새로 읽고 ' + SOLVE + f'\n그다음 "{GOOD}로 고른 선지가 {BAD}이라고 우기는 학생"의 입장에서 반론을 가장 강하게 세워 보고, 그 반론이 지문으로 막히는지 적는다(막힘 / 부분 / 안 막힘).' + LINE
P4 = HEAD + '[검사 3 사실 확인]\n' + ('지문의 정의식·과학 관계를 단정하는 문장마다' if STYLEOF[base(PAN)] == 'S' else '지문의 개념·제도·주장 문장마다') + ' \'맞음 / 과장·단순화 / 틀림 / 확인 못 함\'과 이유. 〈보기〉의 설명 문장이 있으면 그것도.\n선택지의 참·거짓은 문항 설계의 몫이므로 아래 개수에 넣지 않는다(지문과 〈보기〉 설명 문장만 센다). 맨 마지막 줄은 아래 형식 그대로 개수를 적어라(코드가 읽는다): `사실요약 틀림=0 ; 확인못함=0 ; 과장=0 ; 맞음=0` 꼴.'
if MODE == 'full':
    jobs = {'s1': P1, 's2': P2, 's4': P4}; names = {'s1': '검사 1 첫 번째 풀이', 's2': '검사 1 두 번째 풀이 (우기는 학생 반론)', 's4': '검사 3 사실 확인(' + ('과학' if STYLEOF[base(PAN)] == 'S' else '개념·제도·주장') + ')'}
else:
    jobs = {'s1': P1, 's2': HEAD + '[검사 1 두 번째 독립 풀이(새 세션)]\n' + SOLVE + LINE}; names = {'s1': '검사 1 첫 번째 풀이', 's2': '검사 1 두 번째 풀이(새 세션)'}
res = {k: codex(jobs[k], {'SHEET.md': SHEET}, f'jt14{PAN}chk{k}.') for k in jobs}
def passed(a):
    m = re.findall(r'판정\s*=\s*(통과|실패)\s*;\s*번호\s*=\s*([①②③④⑤]|[1-5]|없음)', a)
    if not m: raise SystemExit('풀이 마지막 줄 형식 없음')
    v, n = m[-1]; return v == '통과' and n in ('①②③④⑤'[ANS - 1], str(ANS))
summ = {k: passed(res[k]) for k in ('s1', 's2')}; summ['ans'] = ANS
if MODE == 'full':
    m = re.findall(r'사실요약[ \t]*틀림\s*=\s*(\d+)\s*;\s*확인\s*못\s*함\s*=\s*(\d+)\s*;\s*과장\s*=\s*(\d+)\s*;\s*맞음\s*=\s*(\d+)', res['s4'])
    if not m: raise SystemExit('사실 검사 요약 줄 없음')
    summ.update(dict(zip(['틀림', '확인못함', '과장', '맞음'], map(int, m[-1]))))
out = ['# ' + PAN + '/' + DOC + (' 풀이 검사(codex gpt-6.1-sol, 새 세션 %d개, 한 번에 한 세션)' % len(jobs) if MODE != 'solve2' else ' 마지막 풀이(검사 1 다시, 새 세션 두 번)'), f'\n- 풀이 통과(의도 정답 {ANS}번만 {GOOD}, 나머지 {BAD}): s1={summ["s1"]}, s2={summ["s2"]}']
for k in jobs: out.append(f'\n## {names[k]}  (답 {len(res[k])}자)\n\n' + res[k].strip())
open(os.path.join(D, OUTP), 'w', encoding='utf8').write('\n'.join(out)); open(os.path.join(D, OUTP.replace('.md', '.json')), 'w').write(json.dumps(summ, ensure_ascii=False)); print(PAN, DOC, MODE, summ)
