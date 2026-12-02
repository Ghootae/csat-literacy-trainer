# jt1: 〈보기〉 크기 세기(RULES R1 세는 법). 글자=공백 포함, 〈보기〉 표제·'> ' 표지 뺌, 문단 사이 공백 하나. 문장=바깥 문장(직접 인용 ‘…’·“…” 안의 문장 부호는 세지 않음). 인물은 사람이 적어 넘긴다.
import re,sys
def bogi_of(text):
    """문항 블록에서 〈보기〉 본문(첫 '>' 연속 블록, 표제 줄 제외)."""
    out=[]; on=False
    for l in text.split('\n'):
        if l.startswith('>'):
            on=True; s=l[1:].strip().replace('**','')
            if s and s!='〈보기〉': out.append(s)
        elif on: break
    return out
def count(lines):
    body=' '.join(lines); chars=len(body)
    # 직접 인용 안 문장부호 가리기
    masked=re.sub(r'[‘“"]([^’”"]*)[’”"]',lambda m:re.sub(r'[.?!]',',',m.group(0)),body)
    sents=[s for s in re.split(r'(?<=[.?!])\s+',masked.strip()) if s]
    return chars,len(sents)
if __name__=='__main__':
    t=open(sys.argv[1],encoding='utf8').read(); print(count(bogi_of(t)))
