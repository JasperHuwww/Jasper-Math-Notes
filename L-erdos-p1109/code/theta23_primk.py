import sys, numpy as np, math, scipy.sparse.linalg as sla
N=int(sys.argv[1]); c=float(sys.argv[2]); kk=float(sys.argv[3]) if len(sys.argv)>3 else 1.0
K=kk*N**(1/3)
sieve=np.ones(2*N+2,bool); sieve[:2]=False
for p in range(2,int((2*N+1)**.5)+1):
    if sieve[p]: sieve[p*p::p]=False
primes=np.nonzero(sieve)[0]; Y=int(math.isqrt(2*N))
V=primes[(primes<=N)&(primes>Y)&(primes%4==1)].astype(np.int64); n=len(V)
Qs=[int(q) for q in primes if 2<q<=Y]
es=[e for e in range(1,int(K)+1,2) if all(e%(q*q) for q in Qs if q*q<=e)]
fac=lambda e:[q for q in Qs if e%q==0]
S=V[:,None]+V[None,:]
blog=np.zeros(S.shape); zc=np.zeros(S.shape,np.int16)
small=sorted({p for e in es for p in fac(e)})
lv={}; zz={}
for q in Qs:
    m1=(S%q==0)
    if not m1.any(): continue
    m2=m1&(S%(q*q)==0)
    l=np.where(m1&~m2, math.log(q/(q-1)), 0.0)
    blog+=l; zc+=m2
    if q in small: lv[q]=l; zz[q]=m2
del S
D=V[:,None]-V[None,:]
F=np.zeros((n,n))
for e in es:
    f=fac(e); w=c**len(f)
    L=blog.copy(); Z=zc.copy()
    I=np.ones((n,n))
    for p in f:
        if p in lv: L-=lv[p]; Z-=zz[p]
        I*=((D%(p*p)==0) - (D%p==0)/p)
    F+=w*I*np.exp(L)*(Z==0)
del D
np.fill_diagonal(F,0.0)
lmin=sla.eigsh(F,k=1,which='SA',tol=1e-6,return_eigenvectors=False)[0]
mu=-lmin; ratio=(F.sum()+mu*n)/(mu*n)
print(f"N={N} n={n} K={K:.1f} c={c} #e={len(es)} mu={mu:.2f} ratio={ratio:.2f} mu/N^(1/3)={mu/N**(1/3):.3f} meanF={F.sum()/n/n:.3f}",flush=True)
DD=V[:,None]-V[None,:]; SS=V[:,None]+V[None,:]
ds=[d for d in range(1,int(K)+1,2) if all(d%(q*q) for q in Qs if q*q<=d)]
Lp={}
for p in sorted({p for d in ds for p in fac(d)}):
    io=lambda M:(M%(p*p)==0)-(M%p==0)/p
    Lp[p]=c*io(DD)-(p/(p-1))*io(SS)
del DD,SS
Slow=np.zeros((n,n)); WK=0.0
for d in ds:
    T=np.ones((n,n)); wd=1.0
    for p in fac(d): T=T*Lp[p]; wd*=c*(1-1/p)
    Slow+=T; WK+=wd
H=F-Slow+WK*np.eye(n)
hl=sla.eigsh(H,k=1,which="SA",tol=1e-5,return_eigenvectors=False)[0]; hh=sla.eigsh(H,k=1,which="LA",tol=1e-5,return_eigenvectors=False)[0]
sl_=sla.eigsh(Slow,k=1,which="SA",tol=1e-5,return_eigenvectors=False)[0]
print(f"   W*_K={WK:.2f} lam_min(S_low)={sl_:.2e} H in [{hl:.2f},{hh:.2f}]  max|H|/N^(1/3)={max(-hl,hh)/N**(1/3):.3f}",flush=True)
