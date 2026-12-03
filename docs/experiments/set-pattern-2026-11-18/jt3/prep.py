# jt3 재료 조립. RULES = 2절 전문 + 7절 표 + 8절(손 견본·jt2 출력을 가리키는 구절만 뺌: 지시문의 "손 견본·jt2 출력은 어느 생성 호출에도 넣지 않는다" 제약 우선).
import re
TG='docs/handoffs/strategy/twin-gen'; TN='docs/handoffs/strategy/twin-noja16'; SP='docs/experiments/set-pattern-2026-11-18'; OUT=SP+'/jt3'
rl=open(TG+'/RULES-joint-twin-v1.md',encoding='utf8').read().split('\n')
ix=lambda p:[i for i,l in enumerate(rl) if l.startswith(p)][0]
s2,s3,s7,s8=ix('## 2. 일반 규칙'),ix('## 3. '),ix('## 7. 개요 먼저'),ix('## 8. ')
sec2='\n'.join(rl[s2:s3]).rstrip()
tbl=[];st=False
for l in rl[s7:s8]:
    if l.startswith('|'): st=True; tbl.append(l)
    elif st: break
sec8=rl[s8:]; red=[]; cuts=[]
def rep(l,a,b):
    assert a in l,(a,l); return l.replace(a,b)
for l in sec8:
    if l.startswith('jt2 대조:') or l.startswith('- [다] ⑤') or l.startswith('   - 대조 [다]'): cuts.append(l[:30]); continue
    if l.startswith('- \'관계 거짓\'은 너무 거친'): l=rep(l,'[라] ⑤도 관계(장·번호 → 교회 가르침)가 거짓이라 분류만 맞추면 통과한다.','다른 자리의 오류도 관계 차원의 거짓이면 분류만 맞추면 통과한다.')
    if l.startswith('- 새 점검(블라인드 반박)'): l=rep(l,' [다] "아퀴나스는 걸림돌로 보지 않았다", [라] "번호는 다른 번역을 찾는 데 쓴다"처럼 나오면 원본과 다른 풀이 = 실패.',' 원본과 다른 곳을 반박했다고 나오면 = 실패.')
    l=l.replace(', [다] A-SOL ⑤ 분석)',')')
    l=l.replace('(예: jt2 [라] ① — 이븐 루시드 견해를 안 읽고 루터의 반대만으로 답이 나옴)','').replace('(예: jt1 맹자 판 ①·②)','')
    red.append(l)
sec8t='\n'.join(red).rstrip()
assert not re.search(r'jt1|jt2|\[다\]|\[라\]|A-SOL|B-ASTRA|손 3판',sec8t), re.findall(r'.{20}(?:jt1|jt2|\[다\]|\[라\]|A-SOL|B-ASTRA|손 3판).{20}',sec8t)
open(OUT+'/RULES.txt','w',encoding='utf8').write(sec2+'\n\n## 7. 개요 먼저 절차 (표)\n\n'+'\n'.join(tbl)+'\n\n'+sec8t)
bl=open(TN+'/BP-gen.md',encoding='utf8').read().split('\n')
drop=[l for l in bl if l.startswith('| (가)(나) 두 편 대신 **한 편(5~6문단)**으로 써도 된다')]; assert len(drop)==1
bl=[l for l in bl if l not in drop]; open(OUT+'/BP.txt','w',encoding='utf8').write('\n'.join(bl).strip())
idx=[(i,l) for i,l in enumerate(bl) if l.startswith('## ')]; keep=[];H=''
for k,(i,l) in enumerate(idx):
    end=idx[k+1][0] if k+1<len(idx) else len(bl); body='\n'.join(bl[i:end]).rstrip()
    if re.match(r'## [CDFG]\.',l): keep.append(body)
    if l.startswith('## H.'): H=body
assert H
open(OUT+'/BP-CDFG.txt','w',encoding='utf8').write('\n\n'.join(keep)); open(OUT+'/BPH.txt','w',encoding='utf8').write(H)
open(OUT+'/ORIG.txt','w',encoding='utf8').write(open(SP+'/noja1/ORIG.md',encoding='utf8').read().strip())
print('빼낸 줄:',cuts)
for n in ['RULES','BP','BP-CDFG','BPH','ORIG']: print(n,len(open(OUT+f'/{n}.txt',encoding='utf8').read()))
