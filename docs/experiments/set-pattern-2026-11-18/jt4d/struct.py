# jt4d (jt4c 복사, 문서·접미사 인자) 3·4단계 7a 블라인드 반박 + 7b 대조(S1~S4, jt4b 문구 그대로). 사용: python3 struct.py <판> <문서파일명> <접미사: ''|-final>
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *
PAN, DOC, suf = sys.argv[1], sys.argv[2], (sys.argv[3] if len(sys.argv) > 3 else ''); MODE = suf; D = os.path.join(HERE, PAN)
src = open(os.path.join(D, DOC), encoding='utf8').read()
SHEET = '## 지문\n\n' + PASSAGE + '\n\n## 문항\n\n' + sec(src, '## 문항') + '\n'
BPH = open(os.path.join(HERE, 'BPH.txt'), encoding='utf8').read()
P7A = '작업 폴더의 SHEET.md(지문과 〈보기〉 문항)를 보고 답한다. 문항을 고치지 마라. 이 폴더의 파일 말고 다른 파일은 열지 말고 인터넷·API도 쓰지 마라. 쉬운 말로 한국어로 써라.\n\n다섯 선지마다 적절/부적절, 판정에 실제로 쓴 지문 문장(문단·문장 번호)과 〈보기〉 문장을 적어라. 부적절한 선지는 \'선지의 어느 구절을, 어떤 근거로 반박했는가\'를 한두 문장으로. 선지 문장만으로 답한 선지가 있으면 그렇다고 적어라.\n'
a = codex(P7A, {'SHEET.md': SHEET}, f'jt4d{PAN}7a.')
open(os.path.join(D, f'struct-blind{suf}.md'), 'w', encoding='utf8').write('# 7a 블라인드 반박 (codex gpt-6.1-sol, 새 세션)\n\n' + (a.strip() or '(빈 응답)'))
assert a.strip(), '7a 빈 응답'
P7B = '작업 폴더에는 BPH.md(원본 문항의 정답·경쟁 선지 분해), DESIGN.md(쓴 쪽의 분해표·정답·경쟁 선지 설명), BLIND.md(처음 보는 모델이 문항을 풀며 쓴 반박)가 있다. 이 폴더의 파일 말고 다른 파일은 열지 말고 인터넷·API도 쓰지 마라. 쉬운 말로 한국어로 써라. 문항을 고치지 마라.\nS1 정답: BLIND 가 반박한 자리(구절)가 DESIGN 의 분해표·BPH 의 거짓 자리와 같은가(같으면 통과)? BLIND 가 반박에 쓴 근거가 분해표의 \'거짓을 지우는 데 필요한 것\'(지문만 / 〈보기〉만 / 둘 다)과 같은 종류인가(같으면 통과)?\nS2 경쟁 선지: BLIND 가 이 선지를 판정할 때 내린 판단이 BPH 의 \'경쟁 선지가 실제로 묻는 판단\'과 같은 종류인가(같으면 통과)? BLIND 가 사건 순서·날짜 비교만으로 판정했다면 실패. 그 판정이 정답 판정을 대신하지 않았는가(대신하지 않았으면 통과)?\nS3 나머지 셋: 각각 특정 지문·〈보기〉 정보를 실제로 썼고, 관련 문장이 선지 결론까지 뒷받침하는가(그렇다면 통과)? 다섯 선지 가운데 BLIND 가 같은 판단(같은 기준·같은 비교)으로 판정한 둘이 있으면 실패.\nS4 다섯 선지 정오가 의도와 같은가(같으면 통과)?\n항목마다 통과/실패와 한 줄 이유, 맨 위 \'## 결론\'(구조 통과 / 구조 실패: 실패 항목).\n'
b = codex(P7B, {'BPH.md': BPH, 'DESIGN.md': '## 분해표\n\n' + sec(src, '## 분해표') + '\n\n## 정답\n\n' + sec(src, '## 정답') + '\n\n## 경쟁 선지\n\n' + sec(src, '## 경쟁 선지') + '\n', 'BLIND.md': a}, f'jt4d{PAN}7b.')
open(os.path.join(D, f'struct-check{suf}.md'), 'w', encoding='utf8').write('# 7b 대조 (codex gpt-6.1-sol, 새 세션)\n\n' + (b.strip() or '(빈 응답)'))
print(PAN, MODE, '결론:', (re.search(r'## 결론\s*\n+([^\n]+)', b) or [None, '?'])[1][:80] if b else '빈 응답')
