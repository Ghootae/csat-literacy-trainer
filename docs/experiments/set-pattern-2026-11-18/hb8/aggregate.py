# hb8 집계 (측정만). hb7/aggregate.py 복사 후 두 새 문항 각각 판정·차이·"반복" 지적 수 수정. 실행: python3 aggregate.py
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
PK={t:{k['key']:k['folder'] for k in json.load(open(SP+t+'/KEY.json'))} for t in ('o5c','hb2','hb3','hb6','hb7')}
PREV={'HB-blood-cmp':['hb7'],'TW-B-exp2':['o5c','hb2','hb3'],'G-플라스틱':['hb6','hb7']}
R={};MISS=[];R0={}
for k in KEYS:
    R[k['key']],m=load(C,k['folder']); MISS+=m
    for t in PREV.get(k['key'],[]): R0[(k['key'],t)],_=load(SP+t+'/',PK[t][k['key']])
sc=lambda rs:mean([SC[r['grade']] for _,_,r in rs])
dc=lambda rs:collections.Counter(x for _,_,r in rs for x in (r.get('defects') or []))
O=[];W=O.append; W('# hb8 집계 (자동 생성, 측정만)\n'); W(f'정상 회차 {sum(map(len,R.values()))}/{8*len(KEYS)}, 빈 회차 {MISS or "없음"}\n')
M={};D={};OK={};NO={}
W('## a. 문항별 (수능 같음 2 / 중 1 / 수능 아님 0, 평가자 4명×2회차=8회)\n')
W('| 폴더 | 키 | 구분 | 정답 | hb8 평균 | 앞 점수 | 같음/중/아님 | 정답 일치 | 결함 표시(hb8) |'); W('|---|---|---|---|---|---|---|---|---|')
for k in KEYS:
    key=k['key']; rs=R[key]; g=[r['grade'] for _,_,r in rs]; M[key]=sc(rs)
    OK[key]=sum(r['answer']==k['answer'] for _,_,r in rs); NO[key]=g.count('수능 아님'); D[key]=dc(rs)
    prev=', '.join(f"{sc(R0[(key,t)]):.3f}({t})" for t in PREV.get(key,[])) or '(없음)'
    W(f"| {k['folder']} | {key} | {k['kind']} | {k['answer']} | **{M[key]:.3f}** | {prev} | {g.count('수능 같음')}/{g.count('중')}/{g.count('수능 아님')} | {OK[key]}/8 | {dict(D[key]) or '없음'} |")
def verdict(t):
    s_=M[t]; y=D[t].get('㉯',0)
    if NO[t]>=4 or OK[t]<4: v='미달(바닥)'
    elif s_>=1.5 and y<=2: v='재현됨'
    elif s_>=1.5: v='점수는 됨, ㉯ 남음'
    elif s_>1.25: v='경계'
    else: v='안 됨'
    return v,f"점수 {s_:.3f}, 수능 아님 {NO[t]}/8, 정답 일치 {OK[t]}/8, ㉳ {D[t].get('㉳',0)}/8{' (4/8 이상, 함께 표시)' if D[t].get('㉳',0)>=4 else ''}, ㉯ {y}/8"
W('\n## b. 미리 정한 판정\n')
for t in ('HB-blood-cmp2','HB-water-cmp'):
    v,d=verdict(t); W(f"- {t}: {d} → **{v}**")
tw=M['TW-B-exp2']; twp=[sc(R0[('TW-B-exp2',x)]) for x in ('o5c','hb2','hb3')]
W(f"- HB-water-cmp − TW-B-exp2 = {M['HB-water-cmp']:.3f} − {tw:.3f} = **{M['HB-water-cmp']-tw:+.3f}** (TW-B-exp2 앞 점수 o5c {twp[0]:.3f}, hb2 {twp[1]:.3f}, hb3 {twp[2]:.3f})")
W(f"- HB-blood-cmp2 − HB-blood-cmp(이번 재채점) = {M['HB-blood-cmp2']:.3f} − {M['HB-blood-cmp']:.3f} = **{M['HB-blood-cmp2']-M['HB-blood-cmp']:+.3f}** (HB-blood-cmp hb7 때 {sc(R0[('HB-blood-cmp','hb7')]):.3f}; 두 번 평균 {mean([M['HB-blood-cmp'],sc(R0[('HB-blood-cmp','hb7')])]):.3f})")
rep=re.compile('반복|같은 [^,.]{0,20}(?:를|을) 묻|폭이 좁|중복|겹')
W('- 평가 이유에 "반복"·"같은 ~를 묻"·"폭이 좁"(·중복·겹) 계열이 나온 회차 수:')
for k in KEYS:
    n=sum(1 for _,_,r in R[k['key']] if rep.search(r.get('reason','')))
    W(f"  - {k['key']}: {n}/8")
pat=re.compile('〈보기〉 없이|보기 없이|지문만으로|배제|지문의 명시적 사실만으로|지문 사실만으로|〈보기〉의 조건 비교 없이|관찰 결과 없이')
W('- "〈보기〉 없이"·"지문만으로"·"배제" 계열 회차 수와 짚힌 번호:')
for k in KEYS:
    hits=[(run,i,r) for run,i,r in R[k['key']] if pat.search(r.get('reason',''))]
    nums=collections.Counter()
    for run,i,r in hits:
        for n in set(re.findall('[①-⑤]',r['reason'])): nums[n]+=1
    W(f"  - {k['key']}: {len(hits)}/8, 짚힌 번호 {dict(sorted(nums.items())) or '없음(번호 없이 서술)'}")
g=M['G-플라스틱']; W(f"- 채점기 흔들림(G-플라스틱이 2.000 에서 0.5 넘게 다름): {'있음' if abs(g-2.0)>0.5 else '없음'} (이번 {g:.3f})")
W('\n## c. 평가 이유 전부 (평가자 8회)\n')
for k in KEYS:
    key=k['key']; W(f"### {k['folder']} {key} ({k['kind']}, hb8 {M[key]:.3f}, 정답 {k['answer']})")
    for run,i,r in R[key]: W(f"- r{run}-{i} [{r['grade']}] 답 {r['answer']} 결함 {r.get('defects') or '없음'}: {r['reason']}"+(f" / 그래프 평: {r['graphNote']}" if r.get('graphNote') else ''))
open(C+'aggregate-out.md','w',encoding='utf8').write('\n'.join(O)+'\n'); print('\n'.join(O[:36]))
