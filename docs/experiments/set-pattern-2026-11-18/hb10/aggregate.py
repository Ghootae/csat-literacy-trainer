# hb10 집계 (측정만). hb8/aggregate.py 복사 후 새 문항 둘 각각 판정·차이·"반복" 지적 수 수정. 실행: python3 aggregate.py
import json,re,collections,os
C=os.path.dirname(os.path.abspath(__file__))+'/'; SP=C+'../'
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
TAGS=('hb1','hb2','hb3','hb4','hb5','hb7','hb9')
PK={t:{k['key']:k['folder'] for k in json.load(open(SP+t+'/KEY.json'))} for t in TAGS}
PREV={'PC-neg':['hb9'],'T5-B-V2':['hb9'],'HB-trial':['hb1','hb2','hb3','hb4','hb5','hb7','hb9']}
R={};MISS=[];R0={}
for k in KEYS:
    R[k['key']],m=load(C,k['folder']); MISS+=m
    for t in PREV.get(k['key'],[]): R0[(k['key'],t)],_=load(SP+t+'/',PK[t][k['key']])
sc=lambda rs:mean([SC[r['grade']] for _,_,r in rs])
dc=lambda rs:collections.Counter(x for _,_,r in rs for x in (r.get('defects') or []))
O=[];W=O.append; W('# hb10 집계 (자동 생성, 측정만)\n'); W(f'정상 회차 {sum(map(len,R.values()))}/{8*len(KEYS)}, 빈 회차 {MISS or "없음"}\n')
M={};D={};OK={};NO={}
W('## a. 문항별 (수능 같음 2 / 중 1 / 수능 아님 0, 평가자 4명×2회차=8회)\n')
W('| 폴더 | 키 | 구분 | 정답 | hb10 평균 | 앞 점수 | 같음/중/아님 | 정답 일치 | 결함 표시(hb10) |'); W('|---|---|---|---|---|---|---|---|---|')
for k in KEYS:
    key=k['key']; rs=R[key]; g=[r['grade'] for _,_,r in rs]; M[key]=sc(rs)
    OK[key]=sum(r['answer']==k['answer'] for _,_,r in rs); NO[key]=g.count('수능 아님'); D[key]=dc(rs)
    prev=', '.join(f"{sc(R0[(key,t)]):.3f}({t})" for t in PREV.get(key,[])) or ('2.000(o4 묶음, 묶음 점수)' if key=='T5-B-V2' else '(없음)')
    W(f"| {k['folder']} | {key} | {k['kind']} | {k['answer']} | **{M[key]:.3f}** | {prev} | {g.count('수능 같음')}/{g.count('중')}/{g.count('수능 아님')} | {OK[key]}/8 | {dict(D[key]) or '없음'} |")
def verdict(t):
    s_=M[t]; y=D[t].get('㉲',0)
    if NO[t]>=4 or OK[t]<4: v='미달(바닥)'
    elif s_>=1.5 and y<=2: v='재현됨'
    elif s_>=1.5: v='점수는 됨, ㉲ 남음'
    elif s_>1.25: v='경계'
    else: v='안 됨'
    return v,f"점수 {s_:.3f}, 수능 아님 {NO[t]}/8, 정답 일치 {OK[t]}/8, ㉳ {D[t].get('㉳',0)}/8{' (4/8 이상, 함께 표시)' if D[t].get('㉳',0)>=4 else ''}, ㉲ {y}/8, ㉯ {D[t].get('㉯',0)}/8"
W('\n## b. 미리 정한 판정\n')
v,d=verdict('PC-neg2'); W(f"- PC-neg2: {d} → **{v}**")
W(f"- PC-neg2 − PC-neg = {M['PC-neg2']:.3f} − {M['PC-neg']:.3f} = **{M['PC-neg2']-M['PC-neg']:+.3f}** (PC-neg hb9 때 {sc(R0[('PC-neg','hb9')]):.3f})")
hp=[sc(R0[('HB-trial',t)]) for t in PREV['HB-trial']]
W(f"- HB-trial 앞 일곱 번 평균 {mean(hp):.3f}, 이번 {M['HB-trial']:.3f}, 여덟 번 평균 {mean(hp+[M['HB-trial']]):.3f}")
t5=sc(R0[('T5-B-V2','hb9')])
W(f"- 채점기 흔들림(앞 점수와 0.5 넘게 다름): HB-trial {M['HB-trial']:.3f} vs {mean(hp):.3f} → {'있음' if abs(M['HB-trial']-mean(hp))>0.5 else '없음'}; T5-B-V2 {M['T5-B-V2']:.3f} vs hb9 {t5:.3f} → {'있음' if abs(M['T5-B-V2']-t5)>0.5 else '없음'}")
def cnt(name,pat):
    p=re.compile(pat); W(f'- "{name}" 계열 회차 수:')
    for k in KEYS:
        hits=[(run,i,r) for run,i,r in R[k['key']] if p.search(r.get('reason',''))]
        W(f"  - {k['key']}: {len(hits)}/8")
        if k['key']=='PC-neg2':
            for run,i,r in hits: W(f"    - r{run}-{i} [{r['grade']}]: {r['reason']}")
cnt('계산·수학·산수','계산|수학|산수|산술')
cnt('지문 문장·그대로 대입·한 문장','지문 문장|그대로 대입|한 문장|지문의 .{0,6}문장')
W('- 고른 답이 ③ 아닌 PC-neg2 회차:')
bad=[(run,i,r) for run,i,r in R['PC-neg2'] if r['answer']!='③']
for run,i,r in bad: W(f"  - r{run}-{i} 답 {r['answer']} [{r['grade']}]: {r['reason']}")
if not bad: W('  - 없음(8/8 ③)')
W('- 정답 시비(㉳)·"탄력성"·"구간"을 짚은 평가 이유(PC-neg2 전부):')
sp=re.compile('탄력성|구간|시비|이의|모호')
for run,i,r in R['PC-neg2']:
    if '㉳' in (r.get('defects') or []) or sp.search(r.get('reason','')): W(f"  - r{run}-{i} [{r['grade']}] 결함 {r.get('defects') or '없음'}: {r['reason']}")
W('\n## c. 평가 이유 전부 (평가자 8회)\n')
for k in KEYS:
    key=k['key']; W(f"### {k['folder']} {key} ({k['kind']}, hb10 {M[key]:.3f}, 정답 {k['answer']})")
    for run,i,r in R[key]: W(f"- r{run}-{i} [{r['grade']}] 답 {r['answer']} 결함 {r.get('defects') or '없음'}: {r['reason']}"+(f" / 그래프 평: {r['graphNote']}" if r.get('graphNote') else ''))
open(C+'aggregate-out.md','w',encoding='utf8').write('\n'.join(O)+'\n'); print('\n'.join(O))
