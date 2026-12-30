# exact-ish LP search for single-profile (Singer-type) tropical degenerations of the A-side v-system over w-space
import sys, itertools
from fractions import Fraction as F
from math import gcd
import numpy as np
from scipy.optimize import linprog
p=int(sys.argv[1]); L=int(sys.argv[2]); q=p*p; n=L-2; N=q**n-1
pairs={'Q':(1,2),'L':(0,1),'K':(2,3),'B':(0,3)}
# linear forms: vectors of length L (coeffs of alpha_0..alpha_{L-1})
def e(i): v=[F(0)]*L; v[i]=F(1); return v
def add(a,b): return [x+y for x,y in zip(a,b)]
def sc(c,a): return [c*x for x in a]
Z=[F(0)]*L
def stepf(typ,t):
    u=(t+1)%L
    if typ=='Q': return F(q), add(sc(p+1,e(t)),e(u))
    if typ=='L': return F(1), Z
    if typ=='K': return F(1), sc(F(1,q),add(add(sc(p+1,e(t)),e(u)),sc(-1,add(e(t),sc(p+1,e(u))))))
    return F(1,q), sc(F(-1,q),add(e(t),sc(p+1,e(u))))
def analyse(typ):
    m=F(1); a=Z
    for t in range(L):
        mm,c=stepf(typ[t],t); m=mm*m; a=add(sc(mm,a),c)
    if m==1: return None
    b0=sc(F(-1)/(m-1),a); be=[b0]
    for t in range(L-1):
        mm,c=stepf(typ[t],t); be.append(add(sc(mm,be[t]),c))
    cons=[]  # forms that must be >0
    for t in range(L):
        u=(t+1)%L
        T=[be[t],be[u],add(add(sc(p+1,e(t)),e(u)),sc(q,be[t])),add(add(e(t),sc(p+1,e(u))),sc(q,be[u]))]
        i,j=pairs[typ[t]]
        for k in range(4):
            if k not in (i,j): cons.append(add(T[k],sc(-1,T[i])))
    # LP: vars alpha_1..alpha_{L-1}, eps ; maximize eps s.t. cons(alpha)>=eps, |alpha|<=1, alpha_0=0
    A=[];bb=[]
    for c in cons:
        A.append([-float(x) for x in c[1:]]+[1.0]); bb.append(0.0)
    res=linprog([0]*(L-1)+[-1],A_ub=A,b_ub=bb,bounds=[(-1,1)]*(L-1)+[(None,1)],method='highs')
    if res.status!=0 or -res.fun<=1e-9: return None
    # exact verification at rationalised point
    al=[F(0)]+[F(round(x*10**6)) for x in res.x[:-1]]
    vals=[sum(ci*ai for ci,ai in zip(c,al)) for c in cons]
    if min(vals)<=0: return ('numeric-only',)
    # denominator form: b0*N*p^J integer combination
    den=1
    for x in b0: den=den*x.denominator//gcd(den,x.denominator)
    coeffs=[int(x*den) for x in b0]
    # tame part of den
    g=0
    for c in coeffs[1:]: g=gcd(g,c)
    # b0 = (coeffs.alpha)/den ; tame denominator achievable = den'/gcd(g,den') where den' = prime-to-p part of den
    d=den
    while d%p==0: d//=p
    tame=d//gcd(g,d)
    return (tame, al, [str(x) for x in b0])
out=[]
for typ in itertools.product('QLKB',repeat=L):
    if typ.count('Q')-typ.count('B')!=n: continue
    r=analyse(typ)
    if r: out.append((''.join(typ),r))
full=[o for o in out if o[1][0]==N]
print(len(out),'feasible patterns;',len(full),'with full tame denominator',N)
for o in out[:8]: print(o[0],o[1][0],o[1][1][:L] if len(o[1])>1 else '')
for o in full[:4]: print('FULL',o[0],o[1][1],o[1][2])
