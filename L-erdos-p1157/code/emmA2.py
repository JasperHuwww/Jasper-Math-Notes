import numpy as np, sys
from scipy.sparse.linalg import LinearOperator, eigsh
exec(open('gnorm.py').read().split("for L in (Lf,Lt):")[0])
print("twisted constant c =",c, " (as power of generator:", log[c],")")
L=Lt; rs=np.argsort(L,axis=1); cs=np.argsort(L,axis=0).T
def mv(v):
    F=v.reshape(n,n); F=F-F.mean(); out=np.zeros((n,n))
    for z in range(n): out+=F[np.ix_(cs[:,z],rs[:,z])].T
    out/=n; return (out-out.mean()).ravel()
op=LinearOperator((n*n,n*n),matvec=mv,dtype=float)
vals,vecs=eigsh(op,k=8,which='LM',maxiter=2000,tol=1e-8)
o=np.argsort(-np.abs(vals)); vals=vals[o]; vecs=vecs[:,o]
print("signed top eigenvalues:",np.round(vals,4))
I=np.arange(n); X,Y=np.meshgrid(I,I,indexing='ij')
divs=[d for d in range(1,n+1) if n%d==0]
for t in range(int((np.abs(vals)>0.999).sum())):
    v=vecs[:,t].reshape(n,n)
    best=[]
    for d in divs:
        for (name,lab) in ((f"(logx,logy) mod {d}",(X%d)*d+(Y%d)),(f"(logx+logy) mod {d}",(X+Y)%d),(f"(logx-logy) mod {d}",(X-Y)%d),(f"sym logL mod {d}",L%d)):
            K=lab.max()+1; M=np.bincount(lab.ravel(),weights=v.ravel(),minlength=K); C=np.bincount(lab.ravel(),minlength=K)
            fr=np.linalg.norm((M/np.maximum(C,1))[lab])**2/np.linalg.norm(v)**2
            best.append((fr,name))
    best.sort(reverse=True); print(f"eigvec {t} (eig {vals[t]:+.4f}): best explanations", [(round(a,3),b) for a,b in best[:4]])
