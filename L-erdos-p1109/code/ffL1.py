# F_q[t], q prime: S(x)=sum_{nu sf, deg<n} psi(<nu,x>) is the DFT over F_q^n of 1_sf(coeff vector). ||S||_1 = mean |S|.
import sys, itertools, numpy as np
q=int(sys.argv[1])
def sf_indicator(n):
    # sieve: f sf iff no monic irreducible P with P^2 | f. Build via multiplicative sieve over all monic polys of deg <= n//2.
    # represent poly by coefficient tuple low->high, index = sum c_i q^i
    N=q**n
    ind=np.ones(N,dtype=bool)
    ind[0]=False   # zero poly: not squarefree
    # polynomial multiplication mod nothing (exact), degree < n
    def mul(a,b):
        r=[0]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            if x:
                for j,y in enumerate(b): r[i+j]=(r[i+j]+x*y)%q
        return r
    def idx(c):
        v=0
        for i in reversed(range(len(c))): v=v*q+c[i]
        return v
    # irreducible test by trial: P monic deg d irreducible if no monic factor of deg<=d/2 -> use list of irreducibles found so far
    irr=[]
    def polymod(a,b):
        a=a[:]; 
        while len(a)>=len(b) and any(a):
            if a[-1]==0: a.pop(); continue
            c=a[-1]*pow(b[-1],q-2,q)%q; s=len(a)-len(b)
            for i in range(len(b)): a[s+i]=(a[s+i]-c*b[i])%q
            a.pop()
        return a
    for d in range(1,n//2+1):
        for low in itertools.product(range(q),repeat=d):
            P=list(low)+[1]
            if all(any(polymod(P,Ir)) for Ir in irr if 2*(len(Ir)-1)<=d): irr.append(P)
    for P in irr:
        P2=mul(P,P); d2=len(P2)-1
        if d2>=n: continue
        # all multiples m*P2 with deg m < n-d2 (m any poly incl. non-monic, nonzero)
        for m in itertools.product(range(q),repeat=n-d2):
            if any(m): ind[idx(mul(list(m),P2))]=False
    return ind
for n in [int(a) for a in sys.argv[2:]]:
    ind=sf_indicator(n)
    arr=ind.reshape((q,)*n,order='F').astype(float)
    S=np.fft.fftn(arr)
    L1=np.abs(S).mean(); S0=ind.sum(); N=q**n
    print(f"q={q} n={n}: #sf={S0} ({S0/N:.3f}N)  ||S||_1={L1:.3f}  ||S||_1/N^(1/3)={L1/N**(1/3):.3f}  BR>= {S0/L1:.1f} = {S0/L1/N**(2/3):.3f} N^(2/3)",flush=True)
