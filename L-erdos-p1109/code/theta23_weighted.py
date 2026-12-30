# F = mu^2(i+j) * t(i-j), t(m) = sum_{e<=K, e^2|m} c^{omega(e)}; K = kk*N^(1/3). Report mu=-lambda_min(F_off), ratio, test vectors.
import sys, numpy as np, scipy.sparse.linalg as sla
N=int(sys.argv[1]); kk=float(sys.argv[2]); c=float(sys.argv[3])
M=2*N+2
sf=np.ones(M+1,bool)
for p in range(2,int(M**.5)+1): sf[p*p::p*p]=False
L=int(M**.5)+2
mu=np.ones(L,int); om=np.zeros(L,int)
for p in range(2,L):
    if all(p%q for q in range(2,int(p**.5)+1)): mu[p::p]*=-1; mu[p*p::p*p]=0; om[p::p]+=1
V=np.array([x for x in range(1,N+1) if x%4==1 and sf[x]]); n=len(V)
K=kk*N**(1/3)
es=[e for e in range(1,int(K)+1,2) if mu[e]!=0]
S=V[:,None]+V[None,:]; D=np.abs(V[:,None]-V[None,:]); del S
T=np.zeros((n,n),np.float32)
for e in es: T+=np.float32(c**om[e])*(D%(e*e)==0)
del D
F=(sf[V[:,None]+V[None,:]]*T).astype(np.float64); del T
diag=F[0,0]; np.fill_diagonal(F,0)
lam=sla.eigsh(F,k=1,which='SA',return_eigenvectors=False)[0]
m=-lam; ratio=(F.sum()+m*n)/(m*n)
alt=np.where(((V-1)//4)%2==0,1.0,-1.0); alt/=np.linalg.norm(alt)
r9=V%9; x=np.where((r9==1)|(r9==8),1.0,0.0); x-=x.mean(); x/=np.linalg.norm(x)
print(f"N={N} n={n} K={K:.1f} c={c} diag(t(0))={diag:.0f} mu={m:.2f} ratio={ratio:.2f} alt={alt@F@alt:.2f} even9={x@F@x:.2f}",flush=True)
