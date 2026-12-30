"""Exact rational certificate for gen6.py (general shadow SDP)."""
import itertools, numpy as np, cvxpy as cp, sys, time
from fractions import Fraction as Fr
N=int(sys.argv[1]); PAIR=int(sys.argv[2]); DEN=int(sys.argv[3]) if len(sys.argv)>3 else 10**7
PN=list(itertools.combinations(range(N),2)); P=len(PN); pidx={p:i for i,p in enumerate(PN)}
lab=np.array(list(itertools.product((0,1),repeat=P)),dtype=np.int8); pw=2**np.arange(P,dtype=np.int64)
best=None
for perm in itertools.permutations(range(N)):
    newpos=[pidx[tuple(sorted((perm[a],perm[b])))] for a,b in PN]
    pl=np.empty_like(lab); pl[:,newpos]=lab; code=pl.astype(np.int64)@pw
    best=code if best is None else np.minimum(best,code)
uniq,cls=np.unique(best,return_inverse=True); NC=len(uniq); cnt=np.bincount(cls,minlength=NC)
E=lambda a,b: lab[:,pidx[(min(a,b),max(a,b))]].astype(bool)
def aggI(F4):   # F4 integer-valued = 4*F ; returns exact Fractions sum F / cnt
    s=np.bincount(cls,weights=np.asarray(F4,dtype=np.int64),minlength=NC).astype(np.int64)
    return [Fr(int(s[c]),4*int(cnt[c])) for c in range(NC)]
one=np.ones(len(lab),dtype=bool); spare=list(range(4,N))
def pats(roots,sp):
    pairs=[(r,v) for v in sp for r in roots]+list(itertools.combinations(sp,2)); out=[one]
    for bits in itertools.product((0,1),repeat=len(pairs)):
        m=one.copy()
        for (a,b),t in zip(pairs,bits): m&=(E(a,b)==bool(t))
        out.append(m)
    return out
G=[]; GD=[]
fr4=(E(0,2)&E(0,3))*(1-4*E(2,3).astype(np.int64))
for gi,g in enumerate(pats((0,),[1]+spare)): G.append(aggI(g*fr4)); GD.append(['link',gi])
cod4=E(0,1)*E(0,2)*(2-4*E(1,2).astype(np.int64))
for gi,g in enumerate(pats((0,1),[3]+spare)): G.append(aggI(g*cod4)); GD.append(['cod',gi])
if PAIR:
    a,b=E(0,2),E(1,2); pr4=(~E(0,1))*(4*(a^b).astype(np.int64)-4*(a&b).astype(np.int64))
    for gi,g in enumerate(pats((0,1),[3]+spare)): G.append(aggI(g*pr4)); GD.append(['pair',gi])
s2,s3=E(0,2),E(0,3); cut4=E(2,3)*(8*(s2==s3).astype(np.int64)-4*(s2!=s3).astype(np.int64))
for gi,g in enumerate(pats((0,),[1]+spare)): G.append(aggI(g*cut4)); GD.append(['cut',gi])
keep=[i for i,g in enumerate(G) if any(v!=0 for v in g)]; G=[G[i] for i in keep]; GD=[GD[i] for i in keep]
beta=aggI(4*E(0,1).astype(np.int64))
def blocks(roots,Aex,Bex):
    rp=list(itertools.combinations(roots,2))
    def code(ex):
        cols=[E(r,v) for v in ex for r in roots]+[E(u,w) for u,w in itertools.combinations(ex,2)]
        k=np.zeros(len(lab),dtype=np.int64)
        for i,c_ in enumerate(cols): k+=c_.astype(np.int64)<<i
        return k,1<<len(cols)
    ka,na=code(Aex); kb,nb=code(Bex); rt=np.zeros(len(lab),dtype=np.int64)
    for i,(u,w) in enumerate(rp): rt+=E(u,w).astype(np.int64)<<i
    out=[]
    for r in range(1<<len(rp)):
        msk=rt==r; cntm=np.zeros((na,na,NC),dtype=np.int64); np.add.at(cntm,(ka[msk],kb[msk],cls[msk]),1)
        cntm=cntm+cntm.transpose(1,0,2)   # symmetrise: entries = (count_ij+count_ji)/(2 cnt)
        keep=[i for i in range(na) if cntm[i].any()]
        cntm=cntm[np.ix_(keep,keep)]; out.append((cntm,[int(r),[int(v) for v in keep]]))
    return out
BL=[((),(0,1),(2,3)),((0,),(1,),(2,)),((0,1),(2,),(3,))]
if N>=5: BL+=[((0,1,2),(3,),(4,)),((0,),(1,2),(3,4))]
if N>=6: BL+=[((),(0,1,2),(3,4,5)),((0,1),(2,3),(4,5)),((0,1,2,3),(4,),(5,))]
MB=[]; BD=[]
for roots,Aa,Bb in BL:
    for (m,info) in blocks(roots,Aa,Bb):
        if m.shape[0]>0: MB.append(m); BD.append([list(roots),list(Aa),list(Bb)]+info)
print("classes",NC,"G",len(G),"blocks",[m.shape[0] for m in MB],flush=True)
Gn=np.array([[float(v) for v in g] for g in G]); bn=np.array([float(v) for v in beta])
lam=cp.Variable(len(G),nonneg=True); Bv=cp.Variable(); Ys=[cp.Variable((m.shape[0],m.shape[0]),PSD=True) for m in MB]
expr=bn+lam@Gn
for Y,m in zip(Ys,MB):
    k=m.shape[0]; Mf=(m/ (2*cnt[None,None,:])).reshape(k*k,NC)
    expr=expr+cp.reshape(Y,(1,k*k),order='C')@Mf
prob=cp.Problem(cp.Minimize(Bv),[cp.reshape(expr,(NC,))<=Bv]); prob.solve(solver='CLARABEL')
print("numerical dual",prob.value,prob.status,flush=True)
rf=lambda t: Fr(round(t*DEN),DEN)
lamR=[max(Fr(0),rf(v)) for v in lam.value]
YR=[]
for Y in Ys:
    w,V=np.linalg.eigh(Y.value); w=np.clip(w,0,None); L=V*np.sqrt(w)
    LR=[[rf(L[i][j]) for j in range(L.shape[1])] for i in range(L.shape[0])]; k=len(LR)
    YR.append([[sum(LR[i][t]*LR[j][t] for t in range(k)) for j in range(k)] for i in range(k)])
worst=None
for c in range(NC):
    v=beta[c]+sum(l*g[c] for l,g in zip(lamR,G) if l)
    for Y,m in zip(YR,MB):
        k=m.shape[0]
        v+=sum(Y[i][j]*Fr(int(m[i,j,c]),2*int(cnt[c])) for i in range(k) for j in range(k) if m[i,j,c])
    worst=v if worst is None or v>worst else worst
print("EXACT certified bound:",worst,"=",float(worst))
import json
# dump: class representatives (edge lists), constraint descriptors, lambdas, block descriptors + Y
reps={}
for i in range(len(lab)):
    c=int(cls[i])
    if c not in reps: reps[c]=[list(PN[j]) for j in range(P) if lab[i,j]]
json.dump({"N":N,"bound":str(worst),"reps":[reps[c] for c in range(NC)],
           "lam":[str(l) for l in lamR],"Gdesc":GD,"Y":[[[str(v) for v in row] for row in Y] for Y in YR],"Bdesc":BD},
          open(f"cert_gen{N}.json","w"))
print("dumped")
