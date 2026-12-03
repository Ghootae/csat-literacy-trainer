# jt4c 재료 조립 (jt4b/prep.py 복사·변경). RULES = 2절 + 8절 전문(8-1~8-9, 손 견본·jt 출력 예시·순위 서술 뺌). BP = 공시 12 설계도 전문(A~I), jt 출력 예시 구절 뺌.
# PASSAGE = jt4b/L1b/chosen.md '## 지문' 전문(그대로). OUTLINE = jt4b/L1b/outline2.md 의 '## 개요' (3)(4)(5)(6)(7)(9)(10)절. ORIG = 공시 원본(문단 표지 뺀 판).
import re
TG='docs/handoffs/strategy/twin-gen'; TW='docs/handoffs/strategy/twin-gongsi12'; SP='docs/experiments/set-pattern-2026-11-18'; OUT=SP+'/jt4c'
rl=open(TG+'/RULES-joint-twin-v1.md',encoding='utf8').read().split('\n')
ix=lambda p:[i for i,l in enumerate(rl) if l.startswith(p)][0]
s2,s3,s8=ix('## 2. 일반 규칙'),ix('## 3. '),ix('## 8. ')
sec2='\n'.join(rl[s2:s3]).rstrip()
cuts=[]; red=[]
def rep(l,a,b):
    assert a in l,(a,l); return l.replace(a,b)
for l in rl[s8:]:
    if l.startswith('jt2 대조:') or l.startswith('- [다] ⑤') or l.startswith('   - 대조 [다]'): cuts.append(l[:40]); continue
    if l.startswith('- \'관계 거짓\'은 너무 거친'): l=rep(l,'[라] ⑤도 관계(장·번호 → 교회 가르침)가 거짓이라 분류만 맞추면 통과한다.','다른 자리의 오류도 관계 차원의 거짓이면 분류만 맞추면 통과한다.')
    if l.startswith('- 새 점검(블라인드 반박)'): l=rep(l,' [다] "아퀴나스는 걸림돌로 보지 않았다", [라] "번호는 다른 번역을 찾는 데 쓴다"처럼 나오면 원본과 다른 풀이 = 실패.',' 원본과 다른 곳을 반박했다고 나오면 = 실패.')
    if l.startswith('**8-5.'): l='**8-5. 손질 (12-03)**'
    if l.startswith('- 거짓 자리는'): l=rep(l,' (공시 12 ⑤는 명제 하나 거짓이지만 〈보기〉+지문이 모두 필요. jt2 [다]는 명제 하나 거짓인데 지문만으로 지워짐 → 다름.)',' (공시 12 ⑤는 명제 하나 거짓이지만 〈보기〉+지문이 모두 필요하다.)')
    if l.startswith('**8-6.'): l='**8-6. 손질 (12-03)**'
    if l.startswith('- **개요 수정에서 거짓 명제의 내용이 바뀌는 것은 허용한다.**'): l=rep(l,' jt4 에서는 내용을 바꾼 덕에 "〈보기〉만으로 지워지던" 정답이 "둘 다 필요"로 고쳐졌다.','')
    if l.startswith('- 정답(⑤)은 두 새 판 모두'): cuts.append(l[:40]); continue
    if l.startswith('- 인물을 정해 주는 방식'): cuts.append(l[:40]); continue
    if l.startswith('**8-7.'): l='**8-7. 손질 (12-03)**'
    if l.startswith('- 가상 제도·가상 조례는 쓰지 않는다.'): l=rep(l,' (가상 조례 판은 꼴찌였다.)','')
    if l.startswith('**8-8.'): l='**8-8. 〈보기〉 읽기 쉽게 (12-03)**'
    if l.startswith('**8-9.'): l='**8-9. 〈보기〉 등장인물 수·사건 수를 원본 수준으로 (12-03)**'
    l=l.replace('(예: jt2 [라] ① — 이븐 루시드 견해를 안 읽고 루터의 반대만으로 답이 나옴)','').replace('(예: jt1 맹자 판 ①·②)','').replace(', [다] A-SOL ⑤ 분석)',')')
    red.append(l)
sec8='\n'.join(red).rstrip()
bad=re.findall(r'.{30}(?:jt\d|\[다\]|\[라\]|꼴찌|1등|A-SOL|ASTRA).{30}',sec8)
assert not bad, bad
for k in ['8-7','8-8','8-9']: assert '**'+k+'.' in sec8, k
open(OUT+'/RULES.txt','w',encoding='utf8').write(sec2+'\n\n'+sec8)
bp=open(TW+'/BP-gen.md',encoding='utf8').read(); a=' (jt2 [다]처럼 지문 한 문단만으로 거짓이 드러나는 명제 거짓과 구별.)'; assert a in bp; bp=bp.replace(a,''); cuts.append('BP H절: jt2 [다] 구절')
b2=re.search(r' jt4 새 판들은 시점 순서만[^\n]*?원본에 가장 가까웠다\.',bp); assert b2; bp=bp.replace(b2.group(0),''); cuts.append('BP H절: jt4 새 판들은 … 가장 가까웠다.')
bp=bp.replace('(12-03 jt4 뒤 고침)','(12-03 고침)'); cuts.append('BP H절: 제목 표기 "jt4 뒤" → "12-03 고침"')
assert '## I. 〈보기〉 크기' in bp and not re.search(r'jt\d|\[다\]',bp), re.findall(r'.{30}jt\d.{30}',bp)
open(OUT+'/BP.txt','w',encoding='utf8').write(bp.strip()); bl=bp.split('\n')
idx=[(i,l) for i,l in enumerate(bl) if l.startswith('## ')]; H=''
for k,(i,l) in enumerate(idx):
    end=idx[k+1][0] if k+1<len(idx) else len(bl)
    if l.startswith('## H.'): H='\n'.join(bl[i:end]).rstrip()
assert H; open(OUT+'/BPH.txt','w',encoding='utf8').write(H)
orig=open(SP+'/loop1/ORIG.md',encoding='utf8').read().strip(); orig=re.sub(r'(?m)^\[\d+문단\] ','',orig); open(OUT+'/ORIG.txt','w',encoding='utf8').write(orig)
ch=open(SP+'/jt4b/L1b/chosen.md',encoding='utf8').read()
m=re.search(r'## 지문\s*\n([\s\S]*?)(?=\n## )',ch); passage=m.group(1).strip(); open(OUT+'/PASSAGE.txt','w',encoding='utf8').write(passage)
o2=open(SP+'/jt4b/L1b/outline2.md',encoding='utf8').read(); o2=o2[o2.rfind('## 개요'):]
parts=re.split(r'(?m)^(?=### \(\d+\))',o2); d={int(re.match(r'### \((\d+)\)',p).group(1)):p.rstrip() for p in parts if p.startswith('### (')}
outline='## 개요 (발췌: (3)(4)(5)(6)(7)(9)(10)절)\n\n'+'\n\n'.join(d[n] for n in (3,4,5,6,7,9,10))
open(OUT+'/OUTLINE.txt','w',encoding='utf8').write(outline)
print('뺀 것:',cuts)
for n in ['RULES','BP','BPH','ORIG','PASSAGE','OUTLINE']: print(n,len(open(OUT+f'/{n}.txt',encoding='utf8').read()))
