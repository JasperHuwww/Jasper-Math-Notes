import numpy as np, sys
exec(open('oct5.py').read().split('N=3000')[0])
def rdiv(Zt,X):
    Y=(Zt-X)%p
    for _ in range(2*K): Y=(Y+Zt-mul(Y,X))%p
    return Y
N=1500; sh=(N,D,7)
u,v,y=[rng.integers(0,p,sh) for _ in range(3)]
T=lambda x,z: ldiv(x,mul(z,x))
Lm=lambda x,w,z: ldiv(mul(x,w),mul(x,mul(w,z)))
Rm=lambda x,w,z: rdiv(mul(mul(z,x),w),mul(x,w))
uvu=mul(mul(u,v),u)
lhs=T(u,T(v,T(u,y))); rhs=T(uvu,Rm(v,u,Lm(v,u,y)))
eq=lambda A,B:(A==B).all(axis=(1,2)).mean()
print("p",p,"class",K-1,": T_uT_vT_u = T_uvu R(v,u) L(v,u):",eq(lhs,rhs))
