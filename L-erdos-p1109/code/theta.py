import sys, time
import numpy as np, cvxpy as cp
def sqfree(n):
    p=2
    while p*p<=n:
        if n%(p*p)==0: return False
        p+=1
    return True
for N in [int(a) for a in sys.argv[1:]]:
    V=[a for a in range(1,N+1) if sqfree(2*a)]
    n=len(V); E=[(i,j) for i in range(n) for j in range(i+1,n) if not sqfree(V[i]+V[j])]
    t0=time.time()
    X=cp.Variable((n,n),symmetric=True)
    cons=[X>>0, cp.trace(X)==1]+[X[i,j]==0 for i,j in E]
    th=cp.Problem(cp.Maximize(cp.sum(X)),cons).solve(solver=cp.SCS,eps=1e-5) if n>400 else cp.Problem(cp.Maximize(cp.sum(X)),cons).solve(solver=cp.CLARABEL)
    cons2=cons+[X>=0]
    th2=cp.Problem(cp.Maximize(cp.sum(X)),cons2).solve(solver=cp.SCS,eps=1e-5) if n>400 else cp.Problem(cp.Maximize(cp.sum(X)),cons2).solve(solver=cp.CLARABEL)
    print(f"N={N} |V|={n} edges={len(E)} theta={th:.3f} theta'={th2:.3f} time={time.time()-t0:.1f}s",flush=True)
