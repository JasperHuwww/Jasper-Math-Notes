import sys, numpy as np, cvxpy as cp, scipy.sparse as sp
def sqfree(n):
    p=2
    while p*p<=n:
        if n%(p*p)==0: return False
        p+=1
    return True
N=int(sys.argv[1]); cls=int(sys.argv[2])
V=[a for a in range(1,N+1) if sqfree(2*a) and a%4==cls]
n=len(V); E=[(i,j) for i in range(n) for j in range(i+1,n) if not sqfree(V[i]+V[j])]
m=len(E); rows=[i for i,j in E]+[j for i,j in E]; cols=[j for i,j in E]+[i for i,j in E]
B=sp.csr_matrix((np.ones(2*m),([r*n+c for r,c in zip(rows,cols)],list(range(m))+list(range(m)))),shape=(n*n,m))
y=cp.Variable(m); t=cp.Variable()
Z=cp.reshape(B@y,(n,n),order='C')
con=t*np.eye(n)-np.ones((n,n))-Z>>0
cp.Problem(cp.Minimize(t),[con]).solve(solver=cp.SCS,eps=1e-7,max_iters=300000)
X=con.dual_value; X=(X+X.T)/2
print("theta",t.value,"trX",np.trace(X),"sumX",X.sum())
w,U=np.linalg.eigh(X); idx=np.argsort(-w)
print("top eigenvalues of X:",np.round(w[idx[:12]],4))
print("effective rank (sum/max):",w.clip(0).sum()/w.max())
diag=np.diag(X); 
order=np.argsort(-diag)
print("largest diagonal entries (n, X_nn*|V|):",[(V[i],round(diag[i]*n,2)) for i in order[:15]])
print("smallest:",[(V[i],round(diag[i]*n,3)) for i in order[-8:]])
# correlation of diag with n
print("corr(diag, n) =",np.corrcoef(diag,np.array(V))[0,1])
np.save("X_%d_%d.npy"%(N,cls),X); np.save("V_%d_%d.npy"%(N,cls),np.array(V))
