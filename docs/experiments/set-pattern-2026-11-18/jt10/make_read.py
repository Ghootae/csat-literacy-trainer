# jt10 5단계 읽기 묶음(0원). 인문·법: 원본 → 쌍둥이 가 → 나(고치기 전 / 다시 쓴 판을 random.seed(20261205) 로 섞음), 발문·선지·해설은 한 번(해설은 jt9 읽기 묶음 것). 과학: 멈춘 판은 한 줄. 출처·검사 결과는 적지 않음.
import re, sys, os, random
SP = 'docs/experiments/set-pattern-2026-11-18'; O = SP + '/jt10'
sys.path.insert(0, O); from common import sec, bogi, stem_choices
def rd(p): return open(p, encoding='utf8').read()
j9 = rd(SP + '/READ-jt9-ghootae.md')
def panel9(title):
    a = j9.index('## ' + title); z = j9.find('\n---', a); return j9[a:z]
random.seed(20261205)
PAN = [('GS12', '공손룡·후기 묵가(인문)'), ('BL', '건축법(사회·법)')]
out = ['# 읽기 묶음: 지문을 다시 써 보았습니다 (Ghootae 용, 정답·해설 포함판)\n', '인문·법은 원본(수능 기출) 다음에 쌍둥이 **가**와 **나**가 옵니다. 두 판은 발문과 ①~⑤ 선지가 글자 그대로 같고, 지문과 〈보기〉의 말하는 방식만 다릅니다. 그래서 발문·선지·정답·해설은 가·나 뒤에 한 번만 실었습니다. 판마다 끝의 빈칸을 채워 주세요.\n', '---\n']
key = ['# 읽기 묶음 가/나 키 (Ghootae 읽은 뒤 연다)\n']
checks = []
for pan, title in PAN:
    s = panel9(title); orig = s[s.index('### 원본'):s.index('### 새 쌍둥이')].rstrip()
    new = s[s.index('### 새 쌍둥이'):]; a = new.index('#### 정답 · 경쟁 선지 · 해설'); z = new.index('**이 판 답하기:**'); expl = new[a:z].strip()
    docs = {'고치기 전(jt9 chosen)': rd(f'{O}/{pan}/prev.md'), '다시 쓴 판(jt10 rewrite)': rd(f'{O}/{pan}/rewrite.md')}
    order = list(docs); random.shuffle(order)
    sc = [stem_choices(sec(d, '## 문항')) for d in docs.values()]; assert sc[0] == sc[1]
    out += [f'## {title}\n', orig, '']
    for lab, k in zip('가나', order):
        d = docs[k]; b = bogi(sec(d, '## 문항'))
        out += [f'### 쌍둥이 {lab}\n', '#### 지문\n', sec(d, '## 지문'), '\n#### 〈보기〉\n', '\n'.join('> ' + l.rstrip() + '  ' if l.strip() else '>' for l in b.split('\n')), '']
        key.append(f'- {pan} {lab} = {k}')
        checks.append((pan, lab, '〈보기〉 글자', len(re.sub(r'\s', '', b)), '선지 섞임', '①' in b))
    st = sc[0]
    out += ['### 문항 (가·나 공통)\n', st[0], ''] + [c + '  ' for c in st[1:]] + ['', expl, '\n**이 판 답하기:** 더 읽기 쉬운 쪽: ___ · 그래도 걸리는 문장: ___\n', '---\n']
if os.path.exists(f'{O}/PL10/chosen.md'): raise SystemExit('과학 chosen 있음: 과학 칸을 새로 짜야 함')
out += ['## 플라스틱(과학)\n', '이 판은 점검에서 멈춤\n', '---\n']
open(SP + '/READ-jt10-ghootae.md', 'w', encoding='utf8').write('\n'.join(out)); open(O + '/KEY-read.md', 'w', encoding='utf8').write('\n'.join(key) + '\n')
t = rd(SP + '/READ-jt10-ghootae.md')
for c in checks: print(*c)
print('발문 수:', t.count('적절하지 않은 것은?'), '(원본 2 + 쌍둥이 공통 2 = 4 기대) | 빈칸:', t.count('이 판 답하기'))
print('금칙어:', [w for w in ('jt9', 'jt10', '말투', '걸림 검사', 'chosen', 'rewrite', '고치기 전', 'codex', '설계도') if w in t])
