# Exact check of the Cauchy-Schwarz chain for the (7,4) form on a Latin square L (n x n).
# N(f,g,h,k)=sum_{a,b,c} f(a,c)g(b,c)h(a,d)k(b,d), d: L(a,d)=L(b,c).
import numpy as np, itertools, sys
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
def latin(n):
    # random Latin square by shuffling rows/cols/symbols of cyclic + a few random intercalate-free perturbations: use Jacobson-Matthews-lite via random isotopes of a non-group? keep it simple: random isotope of cyclic + optional
    L=(np.arange(n)[:,None]+np.arange(n)[None,:])%n
    return L[rng.permutation(n)][:,rng.permutation(n)]
def jm(n,steps=2000):
    # Jacobson-Matthews random walk
    import random; random.seed(int(rng.integers(1e9)))
    # incidence cube
    M=np.zeros((n,n,n),int)
    for i in range(n):
        for j in range(n): M[i,j,(i+j)%n]=1
    proper=True; imp=None
    for _ in range(steps):
        if proper:
            while True:
                x,y,z=random.randrange(n),random.randrange(n),random.randrange(n)
                if M[x,y,z]==0: break
            x1=[i for i in range(n) if M[i,y,z]==1][0]
            y1=[j for j in range(n) if M[x,j,z]==1][0]
            z1=[k for k in range(n) if M[x,y,k]==1][0]
        else:
            x,y,z=imp; 
            x1=random.choice([i for i in range(n) if M[i,y,z]==1])
            y1=random.choice([j for j in range(n) if M[x,j,z]==1])
            z1=random.choice([k for k in range(n) if M[x,y,k]==1])
        M[x,y,z]+=1;M[x,y1,z1]+=1;M[x1,y,z1]+=1;M[x1,y1,z]+=1
        M[x1,y,z]-=1;M[x,y1,z]-=1;M[x,y,z1]-=1;M[x1,y1,z1]-=1
        if M[x1,y1,z1]<0: proper=False; imp=(x1,y1,z1)
        else: proper=True
    while not proper:
        x,y,z=imp
        x1=random.choice([i for i in range(n) if M[i,y,z]==1]); y1=random.choice([j for j in range(n) if M[x,j,z]==1]); z1=random.choice([k for k in range(n) if M[x,y,k]==1])
        M[x,y,z]+=1;M[x,y1,z1]+=1;M[x1,y,z1]+=1;M[x1,y1,z]+=1
        M[x1,y,z]-=1;M[x,y1,z]-=1;M[x,y,z1]-=1;M[x1,y1,z1]-=1
        if M[x1,y1,z1]<0: imp=(x1,y1,z1)
        else: proper=True
    return M.argmax(2)
n=7
for L in [latin(n), jm(n)]:
    rowsym=np.zeros((n,n),int)  # rowsym[a,s]=col with L(a,col)=s
    colsym=np.zeros((n,n),int)  # colsym[c,s]=row with L(row,c)=s
    for a in range(n):
        for c in range(n): rowsym[a,L[a,c]]=c; colsym[c,L[a,c]]=a
    cz=lambda: rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    f,g,h,k=cz(),cz(),cz(),cz()
    N=sum(f[a,c]*g[b,c]*h[a,rowsym[a,L[b,c]]]*k[b,rowsym[a,L[b,c]]] for a in range(n) for b in range(n) for c in range(n))
    # Y directly
    Phi=np.zeros((n,n,n),complex)
    for c,b,b2,a in itertools.product(range(n),repeat=4):
        d=rowsym[a,L[b,c]]; d2=rowsym[a,L[b2,c]]
        Phi[c,b,b2]+=h[a,d]*np.conj(h[a,d2])*k[b,d]*np.conj(k[b2,d2])
    Y=(abs(Phi)**2).sum()
    # via box of htilde and W
    ht=np.array([[h[a,rowsym[a,s]] for s in range(n)] for a in range(n)])
    W=np.zeros((n,n,n,n),complex)  # W[a,a2,s,s2]=sum_c Kc(s)conj(Kc(s2)), Kc(a,a2;sig)=k(colsym[c,sig],rowsym[a,sig]) conj k(colsym[c,sig],rowsym[a2,sig])
    for a,a2,s,s2,c in itertools.product(range(n),repeat=5):
        K1=k[colsym[c,s],rowsym[a,s]]*np.conj(k[colsym[c,s],rowsym[a2,s]])
        K2=k[colsym[c,s2],rowsym[a,s2]]*np.conj(k[colsym[c,s2],rowsym[a2,s2]])
        W[a,a2,s,s2]+=K1*np.conj(K2)
    boxh=np.einsum('as,aS,bs,bS->abSs',ht,np.conj(ht),np.conj(ht),ht)  # placeholder ordering fixed below
    Y2=0
    for a,a2,s,s2 in itertools.product(range(n),repeat=4):
        Y2+=ht[a,s]*np.conj(ht[a,s2])*np.conj(ht[a2,s])*ht[a2,s2]*W[a,a2,s,s2]
    G8=(abs(W)**2).sum()
    # G8 via sigma-slices
    G8b=0
    for s,s2 in itertools.product(range(n),repeat=2):
        A=np.array([[k[colsym[c,s],rowsym[a,s]]*np.conj(k[colsym[c,s2],rowsym[a,s2]]) for a in range(n)] for c in range(n)])
        G8b+=np.einsum('ca,cA,Ca,CA->',A,np.conj(A),np.conj(A),A).real
    print("Y",np.round(Y,4),"Y2",np.round(Y2,4)," G8",np.round(G8,4),"G8b",np.round(G8b,4),
          )
