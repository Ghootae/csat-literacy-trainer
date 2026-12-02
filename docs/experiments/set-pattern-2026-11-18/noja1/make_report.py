# noja1 보고서 생성 (측정만). 실행: python3 make_report.py → ../REPORT-noja1.md, ../REPORT-noja1-human.md
import json,re,os
H=os.path.dirname(os.path.abspath(__file__))+'/'; SP=H+'../'
rd=lambda p:open(H+p,encoding='utf8').read()
sec=lambda t,h:(re.search(rf'## {h}\s*\n+([\s\S]*?)(?=\n## |\Z)',t) or [None,'(없음)'])[1].strip()
def bogi_of(q):
    ls=[l[1:].strip() for l in q.split('\n') if l.startswith('>')]; return ' '.join(l for l in ls if l and l!='〈보기〉')
def stem_of(q): return q.strip().split('\n')[0].strip()
def opts_of(q): return '\n'.join(l.rstrip() for l in q.split('\n') if l[:1] in '①②③④⑤' and l[1:2]==' ')
G={n:(rd(f'G{n}/call1-response.md'),rd(f'G{n}/call2-response.md')) for n in (7,8)}
F={n:rd(f'F{n}/fix-response.md') for n in (7,8)}; S={n:rd(f'S{n}/trim-response.md') for n in (7,8)}
Gp={n:sec(G[n][0],'지문') for n in G}; Fp={n:sec(F[n],'지문') for n in F}
Gq={n:sec(G[n][1],'문항') for n in G}; Fq={n:sec(F[n],'문항') for n in F}
gb={n:bogi_of(Gq[n]) for n in G}; fb={n:bogi_of(Fq[n]) for n in F}; sb={n:sec(S[n],'〈보기〉').replace('\n',' ') for n in S}
# 사용량
us={}; tot=dict(i=0,o=0,r=0,calls=0)
for d in ('G7','G8','F7','F8','S8'):
    for e in json.load(open(H+d+'/usage.json')):
        u=e['usage']; us.setdefault(d,[]).append(e); tot['i']+=u['input_tokens']; tot['o']+=u['output_tokens']; tot['r']+=u['output_tokens_details']['reasoning_tokens']; tot['calls']+=1
usage_lines='\n'.join(f"- {d}: "+', '.join(f"{e['stage']} 입력 {e['usage']['input_tokens']:,} / 출력 {e['usage']['output_tokens']:,}(추론 {e['usage']['output_tokens_details']['reasoning_tokens']:,}), {e['seconds']}초" for e in us[d]) for d in us)
# 집계 파싱
def parse(r):
    t=open(H+f'r{r}/aggregate-out.md',encoding='utf8').read(); a=t.split('## a.')[1].split('\n## b.')[0]
    rows=[l for l in a.split('\n') if l.startswith('| M') or l.startswith('| N')]; return t,[[c.strip() for c in l.strip('|').split('|')] for l in rows]
t1,r1=parse(1); t2,r2=parse(2)
tab=lambda rows:'| 폴더 | 키 | 구분 | 정답 | 평균 | 같음/중/아님 | 정답 일치 | 결함 표시 |\n|---|---|---|---|---|---|---|---|\n'+'\n'.join('| '+' | '.join(r)+' |' for r in rows)
b1=t2.split('## b1.')[1].split('\n## b2.')[0].split('\n',2)[2].strip(); b2=t2.split('## b2.')[1].split('\n## b3.')[0].split('\n',1)[1].strip()
b2r1=t1.split('## b2.')[1].split('\n## b3.')[0].split('\n',1)[1].strip()
bad=t2.split('## b3.')[1].split('\n## c.')[0].split('\n',1)[1].strip(); bad1=t1.split('## b3.')[1].split('\n## c.')[0].split('\n',1)[1].strip()
def reasons(t,folder,idx):
    s=t.split('### '+folder)[1].split('\n### ')[0]; L=[l for l in s.split('\n') if l.startswith('- r')]
    return [l for l in L if any(l.startswith(f'- r{i} ') for i in idx)]
REP={'M04':('SHORT7',['1-1','2-2','2-3']),'M01':('SHORT8',['1-3','2-2','2-4']),'M05':('GEN7',['2-1','2-2','2-3']),'M02':('GEN8',['2-1','2-2','2-3']),'M03':('K-top-noja16 원본',['2-1','2-2','2-3'])}
rep='\n'.join(f"**{nm} ({f})**\n"+'\n'.join(reasons(t2,f,ix)) +'\n' for f,(nm,ix) in REP.items())
# 7b
def nb(s): return len(s)
q7b='| 문항 | 지문 글자 수 | 〈보기〉 글자 수 | 〈보기〉 길이(GEN 대비) | 새 해석자(사람) | 비고 |\n|---|---|---|---|---|---|\n'
rows=[]
for n,nm in ((7,'페인'),(8,'하비')):
    rows+= [f"| GEN{n} | {nb(Gp[n])} | {nb(gb[n])} | 기준 | — | — |",
            f"| FIX{n} | {nb(Fp[n])} | {nb(fb[n])} | {nb(fb[n])-nb(gb[n]):+d} → {'〈보기〉 길어짐' if nb(fb[n])>nb(gb[n]) else '길어지지 않음'} | 없음(짝 밖 인물 추가 아님) | 지문 {'5문단 문장 4개 고침' if n==7 else '바꾸지 않음'} |",
            f"| SHORT{n} | {nb(Fp[n])} | {nb(sb[n])} | {nb(sb[n])-nb(gb[n]):+d} → 길어지지 않음 | 없음(짝 밖 인물 추가 아님) | {'줄일 것 없음(FIX 그대로)' if n==7 else '줄이기 호출 1번'} |"]
q7b+='\n'.join(rows)
newsent=sec(F[7],'바꾼 곳'); newsent_p='\n\n'.join(b for b in newsent.split('\n\n') if b.startswith('**지문'))
# 7c 인물
PEOPLE={7:['슈트라우스','스피노자','제퍼슨','루이스'],8:['마르크스','로빈슨','엥겔스','룩셈부르크','하인리히']}
def people(n,P):
    out=[]; paras=[p for p in P.split('\n\n')]
    for nm in PEOPLE[n]:
        ps=[p for p in paras if nm in p]
        out.append(f"- **{nm}**: "+(' / '.join(f"[문단 {paras.index(p)+1}] {p}" for p in ps) if ps else '(지문에 없음)'))
    return '\n'.join(out)
S7n,S8n='토머스 페인','데이비드 하비'
fact=f"### 쌍둥이 7 (SHORT7 = FIX7 지문)\n지문에 나온 인물: 슈트라우스, 스피노자, 제퍼슨, 루이스(지문 5개 문단 중 해당 문단 전문). 〈보기〉 인물: 페인.\n\n{people(7,Fp[7])}\n- **페인(〈보기〉)**: {sb[7]}\n\n### 쌍둥이 8 (SHORT8 = FIX8 = GEN8 지문)\n지문에 나온 인물: 마르크스, 로빈슨, 엥겔스, 룩셈부르크, 하인리히. 〈보기〉 인물: 하비.\n\n{people(8,Fp[8])}\n- **하비(〈보기〉, 줄인 판)**: {sb[8]}\n"
# 주제
topic={n:sec(G[n][0],'고른 주제와 이유') for n in G}
comp={n:sec(G[n][1],'경쟁 선지') for n in G}; compf={n:sec(F[n],'경쟁 선지') for n in F}
ans={n:sec(G[n][1],'정답') for n in G}; ansf={n:sec(F[n],'정답') for n in F}
diag={n:sec(F[n],'진단') for n in F}; chg={n:sec(F[n],'바꾼 곳') for n in F}; cut=sec(S[8],'뺀 것')
full=lambda n:f"**지문**\n\n{Fp[n]}\n\n**문항**\n\n{stem_of(Fq[n])}\n\n> 〈보기〉\n>\n> {sb[n]}\n\n{opts_of(S[n]) if False else opts_of(sec(S[n],'선지'))}\n\n정답: {sec(S[n],'정답')}\n\n**경쟁 선지**\n\n{compf[n]}\n"
v=[l for l in b1.split('\n')]
gate=lambda k:[l for l in v if k in l][0].lstrip('- ')
j_move=gate('다른 기출로 옮겨짐').split('**')[1]; j_eff=gate('절차 효과').split('**')[1]
cost=f"호출 {tot['calls']}번(생성 4, 고치기 2, 줄이기 1·SHORT7은 호출 안 함), 입력 {tot['i']:,} 토큰, 출력 {tot['o']:,} 토큰(추론 {tot['r']:,} 포함). 단가 기록이 없어 금액 환산 못 함(이전 보고서와 같음). 호출당 실측 토큰은 loop1·short1 의 같은 모델 호출과 같은 규모이고, 상한 $3 안으로 본다. 블라인드 codex 64회(1회차 24 + 2회차 40)는 0원."
# 보고서 1: Desktop
D=f"""# REPORT-noja1 (측정만)

노자 16번 쌍둥이 둘, 생성→블라인드→고치기→줄이기→블라인드. 지시문 docs/handoffs/strategy/twin-noja16/CLI-noja1-full.md. 판정 기준은 지시문 7에 미리 적힌 대로이며 고치지 않았다.

## 0. 실행 조건과 실제 경로
- 모델: 생성·고치기·줄이기 gpt-6.2-sol(reasoning high, 재시도 없음). 평가자 codex gpt-6.1-sol, 문항당 4명 × 2번 = 8회.
- 원본: docs/experiments/set-pattern-2026-11-18/noja1/ORIG.md (블라인드 키 K-top-noja16, 정답 ⑤). 설계도 BP = twin-noja16/BP-gen.md, 목록 = twin-gongsi12/FIX-CHECKLIST.md(둘 다 noja1/BP.md, CHECKLIST.md 와 cmp 로 같음 확인).
- 이어 돌리기: 지시문 0a 대로 1단계(ORIG), 2단계(G7·G8 호출 1·2), 3단계 폴더 만들기까지 이미 있어 생성은 다시 부르지 않았다. 이번 세션이 한 일 = 3단계 평가부터.
- 사용량: {cost}
{usage_lines}
- 지시문 4단계 수정: (가)(나)(다) 세 곳을 그대로 바꿈. 발문의 {{S}} 는 문항 발문에서 읽어 넣음(F7 = 토머스 페인, F8 = 데이비드 하비). noja1/fix.mjs.
- 5단계: SHORT7 은 FIX7 〈보기〉 {nb(fb[7])}자 ≤ LIMIT {nb(gb[7])}자라 호출하지 않고 FIX7 을 그대로 씀("줄일 것 없음"). SHORT8 은 FIX8 {nb(fb[8])}자 > LIMIT {nb(gb[8])}자라 호출, 결과 {nb(sb[8])}자. 〈보기〉 글자 수는 라벨 '〈보기〉'를 뺀 본문(공백 포함)을 noja1/bogi.py 로 셌다.
- 출처 낱말 grep: 1회차·2회차 모두 지시문 목록(+ 노자 지시문의 추가 낱말)으로 확인. 걸린 곳은 원본 지문 본문의 "생성"(2문단)·"수정"(선지 ③), "노자"·"왕부지"(예외로 지시문이 허용)뿐이고 GEN·FIX·SHORT 낱말은 풀이지에 없었다. 풀이지의 `**[문항 1]**` 는 이전 회차와 같은 머리 표시이다.
- 약어: SP=docs/experiments/set-pattern-2026-11-18, OUT=SP/noja1.

## 1. 1회차 (원본·GEN7·GEN8)
{tab(r1)}

바닥 여부: 셋 다 바닥 아님(수능 아님 0/8, 정답 일치 8/8). 정답이 아닌 답을 고른 회차: {bad1}

지적 계열 회차 수(낱말 기준):

{b2r1}

## 2. 2회차 (SHORT7·SHORT8·GEN7·GEN8·원본)
{tab(r2)}

### 미리 정한 판정
{b1}

정답이 아닌 답을 고른 회차: {bad}

지적 계열 회차 수(낱말 기준, ④ 칸은 "④" 글자가 이유에 들어간 회차 수, 원본의 경쟁 선지 번호도 ④):

{b2}

### 1회차 → 2회차 GEN 점수 변화
GEN7 {r1[1][4]} → {r2[4][4]}, GEN8 {r1[2][4]} → {r2[1][4]}, 원본 {r1[0][4]} → {r2[2][4]}. 1·2회차 원본 차이 0.

## 3. 함께 적기 (측정)
### 생성기가 고른 주제와 해석자
**G7**
{topic[7]}

호출 2 에서 〈보기〉 인물 S 는 라이마루스가 아니라 토머스 페인으로 잡혔다(호출 1 의 S 와 달라짐; 다시 생성하지 않음). 생성기 정답 {ans[7]}, 경쟁 선지:
{comp[7]}

**G8**
{topic[8]}

호출 2 에서 S 는 베른슈타인이 아니라 데이비드 하비로 잡혔다(같은 이유로 다시 생성하지 않음). 생성기 정답 {ans[8]}, 경쟁 선지:
{comp[8]}

### 고치기 진단과 '## 바꾼 곳' 전문
**FIX7 진단**
{diag[7]}

**FIX7 바꾼 곳**
{chg[7]}

**FIX8 진단**
{diag[8]}

**FIX8 바꾼 곳**
{chg[8]}

### 줄이기 '## 뺀 것'
- SHORT7: 줄일 것 없음(호출하지 않음).
- SHORT8:
{cut}

### 고른 답이 정답 아닌 회차와 이유
1회차: {bad1} / 2회차: {bad}

## 4. 7b 품질 점검 (측정만)
{q7b}

고치며 새로 넣은 지문 문장 전문(FIX7 지문 5문단 4문장; FIX8 은 지문을 바꾸지 않음):

{newsent_p}

## 5. 7c 사실 확인용 목록 (측정만, API 쓰지 않음)
지문이 그 사람의 견해라고 쓴 문장은 인물이 나오는 문단 전체로 옮겼다. 루이스 문단은 FIX7 판이다(GEN7 판은 위 '바꾼 곳'의 전 문장).
{fact}

## 6. 평가 이유 전부
1회차: {SP}noja1/r1/aggregate-out.md, 2회차: {SP}noja1/r2/aggregate-out.md (평가자 8회 이유 전부).

## 7. 파일
- OUT/ORIG.md, G7·G8(호출 1·2 프롬프트·응답·usage), F7·F8, S7·S8, r1·r2(풀이지·KEY·평가 8회 REPORT-eval-*·aggregate-out.md), gen.mjs, fix.mjs, trim.mjs, make_blind.py, aggregate.py, bogi.py, make_report.py.
"""
D=D.replace('{SP}','docs/experiments/set-pattern-2026-11-18/')
open(SP+'REPORT-noja1.md','w',encoding='utf8').write(D)
# 보고서 2: 인간용
Hm=f"""# REPORT-noja1-human (노자 16번 쌍둥이, 굳힌 절차 전체 한 번에)

## 판정 (미리 정한 기준대로)
- **다른 기출로 옮겨짐: {j_move}** (SHORT7·SHORT8 둘 다 "원본 수준"이 아니다.)
- **절차 효과: {j_eff}** (고친 뒤 줄인 판 − 생성 판 평균 {(float(r2[3][4].strip('*'))-float(r2[4][4].strip('*'))+float(r2[0][4].strip('*'))-float(r2[1][4].strip('*')))/2:+.3f}, 기준은 ±0.25)

## 1. 개요
1) **목적**: 공시(법 지문)에서 굳힌 절차 "생성 → 채점 → 고치기 → 줄이기 → 채점"이 인문 입장 짝(노자 16번, 왕부지가 노자·설혜를 평가하는 문항)에서도 원본 수준까지 가는지 본다. 생성기가 주제를 직접 골랐다(노자 해석사는 뺌).
2) **결과**: 원본 노자 문항은 평가자 8명 모두 "수능 같음"이라 2.00점이다. 생성 판 둘(기독교 복음서 해석사·마르크스 『자본』 해석사)은 1.00점이고, 고치고 줄인 뒤에도 1.25점(SHORT7)과 1.00점(SHORT8)에 머물렀다. 정답을 틀린 회차는 하나도 없고 "수능 아님"도 없다. 평가 이유는 대부분 "중"이고, 이유는 "추론 부담이 낮다·단순 대응" 계열이다. 결함 ㉳(정답 외 선지에 이의 여지)는 SHORT7 1회차(r2-2)에만 나왔다.
3) **다음 스텝**: 내용 판단은 웹·Ghootae 가 한다. 아래 본문에 판단이 필요한 대목(해석자 실제 견해, 새 문장)을 정리해 두었다.

## 2. 점수표
**1회차 (원본·GEN7·GEN8)**

{tab(r1)}

**2회차 (SHORT7·SHORT8·GEN7·GEN8·원본)**

{tab(r2)}

## 3. 본문

### 3-1. 생성 판이 원본에 못 미쳤다 (미해결)
어떤 문제가: 원본은 2.00인데 두 생성 판은 둘 다 1.00. 이유를 보면 GEN7 은 "정답 ⑤가 루이스의 기적 옹호만 확인하면 쉽게 배제됨(㉲ 7/8)", GEN8 은 "나머지 선지가 지문과 〈보기〉의 직접 대응"이라는 말이 많았다.
어떤 과정: 평가 이유로 고치기(FIX7, FIX8) → 〈보기〉 줄이기(SHORT8만, SHORT7은 이미 짧아 그대로).
어떤 결과: 고치기 진단은 둘 다 T1·T5·T6 계열(FIX7) / T2·T5·T6 계열(FIX8)에 해당했다고 했다. 고친 뒤 SHORT7 은 1.25로 조금 올랐고(수능 같음 2회) SHORT8 은 1.00 그대로다. 평균 변화 +0.125라 기준(0.25) 아래, 판정은 "효과 없음".

**(판단 필요) 점수가 공시처럼 오르지 않은 이유**: 이 보고서는 원인을 판단하지 않는다. 다만 SHORT8 평가 이유 8개 중 6개가 "단순 대응·대조" 계열 낱말을 쓴다(GEN8 은 1개). 줄이기가 〈보기〉를 줄이며 오히려 대조가 쉬워졌다는 해석이 가능한지는 웹·Ghootae 가 본다.

### 3-2. 경쟁 선지 ④를 짚는 평가가 SHORT7 에서 늘었다 (참고)
원본은 평가 이유 8개 중 ④를 짚은 것이 0개다. SHORT7 은 4개가 "③·④는 구별하게 하지만 ⑤는 쉽게 배제된다"는 꼴이고, 그중 1개(r2-2)는 ④도 이의 제기 여지가 있다며 결함 ㉳를 표시했다.

### 3-3. 고른 주제와 해석자
- G7: 신약 복음서의 기적·부활 해석사. 해석자 루이스(P), 제퍼슨(Q), 스피노자(R), 〈보기〉 인물은 호출 1 에서 라이마루스였는데 호출 2 에서 토머스 페인으로 바뀜.
- G8: 마르크스 『자본』 해석사. 하인리히(P), 엥겔스(Q), 룩셈부르크(R), 〈보기〉 인물은 호출 1 베른슈타인 → 호출 2 데이비드 하비. 지문에는 로빈슨도 나온다.
- 생성기가 정한 정답은 둘 다 ⑤, 경쟁 선지는 둘 다 ④(원본의 경쟁 선지도 ④).
- FIX8 은 지문을 바꾸지 않았고 〈보기〉와 선지 ①②③⑤만 고쳤다. FIX7 은 지문 5문단(루이스) 네 문장과 〈보기〉·선지를 고쳤다.

### 3-4. 품질 점검 (측정)
{q7b}

〈보기〉 길어짐 표시: FIX8(309자, GEN8 300자 대비 +9). 짝 밖 인물 추가: 없음. 고치며 새로 넣은 지문 문장(FIX7 5문단):

{newsent_p}

### 3-5. 사실 확인용 목록 (Ghootae 가 실제 견해와 맞는지 보는 용)
{fact}

## 4. 쌍둥이 전문 (SHORT7, SHORT8)

### SHORT7 (고친 뒤 줄이기 호출 없음, 〈보기〉 {nb(sb[7])}자)
{full(7)}
### SHORT8 (〈보기〉 {nb(sb[8])}자, 줄이며 뺀 것: {cut.replace(chr(10),' ')})
{full(8)}
## 5. 평가 이유 대표 3개씩 (2회차 원문)
{rep}
(선택 방식: SHORT7 은 수능 같음 1개·㉳ 표시 1개·단순 대조 1개, 나머지는 회차 앞쪽에서 3개. 전부는 r2/aggregate-out.md.)

## 6. 다음 스텝 표
| 할 일 | 외부 전송 | 사용자 판단 |
|---|---|---|
| 지문·〈보기〉의 인물 견해가 실제와 맞는지 확인(3-5 목록) | 없음 | 필요 |
| 점수가 오르지 않은 원인 판단(줄이기 효과, 선지 직접 대응, ④ 지적) | 없음 | 필요 |
| 노자에도 절차를 다시 돌릴지, 다른 기출로 갈지 | 해당 시 유료 API | 필요 |
"""
open(SP+'REPORT-noja1-human.md','w',encoding='utf8').write(Hm)
print(len(D),len(Hm),'\n',cost,'\n',j_move,j_eff)
