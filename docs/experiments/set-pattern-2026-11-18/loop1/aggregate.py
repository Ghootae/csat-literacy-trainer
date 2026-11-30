# loop1 집계 (측정만). fix1/aggregate.py 형식을 따름. 실행: ROUND=1|2 python3 aggregate.py → r1|r2/aggregate-out.md
import json,re,collections,os
R_=os.environ['ROUND']; H=os.path.dirname(os.path.abspath(__file__))+'/'; C=H+'r'+R_+'/'; SP=H+'../'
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
def kf(base): return {k['key']:k['folder'] for k in json.load(open(base+'KEY.json'))}
R={};MISS=[];R0={}
for k in KEYS: R[k['key']],m=load(C,k['folder']); MISS+=m
if R_=='2':
    r1=kf(H+'r1/'); f1=kf(SP+'fix1/')
    for key in ('GEN5','GEN6','K-top-gongsi12'): R0[(key,'r1')],_=load(H+'r1/',r1[key])
    for key in ('GEN3','GEN4','K-top-gongsi12'): pass
    R0[('FIX3','fix1')],_=load(SP+'fix1/',f1['FIX3']); R0[('FIX4','fix1')],_=load(SP+'fix1/',f1['FIX4']); R0[('K-top-gongsi12','fix1')],_=load(SP+'fix1/',f1['K-top-gongsi12'])
sc=lambda rs:mean([SC[r['grade']] for _,_,r in rs])
dc=lambda rs:collections.Counter(x for _,_,r in rs for x in (r.get('defects') or []))
O=[];W=O.append; W(f'# loop1 {R_}회차 집계 (자동 생성, 측정만)\n'); W(f'정상 회차 {sum(map(len,R.values()))}/{8*len(KEYS)}, 빈 회차 {MISS or "없음"}\n')
M={};D={};OK={};NO={}
W('## a. 문항별 (수능 같음 2 / 중 1 / 수능 아님 0, 평가자 4명×2회차=8회)\n')
W('| 폴더 | 키 | 구분 | 정답 | 평균 | 같음/중/아님 | 정답 일치 | 결함 표시 |'); W('|---|---|---|---|---|---|---|---|')
for k in KEYS:
    key=k['key']; rs=R[key]; g=[r['grade'] for _,_,r in rs]; M[key]=sc(rs); OK[key]=sum(r['answer']==k['answer'] for _,_,r in rs); NO[key]=g.count('수능 아님'); D[key]=dc(rs)
    W(f"| {k['folder']} | {key} | {k['kind']} | {k['answer']} | **{M[key]:.3f}** | {g.count('수능 같음')}/{g.count('중')}/{g.count('수능 아님')} | {OK[key]}/8 | {dict(D[key]) or '없음'} |")
bottom=lambda t: NO[t]>=4 or OK[t]<4
if R_=='1':
    W('\n## b. 1회차 바닥 확인\n')
    for t in ('GEN5','GEN6'): W(f"- {t}: 수능 아님 {NO[t]}/8, 정답 일치 {OK[t]}/8 → {'**1회차 바닥**' if bottom(t) else '바닥 아님'}")
else:
    G=M['K-top-gongsi12']
    def verdict(t):
        s_=M[t]
        if bottom(t): return '미달(바닥)'
        if s_>=1.5 and G-s_<=0.4: return '원본 수준'
        if s_>1.25: return '경계 위'
        return '기준 아래'
    W('\n## b. 미리 정한 판정 (G = 2회차 원본)\n'); V={}
    for t in ('FIX5','FIX6','GEN5','GEN6','FIX3','FIX4'):
        V[t]=verdict(t); W(f"- {t}: 점수 {M[t]:.3f}, 수능 아님 {NO[t]}/8, 정답 일치 {OK[t]}/8, ㉳ {D[t].get('㉳',0)}/8{' (4/8 이상, 함께 표시)' if D[t].get('㉳',0)>=4 else ''} → **{V[t]}** (G − 점수 = {G-M[t]:+.3f})")
    d5=M['FIX5']-M['GEN5']; d6=M['FIX6']-M['GEN6']; av=(d5+d6)/2
    W(f"- 고치기 효과(새 주제, 2회차 같은 회차): FIX5 − GEN5 = {d5:+.3f}, FIX6 − GEN6 = {d6:+.3f}, 평균 **{av:+.3f}** → **{'고치기 효과 있음' if av>=.25 else ('나빠짐' if av<=-.25 else '효과 없음')}**")
    nb=sum(V[t]=='원본 수준' for t in ('FIX5','FIX6')); W(f"- 전 과정 재현: FIX5 {V['FIX5']}, FIX6 {V['FIX6']} → **{'전 과정 재현됨' if nb==2 else ('반쯤 재현' if nb==1 else '재현 안 됨')}**")
    W(f"- 버팀: FIX4 {M['FIX4']:.3f}(fix1 {sc(R0[('FIX4','fix1')]):.3f}), FIX3 {M['FIX3']:.3f}(fix1 {sc(R0[('FIX3','fix1')]):.3f}) → **{'fix1 결과 버팀' if M['FIX4']>=1.5 and M['FIX3']>=1.25 else 'fix1 결과 흔들림'}**")
    W(f"- 1회차 → 2회차: GEN5 {sc(R0[('GEN5','r1')]):.3f} → {M['GEN5']:.3f}, GEN6 {sc(R0[('GEN6','r1')]):.3f} → {M['GEN6']:.3f}, 원본 {sc(R0[('K-top-gongsi12','r1')]):.3f} → {M['K-top-gongsi12']:.3f} (원본 차이 {M['K-top-gongsi12']-sc(R0[('K-top-gongsi12','r1')]):+.3f} → {'채점기 흔들림 있음' if abs(M['K-top-gongsi12']-sc(R0[('K-top-gongsi12','r1')]))>0.5 else '채점기 흔들림 없음'}; fix1 때 원본 {sc(R0[('K-top-gongsi12','fix1')]):.3f})")
    W('\n## b2. 1회차 지적이 2회차 FIX 평가 이유에서 다시 나온 회차 수 (낱말 기준)\n')
    PAT={'다리 문장':'말미|마지막 문장|한 문장에 묶|한 문장으로|다리','같은 쟁점':'②|반복|먼저 드러|핵심 오|같은 쟁점','정답 쉬움':'단순|바로|쉽게|드러나|한 문장|명확|부담이 낮|부담이 약|얕','〈보기〉 없이 판단':'〈보기〉 없이|보기 없이'}
    W('| 지적 | FIX5 | GEN5 | FIX6 | GEN6 |'); W('|---|---|---|---|---|')
    for name,pt in PAT.items():
        p=re.compile(pt); W(f"| {name} (`{pt}`) | "+' | '.join(f"{sum(1 for _,_,r in R[t] if p.search(r.get('reason','')))}/8" for t in ('FIX5','GEN5','FIX6','GEN6'))+' |')
    W('\n## b3. 문항별 상세\n')
    for t in ('FIX5','FIX6','GEN5','GEN6'):
        kk=[x for x in KEYS if x['key']==t][0]; maj=collections.Counter(r['answer'] for _,_,r in R[t]).most_common(1)[0][0]
        W(f"- {t}: 정답 {kk['answer']}, 채점기 다수 답 {maj} → {'같음' if maj==kk['answer'] else '다름'}; 결함 {dict(D[t]) or '없음'}")
        bad=[(run,i,r) for run,i,r in R[t] if r['answer']!=kk['answer']]
        W('  - 고른 답이 정답 아닌 회차: '+('없음' if not bad else ''))
        for run,i,r in bad: W(f"    - r{run}-{i} 답 {r['answer']} [{r['grade']}]: {r['reason']}")
W('\n## c. 평가 이유 전부 (평가자 8회)\n')
for k in KEYS:
    key=k['key']; W(f"### {k['folder']} {key} ({k['kind']}, {M[key]:.3f}, 정답 {k['answer']})")
    for run,i,r in R[key]: W(f"- r{run}-{i} [{r['grade']}] 답 {r['answer']} 결함 {r.get('defects') or '없음'}: {r['reason']}")
open(C+'aggregate-out.md','w',encoding='utf8').write('\n'.join(O)+'\n'); print('\n'.join(O))
