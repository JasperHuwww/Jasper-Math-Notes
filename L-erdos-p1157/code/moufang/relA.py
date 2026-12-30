import numpy as np, sys
exec(open('wordA.py').read().split("u,v=[rng")[0])
linv=lambda x: ldiv(x[None],np.zeros((1,D,7),dtype=np.int64))[0]
cnt={}
def tally(k,b): cnt[k]=cnt.get(k,0)+int(b)
T=40
for _ in range(T):
    g,h=[rng.integers(0,p,(D,7)) for _ in range(2)]
    l=lmat(g,h); Rg,Rh=rho(g),rho(h)
    tally("l commutes rho_g,rho_h",((mm(l,Rg)==mm(Rg,l)).all() and (mm(l,Rh)==mm(Rh,l)).all()))
    tally("rho_gh = rho_h rho_g l^3",(rho(M1(g,h))==mm(Rh,Rg,l,l,l)).all())
    tally("l(h,g)=l^-1",(lmat(h,g)==minv(l)).all())
    tally("l(gh,g)=l(h,g)",(lmat(M1(g,h),g)==lmat(h,g)).all())
    tally("l(g^-1,h^-1)=l",(lmat(linv(g),linv(h))==l).all())
    tally("l(g^-1,h^-1)=l^-1",(lmat(linv(g),linv(h))==minv(l)).all())
    lp=lmat(linv(g),linv(h)); Ii=np.eye(m,dtype=np.int64)
    tally("(*)",(mm(rho(M1(g,h)),(lp-Ii)%p,minv(Rh))==(l-Ii)%p).all())
    tally("l unipotent-ish: l^p=I",(np.linalg.matrix_power(l,1)%p is not None) and (__import__('functools').reduce(lambda X,Y:(X@Y)%p,[l]*p)==Ii).all())
    tally("l==I",(l==Ii).all())
for k,v in cnt.items(): print(f"{k}: {v}/{T}")
