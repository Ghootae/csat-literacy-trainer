# jt1 (2026-12-02): short1/make_blind.py 복사, 문항 목록·폴더·seed 만 바꿈(ROUND=1: CGEN1~4·NGEN1~4·공시 원본·노자 원본 J01~J10 seed 20261450, ROUND=2: CFIN1~4·NFIN1~4·원본 둘 K01~K10 seed 20261451). 풀이지 머리말·CODEX-PROMPT·run_eval.sh 문안은 그대로. 아래는 short1 원문 주석.
# short1 (2026-12-01): loop1/make_blind.py 복사, 문항 목록만 바꿈(SHORT3~6 + FIX3~6 + 원본, 폴더 W01~W09, seed 20261422). 아래는 loop1 원문 주석.
# loop1 새 주제 둘 전 과정 단독 블라인드 (2026-12-01). fix1/make_blind.py 복사: 문항 목록만 바꿈, ROUND=1(GEN5·GEN6·원본, 폴더 P01~P03, seed 20261420)·ROUND=2(FIX5·FIX6·GEN5·GEN6·FIX3·FIX4·원본, 폴더 Q01~Q07, seed 20261421), fixq()에 base 인자 추가. 아래는 fix1 원문 주석.
# fix1 채점 이유로 고친 생성 쌍둥이 단독 블라인드 (2026-12-01). gen2/make_blind.py 복사: 문항 목록만 바꿈(FIX3·FIX4·GEN3·GEN4·K-top-gongsi12), fixq() 추가, 폴더 R01~R05, seed 20261419. 아래는 gen2 원문 주석.
# gen2 설계도 8번 넣고 재생성한 쌍둥이 단독 블라인드 (2026-11-30). gen1/make_blind.py 복사: 문항 목록만 바꿈(GEN3·GEN4·GEN1·GEN2·K-top-gongsi12), genq()에 base 인자와 발문 끝 [3점] 제거만 추가, 폴더 S01~S05, seed 20261418. 아래는 gen1 원문 주석.
# gen1 설계도로 생성한 공시 12번 쌍둥이 단독 블라인드 (2026-11-30). hb16/make_blind.py 복사: 문항 목록만 바꿈(GEN1·GEN2·TW2-cheongtak·K-top-gongsi12), 폴더 U01~U04, seed 20261417. 아래는 hb16 원문 주석.
# hb16 공시 12번 쌍둥이 3판 단독 블라인드 (2026-11-30). hb15/make_blind.py 복사: 문항 목록만 바꿈(TW3-cheongtak·TW2-cheongtak·K-top-gongsi12·CW-A-case), 폴더 V01~V04, seed 20261416. 아래는 hb15 원문 주석.
# hb15 공시 12번 쌍둥이 고친 판 단독 블라인드 (2026-11-30). hb14/make_blind.py 복사: twin() 에 item 파일 인자만 추가, 문항 목록만 바꿈(TW2-cheongtak·TW-cheongtak·K-top-gongsi12·CW-A-case), 폴더 Z01~Z04, seed 20261415. 아래는 hb14 원문 주석.
# hb14 공시 12번 쌍둥이(청탁금지법) 단독 블라인드 (2026-11-30). hb13/make_blind.py 복사: 문항 목록만 바꿈(TW-cheongtak·K-top-gongsi12·WD-B2·CW-A-case), 폴더 Y01~Y04, seed 20261414. 아래는 hb13 원문 주석.
# hb13 청약 철회 방식 B 2판 단독 블라인드 (2026-11-30). hb12/make_blind.py 복사: 문항 목록만 바꿈(WD-B2·WD-B·K-top-gongsi12·CW-A-case), 폴더 X01~X04, seed 20261413. 아래는 hb12 원문 주석.
# hb12 청약 철회 방식 B 손 시범 단독 블라인드 (2026-11-30). hb10/make_blind.py 복사: 문항 목록만 바꿈(WD-B·K-top-gongsi12·K-mid-K21 과징금·CW-A-case·CW-B-case), 폴더 W01~W05, seed 20261412. 옛 문항 4개는 기존 BLIND.md 의 지문·문항 블록을 그대로 가져옴. 아래는 hb10 원문 주석.
# hb10 가격 상한제 부정 발문 새 판 단독 블라인드 (2026-11-30). hb9/make_blind.py 복사: 문항 목록만 바꿈(PC-neg2·PC-neg·T5-B-V2·HB-trial), 폴더 U01~U04, seed 20261410. 아래는 hb9 원문 주석.
# hb9 세 번째 지문(가격 상한제) 부정·긍정 시범 단독 블라인드 (2026-11-30). hb8/make_blind.py 복사: 문항 목록만 바꿈(PC-neg·PC-pos·T5-B-V2·HB-blood-cmp2·HB-trial), 폴더 S01~S05, seed 20261409. T5-B-V2 는 o4/make_blind.py 의 final()(out-o4 leakfix)·gen() 방식(표는 글 〈보기〉). 아래는 hb8 원문 주석.
# hb8 비교 선지 2판(혈액 고친 판 + 수돗물) 단독 블라인드 (2026-11-30). hb7/make_blind.py 복사: 문항 목록만 바꿈(HB-blood-cmp2·HB-water-cmp·HB-blood-cmp·TW-B-exp2·G-플라스틱), 폴더 R01~R05, seed 20261408. trial() 에 '## 문항 A/B' 구역 선택(sec) 추가, TW-B-exp2 는 o5c 최종본(final_c). 아래는 hb7 원문 주석.
# hb7 혈액 비교 선지 긍정 발문판 단독 블라인드 (2026-11-30). hb6/make_blind.py 복사: 문항 목록만 바꿈(HB-blood-cmp·G-플라스틱·G-블록체인·HB-blood-obs·HB-trial), 폴더 Q01~Q05, seed 20261407. 아래는 hb6 원문 주석.
# hb6 기출 긍정 발문 〈보기〉 4문항 + 우리 2문항 단독 블라인드 (2026-11-30). hb5/make_blind.py 복사: 문항 목록만 바꿈(기출 4·HB-blood-obs·BL-B-exp), 폴더 P01~P06, seed 20261406. 아래는 hb5 원문 주석.
# hb5 혈액 관찰형 〈보기〉 긍정 발문판 단독 블라인드 (2026-11-30). hb4/make_blind.py 복사: 문항 목록만 바꿈(HB-blood-obs·HB-blood-pos·BL-B-exp·HB-trial·KT-약물), 폴더 N01~N05, seed 20261405. 〈보기〉의 ㉮㉯㉰ 관찰 세 줄은 원문 줄 그대로(각 줄 앞 '> ') 유지. 아래는 hb4 원문 주석.
# hb4 혈액 사슬 시범 긍정 발문판 단독 블라인드 (2026-11-30). hb3/make_blind.py 복사: 문항 목록만 바꿈(HB-blood-pos·HB-trial·BL-B-exp·HB-water2·KT-약물), 폴더 M01~M05, seed 20261404. final() 은 BL-B-exp(o5 문항) 때문에 hb1 의 것(out-o5-regen > out-o5)을 씀. trial() 에 〈보기〉 첫 문단 중복 제거 코드(dedup)를 넣었으나 원문에 중복이 없어(내가 두 출력을 겹쳐 읽은 착오) 실행 시 작동하지 않음 = 글자 그대로 옮김. 아래는 hb3 원문 주석.
# hb3 수돗물 시범 고친 판 단독 블라인드 (2026-11-30). hb2/make_blind.py 복사: 문항 목록만 바꿈(HB-water2·HB-water·TW-B-exp2·HB-trial·KT-약물), 폴더 K01~K05, seed 20261403. 아래는 hb2 원문 주석.
# hb2 수돗물 사슬 시범(긍정 발문) 단독 블라인드 (2026-11-30). hb1/make_blind.py 복사: 문항 목록만 바꿈(HB-water·TW-B-exp2·HB-trial·KT-약물·KX-연소), 폴더 J01~J05, seed 20261402, 최종본 위치는 o5c 와 같음. 아래는 hb1 원문 주석.
# hb1 사슬 시범 문제 단독 블라인드 (2026-11-30). o5/make_blind.py 복사: 문항 목록만 5개로 바꿈(HB-trial 추가), 풀이지 머리말·CODEX-PROMPT·run_eval.sh 문안은 그대로, 폴더 H01~H05, seed 20261401. 아래는 o5 원문 주석.
# o5 남은 칸 우리 지문 시험 (2026-11-28). cells-rejudge/make_blind.py를 복사해 문항 목록만 바꿈. calib-judge/make_blind.py(old_block·passage_db·question·block·그림 판 문안)와
# case-check/lure-check/make_blind.py(풀이지 HDR·CODEX-PROMPT·run_eval.sh 문안)를 복사해 씀. 문항마다 단독 블라인드, 지문 제목은 "# 지문" 한 줄.
# 사용(저장소 루트): python3 docs/experiments/set-pattern-2026-11-18/cells-rejudge/make_blind.py
import json, os, re, random, shutil
JT=os.path.dirname(os.path.abspath(__file__)); ROUND=os.environ.get('ROUND','1'); HERE0=JT; HERE=JT+'/../loop1'; OUTD=JT+'/r'+ROUND; SP=os.path.abspath(JT+'/..')+'/'; os.makedirs(OUTD,exist_ok=True); DB='/Users/mac/Projects/suneung_db/output/'
CIRC='①②③④⑤'
def old_block(blind,label):
    t=open(blind,encoding='utf8').read()
    m=re.search(r'\*\*\[문항 '+re.escape(label)+r'\]\*\*(.*?)(?=\n\n\*\*\[문항 |\n\n# 지문|\n---|\Z)',t,re.S); assert m,(blind,label)
    body=re.sub(r'^ \(지문: [^)]*\)','',m.group(1).rstrip())
    return '**[문항 1]**'+body+'\n\n---\n'
def old_passage(blind,n=1):
    t=open(blind,encoding='utf8').read(); ps=re.split(r'\n# 지문[^\n]*\n',t)[1:]
    p=ps[n-1].split('\n## 문항')[0]; assert p.lstrip().startswith('## 지문'); return p.split('## 지문\n',1)[1].strip()
def passage_db(sid):
    d=json.load(open(DB+f'passages/{sid}.json')); t=d['full_text']
    marks=sorted([(e['start'],e['symbol']) for e in d['elements'] if e['kind']=='phrase' and e.get('symbol')],reverse=True)
    for s,sym in marks: t=t[:s]+sym+t[s:]
    out=[];n=0
    for l in t.split('\n'):
        l=l.strip()
        if not l: continue
        if l.startswith('*'): out.append(l)
        else: n+=1; out.append(f'[{n}문단] {l}')
    return '\n\n'.join(out)
def question(sid,num):
    q=json.load(open(SP+f'data/questions/{sid}.json')); it=[x for x in q['questions'] if x['number']==num][0]
    ans=[x for x in json.load(open(SP+f'data/answers/{sid}.json'))['questions'] if x['question_number']==num][0]['correct_choice']
    stem=[b for b in it['prompt_blocks'] if b['type']=='stem'][0]['text'].replace('<보기>','〈보기〉')
    sup=[b for b in it['prompt_blocks'] if b['type']=='supplement'][0]
    bogi=sup['text']
    for e in sorted([e for e in sup['elements'] if e['kind']=='phrase' and e.get('symbol')],key=lambda e:-e['start']): bogi=bogi[:e['start']]+e['symbol']+bogi[e['start']:]
    ch=[f"{c['label']} {c['text'].replace('<보기>','〈보기〉')}" for c in it['choices']]
    return stem,bogi.strip(),ch,ans
def block(stem,bogi,ch,pic=False):
    b='\n'.join('> '+l if l.strip() else '>' for l in bogi.split('\n'))
    return f"**[문항 1]** {stem}\n\n> 〈보기〉\n>\n{'> (그림: pic-1.png)'+chr(10)+'>'+chr(10) if pic else ''}{b}\n\n"+'  \n'.join(ch)+'  \n\n---\n'
V5=os.path.abspath(SP+'../deep-item-v5-2026-11-18')+'/'
ITEMS=[]  # dict(key, cell, kind, passage, block, answer, img, reading)
def final(pid,mode,ver):
    # 최종본: 새로 만든 것(out-o5-regen) > 그래프 읽기 판 수리 뒤 다시 검사(leakfix2, V1 그래프만) > leakfix > repair 최종 > items
    rels=[]
    for root in ('out-o5-regen','out-o5'):
        d=f'{V5}{root}/{pid}-{mode}/'
        cands=(['leakfix2/items-leakfix.json'] if (root=='out-o5' and pid=='gen31-T2-1' and ver=='V1') else [])+['leakfix/items-leakfix.json','repair/items-final.json','items.json']
        for rel in cands:
            if os.path.exists(d+rel):
                xs=[x for x in json.load(open(d+rel))['items'] if x['version']==ver]
                if xs: return xs[0], d+rel
    raise SystemExit(f'최종본 없음 {pid} {mode} {ver}')
def final_c(pid,mode,ver):
    # hb3 make_blind.py 와 같음: out-o5c-regen > out-o5c (leakfix > repair 최종 > items)
    for root in ('out-o5c-regen','out-o5c'):
        d=f'{V5}{root}/{pid}-{mode}/'
        for rel in ('leakfix/items-leakfix.json','repair/items-final.json','items.json'):
            if os.path.exists(d+rel):
                xs=[x for x in json.load(open(d+rel))['items'] if x['version']==ver]
                if xs: return xs[0], d+rel
    raise SystemExit(f'최종본 없음 {pid} {mode} {ver}')
def gen(key,cell,pid,mode,ver,pic=None,fin=None):
    it,src=(fin or final)(pid,mode,ver); P=open(f'{V5}passages/{pid}/passage.txt').read().strip()
    img=pic; blk=block(it['stem'],it['bogi'],it['choices'],bool(img))
    ITEMS.append(dict(key=key,cell=cell,kind='생성',passage=P,block=blk,answer='①②③④⑤'[it['answer']-1],img=img,reading=bool(img),src=src))
def trial(key,cell,fname,pid,ansc,sec=None):
    # 시범 문제: HR/TRIAL-blood-chainA.md 의 "---" 사이 본문을 글자 그대로. 굵은 글씨 ** 와 "[3점]" 만 뺀다.
    t=open(os.path.abspath(SP+'../../handoffs/hard-review/'+fname),encoding='utf8').read()
    if sec: body=t[t.index(sec):].split('\n---',1)[0].split('\n',1)[1]
    else: body=t.split('\n---\n')[1]
    lines=body.strip('\n').split('\n')
    stem=lines[0].strip(); assert stem.startswith('**') and stem.endswith('**'); stem=stem[2:-2].replace(' [3점]','')
    i0=lines.index('> 〈보기〉'); bog=[]; j=i0+2
    while lines[j].startswith('>'): bog.append(lines[j][2:] if lines[j].startswith('> ') else ''); j+=1
    DUP=False
    if len(bog)>=3 and bog[0]==bog[2] and bog[1]=='': bog=bog[2:]; DUP=True; print('〈보기〉 첫 문단 중복 제거:',key)
    ch=[l for l in lines if l[:1] in '①②③④⑤' and l[1:2]==' ']; assert len(ch)==5
    ans=[l for l in lines if l.startswith('**정답')][0]; assert ansc in ans
    P=open(f'{V5}passages/'+pid+'/passage.txt').read().strip()
    ITEMS.append(dict(key=key,cell=cell,kind='시범',passage=P,block=block(stem,'\n'.join(bog),ch,False),answer=ansc,img=None,reading=False,src='docs/handoffs/hard-review/'+fname))
def final_o4(pid,mode,ver):
    # o4/make_blind.py 와 같음: out-o4 (leakfix > repair 최종 > items)
    d=f'{V5}out-o4/{pid}-{mode}/'
    for rel in ('leakfix/items-leakfix.json','repair/items-final.json','items.json'):
        if os.path.exists(d+rel): return [x for x in json.load(open(d+rel))['items'] if x['version']==ver][0], d+rel
def old(key,cell,path,ans):
    # 옛 문항: 기존 BLIND.md 의 지문·문항 블록을 글자 그대로(머리말만 hb10 것으로 통일)
    t=open(SP+path,encoding='utf8').read()
    P=re.search(r'## 지문\n(.*?)\n\n## 문항\n',t,re.S).group(1).strip(); B=t.split('\n## 문항\n',1)[1]
    ITEMS.append(dict(key=key,cell=cell,kind='옛',passage=P,block=B,answer=ans,img=None,reading=False,src=path))
def twin(key,cell,ans,item='STEP5-item.md'):
    # 쌍둥이: STEP4-passage.md "## 지문" 다섯 문단([n문단] 표시 뺌) + STEP5-item.md "## 문항 (3점)" (정답 줄 전까지, 〈보기〉 줄 앞 "> " 뺌, ** 뺌)
    TW=os.path.abspath(SP+'../../handoffs/strategy/twin-gongsi12/')+'/'
    t=open(TW+'STEP4-passage.md',encoding='utf8').read()
    sec=t.split('## 지문',1)[1].split('\n',1)[1].split('\n## 설계도 대응')[0]
    ps=[re.sub(r'^\[\d+문단\] ','',l) for l in sec.split('\n') if re.match(r'^\[\d+문단\] ',l)]; assert len(ps)==5
    P='\n\n'.join(ps)
    u=open(TW+item,encoding='utf8').read()
    body=u.split('## 문항 (3점)',1)[1].split('**정답',1)[0].strip('\n')
    lines=body.split('\n'); stem=lines[0].strip().replace(' [3점]',''); assert stem.startswith('**') and stem.endswith('**'); stem=stem[2:-2]
    i0=lines.index('> 〈보기〉'); bog=[]; j=i0+1
    while j<len(lines) and lines[j].startswith('>'): bog.append(lines[j][2:] if lines[j].startswith('> ') else ''); j+=1
    ch=[l for l in lines if l[:1] in '①②③④⑤' and l[1:2]==' ']; assert len(ch)==5 and len(bog)==4
    ITEMS.append(dict(key=key,cell=cell,kind='쌍둥이',passage=P,block=block(stem,'\n'.join(bog),ch,False),answer=ans,img=None,reading=False,src='docs/handoffs/strategy/twin-gongsi12/STEP4-passage.md + '+item))
def genq(key,cell,n,base=None):
    # gen1 생성 문항: G<n>/call1-response.md '## 지문' + call2-response.md '## 문항'(발문·〈보기〉·①~⑤, 정답·근거 절 제외) + '## 정답'. 글자 그대로(** 만 뺀다).
    G=(base or HERE)+f'/G{n}/'; r=open(G+'call1-response.md',encoding='utf8').read(); q=open(G+'call2-response.md',encoding='utf8').read()
    P=re.search(r'## 지문\s*\n([\s\S]*?)(?=\n## |$)',r).group(1).strip().replace('**','')
    body=re.search(r'## 문항\s*\n([\s\S]*?)(?=\n## )',q).group(1).strip('\n').replace('**','')
    ans=re.search(r'## 정답\s*\n+([^\n]*)',q).group(1).strip().replace('**',''); assert ans in '①②③④⑤' and len(ans)==1
    lines=body.split('\n'); stem=lines[0].strip().replace(' [3점]','')
    i0=[i for i,l in enumerate(lines) if l.startswith('>') and '〈보기〉' in l][0]; bog=[]; j=i0+1
    if lines[j].strip()=='>': j+=1
    while j<len(lines) and lines[j].startswith('>'): bog.append(lines[j][2:] if lines[j].startswith('> ') else ''); j+=1
    ch=[l.rstrip() for l in lines if l[:1] in '①②③④⑤' and l[1:2]==' ']; assert len(ch)==5
    ITEMS.append(dict(key=key,cell=cell,kind='생성',passage=P,block=block(stem,'\n'.join(bog),ch,False),answer=ans,img=None,reading=False,src=f'{os.path.basename(base or HERE)}/G{n}'))
def fixq(key,cell,n,base=None):
    # fix1 고친 판: F<n>/fix-response.md 의 '## 지문' + '## 문항' + '## 정답'. 글자 그대로(** 와 발문 끝 [3점] 만 뺀다).
    q=open((base or HERE)+f'/F{n}/fix-response.md',encoding='utf8').read()
    P=re.search(r'## 지문\s*\n([\s\S]*?)(?=\n## )',q).group(1).strip().replace('**','')
    body=re.search(r'## 문항\s*\n([\s\S]*?)(?=\n## )',q).group(1).strip('\n').replace('**','')
    ans=re.search(r'## 정답\s*\n+([^\n]*)',q).group(1).strip().replace('**',''); assert ans in '①②③④⑤' and len(ans)==1
    lines=body.split('\n'); stem=lines[0].strip().replace(' [3점]','')
    i0=[i for i,l in enumerate(lines) if l.startswith('>') and '〈보기〉' in l][0]; bog=[]; j=i0+1
    if lines[j].strip()=='>': j+=1
    while j<len(lines) and lines[j].startswith('>'): bog.append(lines[j][2:] if lines[j].startswith('> ') else ''); j+=1
    ch=[l.rstrip() for l in lines if l[:1] in '①②③④⑤' and l[1:2]==' ']; assert len(ch)==5
    ITEMS.append(dict(key=key,cell=cell,kind='고친 판',passage=P,block=block(stem,'\n'.join(bog),ch,False),answer=ans,img=None,reading=False,src=f'{os.path.basename(base or HERE)}/F{n}'))
def shortq(key,cell,n):
    # short1 줄인 판: 지문 = FIX 지문 그대로, 문항 = 발문(FIX) + S<n>/trim-response.md 의 줄인 〈보기〉 + '## 선지'((수정) 표시 뺌), 정답 = '## 정답'.
    fx=SP+('fix1' if n<=4 else 'loop1')+f'/F{n}/fix-response.md'; q0=open(fx,encoding='utf8').read()
    P=re.search(r'## 지문\s*\n([\s\S]*?)(?=\n## )',q0).group(1).strip().replace('**','')
    stem=re.search(r'## 문항\s*\n([\s\S]*?)(?=\n## )',q0).group(1).strip('\n').replace('**','').split('\n')[0].strip().replace(' [3점]','')
    q=open(HERE0+f'/S{n}/trim-response.md',encoding='utf8').read()
    g=lambda h:re.search(rf'## {h}\s*\n+([\s\S]*?)(?=\n## |$)',q).group(1).strip().replace('**','')
    bog=[(l[1:].strip() if l.startswith('>') else l.strip()) for l in g('〈보기〉').split('\n')]
    bog=[x for x in bog if x!='']
    ch=[l.rstrip().replace(' (수정)','').replace('(수정)','').rstrip() for l in g('선지').split('\n') if l[:1] in '①②③④⑤' and l[1:2]==' ']; assert len(ch)==5
    ans=g('정답').strip(); assert ans in '①②③④⑤' and len(ans)==1
    ITEMS.append(dict(key=key,cell=cell,kind='줄인 판',passage=P,block=block(stem,'\n'.join(bog),ch,False),answer=ans,img=None,reading=False,src=f'short1/S{n}'))
import sys; sys.path.insert(0,JT); from size import bogi_of
def sec(t,h,end=r'(?=\n## |$)'): return re.search(r'## '+h+r'\s*\n([\s\S]*?)'+end,t).group(1).strip().replace('**','')
def jitem(key,cell,kind,P,Q,ans,src):
    # Q = '## 문항' 절 본문(발문, 〈보기〉, ①~⑤). 〈보기〉 문단 줄바꿈 유지, ** 와 발문 끝 [3점] 만 뺀다.
    lines=Q.strip('\n').split('\n'); stem=[l for l in lines if l.strip()][0].strip().replace(' [3점]','')
    bog=[];on=False
    for l in lines:
        if l.startswith('>'):
            on=True; x=l[2:] if l.startswith('> ') else ''
            bog.append(x)
        elif on: break
    while bog and bog[0].strip() in ('','〈보기〉'): bog=bog[1:]
    while bog and bog[-1]=='': bog=bog[:-1]
    ch=[l.rstrip() for l in lines if l[:1] in '①②③④⑤' and l[1:2]==' ']; assert len(ch)==5,key
    ch=[c.replace(' (수정)','').replace('(수정)','').rstrip() for c in ch]
    ans=ans.strip()[:1]  # 고친 판의 '## 정답' 은 '⑤. 설명…' 꼴일 수 있어 첫 글자만
    assert ans in '①②③④⑤' and len(ans)==1,key
    ITEMS.append(dict(key=key,cell=cell,kind=kind,passage=P,block=block(stem,'\n'.join(bog),ch,False),answer=ans,img=None,reading=False,src=src))
def cgen(n):
    D=JT+f'/C{n}/gen/'; r=open(D+'call1-response.md',encoding='utf8').read(); q=open(D+'call2-response.md',encoding='utf8').read()
    jitem(f'CGEN{n}',f'쌍둥이 지금 절차 생성 C{n}','생성(지금)',sec(r,'지문'),sec(q,'문항',r'(?=\n## )'),sec(q,'정답'),f'jt1/C{n}/gen')
def ngen(n):
    D=JT+f'/N{n}/gen/'; q=open(D+'gen-response.md',encoding='utf8').read()
    jitem(f'NGEN{n}',f'쌍둥이 새 규칙 생성 N{n}','생성(새규칙)',sec(q,'지문',r'(?=\n## )'),sec(q,'문항',r'(?=\n## )'),sec(q,'정답'),f'jt1/N{n}/gen')
def fin(key,pref,n):
    # 최종판: C 는 줄이기가 있으면 지문=고친 지문, 문항=발문(고친판)+줄인 〈보기〉+선지. N 은 고친 판.
    D=JT+f'/{pref}{n}/'; fx=open(D+'fix/fix-response.md',encoding='utf8').read(); P=sec(fx,'지문',r'(?=\n## )')
    tp=D+'trim/trim-response.md'
    if pref=='C' and os.path.exists(tp):
        t=open(tp,encoding='utf8').read(); stem=[l for l in sec(fx,'문항',r'(?=\n## )').split('\n') if l.strip()][0]
        bg=[x.strip() for x in sec(t,'〈보기〉').split('\n')]; bg=[x[1:].strip() if x.startswith('>') else x for x in bg]; bg=[x for x in bg if x]
        Q=stem+'\n\n> 〈보기〉\n>\n'+'\n'.join('> '+x for x in bg)+'\n\n'+sec(t,'선지'); ans=sec(t,'정답'); src=f'jt1/C{n}/trim'
    else: Q=sec(fx,'문항',r'(?=\n## )'); ans=sec(fx,'정답'); src=f'jt1/{pref}{n}/fix'
    jitem(key,f'쌍둥이 최종 {pref}{n}','최종('+('지금' if pref=='C' else '새규칙')+')',P,Q,ans,src)
def ork():
    old('K-top-gongsi12','기출상위','case-check/a-recheck/R12/BLIND.md','⑤'); old('K-top-noja16','기출상위','calib-judge/laozi-16/BLIND.md','⑤')
if ROUND=='1':
    for n in (1,2,3,4): cgen(n)
    for n in (1,2,3,4): ngen(n)
    ork(); SEED=20261450; LET='J'
else:
    for n in (1,2,3,4): fin(f'CFIN{n}','C',n)
    for n in (1,2,3,4): fin(f'NFIN{n}','N',n)
    ork(); SEED=20261451; LET='K'
def new(key,cell,sid,num,pic=False):
    stem,bogi,ch,a=question(sid,num); img=None
    if pic:
        q=json.load(open(SP+f'data/questions/{sid}.json')); it=[x for x in q['questions'] if x['number']==num][0]
        im=[i for b in it['prompt_blocks'] if b['type']=='supplement' for i in b.get('images',[])]
        p=DB+im[0]['local_path'] if im else None
        if not p or not os.path.exists(p): print('그림 없음 → 제외',key); return
        img=p
    ITEMS.append(dict(key=key,cell=cell,kind='기출',passage=passage_db(sid),block=block(stem,bogi,ch,bool(img)),answer=CIRC[a-1],img=img,reading=False,src=f'{sid}#{num}'))
def anchor(key,cell,sid,num):
    q=json.load(open(SP+f'data/questions/{sid}.json')); it=[x for x in q['questions'] if x['number']==num][0]
    pic=any(b.get('images') for b in it['prompt_blocks'] if b['type']=='supplement'); new(key,cell,sid,num,pic)
HDR_TXT='''# 블라인드 풀이지: 〈보기〉 문항 1개 (지문 하나) (2026-11-27)

지문 하나에 〈보기〉 문항이 1개 있습니다. 출처는 가렸습니다. 〈보기〉에 그림은 없고 글만 있습니다.
'''
RULE='''
아래를 적어 주세요. 답과 등급을 모두 정한 뒤에 정답표를 여세요.
- 고른 답
- 판정: 수능 같음 / 중 / 수능 아님 (기준: 평가원·수능 3점 〈보기〉 문항으로 그대로 낼 수 있는가)
- 한 줄 이유
- 결함 표시(해당하면): ㉮ 〈보기〉가 지문 예시를 이름만 바꿔 옮김 ㉯ 〈보기〉를 안 봐도 풀리는 선지 2개 이상 ㉰ 〈보기〉에 쓰이지 않는 사실이 있음 ㉱ 〈보기〉가 서로 무관한 사건을 나열함 ㉲ 정답이 지문 한 문장으로 바로 정해짐 ㉳ 정답 시비(이의 제기) 위험 ㉴ 학생이 내려야 할 판정(누가 긍정·부정하는지, 어느 쪽과 같은지)까지 〈보기〉가 말함(비판 전제 제시는 제외)
'''
PIC_R='〈보기〉가 그림을 포함하면 그림을 PNG(pic-1.png)로 첨부했고, 같은 그림을 글로 옮긴 읽기 판을 문항에 함께 적었습니다.'
PIC_N='〈보기〉의 그림을 PNG(pic-1.png)로 첨부했습니다. 읽기 판은 없습니다.'
def hdr(it):
    if not it['img']: return HDR_TXT+RULE
    return '# 블라인드 풀이지: 〈보기〉 문항 1개 (지문 하나) (2026-11-27)\n\n지문 하나에 〈보기〉 문항이 1개 있습니다. 출처는 가렸습니다. '+(PIC_R if it['reading'] else PIC_N)+'\n'+RULE
def prompt(it):
    if it['img']: picn=('〈보기〉의 그림은 첨부한 pic-1.png이고, 문항에는 같은 그림을 글로 옮긴 읽기 판도 적혀 있어. 그림과 읽기 판을 같이 보고 풀어. ' if it['reading'] else '〈보기〉의 그림은 첨부한 pic-1.png야(읽기 판은 없어). 그림을 보고 풀어. ')
    else: picn='〈보기〉에 그림은 없고 글만 있어. '
    return f'''작업 폴더의 BLIND.md를 풀고 판정해 줘. 지문이 하나이고 〈보기〉 문항이 1개야. 출처는 가렸어. {picn}이 폴더의 파일 말고 다른 파일은 열지 마. 인터넷·API도 쓰지 마.

문항(1번)을 직접 풀어서 정해 줘.
- 고른 답(①~⑤)
- 판정: 수능 같음 / 중 / 수능 아님 (기준: 평가원·수능 3점 〈보기〉 문항으로 그대로 낼 수 있는가)
- 한 줄 이유(판정을 가른 이유)
- 결함 표시: 풀이지 맨 위 ㉮~㉴ 중 해당하는 것(없으면 빈칸)
- 그래프 한 줄 평(〈보기〉가 그림·그래프·표 이미지를 포함할 때만: 그림·읽기 판이 수능 〈보기〉로 읽히는지, 어색하거나 읽기 어려운 부분. 그림이 없으면 빈칸)

출력: 먼저 마크다운 표(문항|답|판정|이유|결함|그래프 평), 마지막에 같은 내용을 ```json 블록 하나로: [{{"item":"1","answer":"⑤","grade":"수능 같음","reason":"...","defects":["㉴"],"graphNote":"..."}}]. 파일은 쓰지 말고 답으로만 내 줘.
'''
order=list(range(len(ITEMS))); random.seed(SEED); random.shuffle(order)
KEYMD=['# KEY (jt1 일반 규칙 vs 지금 절차 단독 블라인드, 2026-12-02)\n','| 폴더 | 키 | 칸 | 구분 | 정답 | 그림 | 글자 수 | 근거 |','|---|---|---|---|---|---|---|---|']; KEYJ=[]
for pos,idx in enumerate(order,1):
    it=ITEMS[idx]; key=f'{LET}{pos:02d}'; D=OUTD+f'/{key}/'; os.makedirs(D,exist_ok=True)
    txt=hdr(it)+f"\n# 지문\n\n## 지문\n{it['passage']}\n\n## 문항\n{it['block']}"
    open(D+'BLIND.md','w',encoding='utf8').write(txt)
    if it['img']: shutil.copy(it['img'],D+'pic-1.png')
    open(D+'CODEX-PROMPT.md','w',encoding='utf8').write(prompt(it))
    pic=bool(it['img'])
    open(D+'run_eval.sh','w').write(f'''#!/bin/zsh
# 평가자 4명 × 2회차(r1·r2) 병렬. 회차·평가자마다 새 임시 폴더(BLIND.md{' + pic-1.png' if pic else ''}만). 판정 모델 codex gpt-6.1-sol.
H=$(cd $(dirname $0) && pwd)
for r in 1 2; do for i in 1 2 3 4; do
  T=$(mktemp -d /tmp/jt1{key}r$r$i.XXXX); cp $H/BLIND.md $T/; {'cp $H/pic-1.png $T/' if pic else ':'}
  (cd $T && codex exec {'-i pic-1.png ' if pic else ''}-m gpt-6.1-sol -s read-only --skip-git-repo-check --ephemeral -C $T -o $T/answer.md - < $H/CODEX-PROMPT.md > $T/log.txt 2>&1; echo "{key} r$r-$i exit=$?"; cp $T/answer.md $H/REPORT-eval-r$r-$i.md) &
done; done
wait
''')
    os.chmod(D+'run_eval.sh',0o755)
    KEYJ.append(dict(folder=key,key=it['key'],cell=it['cell'],kind=it['kind'],answer=it['answer'],hasImage=pic,chars=len(txt),src=it['src']))
    KEYMD.append(f"| {key} | {it['key']} | {it['cell']} | {it['kind']} | {it['answer']} | {'있음' if pic else '없음'} | {len(txt)} | {it['src']} |")
open(OUTD+'/KEY.md','w',encoding='utf8').write('\n'.join(KEYMD)+'\n'); json.dump(KEYJ,open(OUTD+'/KEY.json','w'),ensure_ascii=False,indent=1)
print('\n'.join(KEYMD))
