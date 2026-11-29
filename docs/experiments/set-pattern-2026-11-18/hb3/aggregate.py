# hb3 집계 (측정만). hb2/aggregate.py 복사 후 앞 점수(hb1/hb2)·판정·㉯ 비교·혈액 시범 세 번 평균·"〈보기〉 없이/지문만으로/배제" 짚은 번호 집계 수정. 실행: python3 aggregate.py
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
PK={t:{k['key']:k['folder'] for k in json.load(open(SP+t+'/KEY.json'))} for t in ('hb1','hb2')}
PREV={'HB-water':[('hb2',)],'TW-B-exp2':[('hb2',)],'HB-trial':[('hb1',),('hb2',)],'KT-약물':[('hb2',)]}
R={};MISS=[];R0={}
for k in KEYS:
    R[k['key']],m=load(C,k['folder']); MISS+=m
    for (t,) in PREV.get(k['key'],[]): R0[(k['key'],t)],_=load(SP+t+'/',PK[t][k['key']])
sc=lambda rs:mean([SC[r['grade']] for _,_,r in rs])
dc=lambda rs:collections.Counter(x for _,_,r in rs for x in (r.get('defects') or []))
O=[];W=O.append; W('# hb3 집계 (자동 생성, 측정만)\n'); W(f'정상 회차 {sum(map(len,R.values()))}/{8*len(KEYS)}, 빈 회차 {MISS or "없음"}\n')
M={};D={};OK={};NO={}
W('## a. 문항별 (수능 같음 2 / 중 1 / 수능 아님 0, 평가자 4명×2회차=8회)\n')
W('| 폴더 | 키 | 구분 | 정답 | hb3 평균 | 앞 점수 | 같음/중/아님 | 정답 일치 | 결함 표시(hb3) | 결함 표시(앞) |'); W('|---|---|---|---|---|---|---|---|---|---|')
for k in KEYS:
    key=k['key']; rs=R[key]; g=[r['grade'] for _,_,r in rs]; M[key]=sc(rs)
    OK[key]=sum(r['answer']==k['answer'] for _,_,r in rs); NO[key]=g.count('수능 아님'); D[key]=dc(rs)
    prev=', '.join(f"{sc(R0[(key,t)]):.3f}({t})" for (t,) in PREV.get(key,[])) or '(없음)'
    pd=' / '.join(f"{t}:{dict(dc(R0[(key,t)])) or '없음'}" for (t,) in PREV.get(key,[])) or '-'
    W(f"| {k['folder']} | {key} | {k['kind']} | {k['answer']} | **{M[key]:.3f}** | {prev} | {g.count('수능 같음')}/{g.count('중')}/{g.count('수능 아님')} | {OK[key]}/8 | {dict(D[key]) or '없음'} | {pd} |")
W('\n## b. 미리 정한 판정 (HB-water2)\n')
t='HB-water2'; s=M[t]; floor=NO[t]>=4 or OK[t]<4; disp=D[t].get('㉳',0)
v='미달(바닥)' if floor else ('재현됨(상위권 쪽)' if s>=1.5 else ('앞 판보다 나음' if s>=1.25 else '효과 없음'))
W(f"- 점수 {s:.3f}, 수능 아님 {NO[t]}/8, 정답 일치 {OK[t]}/8, ㉳ {disp}/8{' ← 4/8 이상, 함께 표시' if disp>=4 else ''}\n- **판정: {v}**")
W(f"- ㉯ 표시 수: HB-water2 {D[t].get('㉯',0)}/8 vs HB-water(이번 hb3 재채점) {D['HB-water'].get('㉯',0)}/8 (hb2 때 {dc(R0[('HB-water','hb2')]).get('㉯',0)}/8)")
h=[sc(R0[('HB-trial','hb1')]),sc(R0[('HB-trial','hb2')]),M['HB-trial']]
W(f"- HB-trial 세 번: hb1 {h[0]:.3f}, hb2 {h[1]:.3f}, hb3 {h[2]:.3f} → 평균 **{mean(h):.3f}**")
dv=M['KT-약물']-2.0
W(f"- 채점기 흔들림(약물이 2.000 에서 0.5 넘게 다름): {'있음' if abs(dv)>0.5 else '없음'} (이번 {M['KT-약물']:.3f})")
pat=re.compile('〈보기〉 없이|보기 없이|지문만으로|배제|지문의 명시적 사실만으로|지문 사실만으로')
W('- 평가 이유에서 선지 번호를 짚어 "〈보기〉 없이"·"지문만으로"·"배제" 계열이 나온 회차 수와 짚힌 번호:')
for k in KEYS:
    hits=[(run,i,r) for run,i,r in R[k['key']] if pat.search(r.get('reason',''))]
    nums=collections.Counter()
    for run,i,r in hits:
        for n in set(re.findall('[①-⑤]',r['reason'])): nums[n]+=1
    W(f"  - {k['key']}: {len(hits)}/8, 짚힌 번호 {dict(sorted(nums.items())) or '없음(번호 없이 서술)'}")
W('\n## c. 평가 이유 전부 (평가자 8회)\n')
for k in KEYS:
    key=k['key']; W(f"### {k['folder']} {key} ({k['kind']}, hb3 {M[key]:.3f}, 정답 {k['answer']})")
    for run,i,r in R[key]: W(f"- r{run}-{i} [{r['grade']}] 답 {r['answer']} 결함 {r.get('defects') or '없음'}: {r['reason']}"+(f" / 그래프 평: {r['graphNote']}" if r.get('graphNote') else ''))
open(C+'aggregate-out.md','w',encoding='utf8').write('\n'.join(O)+'\n'); print('\n'.join(O[:30]))
