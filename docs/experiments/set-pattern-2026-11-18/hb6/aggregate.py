# hb6 집계 (측정만). hb5/aggregate.py 의 읽기·점수 방식 복사, 기출 4문항 평균 G·㉯ 합·판정·문항별 짚힌 번호 집계로 수정. 실행: python3 aggregate.py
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
PK={t:{k['key']:k['folder'] for k in json.load(open(SP+t+'/KEY.json'))} for t in ('o5','hb1','hb4','hb5')}
PREV={'HB-blood-obs':['hb5'],'BL-B-exp':['o5','hb1','hb4','hb5']}
R={};MISS=[];R0={}
for k in KEYS:
    R[k['key']],m=load(C,k['folder']); MISS+=m
    for t in PREV.get(k['key'],[]): R0[(k['key'],t)],_=load(SP+t+'/',PK[t][k['key']])
sc=lambda rs:mean([SC[r['grade']] for _,_,r in rs])
dc=lambda rs:collections.Counter(x for _,_,r in rs for x in (r.get('defects') or []))
O=[];W=O.append; W('# hb6 집계 (자동 생성, 측정만)\n'); W(f'정상 회차 {sum(map(len,R.values()))}/{8*len(KEYS)}, 빈 회차 {MISS or "없음"}\n')
M={};D={};OK={};NO={}
W('## a. 문항별 (수능 같음 2 / 중 1 / 수능 아님 0, 평가자 4명×2회차=8회)\n')
W('| 폴더 | 키 | 구분 | 정답 | hb6 평균 | 앞 점수 | 같음/중/아님 | 정답 일치 | 결함 표시(hb6) |'); W('|---|---|---|---|---|---|---|---|---|')
GK=['G-플라스틱','G-블록체인','G-압전','G-과두제']
for k in sorted(KEYS,key=lambda k:(not k['key'].startswith('G-'),k['key'])):
    key=k['key']; rs=R[key]; g=[r['grade'] for _,_,r in rs]; M[key]=sc(rs)
    OK[key]=sum(r['answer']==k['answer'] for _,_,r in rs); NO[key]=g.count('수능 아님'); D[key]=dc(rs)
    prev=', '.join(f"{sc(R0[(key,t)]):.3f}({t})" for t in PREV.get(key,[])) or '(없음)'
    W(f"| {k['folder']} | {key} | {k['kind']} | {k['answer']} | **{M[key]:.3f}** | {prev} | {g.count('수능 같음')}/{g.count('중')}/{g.count('수능 아님')} | {OK[key]}/8 | {dict(D[key]) or '없음'} |")
W('\n## b. 미리 정한 판정\n')
Gm=mean([M[x] for x in GK]); Gy=sum(D[x].get('㉯',0) for x in GK)
if Gm>=1.5 and Gy<=8: v='기출 긍정은 높게 받음: 우리 오답 설계에 남은 차이가 있음'
elif Gm<1.3: v='이 채점기에서는 기출 긍정 발문도 낮음: 긍정 발문 점수로는 더 가를 수 없음'
else: v='경계'
W(f"- G 평균(기출 넷) = **{Gm:.3f}** ("+', '.join(f'{x[2:]} {M[x]:.3f}' for x in GK)+f"), 기출 ㉯ 표시 합 = **{Gy}/32**\n- **판정: {v}**")
W('- 기출별 점수와 ㉯ 수: '+'; '.join(f"{x[2:]} {M[x]:.3f}·㉯ {D[x].get('㉯',0)}/8" for x in GK))
W(f"- G-압전(웹 분석상 오답 4개가 지문만으로 지워짐): 점수 {M['G-압전']:.3f}, ㉯ {D['G-압전'].get('㉯',0)}/8")
bb=M['BL-B-exp']
W(f"- HB-blood-obs − G 평균 = {M['HB-blood-obs']:.3f} − {Gm:.3f} = **{M['HB-blood-obs']-Gm:+.3f}**; BL-B-exp − G 평균 = {bb:.3f} − {Gm:.3f} = **{bb-Gm:+.3f}** (BL-B-exp 앞 점수: "+', '.join(f"{t} {sc(R0[('BL-B-exp',t)]):.3f}" for t in PREV['BL-B-exp'])+')')
pat=re.compile('〈보기〉 없이|보기 없이|지문만으로|배제|지문의 명시적 사실만으로|지문 사실만으로|〈보기〉의 조건 비교 없이|관찰 결과 없이')
W('- 평가 이유에서 "〈보기〉 없이"·"지문만으로"·"배제" 계열 회차 수와 짚힌 번호:')
for k in KEYS:
    hits=[(run,i,r) for run,i,r in R[k['key']] if pat.search(r.get('reason',''))]
    nums=collections.Counter()
    for run,i,r in hits:
        for n in set(re.findall('[①-⑤]',r['reason'])): nums[n]+=1
    W(f"  - {k['key']}: {len(hits)}/8, 짚힌 번호 {dict(sorted(nums.items())) or '없음(번호 없이 서술)'}")
W('- 참고: 채점자는 기출 지문을 기억할 수 있다(11-27 확인). 기출 점수가 높게 나오면 이 점을 함께 본다. 평가 이유에 기출·출처를 알아본 표현: '+', '.join(f"{k['key']} {sum(1 for _,_,r in R[k['key']] for t in [r.get('reason','')] if re.search('기출|평가원|모의평가|실제 수능|출제',t))}건" for k in KEYS))
W('\n## c. 평가 이유 전부 (평가자 8회)\n')
for k in sorted(KEYS,key=lambda k:(not k['key'].startswith('G-'),k['key'])):
    key=k['key']; W(f"### {k['folder']} {key} ({k['kind']}, hb6 {M[key]:.3f}, 정답 {k['answer']})")
    for run,i,r in R[key]: W(f"- r{run}-{i} [{r['grade']}] 답 {r['answer']} 결함 {r.get('defects') or '없음'}: {r['reason']}"+(f" / 그래프 평: {r['graphNote']}" if r.get('graphNote') else ''))
open(C+'aggregate-out.md','w',encoding='utf8').write('\n'.join(O)+'\n'); print('\n'.join(O[:28]))
