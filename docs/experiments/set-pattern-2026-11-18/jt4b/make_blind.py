# jt4b 블라인드 채점 (2026-12-03). jt4/make_blind.py 복사: 문항 목록·seed 만 바꿈. 아래는 jt4 원문 주석.
# jt4 블라인드 채점 (2026-12-03). jt3/make_blind.py 복사: 문항 목록·seed·폴더만 바꿈(공시 원본은 [n문단] 표지를 뺌: 생성 판엔 없어 출처가 드러나므로). 아래는 jt3 원문 주석.
# jt3 블라인드 채점 (2026-12-03). jt2/make_blind.py 복사: 문항 목록·seed·폴더 경로만 바꿈. 아래는 jt2 원문 주석.
# jt2 블라인드 채점 (2026-12-03). short1/make_blind.py 의 풀이지 머리말·RULE·CODEX-PROMPT·run_eval.sh 문안은 그대로, 문항 목록만 교체.
# 문항: 노자 원본, 손 v3, A-SOL, A-ASTRA, B-ASTRA (B-SOL 은 쓰기 단계 형식 실패로 문항이 없어 제외). 폴더 Q01~, seed 20261460.
import json, os, re, random, shutil
HERE=os.path.dirname(os.path.abspath(__file__)); OUTD=HERE+'/blind'; SP=os.path.abspath(HERE+'/..')+'/'; HD=os.path.abspath(SP+'../../handoffs/strategy/twin-gen/HAND-noja-ga-na')+'/'
ITEMS=[]
def sec(t,h):
    m=re.search(r'^## '+h+r'[^\n]*\n([\s\S]*?)(?=\n## |\Z)',t,re.M); assert m,h; return m.group(1).strip()
def item(key,cell,kind,path,ans):
    t=open(path,encoding='utf8').read(); P=re.sub(r'(?m)^\[\d+문단\] ','',sec(t,'지문').replace('**',''))
    q=sec(t,'문항').replace('**','').split('\n정답:')[0].strip().replace(' [3점]','')
    lines=q.split('\n'); lines[0]='**[문항 1]** '+lines[0].strip()
    blk='\n'.join(lines).rstrip()+'\n\n---\n'
    ITEMS.append(dict(key=key,cell=cell,kind=kind,passage=P,block=blk,answer=ans,img=None,reading=False,src=os.path.relpath(path,SP+'../..')))
item('G-orig','공시 12번 원본','원본',SP+'loop1/ORIG.md','⑤')
item('NFIN1','jt1 사기 취소 판','API(jt1)',SP+'jt1/N1/fix/fix-response.md','⑤')
item('JT4-L2','jt4 L2 최종판','API(jt4)',SP+'jt4/L2/chosen.md','⑤')
item('L1b','L1b','API(jt4b)',HERE+'/L1b/chosen.md','⑤')
item('L2b','L2b','API(jt4b)',HERE+'/L2b/chosen.md','⑤')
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
random.seed(20261490); order=list(range(len(ITEMS))); random.shuffle(order)
KEYMD=['# KEY (jt4b 블라인드, 2026-12-03)\n','| 폴더 | 키 | 구분 | 정답 | 글자 수 | 근거 |','|---|---|---|---|---|---|']; KEYJ=[]
for pos,idx in enumerate(order,1):
    it=ITEMS[idx]; key=f'Q{pos:02d}'; D=OUTD+f'/{key}/'; os.makedirs(D,exist_ok=True)
    txt=hdr(it)+f"\n# 지문\n\n## 지문\n{it['passage']}\n\n## 문항\n{it['block']}"
    open(D+'BLIND.md','w',encoding='utf8').write(txt)
    open(D+'CODEX-PROMPT.md','w',encoding='utf8').write(prompt(it))
    open(D+'run_eval.sh','w').write(f'''#!/bin/zsh
# 평가자 4명 × 2회차(r1·r2) 병렬. 회차·평가자마다 새 임시 폴더(BLIND.md만). 판정 모델 codex gpt-6.1-sol.
H=$(cd $(dirname $0) && pwd)
for r in 1 2; do for i in 1 2 3 4; do
  T=$(mktemp -d /tmp/jt4b{key}r$r$i.XXXX); cp $H/BLIND.md $T/; :
  (cd $T && codex exec -m gpt-6.1-sol -s read-only --skip-git-repo-check --ephemeral -C $T -o $T/answer.md - < $H/CODEX-PROMPT.md > $T/log.txt 2>&1; echo "{key} r$r-$i exit=$?"; cp $T/answer.md $H/REPORT-eval-r$r-$i.md) &
done; done
wait
''')
    os.chmod(D+'run_eval.sh',0o755)
    KEYJ.append(dict(folder=key,key=it['key'],cell=it['cell'],kind=it['kind'],answer=it['answer'],hasImage=False,chars=len(txt),src=it['src']))
    KEYMD.append(f"| {key} | {it['key']} | {it['kind']} | {it['answer']} | {len(txt)} | {it['src']} |")
open(OUTD+'/KEY.md','w',encoding='utf8').write('\n'.join(KEYMD)+'\n'); json.dump(KEYJ,open(OUTD+'/KEY.json','w'),ensure_ascii=False,indent=1)
print('\n'.join(KEYMD))
