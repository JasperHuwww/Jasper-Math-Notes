import numpy as np, sys
exec(open('oct5.py').read().split('N=3000')[0])
def rdiv(Zt,X):
    Y=(Zt-X)%p
    for _ in range(2*K): Y=(Y+Zt-mul(Y,X))%p
    return Y
N=1500; sh=(N,D,7)
u,v=[rng.integers(0,p,sh) for _ in range(2)]
a=rng.integers(0,p,sh); a[:,:2]=0; a[:,2,1:]=0
Lm=lambda x,w,z: ldiv(mul(x,w),mul(x,mul(w,z)))
Rm=lambda x,w,z: rdiv(mul(mul(z,x),w),mul(x,w))
eq=lambda A,B:(A==B).all(axis=(1,2)).mean()
print("p",p,": R(v,u)L(v,u)=id on A:",eq(Rm(v,u,Lm(v,u,a)),a)," L(v,u)=L(u,v)^-1 on A:",eq(Lm(v,u,Lm(u,v,a)),a),
      " L(u,v)=R(u^-1,v^-1)?",eq(Lm(u,v,a),Rm(ldiv(u,np.zeros_like(u)),ldiv(v,np.zeros_like(v)),a)), " L(u,v)=R(u,v)?:",eq(Lm(u,v,a),Rm(u,v,a)), " L(u,v)=R(v,u)?:",eq(Lm(u,v,a),Rm(v,u,a)))
