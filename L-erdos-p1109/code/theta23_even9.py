# Rayleigh quotient of F_E = mu^2(i+j) t_E(i-j) (off-diag) on the even-mod-9 test vector; prediction ~ -c n/E
import sys, numpy as np
N=int(sys.argv[1]); a=float(sys.argv[2])
M=2*N+2
sf=np.ones(M+1,bool)
for p in range(2,int(M**.5)+1): sf[p*p::p*p]=False
mu=np.ones(int(M**.5)+2,int)
for p in range(2,len(mu)):
    if all(p%q for q in range(2,int(p**.5)+1)): mu[p::p]*=-1; mu[p*p::p*p]=0
V=np.array([x for x in range(1,N+1) if x%4==1 and sf[x]]); n=len(V)
E=N**a
es=[d for d in range(1,int(E)+1,2) if mu[d]!=0]
r9=V%9
x=np.where((r9==1)|(r9==8),1.0,0.0); x-= x.mean()   # even (c,-c) mod 9 pair, centered
x/=np.linalg.norm(x)
# quadratic form computed in blocks to save memory
q=0.0; B=2000
for s in range(0,n,B):
    Vi=V[s:s+B,None]; S=Vi+V[None,:]; D=np.abs(Vi-V[None,:])
    T=np.zeros(S.shape,np.float32)
    for d in es: T+=(D%(d*d)==0)
    F=sf[S]*T
    F[np.arange(len(Vi[:,0])),np.arange(s,s+len(Vi[:,0]))]=0
    q+=x[s:s+B]@F@x
print(f"N={N} n={n} E={E:.1f} tauE={len(es)} even9 Rayleigh={q:.2f}  n/E={n/E:.1f}  ratio={q/(n/E):.4f}",flush=True)
