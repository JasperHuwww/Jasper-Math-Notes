# Random-hash model: h_q(x) uniform mod q^2 for odd primes q<=sqrt(2N); vertices x with h_q(x)!=0 for all q.
# F(x,y) = [h_q(x)+h_q(y) != 0 mod q^2 for all q] * sum_{e<=K odd sf} c^omega(e) [h_p(x)=h_p(y) for all p|e], x!=y.
import sys, numpy as np, scipy.sparse.linalg as sla
N=int(sys.argv[1]); c=float(sys.argv[2]); seed=int(sys.argv[3]) if len(sys.argv)>3 else 0
rng=np.random.default_rng(seed)
Q=[q for q in range(3,int((2*N)**.5)+1) if all(q%r for r in range(2,int(q**.5)+1))]
H={q:rng.integers(0,q*q,N) for q in Q}
alive=np.ones(N,bool)
for q in Q: alive&=(H[q]!=0)
idx=np.nonzero(alive)[0]; n=len(idx)
# integer analog has n ~ 0.2N for N; here compare at equal n: report n
S=np.ones((n,n),bool)
for q in Q:
    h=H[q][idx]; S&=((h[:,None]+h[None,:])%(q*q)!=0)
K=N**(1/3)
def fac(e):
    f=[];x=e
    for p in Q:
        if x%p==0:
            x//=p
            if x%p==0: return None
            f.append(p)
    return f if x==1 else None
T=np.zeros((n,n),np.float32)
for e in range(1,int(K)+1,2):
    f=fac(e)
    if f is None: continue
    M=np.ones((n,n),bool)
    for p in f: h=H[p][idx]; M&=(h[:,None]==h[None,:])
    T+=np.float32(c**len(f))*M
F=(S*T).astype(np.float64); np.fill_diagonal(F,0)
lam=sla.eigsh(F,k=1,which='SA',return_eigenvectors=False)[0]
m=-lam; print(f"MODEL N={N} n={n} K={K:.1f} c={c} seed={seed} mu={m:.2f} ratio={(F.sum()+m*n)/(m*n):.2f}",flush=True)
