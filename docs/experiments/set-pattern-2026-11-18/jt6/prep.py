# jt6 재료 조립 (jt4b/prep.py 방식). 대상 기출 자신의 손 설계도·그 쌍둥이 언급 줄은 뺀다. 사용: python3 prep.py
import re, os
TG='docs/handoffs/strategy/twin-gen'; SP='docs/experiments/set-pattern-2026-11-18'; OUT=SP+'/jt6'
W={'noja16':dict(orig=SP+'/noja1/ORIG.md',ex=['docs/handoffs/strategy/twin-gongsi12/BP-gen.md','docs/handoffs/strategy/twin-drug19/BP-gen.md'],
      exw=['노자','왕부지','설혜','오징'], rw=['노자','왕부지','설혜','오징','아리스토텔레스','루터','아퀴나스','jt3','jt2','[다]']),
   'gongsi12':dict(orig=SP+'/gen1/ORIG.md',ex=['docs/handoffs/strategy/twin-noja16/BP-gen.md','docs/handoffs/strategy/twin-drug19/BP-gen.md'],
      exw=['공시','정보수령자','시장질서','내부자','차수'], rw=['공시','정보수령자','시장질서','내부자','차수','사기 취소','매매','jt4','L1b','K1','촬영','청소기','상가','냉각기'])}
_L=open(TG+'/jt6/RULES-8-general.md',encoding='utf8').read().split('\n')
STRIPPED=[(1,_L[0])]  # 12-04 Ghootae 결정: 제목 1행만 뺌(3행은 대상 기출 이름 없는 '## 8.' 머리라 그대로 둠; 원본 파일 불변)
GEN='\n'.join(_L[1:]).strip()  # jt6a: 두 대상 같은 입력, 낱말 걸러내기 없음
for tgt,c in W.items():
    d=f'{OUT}/{tgt}'; os.makedirs(d,exist_ok=True); os.makedirs(d+'/bp-api',exist_ok=True); log=[('RULES 원본 행 제거 %d행'%n,t) for n,t in STRIPPED]
    open(f'{d}/RULES.txt','w',encoding='utf8').write(GEN)
    # 형식 예시
    exs=[]
    for p in c['ex']:
        out=[]
        for l in open(p,encoding='utf8').read().split('\n'):
            if any(w in l for w in c['exw']): log.append(('예시 줄 제거 '+p.split('/')[-2],l[:70])); continue
            if tgt=='noja16' and 'twin-gongsi12' in p:
                l2=l.replace(' (jt2 [다]처럼 지문 한 문단만으로 거짓이 드러나는 명제 거짓과 구별.)','')
                l2=re.sub(r' jt4 새 판들은 시점 순서만[^\n]*?원본에 가장 가까웠다\.','',l2).replace('(12-03 jt4 뒤 고침)','(12-03 고침)')
                if l2!=l: log.append(('예시 구절 제거 gongsi12',l[:70])); l=l2
            out.append(l)
        exs.append('\n'.join(out).strip())
    nm=['공시 12 설계도' if 'gongsi' in c['ex'][0] else '노자 16 설계도']
    # 번호만 붙인 형식 예시 (대상 이름 노출 방지: 기출 이름을 '기출 가', '기출 나'로)
    open(f'{d}/EX1.txt','w',encoding='utf8').write(exs[0]); open(f'{d}/EX2.txt','w',encoding='utf8').write(exs[1])
    open(f'{d}/ORIG.txt','w',encoding='utf8').write(open(c['orig'],encoding='utf8').read().strip())
    open(f'{d}/cuts.md','w',encoding='utf8').write(f'# {tgt} 뺀 줄 기록 (jt6a: RULES 는 RULES-8-general.md 전문, 걸러내기 없음; 형식 예시만 걸러냄)\n\n'+'\n'.join(f'- [{k}] {v}' for k,v in log)+'\n')
    ORIGT=open(f'{d}/ORIG.txt',encoding='utf8').read().strip()
    prompt=("너는 수능 국어 독서 영역 출제 연구자다. [원본 문항]은 수능 기출이다. 이 문항의 쌍둥이(주제가 다른 같은 짜임의 문항)를 만들 수 있게 생성용 설계도를 쓴다. [형식 예시]는 다른 두 기출의 설계도다. 같은 절(A~I)과 같은 깊이로 쓰되, 내용은 이 원본에서만 끌어낸다. 정답은 원본 문항을 직접 풀어 확인한다.\n"
     "H절은 [규칙] 8절의 선지 분해 절차를 따른다: 정답·경쟁 선지를 조각 명제로 쪼개고 → 조각마다 출처(지문 몇째 문단 / 〈보기〉)·참거짓 → 거짓 자리 → 추상 구조 → 역할 문장 → 거짓을 지우는 데 필요한 것(지문만 / 〈보기〉만 / 둘 다) → 실제 판단 종류(겉모양이 아니라 학생이 내리는 판단) → 미끼(정답 착각이 자연스러운 이유). 경쟁 선지는 '맞는데 틀려 보이는 선지' 하나를 골라 같은 방식으로 쪼갠다. 계산이 있으면 대상마다 계산을 적는다.\n"
     "I절은 〈보기〉 크기(표면 행·칸 수, 머리 문장 수; 이야기면 인물·사건·문장·글자 수)와 칸·사건 → 선지 대응을 적는다.\n"
     "출력 형식: '## A. 한 줄 설계' ~ '## I. 〈보기〉 크기'.\n"
     f"[원본 문항] {ORIGT} [규칙] {GEN} [형식 예시 1] {exs[0]} [형식 예시 2] {exs[1]}")
    open(f'{d}/bp-api/prompt-c1.txt','w',encoding='utf8').write(prompt)
    print(tgt,'RULES',len(GEN),'예시',[len(x) for x in exs],'prompt',len(prompt),'뺀 줄',len(log))
