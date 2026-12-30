# random nilpotent Malcev algebras over F_p via iterated central extensions with random Malcev 2-cocycles
import numpy as np, sys
p=int(sys.argv[1]); TRIALS=int(sys.argv[2]); seed=int(sys.argv[3]); MAXD=int(sys.argv[4]) if len(sys.argv)>4 else 11
rng=np.random.default_rng(seed)
def rref(M):
    M=np.array(M,dtype=np.int64)%p; r=0; piv=[]
    R,Cn=M.shape
    for c in range(Cn):
        if r==R: break
        nz=np.flatnonzero(M[r:,c])
        if len(nz)==0: continue
        k=r+nz[0]; M[[r,k]]=M[[k,r]]; M[r]=M[r]*pow(int(M[r,c]),-1,p)%p
        col=M[:,c].copy(); col[r]=0
        M=(M-np.outer(col,M[r]))%p; piv.append(c); r+=1
    return M[:r],piv
def nullspace(M):
    Rm,piv=rref(M); n=M.shape[1]; free=[c for c in range(n) if c not in piv]; B=[]
    for f in free:
        v=np.zeros(n,dtype=np.int64); v[f]=1
        for i,c in enumerate(piv): v[c]=(-Rm[i,f])%p
        B.append(v)
    return np.array(B,dtype=np.int64).reshape(-1,n)
def brf(C): return lambda x,y: np.einsum('...i,...j,ijk->...k',x,y,C)%p
def cocycles(C):
    d=C.shape[0]; br=brf(C); E=np.eye(d,dtype=np.int64)
    J=lambda x,y,z:(br(br(x,y),z)+br(br(y,z),x)+br(br(z,x),y))%p
    iu,ju=np.triu_indices(d,1)
    def coef(u,v): # rows: coefficient vector of theta(u,v) in theta_{ij}, i<j
        O=np.einsum('...i,...j->...ij',u,v); A=O-np.swapaxes(O,-1,-2); return A[...,iu,ju]
    Xs=[E[i] for i in range(d)]+[(E[i]+E[j])%p for i in range(d) for j in range(i+1,d)]
    rows=[]
    Y=np.repeat(E,d,axis=0); W=np.tile(E,(d,1))
    for x in Xs:
        X=np.broadcast_to(x,Y.shape)
        xw=br(X,W)
        r=coef(br(X,Y),xw)+coef(br(Y,xw),X)+coef(br(xw,X),Y)-coef(J(X,Y,W),X)
        rows.append(r%p)
    Mx=np.concatenate(rows)
    Mx=Mx[Mx.any(1)]
    return nullspace(Mx) if len(Mx) else np.eye(len(iu),dtype=np.int64), iu, ju
def extend(C,r):
    d=C.shape[0]; Z,iu,ju=cocycles(C)
    if len(Z)==0: return None
    Cn=np.zeros((d+r,d+r,d+r),dtype=np.int64); Cn[:d,:d,:d]=C
    for k in range(r):
        th=(rng.integers(0,p,len(Z))@Z)%p
        for t,(i,j) in enumerate(zip(iu,ju)):
            Cn[i,j,d+k]=th[t]; Cn[j,i,d+k]=(-th[t])%p
    return Cn
def analyze(C):
    d=C.shape[0]; br=brf(C); E=np.eye(d,dtype=np.int64)
    Jt=(np.einsum('abk,kcl->abcl',C,C)+np.einsum('bck,kal->abcl',C,C)+np.einsum('cak,kbl->abcl',C,C))%p
    lie=not Jt.any()
    Zb=nullspace(np.transpose(C,(0,1,2)).reshape(d,-1).T)  # z with C[z,j,k]=0 for all j,k
    Nb=nullspace(Jt.reshape(d,-1).T)
    # LCS
    L=[E]
    while True:
        prods=np.einsum('ai,bj,ijk->abk',L[-1],E,C).reshape(-1,d)%p
        nx,_=rref(prods) if len(prods) else (np.zeros((0,d)),[])
        nx=nx[nx.any(1)] if len(nx) else nx
        if len(nx)==len(L[-1]): break
        L.append(nx)
        if len(nx)==0: break
    c=len(L)-1 if len(L[-1])==0 else None
    filt=True
    if c:
        for i in range(1,c+1):
            for j in range(i,c+1):
                tgt=L[i+j-1] if i+j-1<len(L) else np.zeros((0,d),dtype=np.int64)
                prods=np.einsum('ai,bj,ijk->abk',L[i-1],L[j-1],C).reshape(-1,d)%p
                if not prods.any(): continue
                if len(tgt)==0: filt=False; break
                r0=len(rref(tgt)[0]); r1=len(rref(np.vstack([tgt,prods]))[0])
                if r1>r0: filt=False; break
            if not filt: break
    return lie,len(Zb),len(Nb),c,filt,[len(x) for x in L]

tri=[(1,2,3),(1,4,5),(1,7,6),(2,4,6),(2,5,7),(3,4,7),(3,6,5)]
C7=np.zeros((7,7,7),dtype=np.int64)
for (i,j,k) in tri:
    for (a,b,c) in [(i,j,k),(j,k,i),(k,i,j)]:
        C7[a-1,b-1,c-1]=2%p; C7[b-1,a-1,c-1]=(-2)%p
def octalg(K):  # O0 (x) t F[t]/t^K, basis (deg 1..K-1, unit)
    D=K-1; d=7*D; C=np.zeros((d,d,d),dtype=np.int64)
    for i in range(D):
        for j in range(D):
            if i+j+2<=K-1:
                k=i+j+1
                C[7*i:7*i+7,7*j:7*j+7,7*k:7*k+7]=C7
    return C

def nucz(C):
    d=C.shape[0]
    Jt=(np.einsum('abk,kcl->abcl',C,C)+np.einsum('bck,kal->abcl',C,C)+np.einsum('cak,kbl->abcl',C,C))%p
    if not Jt.any(): return None
    return len(nullspace(Jt.reshape(d,-1).T))-len(nullspace(C.reshape(d,-1).T))
def ext_with(C,Z,iu,ju,r):
    d=C.shape[0]; Cn=np.zeros((d+r,d+r,d+r),dtype=np.int64); Cn[:d,:d,:d]=C
    for k in range(r):
        th=(rng.integers(0,p,len(Z))@Z)%p
        for t,(i,j) in enumerate(zip(iu,ju)):
            Cn[i,j,d+k]=th[t]; Cn[j,i,d+k]=(-th[t])%p
    return Cn
best=99
for trial in range(TRIALS):
    start=int(rng.integers(0,3))
    if start==0: C=octalg(3)
    elif start==1:
        k=3; C=np.zeros((k,k,k),dtype=np.int64)
    else:
        n=2; d=2*n+3; C=np.zeros((d,d,d),dtype=np.int64)
        def setb(i,j,k,c=1): C[i,j,k]=(C[i,j,k]+c)%p; C[j,i,k]=(C[j,i,k]-c)%p
        for i in range(n): setb(i,n+i,2*n)
        setb(2*n,2*n+1,2*n+2)
    hist=[]
    for step in range(6):
        if C.shape[0]>20: break
        Z,iu,ju=cocycles(C)
        if len(Z)==0: break
        cands=[ext_with(C,Z,iu,ju,int(rng.integers(1,3))) for _ in range(6)]
        scores=[(nucz(c) if nucz(c) is not None else 999) for c in cands]
        i=int(np.argmin(scores)); C=cands[i]; hist.append(scores[i])
    g=nucz(C)
    print("start",start,"dims",C.shape[0],"nuc-z gap history",hist,flush=True)
    if g==0: print("!!! FOUND Nuc=Z non-Lie"); import pickle; pickle.dump(C,open('nucZ_ex.pkl','wb')); break
