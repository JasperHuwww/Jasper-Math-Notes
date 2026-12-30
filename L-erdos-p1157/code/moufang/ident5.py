import numpy as np, sys
exec(open('oct5.py').read().split('N=3000')[0])
N=1500; sh=(N,D,7)
u,v,y=[rng.integers(0,p,sh) for _ in range(3)]
T=lambda x,z: ldiv(x,mul(z,x))
Lm=lambda x,w,z: ldiv(mul(x,w),mul(x,mul(w,z)))
eq=lambda A,B:(A==B).all(axis=(1,2)).mean()
uv=mul(u,v); l3=lambda z: Lm(u,v,Lm(u,v,Lm(u,v,z)))
print("p",p,"class",K-1,"global: L(uv,u)=L(v,u):",eq(Lm(uv,u,y),Lm(v,u,y))," T_uv=T_vT_uL^3:",eq(T(uv,y),T(v,T(u,l3(y)))), " [L,T_u]=1:",eq(Lm(u,v,T(u,y)),T(u,Lm(u,v,y))))
