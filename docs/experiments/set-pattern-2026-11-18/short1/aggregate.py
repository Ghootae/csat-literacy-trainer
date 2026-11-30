# short1 집계 (측정만). loop1/aggregate.py 복사, 판정·상세 절을 short1 용으로 바꿈. 실행: python3 aggregate.py
# loop1 집계 (측정만). fix1/aggregate.py 형식을 따름. 실행: ROUND=1|2 python3 aggregate.py → r1|r2/aggregate-out.md
import json,re,collections,os
H=os.path.dirname(os.path.abspath(__file__))+'/'; C=H; SP=H+'../'
SC={'수능 같음':2,'중':1,'수능 아님':0}
def blocks(t): return json.loads(re.findall(r'```json\s*(.*?)```',t,re.S)[-1])
mean=lambda x:sum(x)/len(x)
def load(base,folder):
    out=[];miss=[]
    for run in (1,2):
        for i in range(1,5):
            try: b=blocks(open(f'{base}{folder}/REPORT-eval-r{run}-{i}.md',encoding='utf8').read()); assert len(b)==1; out.append((run,i,b[0]))
            except Exception: miss.append((folder,run,i))
    return out,miss
KEYS=json.load(open(C+'KEY.json'))
R={};MISS=[]
for k in KEYS: R[k['key']],m=load(C,k['folder']); MISS+=m
def kf(base): return {k['key']:k['folder'] for k in json.load(open(base+'KEY.json'))}
R0={}
f1=kf(SP+'fix1/'); q2=kf(SP+'loop1/r2/')
for key in ('FIX3','FIX4'): R0[key]=load(SP+'fix1/',f1[key])[0]
R0['K-fix1']=load(SP+'fix1/',f1['K-top-gongsi12'])[0]
for key in ('FIX5','FIX6','K-top-gongsi12'): R0[key+'-l1']=load(SP+'loop1/r2/',q2[key])[0]
sc=lambda rs:mean([SC[r['grade']] for _,_,r in rs])
dc=lambda rs:collections.Counter(x for _,_,r in rs for x in (r.get('defects') or []))
O=[];W=O.append; W('# short1 집계 (자동 생성, 측정만)\n'); W(f'정상 회차 {sum(map(len,R.values()))}/{8*len(KEYS)}, 빈 회차 {MISS or "없음"}\n')
CH=json.load(open(C+'check.json')); M={};D={};OK={};NO={}
W('## a. 문항별 (수능 같음 2 / 중 1 / 수능 아님 0)\n')
W('| 폴더 | 키 | 구분 | 정답 | 평균 | 같음/중/아님 | 정답 일치 | 결함 표시 |'); W('|---|---|---|---|---|---|---|---|')
for k in KEYS:
    key=k['key']; rs=R[key]; g=[r['grade'] for _,_,r in rs]; M[key]=sc(rs); OK[key]=sum(r['answer']==k['answer'] for _,_,r in rs); NO[key]=g.count('수능 아님'); D[key]=dc(rs)
    W(f"| {k['folder']} | {key} | {k['kind']} | {k['answer']} | **{M[key]:.3f}** | {g.count('수능 같음')}/{g.count('중')}/{g.count('수능 아님')} | {OK[key]}/8 | {dict(D[key]) or '없음'} |")
G=M['K-top-gongsi12']; bottom=lambda t: NO[t]>=4 or OK[t]<4
def verdict(t):
    if bottom(t): return '미달(바닥)'
    if M[t]>=1.5 and G-M[t]<=0.4: return '원본 수준'
    return '경계 위' if M[t]>1.25 else '기준 아래'
W('\n## b. 미리 정한 판정 (G = 이번 회차 원본)\n')
for t in [f'SHORT{n}' for n in (3,4,5,6)]+[f'FIX{n}' for n in (3,4,5,6)]:
    W(f"- {t}: 점수 {M[t]:.3f}, 수능 아님 {NO[t]}/8, 정답 일치 {OK[t]}/8, ㉳ {D[t].get('㉳',0)}/8 → **{verdict(t)}** (G − 점수 = {G-M[t]:+.3f})")
ds=[M[f'SHORT{n}']-M[f'FIX{n}'] for n in (3,4,5,6) if not CH[str(n)]['changed']]; Dm=mean(ds)
W('- SHORT − FIX(같은 회차): '+', '.join(f"{n}: {M[f'SHORT{n}']-M[f'FIX{n}']:+.3f}" for n in (3,4,5,6))+f' → D 평균 **{Dm:+.3f}** → **'+('길이 덕 아님(줄여도 유지)' if Dm>=-0.25 else ('길이 덕 큼' if Dm<=-0.5 else '길이 덕 조금'))+'**')
W('- 이전 회차 점수(참고): FIX3 fix1 %.3f / loop1 %.3f, FIX4 fix1 %.3f / loop1 %.3f, FIX5 loop1 %.3f, FIX6 loop1 %.3f'%(sc(R0['FIX3']),M['FIX3'],sc(R0['FIX4']),M['FIX4'],sc(R0['FIX5-l1']),sc(R0['FIX6-l1'])))
W(f"- 원본: 이번 {G:.3f}, loop1 {sc(R0['K-top-gongsi12-l1']):.3f}, fix1 {sc(R0['K-fix1']):.3f} → {'채점기 흔들림 있음' if abs(G-sc(R0['K-top-gongsi12-l1']))>0.5 else '채점기 흔들림 없음'}")
W('\n## b2. 지적 계열 회차 수 (낱말 기준, SHORT | FIX)\n')
PAT={'〈보기〉 없이 판단(㉯)':'〈보기〉 없이|보기 없이','쓰이지 않는 사실(㉰)':'쓰이지|불필요|판단에 쓰','한 문장/단순 대입':'한 문장|단순|바로|쉽게|대입|드러나'}
W('| 지적 | '+' | '.join(f'S{n}/F{n}' for n in (3,4,5,6))+' |'); W('|---|---|---|---|---|')
for name,pt in PAT.items():
    p=re.compile(pt); W(f'| {name} (`{pt}`) | '+' | '.join(f"{sum(1 for _,_,r in R[f'SHORT{n}'] if p.search(r.get('reason','')))}/8 · {sum(1 for _,_,r in R[f'FIX{n}'] if p.search(r.get('reason','')))}/8" for n in (3,4,5,6))+' |')
W('| 결함 ㉯ | '+' | '.join(f"{D[f'SHORT{n}'].get('㉯',0)} · {D[f'FIX{n}'].get('㉯',0)}" for n in (3,4,5,6))+' |')
W('| 결함 ㉰ | '+' | '.join(f"{D[f'SHORT{n}'].get('㉰',0)} · {D[f'FIX{n}'].get('㉰',0)}" for n in (3,4,5,6))+' |')
W('\n## b3. 정답 아닌 답을 고른 회차\n')
for k in KEYS:
    bad=[(run,i,r) for run,i,r in R[k['key']] if r['answer']!=k['answer']]
    if bad:
        for run,i,r in bad: W(f"- {k['key']} r{run}-{i} 답 {r['answer']} [{r['grade']}]: {r['reason']}")
if not any(r['answer']!=k['answer'] for k in KEYS for _,_,r in R[k['key']]): W('- 없음')
W('\n## c. 평가 이유 전부 (평가자 8회)\n')
for k in KEYS:
    key=k['key']; W(f"### {k['folder']} {key} ({k['kind']}, {M[key]:.3f}, 정답 {k['answer']})")
    for run,i,r in R[key]: W(f"- r{run}-{i} [{r['grade']}] 답 {r['answer']} 결함 {r.get('defects') or '없음'}: {r['reason']}")
open(C+'aggregate-out.md','w',encoding='utf8').write('\n'.join(O)+'\n'); print('\n'.join(O))
