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
import itertools
Lf=float(sys.argv[4]); Lcut=Lf*K
Qs=[int(p) for p in primes if p>2 and p*p<=2*N]
m={q:q*q-1 for q in Qs}
base=np.prod([1-1/m[q] for q in Qs])
efac=[(e,[p for p in Qs if e%p==0],we) for e,we in es]
def Lam(A,chi):
    t=0.0; As=set(A)
    for e,f,we in efac:
        v=we
        for p in f: v/=m[p]
        for p,ch in zip(A,chi):
            if p not in f: v*=-ch/m[p]
        cor=base
        for p in As|set(f): cor/=(1-1/m[p])
        t+=v*cor
    return t
def PE(p):
    M=p*p; a=np.arange(M); P=(m[p]/2)*((a[:,None]==a[None,:])|((a[:,None]+a[None,:])%M==0)) - 1.0
    P[0,:]=0; P[:,0]=0; return P
def PO(p):
    M=p*p; a=np.arange(M); P=(m[p]/2)*((a[:,None]==a[None,:]).astype(float)-((a[:,None]+a[None,:])%M==0))
    P[0,:]=0; P[:,0]=0; np.fill_diagonal(P[1:,1:],np.diag(P)[1:]); return P
small=[q for q in Qs if q<=Lcut]
types=[]; cL=0.0; nneg=0
Lam0=Lam((),())
cL+=Lam0
for r in range(1,6):
    for A in itertools.combinations(small,r):
        if np.prod(A)>Lcut: continue
        good=[]
        for chi in itertools.product([1,-1],repeat=r):
            l=Lam(A,chi)
            dim=np.prod([(m[p]//2-1) if ch==1 else m[p]//2 for p,ch in zip(A,chi)])
            if l>0: good.append((chi,l)); cL+=l*dim
            else: nneg+=1
        if good: types.append((A,good))
Pm={}
for q in small: Pm[q]={1:PE(q),-1:PO(q)}
v=Wpos
idxs=[]
for A,good in types:
    dims=[p*p for p in A]
    idx=np.ravel_multi_index(tuple(v%(p*p) for p in A),dims)
    idxs.append((A,good,dims,idx))
def Slow(x):
    y=np.full(n,Lam0*x.sum())
    for A,good,dims,idx in idxs:
        X=np.bincount(idx,weights=x,minlength=int(np.prod(dims))).reshape(dims)
        Ytot=np.zeros(dims)
        for chi,l in good:
            Y=X
            for ax,(p,ch) in enumerate(zip(A,chi)):
                Y=np.moveaxis(np.tensordot(Pm[p][ch],Y,axes=([1],[ax])),0,ax)
            Ytot+=l*Y
        y+=Ytot.ravel()[idx]
    return y
def Hmv(x):
    x=np.asarray(x).ravel(); return matvec(x)-Slow(x)/n*0+0 if False else matvec(x)-Slow(x)+cL*x
# NOTE: sampled kernel k(i,j) acts as sum_j k(i,j)x_j (no 1/n): Slow already unnormalized.
def Fmv(x): return matvec(np.asarray(x).ravel())
Fop=sla.LinearOperator((n,n),matvec=Fmv,dtype=np.float64)
Hop=sla.LinearOperator((n,n),matvec=Hmv,dtype=np.float64)
Sop=sla.LinearOperator((n,n),matvec=lambda x:Slow(np.asarray(x).ravel()),dtype=np.float64)
import time; t0=time.time(); _=Slow(np.random.rand(n)); print("Slow time",time.time()-t0, "types",len(types),flush=True); smin=float("nan")
hlo=sla.eigsh(Hop,k=1,which='SA',tol=1e-3,return_eigenvectors=False)[0]
hhi=sla.eigsh(Hop,k=1,which='LA',tol=1e-3,return_eigenvectors=False)[0]
flo=sla.eigsh(Fop,k=1,which="SA",tol=1e-3,return_eigenvectors=False)[0]
print(f"lam_min(F_off)={flo:.2f}",end=" ")
print(f"N={N} n={n} K={K:.1f} c={c} L={Lcut:.1f} #supports={len(types)} #negSmallTypes={nneg} c_L={cL:.2f}  lam_min(S_low)={smin:.3g}  H: [{hlo:.2f}, {hhi:.2f}]  N^(1/3)={N**(1/3):.1f}",flush=True)
o=np.ones(n)/np.sqrt(n); print(f"  <1,H1>/n={o@Hmv(o):.2f}  <1,F1>/n={o@matvec(o):.2f}  <1,S1>/n={o@Slow(o):.2f}",flush=True)
_,vb=sla.eigsh(Hop,k=1,which='SA',tol=1e-3); vb=vb[:,0]
sp=np.abs(np.fft.rfft(np.bincount(Wpos,weights=vb,minlength=N+1)))**2; top=np.argsort(sp)[-6:][::-1]
print("  bottom-H eigvec top freqs (N+1)*beta:",top.tolist(), " frac 1/16 2adic: vb on i mod 16 classes:",[round(float(np.sum(vb[(Wpos%16)==r])/np.sqrt(np.sum((Wpos%16)==r))),2) for r in (1,5,9,13)])
