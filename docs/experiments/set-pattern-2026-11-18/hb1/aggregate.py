# hb1 집계 (측정만). o5/aggregate.py 의 읽기·점수 방식 복사, o5 점수 나란히·판정·㉲ 비교·평가 이유 전부 추가. 실행: python3 aggregate.py
import json,re,collections,os
C=os.path.dirname(os.path.abspath(__file__))+'/'; O5=C+'../o5/'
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
KEYS=json.load(open(C+'KEY.json')); K5={k['key']:k['folder'] for k in json.load(open(O5+'KEY.json'))}
R={};MISS=[];R5={}
for k in KEYS:
    R[k['key']],m=load(C,k['folder']); MISS+=m
    if k['key'] in K5: R5[k['key']],_=load(O5,K5[k['key']])
O=[];W=O.append; W('# hb1 집계 (자동 생성, 측정만)\n'); W(f'정상 회차 {sum(map(len,R.values()))}/{8*len(KEYS)}, 빈 회차 {MISS or "없음"}\n')
M={};D={};OK={};NO={};D5={};M5={}
W('## a. 문항별 (수능 같음 2 / 중 1 / 수능 아님 0, 평가자 4명×2회차=8회)\n')
W('| 폴더 | 키 | 구분 | 정답 | hb1 평균 | o5 평균 | 차이 | 같음/중/아님 | 정답 일치 | 결함 표시(개수) |'); W('|---|---|---|---|---|---|---|---|---|---|')
for k in KEYS:
    key=k['key']; rs=[r for _,_,r in R[key]]; g=[r['grade'] for r in rs]; M[key]=mean([SC[x] for x in g])
    OK[key]=sum(r['answer']==k['answer'] for r in rs); NO[key]=g.count('수능 아님'); D[key]=collections.Counter(x for r in rs for x in (r.get('defects') or []))
    if key in R5: M5[key]=mean([SC[r['grade']] for _,_,r in R5[key]]); D5[key]=collections.Counter(x for _,_,r in R5[key] for x in (r.get('defects') or []))
    o5=f'{M5[key]:.3f}' if key in M5 else '(없음)'; df=f'{M[key]-M5[key]:+.3f}' if key in M5 else ''
    W(f"| {k['folder']} | {key} | {k['kind']} | {k['answer']} | **{M[key]:.3f}** | {o5} | {df} | {g.count('수능 같음')}/{g.count('중')}/{g.count('수능 아님')} | {OK[key]}/8 | {dict(D[key]) or '없음'} |")
W('\n## b. o5 때 결함 표시(개수)\n')
for key in M5: W(f'- {key}: {dict(D5[key]) or "없음"}')
W('\n## c. 미리 정한 판정 (HB-trial)\n')
t='HB-trial'; s=M[t]; floor=NO[t]>=4 or OK[t]<4; disp=D[t].get('㉳',0)
if floor: v='미달(바닥)'
elif s>=1.5: v='상위권 쪽(옛 최고 1.5 이상)'
elif s>=1.25: v='옛 문제보다 나음'
else: v='옛 문제 수준'
W(f"- 점수 {s:.3f}, 수능 아님 {NO[t]}/8, 정답 일치 {OK[t]}/8, ㉳(정답 시비) {disp}/8{' ← 4/8 이상, 함께 표시' if disp>=4 else ''}\n- **판정: {v}**")
W(f"- ㉲(정답이 지문 한 문장으로 정해짐) 표시 수: HB-trial {D[t].get('㉲',0)}/8 vs BL-A-table(옛 문제) hb1 {D['BL-A-table'].get('㉲',0)}/8 (o5 때 {D5['BL-A-table'].get('㉲',0)}/8); BL-B-exp hb1 {D['BL-B-exp'].get('㉲',0)}/8 (o5 때 {D5['BL-B-exp'].get('㉲',0)}/8)")
sh=[(k,M[k],M5[k]) for k in ('BL-A-table','BL-B-exp','KT-약물','KX-연소') if abs(M[k]-M5[k])>0.5]
W(f"- 채점기 흔들림(기출 둘·옛 문제 둘 중 o5 와 0.5 넘게 다른 것): {sh or '없음'}")
W('\n## d. 평가 이유 전부 (평가자 8회)\n')
for k in KEYS:
    key=k['key']; W(f"### {k['folder']} {key} ({k['kind']}, hb1 {M[key]:.3f}, 정답 {k['answer']})")
    for run,i,r in R[key]: W(f"- r{run}-{i} [{r['grade']}] 답 {r['answer']} 결함 {r.get('defects') or '없음'}: {r['reason']}"+(f" / 그래프 평: {r['graphNote']}" if r.get('graphNote') else ''))
open(C+'aggregate-out.md','w',encoding='utf8').write('\n'.join(O)+'\n'); print('\n'.join(O[:30]))
