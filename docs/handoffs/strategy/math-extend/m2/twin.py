# 쌍둥이 후보 찾기: a7 값과 나누는 수 d를 바꿔 가지 구조가 원본과 같은지
from collections import defaultdict
def run(N, a7, d, idx=7, tgt=9):
    out=defaultdict(set)
    for a1 in range(1,N+1):
        for a2 in range(1,N+1):
            a=[None,a1,a2]
            for k in range(3,tgt+1):
                p=a[k-1]; a.append(a[k-2]+p if p%d else p//d)
            if a[idx]==a7: out[a[tgt]].add((a[5],a[6],a[8]))
    return out
def shape(out,a7,d):
    vals=sorted(out); M,m=vals[-1],vals[0]
    br={v:sorted(out[v]) for v in vals}
    # 원본 짜임: 최대는 a6=d*a7 가지, 최소는 a8이 d의 배수인 가지, 가지 수 3
    maxok=all(t[1]==d*a7 for t in br[M]); minok=all(t[2]%d==0 for t in br[m])
    return vals,M+m,maxok,minok,br
import sys
d=int(sys.argv[1]); lo,hi=int(sys.argv[2]),int(sys.argv[3])
for v in range(lo,hi):
    if v%d==0: continue
    o1=run(250,v,d); o2=run(500,v,d)
    if sorted(o1)!=sorted(o2): print(v,'범위 부족'); continue
    vals,s,mx,mn,br=shape(o2,v,d)
    flag='★' if (len(vals)==3 and mx and mn) else ''
    print(v,'a9 값',vals,'M+m',s,'최대=곱하기가지',mx,'최소=a8배수가지',mn,flag)
