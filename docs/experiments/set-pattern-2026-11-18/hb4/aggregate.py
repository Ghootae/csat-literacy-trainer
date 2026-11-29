# hb4 집계 (측정만). hb3/aggregate.py 복사 후 앞 점수(o5·hb1·hb2·hb3)·판정·HB-trial 네 번 평균·BL-B-exp 대비 차 수정. 실행: python3 aggregate.py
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
PK={t:{k['key']:k['folder'] for k in json.load(open(SP+t+'/KEY.json'))} for t in ('o5','hb1','hb2','hb3')}
PREV={'HB-trial':['hb1','hb2','hb3'],'BL-B-exp':['o5','hb1'],'HB-water2':['hb3'],'KT-약물':['hb1','hb2','hb3']}
R={};MISS=[];R0={}
for k in KEYS:
    R[k['key']],m=load(C,k['folder']); MISS+=m
    for t in PREV.get(k['key'],[]): R0[(k['key'],t)],_=load(SP+t+'/',PK[t][k['key']])
sc=lambda rs:mean([SC[r['grade']] for _,_,r in rs])
dc=lambda rs:collections.Counter(x for _,_,r in rs for x in (r.get('defects') or []))
O=[];W=O.append; W('# hb4 집계 (자동 생성, 측정만)\n'); W(f'정상 회차 {sum(map(len,R.values()))}/{8*len(KEYS)}, 빈 회차 {MISS or "없음"}\n')
M={};D={};OK={};NO={}
W('## a. 문항별 (수능 같음 2 / 중 1 / 수능 아님 0, 평가자 4명×2회차=8회)\n')
W('| 폴더 | 키 | 구분 | 정답 | hb4 평균 | 앞 점수 | 같음/중/아님 | 정답 일치 | 결함 표시(hb4) | 결함 표시(앞) |'); W('|---|---|---|---|---|---|---|---|---|---|')
for k in KEYS:
    key=k['key']; rs=R[key]; g=[r['grade'] for _,_,r in rs]; M[key]=sc(rs)
    OK[key]=sum(r['answer']==k['answer'] for _,_,r in rs); NO[key]=g.count('수능 아님'); D[key]=dc(rs)
    prev=', '.join(f"{sc(R0[(key,t)]):.3f}({t})" for t in PREV.get(key,[])) or '(없음)'
    pd=' / '.join(f"{t}:{dict(dc(R0[(key,t)])) or '없음'}" for t in PREV.get(key,[])) or '-'
    W(f"| {k['folder']} | {key} | {k['kind']} | {k['answer']} | **{M[key]:.3f}** | {prev} | {g.count('수능 같음')}/{g.count('중')}/{g.count('수능 아님')} | {OK[key]}/8 | {dict(D[key]) or '없음'} | {pd} |")
W('\n## b. 미리 정한 판정 (HB-blood-pos)\n')
t='HB-blood-pos'; s=M[t]; floor=NO[t]>=4 or OK[t]<4; disp=D[t].get('㉳',0)
if floor: v='미달(바닥)'
elif s>=1.5: v='긍정 발문에서도 됨(실패 원인은 지문 쪽)'
elif s>=1.25: v='경계'
else: v='긍정 발문에서 약함(발문 쪽 원인 의심)'
W(f"- 점수 {s:.3f}, 수능 아님 {NO[t]}/8, 정답 일치 {OK[t]}/8, ㉳ {disp}/8{' ← 4/8 이상, 함께 표시' if disp>=4 else ''}\n- **판정: {v}**")
bb=M['BL-B-exp']; bb0=sc(R0[('BL-B-exp','o5')]); bb1=sc(R0[('BL-B-exp','hb1')])
W(f"- HB-blood-pos − BL-B-exp(같은 지문·같은 발문의 지금 문제): {s:.3f} − {bb:.3f} = **{s-bb:+.3f}** (BL-B-exp 앞 점수 o5 {bb0:.3f}, hb1 {bb1:.3f}; 세 번 평균 {mean([bb,bb0,bb1]):.3f})")
h=[sc(R0[('HB-trial',x)]) for x in ('hb1','hb2','hb3')]+[M['HB-trial']]
W(f"- HB-trial 네 번: hb1 {h[0]:.3f}, hb2 {h[1]:.3f}, hb3 {h[2]:.3f}, hb4 {h[3]:.3f} → 평균 **{mean(h):.3f}**")
W(f"- 채점기 흔들림(약물이 2.000 에서 0.5 넘게 다름): {'있음' if abs(M['KT-약물']-2.0)>0.5 else '없음'} (이번 {M['KT-약물']:.3f})")
pat=re.compile('〈보기〉 없이|보기 없이|지문만으로|배제|지문의 명시적 사실만으로|지문 사실만으로|〈보기〉의 조건 비교 없이')
W('- 평가 이유에서 "〈보기〉 없이"·"지문만으로"·"배제" 계열이 나온 회차 수와 짚힌 선지 번호:')
for k in KEYS:
    hits=[(run,i,r) for run,i,r in R[k['key']] if pat.search(r.get('reason',''))]
    nums=collections.Counter()
    for run,i,r in hits:
        for n in set(re.findall('[①-⑤]',r['reason'])): nums[n]+=1
    W(f"  - {k['key']}: {len(hits)}/8, 짚힌 번호 {dict(sorted(nums.items())) or '없음(번호 없이 서술)'}")
W('\n## c. 평가 이유 전부 (평가자 8회)\n')
for k in KEYS:
    key=k['key']; W(f"### {k['folder']} {key} ({k['kind']}, hb4 {M[key]:.3f}, 정답 {k['answer']})")
    for run,i,r in R[key]: W(f"- r{run}-{i} [{r['grade']}] 답 {r['answer']} 결함 {r.get('defects') or '없음'}: {r['reason']}"+(f" / 그래프 평: {r['graphNote']}" if r.get('graphNote') else ''))
open(C+'aggregate-out.md','w',encoding='utf8').write('\n'.join(O)+'\n'); print('\n'.join(O[:32]))
