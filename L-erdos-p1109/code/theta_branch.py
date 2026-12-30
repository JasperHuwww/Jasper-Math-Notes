import sys, random, numpy as np, cvxpy as cp, scipy.sparse as sp
sys.setrecursionlimit(10000)
def sqfree(n):
    p=2
    while p*p<=n:
        if n%(p*p)==0: return False
        p+=1
    return True
def theta(n,E):
    if not E: return float(n)
    m=len(E); rows=[i for i,j in E]+[j for i,j in E]; cols=[j for i,j in E]+[i for i,j in E]
    B=sp.csr_matrix((np.ones(2*m),([r*n+c for r,c in zip(rows,cols)],list(range(m))+list(range(m)))),shape=(n*n,m))
    y=cp.Variable(m); t=cp.Variable()
    Z=cp.reshape(B@y,(n,n),order='C')
    cp.Problem(cp.Minimize(t),[t*np.eye(n)-np.ones((n,n))-Z>>0]).solve(solver=cp.SCS,eps=1e-6,max_iters=100000)
    return t.value
def alpha(V,adjsf):
    best=0
    def bk(R,P,X):
        nonlocal best
        if not P and not X:
            best=max(best,R); return
        if R+len(P)<=best: return
        u=max(P|X,key=lambda v:len(adjsf[v]&P))
        for v in list(P-adjsf[u]):
            bk(R+1,P&adjsf[v],X&adjsf[v]); P=P-{v}; X=X|{v}
    bk(0,set(V),set()); return best
N=int(sys.argv[1]); primes=[int(a) for a in sys.argv[2].split(',')]; trials=int(sys.argv[3])
random.seed(7)
V0=[a for a in range(1,N+1) if sqfree(2*a) and a%4==1]
for tr in range(trials):
    H={}
    for p in primes:
        q=p*p; h=set()
        for r in range(1,q):
            if r in h or (q-r) in h: continue
            h.add(r if random.random()<0.5 else q-r)
        H[p]=h
    V=[a for a in V0 if all(a%(p*p) in H[p] for p in primes)]
    n=len(V); E=[(i,j) for i in range(n) for j in range(i+1,n) if not sqfree(V[i]+V[j])]
    adjsf={a:set(b for b in V if b!=a and sqfree(a+b)) for a in V}
    print(f"N={N} halves at {primes} trial {tr}: |S_H|={n} edges={len(E)} theta={theta(n,E):.3f} alpha={alpha(V,adjsf)}",flush=True)
