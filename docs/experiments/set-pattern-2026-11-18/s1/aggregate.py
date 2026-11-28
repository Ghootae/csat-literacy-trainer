# s1 세트 블라인드 집계 (측정만). 실행: python3 aggregate.py
import json,re,collections,os,itertools
C=os.path.dirname(os.path.abspath(__file__))+'/'
SC={'수능 같음':2,'중':1,'수능 아님':0}; CIRC='①②③④⑤'
KEYS=json.load(open(C+'KEY.json')); mean=lambda x:sum(x)/len(x) if x else float('nan')
def blocks(t): return json.loads(re.findall(r'```json\s*(.*?)```',t,re.S)[-1])
SOLO={'OUR-T':[2.0,2.0,1.5,1.875],'OUR-C':[2.0,2.0,1.0,2.0]}
R={};MISS=[]
for k in KEYS:
    R[k['key']]=[]
    for run in (1,2):
        for i in range(1,5):
            try: R[k['key']].append(blocks(open(C+f"{k['folder']}/REPORT-eval-r{run}-{i}.md",encoding='utf8').read()))
            except Exception: MISS.append((k['key'],run,i))
O=[];W=O.append; W('# s1 세트 블라인드 집계 (자동 생성, 측정만)\n'); W(f'정상 회차 {sum(map(len,R.values()))}/48, 빈 회차 {MISS or "없음"}\n')
S={}
W('## a. 세트별 (수능 같음 2 / 중 1 / 수능 아님 0, 평가자 4명×2회차=8회)\n')
W('| 폴더 | 키 | 구분 | 세트 평균 | 같음/중/아님 | S1 | S2 | S3 | S4 | S5 | 정답 일치(1~4번) | 문항 평균(1~4번) |'); W('|---|---|---|---|---|---|---|---|---|---|---|---|')
for k in sorted(KEYS,key=lambda k:(k['kind']!='생성',k['key'])):
    rs=R[k['key']]; g=[r['set']['grade'] for r in rs]; S[k['key']]=mean([SC[x] for x in g])
    dc=collections.Counter(d for r in rs for d in set(r['set'].get('defects') or []))
    ok=[];im=[]
    for n in range(1,5):
        ans=[next((x for x in r['items'] if str(x['item'])==str(n)),{}) for r in rs]
        ok.append(sum(a.get('answer')==k['answers'][n-1] for a in ans)); im.append(mean([SC[a['grade']] for a in ans if a.get('grade') in SC]))
    k['_ok']=ok;k['_im']=im
    W(f"| {k['folder']} | {k['key']} | {k['kind']} | **{S[k['key']]:.3f}** | {g.count('수능 같음')}/{g.count('중')}/{g.count('수능 아님')} | "+' | '.join(f"{dc.get('S%d'%i,0)}" for i in range(1,6))+f" | {'/'.join(map(str,ok))} (각 8회 중) | "+'/'.join(f'{x:.3f}' for x in im)+' |')
G=mean([S['OUR-T'],S['OUR-C']]); M=mean([v for kk,v in S.items() if kk.startswith('G-')])
W(f'\n## b. 세트 평균\n\n- G(우리 세트 2개 평균) = **{G:.3f}** (T {S["OUR-T"]:.3f}, C {S["OUR-C"]:.3f})\n- M(기출 세트 4개 평균) = **{M:.3f}** ('+', '.join(f'{kk[2:8]}…={v:.3f}' for kk,v in S.items() if kk.startswith('G-'))+')\n- G − M = '+f'{G-M:+.3f}')
W('\n## c. 우리 문항: 세트 안 점수 vs 단독 채점 점수\n'); W('| 세트 | 문항 | 종류 | 단독 | 세트 안 | 차이 | 표시 |'); W('|---|---|---|---|---|---|---|')
KIND=['내용 일치','밑줄','〈보기〉 3점','어휘']; big=[]
for k in KEYS:
    if k['kind']!='생성': continue
    for n in range(4):
        d=k['_im'][n]-SOLO[k['key']][n]; fl='차이 0.5 초과' if abs(d)>0.5 else ''
        if n==2 and abs(d)>0.5: big.append(k['key'])
        W(f"| {k['key']} | {n+1} | {KIND[n]} | {SOLO[k['key']][n]:.3f} | {k['_im'][n]:.3f} | {d:+.3f} | {fl} |")
W('\n## d. 세트 결함 표시 이유(생성 세트, 지목된 문항 쌍)\n')
for k in KEYS:
    if k['kind']!='생성': continue
    for r in R[k['key']]:
        if r['set'].get('defects'): W(f"- {k['key']}: {r['set']['defects']} {r['set'].get('defectPairs')} — {r['set']['reason'][:140]}")
W('\n## e. 평가 이유에 기출·출처 언급 (생성 세트 / 기출 세트)\n')
pat=re.compile('기출|평가원|모의평가|실제 수능|수능 문항 같')
for k in KEYS:
    n=sum(1 for r in R[k['key']] for t in [r['set'].get('reason','')]+[x.get('reason','') for x in r['items']] if re.search('기출 문항|기출 같|기출처럼|기출로|출제된|실제 기출|원문',t))
    W(f"- {k['key']}: 기출 알아봄 표현 {n}건")
W('\n## f. 미리 정한 판정\n')
cki=json.load(open(C+'check-final.json')) if os.path.exists(C+'check-final.json') else None
ours=[k for k in KEYS if k['kind']=='생성']
s14=[(k['key'],i) for k in ours for i in ('S1','S4') if sum(i in (r['set'].get('defects') or []) for r in R[k['key']])>=4]
lowok=[(k['key'],n+1,k['_ok'][n]) for k in ours for n in range(4) if k['_ok'][n]<4]
W(f'- 기계 검사 최종 걸림: {"남음" if cki else "없음(check.md 전 항목 통과)"}\n- S1·S4 4/8 이상: {s14 or "없음"}\n- 정답 일치 4/8 미만: {lowok or "없음"}')
if cki or s14 or lowok: v='미달(세트 결함)'
elif G>=M-0.4: v='통과(기출 세트 수준)'
elif G>=M-0.8: v='거의'
else: v='미달'
W(f'- G {G:.3f}, M {M:.3f}, M−0.4 = {M-0.4:.3f}, M−0.8 = {M-0.8:.3f}\n- **판정: {v}**\n- 3번 문항 세트 안/단독 차이 0.5 초과: {big or "없음"}')
open(C+'aggregate-out.md','w',encoding='utf8').write('\n'.join(O)+'\n'); print('\n'.join(O))
