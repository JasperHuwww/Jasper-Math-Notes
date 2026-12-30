# Dual certificate for BR: K^(n) = phi(n/L) h(n), h(n)=sum_{d<=D, d^2|n} c_d, with G(q)=F(rad q)=mu(r)/M_D.
# Then |A| <= f-bound <= sup|K| for A+A in SF∩[2,L].  Check sup|K| vs L^(2/3).
import sys, numpy as np
def mobius_upto(n):
    mu=np.ones(n+1,dtype=int); isp=np.ones(n+1,bool); isp[:2]=False
    for p in range(2,n+1):
        if isp[p]:
            isp[2*p::p]=False; mu[p::p]*=-1; mu[p*p::p*p]=0
    mu[0]=0; return mu
def phi(u,eta=0.5):
    out=np.zeros_like(u)
    out[(u>=0)&(u<=1)]=1.0
    def s(t): return np.where(t>0,np.exp(-1/np.maximum(t,1e-300)),0.0)
    m=(u>1)&(u<1+eta); t=(u[m]-1)/eta; out[m]=s(1-t)/(s(1-t)+s(t))
    m=(u<0)&(u>-eta); t=-u[m]/eta; out[m]=s(1-t)/(s(1-t)+s(t))
    return out
for L in [int(a) for a in sys.argv[1:]]:
    for cD in [0.5,1.0,2.0]:
        D=max(2,int(cD*L**(1/3)))
        mu=mobius_upto(D); sf=[r for r in range(1,D+1) if mu[r]!=0]; M=len(sf)
        c={d: d*d*mu[d]*sum(1 for r in sf if r%d==0)/M for d in sf}
        n=np.arange(-L//2, 2*L)   # support of phi(n/L) within [-eta L,(1+eta)L]
        h=np.zeros(len(n))
        for d,cd in c.items():
            h[(n%(d*d))==0]+=cd
        kh=phi(n/L)*h
        # check K^=1 on sf in [1,L]
        musf=mobius_upto(L)
        assert np.allclose(kh[(n>=1)&(n<=L)][musf[1:L+1]!=0],1)
        G=16*L; arr=np.zeros(G,complex); arr[n%G]+=kh
        K=np.fft.fft(arr)   # K(x_j)=sum kh e(-n j/G); sup norm same
        s=np.abs(K).max()
        print(f"L={L} D={D}: sup|K|={s:.1f}  sup/L^(2/3)={s/L**(2/3):.3f}  sup*D/L={s*D/L:.2f}  K(0)={K[0].real:.1f}",flush=True)
