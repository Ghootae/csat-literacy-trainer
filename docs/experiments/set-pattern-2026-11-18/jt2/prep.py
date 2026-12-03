# jt2 재료 조립: RULES, BP(전문·C·D·F·G절), ORIG. 손 견본은 넣지 않는다.
import re,sys
TG='docs/handoffs/strategy/twin-gen'; TN='docs/handoffs/strategy/twin-noja16'; SP='docs/experiments/set-pattern-2026-11-18'; OUT=SP+'/jt2'
rl=open(TG+'/RULES-joint-twin-v1.md',encoding='utf8').read().split('\n')
s2=[i for i,l in enumerate(rl) if l.startswith('## 2. 일반 규칙')][0]; s3=[i for i,l in enumerate(rl) if l.startswith('## 3. ')][0]
s7=[i for i,l in enumerate(rl) if l.startswith('## 7. 개요 먼저')][0]
sec2='\n'.join(rl[s2:s3]).rstrip()
tbl=[];started=False
for l in rl[s7:]:
    if l.startswith('|'): started=True; tbl.append(l)
    elif started: break
RULES=sec2+'\n\n## 7. 개요 먼저 절차 (표)\n\n'+'\n'.join(tbl)
open(OUT+'/RULES.txt','w',encoding='utf8').write(RULES)
bl=open(TN+'/BP-gen.md',encoding='utf8').read().split('\n')
drop=[l for l in bl if l.startswith('| (가)(나) 두 편 대신 **한 편(5~6문단)**으로 써도 된다')]
assert len(drop)==1, drop
bl=[l for l in bl if l not in drop]
BP='\n'.join(bl).strip(); open(OUT+'/BP.txt','w',encoding='utf8').write(BP)
# C·D·F·G절
idx=[(i,l) for i,l in enumerate(bl) if l.startswith('## ')]
keep=[];
for k,(i,l) in enumerate(idx):
    end=idx[k+1][0] if k+1<len(idx) else len(bl)
    if re.match(r'## [CDFG]\.',l): keep.append('\n'.join(bl[i:end]).rstrip())
open(OUT+'/BP-CDFG.txt','w',encoding='utf8').write('\n\n'.join(keep))
open(OUT+'/ORIG.txt','w',encoding='utf8').write(open(SP+'/noja1/ORIG.md',encoding='utf8').read().strip())
for n in ['RULES','BP','BP-CDFG','ORIG']: print(n,len(open(OUT+f'/{n}.txt',encoding='utf8').read()))
# 개요 검토 고정 질문(OUTLINE-REVIEW-REQUEST.md 코드 블록, 이름 일반화)
rq=open('docs/handoffs/strategy/twin-gen/HAND-noja-ga-na/OUTLINE-REVIEW-REQUEST.md',encoding='utf8').read()
blk=[b for b in rq.split('```') if b.strip().startswith('[검토]')][0]
qs=[l for l in blk.split('\n') if re.match(r'Q[1-7] ',l)]
print(len(qs))
for q in qs: print(q)
