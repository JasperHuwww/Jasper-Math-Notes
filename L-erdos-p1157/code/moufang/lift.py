import numpy as np, sys, pickle, itertools
exec(open('nucJ.py').read().split("found=pickle.load")[0])
def sub(C,cond_rows): return nullspace(cond_rows)
def check(C):
    d=C.shape[0]; br=brf(C); E=np.eye(d,dtype=np.int64)
    J=lambda x,y,z:(br(br(x,y),z)+br(br(y,z),x)+br(br(z,x),y))%p
    Jt=(np.einsum('abk,kcl->abcl',C,C)+np.einsum('bck,kal->abcl',C,C)+np.einsum('cak,kbl->abcl',C,C))%p
    if not Jt.any(): return None
    J1=sp([J(E[a],E[b],E[c]) for a,b,c in itertools.combinations(range(d),3)],d)
    adC=lambda S: np.einsum('xak,kcl->xacl',S,C)  # placeholder
    # Z, Z2 as subspaces; membership tests via conditions
    Z=nullspace(C.reshape(d,-1).T)
    Z2=nullspace(np.einsum('xak,kcl->xacl',C,C).reshape(d,-1).T)
    # project mod Z2: condition "v in Z2" <=> [[v,a],c]=0 ; "J(x,L,L) in Z2" <=> [[J(x,a,b),c],e]=0
    cN3=np.einsum('xabk,kcl,lem->xabcem',Jt,C,C).reshape(d,-1).T%p
    cAnnZ=np.einsum('xjk,aj,kcl->xacl',C,J1,C).reshape(d,-1).T%p     # [[x,j],c]=0  => [x,J1] in Z
    X=nullspace(np.vstack([cN3,cAnnZ]))
    bad=0; tot=0
    for x in X:
        for c in range(d):
            y=br(x,E[c]);
            if not y.any(): continue
            tot+=1
            # y in N2: [J(y,a,b),e]=0 ; y in Ann(J1): [y,j]=0
            n2=not (np.einsum('x,xabk,kcl->abcl',y,Jt,C)%p).any()
            ann=not (np.einsum('x,aj,xjk->ak',y,J1,C)%p).any() if len(J1) else True
            if not(n2 and ann): bad+=1
    return bad,tot,len(X)
found=pickle.load(open('found.pkl','rb')); algs=[]
for S in found:
    C=np.zeros((5,5,5),dtype=np.int64)
    for (i,j),k in S.items(): C[i,j,k]=1; C[j,i,k]=p-1
    algs.append(C)
for t in range(80):
    k=int(rng.integers(2,4)); C=np.zeros((k,k,k),dtype=np.int64)
    for s in range(9):
        if C.shape[0]>=12: break
        C2=extend(C,int(rng.integers(1,3)))
        if C2 is None: break
        C=C2
    algs.append(C)
B=T=0; n=0
for C in algs:
    r=check(C)
    if r is None: continue
    n+=1; B+=r[0]; T+=r[1]
    if r[0]: print("FAIL in alg dim",C.shape[0],r)
print("algebras",n,"claim failures",B,"/",T)
