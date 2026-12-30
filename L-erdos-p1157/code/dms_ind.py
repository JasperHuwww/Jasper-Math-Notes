"""Vectorised tripartite flag SDP (same constraint families as trisdp5.py), any N<=6."""
import itertools, numpy as np, cvxpy as cp, sys, time
fn_indep=True
N=int(sys.argv[1]); SP=int(sys.argv[2]); ORI=set(int(c) for c in sys.argv[3]); GAM=float(sys.argv[4])   # orientations kept: classes X whose angles are closed <=1   # max # spare multiplier vertices
t0=time.time(); PN=list(itertools.combinations(range(N),2)); P=len(PN); pidx={p:i for i,p in enumerate(PN)}
rows=[]
for cl in itertools.product(range(3),repeat=N):
    cross=[i for i,(a,b) in enumerate(PN) if cl[a]!=cl[b]]
    m=np.arange(1<<len(cross),dtype=np.int64); adj=np.zeros((len(m),P),dtype=np.int8)
    for j,i in enumerate(cross): adj[:,i]=(m>>j)&1
    rows.append(np.hstack([np.repeat(np.array(cl,dtype=np.int8)[None,:],len(m),0),adj]))
X=np.vstack(rows); M=len(X)
pw=np.concatenate([3**np.arange(N,dtype=np.int64)*(1<<P),(1<<np.arange(P,dtype=np.int64))])
best=None
for perm in itertools.permutations(range(N)):
    Y=np.empty_like(X)
    for v in range(N): Y[:,perm[v]]=X[:,v]
    for i,(a,b) in enumerate(PN): Y[:,N+pidx[tuple(sorted((perm[a],perm[b])))]]=X[:,N+i]
    code=Y.astype(np.int64)@pw; best=code if best is None else np.minimum(best,code)
uniq,cls=np.unique(best,return_inverse=True); NC=len(uniq); cnt=np.bincount(cls,minlength=NC).astype(float)
print("objects",M,"classes",NC,round(time.time()-t0,1),flush=True)
CL=lambda v: X[:,v]
A_=lambda a,b: X[:,N+pidx[(min(a,b),max(a,b))]].astype(bool)
agg=lambda F: np.bincount(cls,weights=np.asarray(F,dtype=float),minlength=NC)/cnt
one=np.ones(M,dtype=bool)
def pats(roots,spare):
    out=[one]
    for k in range(1,min(SP,len(spare))+1):
        sp=spare[:k]; pairs=[(r,v) for v in sp for r in roots]+list(itertools.combinations(sp,2))
        for cls_ in itertools.product(range(3),repeat=k):
            base=one.copy()
            for v,c in zip(sp,cls_): base&=(CL(v)==c)
            for bits in itertools.product((0,1),repeat=len(pairs)):
                m=base.copy()
                for (a,b),t in zip(pairs,bits): m&=(A_(a,b)==bool(t))
                if m.any(): out.append(m)
    return out
le=[]; eq=[]
for (A,B,Cc) in itertools.permutations(range(3)):
    db=(CL(0)==B)*((CL(1)==A)&A_(0,1))*1.0-(CL(0)==B)*((CL(1)==Cc)&A_(0,1))
    for g in pats((0,),list(range(2,N))): eq.append(agg(g*db))
    if A in ORI:
      lk=((CL(0)==A)&(CL(1)==B)&(CL(2)==Cc)&A_(0,1)&A_(0,2))*(0.5-A_(1,2))
      for g in pats((0,),list(range(3,N))): le.append(agg(g*lk))   # angle at class A
      cd=((CL(0)==A)&(CL(1)==B)&A_(0,1)&(CL(2)==Cc))*(A_(0,2)*1.0-(A_(0,2)&A_(1,2)))
      for g in pats((0,1),list(range(3,N))): le.append(agg(g*cd))  # angle at vertex 0 (class A)
    if B not in ORI: continue
    pr=((CL(0)==A)&(CL(1)==A))*(((CL(2)==B)*((A_(0,2)|A_(1,2))*1.0))-2.0*((CL(2)==Cc)&A_(0,2)&A_(1,2)))
    for g in pats((0,1),list(range(3,N))): le.append(agg(g*pr))
LE=np.array(le); LE=LE[np.abs(LE).max(1)>1e-12]; EQ=np.array(eq); EQ=EQ[np.abs(EQ).max(1)>1e-12]
print("constraints",LE.shape,EQ.shape,round(time.time()-t0,1),flush=True)
x=cp.Variable(NC,nonneg=True); C=[cp.sum(x)==1, LE@x>=0, EQ@x==0]
MS=[1/(2+GAM),GAM/(2+GAM),1/(2+GAM)]
for k in range(3): C.append(agg(CL(0)==k)@x==MS[k])
if len(sys.argv)>5 or fn_indep:
    for t in itertools.product(range(3),repeat=N):
        msk=np.ones(M,dtype=bool)
        for v,c in enumerate(t): msk&=(CL(v)==c)
        C.append(agg(msk)@x==float(np.prod([MS[c] for c in t])))
def blocks(roots,Aex,Bex):
    rp=list(itertools.combinations(roots,2))
    def code(ex):
        k=np.zeros(M,dtype=np.int64); mul=1
        for v in ex: k+=CL(v).astype(np.int64)*mul; mul*=3
        for v in ex:
            for r in roots: k+=A_(r,v).astype(np.int64)*mul; mul*=2
        for u,w in itertools.combinations(ex,2): k+=A_(u,w).astype(np.int64)*mul; mul*=2
        return k,mul
    ka,na=code(Aex); kb,nb=code(Bex)
    tk=np.zeros(M,dtype=np.int64); mul=1
    for r in roots: tk+=CL(r).astype(np.int64)*mul; mul*=3
    for u,w in rp: tk+=A_(u,w).astype(np.int64)*mul; mul*=2
    out=[]
    for t in np.unique(tk):
        msk=tk==t; used=np.unique(np.concatenate([ka[msk],kb[msk]])); idx={u:i for i,u in enumerate(used)}
        ia=np.searchsorted(used,ka[msk]); ib=np.searchsorted(used,kb[msk]); k=len(used)
        lin=np.zeros((k,k,NC)); np.add.at(lin,(ia,ib,cls[msk]),1/cnt[cls[msk]]); out.append(lin)
    return out
BL=[((),(0,1),(2,3)),((0,),(1,),(2,)),((0,1),(2,),(3,))]
if N>=5: BL+=[((0,1,2),(3,),(4,)),((0,),(1,2),(3,4))]
if N>=6: BL+=[((),(0,1,2),(3,4,5)),((0,1),(2,3),(4,5)),((0,1,2,3),(4,),(5,))]
nb=0
for roots,Aa,Bb in BL:
    for lin in blocks(roots,Aa,Bb):
        k=lin.shape[0]; Q=cp.reshape(lin.reshape(k*k,NC)@x,(k,k),order='C'); C.append((Q+Q.T)/2>>0); nb+=1
print("blocks",nb,"built",round(time.time()-t0,1),flush=True)
beta=agg((CL(0)==0)&(CL(1)==2)&A_(0,1))/(MS[0]*MS[2])
prob=cp.Problem(cp.Maximize(beta@x),C); prob.solve(solver='CLARABEL')
print(f"N={N} ORI={sorted(ORI)} gamma={GAM}: max RS-face density {prob.value:.9f} {prob.status} ({round(time.time()-t0)}s)",flush=True)

