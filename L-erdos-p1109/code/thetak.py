import sys, time
import numpy as np, cvxpy as cp, scipy.sparse as sp
def sqfree(n, k=int(__import__("os").environ.get("KF","2"))):
    p=2
    while p**k<=n:
        if n%(p**k)==0: return False
        p+=1
    return True
for N in [int(a) for a in sys.argv[1:]]:
    V=[a for a in range(1,N+1) if sqfree(2*a)]
    n=len(V); E=[(i,j) for i in range(n) for j in range(i+1,n) if not sqfree(V[i]+V[j])]
    t0=time.time()
    rows=[i for i,j in E]+[j for i,j in E]; cols=[j for i,j in E]+[i for i,j in E]
    m=len(E)
    # Z = sum_e y_e (E_ij+E_ji): build linear map via sparse basis
    y=cp.Variable(m); t=cp.Variable()
    B=sp.csr_matrix((np.ones(2*m),( [r*n+c for r,c in zip(rows,cols)], list(range(m))+list(range(m)))),shape=(n*n,m))
    Z=cp.reshape(B@y,(n,n),order='C')
    J=np.ones((n,n))
    prob=cp.Problem(cp.Minimize(t),[t*np.eye(n)-J-Z>>0])
    val=prob.solve(solver=cp.SCS,eps=1e-6,max_iters=200000)
    print(f"N={N} |V|={n} edges={m} theta(dual)={val:.4f} time={time.time()-t0:.1f}s",flush=True)
