# fix1 집계: hb12/aggregate.py 복사, 앞 점수 위치·판정 줄을 hb13 용으로 바꿈.
# fix1 집계 (hb10/aggregate.py 복사, 앞 점수 위치·판정 줄을 hb13 용으로 바꿈). 아래는 hb10 원문 주석: hb10 집계 (측정만). hb8/aggregate.py 복사 후 새 문항 둘 각각 판정·차이·"반복" 지적 수 수정. 실행: python3 aggregate.py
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
PREVDIR={'K-top-gongsi12':'gen2/S01','GEN3':'gen2/S05','GEN4':'gen2/S02'}
R={};MISS=[];R0={}
for k in KEYS:
    R[k['key']],m=load(C,k['folder']); MISS+=m
    if k['key'] in PREVDIR: pp=PREVDIR[k['key']]; R0[k['key']],_=load(SP+pp.rsplit('/',1)[0]+'/',pp.rsplit('/',1)[1])
sc=lambda rs:mean([SC[r['grade']] for _,_,r in rs])
dc=lambda rs:collections.Counter(x for _,_,r in rs for x in (r.get('defects') or []))
O=[];W=O.append; W('# fix1 집계 (자동 생성, 측정만)\n'); W(f'정상 회차 {sum(map(len,R.values()))}/{8*len(KEYS)}, 빈 회차 {MISS or "없음"}\n')
M={};D={};OK={};NO={}
W('## a. 문항별 (수능 같음 2 / 중 1 / 수능 아님 0, 평가자 4명×2회차=8회)\n')
W('| 폴더 | 키 | 구분 | 정답 | fix1 평균 | 앞 점수 | 같음/중/아님 | 정답 일치 | 결함 표시(fix1) |'); W('|---|---|---|---|---|---|---|---|---|')
for k in KEYS:
    key=k['key']; rs=R[key]; g=[r['grade'] for _,_,r in rs]; M[key]=sc(rs)
    OK[key]=sum(r['answer']==k['answer'] for _,_,r in rs); NO[key]=g.count('수능 아님'); D[key]=dc(rs)
    prev=f"{sc(R0[key]):.3f}(앞 실행)" if key in R0 else '(없음)'
    W(f"| {k['folder']} | {key} | {k['kind']} | {k['answer']} | **{M[key]:.3f}** | {prev} | {g.count('수능 같음')}/{g.count('중')}/{g.count('수능 아님')} | {OK[key]}/8 | {dict(D[key]) or '없음'} |")
G=M['K-top-gongsi12']
def verdict(t):
    s_=M[t]
    if NO[t]>=4 or OK[t]<4: return '미달(바닥)'
    if s_>=1.5 and G-s_<=0.4: return '원본 수준'
    if s_>1.25: return '경계 위'
    return '기준 아래'
W('\n## b. 미리 정한 판정\n')
for t in ('FIX3','FIX4','GEN3','GEN4'):
    W(f"- {t}: 점수 {M[t]:.3f}, 수능 아님 {NO[t]}/8, 정답 일치 {OK[t]}/8, ㉳ {D[t].get('㉳',0)}/8{' (4/8 이상, 함께 표시)' if D[t].get('㉳',0)>=4 else ''} → **{verdict(t)}** (G − 점수 = {G-M[t]:+.3f}" + (f", gen2 때 {sc(R0[t]):.3f}" if t in R0 else '') + ')')
d3=M['FIX3']-M['GEN3']; d4=M['FIX4']-M['GEN4']; av=(d3+d4)/2
W(f"- 같은 회차 FIX3 − GEN3 = {d3:+.3f}, FIX4 − GEN4 = {d4:+.3f}, 평균 **{av:+.3f}** → **{'고치기 효과 있음' if av>=.25 else ('나빠짐' if av<=-.25 else '효과 없음')}** (G = 이번 회차 원본 {G:.3f})")
k=sc(R0['K-top-gongsi12']); W(f"- 채점기 흔들림(원본, 앞 점수와 0.5 넘게 다름): 이번 {M['K-top-gongsi12']:.3f} vs 앞 {k:.3f} → {'있음' if abs(M['K-top-gongsi12']-k)>0.5 else '없음'}")
for t in ('GEN3','GEN4'): W(f"  - 참고 {t}: 이번 {M[t]:.3f} vs gen2 때 {sc(R0[t]):.3f} (차이 {M[t]-sc(R0[t]):+.3f})")
W('\n## b2. gen2 때 지적이 FIX 평가 이유에서 다시 나온 회차 수 (낱말 기준, 정규식은 아래 적음)\n')
PAT={'다리 문장(지문 말미·한 문장에 묶음·확정 문장)':'말미|마지막 문장|한 문장에 묶|한 문장으로|다리','같은 쟁점(경쟁 선지가 정답 쟁점 반복·먼저 드러냄)':'②|반복|먼저 드러|핵심 오|같은 쟁점|같은 실적','정답 쉬움(단순·바로·쉽게 드러남)':'단순|바로|쉽게|드러나|한 문장|명확|부담이 낮|부담이 약|얕','〈보기〉 없이 판단':'〈보기〉 없이|보기 없이'}
W('| 지적 | FIX3 | GEN3 | FIX4 | GEN4 |'); W('|---|---|---|---|---|')
for name,pt in PAT.items():
    p=re.compile(pt); W(f"| {name} (`{pt}`) | "+' | '.join(f"{sum(1 for _,_,r in R[t] if p.search(r.get('reason','')))}/8" for t in ('FIX3','GEN3','FIX4','GEN4'))+' |')
W('\n## b3. 문항별 상세\n')
for t in ('FIX3','FIX4'):
    kk=[x for x in KEYS if x['key']==t][0]
    maj=collections.Counter(r['answer'] for _,_,r in R[t]).most_common(1)[0][0]
    W(f"- {t}: 정답 {kk['answer']}, 채점기 다수 답 {maj} → {'같음' if maj==kk['answer'] else '다름'}; 같음/중/아님 {[r['grade'] for _,_,r in R[t]].count('수능 같음')}/{[r['grade'] for _,_,r in R[t]].count('중')}/{NO[t]}; 결함 {dict(D[t]) or '없음'}")
    bad=[(run,i,r) for run,i,r in R[t] if r['answer']!=kk['answer']]
    W('  - 고른 답이 정답 아닌 회차: '+('없음' if not bad else ''))
    for run,i,r in bad: W(f"    - r{run}-{i} 답 {r['answer']} [{r['grade']}]: {r['reason']}")
    W('  - 평가 이유 전부:')
    for run,i,r in R[t]: W(f"    - r{run}-{i} [{r['grade']}] 결함 {r.get('defects') or '없음'}: {r['reason']}")
W('\n## c. 평가 이유 전부 (평가자 8회)\n')
for k in KEYS:
    key=k['key']; W(f"### {k['folder']} {key} ({k['kind']}, fix1 {M[key]:.3f}, 정답 {k['answer']})")
    for run,i,r in R[key]: W(f"- r{run}-{i} [{r['grade']}] 답 {r['answer']} 결함 {r.get('defects') or '없음'}: {r['reason']}")
open(C+'aggregate-out.md','w',encoding='utf8').write('\n'.join(O)+'\n'); print('\n'.join(O))
