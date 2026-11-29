# hb2 집계 (측정만). hb1/aggregate.py 복사 후 앞 점수(o5c·hb1)·판정·㉲ 비교·"소거" 언급 수 수정. 실행: python3 aggregate.py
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
PREV={'TW-B-exp2':('o5c',SP+'o5c/'),'HB-trial':('hb1',SP+'hb1/'),'KT-약물':('hb1',SP+'hb1/'),'KX-연소':('hb1',SP+'hb1/')}
PK={}
for tag,base in (('o5c',SP+'o5c/'),('hb1',SP+'hb1/')): PK[tag]={k['key']:k['folder'] for k in json.load(open(base+'KEY.json'))}
R={};MISS=[];R0={};tag0={}
for k in KEYS:
    R[k['key']],m=load(C,k['folder']); MISS+=m
    if k['key'] in PREV: t,b=PREV[k['key']]; tag0[k['key']]=t; R0[k['key']],_=load(b,PK[t][k['key']])
O=[];W=O.append; W('# hb2 집계 (자동 생성, 측정만)\n'); W(f'정상 회차 {sum(map(len,R.values()))}/{8*len(KEYS)}, 빈 회차 {MISS or "없음"}\n')
M={};D={};OK={};NO={};D0={};M0={}
W('## a. 문항별 (수능 같음 2 / 중 1 / 수능 아님 0, 평가자 4명×2회차=8회)\n')
W('| 폴더 | 키 | 구분 | 정답 | hb2 평균 | 앞 점수(출처) | 차이 | 같음/중/아님 | 정답 일치 | 결함 표시(hb2) | 결함 표시(앞) |'); W('|---|---|---|---|---|---|---|---|---|---|---|')
for k in KEYS:
    key=k['key']; rs=[r for _,_,r in R[key]]; g=[r['grade'] for r in rs]; M[key]=mean([SC[x] for x in g])
    OK[key]=sum(r['answer']==k['answer'] for r in rs); NO[key]=g.count('수능 아님'); D[key]=collections.Counter(x for r in rs for x in (r.get('defects') or []))
    if key in R0: M0[key]=mean([SC[r['grade']] for _,_,r in R0[key]]); D0[key]=collections.Counter(x for _,_,r in R0[key] for x in (r.get('defects') or []))
    o=f'{M0[key]:.3f} ({tag0[key]})' if key in M0 else '(없음)'; df=f'{M[key]-M0[key]:+.3f}' if key in M0 else ''
    W(f"| {k['folder']} | {key} | {k['kind']} | {k['answer']} | **{M[key]:.3f}** | {o} | {df} | {g.count('수능 같음')}/{g.count('중')}/{g.count('수능 아님')} | {OK[key]}/8 | {dict(D[key]) or '없음'} | {dict(D0[key]) if key in D0 and D0[key] else ('없음' if key in D0 else '-')} |")
W('\n## b. 미리 정한 판정 (HB-water)\n')
t='HB-water'; s=M[t]; floor=NO[t]>=4 or OK[t]<4; disp=D[t].get('㉳',0)
v='미달(바닥)' if floor else ('재현됨(상위권 쪽)' if s>=1.5 else ('지금 문제보다 나음' if s>=1.25 else '재현 안 됨'))
W(f"- 점수 {s:.3f}, 수능 아님 {NO[t]}/8, 정답 일치 {OK[t]}/8, ㉳ {disp}/8{' ← 4/8 이상, 함께 표시' if disp>=4 else ''}\n- **판정: {v}**")
W(f"- ㉲ 표시 수: HB-water {D[t].get('㉲',0)}/8 vs TW-B-exp2(지금 문제) hb2 {D['TW-B-exp2'].get('㉲',0)}/8 (o5c 때 {D0['TW-B-exp2'].get('㉲',0)}/8)")
sh=[(k,round(M[k],3),round(M0[k],3)) for k in ('HB-trial','KT-약물','KX-연소') if abs(M[k]-M0[k])>0.5]
W(f"- 채점기 흔들림(HB-trial·약물·연소가 앞 점수와 0.5 넘게 다름): {sh or '없음'}")
pat=re.compile('소거|쉽게 지워|지워|배제'); strict=re.compile('소거|쉽게 지워')
W('- 평가 이유에 오답이 쉽게 지워진다는 말이 나온 회차 수 (넓은 기준 = 소거·쉽게 지워·지워·배제 중 하나, 좁은 기준 = 소거·쉽게 지워):')
for k in KEYS:
    n=[(run,i) for run,i,r in R[k['key']] if pat.search(r.get('reason',''))]
    n0=sum(1 for _,_,r in R0.get(k['key'],[]) if pat.search(r.get('reason','')))
    ns=sum(1 for _,_,r in R[k['key']] if strict.search(r.get('reason','')))
    W(f"  - {k['key']}: 넓은 {len(n)}/8" + (f" (앞 {n0}/8)" if k['key'] in R0 else '')+f", 좁은 {ns}/8")
W('\n## c. 평가 이유 전부 (평가자 8회)\n')
for k in KEYS:
    key=k['key']; W(f"### {k['folder']} {key} ({k['kind']}, hb2 {M[key]:.3f}, 정답 {k['answer']})")
    for run,i,r in R[key]: W(f"- r{run}-{i} [{r['grade']}] 답 {r['answer']} 결함 {r.get('defects') or '없음'}: {r['reason']}"+(f" / 그래프 평: {r['graphNote']}" if r.get('graphNote') else ''))
open(C+'aggregate-out.md','w',encoding='utf8').write('\n'.join(O)+'\n'); print('\n'.join(O[:32]))
