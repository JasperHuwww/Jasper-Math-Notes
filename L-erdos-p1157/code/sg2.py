# Spectral gap with F_p^* "nucleus" invariants deflated (12.71).
import numpy as np, sys, time
from scipy.sparse.linalg import LinearOperator, eigsh
src=open('sg.py').read()
exec(src.split("def lam_row(L):")[0])
joint = (len(sys.argv)>5 and sys.argv[5]=='joint')
d=n//(p-1)   # F_p^* = {g^(j d)} ; lambda*x  <-> log shift by j*d
lam_shifts=[j*d for j in range(p-1)]
def row_basis():
    I=np.arange(n); B=[np.ones((n,n))]
    for sh in lam_shifts:
        M=np.zeros((n,n)); M[I,(I+sh)%n]=1; B.append(M)
    return B
def orth(B):
    out=[]
    for b in B:
        b=b.astype(float).copy()
        for c in out: b-= (b*c).sum()*c
        nb=np.sqrt((b*b).sum())
        if nb>1e-9: out.append(b/nb)
    return out
RB=orth(row_basis())
def lam_row(L):
    A,_=moves(L); N=n*n
    def proj(v):
        V=v.reshape(n,n).copy()
        for c in RB: V-=(V*c).sum()*c
        return V.ravel()
    def mv(v):
        V=proj(v.ravel()).reshape(n,n); out=np.zeros((n,n))
        for m in A: out+=V[np.ix_(m,m)]
        return proj(out.ravel()/len(A))
    op=LinearOperator((N,N),matvec=mv,dtype=float)
    return sorted(np.abs(eigsh(op,k=3,which='LM',return_eigenvectors=False,maxiter=400,tol=1e-6)))[::-1]
def lam_joint(L):
    A,B=moves(L); N=n**4
    JB=orth([np.einsum('ab,cd->abcd',r1,r2) for r1 in row_basis() for r2 in row_basis()])
    def proj(v):
        T=v.reshape(n,n,n,n).copy()
        for c in JB: T-=(T*c).sum()*c
        return T.ravel()
    def mv(v):
        T=proj(v.ravel()).reshape(n,n,n,n); out=np.zeros((n,n,n,n))
        for a,b in zip(A,B): out+=T[np.ix_(a,a,b,b)]
        return proj(out.ravel()/len(A))
    op=LinearOperator((N,N),matvec=mv,dtype=float)
    return sorted(np.abs(eigsh(op,k=3,which='LM',return_eigenvectors=False,maxiter=200,tol=1e-5)))[::-1]
for name,L in (("twisted",Lt),):
    t=time.time(); r=lam_row(L); s=f"{name} q={q} n={n} row-pair |eig| (nucleus-deflated): {np.round(r,4)}"
    if joint: s+=f"  joint: {np.round(lam_joint(L),4)}"
    print(s,f"{time.time()-t:.0f}s",flush=True)
