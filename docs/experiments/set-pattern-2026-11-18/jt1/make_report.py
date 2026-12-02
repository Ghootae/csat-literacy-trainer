# jt1 보고용 계산(측정만): 점수 비교, 점검 표, 길이 편향, usage, 점검 비용 측정, 읽기 파일. 실행: python3 make_report.py → stats.md, ../READ-jt1-ghootae.md, KEY-read.md
import json,re,os,sys,glob,random,collections
JT=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,JT); import check
from check import load,parts,count
SC={'수능 같음':2,'중':1,'수능 아님':0}; mean=lambda x:sum(x)/len(x)
def scores(R):
    K=json.load(open(JT+f'r{R}/KEY.json')); out={}
    for k in K:
        rs=[]
        for run in (1,2):
            for i in range(1,5):
                t=open(JT+f"r{R}/{k['folder']}/REPORT-eval-r{run}-{i}.md",encoding='utf8').read(); b=json.loads(re.findall(r'```json\s*(.*?)```',t,re.S)[-1])[0]; rs.append(b)
        out[k['key']]=dict(m=mean([SC[r['grade']] for r in rs]),rs=rs,chars=k['chars'],folder=k['folder'])
    return out
S1,S2=scores(1),scores(2); O=[];W=O.append
W('# jt1 계산 결과 (자동 생성, 측정만)\n')
W('## 1. 1회차 → 2회차 점수\n'); W('| 문항 | 1회차(생성) | 2회차(최종) | 변화 |'); W('|---|---|---|---|')
for n in (1,2,3,4):
    W(f'| C{n} (CGEN→CFIN) | {S1[f"CGEN{n}"]["m"]:.3f} | {S2[f"CFIN{n}"]["m"]:.3f} | {S2[f"CFIN{n}"]["m"]-S1[f"CGEN{n}"]["m"]:+.3f} |')
for n in (1,2,3,4):
    W(f'| N{n} (NGEN→NFIN) | {S1[f"NGEN{n}"]["m"]:.3f} | {S2[f"NFIN{n}"]["m"]:.3f} | {S2[f"NFIN{n}"]["m"]-S1[f"NGEN{n}"]["m"]:+.3f} |')
for k in ('K-top-gongsi12','K-top-noja16'): W(f'| {k} | {S1[k]["m"]:.3f} | {S2[k]["m"]:.3f} | {S2[k]["m"]-S1[k]["m"]:+.3f} ({"채점기 흔들림" if abs(S2[k]["m"]-S1[k]["m"])>0.5 else "흔들림 없음"}) |')
d={n:S2[f'NFIN{n}']['m']-S2[f'CFIN{n}']['m'] for n in (1,2,3,4)}
W('\n## 2. 점수 비교 (NFIN − CFIN, 2회차)\n'); W('- 주제별: '+', '.join(f'T{n} {d[n]:+.3f}' for n in d)); m=mean(list(d.values())); mg=mean([d[1],d[2]]); mn=mean([d[3],d[4]])
lab=lambda x:'새 규칙 점수 높음' if x>=0.25 else ('새 규칙 점수 낮음' if x<=-0.25 else '점수 비슷')
W(f'- 평균 {m:+.3f} → **{lab(m)}** / 공시 {mg:+.3f} → {lab(mg)} / 노자 {mn:+.3f} → {lab(mn)}')
W('\n## 3. 문항별 판정(2회차, G = 같은 회차 원본)\n')
for n in (1,2,3,4):
    for pf in ('CFIN','NFIN'):
        k=f'{pf}{n}'; G=S2['K-top-gongsi12' if n<3 else 'K-top-noja16']['m']; rs=S2[k]['rs']; no=sum(r['grade']=='수능 아님' for r in rs); ok=sum(r['answer']=='⑤' for r in rs); m_=S2[k]['m']
        v='미달(바닥)' if (no>=4 or ok<4) else ('원본 수준' if m_>=1.5 and G-m_<=0.4 else ('경계 위' if m_>1.25 else '기준 아래'))
        W(f"- {k}: {m_:.3f}, 수능 아님 {no}/8, 정답 일치 {ok}/8, ㉳ {sum('㉳' in (r.get('defects') or []) for r in rs)}/8 → {v}")
W('\n## 4. 점검 비교 (최종판 8개, 다섯 가지)\n'); W('| 최종판 | R1 경고선 안(글자·문장·인물) | 독립 풀이 정답 하나 | R6 경고 없음 | 다른 길 후보 없음(애매 있으면 표시) | 이유 없는 행동 없음 | 모두 지킴 |'); W('|---|---|---|---|---|---|---|')
tot=collections.defaultdict(int); chk={}
for pf in ('CFIN','NFIN'):
    for n in (1,2,3,4):
        k=f'{pf}{n}'; c=json.load(open(JT+f'checks/{k}.json',encoding='utf8')); chk[k]=c; a=c['a_size']; w=a['경고']
        r1=not (w['글자'] or w['문장'] or w['인물'] is True); ci=c['c_independent']; one=ci['verdict']=='정답 하나'; r6=not ci['R6경고']
        d_=c['d_deletion']; dd=[x for x in d_ if x.get('표시')] if isinstance(d_,list) else None
        nod=(not any(x['표시']=='다른 길 후보' for x in dd)) if dd is not None else None; amb=sum(1 for x in (dd or []) if x['표시']=='애매')
        e=c['e_noreason']['이유없는행동']; noe=(e is False)
        allok=all([r1,one,r6,nod is True,noe])
        W(f"| {k} | {'예' if r1 else '아니오'} ({a['chars']}/{a['cap']['chars']}자, {a['sentences']}/{a['cap']['sentences']}문장, {len(a['actors'])}/{a['cap']['actors']}명) | {'예' if one else '아니오('+ci['verdict']+')'} | {'예' if r6 else '아니오'} | {('예' if nod else '아니오') if nod is not None else '건너뜀'}{' (애매 %d)'%amb if amb else ''} | {'예' if noe else '아니오'} | {'예' if allok else '아니오'} |")
        for key,v in (('R1',r1),('독립풀이',one),('R6',r6),('다른길',nod is True),('이유',noe),('모두',allok)): tot[(pf,key)]+=bool(v)
W('\n집계(지킨 판 수, 4판 중): '+' / '.join(f"{key}: C {tot[('CFIN',key)]}·N {tot[('NFIN',key)]}" for key in ('R1','독립풀이','R6','다른길','이유','모두')))
W('\n점검 세부(경고가 뜬 것의 원문은 checks/<이름>-warn.json): NFIN 의 `## 점검` JSON 은 고치기 프롬프트("4단계와 같은 JSON")를 모델이 따르지 못해 4/4 형식 실패(칸 빠짐). 그래서 NFIN 의 (b) 형식 점검은 하지 못했고, (d) 구절은 NGEN keyEvidence 중 NFIN 〈보기〉에 글자 그대로 남은 것으로 정했다.')
W('\n## 5. 길이 편향 (2회차 10문항, 〈보기〉 글자 수 vs 점수, 스피어만)\n')
def ranks(x):
    s=sorted(range(len(x)),key=lambda i:x[i]); r=[0]*len(x); i=0
    while i<len(s):
        j=i
        while j+1<len(s) and x[s[j+1]]==x[s[i]]: j+=1
        for q in range(i,j+1): r[s[q]]=(i+j)/2+1
        i=j+1
    return r
items=list(S2); bl={}
for k in items:
    if k.startswith('K-top-gongsi'): bl[k]=315
    elif k.startswith('K-top-noja'): bl[k]=294
    else: bl[k]=count(parts(load(k)['Q'])[1])[0]
xs=[bl[k] for k in items]; ys=[S2[k]['m'] for k in items]; rx,ry=ranks(xs),ranks(ys); mx,my=mean(rx),mean(ry)
rho=sum((a-mx)*(b-my) for a,b in zip(rx,ry))/ (sum((a-mx)**2 for a in rx)*sum((b-my)**2 for b in ry))**.5
W('| 문항 | 〈보기〉 글자 | 점수 |'); W('|---|---|---|')
for k in items: W(f'| {k} | {bl[k]} | {S2[k]["m"]:.3f} |')
W(f'\n스피어만 ρ = {rho:+.3f} → **{"채점기 길이 편향 보임(관찰, 원인 판정 아님)" if rho>=0.4 else "길이 편향 뚜렷하지 않음"}** (원본 둘 포함 10문항. 원본 둘을 빼고 8문항만: {None})')
# 8문항
it8=[k for k in items if not k.startswith('K-top')]; rx,ry=ranks([bl[k] for k in it8]),ranks([S2[k]['m'] for k in it8]); mx,my=mean(rx),mean(ry)
rho8=sum((a-mx)*(b-my) for a,b in zip(rx,ry))/ (sum((a-mx)**2 for a in rx)*sum((b-my)**2 for b in ry))**.5; W(f'원본 뺀 8문항 ρ = {rho8:+.3f}')
# usage
W('\n## 6. 유료 호출 usage (gpt-6.2-sol, high)\n'); W('| 절차 | 호출 수 | 입력 토큰 | 출력 토큰(추론 포함) | 추론 토큰 |'); W('|---|---|---|---|---|')
groups={'주제 고르기':['topics'],'지금 절차 생성(C1~C4)':[f'C{n}/gen' for n in range(1,5)],'지금 절차 고치기':[f'C{n}/fix' for n in range(1,5)],'지금 절차 줄이기':[f'C{n}/trim' for n in range(1,5)],'새 규칙 함께 생성(N1~N4)':[f'N{n}/gen' for n in range(1,5)],'새 규칙 고치기':[f'N{n}/fix' for n in range(1,5)]}
T=[0,0,0,0]
for g,ds in groups.items():
    c=i_=o=r=0
    for d in ds:
        f=JT+d+'/usage.json'
        if os.path.exists(f):
            for e in json.load(open(f)): u=e['usage']; c+=1; i_+=u['input_tokens']; o+=u['output_tokens']; r+=u.get('output_tokens_details',{}).get('reasoning_tokens',0)
    W(f'| {g} | {c} | {i_:,} | {o:,} | {r:,} |'); T=[T[0]+c,T[1]+i_,T[2]+o,T[3]+r]
W(f'| **합계** | **{T[0]}** | **{T[1]:,}** | **{T[2]:,}** | **{T[3]:,}** |')
W(f'\n호출당 평균 {(T[1]+T[2])/T[0]:,.0f} 토큰(loop1·short1 10호출 평균 10,364). 단가 기록이 없어 금액으로 환산하지 못함. 지시문의 호출당 $0.15~0.25 를 곱한 추정은 {T[0]} × → ${T[0]*0.15:.1f}~${T[0]*0.25:.1f} (상한 $7 안). 형식 실패·멈춤: 형식 실패 0(첫 호출 기준 통과), 새 규칙 고치기 `## 점검` JSON 칸 4/4 못 따름, 중간 멈춤 없음(codex 429 로 두 번 쉼, 유료 API 아님).')
# 점검 비용 측정
W('\n## 7. 점검 비용 측정 (codex 실행 글자 수, 점검 12판 중 이번 실행 분)\n')
cin=collections.defaultdict(list); cout=collections.defaultdict(list)
for k in list(chk)+['NGEN1','NGEN2','NGEN3','NGEN4']:
    c=chk[k] if k in chk else json.load(open(JT+f'checks/{k}.json',encoding='utf8')); it=load(k); st,bg,ch=parts(it['Q']); base=len(check.problem(it['P'],st,bg,ch))
    for r in c['c_independent']['runs']: cin['(c) 독립 풀이'].append(base+330); cout['(c) 독립 풀이'].append(len(r['raw'] or ''))
    if isinstance(c['d_deletion'],list):
        for x in c['d_deletion']:
            for r in x.get('runs',[]): cin['(d) 근거 지우기'].append(base-len(x['span'])+len(ch[0])*0+170); cout['(d) 근거 지우기'].append(len(r['raw'] or ''))
    for r in c['e_noreason']['runs']: cin['(e) 이유 없는 행동'].append(sum(len(b) for b in bg)+190); cout['(e) 이유 없는 행동'].append(len(r['raw'] or ''))
W('| 점검 | codex 실행 수 | 입력 글자 평균(풀이지+질문) | 출력 글자 평균 | 이번 실행 합계 입력 | 합계 출력 |'); W('|---|---|---|---|---|---|')
for k in cin: W(f'| {k} | {len(cin[k])} | {mean(cin[k]):,.0f} | {mean(cout[k]):,.0f} | {sum(cin[k]):,} | {sum(cout[k]):,} |')
W('\n쌍둥이 하나당(한 판의 (c) 2회 + (d) 구절×2회 + (e) 2회): 이번 실행 기준 평균 codex 실행 수 = %.1f회, 종류별 1회만 돌릴 때 = 3회. 요금: 생성에 쓴 모델(gpt-6.2-sol)·저가 모델 모두 단가 기록이 .env·기존 usage 기록에 없어 **요금 미확인**(토큰 수는 codex 로그에 없어 글자 수만 잼).'%(sum(len(v) for v in cin.values())/12))
W('\n## 8. 생성기가 낸 정답·경쟁 선지, 점검 칸의 실제 법·학설 문장(사실 확인 목록 원료)\n')
for pf,fn in (('CGEN','C{n}/gen/call2-response.md'),('NGEN','N{n}/gen/gen-response.md')):
    for n in (1,2,3,4):
        t=open(JT+fn.format(n=n),encoding='utf8').read(); cs=check.S(t,'경쟁 선지',r'(?=\n## |$)') or ''; cs=' '.join(cs.split())[:400]; an=check.S(t,'정답')[:1]
        W(f"- {pf}{n}: 정답 {an}, 경쟁 선지: {cs}")
open(JT+'stats.md','w',encoding='utf8').write('\n'.join(O)+'\n')
# 읽기 파일
def render(k,label):
    it=load(k); st,bg,ch=parts(it['Q']); body='\n'.join('> '+x if x else '>' for x in bg)
    return f"#### {label}\n\n**지문**\n\n{it['P'].replace('**','')}\n\n**문항**\n\n{st.replace('**','')}\n\n> 〈보기〉\n>\n{body}\n\n"+'  \n'.join(c.replace('**','') for c in ch)+'\n'
def orig(path,key):
    t=open(path,encoding='utf8').read(); P=re.search(r'## 지문\s*\n([\s\S]*?)\n## 문항',t).group(1).strip(); P=re.sub(r'^\[\d+문단\] ','',P,flags=re.M); Q=t.split('## 문항')[1].split('정답:')[0].strip().replace('**','').replace(' [3점]','')
    Q=re.sub(r'^\[문항 1\] ','',Q,flags=re.M); return f"### {key}\n\n**지문**\n\n{P}\n\n**문항**\n\n{Q}\n"
SP=JT+'../'
random.seed(20261452); keyl=['# KEY-read (jt1 읽기 묶음 가/나 배정, 점수·점검 결과 보기 전에는 열지 말 것)\n']; R=['# jt1 읽기용 묶음 (블라인드, Ghootae)\n','같은 주제의 두 판이 "가", "나"로 섞여 있습니다. 어느 쪽이 나은지 먼저 고르고, 그 다음에 KEY 파일을 여세요. 점수·점검 결과·절차 이름은 이 파일에 없습니다. 맨 앞은 원본 기출입니다.\n','## 원본 기출\n',orig(SP+'loop1/ORIG.md','공시 12번 원본'),orig(SP+'noja1/ORIG.md','노자 16번 원본')]
for n in (1,2,3,4):
    pair=[f'CFIN{n}',f'NFIN{n}']; random.shuffle(pair); R.append(f'\n## 주제 {n}\n'); R.append(render(pair[0],'가')); R.append(render(pair[1],'나')); R.append('더 나은 쪽: (가 / 나 / 비슷함), 이유 한 줄:\n'); keyl.append(f'- 주제 {n}: 가 = {pair[0]}, 나 = {pair[1]}')
open(SP+'READ-jt1-ghootae.md','w',encoding='utf8').write('\n'.join(R)); open(JT+'KEY-read.md','w',encoding='utf8').write('\n'.join(keyl)+'\n'); print('\n'.join(O))
