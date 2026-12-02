# tw0b 집계 (측정만). tw0/aggregate.py 를 두 벌(a·b)·16회 합계용으로 고침. 실행: python3 aggregate.py
import json,re,collections,os
C=os.path.dirname(os.path.abspath(__file__))+'/'; SP=C+'../'
SC={'수능 같음':2,'중':1,'수능 아님':0}
blocks=lambda t: json.loads(re.findall(r'```json\s*(.*?)```',t,re.S)[-1])
mean=lambda x:sum(x)/len(x)
def load(base,folder):
    out=[];miss=[]
    for run in (1,2):
        for i in range(1,5):
            try: b=blocks(open(f'{base}{folder}/REPORT-eval-r{run}-{i}.md',encoding='utf8').read()); assert len(b)==1; out.append((run,i,b[0]))
            except Exception: miss.append((folder,run,i))
    return out,miss
KEYS={s:json.load(open(C+f'KEY-{s}.json')) for s in 'ab'}
R={};MISS=[];ANS={}
for s in 'ab':
    for k in KEYS[s]:
        rs,m=load(C,k['folder']); MISS+=m; R[(k['key'],s)]=[(s,run,i,r) for run,i,r in rs]; ANS[k['key']]=k['answer']
names=['WD-T2','WD-T1','K-top-gongsi12','CW-A-case']
R0={}; 
for k in json.load(open(SP+'tw0/KEY.json')): R0[k['key']]=load(SP+'tw0/',k['folder'])[0]
sc=lambda rs:mean([SC[x[-1]['grade']] for x in rs]); allr=lambda n:R[(n,'a')]+R[(n,'b')]
sc0=lambda n:mean([SC[r['grade']] for _,_,r in R0[n]])
dc=lambda rs:collections.Counter(d for x in rs for d in (x[-1].get('defects') or []))
O=[];W=O.append; W('# tw0b 집계 (자동 생성, 측정만)\n'); W(f'정상 회차 {sum(map(len,R.values()))}/64, 빈 회차 {MISS or "없음"}\n')
W('## a. 문항별 (수능 같음 2 / 중 1 / 수능 아님 0)\n'); W('| 키 | 정답 | 벌 a(8) | 벌 b(8) | **합계(16)** | tw0(8) | 같음/중/아님(합계) | 정답 일치(합계) | 결함 표시(합계) |'); W('|---|---|---|---|---|---|---|---|---|')
M={};NO={};OK={};D={}
for n in names:
    rs=allr(n); g=[x[-1]['grade'] for x in rs]; M[n]=sc(rs); NO[n]=g.count('수능 아님'); OK[n]=sum(x[-1]['answer']==ANS[n] for x in rs); D[n]=dc(rs)
    W(f"| {n} | {ANS[n]} | {sc(R[(n,'a')]):.3f} | {sc(R[(n,'b')]):.3f} | **{M[n]:.3f}** | {sc0(n) if n in R0 else float('nan'):.3f} | {g.count('수능 같음')}/{g.count('중')}/{g.count('수능 아님')} | {OK[n]}/16 | {dict(D[n]) or '없음'} |" if n in R0 else f"| {n} | {ANS[n]} | {sc(R[(n,'a')]):.3f} | {sc(R[(n,'b')]):.3f} | **{M[n]:.3f}** | (없음) | {g.count('수능 같음')}/{g.count('중')}/{g.count('수능 아님')} | {OK[n]}/16 | {dict(D[n]) or '없음'} |")
t='WD-T2'; w2=D[t].get('㉳',0)
W('\n## b. 미리 정한 판정 (16회 합계)\n')
bottom=NO[t]>=8 or OK[t]<8
d=M['WD-T2']-M['WD-T1']
cause='원인 맞음 쪽' if d>=0.25 else ('나빠짐' if d<=-0.25 else '차이 없음(원인 아님 쪽)')
lvl='공시 수준' if M[t]>=1.75 else ('기준 위' if M[t]>=1.5 else ('경계' if M[t]>1.25 else '기준 아래'))
W(f"- 바닥: WD-T2 수능 아님 {NO[t]}/16, 정답 일치 {OK[t]}/16, ㉳ {w2}/16{' (8/16 이상, 함께 표시)' if w2>=8 else ''} → **{'미달(바닥)' if bottom else '바닥 아님'}**")
W(f"- 원인 확인: WD-T2 − WD-T1 = {M['WD-T2']:.3f} − {M['WD-T1']:.3f} = **{d:+.3f}** → **{cause}**")
W(f"- 수준: WD-T2 {M[t]:.3f} → **{lvl}**")
da=sc(R[('WD-T2','a')])-sc(R[('WD-T1','a')]); db=sc(R[('WD-T2','b')])-sc(R[('WD-T1','b')])
W(f"- 벌별 WD-T2 − WD-T1: 벌 a **{da:+.3f}**, 벌 b **{db:+.3f}** → {'같은 쪽' if (da>0)==(db>0) and da!=0 and db!=0 else '다른 쪽(또는 0)'}")
for n in ('K-top-gongsi12','CW-A-case'):
    W(f"- 채점기 흔들림(tw0과 0.5 넘게 다름) {n}: 이번 {M[n]:.3f} vs tw0 {sc0(n):.3f} → {'있음' if abs(M[n]-sc0(n))>0.5 else '없음'}")
W(f"- WD-T1 재측정: 이번 16회 {M['WD-T1']:.3f} vs tw0 8회 {sc0('WD-T1'):.3f}")
def cnt(pat,n): p=re.compile(pat); return [x for x in allr(n) if p.search(x[-1].get('reason',''))]
fmt=lambda x:f"  - 벌{x[0]} r{x[1]}-{x[2]} [{x[-1]['grade']}] 답 {x[-1]['answer']}: {x[-1]['reason']}"
W('\n## c. 함께 적기\n')
pat='유형 구분 뒤 바로|쉽게|단순|추론 부담이 낮'
W(f'- "유형 구분 뒤 바로·쉽게·단순·추론 부담이 낮" 계열 회차 수: WD-T1 {len(cnt(pat,"WD-T1"))}/16, WD-T2 {len(cnt(pat,"WD-T2"))}/16')
W('- "앱"·"QR"·"데리고"·"사 보라"·"생각해 보겠다"를 짚은 평가 이유(WD-T2, WD-T1):')
for n in ('WD-T2','WD-T1'):
    hs=cnt('앱|QR|데리고|사 보라|생각해 보겠다',n); W(f' - {n}: {len(hs)}회'); [W(' '+fmt(x)) for x in hs]
W(f'- ②를 짚은 평가 이유 수: WD-T1 {len(cnt("②",n:="WD-T1"))}/16, WD-T2 {len(cnt("②","WD-T2"))}/16')
for n in ('WD-T2','WD-T1'):
    hs=cnt('②',n); [W(' '+fmt(x)) for x in hs]
W('- 고른 답이 ⑤ 아닌 WD-T2·WD-T1 회차:'); bad=[(n,x) for n in ('WD-T2','WD-T1') for x in allr(n) if x[-1]['answer']!='⑤']
[W(f' - {n}'+fmt(x)) for n,x in bad] or None
if not bad: W('  - 없음')
W('- WD-T2 ㉳ 회차:'); hs=[x for x in allr('WD-T2') if '㉳' in (x[-1].get('defects') or [])]
[W(fmt(x)+f" 결함 {x[-1]['defects']}") for x in hs]
if not hs: W('  - 없음(0/16)')
W('\n## d. 평가 이유 전부 (벌 a·b 16회)\n')
for n in names:
    W(f"### {n} (합계 {M[n]:.3f}, 정답 {ANS[n]})")
    for x in allr(n): W(f"- 벌{x[0]} r{x[1]}-{x[2]} [{x[-1]['grade']}] 답 {x[-1]['answer']} 결함 {x[-1].get('defects') or '없음'}: {x[-1]['reason']}")
open(C+'aggregate-out.md','w',encoding='utf8').write('\n'.join(O)+'\n'); print('\n'.join(O[:42]))
