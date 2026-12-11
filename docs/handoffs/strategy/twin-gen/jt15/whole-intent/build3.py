import re,html
def blk(path):
    t=open(path).read()
    s=t.index('**[문항 1]**'); e=t.index('## 정답')
    return t[s:e].strip()
def md(t):
    out=[];box=[]
    def flush():
        if box: out.append('<div class="bogi"><div class="bt">〈보기〉</div>'+''.join(f'<p>{x}</p>' for x in box if x)+'</div>'); box.clear()
    for line in t.split('\n'):
        raw=line.rstrip()
        if raw.startswith('>'):
            x=html.escape(raw.lstrip('> ').strip())
            if x and x!='〈보기〉': box.append(x)
            continue
        flush()
        x=html.escape(raw.strip())
        x=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',x)
        if x: out.append(f'<p class="{"opt" if x[0] in "①②③④⑤" else "stem"}">{x}</p>')
    flush(); return '\n'.join(out)
def expl(path):
    t=open(path).read()
    if '## 해설' in t: t=t[t.index('## 해설')+5:]
    for stop in ['## 점검표','## 바뀐 곳','## 용어표']:
        if stop in t: t=t[:t.index(stop)]
    o=[]
    for line in t.strip().split('\n'):
        line=line.strip()
        if not line: continue
        x=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',html.escape(line))
        if line.startswith('|'):
            c=[y.strip() for y in x.strip('|').split('|')]
            if set(c[0])<=set('-: ') or c[0]=='선지': continue
            o.append(f'<p><b>{c[0]} {c[1]}</b> — {c[2]}</p>')
        elif line.startswith('- '): o.append(f'<p>{x[2:]}</p>')
        else: o.append(f'<p>{x}</p>')
    return '<div class="ans">'+'\n'.join(o)+'</div>'
orig_exp='<div class="ans"><p><b>정답:</b> ③ · <b>경쟁 선지:</b> ④</p><p><b>정답 ③</b> — 진동은 A의 해석에 의존해서만 사물의 위치를 나타내므로 (가)의 파생적 상태의 정의에 맞는다. 파생적 상태가 아니라고 한 ③은 적절하지 않다.</p><p><b>경쟁 선지 ④</b> — 막대기는 몸 밖 도구라 인지 과정에서 빠질 것 같지만, 주체와 통합되어 환경을 탐지하는 데 쓰이면 확장된 인지 과정의 일부이므로 적절하다.</p></div>'
css=open('head.html').read()
css=css[:css.index('</head>')]
css=css.replace('<title>jt15b 다시 쓰기 시험</title>','<title>의식 쌍둥이 통째로 다시 쓰기 시험</title>')
extra='''<style>.two{display:grid;grid-template-columns:1fr 1fr;gap:24px}@media(max-width:820px){.two{grid-template-columns:1fr}}
.sheet{background:var(--paper);border:1px solid var(--rule);border-radius:6px;padding:18px}
.sheet h3{margin:0 0 10px;font-size:15px;color:var(--mute)}
.bogi{border:1px solid var(--rule);padding:12px 14px;margin:10px 0;font-family:"Noto Serif KR",serif;background:var(--bg)}
.bt{text-align:center;font-weight:600;margin-bottom:6px}
.opt{margin:6px 0}.stem{font-weight:600}
.ans{border-top:2px solid var(--ac);margin-top:14px;background:var(--tint);padding:10px 12px;font-size:15px}
.ans p{margin:6px 0}
table.t{border-collapse:collapse;width:100%;font-size:15px;table-layout:fixed}table.t th,table.t td{white-space:normal!important;overflow-wrap:anywhere}table.t th:first-child{width:110px}table.t th:last-child{width:150px}table.t td,table.t th{border-bottom:1px solid var(--rule);padding:8px;text-align:left;vertical-align:top}
details{margin:18px 0}summary{cursor:pointer;font-weight:600}</style></head>'''
body=open('body3.html').read()
body=body.replace('{O}',md(blk('ctx/orig-sheet.md'))+orig_exp)
body=body.replace('{W}',md(blk('whole/rewrite3.md'))+expl('whole/rewrite3.md'))
body=body.replace('{C}',md(blk('ctx/chosen.md'))+expl('ctx/explain.md'))
body=body.replace('{F}',md(blk('fix3.md'))+expl('fix3.md'))
import os; os.makedirs('page3',exist_ok=True)
open('page3/index.html','w').write(css+extra+body)
