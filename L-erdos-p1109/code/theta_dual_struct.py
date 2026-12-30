import sys, numpy as np, cvxpy as cp, scipy.sparse as sp
from collections import defaultdict
def sqfree(n):
    p=2
    while p*p<=n:
        if n%(p*p)==0: return False
        p+=1
    return True
N=int(sys.argv[1])
V=[a for a in range(1,N+1) if sqfree(2*a)]
n=len(V); E=[(i,j) for i in range(n) for j in range(i+1,n) if not sqfree(V[i]+V[j])]
m=len(E); rows=[i for i,j in E]+[j for i,j in E]; cols=[j for i,j in E]+[i for i,j in E]
B=sp.csr_matrix((np.ones(2*m),([r*n+c for r,c in zip(rows,cols)],list(range(m))+list(range(m)))),shape=(n*n,m))
y=cp.Variable(m); t=cp.Variable()
Z=cp.reshape(B@y,(n,n),order='C')
cp.Problem(cp.Minimize(t),[t*np.eye(n)-np.ones((n,n))-Z>>0]).solve(solver=cp.CLARABEL)
yv=y.value; print("theta",t.value)
# how much of y is explained by a function of the sum s=i+j?
bys=defaultdict(list)
for k,(i,j) in enumerate(E): bys[V[i]+V[j]].append(yv[k])
tot=sum(v*v for v in yv); within=sum(sum((v-np.mean(L))**2 for v in L) for L in bys.values())
print("fraction of ||y||^2 explained by a Hankel (sum-only) fit:",1-within/tot)
# mod-4 split
c1=sum(1 for a in V if a%4==1); print("|V|",n,"#1mod4",c1)
cross=[yv[k] for k,(i,j) in enumerate(E) if (V[i]+V[j])%4==0]
same=[yv[k] for k,(i,j) in enumerate(E) if (V[i]+V[j])%4!=0]
print("cross(1+3) edges y mean %.3f sd %.3f; same-class edges y mean %.3f sd %.3f"%(np.mean(cross),np.std(cross),np.mean(same),np.std(same)))
