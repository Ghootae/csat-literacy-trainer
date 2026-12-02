# jt1 집계(측정만). 실행: ROUND=1|2 python3 aggregate.py → r1|r2/aggregate-out.md. 형식은 short1/aggregate.py 를 따름.
import json,re,collections,os
H=os.path.dirname(os.path.abspath(__file__))+'/'; R_=os.environ.get('ROUND','1'); C=H+'r'+R_+'/'
SC={'수능 같음':2,'중':1,'수능 아님':0}; mean=lambda x:sum(x)/len(x)
def blocks(t): return json.loads(re.findall(r'```json\s*(.*?)```',t,re.S)[-1])
KEYS=json.load(open(C+'KEY.json')); R={};MISS=[]
for k in KEYS:
    out=[]
    for run in (1,2):
        for i in range(1,5):
            try: b=blocks(open(f"{C}{k['folder']}/REPORT-eval-r{run}-{i}.md",encoding='utf8').read()); assert len(b)==1; out.append((run,i,b[0]))
            except Exception: MISS.append((k['folder'],run,i))
    R[k['key']]=out
O=[];W=O.append; W(f'# jt1 {R_}회차 집계 (자동 생성, 측정만)\n'); W(f'정상 회차 {sum(map(len,R.values()))}/{8*len(KEYS)}, 빈 회차 {MISS or "없음"}\n')
M={};OK={};NO={};D={}
W('## a. 문항별 (수능 같음 2 / 중 1 / 수능 아님 0)\n'); W('| 폴더 | 키 | 구분 | 정답 | 평균 | 같음/중/아님 | 정답 일치 | 결함 표시 |'); W('|---|---|---|---|---|---|---|---|')
for k in KEYS:
    key=k['key']; rs=R[key]
    if not rs: continue
    g=[r['grade'] for _,_,r in rs]; M[key]=mean([SC[x] for x in g]); OK[key]=sum(r['answer']==k['answer'] for _,_,r in rs); NO[key]=g.count('수능 아님'); D[key]=collections.Counter(x for _,_,r in rs for x in (r.get('defects') or []))
    W(f"| {k['folder']} | {key} | {k['kind']} | {k['answer']} | **{M[key]:.3f}** | {g.count('수능 같음')}/{g.count('중')}/{g.count('수능 아님')} | {OK[key]}/{len(rs)} | {dict(D[key]) or '없음'} |")
W('\n## b. 미리 정한 문항별 판정 (G = 같은 회차 원본)\n')
for k in KEYS:
    key=k['key']
    if key.startswith('K-top') or key not in M: continue
    G=M['K-top-gongsi12' if key[-1] in '12' else 'K-top-noja16']
    v='미달(바닥)' if (NO[key]>=4 or OK[key]<4) else ('원본 수준' if M[key]>=1.5 and G-M[key]<=0.4 else ('경계 위' if M[key]>1.25 else '기준 아래'))
    W(f"- {key}: 점수 {M[key]:.3f}, 수능 아님 {NO[key]}/8, 정답 일치 {OK[key]}/8, ㉳ {D[key].get('㉳',0)}/8 → **{v}** (G − 점수 = {G-M[key]:+.3f}, G = {G:.3f})")
W('\n## b2. 정답 아닌 답을 고른 회차\n'); bad=False
for k in KEYS:
    for run,i,r in R[k['key']]:
        if r['answer']!=k['answer']: bad=True; W(f"- {k['key']} r{run}-{i} 답 {r['answer']} [{r['grade']}]: {r['reason']}")
if not bad: W('- 없음')
W('\n## c. 평가 이유 전부\n')
for k in KEYS:
    key=k['key']; W(f"### {k['folder']} {key} ({k['kind']}, {M.get(key,0):.3f}, 정답 {k['answer']})")
    for run,i,r in R[key]: W(f"- r{run}-{i} [{r['grade']}] 답 {r['answer']} 결함 {r.get('defects') or '없음'}: {r['reason']}")
open(C+'aggregate-out.md','w',encoding='utf8').write('\n'.join(O)+'\n'); print('\n'.join(O[:30]))
