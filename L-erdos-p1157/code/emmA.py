# EMM 2209.02180 A-operator on cells: A f(x,y) = n^-1 sum_z f(x',y') with (x,y',z),(x',y,z) in L.
# Spectral radius rho on mean-zero functions; field (cyclic group) should give rho = 1.
import numpy as np, sys
from scipy.sparse.linalg import LinearOperator, eigsh
exec(open('gnorm.py').read().split("for L in (Lf,Lt):")[0])
for name,L in (("field",Lf),("twisted",Lt)):
    rs=np.argsort(L,axis=1); cs=np.argsort(L,axis=0).T   # rs[x,z]=col y' of z in row x ; cs[y,z]=row x' of z in col y
    def mv(v):
        F=v.reshape(n,n); F=F-F.mean(); out=np.zeros((n,n))
        for z in range(n):
            xp=cs[:,z]; yp=rs[:,z]            # out[x,y] += F[xp[y], yp[x]]
            out+=F[np.ix_(xp,yp)].T
        out/=n; return (out-out.mean()).ravel()
    op=LinearOperator((n*n,n*n),matvec=mv,dtype=float)
    ev=eigsh(op,k=6,which='LM',return_eigenvectors=False,maxiter=1000,tol=1e-7)
    print(f"{name:8s} q={q} n={n}: top |eig| of A on mean-zero: {np.round(sorted(ev,key=abs)[::-1],4)}  q^-1/2={q**-0.5:.4f}",flush=True)
