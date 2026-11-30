# cat4 집계 (측정만). 실행: python3 aggregate.py
import json,re,os,collections
C=os.path.dirname(os.path.abspath(__file__))+'/'; SP=C+'../'; BC=SP+'../../handoffs/strategy/bogi-categories/'
KEY=json.load(open(C+'KEY.json')); SC=json.load(open(SP+'hb11/SCORES.json')); WEB=json.load(open(BC+'WEB-LABELS.json'))
mean=lambda x:sum(x)/len(x)
def rd(f,r): return json.loads(re.findall(r'```json\s*(.*?)```',open(f'{C}{f}/REPORT-depth-r{r}.md',encoding='utf8').read(),re.S)[-1])
VAL=('깊음','중간','얕음')
rows=[]
for k in KEY:
    a,b=rd(k['folder'],1),rd(k['folder'],2); w=WEB[k['key']]
    rows.append(dict(f=k['folder'],key=k['key'],ans=k['answer'],score=SC.get(k['key']),wc=w['category'],wd=w['depth'],a=a,b=b,
      depth=('측정불가' if a['depth'] not in VAL and b['depth'] not in VAL else (a['depth'] if a['depth']==b['depth'] else '갈림')),cat=a['category'] if a['category']==b['category'] else '갈림'))
O=[];W=O.append
W('# cat4 집계 (자동 생성, 측정만)\n'); W(f'대상 {len(rows)}문항 × 2회 = {2*len(rows)}회. 정답 일치 {sum((r["a"]["answer"]==r["ans"])+(r["b"]["answer"]==r["ans"]) for r in rows)}/{2*len(rows)}\n')
W('## a. 문항별\n'); W('| 폴더 | 키 | 점수 | 웹 범주/깊이 | 채점기 r1 | 채점기 r2 | 채점기 깊이 | 정답 일치 |'); W('|---|---|---|---|---|---|---|---|')
f=lambda x:f"{x['category']}/{x['depth']}/{x.get('shallow_why') or '-'}"
for r in rows:
    W(f"| {r['f']} | {r['key']} | {r['score'] if r['score'] is not None else '없음'} | {r['wc']}/{r['wd']} | {f(r['a'])} | {f(r['b'])} | {r['depth']} | {(r['a']['answer']==r['ans'])+(r['b']['answer']==r['ans'])}/2 |")
two=lambda d:'얕음' if d=='얕음' else '깊음+중간'
UN=[r for r in rows if r['depth']=='측정불가']; UNK=', '.join(r['key'] for r in UN)
R=[r for r in rows if r['wd']!='따로' and r['depth']!='측정불가']
W(f'\n## b. 일치율 (웹 깊이 "따로" 1개와 측정불가 {len(UN)}개[{UNK}: 2회 모두 〈보기〉·그래프 누락으로 판정 불가 답, 지시문에 없는 처리] 제외, 대상 {len(R)})\n')
S=[r for r in R if r['depth']!='갈림']
W(f"- 채점기 2회 깊이 같은 문항 {len(S)}/{len(R)}")
d3=sum(r['depth']==r['wd'] for r in S); d2=sum(two(r['depth'])==two(r['wd']) for r in S)
W(f"- 깊이 3단 일치(2회 같은 문항 중): {d3}/{len(S)} = {d3/len(S):.1%}")
W(f"- 깊이 두 갈래(깊음+중간 / 얕음) 일치: {d2}/{len(S)} = {d2/len(S):.1%}")
Sc=[r for r in R if r['cat']!='갈림']; c=sum(r['cat']==r['wc'] for r in Sc)
W(f"- 범주 일치(2회 같은 문항 {len(Sc)}개 중): {c}/{len(Sc)} = {c/len(Sc):.1%}")
rr=[(x['a']['depth'],x['b']['depth']) for x in R]; W(f"- 두 회차끼리 깊이 일치: {sum(a==b for a,b in rr)}/{len(R)} = {sum(a==b for a,b in rr)/len(R):.1%}; 두 갈래 기준 {sum(two(a)==two(b) for a,b in rr)}/{len(R)}; 범주 {sum(x['a']['category']==x['b']['category'] for x in R)}/{len(R)}")
def stat(key,label):
    W(f'\n{label}\n'); W('| 깊이 | 문항 수(점수 있는 수) | 평균 | 최소 | 최대 |'); W('|---|---|---|---|---|')
    g={}
    for r in rows:
        d=r[key]
        if d in('갈림','따로','측정불가'): continue
        g.setdefault(d,[]).append(r['score'])
    for d in('깊음','중간','얕음'):
        v=[x for x in g.get(d,[]) if x is not None]
        W(f"| {d} | {len(g.get(d,[]))}({len(v)}) | {mean(v):.3f} | {min(v):.3f} | {max(v):.3f} |" if v else f"| {d} | {len(g.get(d,[]))}(0) | - | - | - |")
    hi=[x for d in('깊음','중간') for x in g.get(d,[]) if x is not None]; lo=[x for x in g.get('얕음',[]) if x is not None]
    diff=mean(hi)-mean(lo); ov=sum(1 for x in hi if x<=max(lo))+sum(1 for x in lo if x>=min(hi))
    W(f"\n- 깊음+중간 평균 {mean(hi):.3f} − 얕음 평균 {mean(lo):.3f} = **{diff:+.3f}**; 두 묶음 범위 겹침 문항 수 {ov}(깊음+중간 중 얕음 최대 {max(lo):.3f} 이하 {sum(1 for x in hi if x<=max(lo))}, 얕음 중 깊음+중간 최소 {min(hi):.3f} 이상 {sum(1 for x in lo if x>=min(hi))})")
    return diff
diff=stat('depth','## c. 깊이별 점수 (채점기 깊이 기준, 갈림 제외)')
W(f"- 갈림 문항 {sum(r['depth']=='갈림' for r in rows)}개: "+', '.join(r['key'] for r in rows if r['depth']=='갈림'))
stat('wd','## d. 깊이별 점수 (웹 깊이 기준, 대조용)')
W('\n## e. 웹과 채점기가 다른 문항\n'); W('| 키 | 점수 | 웹 | 채점기 r1 | 채점기 r2 | 채점기 hardest |'); W('|---|---|---|---|---|---|')
n=0
for r in rows:
    if r['wd']=='따로' or r['depth']=='측정불가': continue
    if r['depth']=='갈림' or r['depth']!=r['wd']:
        n+=1; W(f"| {r['key']} | {r['score'] if r['score'] is not None else '없음'} | {r['wc']}/{r['wd']} | {f(r['a'])} | {f(r['b'])} | r1: {r['a']['hardest']} / r2: {r['b']['hardest']} |")
W(f'\n- 3단 기준 다른 문항(갈림 포함) {n}개')
W('\n## f. 판정\n')
p2=d2/len(S)
v='깊이 판정 확인됨(순환 아님)' if p2>=.8 and diff>=.5 else ('깊이 판정 재현 안 됨' if p2<.65 or diff<.3 else '부분 확인')
W(f'- 두 갈래 일치 {p2:.1%}, 점수 차이 {diff:+.3f} → **{v}**')
cc=[r for r in rows if r['depth'] in('깊음','중간') and r['a']['category']=='C' and r['b']['category']=='C']
W(f"- 채점기가 깊음·중간으로 본 문항 중 범주 C가 2회 모두 나온 문항: {len(cc)}개"+(' → **새 범주 필요 없음 재현**' if not cc else ': '+', '.join(f"{r['key']}({r['depth']})" for r in cc)))
W('\n## g. 분야(Q6) 분포\n'); W(str(dict(collections.Counter(r['a']['field'] for r in rows))))
open(C+'aggregate-out.md','w',encoding='utf8').write('\n'.join(O)+'\n'); print('\n'.join(O))
