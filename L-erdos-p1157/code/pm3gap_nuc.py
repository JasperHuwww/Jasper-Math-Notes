# 2-point walk of mu = law of S_{xx'} = R_{x'} R_x^{-1} on F_p-independent pairs (u,v) of V^*. Gap <=> PM3 (12.73).
import numpy as np, sys
from scipy.sparse.linalg import LinearOperator, eigsh
exec(open('gnorm.py').read().split("for L in (Lf,Lt):")[0])
nuc=int(sys.argv[5]) if len(sys.argv)>5 else p; d=n//(nuc-1); I=np.arange(n)
dep=np.zeros((n,n),bool)
for j in range(nuc-1): dep[I,(I+j*d)%n]=True
ind=~dep
for name,L in (("twisted",Lt),):
    rs=np.argsort(L,axis=1)                       # rs[x,z] = R_x^{-1} z
    S=np.stack([L[xp][rs[x]] for x in range(n) for xp in range(n)])   # S[(x,x')][z]
    def proj(V):
        V=V*ind; V=V-ind*(V.sum()/ind.sum()); return V
    def mv(v):
        V=proj(v.reshape(n,n)); out=np.zeros((n,n))
        for s in S: out+=V[np.ix_(s,s)]
        return proj(out/len(S)).ravel()
    op=LinearOperator((n*n,n*n),matvec=mv,dtype=float)
    ev=eigsh(op,k=4,which='LM',return_eigenvectors=False,maxiter=500,tol=1e-6)
    print(f"{name:8s} q={q}: PM3 2-point walk |eig| on independent pairs: {np.round(sorted(np.abs(ev))[::-1],4)}",flush=True)
