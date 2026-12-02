import re,sys
def bogi(path,sec='문항'):
    t=open(path,encoding='utf8').read(); q=re.search(r'## '+sec+r'\s*\n([\s\S]*?)(?=\n## )',t).group(1)
    lines=[l[1:].strip() for l in q.split('\n') if l.startswith('>')]
    body=' '.join(l for l in lines if l and l!='〈보기〉')
    return body
if __name__=='__main__':
    for n in (7,8):
        g=bogi(f'G{n}/call2-response.md'); f=bogi(f'F{n}/fix-response.md'); print(n,'GEN',len(g),'FIX',len(f))
