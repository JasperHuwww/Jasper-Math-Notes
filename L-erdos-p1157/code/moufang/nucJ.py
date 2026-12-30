import numpy as np, sys, pickle, itertools
exec(open('cext.py').read().split("stats={}; examples=[]")[0])
exec("def octalg"+open('cextO.py').read().split("def octalg")[1].split("res={}")[0]) if False else None
src=open('cextO.py').read()
exec(src[src.index("C7"):src.index("def octalg")].split("\n",0)[0]) if False else None
def sp(V,d):
    V=[v%p for v in V if v.any()]
    if not V: return np.zeros((0,d),dtype=np.int64)
    R=rref(np.array(V))[0]; return R[R.any(1)]
def rk(V,d): return len(sp(V,d))
def info(C):
    d=C.shape[0]; br=brf(C); E=np.eye(d,dtype=np.int64)
    J=lambda x,y,z:(br(br(x,y),z)+br(br(y,z),x)+br(br(z,x),y))%p
    Jt=(np.einsum('abk,kcl->abcl',C,C)+np.einsum('bck,kal->abcl',C,C)+np.einsum('cak,kbl->abcl',C,C))%p
    if not Jt.any(): return None
    Z=nullspace(C.reshape(d,-1).T); N=nullspace(Jt.reshape(d,-1).T)
    J1=sp([J(E[a],E[b],E[c]) for a,b,c in itertools.combinations(range(d),3)],d)
    # Ann(J1): x with [x,j]=0
    A=nullspace(np.einsum('xjk,aj->xak',C,J1).reshape(d,-1).T) if len(J1) else np.eye(d,dtype=np.int64)
    # N2: J(x,L,L) in Z  -> mod Z ; compute quotient check: x s.t. [J(x,a,b),c]=0
    JZ=np.einsum('xabk,kcl->xabcl',Jt,C)%p
    N2=nullspace(JZ.reshape(d,-1).T)
    Z2=nullspace(np.einsum('xak,kcl->xacl',C,C).reshape(d,-1).T)
    NA=nullspace(np.vstack([Jt.reshape(d,-1).T, np.einsum('xjk,aj->xak',C,J1).reshape(d,-1).T])) if len(J1) else N
    # T1: [Nuc, J1]=0 ?
    t1= not (np.einsum('nx,aj,xjk->nak',N,J1,C)%p).any() if len(J1) and len(N) else True
    # T2: [N2, J1] = 0 ?
    t2= not (np.einsum('nx,aj,xjk->nak',N2,J1,C)%p).any() if len(J1) and len(N2) else True
    # (**) exists x in N2 ∩ Ann(J1) not in Z2
    N2A=nullspace(np.vstack([JZ.reshape(d,-1).T, np.einsum('xjk,aj->xak',C,J1).reshape(d,-1).T]))
    star= rk(list(N2A)+list(Z2),d) > len(Z2)
    return dict(dZ=len(Z),dN=len(N),dNA=len(NA),T1=t1,T2=t2,star=star)
found=pickle.load(open('found.pkl','rb')); algs=[]
for S in found:
    C=np.zeros((5,5,5),dtype=np.int64)
    for (i,j),k in S.items(): C[i,j,k]=1; C[j,i,k]=p-1
    algs.append(C)
for t in range(60):
    k=int(rng.integers(2,4)); C=np.zeros((k,k,k),dtype=np.int64)
    for s in range(8):
        if C.shape[0]>=12: break
        C2=extend(C,int(rng.integers(1,3)))
        if C2 is None: break
        C=C2
    algs.append(C)
res={}
for C in algs:
    r=info(C)
    if r is None: continue
    key=(r['T1'],r['T2'],r['star'],r['dNA']>r['dZ'])
    res[key]=res.get(key,0)+1
print("(T1 [Nuc,J1]=0, T2 [N2,J1]=0, (**) exists, Nuc∩Ann(J1) > Z):count")
for k,v in sorted(res.items()): print(k,v)
