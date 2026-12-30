# m=2 (box) check: S_R = {u in P^1 : M^(p)(u^{p^3}) = M(u)},  S_C = {v : M^(p^2)(v^{p^3}) = M(v)}
# M = [[-s1, s4],[-s2, s3]] Mobius.  Compare Frobenius cycle types over F_Q (Q=p^k) for random M.
import sys, random
from collections import Counter
p,k,trials,seed=map(int,sys.argv[1:5]); random.seed(seed)
sys.path.insert(0,'/private/tmp/claude-1429503521/s/725946816289/scratchpad/lemN')
from gfq import build
Q,add,neg,mul,inv=build(p,k)
def sub(a,b): return add(a,neg(b))
def pw(a,e):
    r=1
    while e:
        if e&1: r=mul(r,a)
        a=mul(a,a); e>>=1
    return r
def fr(a,j): return pw(a,p**j)
# polynomials: lists low->high
def ptrim(f):
    while f and f[-1]==0: f.pop()
    return f
def padd(f,g):
    n=max(len(f),len(g)); return ptrim([add(f[i] if i<len(f) else 0, g[i] if i<len(g) else 0) for i in range(n)])
def psub(f,g): return padd(f,[neg(x) for x in g])
def pmul(f,g):
    if not f or not g: return []
    r=[0]*(len(f)+len(g)-1)
    for i,a in enumerate(f):
        if a:
            for j,b in enumerate(g):
                if b: r[i+j]=add(r[i+j],mul(a,b))
    return ptrim(r)
def pmod(f,g):
    f=f[:]; ig=inv(g[-1]); dg=len(g)-1
    while len(f)-1>=dg and f:
        c=mul(f[-1],ig); s=len(f)-1-dg
        for i,b in enumerate(g):
            if b: f[s+i]=sub(f[s+i],mul(c,b))
        ptrim(f)
    return f
def pgcd(f,g):
    while g: f,g=g,pmod(f,g)
    if f: c=inv(f[-1]); f=[mul(c,x) for x in f]
    return f
def ppowmod(base,e,m):
    r=[1]; b=pmod(base,m)
    while e:
        if e&1: r=pmod(pmul(r,b),m)
        b=pmod(pmul(b,b),m); e>>=1
    return r
def pdiv(f,g):
    f=f[:]; ig=inv(g[-1]); dg=len(g)-1; qt=[0]*max(1,len(f)-dg)
    while len(f)-1>=dg and f:
        c=mul(f[-1],ig); s=len(f)-1-dg; qt[s]=c
        for i,b in enumerate(g):
            if b: f[s+i]=sub(f[s+i],mul(c,b))
        ptrim(f)
    return ptrim(qt)
def ddf(f):
    # distinct-degree factorization of squarefree monic f: returns Counter{deg: number of irreducible factors}
    res=Counter(); h=[0,1]; j=0; f=f[:]
    while len(f)>1:
        j+=1
        h=ppowmod(h,Q,f) if len(f)>1 else h
        g=pgcd(f,psub(h,[0,1]))
        if len(g)>1:
            res[j]+=(len(g)-1)//j; f=pdiv(f,g); h=pmod(h,f) if len(f)>1 else h
        if 2*j>len(f)-1 and len(f)>1:
            res[len(f)-1]+=1; break
    return res
def deriv(f): return ptrim([mul(i%p,f[i]) if i%p else 0 for i in range(1,len(f))])
def cyc(M,j):
    a,b,c,d=M; a2,b2,c2,d2=[fr(x,j) for x in M]
    N=p**3
    # (a2 u^N + b2)(c u + d) - (c2 u^N + d2)(a u + b) ; plus point at infinity check
    X=[0]*(N+1); X[N]=a2; X[0]=b2
    Y=[0]*(N+1); Y[N]=c2; Y[0]=d2
    f=psub(pmul(X,[d,c]),pmul(Y,[b,a]))
    deg_inf=(N+1)-(len(f)-1)   # roots at infinity
    g=pgcd(f,deriv(f)); sqf= len(g)<=1
    lc=inv(f[-1]); f=[mul(lc,x) for x in f]
    ct=ddf(f) if sqf else None
    if ct is not None and deg_inf: ct[1]+=deg_inf
    return ct
stats=Counter(); diff=0; tot=0
for t in range(trials):
    M=[random.randrange(Q) for _ in range(4)]
    if sub(mul(M[0],M[3]),mul(M[1],M[2]))==0: continue
    cr=cyc(M,1); cc=cyc(M,2)
    if cr is None or cc is None: stats['nonsqfree']+=1; continue
    tot+=1
    kr=tuple(sorted(cr.items())); kc=tuple(sorted(cc.items()))
    if kr!=kc: diff+=1
    stats[('R',kr)]+=1; stats[('C',kc)]+=1
    if t<8: print('R',kr,' C',kc)
print('Q=',Q,'trials',tot,'cycle types differ in',diff)
fixR=Counter(); 
for key,v in stats.items():
    if key=='nonsqfree': print('nonsqfree',v)
