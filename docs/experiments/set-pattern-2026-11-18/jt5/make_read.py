# jt5 10단계 읽기 묶음. 원본(ORIG) + C1·C2 를 가/나로 섞음(random.seed(20261500)). 정답·검사·출처 없음.
import random, re, sys
sys.path.insert(0,'docs/experiments/set-pattern-2026-11-18/jt5'); from common import sec
J='docs/experiments/set-pattern-2026-11-18/jt5'; SP='docs/experiments/set-pattern-2026-11-18'
orig=open(J+'/ORIG.txt',encoding='utf8').read().strip()
random.seed(20261500); pans=['C1','C2']; random.shuffle(pans); lab=dict(zip(['가','나'],pans))
out=['# 읽기 묶음 jt5: 과학 계산형(약물 19번) 쌍둥이 비교 (Ghootae 용, 블라인드)\n','맨 앞은 원본(수능 기출)입니다. 그 아래 가·나는 새로 만든 문항입니다(순서는 섞음). 정답·검사 결과·출처는 적지 않았습니다. 다 읽고 맨 끝 빈 칸을 채워 주세요.\n','---\n','## 원본\n',orig,'\n---\n']
stem='윗글을 바탕으로 〈보기〉를 탐구한 내용으로'
for k,p in lab.items():
    s=open(f'{J}/{p}/chosen.md',encoding='utf8').read(); psg=sec(s,'## 지문'); it=sec(s,'## 문항')
    out+= [f'## {k}\n',f'### 지문\n',psg,'\n### 문항\n',it,'\n---\n']
out+=['## 답하기\n','- 순서(좋은 것부터): ___','- 원본에 근접한 것: ___','- 판마다 이상한 곳 한 줄: 가 — ___ / 나 — ___','- 한 줄 이유: ___\n']
open(SP+'/READ-jt5-ghootae.md','w',encoding='utf8').write('\n'.join(out))
open(J+'/KEY-read.md','w',encoding='utf8').write('# KEY-read (seed 20261500) — Ghootae 읽기 뒤에만 열 것\n\n'+'\n'.join(f'- {k} = {p}' for k,p in lab.items())+'\n')
# 검증
for k,p in lab.items():
    s=open(f'{J}/{p}/chosen.md',encoding='utf8').read(); psg=sec(s,'## 지문'); it=sec(s,'## 문항'); first=psg.split('\n\n')[0][:40]
    print(k,p,'발문 수',it.count(stem),'지문 첫 문단이 문항에 포함',first in it,'전체 발문 총수(읽기 파일 가 구간)')
t=open(SP+'/READ-jt5-ghootae.md',encoding='utf8').read()
print('파일 전체 발문 수(원본 포함)',t.count(stem),'; 정답 낱말',('## 정답' in t),('분해표' in t))
