# Targeted N* search: central extensions L = K +_theta C where theta ranges over the FULL Malcev cocycle space (incl. inhomogeneous),
# random quotients of the universal extension of dims r=1..R.  Report min (dim Nuc - dim Z) over non-Lie L.
import numpy as np, sys, pickle
exec(open('cext.py').read().split("stats={}; examples=[]")[0])
def nz(C):
    d=C.shape[0]
    Jt=(np.einsum('abk,kcl->abcl',C,C)+np.einsum('bck,kal->abcl',C,C)+np.einsum('cak,kbl->abcl',C,C))%p
    if not Jt.any(): return None
    return len(nullspace(Jt.reshape(d,-1).T))-len(nullspace(C.reshape(d,-1).T))
def ext(C,Z,iu,ju,r):
    d=C.shape[0]; Cn=np.zeros((d+r,d+r,d+r),dtype=np.int64); Cn[:d,:d,:d]=C
    T=(rng.integers(0,p,(r,len(Z)))@Z)%p
    for k in range(r):
        Cn[iu,ju,d+k]=T[k]; Cn[ju,iu,d+k]=(-T[k])%p
    return Cn
Ks=[]
found=pickle.load(open('found.pkl','rb'))
for S in found[:40]:
    C=np.zeros((5,5,5),dtype=np.int64)
    for (i,j),k in S.items(): C[i,j,k]=1; C[j,i,k]=p-1
    Ks.append(("d5",C))
for t in range(40):
    k=int(rng.integers(2,4)); C=np.zeros((k,k,k),dtype=np.int64)
    for s in range(6):
        if C.shape[0]>=9: break
        C2=extend(C,int(rng.integers(1,3)))
        if C2 is None: break
        C=C2
    Ks.append(("rnd",C))
best=(99,None); hist={}
for name,K in Ks:
    Z,iu,ju=cocycles(K)
    if len(Z)==0: continue
    for r in (1,2,3):
        for s in range(15):
            L=ext(K,Z,iu,ju,r); g=nz(L)
            if g is None: continue
            hist[g]=hist.get(g,0)+1
            if g<best[0]: best=(g,(name,K.shape[0],r)); print("new best gap",g,"K",name,"dimK",K.shape[0],"r",r,flush=True)
            if g==0: pickle.dump(L,open('nucZ_ex.pkl','wb')); print("!!! Nuc=Z example saved"); sys.exit()
print("gap histogram",sorted(hist.items()))
