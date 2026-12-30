import numpy as np, sys, pickle, itertools
exec(open('cext.py').read().split("stats={}; examples=[]")[0])
def sp(V,d):
    V=[v%p for v in V if np.asarray(v).any()]
    if not V: return np.zeros((0,d),dtype=np.int64)
    R=rref(np.array(V))[0]; return R[R.any(1)]
def ucs(C):
    d=C.shape[0]; Zs=[np.zeros((0,d),dtype=np.int64)]
    while True:
        Zp=Zs[-1]
        # x with [x,L] in span Zp : solve [x,e_j] - sum coeff*Zp =0 -> nullspace on augmented
        Mx=C.reshape(d,-1)    # x -> [x,e_j]_k flattened (j,k)
        if len(Zp):
            blocks=[Mx]
            for j in range(d):
                B=np.zeros((len(Zp),d*d),dtype=np.int64); B[:,j*d:(j+1)*d]=(-Zp)%p; blocks.append(B)
            A=np.vstack(blocks); N=nullspace(A.T); Zn=sp(list(N[:,:d]),d)
        else:
            Zn=sp(list(nullspace(Mx.T)),d)
        if len(Zn)==len(Zp): return Zs
        Zs.append(Zn)
        if len(Zn)==d: return Zs
def contained(A,B,d):
    if len(A)==0: return True
    return len(sp(list(B)+list(A),d))==len(sp(list(B),d))
def nuc(C):
    d=C.shape[0]
    Jt=(np.einsum('abk,kcl->abcl',C,C)+np.einsum('bck,kal->abcl',C,C)+np.einsum('cak,kbl->abcl',C,C))%p
    if not Jt.any(): return None
    return sp(list(nullspace(Jt.reshape(d,-1).T)),d)
def gap(C):
    N=nuc(C)
    if N is None: return None
    d=C.shape[0]; Z=sp(list(nullspace(C.reshape(d,-1).T)),d); return len(N)-len(Z)
cands=[]; tried=0
for t in range(400):
    k=int(rng.integers(2,5)); C=np.zeros((k,k,k),dtype=np.int64)
    for s in range(10):
        if C.shape[0]>=int(rng.integers(8,13)): break
        C2=extend(C,int(rng.integers(1,3)))
        if C2 is None: break
        C=C2
    N=nuc(C)
    if N is None: continue
    tried+=1; d=C.shape[0]; Zs=ucs(C)
    if len(Zs)<4: continue
    Z1,Z3=Zs[1],Zs[3]
    if len(N)==len(Z1): print("!!! Nuc=Z found directly"); pickle.dump(C,open('nucZ_direct.pkl','wb'))
    if not contained(N,Z3,d): continue
    # [Nuc,K^2] in Z ?
    K2=sp([np.einsum('i,j,ijk->k',np.eye(d,dtype=np.int64)[a],np.eye(d,dtype=np.int64)[b],C)%p for a in range(d) for b in range(d)],d)
    NK2=[np.einsum('i,j,ijk->k',n,m,C)%p for n in N for m in K2]
    if not contained(sp(NK2,d),Z1,d): continue
    cands.append(C)
print("non-Lie random K:",tried," shallow-nucleus candidates:",len(cands))
best=99; hist={}
for C in cands:
    Zc,iu,ju=cocycles(C); d=C.shape[0]
    if len(Zc)==0: continue
    for s in range(150):
        r=1+s%3; T=(rng.integers(0,p,(r,len(Zc)))@Zc)%p
        L=np.zeros((d+r,)*3,dtype=np.int64); L[:d,:d,:d]=C
        for k in range(r): L[iu,ju,d+k]=T[k]; L[ju,iu,d+k]=(-T[k])%p
        g=gap(L); hist[g]=hist.get(g,0)+1
        if g==0: print("!!! counterexample"); pickle.dump(L,open('nucZ_ex.pkl','wb')); sys.exit()
print("gap histogram over extensions of shallow K:",sorted(hist.items()))
