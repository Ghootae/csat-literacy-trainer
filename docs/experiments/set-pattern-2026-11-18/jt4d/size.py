# jt4d 크기 점검(jt4c/size.py 복사: jt4d/common.py 를 쓴다). 사용: python3 size.py <문서경로> <출력경로>
# 코드: 〈보기〉 문장 수·공백 포함 글자 수. codex(새 세션): 〈보기〉만 보고 행위 주체·사건 목록, 이어서 꾸밈 세 겹·정체 미소개·선지가 쓰지 않는 사건 목록.
import sys, re, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *
doc, outp = sys.argv[1], sys.argv[2]; src = open(doc, encoding='utf8').read()
item = sec(src, '## 문항'); body, ch = bogi_and_choices(item); assert body and len(ch) == 5, (len(body), len(ch))
sents = [s for s in re.split(r'(?<=[.?!])\s+', body) if s.strip()]; nchar = len(body)
gen = sec(src, '## 크기', required=False)
P = ('작업 폴더의 SHEET.md 에 〈보기〉와 선지 ①~⑤가 있다. 문항을 고치지 마라. 이 폴더의 파일 말고 다른 파일은 열지 말고 인터넷·API도 쓰지 마라. 쉬운 말로 한국어로 써라.\n'
     '먼저 〈보기〉 문장만 보고 (1) 행위 주체(사람·회사) 목록을 적고, (2) 행위 주체 하나의 행동·인지 하나를 사건 하나로 센 사건 목록을 번호를 붙여 적어라(처음 누구인지 소개하는 문장은 사건으로 세지 않는다).\n'
     '그다음 (3) 꾸밈말이 한 명사 앞에 세 겹 이상 쌓인 문장(없으면 "없음"), (4) 처음 나올 때 정체가 소개되지 않은 사람·회사·물건(없으면 "없음"), (5) 선지 ①~⑤가 하나도 쓰지 않는 사건(없으면 "없음")을 목록으로 적어라.\n'
     '맨 마지막 줄에 정확히 "집계: 인물=N 사건=N" 형식으로 적어라.')
a = codex(P, {'SHEET.md': '## 〈보기〉\n\n' + body + '\n\n## 선지\n\n' + '\n'.join(ch) + '\n'}, 'jt4dsize.')
m = re.search(r'집계:\s*인물\s*=\s*(\d+)\s*사건\s*=\s*(\d+)', a); nper, nev = (int(m.group(1)), int(m.group(2))) if m else (None, None)
ok = (nper == 4 and nev is not None and 6 <= nev <= 8 and 4 <= len(sents) <= 6 and 300 <= nchar <= 400)
verdict = '크기 통과' if ok else '크기 기준 밖'
out = f'# 크기 점검 ({os.path.relpath(doc)})\n\n- 코드 집계: 문장 {len(sents)}, 글자(공백 포함) {nchar}\n- codex 집계: 인물 {nper}, 사건 {nev}\n- 생성기가 적은 크기: {gen.replace(chr(10), " / ") or "(없음)"}\n- 기준(미리 정함): 인물 4, 사건 6~8, 문장 4~6, 글자 300~400\n- **결론: {verdict}**\n\n## codex 응답 (새 세션)\n\n' + (a.strip() or '(빈 응답)') + '\n'
open(outp, 'w', encoding='utf8').write(out); print(os.path.basename(os.path.dirname(doc)), verdict, '문장', len(sents), '글자', nchar, '인물', nper, '사건', nev)
