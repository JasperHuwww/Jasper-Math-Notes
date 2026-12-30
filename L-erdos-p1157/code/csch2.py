import numpy as np, itertools
exec(open('csch.py').read().split("n=7")[0])
n=6
for L in [latin(n), jm(n)]:
    rowsym=np.zeros((n,n),int); colsym=np.zeros((n,n),int)
    for a in range(n):
        for c in range(n): rowsym[a,L[a,c]]=c; colsym[c,L[a,c]]=a
    cz=lambda: rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    f,g,h,k=cz(),cz(),cz(),cz()
    Psi=np.zeros((n,n,n),complex)
    for b,s,s2,d in itertools.product(range(n),repeat=4):
        Psi[b,s,s2]+=f[colsym[d,s],rowsym[b,s]]*np.conj(f[colsym[d,s2],rowsym[b,s2]])*h[colsym[d,s],d]*np.conj(h[colsym[d,s2],d])
    Yp=(abs(Psi)**2).sum()
    ht=np.array([[h[colsym[d,s],d] for s in range(n)] for d in range(n)])
    Yq=0
    for b in range(n):
        Fb=np.array([[f[colsym[d,s],rowsym[b,s]] for s in range(n)] for d in range(n)])
        M=ht*Fb
        Yq+=np.einsum('ds,dS,Ds,DS->',M,np.conj(M),np.conj(M),M).real
    # also check X' identity
    Xp=0
    for b,d in itertools.product(range(n),repeat=2):
        t=0
        for a in range(n):
            c=rowsym[b,L[a,d]]; t+=f[a,c]*g[b,c]*h[a,d]
        Xp+=abs(t)**2
    gt=np.array([[g[b,rowsym[b,s]] for s in range(n)] for b in range(n)])
    Xq=sum(gt[b,s]*np.conj(gt[b,s2])*Psi[b,s,s2] for b,s,s2 in itertools.product(range(n),repeat=3))
    print("Y'",round(Yp,3),"sum_b box",round(Yq,3),"  X'",round(Xp,3),round(Xq.real,3))
