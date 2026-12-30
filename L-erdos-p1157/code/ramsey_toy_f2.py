# Ramsey invariant toy over G = F_2^k: theta orthomorphism (theta, theta+id bijective); pattern {s,s',theta(s')+psi(s),theta(s)+psi(s')}
import sys, random, time
from pysat.solvers import Cadical153
k=int(sys.argv[1]); n=1<<k; mode=sys.argv[2]; trials=int(sys.argv[3]) if len(sys.argv)>3 else 10
rnd=random.Random(2)
def gfmul(a,b,k,poly):
    r=0
    while b:
        if b&1: r^=a
        b>>=1; a<<=1
        if a>>k&1: a^=poly
    return r
POLY={3:0b1011,4:0b10011,5:0b100101,6:0b1000011,7:0b10000011}
def sat(th):
    ps=[th[x]^x for x in range(n)]
    if len(set(ps))<n: return None
    s=Cadical153()
    for a in range(n):
        for b in range(a+1,n):
            S={a,b,th[b]^ps[a],th[a]^ps[b]}
            s.add_clause([-(v+1) for v in S]); s.add_clause([v+1 for v in S])
    r=s.solve(); s.delete(); return r
def rand_orth():
    t0=time.time()
    while time.time()-t0<10:
        th=[None]*n; uT=[False]*n; uP=[False]*n; order=list(range(n)); rnd.shuffle(order)
        def bt(i):
            if i==n: return True
            x=order[i]; c=list(range(n)); rnd.shuffle(c)
            for v in c:
                if uT[v] or uP[v^x]: continue
                uT[v]=uP[v^x]=True; th[x]=v
                if bt(i+1): return True
                uT[v]=uP[v^x]=False
                if time.time()-t0>10: return False
            return False
        sys.setrecursionlimit(10000)
        if bt(0): return th
if mode=='field':
    res=[]
    for al in range(2,n):
        th=[gfmul(al,x,k,POLY[k]) for x in range(n)]
        r=sat(th)
        if r is not None: res.append((al,r))
    print('k',k,'field-mult thetas: SAT',sum(r for a,r in res),'of',len(res))
else:
    res=[sat(rand_orth()) for _ in range(trials)]
    print('k',k,'random thetas: SAT',sum(1 for r in res if r),'of',len(res))
