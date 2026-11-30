# hb11 인문 새 기출 4문항 집계 (측정만). hb10/aggregate.py 복사 후 새 문항 판정·앞 점수·비교 부분 뺌. 실행: python3 aggregate.py
import json,re,collections,os
C=os.path.dirname(os.path.abspath(__file__))+'/'
SC={'수능 같음':2,'중':1,'수능 아님':0}
def blocks(t): return json.loads(re.findall(r'```json\s*(.*?)```',t,re.S)[-1])
mean=lambda x:sum(x)/len(x)
def load(base,folder):
    out=[];miss=[]
    for run in (1,2):
        for i in range(1,5):
            try: b=blocks(open(f'{base}{folder}/REPORT-eval-r{run}-{i}.md',encoding='utf8').read()); assert len(b)==1; out.append((run,i,b[0]))
            except Exception: miss.append((folder,run,i))
    return out,miss
KEYS=json.load(open(C+'KEY.json'))
R={};MISS=[]
for k in KEYS:
    R[k['key']],m=load(C,k['folder']); MISS+=m
sc=lambda rs:mean([SC[r['grade']] for _,_,r in rs])
dc=lambda rs:collections.Counter(x for _,_,r in rs for x in (r.get('defects') or []))
O=[];W=O.append; W('# hb11 인문 새 기출 4문항 집계 (자동 생성, 측정만)\n'); W(f'정상 회차 {sum(map(len,R.values()))}/{8*len(KEYS)}, 빈 회차 {MISS or "없음"}\n')
W('## a. 문항별 (수능 같음 2 / 중 1 / 수능 아님 0, 평가자 4명×2회차=8회)\n')
W('| 폴더 | 키 | 정답 | 단독 평균 | 같음/중/아님 | 정답 일치 | 결함 표시 | 출처 |'); W('|---|---|---|---|---|---|---|---|')
S={}
for k in KEYS:
    key=k['key']; rs=R[key]; g=[r['grade'] for _,_,r in rs]; S[key]=round(sc(rs),3)
    W(f"| {k['folder']} | {key} | {k['answer']} | **{sc(rs):.3f}** | {g.count('수능 같음')}/{g.count('중')}/{g.count('수능 아님')} | {sum(r['answer']==k['answer'] for _,_,r in rs)}/8 | {dict(dc(rs)) or '없음'} | {k['src']} |")
W('\n## b. 평가 이유 전부\n')
for k in KEYS:
    key=k['key']; W(f"### {k['folder']} {key} (단독 {S[key]:.3f}, 정답 {k['answer']})")
    for run,i,r in R[key]: W(f"- r{run}-{i} [{r['grade']}] 답 {r['answer']} 결함 {r.get('defects') or '없음'}: {r['reason']}")
open(C+'aggregate-out.md','w',encoding='utf8').write('\n'.join(O)+'\n'); json.dump(S,open(C+'SCORES-humanities.json','w'),ensure_ascii=False,indent=1); print('\n'.join(O[:12]))
