# s2 세트 블라인드 집계 (측정만). s1/aggregate.py 복사 후 C-old·C-new 줄, s1 점수 나란히, M3, 세트별 판정 추가. 실행: python3 aggregate.py
import json,re,collections,os
C=os.path.dirname(os.path.abspath(__file__))+'/'; C1=C+'../s1/'
SC={'수능 같음':2,'중':1,'수능 아님':0}; CIRC='①②③④⑤'
KEYS=json.load(open(C+'KEY.json')); K1=json.load(open(C1+'KEY.json')); mean=lambda x:sum(x)/len(x) if x else float('nan')
def blocks(t): return json.loads(re.findall(r'```json\s*(.*?)```',t,re.S)[-1])
def load(base,folder,R=None):
    out=[];miss=[]
    for run in (1,2):
        for i in range(1,5):
            try: out.append(blocks(open(f"{base}{folder}/REPORT-eval-r{run}-{i}.md",encoding='utf8').read()))
            except Exception: miss.append((folder,run,i))
    return out,miss
SOLO={'OUR-T':[2.0,2.0,1.5,1.875],'OUR-C-old':[2.0,2.0,1.0,2.0]}  # 단독: s1 지시문 1단계 괄호 값. C-new 1번 단독 값 없음(후보 정답 일치 없음)
R={};MISS=[]
for k in KEYS: R[k['key']],m=load(C,k['folder']); MISS+=m
S1R={}
for k in K1: S1R[k['key']],_=load(C1,k['folder'])
S1KEY={'OUR-C-old':'OUR-C','OUR-T':'OUR-T'}
def s1score(key):
    kk=S1KEY.get(key,key); return mean([SC[r['set']['grade']] for r in S1R[kk]])
O=[];W=O.append; W('# s2 세트 블라인드 집계 (자동 생성, 측정만)\n'); W(f'정상 회차 {sum(map(len,R.values()))}/56, 빈 회차 {MISS or "없음"}\n')
S={}
W('## a. 세트별 (수능 같음 2 / 중 1 / 수능 아님 0, 평가자 4명×2회차=8회; 빈 회차는 제외하고 평균)\n')
W('| 폴더 | 키 | 구분 | 회차 | 세트 평균(s2) | s1 점수 | 같음/중/아님 | S1 | S2 | S3 | S4 | S5 | 정답 일치(1~4번) | 문항 평균(1~4번) |'); W('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|')
for k in sorted(KEYS,key=lambda k:(k['kind']!='생성',k['key'])):
    rs=R[k['key']]; g=[r['set']['grade'] for r in rs]; S[k['key']]=mean([SC[x] for x in g])
    dc=collections.Counter(d for r in rs for d in set(r['set'].get('defects') or []))
    ok=[];im=[]
    for n in range(1,5):
        ans=[next((x for x in r['items'] if str(x['item'])==str(n)),{}) for r in rs]
        ok.append(sum(a.get('answer')==k['answers'][n-1] for a in ans)); im.append(mean([SC[a['grade']] for a in ans if a.get('grade') in SC]))
    k['_ok']=ok;k['_im']=im;k['_dc']=dc;k['_n']=len(rs)
    s1=s1score(k['key']) if (k['key'] in S1KEY or k['key'].startswith('G-')) else None
    W(f"| {k['folder']} | {k['key']} | {k['kind']} | {len(rs)} | **{S[k['key']]:.3f}** | {('%.3f'%s1) if s1 is not None else '(없음)'} | {g.count('수능 같음')}/{g.count('중')}/{g.count('수능 아님')} | "+' | '.join(f"{dc.get('S%d'%i,0)}" for i in range(1,6))+f" | {'/'.join(map(str,ok))} (각 {len(rs)}회 중) | "+'/'.join(f'{x:.3f}' for x in im)+' |')
G=[kk for kk in S if kk.startswith('G-')]
M4=mean([S[x] for x in G]); M3=mean([S[x] for x in G if not x.startswith('G-69c0096978128b2a9bedd431')])
M4s1=mean([s1score(x) for x in G])
W(f'\n## b. 기출 평균\n\n- M4(기출 4세트 평균, 기본) = **{M4:.3f}** (s1 때 {M4s1:.3f}); '+', '.join(f'{kk[2:8]}…={S[kk]:.3f}' for kk in G)+f'\n- M3(정답 시비 기출 69c0096978128b2a9bedd431 을 뺀 3세트, 참고) = **{M3:.3f}**')
W('\n## c. 우리 문항: 세트 안 점수 vs 단독 채점 점수\n'); W('| 세트 | 문항 | 종류 | 단독 | 세트 안 | 차이 | 표시 |'); W('|---|---|---|---|---|---|---|')
KIND=['내용 일치','밑줄','〈보기〉 3점','어휘']
for k in KEYS:
    if k['kind']!='생성': continue
    for n in range(4):
        if k['key'] in SOLO:
            d=k['_im'][n]-SOLO[k['key']][n]; W(f"| {k['key']} | {n+1} | {KIND[n]} | {SOLO[k['key']][n]:.3f} | {k['_im'][n]:.3f} | {d:+.3f} | {'차이 0.5 초과' if abs(d)>0.5 else ''} |")
        else: W(f"| {k['key']} | {n+1} | {KIND[n]} | {'(1번 새 문항)' if n==0 else SOLO['OUR-C-old'][n]:} | {k['_im'][n]:.3f} | | |")
W('\n## d. 세트 결함 표시 이유(생성 세트, 지목된 문항 쌍)\n')
for k in KEYS:
    if k['kind']!='생성': continue
    for r in R[k['key']]:
        if r['set'].get('defects'): W(f"- {k['key']}: {r['set']['defects']} {r['set'].get('defectPairs')} — {r['set']['reason'][:160]}")
W('\n## e. 평가 이유에 기출·출처 언급\n')
for k in KEYS:
    n=sum(1 for r in R[k['key']] for t in [r['set'].get('reason','')]+[x.get('reason','') for x in r['items']] if re.search('기출 문항|기출 같|기출처럼|기출로|출제된|실제 기출|원문',t))
    W(f"- {k['key']}: 기출 알아봄 표현 {n}건")
W('\n## f. 미리 정한 판정 (세트마다 따로)\n')
def verdict(k):
    n=k['_n']; s14=[i for i in ('S1','S4') if k['_dc'].get(i,0)>=4]; low=[n_+1 for n_ in range(4) if k['_ok'][n_]<4]
    if s14 or low: return '미달(세트 결함)',f"S1/S4 4/8↑ {s14 or '없음'}, 정답 일치 4/8 미만 문항 {low or '없음'}"
    s=S[k['key']]
    f=lambda M: '통과' if s>=M-0.4 else ('거의' if s>=M-0.8 else '미달')
    return f(M4),f"점수 {s:.3f}; M4 {M4:.3f} → M4−0.4={M4-0.4:.3f}, M4−0.8={M4-0.8:.3f}; (M3 {M3:.3f} 기준: {f(M3)})"
for k in KEYS:
    if k['kind']!='생성': continue
    v,d=verdict(k); W(f"- **{k['key']}: {v}** — {d}; S1 표시 {k['_dc'].get('S1',0)}/{k['_n']}, S4 {k['_dc'].get('S4',0)}/{k['_n']}")
co=[k for k in KEYS if k['key']=='OUR-C-old'][0]; cn=[k for k in KEYS if k['key']=='OUR-C-new'][0]
W(f"\n- 채점 재현: C-old S1 {co['_dc'].get('S1',0)}/{co['_n']} (s1 때 7/8) → {'재현(4/8 이상)' if co['_dc'].get('S1',0)>=4 else '재현 안 됨'}")
W(f"- C-new vs C-old: 세트 점수 {S['OUR-C-new']:.3f} vs {S['OUR-C-old']:.3f} (차이 {S['OUR-C-new']-S['OUR-C-old']:+.3f}); S1 {cn['_dc'].get('S1',0)}/{cn['_n']} vs {co['_dc'].get('S1',0)}/{co['_n']}; S2 {cn['_dc'].get('S2',0)} vs {co['_dc'].get('S2',0)}")
open(C+'aggregate-out.md','w',encoding='utf8').write('\n'.join(O)+'\n'); print('\n'.join(O))
