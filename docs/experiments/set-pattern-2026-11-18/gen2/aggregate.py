# gen2 집계: hb12/aggregate.py 복사, 앞 점수 위치·판정 줄을 hb13 용으로 바꿈.
# gen2 집계 (hb10/aggregate.py 복사, 앞 점수 위치·판정 줄을 hb13 용으로 바꿈). 아래는 hb10 원문 주석: hb10 집계 (측정만). hb8/aggregate.py 복사 후 새 문항 둘 각각 판정·차이·"반복" 지적 수 수정. 실행: python3 aggregate.py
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
PREVDIR={'K-top-gongsi12':'gen1/U03','GEN1':'gen1/U02','GEN2':'gen1/U01'}
R={};MISS=[];R0={}
for k in KEYS:
    R[k['key']],m=load(C,k['folder']); MISS+=m
    if k['key'] in PREVDIR: pp=PREVDIR[k['key']]; R0[k['key']],_=load(SP+pp.rsplit('/',1)[0]+'/',pp.rsplit('/',1)[1])
sc=lambda rs:mean([SC[r['grade']] for _,_,r in rs])
dc=lambda rs:collections.Counter(x for _,_,r in rs for x in (r.get('defects') or []))
O=[];W=O.append; W('# gen2 집계 (자동 생성, 측정만)\n'); W(f'정상 회차 {sum(map(len,R.values()))}/{8*len(KEYS)}, 빈 회차 {MISS or "없음"}\n')
M={};D={};OK={};NO={}
W('## a. 문항별 (수능 같음 2 / 중 1 / 수능 아님 0, 평가자 4명×2회차=8회)\n')
W('| 폴더 | 키 | 구분 | 정답 | gen2 평균 | 앞 점수 | 같음/중/아님 | 정답 일치 | 결함 표시(gen2) |'); W('|---|---|---|---|---|---|---|---|---|')
for k in KEYS:
    key=k['key']; rs=R[key]; g=[r['grade'] for _,_,r in rs]; M[key]=sc(rs)
    OK[key]=sum(r['answer']==k['answer'] for _,_,r in rs); NO[key]=g.count('수능 아님'); D[key]=dc(rs)
    prev=f"{sc(R0[key]):.3f}(앞 실행)" if key in R0 else '(없음)'
    W(f"| {k['folder']} | {key} | {k['kind']} | {k['answer']} | **{M[key]:.3f}** | {prev} | {g.count('수능 같음')}/{g.count('중')}/{g.count('수능 아님')} | {OK[key]}/8 | {dict(D[key]) or '없음'} |")
G=M['K-top-gongsi12']
COMP={'GEN1':'②','GEN2':'②','K-top-gongsi12':'②','GEN3':None,'GEN4':None}
for g in ('GEN3','GEN4'):
    q=open(C+'G'+g[-1]+'/call2-response.md',encoding='utf8').read(); COMP[g]=re.search(r'## 경쟁 선지\s*\n+\s*([①②③④⑤])',q).group(1)
def verdict(t):
    s_=M[t]
    if NO[t]>=4 or OK[t]<4: return '미달(바닥)'
    if s_>=1.5 and G-s_<=0.4: return '원본 수준'
    if s_>1.25: return '경계 위'
    return '기준 아래'
W('\n## b. 미리 정한 판정\n')
for t in ('GEN3','GEN4','GEN1','GEN2'):
    W(f"- {t}: 점수 {M[t]:.3f}, 수능 아님 {NO[t]}/8, 정답 일치 {OK[t]}/8, ㉳ {D[t].get('㉳',0)}/8{' (4/8 이상, 함께 표시)' if D[t].get('㉳',0)>=4 else ''} → **{verdict(t)}** (G − 점수 = {G-M[t]:+.3f})")
OLD=(M['GEN1']+M['GEN2'])/2; NEW=(M['GEN3']+M['GEN4'])/2; d=NEW-OLD
W(f"- OLD(GEN1·GEN2 평균) {OLD:.3f}, NEW(GEN3·GEN4 평균) {NEW:.3f}, NEW − OLD = **{d:+.3f}** → **{'규칙 8 효과 있음' if d>=.25 else ('나빠짐' if d<=-.25 else '효과 없음')}** (G = 이번 회차 원본 {G:.3f})")
k=sc(R0['K-top-gongsi12']); W(f"- 채점기 흔들림(원본, 앞 점수와 0.5 넘게 다름): 이번 {M['K-top-gongsi12']:.3f} vs 앞 {k:.3f} → {'있음' if abs(M['K-top-gongsi12']-k)>0.5 else '없음'}")
for t in ('GEN1','GEN2'): W(f"  - 참고 {t}: 이번 {M[t]:.3f} vs gen1 때 {sc(R0[t]):.3f} (차이 {M[t]-sc(R0[t]):+.3f})")
W('\n## b2. 구조 확인: 정답이 아닌 경쟁 선지 번호를 평가 이유에서 짚은 회차 수\n')
W('| 문항 | 경쟁 선지 번호(생성기 / 웹 판독) | 짚은 회차 수 | 어떤 정답이 아닌 선지든 번호를 짚은 회차 수 |'); W('|---|---|---|---|')
for t in ('GEN3','GEN4','GEN1','GEN2','K-top-gongsi12'):
    kk=[x for x in KEYS if x['key']==t][0]; c=COMP[t]
    h=sum(1 for _,_,r in R[t] if c in r.get('reason','')); h2=sum(1 for _,_,r in R[t] if any(x in r.get('reason','') for x in '①②③④⑤' if x!=kk['answer']))
    W(f"| {t} | {c} | {h}/8 | {h2}/8 |")
for t in ('GEN3','GEN4','GEN1','GEN2','K-top-gongsi12'):
    c=COMP[t]; W(f"- {t} 경쟁 선지 {c} 를 짚은 이유 원문:")
    hs=[(run,i,r) for run,i,r in R[t] if c in r.get('reason','')]
    for run,i,r in hs: W(f"  - r{run}-{i} [{r['grade']}]: {r['reason']}")
    if not hs: W('  - 없음')
W('\n## b3. 문항별 상세\n')
p=re.compile('단순 대입|한 문장|바로|단일')
for t in ('GEN3','GEN4','GEN1','GEN2','K-top-gongsi12'):
    kk=[x for x in KEYS if x['key']==t][0]
    maj=collections.Counter(r['answer'] for _,_,r in R[t]).most_common(1)[0][0]
    W(f"- {t}: 정답 {kk['answer']}, 경쟁 선지 {COMP[t]}, 채점기 다수 답 {maj} → {'같음' if maj==kk['answer'] else '다름'}")
    bad=[(run,i,r) for run,i,r in R[t] if r['answer']!=kk['answer']]
    W('  - 고른 답이 정답 아닌 회차: '+('없음' if not bad else ''))
    for run,i,r in bad: W(f"    - r{run}-{i} 답 {r['answer']} [{r['grade']}]: {r['reason']}")
    hs=[(run,i,r) for run,i,r in R[t] if p.search(r.get('reason',''))]
    W(f"  - \"단순 대입·한 문장·바로·단일\" 계열 {len(hs)}/8")
    for run,i,r in hs: W(f"    - r{run}-{i} [{r['grade']}]: {r['reason']}")
    W(f"  - 결함 요약: {dict(D[t]) or '없음'}")
W('\n## c. 평가 이유 전부 (평가자 8회)\n')
for k in KEYS:
    key=k['key']; W(f"### {k['folder']} {key} ({k['kind']}, gen2 {M[key]:.3f}, 정답 {k['answer']})")
    for run,i,r in R[key]: W(f"- r{run}-{i} [{r['grade']}] 답 {r['answer']} 결함 {r.get('defects') or '없음'}: {r['reason']}")
open(C+'aggregate-out.md','w',encoding='utf8').write('\n'.join(O)+'\n'); print('\n'.join(O))
