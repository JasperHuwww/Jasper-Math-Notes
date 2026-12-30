"""General (non-partite) shadow flag SDP, vectorised, N = 5 or 6.  Maximise edge density of the shadow U of a
(7,4)-free linear 3-graph.  Constraints (valid up to O(1/n)):
  local freeness  : link density <= 1/4                         (root 0; pair 2,3)
  edge codegree   : for 0~1, codeg(0,1) <= deg(0)/2              (w = 2)
  pair lemma      : for 0!~1, codeg(0,1) <= |N(0) xor N(1)|      (w = 2)
  neighbourhood cut: e(S,S^c) <= 2(e(S)+e(S^c)) for S = N(0)    (pair 2,3)
each multiplied by adjacency patterns of spare vertices; PSD blocks for flags."""
import itertools, numpy as np, cvxpy as cp, sys, time
N=int(sys.argv[1]); PAIR=int(sys.argv[2]); t0=time.time()
PN=list(itertools.combinations(range(N),2)); P=len(PN); pidx={p:i for i,p in enumerate(PN)}
lab=np.array(list(itertools.product((0,1),repeat=P)),dtype=np.int8); pw=2**np.arange(P,dtype=np.int64)
best=None
for perm in itertools.permutations(range(N)):
    newpos=[pidx[tuple(sorted((perm[a],perm[b])))] for a,b in PN]
    pl=np.empty_like(lab); pl[:,newpos]=lab; code=pl.astype(np.int64)@pw
    best=code if best is None else np.minimum(best,code)
uniq,cls=np.unique(best,return_inverse=True); NC=len(uniq); cnt=np.bincount(cls,minlength=NC).astype(float)
print("classes",NC,round(time.time()-t0,1),flush=True)
E=lambda a,b: lab[:,pidx[(min(a,b),max(a,b))]].astype(bool)
agg=lambda F: np.bincount(cls,weights=np.asarray(F,dtype=float),minlength=NC)/cnt
one=np.ones(len(lab),dtype=bool)
spare=list(range(4,N))   # vertices usable as multipliers (beyond 0..3)
def pats(roots,sp):
    """all adjacency patterns of spare vertices sp to roots and among themselves"""
    pairs=[(r,v) for v in sp for r in roots]+list(itertools.combinations(sp,2))
    out=[one]
    for bits in itertools.product((0,1),repeat=len(pairs)):
        m=one.copy()
        for (a,b),t in zip(pairs,bits): m&=(E(a,b)==bool(t))
        out.append(m)
    return out
cons=[]
fr=E(0,2)&E(0,3); frv=fr*(0.25-E(2,3))
for g in pats((0,),[1]+spare): cons.append(agg(g*frv))
cod=E(0,1)*(E(0,2)*(0.5-E(1,2)))
for g in pats((0,1),[3]+spare): cons.append(agg(g*cod))
if PAIR:
    a,b=E(0,2),E(1,2); pr=(~E(0,1))*((a^b)*1.0-(a&b)*1.0)
    for g in pats((0,1),[3]+spare): cons.append(agg(g*pr))
s2,s3=E(0,2),E(0,3); cut=E(2,3)*(2.0*(s2==s3)-1.0*(s2!=s3))
for g in pats((0,),[1]+spare): cons.append(agg(g*cut))
A=np.array(cons); A=A[np.abs(A).max(axis=1)>1e-12]; print("constraints",A.shape,round(time.time()-t0,1),flush=True)
x=cp.Variable(NC,nonneg=True); C=[cp.sum(x)==1, A@x>=0]
def blocks(roots,Aex,Bex):
    rp=list(itertools.combinations(roots,2))
    def code(ex):
        cols=[E(r,v) for v in ex for r in roots]+[E(u,w) for u,w in itertools.combinations(ex,2)]
        k=np.zeros(len(lab),dtype=np.int64)
        for i,c_ in enumerate(cols): k+=c_.astype(np.int64)<<i
        return k,1<<len(cols)
    ka,na=code(Aex); kb,nb=code(Bex)
    rt=np.zeros(len(lab),dtype=np.int64)
    for i,(u,w) in enumerate(rp): rt+=E(u,w).astype(np.int64)<<i
    out=[]
    for r in range(1<<len(rp)):
        msk=rt==r; lin=np.zeros((na,na,NC)); np.add.at(lin,(ka[msk],kb[msk],cls[msk]),1/cnt[cls[msk]]); out.append(lin)
    return out
BL=[((),(0,1),(2,3)),((0,),(1,),(2,)),((0,1),(2,),(3,))]
if N>=5: BL+=[((0,1,2),(3,),(4,)),((0,),(1,2),(3,4))]
if N>=6: BL+=[((),(0,1,2),(3,4,5)),((0,1),(2,3),(4,5)),((0,1,2,3),(4,),(5,))]
for roots,Aa,Bb in BL:
    for lin in blocks(roots,Aa,Bb):
        k=lin.shape[0]; Q=cp.reshape(lin.reshape(k*k,NC)@x,(k,k),order='C'); C.append((Q+Q.T)/2>>0)
print("built",round(time.time()-t0,1),flush=True)
edge=agg(E(0,1))
prob=cp.Problem(cp.Maximize(edge@x),C); prob.solve(solver='CLARABEL')
print(f"N={N} PAIR={PAIR}: max edge density {prob.value:.6f} {prob.status} ({round(time.time()-t0)}s)")
