# hb11 사슬 규칙 점검 풀이지 만들기 (2026-11-30). 점수는 SCORES.json 에만(채점기에 안 줌). 실행: python3 make_check.py
import json, os, re, random
HERE=os.path.dirname(os.path.abspath(__file__)); SP=os.path.abspath(HERE+'/..')+'/'
HR=os.path.abspath(SP+'../../handoffs/hard-review/')+'/'
# (출처 폴더, 폴더 찾는 키, 구분, 단독 점수)  — 점수는 인계 문서 2절 그대로. 인문 새 기출은 점수 None(1절 결과로 나중에 채움)
L=[]
def add(src,keys,kind): L.extend((src,k,kind,s) for k,s in keys)
add('o5',[('KG-열팽창',2.000),('KT-약물',2.000),('KX-수소',1.875),('KT-이중편파',1.625),('KX-표면장력',1.563),('KX-연소',1.000)],'기출')
add('calib-judge',[('audio-17',2.000),('auxin-17',1.000),('diffusion-13',1.750),('gongsun-12',2.000),('infoasym-13',1.125),('laozi-16',2.000),('piezo-11',1.125),('plastic-10',2.000),('tax-incidence-12',1.750)],'기출')
add('hb6',[('G-과두제',1.875),('G-블록체인',1.250)],'기출')
add('cells-rejudge',[('KG-관세',0.875),('KG-소비',1.000),('KV-방송법',1.000),('KV-신문사',1.750),('KV-하딘',1.125)],'기출')
add('case-check/a-recheck',[('K-mid-K21 과징금',1.000),('K-mid-K41 집합건물',1.000),('K-top-K37 건축',1.625),('K-mid-K07 상계',1.000),('K-top-gongsi12',2.000)],'기출')
add('case-check/lure-check',[('P-K12 전지',1.750),('N-K16 데이터',1.500),('P-K01 보증',1.375),('P-K42 선거공보',1.000),('N-K04 허가',1.375),('P-K08 재판매',1.000),('N-K24 공유물',1.000),('P-K22 표현대리',1.250)],'기출')
hk=json.load(open(HERE+'/humanities/KEY.json'))
add('hb11/humanities',[(k['key'],None) for k in hk],'기출')
add('o5',[('BL-A-table',1.000),('TW-A-table',1.000),('CW-A-case',1.000),('CW-A-view',0.875)],'우리')
add('cells-rejudge',[('SG-A2',1.625),('SV-rA1',1.375)],'우리')
add('hb10',[('PC-neg2',1.000),('T5-B-V2',1.938),('HB-trial',1.839)],'우리')
add('hb9',[('PC-pos',1.000)],'우리')
add('hb8',[('HB-blood-cmp2',1.813),('HB-water-cmp',1.000)],'우리')
def blind_of(src,key):
    d=SP+src+'/'
    if src=='calib-judge': return d+key+'/BLIND.md', [x for x in json.load(open(d+'KEY.json')) if x['key']==key][0]['answer'], key
    ks=[x for x in json.load(open(d+'KEY.json')) if x['key']==key]
    if not ks: return None,None,None
    return d+ks[0]['folder']+'/BLIND.md', ks[0]['answer'], ks[0]['folder']
items=[];missing=[]
for src,key,kind,score in L:
    p,ans,fol=blind_of(src,key)
    if not p or not os.path.exists(p): missing.append((src,key)); continue
    t=open(p,encoding='utf8').read(); t=t[t.index('## 지문\n'):]
    t=re.sub(r'> \(그림: pic-\d+\.png\)\n>\n','',t)   # 그림 파일은 안 주므로 표시 줄만 뺌(읽기 판 글은 그대로)
    items.append(dict(key=key,src=src+'/'+fol,kind=kind,answer=ans,score=score,text='# 지문\n\n'+t))
Q=open(HR+'CHECKLIST-chain-predict.md',encoding='utf8').read(); Q=Q[Q.index('Q1. '):Q.index('## "규칙 지킴"')].rstrip()
PROMPT=('작업 폴더의 CHECK.md 에 지문 하나와 〈보기〉 문항 1개가 있어. 출처는 가렸어. 이 폴더 밖 파일은 열지 말고 인터넷도 쓰지 마. 문항이 좋은지 나쁜지는 판정하지 말고, 아래 질문에만 답해.\n\n'+Q+'\n\n'
 '출력: 마지막에 ```json 블록 하나: {"answer":"③","steps":[{"step":"...","basis":"지문직접|보기직접|학생연결"}],"L":2,"S":"아니오","S_para":"5문단","M":"아니오","M_para":"","K":"의미|계산|대응","distractors":{"①":{"kind":"배정|오독|원리|기타","noBogi":false,"numberOnly":false}},"field":"과학·기술|경제·사회|법|인문"}. 파일은 쓰지 마.\n')
order=list(range(len(items))); random.seed(20261412); random.shuffle(order)
KEYJ=[];SC={};LEAK=re.compile(r'기출|생성|시범|20[12]\d\s*년|KEY|pic-\d')
for pos,idx in enumerate(order,1):
    it=items[idx]; f=f'Q{pos:02d}'; D=HERE+f'/{f}/'; os.makedirs(D,exist_ok=True)
    open(D+'CHECK.md','w',encoding='utf8').write(it['text']); open(D+'CHECK-PROMPT.md','w',encoding='utf8').write(PROMPT)
    KEYJ.append(dict(folder=f,key=it['key'],src=it['src'],kind=it['kind'],answer=it['answer'])); SC[it['key']]=it['score']
    h=LEAK.findall(it['text'])
    if h: print('누출 후보',f,h)
json.dump(KEYJ,open(HERE+'/KEY.json','w'),ensure_ascii=False,indent=1)
open(HERE+'/KEY.md','w',encoding='utf8').write('# KEY (hb11 점검 풀이지, 2026-11-30)\n\n| 폴더 | 키 | 구분 | 정답 | 출처 폴더 |\n|---|---|---|---|---|\n'+'\n'.join(f"| {k['folder']} | {k['key']} | {k['kind']} | {k['answer']} | {k['src']} |" for k in KEYJ)+'\n')
json.dump(SC,open(HERE+'/SCORES.json','w'),ensure_ascii=False,indent=1)
print('문항',len(items),'못 찾음',missing)
