import sys, time, numpy as np, cvxpy as cp, scipy.sparse as sp
def sqfree(n):
    p=2
    while p*p<=n:
        if n%(p*p)==0: return False
        p+=1
    return True
cls=int(sys.argv[1])
for N in [int(a) for a in sys.argv[2:]]:
    V=[a for a in range(1,N+1) if sqfree(2*a) and a%4==cls]
    n=len(V)
    E=set((i,j) for i in range(n) for j in range(i+1,n) if not sqfree(V[i]+V[j]))
    NE=[(i,j) for i in range(n) for j in range(i,n) if (i,j) not in E]   # non-edges incl. diagonal
    t0=time.time()
    X=cp.Variable((n,n),symmetric=True)
    Eidx=np.array(list(E)); 
    cons=[X>>0, cp.trace(X)==1, X[Eidx[:,0],Eidx[:,1]]==0, X>=0]
    val=cp.Problem(cp.Maximize(cp.sum(X)),cons).solve(solver=cp.SCS,eps=1e-6,max_iters=200000)
    print(f"N={N} class {cls}: |V|={n} theta'={val:.3f} ({time.time()-t0:.0f}s)",flush=True)
