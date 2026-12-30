import random, math
random.seed(1)
x=2*10**6
Ph=[3,5,7,11,13,17,19]          # half primes; prod p^2 ~ 2.1e13 >> x (beyond level)
eps={}
for p in Ph:
    m=p*p; e=[0]*m
    for r in range(1,m):
        if e[r]==0 and e[(-r)%m]==0:
            s=random.choice((1,-1)); e[r]=s; e[(-r)%m]=-s
    eps[p]=e
t=len(Ph)
lo,hi=x//2,x
w={}
for n in range(lo+1,hi+1):
    if n%4!=1: continue
    v=1.0
    for p in Ph:
        v*= (1+eps[p][n%(p*p)])/2
        if v==0: break
    if v: w[n]=v
M0=2**-t*x/8
tot=sum(w.values()); print("total",tot,"M0",M0,"ratio",tot/M0)
def sqfree_odd(d):
    if d%2==0: return False
    k=3
    while k*k<=d:
        if d%(k*k)==0: return False
        k+=2
    return True
for D in (23,29,31,37):
    S=0.0; Mtot=0.0
    for d in range(3,D+1,2):
        if not sqfree_odd(d): continue
        q=d*d; cnt=[0.0]*q
        for n,v in w.items(): cnt[n%q]+=v
        hp=[p for p in Ph if d%p==0]
        for l in range(q):
            M=M0/q
            for p in hp: M*=(1+eps[p][l%(p*p)])
            S+=abs(cnt[l]-M); Mtot+=M
    print(f"D={D}: sum|E|/M0={S/M0:.4f}  (sum of mains/M0={Mtot/M0:.1f})")
