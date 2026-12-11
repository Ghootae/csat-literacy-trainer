import sys
from collections import defaultdict
def seq(a1,a2,n=9):
    a=[None,a1,a2]
    for k in range(3,n+1):
        a.append(a[k-2]+a[k-1] if a[k-1]%3 else a[k-1]//3 if True else None)
    return a
def run(N, a7=40, rule='orig'):
    res=defaultdict(list)
    for a1 in range(1,N+1):
        for a2 in range(1,N+1):
            a=[None,a1,a2]; ok=True
            for k in range(3,10):
                p=a[k-1]
                if p%3: a.append(a[k-2]+p)
                else: a.append(p//3)
            if a[7]==a7: res[a[9]].append(tuple(a[1:10]))
    return res
for N in (300,1000,3000):
    r=run(N); ks=sorted(r); print(N,'a9 값들',ks,'M+m=',ks[-1]+ks[0])
r=run(1000)
for v in (min(r),max(r)): print(v, r[v][:4])
# a8 후보
print('a8 후보', sorted({s[7] for v in r for s in r[v]}))

# 거꾸로 가지: (a4,a5,a6,a7,a8,a9) 모양별로 묶기
r=run(400)
shapes=defaultdict(int)
for v in r:
    for s in r[v]: shapes[s[3:9]]+=1
for sh in sorted(shapes, key=lambda t:t[2]): print('a4..a9',sh, '경우 수',shapes[sh])
# a6 후보 중 왜 나머지가 안 되나: a6<40, 3의 배수 아님
fails={}
for a6 in range(1,40):
    if a6%3==0: continue
    a5=40-a6
    if not any(s[5]==a6 for v in r for s in r[v]): fails[a6]=a5
print('살아남지 못한 a6 (a5=40-a6):', fails)
