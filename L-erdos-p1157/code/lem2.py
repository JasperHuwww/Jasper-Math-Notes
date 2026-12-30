# Check Lemma 2: |N(f,g,h,k)| <= B^3 n^{9/4} ||k||_G  on random Latin squares (Jacobson-Matthews-free: use random isotope of Z_n
# perturbed? -> use cyclic + random row/col/sym perms is still Z_n; instead build Latin square by random greedy backtracking for small n)
import numpy as np, sys
rng=np.random.default_rng(int(sys.argv[2]) if len(sys.argv)>2 else 0)
n=int(sys.argv[1])
def random_latin(n):
    # Jacobson-Matthews would be ideal; small n: start from Z_n and apply many random intercalate-free JM moves (simple version)
    L=(np.add.outer(np.arange(n),np.arange(n)))%n
    # proper JM chain
    T=np.zeros((n,n,n),int)
    for i in range(n):
        for j in range(n): T[i,j,L[i,j]]=1
    proper=True; imp=None
    for step in range(20*n**3):
        if proper:
            while True:
                i,j,k=rng.integers(0,n,3)
                if T[i,j,k]==0: break
        else:
            i,j,k=imp
        # find i1,j1,k1 with T[i1,j,k]=T[i,j1,k]=T[i,j,k1]=1 (choose randomly among the (up to 2) options if improper)
        i1s=[a for a in range(n) if T[a,j,k]==1]; j1s=[b for b in range(n) if T[i,b,k]==1]; k1s=[c for c in range(n) if T[i,j,c]==1]
        i1=rng.choice(i1s); j1=rng.choice(j1s); k1=rng.choice(k1s)
        T[i,j,k]+=1; T[i,j1,k1]+=1; T[i1,j,k1]+=1; T[i1,j1,k]+=1
        T[i1,j,k]-=1; T[i,j1,k]-=1; T[i,j,k1]-=1; T[i1,j1,k1]-=1
        if T[i1,j1,k1]<0: proper=False; imp=(i1,j1,k1)
        else: proper=True
    while not proper:
        i,j,k=imp
        i1s=[a for a in range(n) if T[a,j,k]==1]; j1s=[b for b in range(n) if T[i,b,k]==1]; k1s=[c for c in range(n) if T[i,j,c]==1]
        i1=rng.choice(i1s); j1=rng.choice(j1s); k1=rng.choice(k1s)
        T[i,j,k]+=1; T[i,j1,k1]+=1; T[i1,j,k1]+=1; T[i1,j1,k]+=1
        T[i1,j,k]-=1; T[i,j1,k]-=1; T[i,j,k1]-=1; T[i1,j1,k1]-=1
        if T[i1,j1,k1]<0: imp=(i1,j1,k1)
        else: proper=True
    return np.argmax(T,axis=2)
L=random_latin(n)
assert all(len(set(L[i]))==n for i in range(n)) and all(len(set(L[:,j]))==n for j in range(n))
r=np.zeros((n,n),int); e=np.zeros((n,n),int)
for a in range(n):
    for c in range(n): r[c,L[a,c]]=a; e[a,L[a,c]]=c
def box4(M): G=M@M.conj().T; return float(np.sum(np.abs(G)**2))
def Gnorm8(k):
    K=[k[r[np.arange(n)[None,:],s].repeat(n,0), e[np.arange(n)[:,None],s].repeat(n,1)] for s in range(n)]
    return sum(box4(K[s]*K[t].conj()) for s in range(n) for t in range(n))
def N(f,g,h,k):
    tot=0.0
    for a in range(n):
        for c in range(n):
            for s in range(n):
                b=r[c,s]; d=e[a,s]; tot+=f[a,c]*g[b,c]*h[a,d]*k[b,d]
    return tot
worst=0
for trial in range(6):
    f,g,h=[rng.uniform(-1,1,(n,n)) for _ in range(3)]
    k=rng.uniform(-1,1,(n,n)) if trial%2 else np.sign(rng.standard_normal(n))[L]   # symbol function as k
    lhs=abs(N(f,g,h,k)); rhs=n**2.25*Gnorm8(k)**0.125
    worst=max(worst,lhs/rhs); print(f"trial {trial}: |N|={lhs:.1f}  bound={rhs:.1f}  ratio={lhs/rhs:.3f}")
print("max ratio",worst,"(must be <= 1)")
