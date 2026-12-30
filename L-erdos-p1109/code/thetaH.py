import sys, time, numpy as np, cvxpy as cp, scipy.sparse as sp
def sqfree(n):
    p=2
    while p*p<=n:
        if n%(p*p)==0: return False
        p+=1
    return True
for N in [int(a) for a in sys.argv[1:]]:
  for cls in (1,3):
    V=[a for a in range(1,N+1) if sqfree(2*a) and a%4==cls]
    n=len(V)
    S=sorted(set(V[i]+V[j] for i in range(n) for j in range(i,n) if not sqfree(V[i]+V[j])))
    idx={s:k for k,s in enumerate(S)}
    r=[];c=[];col=[]
    for i in range(n):
        for j in range(n):
            s=V[i]+V[j]
            if s in idx: r.append(i*n+j); col.append(idx[s])
    B=sp.csr_matrix((np.ones(len(r)),(r,col)),shape=(n*n,len(S)))
    base=np.array([[1.0 if sqfree(V[i]+V[j]) else 0.0 for j in range(n)] for i in range(n)])
    k=cp.Variable(len(S)); t=cp.Variable()
    K=base+cp.reshape(B@k,(n,n),order='C')
    t0=time.time()
    cp.Problem(cp.Minimize(t),[t*np.eye(n)-K>>0]).solve(solver=cp.CLARABEL if n<200 else cp.SCS)
    print(f"N={N} class {cls} mod 4: |V|={n} #free sums={len(S)} thetaH={t.value:.4f} ({time.time()-t0:.1f}s)",flush=True)
