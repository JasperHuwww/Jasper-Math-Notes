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

A=[57, 201, 217, 253, 257, 345, 401, 417, 541, 601, 653, 685, 853, 937, 941, 973, 1045, 1173, 1285, 1537, 1585, 1621, 1769, 1785, 1873, 1945, 1969, 1985, 2017, 2217, 2221, 2253, 2273, 2417, 2469, 2557, 2561, 2617, 2701, 2721, 2737, 2741, 2869, 2901, 2937, 2953]
N=3000
V0=[a for a in range(1,N+1) if sqfree(2*a) and a%4==1]
for primes in ([3,5],[3,5,7],[3,5,7,11]):
    random.seed(0)
    H={}
    for p in primes:
        q=p*p; h=set(a%q for a in A)
        for r in range(1,q):
            if r in h or (q-r) in h: continue
            h.add(r if random.random()<0.5 else q-r)
        H[p]=h
    V=[a for a in V0 if all(a%(p*p) in H[p] for p in primes)]
    n=len(V); E=[(i,j) for i in range(n) for j in range(i+1,n) if not sqfree(V[i]+V[j])]
    print(f"N=3000 halves from 46-set at {primes}: |S_H|={n} theta={theta(n,E):.3f}",flush=True)
