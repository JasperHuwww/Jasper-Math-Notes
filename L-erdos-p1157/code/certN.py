"""Exact rational certificate for the N=4 tripartite flag bound (Latin (7,4)-free shadows).
Builds data with Fractions, solves the dual numerically, rounds, verifies exactly."""
import itertools, sys, numpy as np, cvxpy as cp
from fractions import Fraction as Fr
N=int(sys.argv[2]) if len(sys.argv)>2 else 4; PN=list(itertools.combinations(range(N),2))
objs=[]
for cl in itertools.product(range(3),repeat=N):
    cross=[p for p in PN if cl[p[0]]!=cl[p[1]]]
    for mask in range(1<<len(cross)): objs.append((cl,frozenset(cross[i] for i in range(len(cross)) if mask>>i&1)))
def canon(o):
    cl,E=o; best=None
    for perm in itertools.permutations(range(N)):
        c2=tuple(cl[perm.index(i)] for i in range(N)); E2=tuple(sorted(tuple(sorted((perm[a],perm[b]))) for a,b in E))
        if best is None or (c2,E2)<best: best=(c2,E2)
    return best
cmap={}; cid=[]
for o in objs:
    k=canon(o); cmap.setdefault(k,len(cmap)); cid.append(cmap[k])
NC=len(cmap); cnt=[0]*NC
for c in cid: cnt[c]+=1
adj=lambda E,a,b:(min(a,b),max(a,b)) in E
def expect(F):
    a=[Fr(0)]*NC
    for o,c in zip(objs,cid):
        v=F(*o)
        if v: a[c]+=Fr(v)/cnt[c]
    return a
roles=list(itertools.permutations(range(3)))
G=[]; EQ=[]   # G: g@x >= 0 ; EQ: (e, rhs) with e@x = rhs
for (A,B,Cc) in roles:
    def degbal(cl,E,A=A,B=B,Cc=Cc):
        if cl[0]!=B: return 0
        return int(cl[1]==A and adj(E,0,1))-int(cl[1]==Cc and adj(E,0,1))
    EQ.append((expect(degbal),Fr(0)))
    for k in range(3):
        for a in (0,1): EQ.append((expect(lambda cl,E,k=k,a=a: degbal(cl,E)*int(cl[2]==k and adj(E,0,2)==a)),Fr(0)))
    def link(cl,E,A=A,B=B,Cc=Cc):
        if not(cl[0]==A and cl[1]==B and cl[2]==Cc and adj(E,0,1) and adj(E,0,2)): return 0
        return Fr(1,2)-int(adj(E,1,2))
    G.append(expect(link))
    for k in range(3):
        for a in (0,1): G.append(expect(lambda cl,E,k=k,a=a: link(cl,E)*int(cl[3]==k and adj(E,0,3)==a)))
    def pair(cl,E,A=A,B=B,Cc=Cc):
        if not(cl[0]==A and cl[1]==A): return 0
        if cl[2]==B: return int(adj(E,0,2))+int(adj(E,1,2))-int(adj(E,0,2) and adj(E,1,2))
        if cl[2]==Cc: return -2*int(adj(E,0,2) and adj(E,1,2))
        return 0
    G.append(expect(pair))
    for k in range(3):
        for a in (0,1):
            for b in (0,1): G.append(expect(lambda cl,E,k=k,a=a,b=b: pair(cl,E)*int(cl[3]==k and adj(E,0,3)==a and adj(E,1,3)==b)))

    if N>=5:
        for k3 in range(3):
          for k4 in range(3):
            for pat in itertools.product((0,1),repeat=5):
                G.append(expect(lambda cl,E,k3=k3,k4=k4,pat=pat: pair(cl,E)*int(cl[3]==k3 and cl[4]==k4 and (adj(E,0,3),adj(E,1,3),adj(E,0,4),adj(E,1,4),adj(E,3,4))==pat)))
            for pat in itertools.product((0,1),repeat=3):
                G.append(expect(lambda cl,E,k3=k3,k4=k4,pat=pat: link(cl,E)*int(cl[3]==k3 and cl[4]==k4 and (adj(E,0,3),adj(E,0,4),adj(E,3,4))==pat)))
for k in range(3): EQ.append((expect(lambda cl,E,k=k: int(cl[0]==k)),Fr(1,3)))
beta=[9*v for v in expect(lambda cl,E: int(cl[0]==0 and cl[1]==1 and adj(E,0,1)))]
# moment blocks: dict key -> matrix of Fraction vectors
def blocks(roots,Aa,Bb):
    out={}
    for o,c in zip(objs,cid):
        cl,E=o
        key=(tuple(cl[r] for r in roots),tuple(adj(E,a,b) for a,b in itertools.combinations(roots,2)))
        def fl(ex): return tuple((cl[v],)+tuple(adj(E,r,v) for r in roots)+tuple(adj(E,a,b) for a,b in itertools.combinations(ex,2)) for v in ex)
        out.setdefault(key,{}).setdefault((fl(Aa),fl(Bb)),[Fr(0)]*NC)[c]+=Fr(1,cnt[c])
    res=[]
    for key,D in out.items():
        fls=sorted(set(i for i,j in D)|set(j for i,j in D)); idx={f:k for k,f in enumerate(fls)}; k=len(fls)
        M=[[[Fr(0)]*NC for _ in range(k)] for _ in range(k)]
        for (i,j),v in D.items():
            for c in range(NC):
                M[idx[i]][idx[j]][c]+=v[c]/2; M[idx[j]][idx[i]][c]+=v[c]/2
        res.append(M)
    return res
BL=[]
BLS=[((),(0,1),(2,3)),((0,),(1,),(2,)),((0,1),(2,),(3,))]
if N>=5: BLS+=[((0,1,2),(3,),(4,)),((0,),(1,2),(3,4))]
for roots,Aa,Bb in BLS: BL+=blocks(roots,Aa,Bb)
print("classes",NC,"G",len(G),"EQ",len(EQ),"blocks",[len(M) for M in BL],flush=True)
# numerical dual: minimize Bv s.t. for all c: beta_c + sum lam g_c + sum <Y,M_c> + sum nu (e_c - rhs) <= Bv
f=lambda v: np.array([float(t) for t in v])
Gn=np.array([f(g) for g in G]); En=np.array([f(e) for e,_ in EQ]); rhs=np.array([float(r) for _,r in EQ])
lam=cp.Variable(len(G),nonneg=True); nu=cp.Variable(len(EQ)); Bv=cp.Variable()
Ys=[cp.Variable((len(M),len(M)),PSD=True) for M in BL]
Mn=[np.array([[f(M[i][j]) for j in range(len(M))] for i in range(len(M))]) for M in BL]  # k x k x NC
expr=f(beta)+lam@Gn+nu@(En-rhs[:,None])
for Y,M in zip(Ys,Mn): expr=expr+cp.hstack([cp.sum(cp.multiply(Y,M[:,:,c])) for c in range(NC)])
prob=cp.Problem(cp.Minimize(Bv),[expr<=Bv]); prob.solve(solver='CLARABEL')
print("numerical dual bound",prob.value,flush=True)
# rounding
D=int(sys.argv[1]) if len(sys.argv)>1 else 10**6
rf=lambda t: Fr(round(t*D),D)
lamR=[max(Fr(0),rf(v)) for v in lam.value]; nuR=[rf(v) for v in nu.value]
YR=[]
for Y in Ys:
    w,V=np.linalg.eigh(Y.value); w=np.clip(w,0,None)
    L=V*np.sqrt(w)  # Y ~ L L^T
    LR=[[rf(L[i][j]) for j in range(L.shape[1])] for i in range(L.shape[0])]
    k=len(LR); YR.append([[sum(LR[i][t]*LR[j][t] for t in range(k)) for j in range(k)] for i in range(k)])
best=None
for c in range(NC):
    v=beta[c]+sum(l*g[c] for l,g in zip(lamR,G) if l)+sum(n_*(e[c]-r) for n_,(e,r) in zip(nuR,EQ) if n_)
    for Y,M in zip(YR,BL):
        k=len(M); v+=sum(Y[i][j]*M[i][j][c] for i in range(k) for j in range(k))
    best=v if best is None or v>best else best
print("EXACT certified bound:",best,"=",float(best))
