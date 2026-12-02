# 점검 json 에서 경고만 뽑아 checks/<이름>-warn.json 로. 사용: python3 warn.py NGEN1 ...
import json,sys,os
JT=os.path.dirname(os.path.abspath(__file__))+'/checks/'
def warn(name):
    c=json.load(open(JT+name+'.json',encoding='utf8')); w={}
    a=c['a_size']; 
    if any(v is True for v in a['경고'].values()) or a['경고']['인물']=='미확인': w['크기(R1)']=dict(글자=a['chars'],문장=a['sentences'],인물=a['actors'],경고선=a['cap'],경고=a['경고'])
    b=c.get('b_format')
    if b:
        x={k:v for k,v in b.items() if v and k not in ('중심사건사실_선지수',)}
        if x: w['형식']=x
    ci=c.get('c_independent')
    if ci:
        if ci['verdict']!='정답 하나': w['독립 풀이']=dict(판정=ci['verdict'],부적절로본선지=ci['badSets'],근거=[[ (o['no'],o['evidence']) for o in r['json']['options'] if o['verdict']!='적절'] for r in ci['runs'] if r['json']])
        if ci['R6경고']: w['R6']=[r['json'].get('dependentPairs') for r in ci['runs'] if r['json']]
        if ci['상식경고']: w['상식']=ci['상식경고']
    d=c.get('d_deletion')
    if isinstance(d,list):
        x=[dict(구절=r['span'],표시=r['표시'],부적절횟수=r['부적절'],근거=[q['json'].get('evidence') for q in r['runs'] if q['json'] and q['json'].get('verdict')=='부적절']) for r in d if r.get('표시')]
        if x: w['근거 지우기']=x
    e=c.get('e_noreason')
    if e and e['이유없는행동']: w['이유 없는 행동']=[q['json']['actions'] for q in e['runs'] if q['json']]
    json.dump(w,open(JT+name+'-warn.json','w'),ensure_ascii=False,indent=1); return w
for n in sys.argv[1:]: print(n,json.dumps(warn(n),ensure_ascii=False)[:1500])
