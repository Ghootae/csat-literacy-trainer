# jt8 복사본(jt7 과 같음, 임시 폴더 접두사만 jt8)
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
P3 = HEAD + f'[검사 2 근거 하나씩 지우기]\n먼저 선지를 풀어 {GOOD} 선지를 정한다({GOOD}이 하나로 나오지 않으면 "해당 없음"으로 적고 끝낸다). 그 {GOOD} 선지를 ' + ('뒷받침하는' if POS else '반박하는') + ' 근거 구절 최대 3개를 하나씩 지운 판을 만든다(문장이 깨지면 최소한 중립화하고 그 문장을 적는다). 지운 판마다 그 선지만 놓고 판정: "다른 길 있음 / 애매 / 무너짐". 이번에는 근거가 몇 개 남아야 풀리는지도 적는다(하나만 지워도 무너지면 근거가 한 문장에 매달린 것, 셋 중 둘이 있어야 풀리면 의도대로).'
P4 = HEAD + '[검사 3 사실 확인]\n' + ('지문의 정의식·과학 관계를 단정하는 문장마다' if PAN == 'PL10' else '지문의 개념·제도·주장 문장마다') + ' \'맞음 / 과장·단순화 / 틀림 / 확인 못 함\'과 이유. 〈보기〉의 설명 문장이 있으면 그것도.\n선택지의 참·거짓은 문항 설계의 몫이므로 아래 개수에 넣지 않는다(지문과 〈보기〉 설명 문장만 센다). 맨 마지막 줄은 아래 형식 그대로 개수를 적어라(코드가 읽는다): `사실요약 틀림=0 ; 확인못함=0 ; 과장=0 ; 맞음=0` 꼴.'
files = {'s1': {'SHEET.md': SHEET}, 's2': {'SHEET.md': SHEET}}
P5 = HEAD + '[검사 4 짜임]\n폴더에는 SHEET.md(지문·문항), OUTLINE.md(쓰기 전 개요), BP_D.md(설계도 D절: 지문이 갖춰야 할 것 / 말하면 안 될 것)가 있다. 다음을 묻는다: (1) 개요(OUTLINE.md)대로 쓰였는가, (2) 개요에 없는 개념·사실이 더해졌는가, (3) D절의 \'말하면 안 될 것\'이 지문에 있는가, (4) 나열로 읽히는 문단. 문항 정답 설계 문서는 따로 없다. (5) OUTLINE.md 의 (2) 기능 구성표와 대어, 정보가 한 문단에 몰리는 곳, 앞 문단이 뒤 문단에 쓰이지 않는 곳, 곁가지 과정 묘사가 있는가. (5)에서 하나라도 있으면 문단 구성 실패다. 맨 마지막 줄은 아래 형식 그대로 적어라(코드가 읽는다): `문단구성=통과` 또는 `문단구성=실패 ; 항목=몰림|안 쓰임|곁가지` 꼴.'
def s5files():
    o2 = open(os.path.join(D, 'outline2.md'), encoding='utf8').read(); o2 = o2[o2.rfind('## 개요'):]
    bp = open(os.path.join(D, 'BP.md'), encoding='utf8').read(); bd = bp[bp.index('## D.'):]; bd = bd[:bd.find('\n## ', 4)] if '\n## ' in bd[4:] else bd
    return {'SHEET.md': SHEET, 'OUTLINE.md': o2, 'BP_D.md': bd}
if MODE == 'full':
    jobs = {'s1': P1, 's2': P2, 's3': P3, 's4': P4, 's5': P5}
    files.update({'s3': {'SHEET.md': SHEET}, 's4': {'SHEET.md': SHEET}, 's5': s5files()})
    names = {'s1': '검사 1 첫 번째 풀이', 's2': '검사 1 두 번째 풀이 (우기는 학생 반론)', 's3': '검사 2 근거 하나씩 지우기', 's4': '검사 3 사실 확인(' + ('과학' if PAN == 'PL10' else '개념·제도·주장') + ')', 's5': '검사 4 짜임(개요·D절 대로 쓰였나)'}
elif MODE == 'p71':
    jobs = {'s1': P1, 's2': P2}; names = {'s1': '검사 1 첫 번째 풀이', 's2': '검사 1 두 번째 풀이 (우기는 학생 반론)'}
elif MODE == 'rw':
    jobs = {'s1': P1, 's2': P2, 's4': P4}; files.update({'s4': {'SHEET.md': SHEET}}); names = {'s1': '검사 1 첫 번째 풀이', 's2': '검사 1 두 번째 풀이 (우기는 학생 반론)', 's4': '검사 3 사실 확인(지문·〈보기〉 설명 문장)'}
elif MODE == 'p71s':
    jobs = {'s1': P1, 's2': P2, 's5': P5}; files['s5'] = s5files(); names = {'s1': '검사 1 첫 번째 풀이', 's2': '검사 1 두 번째 풀이 (우기는 학생 반론)', 's5': '검사 4 짜임 + 문단 구성'}
else:
    jobs = {'s1': P1, 's2': HEAD + '[검사 1 두 번째 독립 풀이(새 세션)]\n' + SOLVE + LINE}; names = {'s1': '검사 1 첫 번째 풀이', 's2': '검사 1 두 번째 풀이(새 세션)'}
res = {k: codex(jobs[k], files[k], f'jt10{PAN}chk{k}.') for k in jobs}
def passed(a):
    m = re.findall(r'판정\s*=\s*(통과|실패)\s*;\s*번호\s*=\s*([①②③④⑤]|[1-5]|없음)', a)
    if not m: raise SystemExit('풀이 마지막 줄 형식 없음')
    v, n = m[-1]; return v == '통과' and n in ('①②③④⑤'[ANS - 1], str(ANS))
summ = {k: passed(res[k]) for k in ('s1', 's2')}; summ['ans'] = ANS
if MODE in ('full', 'p71s'):
    g = re.findall(r'문단구성\s*=\s*(통과|실패)([^`\n]*)', res['s5'])
    if not g: raise SystemExit('문단 구성 요약 줄 없음')
    summ['구성'] = g[-1][0] == '통과'; summ['구성줄'] = ('문단구성=' + g[-1][0] + g[-1][1]).strip()
if MODE in ('full', 'rw'):
    m = re.findall(r'사실요약[ \t]*틀림\s*=\s*(\d+)\s*;\s*확인\s*못\s*함\s*=\s*(\d+)\s*;\s*과장\s*=\s*(\d+)\s*;\s*맞음\s*=\s*(\d+)', res['s4'])
    if not m: raise SystemExit('사실 검사 요약 줄 없음')
    summ.update(dict(zip(['틀림', '확인못함', '과장', '맞음'], map(int, m[-1]))))
out = ['# ' + PAN + '/' + DOC + (' 풀이 검사(codex gpt-6.1-sol, 새 세션 %d개, 한 번에 한 세션)' % len(jobs) if MODE != 'solve2' else ' 마지막 풀이(검사 1 다시, 새 세션 두 번)'), f'\n- 풀이 통과(의도 정답 {ANS}번만 {GOOD}, 나머지 {BAD}): s1={summ["s1"]}, s2={summ["s2"]}']
for k in jobs: out.append(f'\n## {names[k]}  (답 {len(res[k])}자)\n\n' + res[k].strip())
open(os.path.join(D, OUTP), 'w', encoding='utf8').write('\n'.join(out)); open(os.path.join(D, OUTP.replace('.md', '.json')), 'w').write(json.dumps(summ, ensure_ascii=False)); print(PAN, DOC, MODE, summ)
