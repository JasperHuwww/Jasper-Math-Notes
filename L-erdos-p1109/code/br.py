# BR(T) = max P(0)/||P||_1 over P supported on T = {t<=N odd squarefree} (class-1 sums), L1 on a fine grid
import sys, numpy as np, cvxpy as cp, time
def sqf(n):
    d=2
    while d*d<=n:
        if n%(d*d)==0: return False
        d+=1
    return True
for N in [int(a) for a in sys.argv[1:]]:
    T=np.array([t for t in range(1,N+1,2) if sqf(t)])
    K=4*N; x=np.arange(K)/K
    C=np.cos(2*np.pi*np.outer(x,T)); S=np.sin(2*np.pi*np.outer(x,T))
    c=cp.Variable(len(T)); t0=time.time()
    re=C@c; im=S@c
    prob=cp.Problem(cp.Maximize(cp.sum(c)),[cp.sum(cp.norm(cp.vstack([re,im]),2,axis=0))/K<=1])
    v=prob.solve(solver=cp.CLARABEL)
    print(f"N={N} |T|={len(T)} BR={v:.3f} BR/N^(2/3)={v/N**(2/3):.3f} BR/N^(11/15)={v/N**(11/15):.3f}  ({time.time()-t0:.0f}s)",flush=True)
