# theta lower bounds from explicit off-diagonal patterns F (zero on NSF-sum pairs): X = F_off + mu*I, mu = -lambda_min(F_off)
import sys, numpy as np, scipy.sparse.linalg as sla, time
N=int(sys.argv[1]); pats=sys.argv[2].split(',')
M=2*N+2
sf=np.ones(M+1,bool); tsq=np.ones(M+1); oddsf=np.ones(M+1,bool)
for p in range(2,int(M**.5)+1):
    sf[p*p::p*p]=False
    if p%2:
        oddsf[p*p::p*p]=False
# tau_sq(m) = #{odd squarefree d : d^2 | m}
tsq=np.zeros(M+1)
mu=np.ones(int(M**.5)+2,int)
for p in range(2,len(mu)):
    if all(p%q for q in range(2,int(p**.5)+1)):
        mu[p::p]*=-1; mu[p*p::p*p]=0
for d in range(1,int(M**.5)+1,2):
    if mu[d]!=0: tsq[0::d*d]+=1
V=np.array([a for a in range(1,N+1) if a%4==1 and sf[a]]); n=len(V)
S=V[:,None]+V[None,:]; D=np.abs(V[:,None]-V[None,:])
H=sf[S].astype(float)
alt=np.where(((V-1)//4)%2==0,1.0,-1.0)
for pat in pats:
    if pat=='theta': T=tsq[D]
    elif pat=='musq': T=oddsf[D].astype(float)
    elif pat=='one': T=np.ones_like(H)
    elif pat.startswith('trunc'):   # tau_sq truncated at d<=N^a
        a=float(pat[5:]); E=N**a; T=np.zeros_like(H)
        for d in range(1,int(E)+1,2):
            if mu[d]!=0: T+= (D%(d*d)==0)
    F=H*T; np.fill_diagonal(F,0)
    lam=sla.eigsh(F,k=1,which='SA',return_eigenvectors=False)[0]
    m=-lam; ratio=(F.sum()+m*n)/(m*n)
    ray=alt@F@alt/(alt@alt)
    print(f"N={N} n={n} {pat}: mu={m:.2f} ratio={ratio:.2f} altRayleigh={ray:.2f}",flush=True)
