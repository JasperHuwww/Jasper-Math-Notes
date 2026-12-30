# Spectral gap of the Latin-move walk (12.71). A = n^-2 sum_{s,s'} P(alpha_{ss'} x beta_{ss'}).
import numpy as np, sys, time
from scipy.sparse.linalg import LinearOperator, eigsh
exec(open('gnorm.py').read().split("for L in (Lf,Lt):")[0])
exec(open('csch.py').read().split("n=7")[0].replace("rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)","rng=np.random.default_rng(3)"))
joint = (len(sys.argv)>5 and sys.argv[5]=='joint')
def moves(L):
    rowsym=np.argsort(L,axis=1); colsym=np.argsort(L,axis=0).T
    al=np.stack([colsym[rowsym[:,s],:] for s in range(n)])   # al[s][x,s'] = alpha_{s s'}(x)
    be=np.stack([rowsym[colsym[:,s],:] for s in range(n)])   # be[s][y,s'] = beta_{s s'}(y)
    A=al.transpose(0,2,1).reshape(n*n,n)   # rows: (s,s'), cols: x
    B=be.transpose(0,2,1).reshape(n*n,n)
    return A,B
def lam_row(L):
    A,_=moves(L); N=n*n
    I=np.arange(n); diag=(I[:,None]*n+I[None,:]).ravel()
    def proj(v):
        v=v-v.mean(); d=v.reshape(n,n).diagonal().copy(); v=v.copy(); w=v.reshape(n,n); 
        w[I,I]-=d.mean(); return w.ravel()
    def mv(v):
        v=proj(v.ravel()); V=v.reshape(n,n)
        out=np.zeros(N)
        for m in A: out+=V[np.ix_(m,m)].ravel()
        return proj(out/len(A))
    op=LinearOperator((N,N),matvec=mv,dtype=float)
    ev=eigsh(op,k=4,which='LM',return_eigenvectors=False,maxiter=300,tol=1e-6)
    return sorted(np.abs(ev))[::-1]
def lam_joint(L):
    A,B=moves(L); N=n**4
    def proj(v):
        T=v.reshape(n,n,n,n).copy(); T-=T.mean()
        I=np.arange(n)
        # remove components on 1[x=x'], 1[y=y'], 1[x=x']1[y=y'] (Gram-Schmidt w.r.t. these invariant indicators)
        dx=np.zeros((n,n,n,n)); dx[I,I,:,:]=1; dy=np.zeros((n,n,n,n)); dy[:,:,I,I]=1; dxy=dx*dy
        basis=[]
        for b in (dx,dy,dxy):
            b=b-b.mean()
            for c in basis: b=b-(b*c).sum()*c
            b/=np.sqrt((b*b).sum()); basis.append(b)
        for c in basis: T-=(T*c).sum()*c
        return T.ravel()
    def mv(v):
        v=proj(v.ravel()); T=v.reshape(n,n,n,n); out=np.zeros((n,n,n,n))
        for a,b in zip(A,B): out+=T[np.ix_(a,a,b,b)]
        return proj(out.ravel()/len(A))
    op=LinearOperator((N,N),matvec=mv,dtype=float)
    ev=eigsh(op,k=3,which='LM',return_eigenvectors=False,maxiter=200,tol=1e-5)
    return sorted(np.abs(ev))[::-1]
Lr=jm(n,steps=max(20000,n**2*20))
for name,L in (("field",Lf),("twisted",Lt),("JM-random",Lr)):
    t=time.time()
    r=lam_row(L)
    s=f"{name:10s} n={n} row-pair top |eig| (deflated): {np.round(r,4)}"
    if joint: s+=f"  joint: {np.round(lam_joint(L),4)}"
    print(s, f"{time.time()-t:.0f}s",flush=True)
