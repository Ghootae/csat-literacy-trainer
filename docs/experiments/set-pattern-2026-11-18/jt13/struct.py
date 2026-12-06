# jt13: jt12/struct.py 복사 + v5 4절 LEVEL(L2: S2 를 L2 기준으로, L3: S1·S2·S5 신호). jt12: jt9/struct.py 복사. S3 두 조항은 신호, 신호 요약 마지막 줄. 아래는 앞 판 설명.
# jt9(jt8 복사) 복사본(jt7 과 같음, 임시 폴더 접두사만 jt8)
# jt7 7단계(jt5/struct.py 복사: BPH 는 판 폴더, N16·G12 는 계산 없이 S5) 구조 점검 7a 블라인드 반박 + 7b 대조(S1~S5). 사용: python3 struct.py <판> <문서파일명> <접미사: ''|-final>  (codex 는 한 번에 한 세션)
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *
PAN, DOC, suf = sys.argv[1], sys.argv[2], (sys.argv[3] if len(sys.argv) > 3 else ''); D = os.path.join(HERE, PAN)
src = open(os.path.join(D, DOC), encoding='utf8').read(); SHEET = '## 지문\n\n' + sec(src, '## 지문') + '\n\n## 문항\n\n' + sec(src, '## 문항') + '\n'
BPH = open(os.path.join(D, 'BPH.txt'), encoding='utf8').read(); CALC_ON = False
LEVEL = os.environ.get('LEVEL') or 'L0'; assert LEVEL in ('L0', 'L1', 'L2', 'L3'), LEVEL
P7A = '작업 폴더의 SHEET.md(지문과 〈보기〉 문항)를 보고 답한다. 문항을 고치지 마라. 이 폴더의 파일 말고 다른 파일은 열지 말고 인터넷·API도 쓰지 마라. 쉬운 말로 한국어로 써라.\n\n다섯 선지마다 적절/부적절, 판정에 실제로 쓴 지문 문장(문단·문장 번호)과 〈보기〉 문장을 적어라. 부적절한 선지는 \'선지의 어느 구절을, 어떤 근거로 반박했는가\'를 한두 문장으로. 선지 문장만으로 답한 선지가 있으면 그렇다고 적어라. 선지마다 〈보기〉를 지워도 정오가 정해지는지(예/아니오)를 적어라.\n'
a = codex(P7A, {'SHEET.md': SHEET}, f'jt13{PAN}7a.')
open(os.path.join(D, f'struct-blind{suf}.md'), 'w', encoding='utf8').write('# 7a 블라인드 반박 (codex gpt-6.1-sol, 새 세션)\n\n' + (a.strip() or '(빈 응답)'))
assert a.strip(), '7a 빈 응답'
calc = open(os.path.join(D, f'calc{suf}.md'), encoding='utf8').read() if CALC_ON and os.path.exists(os.path.join(D, f'calc{suf}.md')) else '(계산 없음)'
design = '## 분해표\n\n' + sec(src, '## 분해표') + '\n\n## 정답\n\n' + sec(src, '## 정답') + '\n\n## 경쟁 선지\n\n' + sec(src, '## 경쟁 선지') + ('\n\n## 계산표\n\n' + (sec(src, '## 계산표', required=False) or '(없음)') if CALC_ON else '') + '\n'
P7B = '작업 폴더에는 BPH.md(설계도 H절: 원본 문항의 정답·경쟁 선지 분해), DESIGN.md(쓴 쪽의 분해표·정답·경쟁 선지·계산표), BLIND.md(처음 보는 모델이 문항을 풀며 쓴 반박, 7a), CALC.md(따로 푼 계산 검산 결과)가 있다. 이 폴더의 파일 말고 다른 파일은 열지 말고 인터넷·API도 쓰지 마라. 쉬운 말로 한국어로 써라. 문항을 고치지 마라.\nS1 정답: BLIND 가 반박한 자리가 DESIGN 의 분해표·BPH 의 거짓 자리와 같은가(같으면 통과)? BLIND 가 반박에 쓴 근거가 BPH 의 \'거짓을 지우는 데 필요한 것\'과 같은 종류인가(같으면 통과)?\nS2 경쟁 선지: BLIND 가 이 선지를 판정할 때 내린 판단이 BPH 의 \'실제 판단 종류\'와 같은 종류인가(같으면 통과)? 그 판정이 정답 판정을 대신하지 않았는가(대신하지 않았으면 통과)?\nS3 나머지 셋: 각각 특정 〈보기〉 정보와 지문 문장을 실제로 썼고, 관련 문장이 선지 결론까지 뒷받침하는가? BLIND 가 \'〈보기〉를 지워도 정오가 정해짐\'이라 한 선지가 둘 이상이면 실패. 다섯 선지 가운데 BLIND 가 같은 판단으로 판정한 둘이 있으면 실패.\nS4 다섯 선지 정오가 의도와 같은가(같으면 통과)?\nS5 미끼: BPH 가 적은 미끼가 이 문항' + ('(CALC.md 의 값 포함)' if CALC_ON else '(계산 없이 판단)') + '에서 실제로 작동하는가(그렇다면 통과)?\n항목마다 통과/실패와 한 줄 이유, 맨 위 \'## 결론\'(구조 통과 / 구조 실패: 실패 항목).\n'
if not CALC_ON: P7B = P7B.replace('·계산표)', ')').replace(', CALC.md(따로 푼 계산 검산 결과)가 있다', '가 있다').replace('BLIND.md(처음 보는 모델이 문항을 풀며 쓴 반박, 7a)가 있다', 'BLIND.md(처음 보는 모델이 문항을 풀며 쓴 반박, 7a)가 있다')
P7B = P7B.replace("같은 종류인가(같으면 통과)?\nS2", "같은 종류인가(같으면 통과)? 정답 판정에 H절 '비교 축'의 대조(사슬이면 중간 고리)를 실제로 거쳤는가(거쳤으면 통과)?\nS2")
assert "'비교 축'의 대조" in P7B
if base(PAN) == 'PL10':
    old = '다섯 선지 가운데 BLIND 가 같은 판단으로 판정한 둘이 있으면 실패.'; assert old in P7B
    P7B = P7B.replace(old, '다섯 선지 가운데 BLIND 가 같은 마지막 고리(같은 성질·결과)로 판정한 둘이 있으면 실패. 앞부분 사슬을 함께 쓰는 것은 실패가 아니다.')
old = "BLIND 가 '〈보기〉를 지워도 정오가 정해짐'이라 한 선지가 둘 이상이면 실패."; assert P7B.count(old) == 1
P7B = P7B.replace(old, "BLIND 가 '〈보기〉를 지워도 정오가 정해짐'이라 한 선지가 둘 이상이면 신호로 적음(실패 아님).")
old = '둘이 있으면 실패'; assert P7B.count(old) == 1
P7B = P7B.replace(old, '둘이 있으면 신호로 적음(실패 아님)')
old = ' 앞부분 사슬을 함께 쓰는 것은 실패가 아니다.' if base(PAN) == 'PL10' else '둘이 있으면 신호로 적음(실패 아님).'
assert P7B.count(old) == 1
P7B = P7B.replace(old, old + " S3 실패는 '나머지 세 선지가 특정 〈보기〉 정보와 지문 문장을 실제로 쓰고 관련 문장이 결론까지 뒷받침하는가'만으로 정한다.")
if LEVEL in ('L2', 'L3'):
    old = "S2 경쟁 선지: BLIND 가 이 선지를 판정할 때 내린 판단이 BPH 의 \'실제 판단 종류\'와 같은 종류인가(같으면 통과)?"; assert P7B.count(old) == 1
    P7B = P7B.replace(old, "S2 경쟁 선지: 경쟁 선지는 정답과 같은 자료를 다른 판단으로 쓰는 그럴듯한 오답인가(H절의 판단 종류와 같을 필요 없음)(그렇다면 통과)?")
if LEVEL == 'L3':
    P7B += "S1·S2·S5 는 신호로 적음(실패 아님). H절과 견주어 실패를 정하지 않는다. 맨 위 '## 결론'의 구조 통과 / 구조 실패는 S3·S4 만으로 정한다.\n"
P7B += "맨 마지막 줄은 아래 형식 그대로 적어라(코드가 읽는다, S3 의 두 신호): `S3신호 보기없이둘=없음 ; 같은판단둘=없음` 꼴(각 값은 없음 또는 있음).\n"
b = codex(P7B, dict({'BPH.md': BPH, 'DESIGN.md': design, 'BLIND.md': a}, **({'CALC.md': calc} if CALC_ON else {})), f'jt13{PAN}7b.')
open(os.path.join(D, f'struct-check{suf}.md'), 'w', encoding='utf8').write('# 7b 대조 (codex gpt-6.1-sol, 새 세션)\n\n' + (b.strip() or '(빈 응답)'))
print(PAN, suf, '결론:', (re.search(r'## 결론\s*\n+([^\n]+)', b) or [None, '?'])[1][:80])
