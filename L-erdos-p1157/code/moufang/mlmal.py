# Multilinear component of the free Malcev algebra on n letters over F_p:
# is it spanned by left-normed monomials?  (=> LCS filtration [L^i,L^j] in L^{i+j} for all Malcev algebras, degree n)
import sys, itertools, time
from functools import lru_cache
p=int(sys.argv[1]); N=int(sys.argv[2])
def canon(m):
    # m: int leaf or (a,b). returns (sign, canonical) with children ordered by min leaf
    if isinstance(m,int): return 1,m
    sa,a=canon(m[0]); sb,b=canon(m[1])
    if mn(a)>mn(b): return -sa*sb,(b,a)
    return sa*sb,(a,b)
@lru_cache(None)
def mn(m): return m if isinstance(m,int) else min(mn(m[0]),mn(m[1]))
@lru_cache(None)
def monos(S):  # S frozenset -> list of canonical monomials
    S=sorted(S)
    if len(S)==1: return [S[0]]
    out=[]; first=S[0]; rest=S[1:]
    for k in range(0,len(rest)):
        for A in itertools.combinations(rest,k):
            Aset=(first,)+A; B=tuple(x for x in rest if x not in A)
            if not B: continue
            for a in monos(frozenset(Aset)):
                for b in monos(frozenset(B)): out.append((a,b))
    return out
def br(u,v):  # u,v dict mono->coef
    r={}
    for a,ca in u.items():
        for b,cb in v.items():
            s,m=canon((a,b)); r[m]=(r.get(m,0)+s*ca*cb)%p
    return {k:c for k,c in r.items() if c}
def add(*vs):
    r={}
    for c,v in vs:
        for k,x in v.items(): r[k]=(r.get(k,0)+c*x)%p
    return {k:c for k,c in r.items() if c}
def J(x,y,z): return add((1,br(br(x,y),z)),(1,br(br(y,z),x)),(1,br(br(z,x),y)))
def malc(x1,x2,y,z):
    return add((1,J(x1,y,br(x2,z))),(1,J(x2,y,br(x1,z))),(-1,br(J(x1,y,z),x2)),(-1,br(J(x2,y,z),x1)))
def setpartitions(S,k):
    S=list(S)
    if k==1: yield [S]; return
    if len(S)<k: return
    first=S[0]
    for rest in setpartitions(S[1:],k-1): yield [[first]]+rest
    for rest in setpartitions(S[1:],k):
        for i in range(len(rest)): yield rest[:i]+[[first]+rest[i]]+rest[i+1:]
@lru_cache(None)
def rels(S):   # list of relation vectors (dicts) spanning R_S  (we return a reduced basis)
    S=frozenset(S); n=len(S); R=[]
    if n<4: return []
    for P in setpartitions(sorted(S),4):
        for perm in itertools.permutations(range(4)):
            if perm[0]>perm[1]: continue   # symmetric in x1,x2
            blocks=[P[i] for i in perm]
            for ms in itertools.product(*[monos(frozenset(b)) for b in blocks]):
                v=malc(*[{m:1} for m in ms])
                if v: R.append(v)
    for k in range(4,n):
        for A in itertools.combinations(sorted(S),k):
            B=frozenset(S)-frozenset(A)
            for r in basis_of(frozenset(A)):
                for m in monos(B):
                    v=br(r,{m:1})
                    if v: R.append(v)
    return R
@lru_cache(None)
def basis_of(S): return reduce_rows(rels(S),key=repr)[0]
def reduce_rows(R,pivots=None,key=None):
    piv={} if pivots is None else pivots; basis=[]
    for v in R:
        v=dict(v)
        while v:
            k=max(v,key=key)
            if k in piv:
                pv=piv[k]; c=v[k]
                for kk,x in pv.items():
                    v[kk]=(v.get(kk,0)-c*x)%p
                    if v[kk]==0: del v[kk]
            else:
                inv=pow(v[k],-1,p); v={kk:(x*inv)%p for kk,x in v.items()}
                piv[k]=v; basis.append(v); break
    return basis,piv
# total order on monomials: use repr string
import functools
class K(tuple): pass
def run(n):
    t0=time.time(); S=frozenset(range(n))
    allm=monos(S)
    # remap monomial keys to integers for ordering: left-normed get SMALL keys so they are eliminated last
    def leftnormed(m):
        return isinstance(m,int) or (leftnormed(m[0]) and isinstance(m[1],int)) or (leftnormed(m[1]) and isinstance(m[0],int))
    order=sorted(allm,key=lambda m:(leftnormed(m),repr(m)),reverse=True)
    idx={m:i for i,m in enumerate(order)}  # non-left-normed have small idx? reverse: leftnormed True first -> idx small
    # we want pivots (max key) on non-left-normed: give non-left-normed large idx
    idx={m:(len(order)-i) for i,m in enumerate(order)}  # leftnormed first in 'order' -> largest idx? fix below
    LN=[m for m in allm if leftnormed(m)]; NL=[m for m in allm if not leftnormed(m)]
    idx={m:i for i,m in enumerate(LN)}; idx.update({m:len(LN)+i for i,m in enumerate(NL)})
    R=[{idx[k]:c for k,c in v.items()} for v in rels(S)]
    basis,piv=reduce_rows(R)
    rank=len(basis); dimF=len(allm)-rank
    nl_unpivoted=[m for m in NL if idx[m] not in piv]
    print(f"n={n}: ambient {len(allm)} (left-normed {len(LN)}), dim F_ml = {dimF}, "
          f"non-left-normed monomials NOT expressible via left-normed: {len(nl_unpivoted)}  ({time.time()-t0:.1f}s)",flush=True)
for n in range(4,N+1): run(n)

# ---- analyse the degree-6 defect ----
n=6; S=frozenset(range(n)); allm=monos(S)
def leftnormed(m):
    return isinstance(m,int) or (leftnormed(m[0]) and isinstance(m[1],int)) or (leftnormed(m[1]) and isinstance(m[0],int))
LN=[m for m in allm if leftnormed(m)]; NL=[m for m in allm if not leftnormed(m)]
idx={m:i for i,m in enumerate(LN)}; idx.update({m:len(LN)+i for i,m in enumerate(NL)})
R=[{idx[k]:c for k,c in v.items()} for v in rels(S)]
basis,piv=reduce_rows(R)
free=[m for m in NL if idx[m] not in piv]; print("defect monomial:",free)
# quotient map to defect coordinate: Q = V/(R + span LN), 1-dim. coordinate of a vector = its reduction residual coefficient on free col
fc=idx[free[0]]
def coord(v):
    v={idx[k]:c for k,c in v.items()}
    for k in sorted(list(v.keys()),reverse=True):
        pass
    # full reduce
    v=dict(v)
    changed=True
    while True:
        ks=[k for k in v if k in piv]
        if not ks: break
        k=max(ks); c=v[k]
        for kk,x in piv[k].items():
            v[kk]=(v.get(kk,0)-c*x)%p
            if v[kk]==0: del v[kk]
    return v.get(fc,0)
m0={free[0]:1}
def permute(m,s):
    if isinstance(m,int): return s[m]
    return (permute(m[0],s),permute(m[1],s))
def pv(mono,s):
    sg,c=canon(permute(mono,s)); return {c:sg%p}
base=coord(m0)
res=set()
for s in [(1,0,2,3,4,5),(0,2,1,3,4,5),(1,2,3,4,5,0),(5,1,2,3,4,0),(0,1,2,3,5,4)]:
    res.add((s,coord(pv(free[0],s))*pow(base,-1,p)%p))
print("action of transpositions/cycles on defect class (value mod p):",res)
X=[{i:1} for i in range(6)]
JJ=br(J(X[0],X[1],X[2]),J(X[3],X[4],X[5]))
print("coord of [J(x0,x1,x2),J(x3,x4,x5)] in defect:",coord(JJ))
