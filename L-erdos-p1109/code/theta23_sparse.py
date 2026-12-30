# theta of G[V'] where V' = W ∩ (random antipode-free halves mod p^2, p<=P): only primes > P create edges
import sys, numpy as np, cvxpy as cp, scipy.sparse as sp, random, time
N=int(sys.argv[1]); P=int(sys.argv[2]); seed=int(sys.argv[3]) if len(sys.argv)>3 else 1
random.seed(seed)
M=2*N+2
sf=np.ones(M+1,bool)
for p in range(2,int(M**.5)+1):
    sf[p*p::p*p]=False
small=[p for p in range(3,P+1) if all(p%q for q in range(2,p))]
half={}
for p in small:
    Q=p*p; B=set()
    for c in range(1,Q):
        if c in B or (Q-c) in B: continue
        B.add(c if random.random()<.5 else Q-c)
    half[p]=B
V=[a for a in range(1,N+1) if a%4==1 and sf[a] and all((a%(p*p)) in half[p] for p in small)]
n=len(V); Va=np.array(V)
S=Va[:,None]+Va[None,:]
E=np.argwhere(np.triu(~sf[S],1))
m=len(E)
t0=time.time()
rows=np.concatenate([E[:,0],E[:,1]]); cols=np.concatenate([E[:,1],E[:,0]])
Bm=sp.csr_matrix((np.ones(2*m),(rows*n+cols,np.concatenate([np.arange(m),np.arange(m)]))),shape=(n*n,m))
y=cp.Variable(m); t=cp.Variable()
Z=cp.reshape(Bm@y,(n,n),order='C')
con=t*np.eye(n)-np.ones((n,n))-Z>>0
cp.Problem(cp.Minimize(t),[con]).solve(solver=cp.SCS,eps=1e-6,max_iters=100000)
print(f"N={N} P={P} n={n} edges={m} theta={t.value:.3f} n^0.5={n**.5:.2f} n^(2/3)={n**(2/3):.2f} time={time.time()-t0:.0f}s",flush=True)
