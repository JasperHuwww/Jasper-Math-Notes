import numpy as np, sys
exec(open('oct.py').read().split('N=3000')[0])
def randA(N):
    a=rng.integers(0,p,(N,D,7)); a[:,0]=0
    a[:,1,1:]=0     # degree-2 part only along e1
    return a
N=2000; sh=(N,D,7)
u,v=[rng.integers(0,p,sh) for _ in range(2)]; a,b=randA(N),randA(N)
eq=lambda A,B:(A==B).all(axis=(1,2)).mean()
Tm=lambda U,A: ldiv(U,mul(A,U))
inA=lambda X: (X[:,0]==0).all() and (X[:,1,1:]==0).all()
print("A abelian:",eq(mul(a,b),mul(b,a)),"closed:",inA(mul(a,b)),"assoc (u,a,b):",eq(mul(mul(u,a),b),mul(u,mul(a,b))), "assoc (u,a,v) [nuclear?]:",eq(mul(mul(u,a),v),mul(u,mul(a,v))))
print("T_u(A) in A:",inA(Tm(u,a)))
w=mul(mul(u,v),u)
print("restricted semi-hom on A:",eq(Tm(w,a),Tm(u,Tm(v,Tm(u,a)))))
uv=mul(u,v)
print("hom T_{uv}=T_vT_u:",eq(Tm(uv,a),Tm(v,Tm(u,a))), " T_{uv}=T_uT_v:",eq(Tm(uv,a),Tm(u,Tm(v,a))))
