# jt11(jt10 복사) 7c 시비 점검(codex, 새 세션). 사용: python3 dispute.py <판> <문서파일명> <접미사: ''|-final|-r2|-final-r2>. 재료 = 풀이지(## 지문·## 문항)와 의도 정답 번호.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *
PAN, DOC, suf = sys.argv[1], sys.argv[2], (sys.argv[3] if len(sys.argv) > 3 else ''); D = os.path.join(HERE, PAN)
src = open(os.path.join(D, DOC), encoding='utf8').read(); SHEET = '## 지문\n\n' + sec(src, '## 지문') + '\n\n## 문항\n\n' + sec(src, '## 문항') + '\n'; ANS = answer_no(src); assert ANS, '정답 번호 없음'
HEAD = '작업 폴더의 SHEET.md(지문과 〈보기〉 문항)를 보고 아래 검사를 한다. 문항을 고치지 마라. 이 폴더의 파일 말고 다른 파일은 열지 말고 인터넷·API도 쓰지 마라. 쉬운 말로 한국어로 써라.\n\n'
P = HEAD + f"너는 수능 국어 이의 신청 심사자다. 이 문항의 출제자가 정한 정답은 {ANS}번이다. 정답이 아닌 네 선지 각각에 대해, 지문과 〈보기〉 문장을 근거로 '이 선지도 정답이 될 수 있다(발문의 조건에 맞는다)'는 가장 강한 이의를 써라. 근거 문장을 그대로 인용한다. 이어서 그 이의가 받아들여질지 판정한다: 성립(복수 정답 이의가 받아들여질 만함) / 약함(트집 수준, 출제 의도대로 풀면 걸리지 않음) / 불성립. 정답 선지에 대해서도 '정답이 아니다'는 가장 강한 이의를 같은 방식으로 쓰고 판정한다. 맨 위 '## 결론'(시비 없음 / 시비 있음: 선지 번호).\n"
a = codex(P, {'SHEET.md': SHEET}, f'jt11{PAN}7c.')
open(os.path.join(D, f'dispute{suf}.md'), 'w', encoding='utf8').write(f'# 7c 시비 점검 ({DOC}, 의도 정답 {ANS}번, codex gpt-6.1-sol, 새 세션)\n\n' + a.strip() + '\n')
print(PAN, suf, '7c 끝', len(a))
