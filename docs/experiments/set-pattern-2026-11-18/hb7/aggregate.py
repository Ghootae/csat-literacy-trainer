# hb7 집계 (측정만). hb6/aggregate.py 의 읽기·점수 방식 복사, 판정(HB-blood-cmp)·㉯ 비교·HB-trial 여섯 번 평균·채점기 흔들림 수정. 실행: python3 aggregate.py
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
PK={t:{k['key']:k['folder'] for k in json.load(open(SP+t+'/KEY.json'))} for t in ('hb1','hb2','hb3','hb4','hb5','hb6')}
PREV={'G-플라스틱':['hb6'],'G-블록체인':['hb6'],'HB-blood-obs':['hb5','hb6'],'HB-trial':['hb1','hb2','hb3','hb4','hb5']}
R={};MISS=[];R0={}
for k in KEYS:
    R[k['key']],m=load(C,k['folder']); MISS+=m
    for t in PREV.get(k['key'],[]): R0[(k['key'],t)],_=load(SP+t+'/',PK[t][k['key']])
sc=lambda rs:mean([SC[r['grade']] for _,_,r in rs])
dc=lambda rs:collections.Counter(x for _,_,r in rs for x in (r.get('defects') or []))
O=[];W=O.append; W('# hb7 집계 (자동 생성, 측정만)\n'); W(f'정상 회차 {sum(map(len,R.values()))}/{8*len(KEYS)}, 빈 회차 {MISS or "없음"}\n')
M={};D={};OK={};NO={}
W('## a. 문항별 (수능 같음 2 / 중 1 / 수능 아님 0, 평가자 4명×2회차=8회)\n')
W('| 폴더 | 키 | 구분 | 정답 | hb7 평균 | 앞 점수 | 같음/중/아님 | 정답 일치 | 결함 표시(hb7) |'); W('|---|---|---|---|---|---|---|---|---|')
for k in KEYS:
    key=k['key']; rs=R[key]; g=[r['grade'] for _,_,r in rs]; M[key]=sc(rs)
    OK[key]=sum(r['answer']==k['answer'] for _,_,r in rs); NO[key]=g.count('수능 아님'); D[key]=dc(rs)
    prev=', '.join(f"{sc(R0[(key,t)]):.3f}({t})" for t in PREV.get(key,[])) or '(없음)'
    W(f"| {k['folder']} | {key} | {k['kind']} | {k['answer']} | **{M[key]:.3f}** | {prev} | {g.count('수능 같음')}/{g.count('중')}/{g.count('수능 아님')} | {OK[key]}/8 | {dict(D[key]) or '없음'} |")
W('\n## b. 미리 정한 판정 (HB-blood-cmp)\n')
t='HB-blood-cmp'; s_=M[t]; y=D[t].get('㉯',0); floor=NO[t]>=4 or OK[t]<4; disp=D[t].get('㉳',0)
if floor: v='미달(바닥)'
elif s_>=1.5 and y<=2: v='기출 상위 구조 재현됨'
elif s_>=1.5: v='점수는 됨, ㉯ 남음'
elif s_>1.25: v='앞 판보다 나음'
else: v='효과 없음'
W(f"- 점수 {s_:.3f}, 수능 아님 {NO[t]}/8, 정답 일치 {OK[t]}/8, ㉳ {disp}/8, ㉯ {y}/8{' ← ㉳ 4/8 이상, 함께 표시' if disp>=4 else ''}\n- **판정: {v}**")
W(f"- ㉯ 수: HB-blood-cmp {y}/8 vs HB-blood-obs {D['HB-blood-obs'].get('㉯',0)}/8 (hb5 때 {dc(R0[('HB-blood-obs','hb5')]).get('㉯',0)}, hb6 때 {dc(R0[('HB-blood-obs','hb6')]).get('㉯',0)}) vs G-플라스틱 {D['G-플라스틱'].get('㉯',0)}/8 (hb6 때 {dc(R0[('G-플라스틱','hb6')]).get('㉯',0)}) · G-블록체인 {D['G-블록체인'].get('㉯',0)}/8 (hb6 때 {dc(R0[('G-블록체인','hb6')]).get('㉯',0)})")
sh=[(k,round(M[k],3),round(sc(R0[(k,'hb6' if k!='HB-trial' else 'hb5')]),3)) for k in ('G-플라스틱','G-블록체인','HB-trial') if abs(M[k]-sc(R0[(k,'hb6' if k!='HB-trial' else 'hb5')]))>0.5]
W(f"- 채점기 흔들림(G-플라스틱·G-블록체인·HB-trial 이 앞 점수와 0.5 넘게 다름): {sh or '없음'}")
h=[sc(R0[('HB-trial',x)]) for x in ('hb1','hb2','hb3','hb4','hb5')]+[M['HB-trial']]
W('- HB-trial 여섯 번: '+', '.join(f'{n} {x:.3f}' for n,x in zip(('hb1','hb2','hb3','hb4','hb5','hb7'),h))+f' → 평균 **{mean(h):.3f}**')
pat=re.compile('〈보기〉 없이|보기 없이|지문만으로|배제|지문의 명시적 사실만으로|지문 사실만으로|〈보기〉의 조건 비교 없이|관찰 결과 없이')
W('- 평가 이유에서 "〈보기〉 없이"·"지문만으로"·"배제" 계열 회차 수와 짚힌 번호:')
for k in KEYS:
    hits=[(run,i,r) for run,i,r in R[k['key']] if pat.search(r.get('reason',''))]
    nums=collections.Counter()
    for run,i,r in hits:
        for n in set(re.findall('[①-⑤]',r['reason'])): nums[n]+=1
    W(f"  - {k['key']}: {len(hits)}/8, 짚힌 번호 {dict(sorted(nums.items())) or '없음(번호 없이 서술)'}")
W('\n## c. 평가 이유 전부 (평가자 8회)\n')
for k in KEYS:
    key=k['key']; W(f"### {k['folder']} {key} ({k['kind']}, hb7 {M[key]:.3f}, 정답 {k['answer']})")
    for run,i,r in R[key]: W(f"- r{run}-{i} [{r['grade']}] 답 {r['answer']} 결함 {r.get('defects') or '없음'}: {r['reason']}"+(f" / 그래프 평: {r['graphNote']}" if r.get('graphNote') else ''))
open(C+'aggregate-out.md','w',encoding='utf8').write('\n'.join(O)+'\n'); print('\n'.join(O[:26]))
