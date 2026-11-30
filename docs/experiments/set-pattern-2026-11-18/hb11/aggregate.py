# hb11 점검 집계 (측정만). CHECKLIST-chain-predict.md 의 "규칙 지킴"·"예측과 판정" 절을 그대로 계산. 실행: python3 aggregate.py
import json,re,collections,os
C=os.path.dirname(os.path.abspath(__file__))+'/'
KEYS=json.load(open(C+'KEY.json')); SC=json.load(open(C+'SCORES.json'))
HS=json.load(open(C+'humanities/SCORES-humanities.json'))
for k,v in SC.items():
    if v is None: SC[k]=HS[k]
mean=lambda x:sum(x)/len(x) if x else float('nan')
def blk(t): return json.loads(re.findall(r'```json\s*(.*?)```',t,re.S)[-1])
CIRC='①②③④⑤'
rows=[];MISS=[]
for k in KEYS:
    runs=[]
    for r in (1,2):
        try:
            d=blk(open(f"{C}{k['folder']}/REPORT-check-r{r}.md",encoding='utf8').read())
            dis=d.get('distractors') or {}
            N=sum(1 for v in dis.values() if v.get('noBogi') is True)
            S=str(d['S']).strip().startswith('예'); M=str(d['M']).strip().startswith('예'); K=str(d['K']).strip()
            L=int(d['L'])
            keep=(not S) and (not M) and K=='의미' and L>=2 and N<=1
            steps=sum(1 for s in d.get('steps',[]) if s.get('basis')=='학생연결')
            runs.append(dict(S=S,M=M,K=K,L=L,N=N,Nrep=d.get('N'),keep=keep,ans=d.get('answer'),field=d.get('field'),Lsteps=steps,nd=len(dis)))
        except Exception as e: MISS.append((k['folder'],r,repr(e)[:60]))
    rows.append((k,runs))
items=[]
for k,runs in rows:
    if len(runs)<2: continue
    kp=[r['keep'] for r in runs]; v='지킴' if all(kp) else ('안 지킴' if not any(kp) else '반')
    sc=SC[k['key']]; f={r['field'] for r in runs}
    pred_ok=None if v=='반' else ((sc>=1.5)==(v=='지킴'))
    items.append(dict(k=k,runs=runs,v=v,score=sc,field='/'.join(sorted(f)),fset=f,pred_ok=pred_ok,ansok=sum(r['ans']==k['answer'] for r in runs)))
O=[];W=O.append
W('# hb11 점검 집계 (자동 생성, 측정만)\n'); W(f'점검 문항 {len(items)}/{len(KEYS)}')
ex=sorted({m[0] for m in MISS}); W('점검 못 해서 뺀 문항(점검기가 L·S·M 등을 null 로 냄 = 〈보기〉가 그림뿐이고 읽기 판 글이 없어 글만으로 판정 불가): '+(', '.join(f"{k['folder']} {k['key']}" for k in KEYS if k['folder'] in ex) or '없음')+'\n')
W('## a. 문항별\n'); W('| 폴더 | 키 | 구분 | 분야 | 단독 점수 | 1회차 L/S/M/K/N 지킴 | 2회차 L/S/M/K/N 지킴 | 문항 판정 | 예측(≥1.5 지킴) 맞음 | 정답 일치 |'); W('|---|---|---|---|---|---|---|---|---|---|')
f=lambda r:f"{r['L']}/{'예' if r['S'] else '아니오'}/{'예' if r['M'] else '아니오'}/{r['K']}/{r['N']} {'O' if r['keep'] else 'X'}"
for it in items:
    k=it['k']; W(f"| {k['folder']} | {k['key']} | {k['kind']} | {it['field']} | {it['score']:.3f} | {f(it['runs'][0])} | {f(it['runs'][1])} | {it['v']} | {'반(제외)' if it['pred_ok'] is None else ('맞음' if it['pred_ok'] else '틀림')} | {it['ansok']}/2 |")
def stats(sub):
    a=[i for i in sub if i['v']=='지킴']; b=[i for i in sub if i['v']=='안 지킴']; h=[i for i in sub if i['v']=='반']
    ok=[i for i in a+b if i['pred_ok']]; acc=len(ok)/len(a+b) if a+b else float('nan')
    ma=mean([i['score'] for i in a]); mb=mean([i['score'] for i in b]); return a,b,h,ok,acc,ma,mb,ma-mb
def overall(diff,acc):
    if diff>=0.4 and acc>=0.75: return '규칙이 점수를 예측함'
    if diff<0.2 or acc<0.60: return '예측 못 함'
    return '약함'
W('\n## b. 전체 (정확도는 반 제외)\n'); W('| 범위 | 문항 | 지킴 | 안 지킴 | 반 | 지킴 평균 | 안 지킴 평균 | 차이 | 예측 정확도 | 판정 |'); W('|---|---|---|---|---|---|---|---|---|---|')
for name,sub in (('기출만',[i for i in items if i['k']['kind']=='기출']),('우리만',[i for i in items if i['k']['kind']=='우리']),('합쳐서',items)):
    a,b,h,ok,acc,ma,mb,d=stats(sub); W(f"| {name} | {len(sub)} | {len(a)} | {len(b)} | {len(h)} | {ma:.3f} | {mb:.3f} | {d:+.3f} | {acc*100:.1f}% ({len(ok)}/{len(a+b)}) | **{overall(d,acc)}** |")
W('\n## c. 유형별 (기출+우리, 분야는 2회 같은 값. 갈린 문항은 따로)\n'); W('| 분야 | 문항 | 지킴 | 안 지킴 | 반 | 지킴 평균 | 안 지킴 평균 | 차이 | 예측 정확도 | 판정 |'); W('|---|---|---|---|---|---|---|---|---|---|')
fields=['과학·기술','경제·사회','법','인문']
for fd in fields+['(분야 갈림)']:
    sub=[i for i in items if (len(i['fset'])>1 if fd=='(분야 갈림)' else i['fset']=={fd})]
    if not sub: W(f'| {fd} | 0 | | | | | | | | |'); continue
    a,b,h,ok,acc,ma,mb,d=stats(sub)
    if fd=='(분야 갈림)': lab='판정 안 함'
    else:
        lab='이 유형에서 통함' if acc>=0.70 else ('이 유형은 따로 봐야 함' if acc<0.60 else '경계')
        if len(sub)<6: lab+=' (표본 적음)'
    W(f"| {fd} | {len(sub)} | {len(a)} | {len(b)} | {len(h)} | {ma:.3f} | {mb:.3f} | {d:+.3f} | {acc*100:.1f}% ({len(ok)}/{len(a+b)}) | **{lab}** |")
W('\n갈린 문항: '+(', '.join(f"{i['k']['key']}({i['field']})" for i in items if len(i['fset'])>1) or '없음'))
W('\n## d. 조건별 보조 표 (회차 단위 관찰 = 문항 점수를 그 문항의 점검 2회에 각각 붙임)\n'); W('| 조건 | 갈래 A | n | 평균 | 갈래 B | n | 평균 | 차이 A−B |'); W('|---|---|---|---|---|---|---|---|')
obs=[(i['score'],r) for i in items for r in i['runs']]
def cmp(name,an,pa,bn,pb):
    A=[s for s,r in obs if pa(r)]; B=[s for s,r in obs if pb(r)]; W(f"| {name} | {an} | {len(A)} | {mean(A):.3f} | {bn} | {len(B)} | {mean(B):.3f} | {mean(A)-mean(B):+.3f} |")
cmp('S (지문이 결론을 이미 말함)','S=예',lambda r:r['S'],'S=아니오',lambda r:not r['S'])
cmp('M (지문 예시 따라 하기)','M=예',lambda r:r['M'],'M=아니오',lambda r:not r['M'])
cmp('K (마지막 단계)','K=의미',lambda r:r['K']=='의미','K=계산·대응',lambda r:r['K']!='의미')
for kk in ('의미','계산','대응'):
    A=[s for s,r in obs if r['K']==kk]; W(f"| K 세부 | K={kk} | {len(A)} | {mean(A):.3f} | | | | |")
cmp('L (학생연결 단계 수)','L≥2',lambda r:r['L']>=2,'L<2',lambda r:r['L']<2)
cmp('N (〈보기〉 없이 판정되는 오답 수)','N≤1',lambda r:r['N']<=1,'N≥2',lambda r:r['N']>=2)
cmp('지킴 회차','지킴',lambda r:r['keep'],'안 지킴',lambda r:not r['keep'])
W('\n## e. 지문 쪽 질문: S = 예 비율 (기출 지문 vs 우리 생성 지문)\n'); W('| 구분 | 문항 | 회차 단위 S=예 | 문항 단위 S=예 2회 모두 |'); W('|---|---|---|---|')
pr={}
for kd in ('기출','우리'):
    sub=[i for i in items if i['k']['kind']==kd]; rr=[r for i in sub for r in i['runs']]; pr[kd]=sum(r['S'] for r in rr)/len(rr)
    W(f"| {kd} | {len(sub)} | {sum(r['S'] for r in rr)}/{len(rr)} = {pr[kd]*100:.1f}% | {sum(all(r['S'] for r in i['runs']) for i in sub)}/{len(sub)} |")
d=pr['우리']-pr['기출']; W(f"\n우리 − 기출 = {d*100:+.1f}%p → "+('**생성 지문이 고리를 이미 말하는 편 → 지문 생성기 쪽 손질 후보**' if d>=0.20 else '우리 쪽이 20%p 이상 높지 않음(손질 후보 문구 해당 없음)'))
W('\n## f. 점검기 자체 확인\n')
tot=len(items)*2; W(f"- 정답 일치(점검기 answer = 정답): {sum(i['ansok'] for i in items)}/{tot}")
W(f"- L 보고값과 steps 의 '학생연결' 개수가 다른 회차: {sum(1 for i in items for r in i['runs'] if r['L']!=r['Lsteps'])}/{tot}")
W(f"- 보고된 N 과 distractors.noBogi 개수가 다른 회차(있을 때만): {sum(1 for i in items for r in i['runs'] if r['Nrep'] is not None and r['Nrep']!=r['N'])}/{tot}")
W(f"- 두 회차 지킴 판정이 갈린 문항(반): {sum(1 for i in items if i['v']=='반')}/{len(items)}")
W('\n## g. 예측이 빗나간 문항\n')
for i in items:
    if i['pred_ok'] is False: W(f"- {i['k']['key']} ({i['k']['kind']}, {i['field']}): 점수 {i['score']:.3f}, 판정 {i['v']}, 1회 {f(i['runs'][0])}, 2회 {f(i['runs'][1])}")
open(C+'aggregate-out.md','w',encoding='utf8').write('\n'.join(O)+'\n'); print('\n'.join(O))
