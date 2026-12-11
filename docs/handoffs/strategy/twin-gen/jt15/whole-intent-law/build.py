import re,html
def md(t):
    out=[];box=[]
    def flush():
        if box: out.append('<div class="bogi"><div class="bt">〈보기〉</div>'+''.join(f'<p>{x}</p>' for x in box)+'</div>'); box.clear()
    for raw in t.split('\n'):
        raw=raw.rstrip()
        if raw.startswith('>'):
            x=html.escape(raw.lstrip('> ').strip())
            if x and x!='〈보기〉': box.append(x)
            continue
        flush()
        s=raw.strip()
        if not s: continue
        if s.startswith('#### '):
            out.append(f'<h4>{html.escape(s[5:])}</h4>'); continue
        if s.startswith('|'):
            c=[y.strip() for y in s.strip('|').split('|')]
            if set(c[0])<=set('-: ') or c[0]=='선지': continue
            x=' — '.join(c[1:])
            out.append(f'<p class="sm"><b>{html.escape(c[0])}</b> {html.escape(x)}</p>'); continue
        x=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',html.escape(s))
        if s.startswith('- '): x=x[2:]
        cls='opt' if s[0] in '①②③④⑤' else ('ps' if len(s)>60 else '')
        out.append(f'<p class="{cls}">{x}</p>')
    flush(); return '\n'.join(out)
css=open('/home/user/rw2/head.html').read()
css=css[:css.index('</head>')].replace('<title>jt15b 다시 쓰기 시험</title>','<title>통째로 다시 쓰기 다음 시험 대상: 중복보험 쌍둥이</title>')
extra='''<style>.two{display:grid;grid-template-columns:1fr 1fr;gap:24px}@media(max-width:820px){.two{grid-template-columns:1fr}}
.sheet{background:var(--paper);border:1px solid var(--rule);border-radius:6px;padding:18px}
.sheet h3{margin:0 0 10px;font-size:15px;color:var(--mute)}.sheet h4{margin:18px 0 6px;font-size:14px;color:var(--ac)}
.ps{font-family:"Noto Serif KR",serif;font-size:15px}
.bogi{border:1px solid var(--rule);padding:12px 14px;margin:10px 0;font-family:"Noto Serif KR",serif;background:var(--bg)}
.bt{text-align:center;font-weight:600;margin-bottom:6px}.opt{margin:6px 0}.sm{font-size:14px}
table.t{border-collapse:collapse;width:100%;font-size:15px;table-layout:fixed}table.t th,table.t td{white-space:normal!important;overflow-wrap:anywhere;border-bottom:1px solid var(--rule);padding:8px;text-align:left;vertical-align:top}
table.t th:first-child{width:150px}table.t th:last-child{width:190px}details{margin:18px 0}summary{cursor:pointer;font-weight:600}</style></head>'''
import sys
B=sys.argv[1] if len(sys.argv)>1 else 'body.html'
body=open(B).read().replace('{O}',md(open('orig.md').read())).replace('{T}',md(open('final.md' if B!='body.html' else 'twin.md').read())).replace('{P}',md(open('twin.md').read()))
open('index2.html' if B!='body.html' else 'index.html','w').write(css+extra+body)
