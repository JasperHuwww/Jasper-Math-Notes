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
w,U=sla.eigsh(A,k=3,which='SA',tol=1e-5,ncv=60)
print("bottom eigs",np.round(w,2),flush=True)
x=U[:,np.argmin(w)]; v=Wpos
print("check RQ",x@matvec(x))
# position profile
for a,b in [(0,.25),(.25,.5),(.5,.75),(.75,1.0)]:
    m=(v>a*N)&(v<=b*N); print(f"  mass in ({a},{b}]N: {np.sum(x[m]**2):.3f}")
for k in [1,2,3,4,5,6]:
    Lk=2**k; idx=((v-1)//4)%Lk
    en=sum(np.sum(x[idx==b])**2/np.sum(idx==b) for b in range(Lk))
    print(f"  2-adic class capture mod {Lk}: {en:.3f}")
res=[]
for q in [3,5,7,9,11,13,15,17,19,21,23,25,29,31,37,41,53,67,79,97,101,103,107,127,149]:
    Q=q*q; r=v%Q; cnt=np.bincount(r,minlength=Q); s=np.bincount(r,weights=x,minlength=Q)
    cap=np.sum(s[cnt>0]**2/cnt[cnt>0]); res.append((q,round(cap,3),round(Q/len(v),3)))
print("class capture mod q^2 (q, capture, random level):",res)
# Fourier spectrum on the grid k=(v-1)/4
L=(N-1)//4+1; g=np.zeros(L); g[(v-1)//4]=x
G=np.abs(np.fft.rfft(g,4*L))**2; G/=G.sum()
top=np.argsort(G)[::-1][:12]
from fractions import Fraction
print("top Fourier frequencies (beta in cycles per step of 4; as fraction ~ a/q):")
for t in top:
    beta=t/(4*L); fr=Fraction(beta).limit_denominator(5000)
    print(f"   beta={beta:.6f} ~ {fr}  weight={G[t]:.4f}")
