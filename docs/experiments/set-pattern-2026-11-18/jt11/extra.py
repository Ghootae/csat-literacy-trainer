# jt11 점검(codex, 새 세션). 사용: python3 extra.py <판|기출> <문서파일명> <출력파일> bogi|depth|ground|skip|fact8b|copy8b [전 판] [사실 확인 파일 | 구간 파일]
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *
PAN, DOC, OUTP, KIND = sys.argv[1:5]; D = os.path.join(HERE, PAN)
rd = lambda f: open(os.path.join(D, f), encoding='utf8').read()
src = rd(DOC); SHEET = sheet_of(src); ANS = answer_no(src); assert ANS, '정답 번호 없음'
HEAD = '작업 폴더의 SHEET.md(지문과 〈보기〉 문항)를 보고 아래 검사를 한다. 문항을 고치지 마라. 이 폴더의 파일 말고 다른 파일은 열지 말고 인터넷·API도 쓰지 마라. 쉬운 말로 한국어로 써라.\n\n'
stem = "이 문항의 발문은 " + ("'가장 적절한 것'" if STEM[PAN] == 'pos' else "'적절하지 않은 것'") + "을 묻는다. 출제자가 정한 정답은 " + str(ANS) + "번이다.\n"
files = {'SHEET.md': SHEET}; pat = None
if KIND == 'bogi':
    P = HEAD + stem + "〈보기〉의 문장마다 (가) 그 문장을 쓰는 선지 번호 (나) 출제자가 정답이 아니라고 본 선지 가운데, 이 문장 때문에 정답과 같은 판정(발문 조건에 맞음)으로 읽힐 수 있는 선지가 있는지(있음/없음, 있으면 이유 한 줄)를 표로 적어라. 맨 위 '## 결론'(충돌 없음 / 충돌 있음: 문장과 선지).\n"
    title, pat = '7-7 〈보기〉 문장 충돌', r'충돌 (없음|있음)'
elif KIND == 'depth':
    files['AXIS.md'] = rd('axis.md')
    P = HEAD.replace('SHEET.md(지문과 〈보기〉 문항)를 보고', 'SHEET.md(지문과 〈보기〉 문항)와 AXIS.md([비교 축])를 보고') + stem + "[비교 축]은 출제자가 이 문항의 정답 판정에 필요하다고 정한 대조(또는 중간 고리)다. (1) 이 문항의 정답을 판정할 때 그 대조(중간 고리)를 실제로 거쳐야 하는가, 아니면 더 짧은 길(한 문장, 낱말 대조, 겉모양)로 정해지는가? (2) 닮은 짝이면 두 대상의 겉으로 같은 점이 이 문항에도 실제로 있는가? (3) 정답 판정과 경쟁 선지 판정 중 어느 쪽이 더 많은 단계를 거치는가? 맨 위 '## 결론'(깊이 유지 / 얕아짐: 이유).\n"
    title, pat = '7-8 정답 깊이(신호)', r'(깊이 유지|얕아짐)'
elif KIND == 'ground':
    P = HEAD + stem + f"출제자가 정한 정답은 {ANS}번이다. 지문·〈보기〉 문장을 그대로 인용해 정답이 왜 발문 조건에 맞는지 보여라. 인용만으로 정해지지 않으면 '근거 부족'이라고 적어라. 맨 위 '## 결론'(근거 충분 / 근거 부족).\n"
    title, pat = '정답 근거 재확인', r'근거 (충분|부족)'
elif KIND == 'skip':
    files['DESIGN-FH.md'] = rd('FH.md')
    P = HEAD.replace('SHEET.md(지문과 〈보기〉 문항)를 보고', "SHEET.md(지문과 〈보기〉 문항)와 DESIGN-FH.md(설계도 F절 '옮길 판단 구조'와 H절. 끝에 '새 주제의 대응·비교 축'이 있으면 이 문항은 그 새 주제로 옮긴 것이다)를 보고") + stem + q_skip() + "\n판정 전에 다섯 선지를 직접 풀어 보고, 실제로 지나갈 수 있는 구체적인 길만 '있음'으로 센다.\n맨 위 '## 결론'(건너뛰는 길 없음 / 건너뛰는 길 있음: 선지 번호). 맨 마지막 줄은 아래 형식 그대로 적어라(코드가 읽는다): `건너뛰는길=없음` 또는 `건너뛰는길=있음`.\n"
    title = '7-4 건너뛰는 길'
elif KIND == 'fact8b':
    pre = rd(sys.argv[5]); files = {'PRE.md': sheet_of(pre), 'POST.md': SHEET, 'CHANGES.md': '## 바꾼 곳\n\n' + sec(rd(DOC.replace('post8b', 'rw')), '## 바꾼 곳'), 'FACT.md': rd(sys.argv[6])}
    P = HEAD.replace('SHEET.md(지문과 〈보기〉 문항)를 보고', 'PRE.md(다시 쓰기 전), POST.md(다시 쓴 판), CHANGES.md(다시 쓴 사람이 적은 바꾼 곳), FACT.md(다시 쓴 판의 사실 확인 결과)를 보고') + "다시 쓰면서 지문·〈보기〉의 뜻이 달라졌는지 본다. 전후 대응 문장을 나란히 놓고, 특히 FACT.md 가 '과장'·'확인 못 함'이라 한 것 가운데 다시 쓰면서 새로 생긴 것을 본다. 적용 조건, 적용 범위·수량, 인과 방향, 주체, 시간 순서, 실행 여부가 달라졌거나 원래 없던 사실이 더해졌으면 '있음'이다. CHANGES.md 에 '새 예'로 적혔고 기존 정의만으로 성립하는 가상 설명 예는 '더해진 사실'로 보지 않는다(실제 사건·새 일반 관계는 해당). 범위와 판정 근거가 그대로인 단순화는 '단순화(표시만)'로 따로 적는다. 다시 쓰기 전 판에도 있던 문제는 '공통 문제'로 따로 적고 세지 않는다.\n맨 위 '## 결론'(뜻 바뀜 없음 / 뜻 바뀜 있음: 문장). 달라진 문장은 전 → 후와 어느 항목인지 적는다. 맨 마지막 줄은 아래 형식 그대로 적어라(코드가 읽는다): `뜻바뀜=없음` 또는 `뜻바뀜=있음`.\n"
    title = '8b 7-3 전후 대응'
elif KIND == 'copy8b':
    files = {'POST.md': SHEET, 'STYLE.md': rtxt(f'style-{STYLEOF[base(PAN)]}.md'), 'RUNS.md': rd(sys.argv[6])}
    P = HEAD.replace('SHEET.md(지문과 〈보기〉 문항)를 보고', 'POST.md(새 지문과 문항), STYLE.md(문체 견본으로 준 기출 지문 둘), RUNS.md(코드가 찾은, 두 글에서 연속 4어절 이상 같은 구간)를 보고') + "RUNS.md 의 구간과, 견본의 고유한 사례·논증·문장이 낱말만 바꿔 POST.md 에 옮겨졌는가를 본다. 옮겨졌으면 '있음'이다. 짧은 상투 표현은 해당하지 않는다.\n맨 위 '## 결론'(견본 전재 없음 / 견본 전재 있음: 구간). 맨 마지막 줄은 아래 형식 그대로 적어라(코드가 읽는다): `견본전재=없음` 또는 `견본전재=있음`.\n"
    title = '8b 견본 전재'
else: raise SystemExit('KIND')
a = codex(P, files, f'jt11{PAN}{KIND}.')
if pat: assert re.match(pat, concl(a)), KIND + ' 결론 형식: ' + concl(a)[:80]
else: assert flag(a, {'skip': '건너뛰는길', 'fact8b': '뜻바뀜', 'copy8b': '견본전재'}[KIND]) in ('없음', '있음'), KIND + ' 마지막 줄 형식'
open(os.path.join(D, OUTP), 'w', encoding='utf8').write(f'# {title} ({DOC}, 의도 정답 {ANS}번, codex gpt-6.1-sol, 새 세션)\n\n' + a.strip() + '\n'); print(PAN, DOC, KIND, concl(a)[:90])
