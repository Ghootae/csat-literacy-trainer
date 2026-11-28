# s2: s1/build_sets.py 복사. 지문 표시를 굵은 글씨(㉠**구절**, ⓐ**낱말**)로 바꾸고 세트 C-old(s1 그대로)·C-a·C-b(1번만 후보)를 추가. 아래는 s1 원문 주석.
# s1 세트 조립 + 기계 검사 (비용 0원, API 없음). CLI-s1-first-sets.md 1·2단계. 실행(저장소 루트): python3 docs/experiments/set-pattern-2026-11-18/s1/build_sets.py [T=...,C=...]
# 문항 글(발문·〈보기〉·선지)은 바꾸지 않는다. 바꾸는 것은 지문 표시(㉠㉡ⓐ)와 세트 안 문항 번호, 3번 발문 끝 [3점]뿐.
import json, os, re, sys, difflib, itertools
HERE=os.path.dirname(os.path.abspath(__file__)); SP=os.path.abspath(HERE+'/..')+'/'; ROOT=os.path.abspath(HERE+'/../../../..')+'/'
EI=ROOT+'docs/experiments/easy-items-2026-11-27/'; V5=ROOT+'docs/experiments/deep-item-v5-2026-11-18/'
CIRC='①②③④⑤'
# 세트 구성: (지문 id, 지문 폴더, 1번 일치, 2번 밑줄, 3번 〈보기〉(pid,mode,ver,정답), 4번 어휘, 번호별 기대 정답)
# 짝 판(걸림 때 바꿔 끼움): 일치 pos, 밑줄 pos/neg
SETS={
 'T':dict(pid='gen31-T1-1',match='match-c/gen/T-neg',ul='ul-c/gen/T-neg',bogi=('gen31-T1-1','B','V2'),vocab='vocab-c/gen/T-A',expect=[3,5,2,5]),
 'C-old':dict(pid='gen32-T3-2',match='match-c/gen/C-neg',ul='ul-d/gen/C-pos',bogi=('gen32-T3-2','B','V1'),vocab='vocab-c/gen/C-A',expect=[5,3,4,2]),
 'C-a':dict(pid='gen32-T3-2',match='../set-pattern-2026-11-18/s2/gen/C1a',ul='ul-d/gen/C-pos',bogi=('gen32-T3-2','B','V1'),vocab='vocab-c/gen/C-A',expect=[5,3,4,2]),
 'C-b':dict(pid='gen32-T3-2',match='../set-pattern-2026-11-18/s2/gen/C1b',ul='ul-d/gen/C-pos',bogi=('gen32-T3-2','B','V1'),vocab='vocab-c/gen/C-A',expect=[5,3,4,2]),
}
OVR=dict(a.split('=') for a in sys.argv[1:])  # 예: T=match-c/gen/T-pos (걸림 때 바꿔 끼움은 match:T=... 로)
def load(rel): return json.load(open(EI+rel+'/item.json'))
def final_bogi(pid,mode,ver):
    d=f'{V5}out-o5/{pid}-{mode}/'
    for rel in ('leakfix/items-leakfix.json','repair/items-final.json','items.json'):
        if os.path.exists(d+rel):
            xs=[x for x in json.load(open(d+rel))['items'] if x['version']==ver]
            if xs: return xs[0], d+rel
def choice_lines(ch): return [f"{CIRC[c['n']-1]} {c['text']}" for c in ch]
def mark_passage(p,uls,vocs):
    # 굵은 글씨 = 밑줄·표시 범위. 밑줄: 기호+**구절**, 어휘: 기호+**낱말**. pos 는 검사용 (기호, 시작) 목록.
    ins=[]; pos=[]
    for t in uls:
        i=p.find(t['text']); ins.append((i,t['mark']+'**')); ins.append((i+len(t['text']),'**')); pos.append((i,t['mark']))
    for t in vocs:
        i=p.find(t['text'])+t['text'].find(t['word']); ins.append((i,t['mark']+'**')); ins.append((i+len(t['word']),'**')); pos.append((i,t['mark']))
    q=p
    for i,m in sorted(ins,key=lambda x:(-x[0],x[1]!='**')): q=q[:i]+m+q[i:]
    return q,pos
def sents(p): return [s.strip() for s in re.split(r'(?<=[.?!])\s+',re.sub(r'\[\d+문단\]','',p)) if s.strip()]
def build(key,sel=None):
    S=SETS[key]; sel=sel or {}
    P=open(V5+f"passages/{S['pid']}/passage.txt",encoding='utf8').read().strip()
    m=load(sel.get('match',S['match'])); u=load(sel.get('ul',S['ul'])); v=load(S['vocab']); b,bsrc=final_bogi(*S['bogi'])
    marked,pos=mark_passage(P,u['targets'],v['targets'])
    items=[]
    items.append(dict(n=1,kind='내용 일치',stem=m['stem'],choices=choice_lines(m['choices']),answer=m['answer'],src=sel.get('match',S['match']),raw=m))
    items.append(dict(n=2,kind='밑줄',stem=u['stem'],choices=choice_lines(u['choices']),answer=u['answer'],src=sel.get('ul',S['ul']),raw=u))
    items.append(dict(n=3,kind='〈보기〉',stem=b['stem'].rstrip()+' [3점]',stem_orig=b['stem'],bogi=b['bogi'],choices=list(b['choices']),answer=b['answer'],src=bsrc,raw=b))
    items.append(dict(n=4,kind='어휘',stem=v['stem'],choices=choice_lines(v['choices']),answer=v['answer'],src=S['vocab'],raw=v))
    return dict(key=key,passage_plain=P,passage=marked,uls=u['targets'],vocs=v['targets'],items=items,sel=sel)
def render(st):
    out=['# 지문\n','## 지문',st['passage'],'\n## 문항']
    for it in st['items']:
        blk=f"**[문항 {it['n']}]** {it['stem']}\n\n"
        if it.get('bogi'): blk+="> 〈보기〉\n>\n"+'\n'.join('> '+l if l.strip() else '>' for l in it['bogi'].split('\n'))+'\n\n'
        blk+='  \n'.join(it['choices'])+'  \n\n---\n'
        out.append(blk)
    return '\n'.join(out)
def checks(st):
    R=[]; P=st['passage_plain']; items=st['items']
    # (가) 표시 유일
    ok=True; det=[]
    for t in st['uls']+st['vocs']:
        n=P.count(t['text']); det.append(f"{t['mark']} '{t['text'][:24]}…' {n}회"); ok&=(n==1)
        if 'word' in t and t['word'] not in t['text']: ok=False; det.append(f"{t['mark']} word '{t['word']}' 구절 밖")
    R.append(('(가) 표시 유일','통과' if ok else '걸림','; '.join(det)))
    # (나) 겹침
    rng=[]
    for t in st['uls']: i=P.find(t['text']); rng.append((t['mark'],i,i+len(t['text'])))
    for t in st['vocs']: i=P.find(t['text']); rng.append((t['mark'],i,i+len(t['text'])))
    ov=[];same=[]
    ss=[(P.find(s),P.find(s)+len(s)) for s in sents(P)]
    for (a,a0,a1),(b,b0,b1) in itertools.combinations(rng,2):
        if a0<b1 and b0<a1: ov.append(f'{a}{b}')
        sa=[k for k,(x,y) in enumerate(ss) if x<=a0<y]; sb=[k for k,(x,y) in enumerate(ss) if x<=b0<y]
        if sa and sa==sb: same.append(f'{a}·{b}')
    R.append(('(나) 표시 겹침 없음','걸림' if ov else '통과',f"글자 범위 겹침 {ov or '없음'}; 같은 문장: {same or '없음'}"+(' (기록만)' if same else '')+'; 범위 '+', '.join(f'{m}[{a}-{b}]' for m,a,b in rng)))
    # (다) 기호 충돌
    pm=set(re.findall('[㉠-㉻ⓐ-ⓩ]',''.join(t['mark'] for t in st['uls']+st['vocs'])))
    it3=items[2]; txt3=it3['stem_orig']+it3['bogi']+''.join(it3['choices'])
    s3=set(re.findall('[㉠-㉻ⓐ-ⓩ]',txt3)); inP=set(re.findall('[㉠-㉻ⓐ-ⓩ]',P))
    cf=(pm&s3)|(pm&inP)
    R.append(('(다) 기호 충돌 없음','걸림' if cf else '통과',f"지문 표시 {''.join(sorted(pm))}; 〈보기〉 문항 기호 {''.join(sorted(s3)) or '없음'}; 원 지문에 이미 있는 기호 {''.join(sorted(inP)) or '없음'}; 겹침 {''.join(sorted(cf)) or '없음'}"))
    # (라) 정답 번호
    ans=[it['answer'] for it in items]; mx=max(ans.count(a) for a in set(ans))
    R.append(('(라) 정답 번호','걸림' if mx>=3 else '통과',f"정답 {ans}, 같은 번호 최대 {mx}개"))
    # (마) 같은 내용 반복
    def ev(it):
        r=it['raw']
        if it['n'] in (1,2):
            c=[x for x in r['choices'] if x['n']==it['answer']][0]; return set(s.strip() for s in c['evidence'].split(' / ') if s.strip())
        if it['n']==3:
            ai=r['intent'][it['answer']-1] if isinstance(r.get('intent'),list) else ''
            toks=set(w for w in re.findall(r'[가-힣A-Za-z0-9]{3,}',ai))
            sc=sorted(((len(toks&set(re.findall(r'[가-힣A-Za-z0-9]{3,}',s))),s) for s in sents(P)),reverse=True)[:2]
            return set(s for n,s in sc if n>=3)
        return set()
    EV={it['n']:ev(it) for it in items}
    bad=[];rec=[]
    for a,b in itertools.combinations(items,2):
        inter=EV[a['n']]&EV[b['n']]
        if inter: bad.append(f"{a['n']}-{b['n']}번 정답 근거 문장 공통: {list(inter)[0][:40]}…")
        best=0;bp=None
        for x in a['choices']:
            for y in b['choices']:
                r=difflib.SequenceMatcher(None,re.sub('^[①-⑤] ','',x),re.sub('^[①-⑤] ','',y)).ratio()
                if r>best: best=r;bp=(x[:20],y[:20])
        if best>=0.6: rec.append(f"{a['n']}-{b['n']}번 선지 글자 겹침 {best:.2f}({bp[0]}… / {bp[1]}…)")
    R.append(('(마) 같은 내용 반복','걸림' if bad else '통과',('근거 문장 공통: '+'; '.join(bad) if bad else '정답 근거 문장 공통 없음(3번 근거는 정답 해설과 지문 문장의 낱말 겹침으로 근사)')+'; 선지 글자 겹침 0.6↑ 기록: '+('; '.join(rec) or '없음')))
    # (바) 〈보기〉 답 노출: 3번 〈보기〉 고유 기호·이름·낱말(지문에 없는 낱말의 어간)이 1·2·4번 참 선지에 들어 있는가. 조사·어미는 떼고 어간으로 비교.
    bogi=it3['bogi']
    syms=set(re.findall('[㉮-㉻]',bogi+''.join(it3['choices'])))
    PART=re.compile(r'(에게서|에서는|에서도|으로는|으로|에서|에게|까지만|까지|뿐이다|이라고|이다|한도인|이|가|은|는|을|를|의|에|와|과|로|도|만|께서|부터)$')
    stems=set()
    for w in re.findall(r'[가-힣A-Za-z0-9]+',bogi):
        w2=PART.sub('',w) if len(w)>=2 else w
        if len(w2)>=2 and re.fullmatch(r'[가-힣]+',w2) and w2 not in P: stems.add(w2)
    names=set(re.findall(r'(?<![가-힣])(갑|을|병|정)(?=은|는|이|가|의|에게|과|와|도|\s|,|\.)',bogi))
    tokens=syms|stems
    def has(tk,text): return tk in text
    hits=[]
    for it in items:
        if it['n']==3: continue
        for c in it['raw']['choices']:
            if c.get('truth')!='맞음': continue
            for tk in tokens:
                if has(tk,c['text']): hits.append(f"{it['n']}번 {CIRC[c['n']-1]} '{tk}': {c['text'][:36]}…")
            for nm in names:
                if re.search(r'(?<![가-힣])'+nm+r'(?=은|는|이|가|의|에게|과|와|도|\s|,|\.)',c['text']): hits.append(f"{it['n']}번 {CIRC[c['n']-1]} 이름 '{nm}': {c['text'][:36]}…")
    R.append(('(바) 〈보기〉 답 노출','걸림' if hits else '통과',f"〈보기〉 고유 기호 {''.join(sorted(syms)) or '없음'}, 이름 {sorted(names) or '없음'}, 지문에 없는 낱말 어간 {len(stems)}개({', '.join(sorted(stems)[:30])}…); 1·2·4번 참 선지에서 발견: {hits or '없음'}"))
    return R
if __name__=='__main__':
    sel={}
    for k in SETS:
        for kind in ('match','ul'):
            v=OVR.get(f'{kind}:{k}')
            if v: sel.setdefault(k,{})[kind]=v
    allr={}; sj={}
    for k in SETS:
        st=build(k,sel.get(k)); open(HERE+f'/set-{k}.md','w',encoding='utf8').write(render(st))
        R=checks(st); allr[k]=R
        sj[k]=dict(pid=SETS[k]['pid'],items=[{kk:vv for kk,vv in it.items() if kk not in ('raw','choices_raw')} for it in st['items']],marks=[(t['mark'],t['text']) for t in st['uls']+st['vocs']])
    json.dump(sj,open(HERE+'/sets.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
    L=['# s2 기계 검사 결과 (build_sets.py)\n']
    for k,R in allr.items():
        L.append(f"## 세트 {k} ({SETS[k]['pid']})\n"); L.append('| 항목 | 결과 | 근거 |'); L.append('|---|---|---|')
        for n,r,d in R: L.append(f'| {n} | **{r}** | {d} |')
        L.append('')
    open(HERE+'/check.md','w',encoding='utf8').write('\n'.join(L)+'\n'); print('\n'.join(L))
