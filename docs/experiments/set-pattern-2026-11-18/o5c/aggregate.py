# o5c 실험 규칙 KX6·KX7 시험 집계 (o5/aggregate.py 기반, 측정만). 실행: python3 <이 파일>
import json, re, collections, os, glob
C=os.path.dirname(os.path.abspath(__file__))+'/'; SP=os.path.abspath(C+'..')+'/'
SC={'수능 같음':2,'중':1,'수능 아님':0}
KEYS=json.load(open(C+'KEY.json'))
def blocks(t): return json.loads(re.findall(r'```json\s*(.*?)```',t,re.S)[-1])
R={}; MISS=[]
for k in KEYS:
    R[k['key']]=[]
    for run in (1,2):
        for i in range(1,5):
            try:
                b=blocks(open(C+f"{k['folder']}/REPORT-eval-r{run}-{i}.md",encoding='utf8').read()); assert len(b)==1; R[k['key']].append((run,i,b[0]))
            except Exception: MISS.append((k['key'],run,i))
mean=lambda xs: sum(xs)/len(xs)
M={}; NO={}; O=[]; W=O.append; D={}; GR={}
W('# o5c 실험 규칙 KX6·KX7 시험 집계 (자동 생성, 측정만)\n')
W(f'평가 회차: 정상 {sum(len(v) for v in R.values())}/{8*len(KEYS)}, 빈 회차 {MISS or "없음"}\n')
OLD={'TW-B-exp2':('TW-B-exp(o5)',0.250,'0/2/6'),'BL-B-exp2':('BL-B-exp(o5)',1.500,'4/4/0'),'KX-표면장력':('KX-표면장력(o5)',1.500,'4/4/0')}
W('## a. 문항별 (수능 같음 2 / 중 1 / 수능 아님 0, 8회)\n')
W('| 폴더 | 키 | 구분 | 정답 | 평균 | 같음/중/아님 | 정답 일치 | 결함 표시 | 옛 판 |'); W('|---|---|---|---|---|---|---|---|---|')
for k in sorted(KEYS,key=lambda k:k['key']):
    key=k['key']; rs=[r for _,_,r in R[key]]; g=[r['grade'] for r in rs]; M[key]=mean([SC[x] for x in g]); NO[key]=g.count('수능 아님'); GR[key]=g
    D[key]=collections.Counter(x for r in rs for x in (r.get('defects') or []))
    n,v,c=OLD[key]; W(f"| {k['folder']} | {key} | {k['kind']} | {k['answer']} | **{M[key]:.3f}** | {g.count('수능 같음')}/{g.count('중')}/{g.count('수능 아님')} | {sum(r['answer']==k['answer'] for r in rs)}/{len(rs)} | {dict(D[key]) or '없음'} | {n} {v:.3f} ({c}) |")
gen=['TW-B-exp2','BL-B-exp2']; G=mean([M[x] for x in gen]); Mm=1.344; floor=sum(NO[x]>=4 for x in gen)
v='미달(바닥)' if floor>=1 else ('통과(같은 갈래 기출 수준)' if G>=Mm-0.4 else ('거의' if G>=Mm-0.8 else '미달'))
W('\n## b. 실험 칸 판정\n')
W(f'- 새 G = (TW-B-exp2 {M["TW-B-exp2"]:.3f} + BL-B-exp2 {M["BL-B-exp2"]:.3f}) / 2 = **{G:.3f}**, M = {Mm} (o5 그대로), G−M = {G-Mm:+.3f}, 바닥(수능 아님 4/8↑) = {floor}')
W(f'- 칸 판정: **{v}** (o5 판정: 미달(바닥), G 0.875)')
d=abs(M['KX-표면장력']-1.5)
W(f"\n## c. 채점기 흔들림: KX-표면장력 다시 {M['KX-표면장력']:.3f} vs o5 1.500, 차이 {M['KX-표면장력']-1.5:+.3f}"+(' → **채점기 흔들림 큼**(0.5 넘게 다름)' if d>0.5 else ' (0.5 이내)'))
t,b=M['TW-B-exp2'],M['BL-B-exp2']
if NO['TW-B-exp2']<4 and NO['BL-B-exp2']<4 and b>=1.1: ver='채택'
elif D['TW-B-exp2']['㉳']>=4: ver='KX6 효과 없음'
elif b<1.1: ver='새 규칙이 좋은 문항을 해침 의심'
else: ver='보류'
W(f"\n## d. KX6·KX7 채택 판정 (미리 정한 기준 기계 적용): **{ver}**")
W(f"- TW-B-exp2: 수능 아님 {NO['TW-B-exp2']}/8, ㉳ {D['TW-B-exp2']['㉳']}/8 · BL-B-exp2: 수능 아님 {NO['BL-B-exp2']}/8, 평균 {b:.3f}(기준 1.1)")
W('\n## e. 정답 판정이 두 단계인가 (평가 이유 안의 표현 수, 8회)\n')
pat1=re.compile(r'(하나|한 문장|규칙 하나|대입|한 단계|단순|직접 대응|그대로)')
for k in KEYS:
    key=k['key']; rs=[r for _,_,r in R[key]]
    c1=sum(bool(pat1.search(r['reason'])) for r in rs); c2=sum('㉲' in (r.get('defects') or []) for r in rs)
    W(f"- {key}: 이유에 '규칙 하나 대입·한 문장·단순·직접 대응·그대로' 계열 표현 {c1}/8, ㉲ 표시 {c2}/8")
W('\n## 문항별 평가자 이유 (8회 전부)\n')
for k in sorted(KEYS,key=lambda k:k['key']):
    key=k['key']; W(f"### {k['folder']} {key} (평균 {M[key]:.3f}, 정답 {k['answer']})")
    for run,i,r in R[key]: W(f"- r{run}-{i} [{r['grade']}] 답 {r['answer']} 결함 {r.get('defects') or '없음'}: {r['reason']}")
open(C+'aggregate-out.md','w',encoding='utf8').write('\n'.join(O)+'\n'); print('\n'.join(O[:30]))
