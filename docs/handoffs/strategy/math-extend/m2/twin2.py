from collections import defaultdict
import sys
def run(N,v,d,idx,tgt):
    out=defaultdict(int)
    for a1 in range(1,N+1):
        for a2 in range(1,N+1):
            a=[None,a1,a2]
            for k in range(3,max(idx,tgt)+1):
                p=a[k-1]; a.append(a[k-2]+p if p%d else p//d)
            if a[idx]==v: out[a[tgt]]+=1
    return out
d,idx,tgt,lo,hi=map(int,sys.argv[1:])
for v in range(lo,hi):
    if v%d==0: continue
    o1=run(200,v,d,idx,tgt); o2=run(400,v,d,idx,tgt)
    if sorted(o1)!=sorted(o2): print(v,'범위부족',sorted(o2)); continue
    if len(o2)>=3: print(v,sorted(o2),'M+m',max(o2)+min(o2))
