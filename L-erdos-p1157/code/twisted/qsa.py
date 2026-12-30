import numpy as np, sys
sys.path.insert(0,'.')
from tf import build
p,k,j=map(int,sys.argv[1:4]); kap=float(sys.argv[4]); reps=int(sys.argv[5]); mode=sys.argv[6] if len(sys.argv)>6 else "tw"
q,exp,log,add,sub=build(p,k); Q1=q-1; N=Q1//(p-1)
dig=np.array([[(x//p**t)%p for t in range(k)] for x in range(q)]); pw=p**np.arange(k)
c=int(exp[1]); l=np.arange(N); Xs=exp[l]
cx=exp[(1+l*(p**j-1))%Q1]               # c*X^{p^j-1}
rho=((1-dig[cx])%p)@pw if False else (((dig[np.ones(N,dtype=int)]-dig[cx])%p)@pw)
assert (rho>0).all()
lr=log[rho]%N
A,B=np.meshgrid(l,l,indexing='ij'); A=A.ravel(); B=B.ravel()
P3=(B+lr[B]-lr[A])%N; P4=(A+lr[A]-lr[B])%N
ok=(A!=B)&(P3!=A)&(P3!=B)&(P4!=A)&(P4!=B)&(P3!=P4)
A,B,P3,P4=A[ok],B[ok],P3[ok],P4[ok]
rng0=np.random.default_rng(99)
if mode=="rand": P3=rng0.integers(0,N,len(A)); P4=rng0.integers(0,N,len(A))
M=len(A)
allp=np.concatenate([A,B,P3,P4]); idx=np.tile(np.arange(M),4)
o=np.argsort(allp,kind='stable'); bnd=np.searchsorted(allp[o],np.arange(N+1))
inc=[np.unique(idx[o[bnd[z]:bnd[z+1]]]) for z in range(N)]
def through(f,z):
    I=inc[z]; return float((f[A[I]]*f[B[I]]*f[P3[I]]*f[P4[I]]).sum())
best_all=1e18
for r in range(reps):
    rng=np.random.default_rng(r)
    K=int(round(kap*N)); f=np.zeros(N); f[rng.choice(N,K,replace=False)]=1
    C=float((f[A]*f[B]*f[P3]*f[P4]).sum()); T0=max(1.0,C/30); steps=40*N; best=C
    for st in range(steps):
        ins=np.flatnonzero(f); out=np.flatnonzero(f==0); z=rng.choice(ins); w=rng.choice(out)
        dz=through(f,z); f[z]=0; f[w]=1; dw=through(f,w); newC=C-dz+dw; T=T0*(1-st/steps)+1e-9
        if newC<=C or rng.random()<np.exp(-(newC-C)/T): C=newC; best=min(best,C)
        else: f[w]=0; f[z]=1
    best_all=min(best_all,best)
print(f"{mode} p={p} k={k} j={j} N={N} kap={kap} M={M} exp={kap**4*M:.0f} best={best_all:.0f} ratio={best_all/(kap**4*M):.3f}",flush=True)
