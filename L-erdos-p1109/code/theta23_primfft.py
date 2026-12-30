import sys, numpy as np, math, scipy.sparse.linalg as sla, time
N=int(sys.argv[1]); c=float(sys.argv[2]); kk=float(sys.argv[3]) if len(sys.argv)>3 else 1.0
K=kk*N**(1/3)
M2=2*N+2
sieve=np.ones(M2+1,bool); sieve[:2]=False
for p in range(2,int(M2**.5)+1):
    if sieve[p]: sieve[p*p::p]=False
primes=np.nonzero(sieve)[0]; Y=int(math.isqrt(2*N))
V=primes[(primes<=N)&(primes>Y)&(primes%4==1)]; n=len(V)
Qs=[int(q) for q in primes if 2<q<=Y]
es=[e for e in range(1,int(K)+1,2) if all(e%(q*q) for q in Qs if q*q<=e)]
fac=lambda e:[q for q in Qs if e%q==0]
s=np.arange(M2+1)
blog=np.zeros(M2+1); zc=np.zeros(M2+1,np.int32)
lv={}; zz={}; small={p for e in es for p in fac(e)}
for q in Qs:
    m1=np.zeros(M2+1,bool); m1[::q]=True
    m2=np.zeros(M2+1,bool); m2[::q*q]=True
    l=np.where(m1&~m2, math.log(q/(q-1)),0.0); blog+=l; zc+=m2
    if q in small: lv[q]=l; zz[q]=m2
combos=[]  # (weight, modulus r, G array)
for e in es:
    f=fac(e); w=c**len(f)
    L=blog.copy(); Z=zc.copy()
    for p in f: L-=lv[p]; Z-=zz[p]
    G=np.exp(L)*(Z==0)
    # iota_e(m)=sum_{e1 e2=e} mu(e2)/e2 [e1^2 e2 | m]
    for mask in range(1<<len(f)):
        e1=1;e2=1
        for b,p in enumerate(f):
            if mask>>b&1: e2*=p
            else: e1*=p
        sign=(-1)**bin(mask).count('1')
        combos.append((w*sign/e2, e1*e1*e2, G))
pos=np.zeros(N+1,bool); pos[V]=True
prep=[]
for wt,r,G in combos:
    Lr=-(-(N+1)//r)  # length per class
    a=np.arange(r)
    idx=a[:,None]+r*np.arange(Lr)[None,:]   # positions
    valid=idx<=N
    # Hankel symbol per class: h[a, u] = G[2a + r*u], u=0..2Lr-2
    u=np.arange(2*Lr-1)
    hs=2*a[:,None]+r*u[None,:]
    h=np.where(hs<=M2, G[np.minimum(hs,M2)],0.0)
    nf=1<<int(math.ceil(math.log2(3*Lr)))
    prep.append((wt,r,Lr,G,nf))
    del h,hs,idx,valid
Wpos=V
def mv(xv):
    xv=np.asarray(xv).ravel()
    X=np.zeros(N+1); X[Wpos]=xv
    out=np.zeros(N+1)
    for wt,r,Lr,G,nf in prep:
        a=np.arange(r); idx=a[:,None]+r*np.arange(Lr)[None,:]; valid=idx<=N
        hs=2*a[:,None]+r*np.arange(2*Lr-1)[None,:]
        Hf=np.fft.rfft(np.where(hs<=M2, G[np.minimum(hs,M2)],0.0),nf,axis=1); del hs
        Xc=np.where(valid,X[np.minimum(idx,N)],0.0)    # (r, Lr), x at positions a+r t'
        # y[t] = sum_t' h[t+t'] x[t'] : correlate -> conv with reversed x
        conv=np.fft.irfft(Hf*np.fft.rfft(Xc[:,::-1],nf,axis=1),nf,axis=1)[:,Lr-1:2*Lr-1]
        np.add.at(out, idx[valid], wt*conv[valid])
    y=out[Wpos]
    # remove diagonal: F(i,i)=sum_e w_e prod_{p|e}(1-1/p)
    return y-Wd*xv
Wd=sum(c**len(fac(e))*np.prod([1-1/p for p in fac(e)]) for e in es)
A=sla.LinearOperator((n,n),matvec=mv,dtype=np.float64)
t0=time.time()
if len(sys.argv)>4 and sys.argv[4]=='check':
    xr=np.random.rand(n); print("one=",(np.ones(n)@mv(np.ones(n)))/n, "t",time.time()-t0)
lmin=sla.eigsh(A,k=1,which='SA',tol=1e-4,ncv=40,return_eigenvectors=False)[0]
one=np.ones(n); tot=one@mv(one)
mu=-lmin
print(f"N={N} n={n} K={K:.1f} c={c} #combos={len(combos)} mu={mu:.2f} mu/N^(1/3)={mu/N**(1/3):.3f} ratio={(tot+mu*n)/(mu*n):.2f} time={time.time()-t0:.0f}s",flush=True)
