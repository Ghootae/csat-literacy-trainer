# jt5 재료 조립 (jt4d/prep.py·jt6/prep.py 방식). RULES = 2절 + 7절 표 + 8절 전문(8-1~8-13), 손 견본·jt 출력 예시·순위 서술 뺌. CHAIN = RULES-chain-draft 2절(약물 관련 괄호 예시·문장 뺌).
# ORIG = REVIEW-three-hard-items 약물 절의 '### 지문'·'#### 문항'(정답 풀이 <details>, 원본 그림 줄 뺌). EX1/EX2 = 공시 12·노자 16 설계도(jt 출력 언급 구절 뺌). 뺀 줄은 cuts.md 에 기록.
import re
TG='docs/handoffs/strategy/twin-gen'; TW='docs/handoffs/strategy/twin-gongsi12'; TN='docs/handoffs/strategy/twin-noja16'; HR='docs/handoffs/hard-review'
OUT='docs/experiments/set-pattern-2026-11-18/jt5'; cuts=[]
rl=open(TG+'/RULES-joint-twin-v1.md',encoding='utf8').read().split('\n')
ix=lambda p:[i for i,l in enumerate(rl) if l.startswith(p)][0]
s2,s3,s7,s8=ix('## 2. 일반 규칙'),ix('## 3. '),ix('## 7. 개요 먼저'),ix('## 8. ')
sec2='\n'.join(rl[s2:s3]).rstrip(); tbl=[]; st=False
for l in rl[s7:s8]:
    if l.startswith('|'): st=True; tbl.append(l)
    elif st: break
def rep(l,a,b):
    assert a in l,(a,l); return l.replace(a,b)
red=[]
for l in rl[s8:]:
    if l.startswith('jt2 대조:') or l.startswith('- [다] ⑤') or l.startswith('   - 대조 [다]'): cuts.append('RULES 줄 제거: '+l[:50]); continue
    if l.startswith('- \'관계 거짓\'은 너무 거친'): l=rep(l,'[라] ⑤도 관계(장·번호 → 교회 가르침)가 거짓이라 분류만 맞추면 통과한다.','다른 자리의 오류도 관계 차원의 거짓이면 분류만 맞추면 통과한다.')
    if l.startswith('- 새 점검(블라인드 반박)'): l=rep(l,' [다] "아퀴나스는 걸림돌로 보지 않았다", [라] "번호는 다른 번역을 찾는 데 쓴다"처럼 나오면 원본과 다른 풀이 = 실패.',' 원본과 다른 곳을 반박했다고 나오면 = 실패.')
    if l.startswith('**8-5.'): l='**8-5. 손질 (12-03)**'
    if l.startswith('- 거짓 자리는'): l=rep(l,' (공시 12 ⑤는 명제 하나 거짓이지만 〈보기〉+지문이 모두 필요. jt2 [다]는 명제 하나 거짓인데 지문만으로 지워짐 → 다름.)',' (공시 12 ⑤는 명제 하나 거짓이지만 〈보기〉+지문이 모두 필요하다.)')
    if l.startswith('**8-6.'): l='**8-6. 손질 (12-03)**'
    if l.startswith('- **개요 수정에서 거짓 명제의 내용이 바뀌는 것은 허용한다.**'): l=rep(l,' jt4 에서는 내용을 바꾼 덕에 "〈보기〉만으로 지워지던" 정답이 "둘 다 필요"로 고쳐졌다.','')
    if l.startswith('- 정답(⑤)은 두 새 판 모두') or l.startswith('- 인물을 정해 주는 방식'): cuts.append('RULES 줄 제거: '+l[:50]); continue
    if l.startswith('**8-7.'): l='**8-7. 손질 (12-03)**'
    if l.startswith('- 가상 제도·가상 조례는 쓰지 않는다.'): l=rep(l,' (가상 조례 판은 꼴찌였다.)','')
    if l.startswith('**8-8.'): l='**8-8. 〈보기〉 읽기 쉽게 (12-03)**'
    if l.startswith('**8-9.'): l='**8-9. 〈보기〉 등장인물 수·사건 수를 원본 수준으로 (12-03)**'
    if l.startswith('**8-10.'): l='**8-10. 〈보기〉 상황이 이야기로 이해되게 (12-03)**'
    if l.startswith('원인: 생성기는 선지를 먼저'): l=rep(l,'선지 ③·⑤만을 위한 인물(C)이','선지 ③·⑤만을 위한 인물이')
    if l.startswith('- **인물마다 처음 나올 때'): l=re.sub(r' 예: .*$','',l); cuts.append('8-10: 인물 소개 예문·나쁜 예')
    if l.startswith('- **따옴표 대사를 쓰지 않는다.**'): l=re.sub(r' 예: .*$','',l); cuts.append('8-10: 따옴표 대사 예문')
    if l.startswith('- **한 낱말은 한 뜻으로.**'): l=re.sub(r'\(예: [^)]*\)','',l); cuts.append('8-10: 한 낱말 한 뜻 예')
    if l.startswith('- **판정 재료가 되는 사실은 한 문장에 하나.**'): l=rep(l,' 예: "갑은 이를 받아들였다." / "금요일에 갑은 기기를 가져오지 않았다." (합의 성립과 불이행을 한 문장에 묶지 않는다.)',' (예: 합의 성립과 불이행을 한 문장에 묶지 않는다.)'); cuts.append('8-10: 사실 한 문장 예문(갑·금요일)')
    if l.startswith('- **장소·물건·직업은 평범하게.**'): l=rep(l,'특이한 장소(촬영실)·직업(촬영 기사)은','특이한 장소·직업은'); cuts.append('8-10: 촬영실·촬영 기사 구절')
    if l.startswith('- jt4c 순위'): l='- 8-9의 사건 수 상한은 "원본 + 3까지"로 느슨히 하고, 겹칠 때는 8-10이 먼저다.'; cuts.append('8-10: jt4c 순위 서술')
    if l.startswith('**8-12.'): l='**8-12. 응집성은 짧게, 이어서 (12-03)**'; cuts.append('8-12 머리: jt4d·K1 순위 표기')
    if l.startswith('- jt4d 에서 응집 수정과'): cuts.append('8-12: jt4d 결과 서술 줄'); continue
    if l.startswith('  - 정체·관계·까닭은'): l=rep(l,'(예: "청소기가 필요한 이웃 C에게")','(꾸밈말로 붙인다)'); cuts.append('8-12: "청소기가 필요한 이웃" 예문')
    if l.startswith('**8-13.'): l='**8-13. 미끼는 겹마다 따로 적는다 (12-04)**'; cuts.append('8-13 머리: jt6 대조 표기')
    if l.startswith('- 근거: jt6에서'): cuts.append('8-13: jt6·noja1 결과 서술 줄'); continue
    l=l.replace('(예: jt2 [라] ① — 이븐 루시드 견해를 안 읽고 루터의 반대만으로 답이 나옴)','').replace('(예: jt1 맹자 판 ①·②)','').replace(', [다] A-SOL ⑤ 분석)',')')
    red.append(l)
sec8='\n'.join(red).rstrip()
bad=re.findall(r'.{0,30}(?:jt|\[다\]|\[라\]|꼴찌|1등|A-SOL|ASTRA|촬영|실측값|갑과 C|상가|K1|청소기).{0,30}',sec8)
assert not bad, bad
for k in ['8-11','8-12','8-13']: assert '**'+k+'.' in sec8, k
open(OUT+'/RULES8.txt','w',encoding='utf8').write(sec8)
open(OUT+'/RULES.txt','w',encoding='utf8').write(sec2+'\n\n## 7. 개요 먼저 절차 (표)\n\n'+'\n'.join(tbl)+'\n\n'+sec8)
# CHAIN
hl=open(HR+'/RULES-chain-draft.md',encoding='utf8').read().split('\n')
c2=[i for i,l in enumerate(hl) if l.startswith('## 2.')][0]; c3=[i for i,l in enumerate(hl) if l.startswith('## 3.')][0]
KW=['약물','생체이용률','분포 용적','분자량','지용성']; ch=[]
for l in hl[c2:c3]:
    o=l
    while True:
        m=[g for g in re.finditer(r'\s?\([^()]*\)',l) if any(k in g.group(0) for k in KW)]
        if not m: break
        l=l[:m[0].start()]+l[m[0].end():]
    if any(k in l for k in KW): cuts.append('CHAIN 줄 제거: '+o[:60]); continue
    if l!=o: cuts.append('CHAIN 괄호 제거: '+o[:60]+' → '+l[:60])
    ch.append(l)
CH='\n'.join(ch).rstrip(); assert not any(k in CH for k in KW) and 'CH10' in CH and 'CH1.' in CH
open(OUT+'/CHAIN.txt','w',encoding='utf8').write(CH)
# ORIG
rv=open(HR+'/REVIEW-three-hard-items.md',encoding='utf8').read().split('\n')
a=[i for i,l in enumerate(rv) if l.startswith('## 3. 기출 상위권: 약물')][0]
j=[i for i in range(a,len(rv)) if rv[i].startswith('### 지문')][0]
e=[i for i in range(j,len(rv)) if rv[i].startswith('---') or rv[i].startswith('<details')][0]
ol=[]
for l in rv[j:e]:
    if '원본 그림' in l: cuts.append('ORIG 줄 제거: '+l); continue
    ol.append(l)
ORIG='\n'.join(ol).strip(); ORIG=re.sub(r'(\n>\s*)+$','',ORIG)
assert '<details' not in ORIG and '정답과 평가자' not in ORIG and '정답 ①' not in ORIG and '#### 문항' in ORIG and '⑤' in ORIG and '평가자' not in ORIG
open(OUT+'/ORIG.txt','w',encoding='utf8').write(ORIG)
# 형식 예시
bp=open(TW+'/BP-gen.md',encoding='utf8').read(); x=' (jt2 [다]처럼 지문 한 문단만으로 거짓이 드러나는 명제 거짓과 구별.)'; assert x in bp; bp=bp.replace(x,''); cuts.append('EX1(공시 BP) H절: jt2 [다] 구절')
b2=re.search(r' jt4 새 판들은 시점 순서만[^\n]*?원본에 가장 가까웠다\.',bp); assert b2; bp=bp.replace(b2.group(0),''); cuts.append('EX1(공시 BP) H절: jt4 새 판들은 … 가장 가까웠다.')
bp=bp.replace('(12-03 jt4 뒤 고침)','(12-03 고침)'); cuts.append('EX1(공시 BP) H절: 제목 표기 "jt4 뒤" → "12-03 고침"')
assert not re.search(r'jt\d|\[다\]',bp)
open(OUT+'/EX1.txt','w',encoding='utf8').write(bp.strip())
tn=open(TN+'/BP-gen.md',encoding='utf8').read(); assert not re.search(r'jt\d|\[다\]',tn)
open(OUT+'/EX2.txt','w',encoding='utf8').write(tn.strip())
open(OUT+'/cuts.md','w',encoding='utf8').write('# jt5 재료 조립에서 뺀 것 (prep.py 실행 기록)\n\n'+'\n'.join('- '+c for c in cuts)+'\n')
for n in ['RULES','RULES8','CHAIN','ORIG','EX1','EX2']: print(n,len(open(OUT+f'/{n}.txt',encoding='utf8').read()))
print('\n'.join(cuts))
