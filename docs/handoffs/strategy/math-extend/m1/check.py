# 원본(우극한, 구간 [-1,1], 이동 2)과 쌍둥이를 같은 코드로 검사
import random
EPS=1e-9
def make(side, a, b, shift, out):
    # g(x) = out(x) (x<a or x>b), f(x) (a<=x<=b)
    def lim(f, p):  # side='R': x->p+, 'L': x->p-
        q = p+EPS if side=='R' else p-EPS
        return f(q) if a<=q<=b else out(q)
    def h(f, x): return lim(f,x)*lim(f,x+shift)
    return h
def scan(h,f,lo=-6,hi=6,n=120001):
    xs=[lo+(hi-lo)*i/(n-1) for i in range(n)]
    vals=[h(f,x) for x in xs]
    # 끊김: 이웃 점 차이가 큰 곳
    jumps=[xs[i] for i in range(n-1) if abs(vals[i+1]-vals[i])>0.05]
    inf=min(min(vals), min(h(f,x+s) for x in xs[::100] for s in (1e-7,-1e-7)))
    attained=min(vals)<=inf+1e-6
    return jumps, inf, attained, min(vals)
def report(name,h,fam,pt,ptval):
    print('==',name)
    for f,desc in fam:
        j,inf,att,mv=scan(h,f)
        print(f'{desc:28s} h({pt})={h(f,pt):.4f} (기대 {ptval})  끊김 {sorted(set(round(x,2) for x in j))[:6]}  최솟값 있음? {att}  (아래끝 {inf:.4f}, 격자 최소 {mv:.4f})')
random.seed(1)
# 원본: 우극한, [-1,1], 이동 2, 바깥 x. ㄷ 조건: f 감소, f(-1)=-2
H0=make('R',-1,1,2,lambda x:x)
fam0=[]
for _ in range(4):
    k1,k3=random.uniform(0.2,2),random.uniform(0,1)
    fam0.append((lambda x,k1=k1,k3=k3:-2-k1*(x+1)-k3*(x+1)**3, f'감소, f(-1)=-2 (k1={k1:.2f})'))
fam0.append((lambda x:0*x,'ㄴ 반례 f=0'))
fam0.append((lambda x:x,'f=x (연속이 되는 특수 경우)'))
report('원본',H0,fam0,1,3)

# 쌍둥이 A: 좌극한, h(x)=lim_{t->0-} g(x+t) * lim_{t->-2-}... 아래 make는 x+shift 이므로 shift=-2
HA=make('L',-1,1,-2,lambda x:x)
famA=[]
for _ in range(4):
    k1,k3=random.uniform(0.2,2),random.uniform(0,1)
    famA.append((lambda x,k1=k1,k3=k3:2+k1*(1-x)+k3*(1-x)**3, f'감소, f(1)=2 (k1={k1:.2f})'))
famA.append((lambda x:0*x,'ㄴ 반례 f=0'))
report('쌍둥이 A (좌극한 거울)',HA,famA,-1,3)

# 일부러 숫자만 바꾼 판: 이동 3 (구간 길이 2와 안 맞음)
HB=make('R',-1,1,3,lambda x:x)
report('숫자만 바꾼 판 B (이동 3)',HB,fam0[:4],1,4)
# 일부러 바꾼 판: 바깥 함수 x -> x^2
HC=make('R',-1,1,2,lambda x:x*x)
report('숫자만 바꾼 판 C (바깥 x^2)',HC,fam0[:4],1,9)

# 조건만 바꾼 판 D: ㄷ을 "f 증가, g(1)=-2"로
famD=[(lambda x:x-3,'증가, f(1)=-2, 기울기 1'),(lambda x:-2-0.1*(1-x),'증가, f(1)=-2, 기울기 0.1')]
report('조건만 바꾼 판 D (증가, g(1)=-2)',H0,famD,1,3)
