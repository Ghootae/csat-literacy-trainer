# gen1 집계: hb12/aggregate.py 복사, 앞 점수 위치·판정 줄을 hb13 용으로 바꿈.
# gen1 집계 (hb10/aggregate.py 복사, 앞 점수 위치·판정 줄을 hb13 용으로 바꿈). 아래는 hb10 원문 주석: hb10 집계 (측정만). hb8/aggregate.py 복사 후 새 문항 둘 각각 판정·차이·"반복" 지적 수 수정. 실행: python3 aggregate.py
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
PREVDIR={'TW2-cheongtak':'hb16/V01','K-top-gongsi12':'hb16/V02'}
R={};MISS=[];R0={}
for k in KEYS:
    R[k['key']],m=load(C,k['folder']); MISS+=m
    if k['key'] in PREVDIR: pp=PREVDIR[k['key']]; R0[k['key']],_=load(SP+pp.rsplit('/',1)[0]+'/',pp.rsplit('/',1)[1])
sc=lambda rs:mean([SC[r['grade']] for _,_,r in rs])
dc=lambda rs:collections.Counter(x for _,_,r in rs for x in (r.get('defects') or []))
O=[];W=O.append; W('# gen1 집계 (자동 생성, 측정만)\n'); W(f'정상 회차 {sum(map(len,R.values()))}/{8*len(KEYS)}, 빈 회차 {MISS or "없음"}\n')
M={};D={};OK={};NO={}
W('## a. 문항별 (수능 같음 2 / 중 1 / 수능 아님 0, 평가자 4명×2회차=8회)\n')
W('| 폴더 | 키 | 구분 | 정답 | gen1 평균 | 앞 점수 | 같음/중/아님 | 정답 일치 | 결함 표시(gen1) |'); W('|---|---|---|---|---|---|---|---|---|')
for k in KEYS:
    key=k['key']; rs=R[key]; g=[r['grade'] for _,_,r in rs]; M[key]=sc(rs)
    OK[key]=sum(r['answer']==k['answer'] for _,_,r in rs); NO[key]=g.count('수능 아님'); D[key]=dc(rs)
    prev=f"{sc(R0[key]):.3f}(앞 실행)" if key in R0 else '(없음)'
    W(f"| {k['folder']} | {key} | {k['kind']} | {k['answer']} | **{M[key]:.3f}** | {prev} | {g.count('수능 같음')}/{g.count('중')}/{g.count('수능 아님')} | {OK[key]}/8 | {dict(D[key]) or '없음'} |")
G=M['K-top-gongsi12']; T2=M['TW2-cheongtak']
def verdict(t):
    s_=M[t]
    if NO[t]>=4 or OK[t]<4: return '미달(바닥)'
    if s_>=1.5 and G-s_<=0.4: return '원본 수준'
    if s_>=T2-0.25: return '손 2판 수준'
    return '손 2판 아래'
W('\n## b. 미리 정한 판정\n')
VS={}
for t in ('GEN1','GEN2'):
    VS[t]=verdict(t)
    W(f"- {t}: 점수 {M[t]:.3f}, 수능 아님 {NO[t]}/8, 정답 일치 {OK[t]}/8, ㉳ {D[t].get('㉳',0)}/8{' (4/8 이상, 함께 표시)' if D[t].get('㉳',0)>=4 else ''} → **{VS[t]}** (G − GEN = {G-M[t]:+.3f}, GEN − T2 = {M[t]-T2:+.3f})")
good=[VS[t] in ('원본 수준','손 2판 수준') for t in ('GEN1','GEN2')]
W(f"- 묶음 판정: **{'설계도로 재현됨' if all(good) else ('반쯤 재현' if any(good) else '재현 안 됨')}** (G = 이번 회차 원본 {G:.3f}, T2 = 이번 회차 TW2 {T2:.3f})")
for k in ('TW2-cheongtak','K-top-gongsi12'):
    W(f"- 채점기 흔들림(앞 점수와 0.5 넘게 다름) {k}: 이번 {M[k]:.3f} vs 앞 {sc(R0[k]):.3f} → {'있음' if abs(M[k]-sc(R0[k]))>0.5 else '없음'}")
for t in ('GEN1','GEN2'):
    kk=[k for k in KEYS if k['key']==t][0]
    maj=collections.Counter(r['answer'] for _,_,r in R[t]).most_common(1)[0][0]
    W(f"- {t}: 생성기 정답 {kk['answer']}, 채점기 다수 답 {maj} → {'같음' if maj==kk['answer'] else '다름'}")
    bad=[(run,i,r) for run,i,r in R[t] if r['answer']!=kk['answer']]
    W(f"  - 고른 답이 정답 아닌 회차: "+('없음' if not bad else ''))
    for run,i,r in bad: W(f"    - r{run}-{i} 답 {r['answer']} [{r['grade']}]: {r['reason']}")
    p=re.compile('한 문장|바로|대입|단서'); hs=[(run,i,r) for run,i,r in R[t] if p.search(r.get('reason',''))]
    W(f"  - \"한 문장·바로·대입·단서\" 계열 {len(hs)}/8")
    for run,i,r in hs: W(f"    - r{run}-{i} [{r['grade']}]: {r['reason']}")
    W(f"  - ㉳ 회차: "+('없음' if not [1 for _,_,r in R[t] if '㉳' in (r.get('defects') or [])] else ''))
    for run,i,r in R[t]:
        if '㉳' in (r.get('defects') or []): W(f"    - r{run}-{i} [{r['grade']}]: {r['reason']}")
    W(f"  - 결함 요약: {dict(D[t]) or '없음'}")
for t in ('TW2-cheongtak','K-top-gongsi12'):
    p=re.compile('한 문장|바로|대입|단서'); W(f"- 기준 {t} \"한 문장·바로·대입·단서\" 계열 {sum(1 for _,_,r in R[t] if p.search(r.get('reason','')))}/8")
W('\n## c. 평가 이유 전부 (평가자 8회)\n')
for k in KEYS:
    key=k['key']; W(f"### {k['folder']} {key} ({k['kind']}, gen1 {M[key]:.3f}, 정답 {k['answer']})")
    for run,i,r in R[key]: W(f"- r{run}-{i} [{r['grade']}] 답 {r['answer']} 결함 {r.get('defects') or '없음'}: {r['reason']}")
open(C+'aggregate-out.md','w',encoding='utf8').write('\n'.join(O)+'\n'); print('\n'.join(O))
