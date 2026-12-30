# Matrix-free F = mu^2(i+j) * t(i-j) on W={i<=N, i=1 mod 4, squarefree}, t(m)=sum_{e<=K odd sf, e^2|m} c^omega(e).
# For each e: block-diagonal over classes mod 4e^2, each block a Hankel matrix -> batched FFT.
import sys, time, numpy as np, scipy.fft as sf_, scipy.sparse.linalg as sla
N=int(sys.argv[1]); kk=float(sys.argv[2]); c=float(sys.argv[3])
K=kk*N**(1/3)
M2=2*N+24*int(K+2)**2+10
sq=np.ones(M2+1,bool); sq[0]=False
r=int(M2**.5)+1
isp=np.ones(r+1,bool); isp[:2]=False
for p in range(2,int(r**.5)+1):
    if isp[p]: isp[p*p::p]=False
primes=np.nonzero(isp)[0]
for p in primes: sq[p*p::p*p]=False
idx=np.arange(N+1); Wm=(idx%4==1)&sq[:N+1]; Wm[0]=False
n=int(Wm.sum())
def om_mu(e):
    w=0; x=e
    for p in primes:
        if p*p>x: break
        if x%p==0:
            x//=p; w+=1
            if x%p==0: return None
    if x>1: w+=1
    return w
es=[(e,c**om_mu(e)) for e in range(1,int(K)+1,2) if om_mu(e) is not None]
blocks=[]
for e,w in es:
    M=4*e*e; L=-(-N//M)+1
    a=np.array([1+4*t for t in range(e*e)])            # classes = 1 mod 4, all residues mod e^2 (CRT)
    pos=a[:,None]+M*np.arange(L)[None,:]                # (e^2, L) integer positions
    valid=(pos<=N)
    s=np.arange(2*L-1)
    h=sq[2*a[:,None]+M*s[None,:]].astype(np.float64)    # mu^2(2a+M s)
    nf=sf_.next_fast_len(3*L)
    Hf=sf_.rfft(h,nf,axis=1)
    blocks.append((w,pos,valid,L,nf,Hf))
tw=sum(w for e,w in es)
print(f"N={N} n={n} K={K:.1f} c={c} #e={len(es)} sum_w={tw:.0f}",flush=True)
Wpos=np.nonzero(Wm)[0]
def matvec(v):
    v=np.asarray(v).ravel()
    xfull=np.zeros(N+1); xfull[Wpos]=v
    out=np.zeros(N+1)
    for w,pos,valid,L,nf,Hf in blocks:
        X=np.where(valid,xfull[np.minimum(pos,N)],0.0)
        Xr=X[:,::-1]
        conv=sf_.irfft(Hf*sf_.rfft(Xr,nf,axis=1),nf,axis=1)[:,L-1:2*L-1]
        np.add.at(out,pos[valid],w*conv[valid]) if False else None
        out[pos[valid]]+=w*conv[valid]
    return out[Wpos]-tw*v          # remove diagonal (mu^2(2i)=1 on W)
A=sla.LinearOperator((n,n),matvec=matvec,dtype=np.float64)
t0=time.time()
one=np.ones(n); s1=one@matvec(one)
lam=sla.eigsh(A,k=1,which='SA',tol=1e-4,return_eigenvectors=False,ncv=40)[0]
m=-lam; ratio=(s1+m*n)/(m*n)
v=Wpos; alt=np.where(((v-1)//4)%2==0,1.0,-1.0); alt/=np.linalg.norm(alt)
r9=v%9; x=np.where((r9==1)|(r9==8),1.0,0.0); x-=x.mean(); x/=np.linalg.norm(x)
print(f"N={N} n={n} K={K:.1f} c={c} mu={m:.2f} ratio={ratio:.2f} alt={alt@matvec(alt):.2f} even9={x@matvec(x):.2f} time={time.time()-t0:.0f}s",flush=True)
