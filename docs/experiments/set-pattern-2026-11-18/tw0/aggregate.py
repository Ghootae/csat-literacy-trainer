# tw0 집계: hb13/aggregate.py 복사, 앞 점수 위치(hb13)·판정(WD-T1)·함께 적기를 tw0 용으로 바꿈. 원 주석 아래.
# hb13 집계: hb12/aggregate.py 복사, 앞 점수 위치·판정 줄을 hb13 용으로 바꿈.
# hb13 집계 (hb10/aggregate.py 복사, 앞 점수 위치·판정 줄을 hb13 용으로 바꿈). 아래는 hb10 원문 주석: hb10 집계 (측정만). hb8/aggregate.py 복사 후 새 문항 둘 각각 판정·차이·"반복" 지적 수 수정. 실행: python3 aggregate.py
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
PREVDIR={'WD-B2':'hb13/X03','CW-A-case':'hb13/X02','K-top-gongsi12':'hb13/X04'}
R={};MISS=[];R0={}
for k in KEYS:
    R[k['key']],m=load(C,k['folder']); MISS+=m
    if k['key'] in PREVDIR: pp=PREVDIR[k['key']]; R0[k['key']],_=load(SP+pp.rsplit('/',1)[0]+'/',pp.rsplit('/',1)[1])
sc=lambda rs:mean([SC[r['grade']] for _,_,r in rs])
dc=lambda rs:collections.Counter(x for _,_,r in rs for x in (r.get('defects') or []))
O=[];W=O.append; W('# tw0 집계 (자동 생성, 측정만)\n'); W(f'정상 회차 {sum(map(len,R.values()))}/{8*len(KEYS)}, 빈 회차 {MISS or "없음"}\n')
M={};D={};OK={};NO={}
W('## a. 문항별 (수능 같음 2 / 중 1 / 수능 아님 0, 평가자 4명×2회차=8회)\n')
W('| 폴더 | 키 | 구분 | 정답 | tw0 평균 | 앞 점수 | 같음/중/아님 | 정답 일치 | 결함 표시(tw0) |'); W('|---|---|---|---|---|---|---|---|---|')
for k in KEYS:
    key=k['key']; rs=R[key]; g=[r['grade'] for _,_,r in rs]; M[key]=sc(rs)
    OK[key]=sum(r['answer']==k['answer'] for _,_,r in rs); NO[key]=g.count('수능 아님'); D[key]=dc(rs)
    prev=f"{sc(R0[key]):.3f}(앞 실행)" if key in R0 else '(없음)'
    W(f"| {k['folder']} | {key} | {k['kind']} | {k['answer']} | **{M[key]:.3f}** | {prev} | {g.count('수능 같음')}/{g.count('중')}/{g.count('수능 아님')} | {OK[key]}/8 | {dict(D[key]) or '없음'} |")
def verdict(t):
    s_=M[t]
    if NO[t]>=4 or OK[t]<4: v='미달(바닥)'
    elif s_>=1.75: v='공시 수준'
    elif s_>=1.5: v='기준 위'
    elif s_>1.25: v='경계'
    else: v='기준 아래'
    return v,f"점수 {s_:.3f}, 수능 아님 {NO[t]}/8, 정답 일치 {OK[t]}/8, ㉳ {D[t].get('㉳',0)}/8{' (4/8 이상, 함께 표시)' if D[t].get('㉳',0)>=4 else ''}"
W('\n## b. 미리 정한 판정 (WD-T1)\n')
v,d=verdict('WD-T1'); W(f"- WD-T1: {d} → **{v}**")
W(f"- WD-T1 − WD-B2 = {M['WD-T1']:.3f} − {M['WD-B2']:.3f} = **{M['WD-T1']-M['WD-B2']:+.3f}**")
W(f"- WD-T1 − 공시 12번 = {M['WD-T1']:.3f} − {M['K-top-gongsi12']:.3f} = **{M['WD-T1']-M['K-top-gongsi12']:+.3f}**")
for k in ('WD-B2','K-top-gongsi12','CW-A-case'):
    W(f"- 채점기 흔들림(앞 점수와 0.5 넘게 다름) {k}: 이번 {M[k]:.3f} vs 앞(hb13) {sc(R0[k]):.3f} → {'있음' if abs(M[k]-sc(R0[k]))>0.5 else '없음'}")
W('- 고른 답이 ⑤ 아닌 WD-T1 회차(② 선택 포함):')
bad=[(run,i,r) for run,i,r in R['WD-T1'] if r['answer']!='⑤']
for run,i,r in bad: W(f"  - r{run}-{i} 답 {r['answer']} [{r['grade']}]: {r['reason']}")
if not bad: W('  - 없음(8/8 ⑤)')
def grp(name,pat,keys=('WD-T1','WD-B2')):
    p=re.compile(pat); W(f'- "{name}" 계열 회차 수 / 원문:')
    for key in keys:
        hs=[(run,i,r) for run,i,r in R[key] if p.search(r.get('reason',''))]
        W(f"  - {key}: {len(hs)}/8")
        if key=='WD-T1':
            for run,i,r in hs: W(f"    - r{run}-{i} [{r['grade']}]: {r['reason']}")
grp('한 문장·한 규정·바로·직접','한 문장|한 규정|바로|직접')
W('- WD-T1 평가 이유 중 "같은 유형"·"통신판매"·"방문판매"·"유인"·"포장"·"기산"을 짚은 것:')
pat=re.compile('같은 유형|통신판매|방문판매|유인|포장|기산')
for run,i,r in R['WD-T1']:
    h=sorted(set(pat.findall(r.get('reason',''))))
    if h: W(f"  - r{run}-{i} [{r['grade']}] {h}: {r['reason']}")
W('- WD-T1 ㉳ 회차:')
hs=[(run,i,r) for run,i,r in R['WD-T1'] if '㉳' in (r.get('defects') or [])]
for run,i,r in hs: W(f"  - r{run}-{i} [{r['grade']}] 결함 {r['defects']}: {r['reason']}")
if not hs: W('  - 없음(0/8)')
W('- WD-T1 결함 표시 요약: '+str(dict(D['WD-T1']) or '없음'))
W('\n## c. 평가 이유 전부 (평가자 8회)\n')
for k in KEYS:
    key=k['key']; W(f"### {k['folder']} {key} ({k['kind']}, tw0 {M[key]:.3f}, 정답 {k['answer']})")
    for run,i,r in R[key]: W(f"- r{run}-{i} [{r['grade']}] 답 {r['answer']} 결함 {r.get('defects') or '없음'}: {r['reason']}")
open(C+'aggregate-out.md','w',encoding='utf8').write('\n'.join(O)+'\n'); print('\n'.join(O))
