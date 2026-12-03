# jt4b 7단계(jt4/struct.py 복사, S2·S3 문구 변경)($J3/struct.py 복사, 7b 문구를 jt4 지시문으로) 구조 점검(codex 0원, 매번 새 세션). 사용: python3 struct.py <판> draft|final
# 7a 블라인드 반박: 풀이지(## 지문·## 문항만). 7b 대조: BPH + 분해표·정답·경쟁 선지 + 7a 결과.
import sys, os, re, subprocess, tempfile, shutil
HERE = os.path.dirname(os.path.abspath(__file__)); PAN, MODE = sys.argv[1], sys.argv[2]
D = os.path.join(HERE, PAN); src = open(os.path.join(D, 'draft.md' if MODE == 'draft' else 'final.md'), encoding='utf8').read()
def sec(h):
    m = re.search(re.escape(h) + r'\s*\n([\s\S]*?)(?=\n## |\Z)', src); assert m, h; return m.group(1).strip()
SHEET = '## 지문\n\n' + sec('## 지문') + '\n\n## 문항\n\n' + sec('## 문항') + '\n'
BPH = open(os.path.join(HERE, 'BPH.txt'), encoding='utf8').read()
suf = '' if MODE == 'draft' else '-final'
P7A = '작업 폴더의 SHEET.md(지문과 〈보기〉 문항)를 보고 답한다. 문항을 고치지 마라. 이 폴더의 파일 말고 다른 파일은 열지 말고 인터넷·API도 쓰지 마라. 쉬운 말로 한국어로 써라.\n\n다섯 선지마다 적절/부적절, 판정에 실제로 쓴 지문 문장(문단·문장 번호)과 〈보기〉 문장을 적어라. 부적절한 선지는 \'선지의 어느 구절을, 어떤 근거로 반박했는가\'를 한두 문장으로. 선지 문장만으로 답한 선지가 있으면 그렇다고 적어라.\n'
def codex(T, prompt):
    pf = T + '/PROMPT.md'; open(pf, 'w', encoding='utf8').write(prompt)
    for t in range(4):
        subprocess.run(f'codex exec -m gpt-6.1-sol -s read-only --skip-git-repo-check --ephemeral -C {T} -o {T}/answer.md - < {pf}', shell=True, capture_output=True, text=True, cwd=T)
        if os.path.exists(T + '/answer.md') and os.path.getsize(T + '/answer.md') > 0: return open(T + '/answer.md', encoding='utf8').read()
        import time; time.sleep(20 * (t + 1))
    return ''
T = tempfile.mkdtemp(prefix=f'jt4b{PAN}7a.'); open(T + '/SHEET.md', 'w', encoding='utf8').write(SHEET)
a = codex(T, P7A); shutil.rmtree(T, ignore_errors=True)
open(os.path.join(D, f'struct-blind{suf}.md'), 'w', encoding='utf8').write('# 7a 블라인드 반박 (codex gpt-6.1-sol, 새 세션)\n\n' + (a.strip() or '(빈 응답)'))
assert a.strip(), '7a 빈 응답'
T = tempfile.mkdtemp(prefix=f'jt4b{PAN}7b.')
open(T + '/BPH.md', 'w', encoding='utf8').write(BPH)
open(T + '/DESIGN.md', 'w', encoding='utf8').write('## 분해표\n\n' + sec('## 분해표') + '\n\n## 정답\n\n' + sec('## 정답') + '\n\n## 경쟁 선지\n\n' + sec('## 경쟁 선지') + '\n')
open(T + '/BLIND.md', 'w', encoding='utf8').write(a)
P7B = '작업 폴더에는 BPH.md(원본 문항의 정답·경쟁 선지 분해), DESIGN.md(쓴 쪽의 분해표·정답·경쟁 선지 설명), BLIND.md(처음 보는 모델이 문항을 풀며 쓴 반박)가 있다. 이 폴더의 파일 말고 다른 파일은 열지 말고 인터넷·API도 쓰지 마라. 쉬운 말로 한국어로 써라. 문항을 고치지 마라.\nS1 정답: BLIND 가 반박한 자리(구절)가 DESIGN 의 분해표·BPH 의 거짓 자리와 같은가(같으면 통과)? BLIND 가 반박에 쓴 근거가 분해표의 \'거짓을 지우는 데 필요한 것\'(지문만 / 〈보기〉만 / 둘 다)과 같은 종류인가(같으면 통과)?\nS2 경쟁 선지: BLIND 가 이 선지를 판정할 때 내린 판단이 BPH 의 \'경쟁 선지가 실제로 묻는 판단\'과 같은 종류인가(같으면 통과)? BLIND 가 사건 순서·날짜 비교만으로 판정했다면 실패. 그 판정이 정답 판정을 대신하지 않았는가(대신하지 않았으면 통과)?\nS3 나머지 셋: 각각 특정 지문·〈보기〉 정보를 실제로 썼고, 관련 문장이 선지 결론까지 뒷받침하는가(그렇다면 통과)? 다섯 선지 가운데 BLIND 가 같은 판단(같은 기준·같은 비교)으로 판정한 둘이 있으면 실패.\nS4 다섯 선지 정오가 의도와 같은가(같으면 통과)?\n항목마다 통과/실패와 한 줄 이유, 맨 위 \'## 결론\'(구조 통과 / 구조 실패: 실패 항목).\n'
b = codex(T, P7B); shutil.rmtree(T, ignore_errors=True)
open(os.path.join(D, f'struct-check{suf}.md'), 'w', encoding='utf8').write('# 7b 대조 (codex gpt-6.1-sol, 새 세션)\n\n' + (b.strip() or '(빈 응답)'))
print(PAN, MODE, '결론:', (re.search(r'## 결론\s*\n+([^\n]+)', b) or [None, '?'])[1][:80] if b else '빈 응답')
