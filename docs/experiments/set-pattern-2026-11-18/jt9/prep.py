# jt9 재료 조립(0원). 원본 셋 ORIG.txt, 형식 예시 EX1~EX3, 금지 주제 목록. 사용(저장소 루트): python3 docs/experiments/set-pattern-2026-11-18/jt9/prep.py
import re
SP='docs/experiments/set-pattern-2026-11-18'; O=SP+'/jt9'; TW='docs/handoffs/strategy/twin-gongsi12'; TN='docs/handoffs/strategy/twin-noja16'
cuts=[]
SRC={'GS12':(SP+'/calib-judge/gongsun-12/BLIND.md','# 지문:','④'),'BL':(SP+'/hb11/Q48/CHECK.md','# 지문','①'),'PL10':(SP+'/calib-judge/plastic-10/BLIND.md','# 지문:','③')}
for p,(f,start,ans) in SRC.items():
    L=open(f,encoding='utf8').read().split('\n')
    a=[i for i,l in enumerate(L) if l.startswith(start)][0]
    q=[i for i in range(a,len(L)) if L[i].startswith('## 문항')][0]
    e=[i for i in range(q,len(L)) if L[i].startswith('⑤')][0]
    body='\n'.join(L[a:e+1]).rstrip()
    assert all(c in body[body.index('## 문항'):] for c in '①②③④⑤') and '결함 표시' not in body and '블라인드' not in body, p
    open(f'{O}/{p}/ORIG.txt','w',encoding='utf8').write(body+f'\n\n정답: {ans}\n')
    # 원본 대조(H)용 풀이지: 정답 줄을 문항 밖으로
    psg=body[body.index('## 지문')+len('## 지문'):body.index('## 문항')].strip(); item=body[body.index('## 문항')+len('## 문항'):].strip()
    open(f'{O}/{p}/orig-sheet.md','w',encoding='utf8').write(f'## 지문\n\n{psg}\n\n## 문항\n\n{item}\n\n## 정답\n\n{ans}\n')
    cuts.append(f'{p} ORIG: {f} {a+1}~{e+1}줄')
# 형식 예시: jt5/prep.py 와 같은 방식으로 jt 출력 언급 구절만 뺌
bp=open(TW+'/BP-gen.md',encoding='utf8').read(); x=' (jt2 [다]처럼 지문 한 문단만으로 거짓이 드러나는 명제 거짓과 구별.)'; assert x in bp; bp=bp.replace(x,''); cuts.append('EX1(공시 BP): jt2 [다] 구절')
m=re.search(r' jt4 새 판들은 시점 순서만[^\n]*?원본에 가장 가까웠다\.',bp); assert m; bp=bp.replace(m.group(0),''); cuts.append('EX1(공시 BP): jt4 새 판들은 … 문장')
bp=bp.replace('(12-03 jt4 뒤 고침)','(12-03 고침)'); assert not re.search(r'jt\d|\[다\]',bp); open(O+'/EX1.txt','w',encoding='utf8').write(bp.strip())
tn=open(TN+'/BP-gen.md',encoding='utf8').read(); assert not re.search(r'jt\d|\[다\]',tn); open(O+'/EX2.txt','w',encoding='utf8').write(tn.strip())
d=open(SP+'/jt5/bp-api/BP-gen.md',encoding='utf8').read(); assert not re.search(r'jt\d|\[다\]',d), re.findall(r'.{20}jt\d.{20}',d); open(O+'/EX3.txt','w',encoding='utf8').write(d.strip())
# 금지 주제: jt8 목록의 모든 주제 이름 + 원본 셋의 주제
names=[l[2:].strip() for l in open(SP+'/jt8/banned-topics.md',encoding='utf8').read().split('\n') if l.startswith('- ')]
names+=['공손룡·후기 묵가의 명실론(원본)','건축법의 건축 유형(원본)','플라스틱 중합과 결정 영역(원본)']
open(O+'/banned-topics.md','w',encoding='utf8').write('# jt9 금지 주제 목록 (주제 이름만)\n\n출처: jt8/banned-topics.md 의 모든 주제 이름 + jt9 원본 셋의 주제. 세 판 공통.\n\n'+'\n'.join('- '+n for n in names)+'\n')
open(O+'/cuts.md','w',encoding='utf8').write('# jt9 재료 조립 기록 (prep.py)\n\n'+'\n'.join('- '+c for c in cuts)+'\n')
print('\n'.join(cuts)); print('금지 주제', len(names))
for n in ['EX1','EX2','EX3','RULES','RULES8','E','CHAIN']: print(n,len(open(f'{O}/{n}.txt',encoding='utf8').read()))
