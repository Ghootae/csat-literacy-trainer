# s2 세트 블라인드 (2026-11-28). s1/make_blind.py 복사: 우리 세트 3개(T, C-new, C-old) + 기출 4세트(s1 과 같은 id), 폴더 U01~U07, seed 20261323, 지문 표시 굵은 글씨. 아래는 s1 원문 주석.
# s1 세트 블라인드 (2026-11-28). o5/make_blind.py의 passage_db·question·폴더·run_eval.sh 틀을 복사해 세트 단위로 바꿈. calib-judge/make_blind.py(old_block·passage_db·question·block·그림 판 문안)와
# case-check/lure-check/make_blind.py(풀이지 HDR·CODEX-PROMPT·run_eval.sh 문안)를 복사해 씀. 문항마다 단독 블라인드, 지문 제목은 "# 지문" 한 줄.
# 사용(저장소 루트): python3 docs/experiments/set-pattern-2026-11-18/cells-rejudge/make_blind.py
import json, os, re, random, shutil
HERE=os.path.dirname(os.path.abspath(__file__)); SP=os.path.abspath(HERE+'/..')+'/'; DB='/Users/mac/Projects/suneung_db/output/'
CIRC='①②③④⑤'
def passage_db(sid):
    # o5 make_blind.py passage_db 와 같은 방식(문단 번호·㉠ 기호). 지문 안 그림은 그 자리에 "(그림: pic-1.png)" 한 줄을 넣는다.
    d=json.load(open(DB+f'passages/{sid}.json')); t=d['full_text']
    # s2: 밑줄·어휘 표시를 굵은 글씨로(기호+**구절**). s1 은 기호만 앞에 붙임.
    marks=[]
    for e in d['elements']:
        if e['kind']=='phrase' and e.get('symbol'): marks.append((e['start'],e['symbol']+'**',1)); marks.append((e['end'],'**',0))
    imgs=[im for im in (d.get('images') or [])]
    for k,im in enumerate(imgs): marks.append((im['anchor']['text_offset'],'\n(그림: pic-%d.png)\n'%(k+1),1))
    for s,sym,_ in sorted(marks,reverse=True,key=lambda x:(x[0],x[2])): t=t[:s]+sym+t[s:]
    out=[];n=0
    for l in t.split('\n'):
        l=l.strip()
        if not l: continue
        if l.startswith('*') or l.startswith('(그림:'): out.append(l)
        else: n+=1; out.append(f'[{n}문단] {l}')
    return '\n\n'.join(out), [DB+im['local_path'] for im in imgs]
def question(sid,num):
    q=json.load(open(SP+f'data/questions/{sid}.json')); it=[x for x in q['questions'] if x['number']==num][0]
    ans=[x for x in json.load(open(SP+f'data/answers/{sid}.json'))['questions'] if x['question_number']==num][0]['correct_choice']
    stem=[b for b in it['prompt_blocks'] if b['type']=='stem'][0]['text'].replace('<보기>','〈보기〉')
    sups=[b for b in it['prompt_blocks'] if b['type']=='supplement']
    bogi=''
    if sups:
        sup=sups[0]; bogi=sup['text']
        for e in sorted([e for e in sup.get('elements',[]) if e['kind']=='phrase' and e.get('symbol')],key=lambda e:-e['start']): bogi=bogi[:e['start']]+e['symbol']+bogi[e['start']:]
    ch=[f"{c['label']} {c['text'].replace('<보기>','〈보기〉')}" for c in it['choices']]
    return stem,bogi.strip(),ch,ans
def block(stem,bogi,ch,pic=False):
    b='\n'.join('> '+l if l.strip() else '>' for l in bogi.split('\n'))
    return f"**[문항 1]** {stem}\n\n> 〈보기〉\n>\n{'> (그림: pic-1.png)'+chr(10)+'>'+chr(10) if pic else ''}{b}\n\n"+'  \n'.join(ch)+'  \n\n---\n'

S1=HERE+'/'; S1D=HERE+'/../s1/'
SETS=json.load(open(S1+'sets.json'))
PICK=json.load(open(S1D+'gichul-pick.json'))['뽑음']
def read_set_md(k): return open(S1+f'set-{k}.md',encoding='utf8').read()
ITEMS=[]  # dict(key, kind, body(지문+문항 마크다운), answers, pics, src)
for k in ('T','C-new','C-old'):
    SETS.setdefault('C-new',SETS['C-a'])
    ITEMS.append(dict(key=f'OUR-{k}',kind='생성',body=read_set_md(k),answers=[CIRC[it['answer']-1] for it in SETS[k]['items']],pics=[],src=f'sets.json[{k}]'))
def gichul(sid):
    ptxt,ppics=passage_db(sid); q=json.load(open(SP+f'data/questions/{sid}.json')); A=json.load(open(SP+f'data/answers/{sid}.json'))['questions']
    out=['# 지문\n','## 지문',ptxt,'\n## 문항']; ans=[]; pics=list(ppics)
    for n,it in enumerate(sorted(q['questions'],key=lambda x:x['order']),1):
        stem,bogi,ch,a=question(sid,it['number'])
        if it['points']==3 and '[3점]' not in stem: stem=stem.rstrip()+' [3점]'  # 우리 세트 3번과 같이 3점 표기를 붙인다(DB 발문에는 없음)
        has_bogi=bool(bogi.strip())
        ims=[i for b in it['prompt_blocks'] if b['type']=='supplement' for i in b.get('images',[])]
        pic=False
        for im in ims:
            p=DB+im['local_path']
            if not os.path.exists(p): raise SystemExit('그림 없음 '+p)
            pics.append(p); pic=True
        if has_bogi:
            blk=block(stem,bogi,ch,pic).replace('**[문항 1]**',f'**[문항 {n}]**')
        else:
            blk=f"**[문항 {n}]** {stem}\n\n"+'  \n'.join(ch)+'  \n\n---\n'
        out.append(blk); ans.append(CIRC[a-1])
    return '\n'.join(out),ans,pics
for sid in PICK:
    body,ans,pics=gichul(sid); ITEMS.append(dict(key=f'G-{sid}',kind='기출',body=body,answers=ans,pics=pics,src=sid))
assert len(ITEMS)==7
HDR='''# 블라인드 풀이지: 지문 하나 + 문항 4개(한 세트) (2026-11-28)

지문 하나에 문항 4개가 한 세트로 있습니다. 출처는 가렸습니다.

세트 결함 표시(해당하면): S1 한 문항의 선지나 발문이 다른 문항의 답을 알려 줌 S2 두 문항이 같은 내용을 거의 같은 방식으로 물음 S3 난이도 배치가 수능 세트로 어색함(예: 3점 문항이 다른 문항보다 쉬움) S4 지문 표시(㉠·ⓐ 등)나 〈보기〉 기호가 헷갈림 S5 정답 번호 배치가 어색함
'''
PROMPT='''작업 폴더의 BLIND.md를 풀고 판정해 줘. 지문 하나에 문항 4개가 한 세트로 있어. 출처는 가렸어. 이 폴더의 파일 말고 다른 파일은 열지 마. 인터넷·API도 쓰지 마.
먼저 1~4번을 차례로 직접 풀어. 그다음 두 가지를 정해 줘.
(1) 문항별: 고른 답(①~⑤), 판정(수능 같음 / 중 / 수능 아님, 기준: 이 자리 문항으로 평가원·수능에 그대로 낼 수 있는가), 한 줄 이유.
(2) 세트 전체: 판정(수능 같음 / 중 / 수능 아님, 기준: 이 4문항을 한 세트로 평가원·수능에 그대로 낼 수 있는가), 한 줄 이유, 세트 결함 표시(풀이지 맨 위 S1~S5 중 해당하는 것, 없으면 빈칸). S1·S2면 어느 문항끼리인지 적어.
출력: 먼저 마크다운 표 두 개(문항|답|판정|이유 / 세트 판정|이유|결함), 마지막에 ```json 블록 하나로: {"items":[{"item":"1","answer":"③","grade":"수능 같음","reason":"..."}, ...],"set":{"grade":"중","reason":"...","defects":["S1"],"defectPairs":["1-3"]}}. 파일은 쓰지 말고 답으로만 내 줘.
'''
order=list(range(len(ITEMS))); random.seed(20261323); random.shuffle(order)
KEYMD=['# KEY (s1 첫 4문항 세트 시험, 2026-11-28)\n','| 폴더 | 키 | 구분 | 정답(1~4번) | 그림 | 글자 수 | 근거 |','|---|---|---|---|---|---|---|']; KEYJ=[]
leak=re.compile('gen31|gen32|생성|KX|BL-|CW-|v6|v5|out-|cell|o5|s1|s2|OUR|C-new|C-old|C1a')
for pos,idx in enumerate(order,1):
    it=ITEMS[idx]; key=f'U{pos:02d}'; D=HERE+f'/{key}/'; os.makedirs(D,exist_ok=True)
    txt=HDR+'\n'+it['body']
    hits=leak.findall(txt) if it['kind']=='생성' else []
    if hits: print('출처 낱말 발견',key,set(hits))
    open(D+'BLIND.md','w',encoding='utf8').write(txt)
    pp=''
    for k,pth in enumerate(it['pics'],1):
        shutil.copy(pth,D+f'pic-{k}.png' if pth.endswith('.png') else D+f'pic-{k}.png')
    if it['pics']:
        names=', '.join(f'pic-{k}.png' for k in range(1,len(it['pics'])+1))
        pp=f'그림은 첨부한 {names}야. 보고 풀어.\n'
    open(D+'CODEX-PROMPT.md','w',encoding='utf8').write(pp+PROMPT)
    img=''.join(f'-i pic-{k}.png ' for k in range(1,len(it['pics'])+1)); cp='; '.join(f'cp $H/pic-{k}.png $T/' for k in range(1,len(it['pics'])+1)) or ':'
    open(D+'run_eval.sh','w').write(f'''#!/bin/zsh
# 평가자 4명 × 2회차(r1·r2) 병렬. 회차·평가자마다 새 임시 폴더(BLIND.md{' + 그림' if it['pics'] else ''}만). 판정 모델 codex gpt-6.1-sol.
H=$(cd $(dirname $0) && pwd)
for r in 1 2; do for i in 1 2 3 4; do
  T=$(mktemp -d ${{TMPDIR:-/tmp}}/cs2{key}r$r$i.XXXX); cp $H/BLIND.md $T/; {cp}
  (cd $T && codex exec {img}-m gpt-6.1-sol -s read-only --skip-git-repo-check --ephemeral -C $T -o $T/answer.md - < $H/CODEX-PROMPT.md > $T/log.txt 2>&1; echo "{key} r$r-$i exit=$?"; cp $T/answer.md $H/REPORT-eval-r$r-$i.md) &
done; done
wait
''')
    os.chmod(D+'run_eval.sh',0o755)
    KEYJ.append(dict(folder=key,key=it['key'],kind=it['kind'],answers=it['answers'],pics=len(it['pics']),chars=len(txt),src=it['src']))
    KEYMD.append(f"| {key} | {it['key']} | {it['kind']} | {' '.join(it['answers'])} | {len(it['pics']) or '없음'} | {len(txt)} | {it['src']} |")
open(HERE+'/KEY.md','w',encoding='utf8').write('\n'.join(KEYMD)+'\n'); json.dump(KEYJ,open(HERE+'/KEY.json','w'),ensure_ascii=False,indent=1)
print('\n'.join(KEYMD))
