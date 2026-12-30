import numpy as np, sys
exec(open('wordA.py').read().split("u,v=[rng")[0])
Ii=np.eye(m,dtype=np.int64); c1=c2=c3=0; T=30
for _ in range(T):
    u=rng.integers(0,p,(D,7)); c=rng.integers(0,p,(D,7)); c[0]=0; c[1,1:]=0
    assert (rho(c)==Ii).all()
    c1+=(lmat(u,c)==Ii).all(); c2+=(lmat(c,u)==Ii).all(); c3+=(rho(M1(u,c))==rho(u)).all()
print("p",p,"l(u,c)=I:",c1/T," l(c,u)=I:",c2/T," rho(uc)=rho(u):",c3/T)
