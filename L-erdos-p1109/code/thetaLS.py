import sys, time, numpy as np, cvxpy as cp
def sqfree(n):
    p=2
    while p*p<=n:
        if n%(p*p)==0: return False
        p+=1
    return True
cls=int(sys.argv[1])
for N in [int(a) for a in sys.argv[2:]]:
    V=[a for a in range(1,N+1) if sqfree(2*a) and a%4==cls]; n=len(V)
    E=np.array([(i+1,j+1) for i in range(n) for j in range(i+1,n) if not sqfree(V[i]+V[j])])
    Y=cp.Variable((n+1,n+1),symmetric=True)
    d=cp.diag(Y)[1:]
    base=[Y>>0, Y[0,0]==1, Y[0,1:]==d, Y[E[:,0],E[:,1]]==0]
    t0=time.time()
    v1=cp.Problem(cp.Maximize(cp.sum(d)),base).solve(solver=cp.SCS,eps=1e-6,max_iters=100000)
    Yi=Y[1:,1:]
    D=cp.reshape(d,(n,1),order='C')@np.ones((1,n))
    extra=[Yi>=0, Yi<=D, D+D.T-Yi<=1]
    v2=cp.Problem(cp.Maximize(cp.sum(d)),base+extra).solve(solver=cp.SCS,eps=1e-6,max_iters=100000)
    print(f"N={N} class {cls}: |V|={n} TH(=theta)={v1:.3f}  LS+/SA-1 strengthened={v2:.3f} ({time.time()-t0:.0f}s)",flush=True)
