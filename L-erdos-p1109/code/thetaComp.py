import sys, time, numpy as np, cvxpy as cp, scipy.sparse as sp
def sqfree(n):
    p=2
    while p*p<=n:
        if n%(p*p)==0: return False
        p+=1
    return True
def theta(n,E):
    m=len(E); rows=[i for i,j in E]+[j for i,j in E]; cols=[j for i,j in E]+[i for i,j in E]
    B=sp.csr_matrix((np.ones(2*m),([r*n+c for r,c in zip(rows,cols)],list(range(m))+list(range(m)))),shape=(n*n,m))
    y=cp.Variable(m); t=cp.Variable()
    Z=cp.reshape(B@y,(n,n),order='C')
    cp.Problem(cp.Minimize(t),[t*np.eye(n)-np.ones((n,n))-Z>>0]).solve(solver=cp.SCS,eps=1e-6,max_iters=200000)
    return t.value
cls=int(sys.argv[1])
for N in [int(a) for a in sys.argv[2:]]:
    V=[a for a in range(1,N+1) if sqfree(2*a) and a%4==cls]; n=len(V)
    E=[(i,j) for i in range(n) for j in range(i+1,n) if not sqfree(V[i]+V[j])]
    Ec=[(i,j) for i in range(n) for j in range(i+1,n) if sqfree(V[i]+V[j])]
    t0=time.time(); a=theta(n,E); b=theta(n,Ec)
    print(f"N={N} class {cls}: |V|={n} theta(G)={a:.3f} theta(Gbar)={b:.3f} product={a*b:.1f} product/|V|={a*b/n:.3f} theta(Gbar)/N^(1/3)={b/N**(1/3):.3f} ({time.time()-t0:.0f}s)",flush=True)
