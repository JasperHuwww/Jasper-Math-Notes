# Lemma N certificate: N = {x in torus : Psi_x = 1} has no hypersurface component.
# c=1 WLOG (N_c = lambda*N_1). Psi = M5...M0, M_t = rho_{x_t}^{-1} rho_{x_{t+1}}, rho_a = a - a^p tau^2.
# Coefficients e_j of Psi in F_p[x^{+-1}] (Laurent), homogeneous. Lowest-terms numerators E_j.
# If a line L in P^5 misses V(E2,E4) then no hypersurface H in N (every line meets every hypersurface).
import sys, random, itertools
import numpy as np
p=int(sys.argv[1]); TR=int(sys.argv[2]) if len(sys.argv)>2 else 4   # truncate at tau^TR
seed=int(sys.argv[3]) if len(sys.argv)>3 else 1
def lmul(a,b):
    r={}
    for ea,ca in a.items():
        for eb,cb in b.items():
            e=tuple(x+y for x,y in zip(ea,eb)); r[e]=(r.get(e,0)+ca*cb)%p
    return {e:c for e,c in r.items() if c}
def ladd(a,b,s=1):
    r=dict(a)
    for e,c in b.items(): r[e]=(r.get(e,0)+s*c)%p
    return {e:c for e,c in r.items() if c}
def sig(a,i): return {tuple(x*p**i for x in e):c for e,c in a.items()}
def smul(A,B):
    R=[{} for _ in range(TR+1)]
    for i,a in enumerate(A):
        if not a: continue
        for j,b in enumerate(B):
            if i+j>TR or not b: continue
            R[i+j]=ladd(R[i+j],lmul(a,sig(b,i)))
    return R
def mono(t,k): e=[0]*6; e[t]=k; return {tuple(e):1}
def rho(t):
    S=[{} for _ in range(TR+1)]; S[0]=mono(t,1); S[2]={tuple(p if i==t else 0 for i in range(6)):p-1}; return S
def rhoinv(t):
    beta=mono(t,p-1)
    G=[{} for _ in range(TR+1)]; G[0]={(0,)*6:1}
    term=[{} for _ in range(TR+1)]; term[0]={(0,)*6:1}
    one_beta=[{} for _ in range(TR+1)]; one_beta[2]=beta
    for k in range(1,TR//2+1):
        term=smul(term,one_beta); G=[ladd(g,h) for g,h in zip(G,term)]
    ai=[{} for _ in range(TR+1)]; ai[0]=mono(t,-1)
    return smul(G,ai)
Psi=[{} for _ in range(TR+1)]; Psi[0]={(0,)*6:1}
for t in range(6):   # Psi = M5 ... M0 : build left-multiplying
    M=smul(rhoinv(t),rho((t+1)%6))
    Psi=smul(M,Psi)
assert Psi[0]=={(0,)*6:1}, Psi[0]
E={}
for j in range(2,TR+1,2):
    e=Psi[j]; mins=[min(k[i] for k in e) for i in range(6)]
    E[j]={tuple(k[i]-mins[i] for i in range(6)):c for k,c in e.items()}
    degs={sum(k) for k in E[j]}
    print('e_%d: %d terms, numerator total degrees %s, shift %s'%(j,len(e),sorted(degs),mins))

from gfq import build
m=int(sys.argv[4]) if len(sys.argv)>4 else 4
q,fadd,fneg,fmul,finv=build(p,m)
def cint(c): # F_p int -> field element
    return c%p
def pm(a,b):
    if not a or not b: return []
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x==0: continue
        for j,y in enumerate(b):
            if y: r[i+j]=fadd(r[i+j],fmul(x,y))
    return r
def trim(a):
    a=list(a)
    while a and a[-1]==0: a.pop()
    return a
def pmod(a,b):
    a=trim(a); b=trim(b); ib=finv(b[-1])
    while len(a)>=len(b):
        f=fmul(a[-1],ib); sh=len(a)-len(b)
        for i,v in enumerate(b): a[sh+i]=fadd(a[sh+i],fneg(fmul(f,v)))
        a=trim(a)
    return a
def pgcd(a,b):
    a=trim(a); b=trim(b)
    while b: a,b=b,pmod(a,b)
    return a
def restrict(Ej,A,B):
    pw={}; out=[]
    for k,c in Ej.items():
        poly=[cint(c)]
        for t in range(6):
            if k[t]:
                key=(t,k[t])
                if key not in pw:
                    qq=[1]
                    for _ in range(k[t]): qq=pm(qq,[B[t],A[t]])
                    pw[key]=qq
                poly=pm(poly,pw[key])
        L=max(len(out),len(poly)); out=[fadd(out[i] if i<len(out) else 0, poly[i] if i<len(poly) else 0) for i in range(L)]
    return trim(out)
def fpow(x,e):
    r=1
    for _ in range(e): r=fmul(r,x)
    return r
def evalpt(Ej,X):
    s=0
    for k,c in Ej.items():
        v=cint(c)
        for t in range(6): v=fmul(v,fpow(X[t],k[t]))
        s=fadd(s,v)
    return s
random.seed(seed)
js=sorted(E)
for trial in range(10):
    A=[random.randrange(1,q) for _ in range(6)]; B=[random.randrange(1,q) for _ in range(6)]
    fs=[restrict(E[j],A,B) for j in js]
    g=fs[0]
    for f in fs[1:]: g=pgcd(g,f)
    atinf=[evalpt(E[j],A) for j in js]
    ok=(len(g)==1) and any(atinf)
    print('line over F_%d^%d: deg restrictions %s, deg gcd %d, nonzero at [A]: %s -> %s'%(p,m,[len(f)-1 for f in fs],len(g)-1,[bool(v) for v in atinf],'MISSES V(E)' if ok else 'meets'))
    if ok: print('A=',A,'B=',B); break
# validation: tree-like walks x=(a,b,a,c,a,d) must have Psi=1, so E_j=0; generic must not
bad=0
for _ in range(20):
    a,b,c,d=[random.randrange(1,q) for _ in range(4)]
    X=[a,b,a,c,a,d]
    if any(evalpt(E[j],X) for j in js): bad+=1
gen=sum(1 for _ in range(20) if any(evalpt(E[j],[random.randrange(1,q) for _ in range(6)]) for j in js))
print('tree-like points with E!=0 (should be 0):',bad,'/20; generic points with E!=0:',gen,'/20')
