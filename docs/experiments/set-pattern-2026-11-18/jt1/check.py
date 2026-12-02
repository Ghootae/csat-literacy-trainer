# jt1 자동 점검(R1~R6, 경고만, 아무것도 막지 않음). 사용: python3 check.py NGEN1 NGEN2 ...  → checks/<이름>.json
# 이름: NGENn=N<n>/gen, NFINn=N<n>/fix, CGENn=C<n>/gen, CFINn=C<n>/trim(없으면 fix). (c) 독립 풀이 2회, (d) 근거 지우기(구절마다 2회, 최대 3구절), (e) 이유 없는 행동 2회 = codex gpt-6.1-sol(429 면 3번까지 다시).
import json,re,os,sys,subprocess,tempfile,shutil,concurrent.futures as cf
JT=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,JT); from size import bogi_of,count
CAP={'g':(378,7,4),'n':(352,5,1)}
def S(t,h,end=r'(?=\n## |$)'):
    m=re.search(r'## '+h+r'\s*\n([\s\S]*?)'+end,t); return m.group(1).strip().replace('**','') if m else None
def load(name):
    k=name[0]; n=int(name[-1]); pref='N' if k=='N' else 'C'; fin='FIN' in name
    if pref=='N':
        D=JT+f'N{n}/'+('fix/fix-response.md' if fin else 'gen/gen-response.md'); t=open(D,encoding='utf8').read()
        P=S(t,'지문'); Q=S(t,'문항',r'(?=\n## )'); ans=_ans(S(t,'정답')); chk=re.findall(r'```json\s*(.*?)```',t,re.S); chk=json.loads(chk[-1]) if chk else None
        if chk is not None and 'bogiFacts' not in chk: chk=None  # 고치기가 점검 JSON 형식을 못 따른 판(4/4): 형식 실패로 따로 적는다
        return dict(P=P,Q=Q,ans=ans,chk=chk,fam='n' if n>=3 else 'g',raw=t,comp=None)
    if fin:
        fx=open(JT+f'C{n}/fix/fix-response.md',encoding='utf8').read(); P=S(fx,'지문'); Q=S(fx,'문항',r'(?=\n## )'); ans=_ans(S(fx,'정답')); comp=S(fx,'경쟁 선지',r'(?=\n## |$)')
        tp=JT+f'C{n}/trim/trim-response.md'
        if os.path.exists(tp):
            t=open(tp,encoding='utf8').read(); stem=[l for l in Q.split('\n') if l.strip()][0]
            bg=[x.strip() for x in S(t,'〈보기〉').split('\n')]; bg=[x[1:].strip() if x.startswith('>') else x for x in bg]; bg=[x for x in bg if x]
            Q=stem+'\n\n> 〈보기〉\n>\n'+'\n'.join('> '+x for x in bg)+'\n\n'+S(t,'선지').replace(' (수정)','').replace('(수정)',''); ans=S(t,'정답')
        return dict(P=P,Q=Q,ans=ans,chk=None,fam='n' if n>=3 else 'g',raw=fx,comp=comp)
    r=open(JT+f'C{n}/gen/call1-response.md',encoding='utf8').read(); q=open(JT+f'C{n}/gen/call2-response.md',encoding='utf8').read()
    return dict(P=S(r,'지문'),Q=S(q,'문항',r'(?=\n## )'),ans=S(q,'정답'),chk=None,fam='n' if n>=3 else 'g',raw=q,comp=S(q,'경쟁 선지',r'(?=\n## )'))
def _ans(x): return x.strip()[:1] if x else x
def parts(Q):
    L=Q.split('\n'); stem=[l for l in L if l.strip()][0].strip().replace(' [3점]',''); bog=[];on=False
    for l in L:
        if l.startswith('>'):
            on=True; x=l[2:] if l.startswith('> ') else ''; bog.append(x)
        elif on: break
    bog=[b for b in bog if b.strip() and b.strip()!='〈보기〉']; ch=[l.rstrip() for l in L if l[:1] in '①②③④⑤' and l[1:2]==' ']
    return stem,bog,ch
def problem(P,stem,bog,ch,drop=None):
    b='\n'.join('> '+x for x in bog); return f"# 지문\n\n{P}\n\n# 문항\n\n{stem}\n\n> 〈보기〉\n>\n{b}\n\n"+'  \n'.join(ch)+'\n'
LEAK=re.compile(r'GEN|FIN|설계도|쌍둥이|규칙|점검|사실-선지|생성기')
def codex(workdir,prompt,tag,files):
    """풀이지 폴더에 files 만 두고 codex 실행. 429 면 3번까지. 답 문자열 반환(실패 시 None)."""
    for a in range(3):
        T=tempfile.mkdtemp(prefix='jt1chk'); 
        for fn,tx in files.items(): open(T+'/'+fn,'w',encoding='utf8').write(tx)
        r=subprocess.run(f'cd {T} && codex exec -m gpt-6.1-sol -s read-only --skip-git-repo-check --ephemeral -C {T} -o {T}/answer.md -',shell=True,input=prompt,text=True,capture_output=True)
        p=T+'/answer.md'
        if os.path.exists(p) and os.path.getsize(p)>0: out=open(p,encoding='utf8').read(); shutil.rmtree(T,ignore_errors=True); return out
        shutil.rmtree(T,ignore_errors=True)
    return None
def jblock(t):
    try: return json.loads(re.findall(r'```json\s*(.*?)```',t,re.S)[-1])
    except Exception: return None
PC='작업 폴더의 PROBLEM.md 하나만 읽어. 다른 파일은 열지 말고 인터넷·API도 쓰지 마. 출처는 가렸어.\n'
def run_c(it,stem,bog,ch):
    pb=problem(it['P'],stem,bog,ch); assert not LEAK.search(pb),'출처 낱말'
    pr=PC+'''지문과 〈보기〉 문항이야. 선지마다 '적절', '부적절', '판정 불가' 중 하나와, 그렇게 판정한 근거 구절(지문·〈보기〉에서 그대로 인용)을 적어라. 이어서, 어느 한 선지의 판정이 다른 선지의 정오를 저절로 정하는 경우가 있으면 그 번호 쌍과 이유를 적어라. 지문·〈보기〉 없이 상식만으로 판정되는 선지가 있으면 적어라.
출력: 마지막에 ```json 블록 하나: {"options":[{"no":1,"verdict":"적절|부적절|판정 불가","evidence":"..."}],"dependentPairs":[{"pair":[1,2],"reason":"..."}],"commonSense":[번호...]}. 파일은 쓰지 말고 답으로만 내.'''
    with cf.ThreadPoolExecutor(2) as ex: outs=list(ex.map(lambda i:codex(None,pr,'c',{'PROBLEM.md':pb}),range(2)))
    ans=int('①②③④⑤'.index(it['ans'])+1); res=[]
    for o in outs:
        j=jblock(o) if o else None; res.append(dict(raw=o,json=j))
    bads=[[x['no'] for x in r['json']['options'] if x['verdict']=='부적절'] if r['json'] else None for r in res]
    one=all(b==[ans] for b in bads) if all(b is not None for b in bads) else None
    r6=any(r['json'] and any((ans in p['pair'] or p['pair'][0]==ans or p['pair'][1]==ans) for p in r['json'].get('dependentPairs',[])) for r in res)
    return dict(runs=res,badSets=bads,verdict='정답 하나' if one else ('정답 결함 의심' if one is False else '실행 실패'),R6경고=bool(r6),상식경고=[r['json'].get('commonSense') for r in res if r['json'] and r['json'].get('commonSense')]),pb
def run_d(it,stem,bog,ch,spans):
    ans=int('①②③④⑤'.index(it['ans'])+1); res=[]
    for sp in spans:
        body='\n'.join(bog); 
        if sp not in body: res.append(dict(span=sp,note='구절이 〈보기〉에 없음')); continue
        nb=body.replace(sp,'',1); nb=re.sub(r' {2,}',' ',nb); nbog=nb.split('\n')
        pb=f"# 지문\n\n{it['P']}\n\n# 문항\n\n{stem}\n\n> 〈보기〉\n>\n"+'\n'.join('> '+x for x in nbog)+'\n\n'+ch[ans-1]+'\n'
        pr=PC+'지문과 〈보기〉, 그리고 선지 한 개가 있어. 윗글과 〈보기〉만으로 이 선지가 적절한지 판단하라. 답은 \'적절\', \'부적절\', \'판단 불가\' 중 하나와 근거 구절(그대로 인용). 마지막에 ```json 블록 하나: {"verdict":"적절|부적절|판단 불가","evidence":"..."}. 파일은 쓰지 말고 답으로만 내.'
        with cf.ThreadPoolExecutor(2) as ex: outs=list(ex.map(lambda i:codex(None,pr,'d',{'PROBLEM.md':pb}),range(2)))
        js=[jblock(o) if o else None for o in outs]; nb_=sum(1 for j in js if j and j.get('verdict')=='부적절')
        res.append(dict(span=sp,editedSentence=[l for l in nbog if True][:0],부적절=nb_,runs=[dict(raw=o,json=j) for o,j in zip(outs,js)],표시='다른 길 후보' if nb_==2 else ('애매' if nb_==1 else '')))
    return res
def run_e(bog):
    pb='# 〈보기〉\n\n'+'\n\n'.join(bog)+'\n'
    pr=PC+'〈보기〉의 인물 행동 가운데, 문맥에서 그렇게 할 이유가 무리 없이 추론되지 않는 행동이 있으면 모두 적어라. 없으면 \'없음\'. 마지막에 ```json 블록 하나: {"actions":["행동 구절",...]} (없으면 빈 배열). 파일은 쓰지 말고 답으로만 내.'
    with cf.ThreadPoolExecutor(2) as ex: outs=list(ex.map(lambda i:codex(None,pr,'e',{'PROBLEM.md':pb}),range(2)))
    js=[jblock(o) if o else None for o in outs]
    return dict(runs=[dict(raw=o,json=j) for o,j in zip(outs,js)],이유없는행동=None if None in js else bool(js[0] and js[1] and set(js[0].get('actions',[]))&set(js[1].get('actions',[]))))
def main(name,skip_codex=False):
    it=load(name); stem,bog,ch=parts(it['Q']); chars,sents=count(bog); mc,ms,ma=CAP[it['fam']]
    actors=(it['chk'] or {}).get('actors') if it['chk'] else None
    man=JT+'checks/actors-manual.json'; mm=json.load(open(man)) if os.path.exists(man) else {}
    if name in mm: actors=mm[name]
    out=dict(name=name,a_size=dict(chars=chars,sentences=sents,actors=actors,cap=dict(chars=mc,sentences=ms,actors=ma),경고=dict(글자=chars>mc,문장=sents>ms,인물=(len(actors)>ma) if actors is not None else '미확인')))
    if it['chk']:
        c=it['chk']; body='\n'.join(bog); ids={f['id'] for f in c.get('bogiFacts',[])}; fb=[]
        spans_ok=[(f['id'],f['span'] in body) for f in c.get('bogiFacts',[])]
        used={u['fact'] for u in c.get('factUse',[])}; unused=[i for i in ids if i not in used and not any(f['id']==i and f.get('role') for f in c['bogiFacts'])]
        refs_bad=[u['fact'] for u in c.get('factUse',[]) if u['fact'] not in ids]; keys=[k['fact'] for k in c.get('keyEvidence',[])]
        center=max(((f['id'],len([1 for u in c.get('factUse',[]) if u['fact']==f['id'] for o in u['options']])) for f in c['bogiFacts']),key=lambda x:x[1],default=(None,0))
        out['b_format']=dict(칸빠짐=[k for k in ['bogiFacts','factUse','keyEvidence','otherRoutes','actorReasons','realClaims','actors'] if k not in c],span불일치=[i for i,ok in spans_ok if not ok],참조오류=refs_bad,쓰임도역할도없는사실=unused,중심사건사실_선지수=center,경고_중심사건_선지2미만=center[1]<2)
    out['f_realclaims']=(it['chk'] or {}).get('realClaims','생성기 칸 없음(지문에서 CLI 가 모음)')
    if not skip_codex:
        out['c_independent'],pb=run_c(it,stem,bog,ch)
        if out['c_independent']['verdict']=='정답 하나':
            spans=[]
            sp_file=JT+'checks/spans.json'; sm=json.load(open(sp_file)) if os.path.exists(sp_file) else {}
            if name in sm: spans=sm[name]
            elif it['chk']: 
                fm={f['id']:f['span'] for f in it['chk']['bogiFacts']}; spans=[fm[k['fact']] for k in it['chk']['keyEvidence'] if k['fact'] in fm][:3]
            out['d_deletion']=run_d(it,stem,bog,ch,spans) if spans else '구절 목록 없음(spans.json 에 적어야 함)'
        else: out['d_deletion']='(c)에서 정답 하나가 아니라 건너뜀'
        out['e_noreason']=run_e(bog)
    os.makedirs(JT+'checks',exist_ok=True); json.dump(out,open(JT+f'checks/{name}.json','w'),ensure_ascii=False,indent=1); print(name,'끝',out.get('c_independent',{}).get('verdict'))
if __name__=='__main__':
    with cf.ThreadPoolExecutor(2) as ex: list(ex.map(main,sys.argv[1:]))
