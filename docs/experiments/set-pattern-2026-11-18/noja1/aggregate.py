# noja1 집계 (측정만). short1/aggregate.py 를 노자용으로 일반화. 실행: ROUND=1|2 python3 aggregate.py → r1|r2/aggregate-out.md
import json,re,collections,os
H=os.path.dirname(os.path.abspath(__file__))+'/'; RND=os.environ.get('ROUND','1'); C=H+f'r{RND}/'
SC={'수능 같음':2,'중':1,'수능 아님':0}
def blocks(t): return json.loads(re.findall(r'```json\s*(.*?)```',t,re.S)[-1])
mean=lambda x:sum(x)/len(x)
KEYS=json.load(open(C+'KEY.json')); R={};MISS=[]
for k in KEYS:
    out=[]
    for run in (1,2):
        for i in range(1,5):
            try: b=blocks(open(f"{C}{k['folder']}/REPORT-eval-r{run}-{i}.md",encoding='utf8').read()); assert len(b)==1; out.append((run,i,b[0]))
            except Exception: MISS.append((k['folder'],run,i))
    R[k['key']]=out
sc=lambda rs:mean([SC[r['grade']] for _,_,r in rs]) if rs else float('nan')
O=[];W=O.append; W(f'# noja1 {RND}회차 집계 (자동 생성, 측정만)\n'); W(f'정상 회차 {sum(map(len,R.values()))}/{8*len(KEYS)}, 빈 회차 {MISS or "없음"}\n')
M={};D={};OK={};NO={}
W('## a. 문항별 (수능 같음 2 / 중 1 / 수능 아님 0)\n'); W('| 폴더 | 키 | 구분 | 정답 | 평균 | 같음/중/아님 | 정답 일치 | 결함 표시 |'); W('|---|---|---|---|---|---|---|---|')
for k in KEYS:
    key=k['key']; rs=R[key]; g=[r['grade'] for _,_,r in rs]; M[key]=sc(rs); OK[key]=sum(r['answer']==k['answer'] for _,_,r in rs); NO[key]=g.count('수능 아님'); D[key]=collections.Counter(x for _,_,r in rs for x in (r.get('defects') or []))
    W(f"| {k['folder']} | {key} | {k['kind']} | {k['answer']} | **{M[key]:.3f}** | {g.count('수능 같음')}/{g.count('중')}/{g.count('수능 아님')} | {OK[key]}/8 | {dict(D[key]) or '없음'} |")
G=M['K-top-noja16']; bottom=lambda t: NO[t]>=4 or OK[t]<4
W('\n## b. 바닥 여부 (수능 아님 4/8 이상 또는 정답 일치 4/8 미만)\n')
for k in KEYS:
    t=k['key']; W(f"- {t}: 점수 {M[t]:.3f}, 수능 아님 {NO[t]}/8, 정답 일치 {OK[t]}/8, ㉳ {D[t].get('㉳',0)}/8 → {'**미달(바닥)**' if bottom(t) else '바닥 아님'}")
if RND=='2':
    def verdict(t):
        if bottom(t): return '미달(바닥)'
        if M[t]>=1.5 and G-M[t]<=0.4: return '원본 수준'
        return '경계 위' if M[t]>1.25 else '기준 아래'
    W('\n## b1. 미리 정한 판정 (G = 2회차 원본)\n')
    for t in ('SHORT7','SHORT8','GEN7','GEN8'): W(f"- {t}: {M[t]:.3f} → **{verdict(t)}** (G − 점수 = {G-M[t]:+.3f})")
    v7,v8=verdict('SHORT7'),verdict('SHORT8'); n=(v7=='원본 수준')+(v8=='원본 수준')
    W(f"- 다른 기출로 옮겨짐: **{['안 통함','반쯤 통함','노자에도 통함'][n]}**")
    d=[M['SHORT7']-M['GEN7'],M['SHORT8']-M['GEN8']]; dm=mean(d)
    W(f"- 절차 효과: SHORT7−GEN7 {d[0]:+.3f}, SHORT8−GEN8 {d[1]:+.3f}, 평균 {dm:+.3f} → **{'고치기+줄이기 효과 있음' if dm>=0.25 else ('나빠짐' if dm<=-0.25 else '효과 없음')}**")
    W(f"- 원본 2회차 {G:.3f} (예전 2.00) → {'채점기 흔들림' if G<1.75 else '흔들림 없음'}")
W('\n## b2. 지적 계열 회차 수 (낱말 기준)\n'); 
PAT={'경쟁 선지 ④ 언급':'④','한 문장/단순 대입':'한 문장|단순|바로|쉽게|대입|드러나','〈보기〉 없이 판단(㉯)':'〈보기〉 없이|보기 없이'}
W('| 지적 | '+' | '.join(k['key'] for k in KEYS)+' |'); W('|---|'+'---|'*len(KEYS))
for name,pt in PAT.items():
    p=re.compile(pt); W(f'| {name} (`{pt}`) | '+' | '.join(f"{sum(1 for _,_,r in R[k['key']] if p.search(r.get('reason','')))}/8" for k in KEYS)+' |')
W('\n## b3. 정답 아닌 답을 고른 회차\n'); any_bad=False
for k in KEYS:
    for run,i,r in R[k['key']]:
        if r['answer']!=k['answer']: any_bad=True; W(f"- {k['key']} r{run}-{i} 답 {r['answer']} [{r['grade']}]: {r['reason']}")
if not any_bad: W('- 없음')
W('\n## c. 평가 이유 전부 (평가자 8회)\n')
for k in KEYS:
    key=k['key']; W(f"### {k['folder']} {key} ({k['kind']}, {M[key]:.3f}, 정답 {k['answer']})")
    for run,i,r in R[key]: W(f"- r{run}-{i} [{r['grade']}] 답 {r['answer']} 결함 {r.get('defects') or '없음'}: {r['reason']}")
open(C+'aggregate-out.md','w',encoding='utf8').write('\n'.join(O)+'\n'); print('\n'.join(O))
