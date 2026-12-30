# Direct check of the sigma-k ladder (attack-log 12.98): open chain near x0 -> 0 as generalized power series in theta
# (exponents in Z[1/p]), edge equations A_u^p B_v^{p^2} + theta^p lam_e A_u B_v = 1, A_0 = 1.
# Prints the leading term of the closure defect A_m - 1 and compares with
#   order 1        : coefficient ~ De1(ell),            ell = lam^{1/p}
#   order 1+1/p^2  : coefficient ~ C2' = sum_i d_i L_i^{1/p^2}, d_i = ell_{2i}-ell_{2i+1}, L_i = sum_{j<=2i}(-1)^j ell_j
import sys, random
from fractions import Fraction as Fr
import flint
p=int(sys.argv[1]); J=int(sys.argv[2]); seed=int(sys.argv[3]); EMAX=Fr(sys.argv[4]) if len(sys.argv)>4 else Fr(2)
random.seed(seed); m=5
WMAX=EMAX   # uniform truncation; the chain stays accurate below 1/(1-1/p^2) (see 12.98)
ACC=Fr(1)/(1-Fr(1,p*p))
F=flint.fq_default_ctx(p,J)
def rnd():
    while True:
        a=F([random.randrange(p) for _ in range(J)])
        if a!=0: return a
def root(c,k): return c**(p**((J-k)%J)) if k%J else c   # p^k-th root
def trunc(s): return {e:c for e,c in s.items() if e<WMAX and c!=0}
def add(a,b):
    r=dict(a)
    for e,c in b.items(): r[e]=r.get(e,F(0))+c
    return trunc(r)
def neg(a): return {e:-c for e,c in a.items()}
def mul(a,b):
    r={}
    for e1,c1 in a.items():
        for e2,c2 in b.items():
            e=e1+e2
            if e<WMAX: r[e]=r.get(e,F(0))+c1*c2
    return trunc(r)
def scal(c,a): return trunc({e:c*x for e,x in a.items()})
def shift(a,d): return trunc({e+d:c for e,c in a.items()})
def frobroot(a,k): return trunc({e/p**k:root(c,k) for e,c in a.items()})
def powp(a,k): return trunc({e*p**k:c**(p**k) for e,c in a.items()})
def inv(a):
    # a = c0 (1 + u), u small
    c0=a.get(Fr(0)); assert c0 is not None and c0!=0
    u=scal(1/c0,a); u=add(u,{Fr(0):F(-1)})
    r={Fr(0):F(1)}; t={Fr(0):F(1)}
    for _ in range(200):
        t=neg(mul(t,u))
        if not t: break
        r=add(r,t)
    return scal(1/c0,r)
ONE={Fr(0):F(1)}
def solve_B(A,ell):
    # root form: A B^p = 1 - theta*ell*(A B)^{1/p}  =>  B = ((1 - theta ell (AB)^{1/p})/A)^{1/p}
    Ai=inv(A); B=frobroot(Ai,1)
    for _ in range(80):
        Bn=frobroot(mul(add(ONE,neg(shift(scal(ell,frobroot(mul(A,B),1)),Fr(1)))),Ai),1)
        if Bn==B: break
        B=Bn
    return B
def solve_A(B,ell):
    # A = (1 - theta ell (A B)^{1/p}) / B^p
    Bpi=inv(powp(B,1)); A=Bpi
    for _ in range(80):
        An=mul(add(ONE,neg(shift(scal(ell,frobroot(mul(A,B),1)),Fr(1)))),Bpi)
        if An==A: break
        A=An
    return A
def run(lam):
    A=ONE
    for i in range(m):
        B=solve_B(A,root(lam[2*i],1)); A=solve_A(B,root(lam[2*i+1],1))
    d={e:c for e,c in add(A,neg(ONE)).items() if e<ACC}
    if not d: return None,None
    e=min(d); return e,d[e]
def mk(cond):
    while True:
        lam=[rnd() for _ in range(2*m)]
        if cond:
            s=sum((lam[j] if j%2==0 else -lam[j]) for j in range(8))   # alt sum of first 8
            pe=lam[0]*lam[2]*lam[4]*lam[6]; po=lam[1]*lam[3]*lam[5]*lam[7]
            r=po/pe   # lam8/lam9 = r  (product condition)
            if r==1: continue
            # alt sum: s + lam8 - lam9 = 0
            l9=-s/(r-1); l8=r*l9
            if l9==0: continue
            lam[8]=l8; lam[9]=l9
        else:
            pe=lam[0]*lam[2]*lam[4]*lam[6]*lam[8]; po=lam[1]*lam[3]*lam[5]*lam[7]
            lam[9]=pe/po
        return lam
for cond in (False,True):
    for t in range(3):
        lam=mk(cond)
        ell=[root(x,1) for x in lam]
        De1=sum((ell[j] if j%2==0 else -ell[j]) for j in range(2*m))
        C2=F(0); L=F(0)
        for i in range(m):
            L = ell[0] if i==0 else L-ell[2*i-1]+ell[2*i]
            C2=C2+(ell[2*i]-ell[2*i+1])*root(L,2)
        e,c=run(lam)
        if True: print('De1=0' if cond else 'generic','| defect leading exp',e,'coef',c,'| De1(ell)',De1,'| C2prime',C2,
              '| ratio', (None if c is None else (c/De1 if (not cond and De1!=0) else (c/C2 if C2!=0 else None))),flush=True)
