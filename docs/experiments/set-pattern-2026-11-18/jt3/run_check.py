# jt3 (jt2/run_check.py 복사; final 은 chosen.md(되돌림 규칙 적용 최종판)가 있으면 그것을 씀). jt2 6단계(풀이 검사)·8단계(마지막 풀이) codex 실행. 사용: python3 run_check.py <판> check|final
# 풀이지 = draft.md/final.md 의 '## 지문'·'## 문항'만. 정답·경쟁 선지·개요는 넣지 않음(대조 검사 E만 outline2 를 따로 받음).
# 세션마다 새 임시 폴더(SHEET.md만), codex exec -m gpt-6.1-sol -s read-only --ephemeral, 병렬.
import sys, os, re, subprocess, tempfile, shutil, concurrent.futures as cf
HERE = os.path.dirname(os.path.abspath(__file__)); PAN, MODE = sys.argv[1], sys.argv[2]
D = os.path.join(HERE, PAN); src = open(os.path.join(D, 'draft.md' if MODE == 'check' else ('chosen.md' if os.path.exists(os.path.join(D, 'chosen.md')) else 'final.md')), encoding='utf8').read()
def sec(h):
    m = re.search(re.escape(h) + r'\s*\n([\s\S]*?)(?=\n## |\Z)', src); assert m, h; return m.group(1).strip()
SHEET = '## 지문\n\n' + sec('## 지문') + '\n\n## 문항\n\n' + sec('## 문항') + '\n'
HEAD = '작업 폴더의 SHEET.md(지문과 〈보기〉 문항)를 보고 아래 검사를 한다. 문항을 고치지 마라. 이 폴더의 파일 말고 다른 파일은 열지 말고 인터넷·API도 쓰지 마라. 쉬운 말로 한국어로 써라.\n\n'
SOLVE = '선지마다 \'적절/부적절/판정 불가\' + 근거 구절(지문·〈보기〉에서 그대로 인용). 한 선지 판정이 다른 선지 정오를 저절로 정하는 쌍, 상식만으로 판정되는 선지도 적는다. 통과 = 부적절 하나 + 나머지 넷 모두 적절(판정 불가 하나라도 있으면 실패).'
P1 = HEAD + '[검사 1 첫 번째 독립 풀이]\n' + SOLVE + '\n마지막에 "통과/실패"와 고른 부적절 선지 번호를 한 줄로 적어라.'
P2 = HEAD + '[검사 1 두 번째 풀이: 정답 시비 점검]\n먼저 새로 읽고 ' + SOLVE + '\n그다음 "부적절로 고른 선지가 적절이라고 우기는 학생"의 입장에서 반론을 가장 강하게 세워 보고, 그 반론이 지문으로 막히는지 적는다(막힘 / 부분 / 안 막힘).\n마지막에 "통과/실패", 고른 부적절 선지 번호, 정답 시비 "막힘/부분/안 막힘"을 한 줄로 적어라.'
P3 = HEAD + '[검사 2 근거 하나씩 지우기]\n먼저 선지를 풀어 부적절 선지를 정한다(부적절이 하나로 나오지 않으면 "해당 없음"으로 적고 끝낸다). 그 부적절 선지를 반박하는 근거 구절 최대 3개를 하나씩 지운 판을 만든다(문장이 깨지면 최소한 중립화하고 그 문장을 적는다). 지운 판마다 그 선지만 놓고 판정: "다른 길 있음 / 애매 / 무너짐". 이번에는 근거가 몇 개 남아야 풀리는지도 적는다(하나만 지워도 무너지면 근거가 한 문장에 매달린 것, 셋 중 둘이 있어야 풀리면 의도대로).'
P4 = HEAD + '[검사 4 사실 확인]\n지문 (가)(나)에서 실제 인물의 견해·저작을 단정하는 문장과 〈보기〉의 루터 문장 전부를 확인한다. 문장마다 \'맞음 / 과장·단순화 / 틀림 / 확인 못 함\'과 이유. 특히 (나)의 각 사상가 문단 전부.'
jobs = {'s1': P1, 's2': P2, 's3': P3, 's4': P4}
if MODE == 'check':
    o2 = open(os.path.join(D, 'outline2.md'), encoding='utf8').read(); o2 = o2[o2.rfind('## 개요'):]
    jobs['s5'] = HEAD + '[대조 검사]\n폴더에는 SHEET.md(지문·문항)와 OUTLINE.md(쓰기 전 개요)가 있다. 다음을 묻는다: (1) 개요(OUTLINE.md)대로 쓰였는가, (2) 개요에 없는 인물·사실이 더해졌는가, (3) (나) 사상가 문단이 같은 칸(시대 배경 → 저술 → 원전을 무엇으로 보았나 → 무엇을 받아들이고 비판했나 → 신앙·진영과의 관계)을 같은 순서로 쓰는가, (4) 나열로 읽히는 문단·문장. 문항 정답 설계 문서는 따로 없다.'
else:
    jobs = {'s1': P1, 's2': P2.replace('[검사 1 두 번째 풀이: 정답 시비 점검]', '[검사 1 두 번째 풀이(새 세션)]')}
    jobs['s2'] = HEAD + '[검사 1 두 번째 독립 풀이(새 세션)]\n' + SOLVE + '\n마지막에 "통과/실패"와 고른 부적절 선지 번호를 한 줄로 적어라.'
def run(k):
    T = tempfile.mkdtemp(prefix=f'jt3{PAN}{k}.'); open(T + '/SHEET.md', 'w', encoding='utf8').write(SHEET)
    if k == 's5': open(T + '/OUTLINE.md', 'w', encoding='utf8').write(o2)
    pf = T + '/PROMPT.md'; open(pf, 'w', encoding='utf8').write(jobs[k])
    r = subprocess.run(f'codex exec -m gpt-6.1-sol -s read-only --skip-git-repo-check --ephemeral -C {T} -o {T}/answer.md - < {pf}', shell=True, capture_output=True, text=True, cwd=T)
    ans = open(T + '/answer.md', encoding='utf8').read() if os.path.exists(T + '/answer.md') else ''
    shutil.rmtree(T, ignore_errors=True); return k, r.returncode, ans, r.stderr[-300:]
os.makedirs(os.path.join(D, 'codex-runs'), exist_ok=True)
with cf.ThreadPoolExecutor(8) as ex: res = list(ex.map(run, jobs))
names = {'s1': '검사 1 첫 번째 풀이', 's2': '검사 1 두 번째 풀이' + (' (우기는 학생 반론)' if MODE == 'check' else ''), 's3': '검사 2 근거 하나씩 지우기', 's4': '검사 4 사실 확인', 's5': '대조 검사(개요 대로 쓰였나)'}
out = ['# ' + PAN + (' 풀이 검사 (codex gpt-6.1-sol, 새 세션 ' + str(len(jobs)) + '개)' if MODE == 'check' else ' 마지막 풀이 (검사 1 다시, 새 세션 두 번)')]
for k, rc, ans, err in res:
    out.append(f'\n## {names[k]}  (exit={rc}, 답 {len(ans)}자)\n\n' + (ans.strip() or f'(빈 응답) {err}'))
open(os.path.join(D, 'check.md' if MODE == 'check' else 'final-solve.md'), 'w', encoding='utf8').write('\n'.join(out))
print({k: (rc, len(ans)) for k, rc, ans, err in res})
