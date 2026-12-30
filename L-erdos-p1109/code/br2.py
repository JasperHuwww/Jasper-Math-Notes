import sys, numpy as np, cvxpy as cp, time
def sqf(n):
    d=2
    while d*d<=n:
        if n%(d*d)==0: return False
        d+=1
    return True
N=int(sys.argv[1]); mult=int(sys.argv[2])
T=np.array([t for t in range(1,N+1,2) if sqf(t)])
K=mult*N; x=np.arange(K)/K
C=np.cos(2*np.pi*np.outer(x,T)); S=np.sin(2*np.pi*np.outer(x,T))
c=cp.Variable(len(T))
v=cp.Problem(cp.Maximize(cp.sum(c)),[cp.sum(cp.norm(cp.vstack([C@c,S@c]),2,axis=0))/K<=1]).solve(solver=cp.CLARABEL)
cv=c.value
xf=np.arange(32*N)/(32*N)
P=np.exp(2j*np.pi*np.outer(xf,T))@cv
l1=np.abs(P).mean()
print(f"N={N} grid={mult}N: BR_grid={v:.3f}; true ratio P(0)/||P||_1 (32N grid) = {cv.sum()/l1:.3f}; /N^(2/3)={cv.sum()/l1/N**(2/3):.3f}",flush=True)
np.save(f"brP_{N}.npy",np.vstack([T,cv]))
