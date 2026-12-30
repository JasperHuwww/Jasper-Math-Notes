import numpy as np, sys
exec(open('oct.py').read().split('N=3000')[0])
lo=int(sys.argv[4])   # A = degrees >= lo (0-based index lo-1)
def randA(N):
    a=rng.integers(0,p,(N,D,7)); a[:,:lo-1]=0; return a
N=2000; sh=(N,D,7)
u,v=[rng.integers(0,p,sh) for _ in range(2)]; a,b=randA(N),randA(N)
eq=lambda A,B:(A==B).all(axis=(1,2)).mean()
Tm=lambda U,A: ldiv(U,mul(A,U))
print("A abelian:",eq(mul(a,b),mul(b,a)),"assoc (u,a,b):",eq(mul(mul(u,a),b),mul(u,mul(a,b))), "assoc (u,a,v):",eq(mul(mul(u,a),v),mul(u,mul(a,v))))
ta=Tm(u,a); print("T_u(A) in A:",(ta[:,:lo-1]==0).all())
w=mul(mul(u,v),u)
print("restricted semi-hom T_{uvu}=T_uT_vT_u on A:",eq(Tm(w,a),Tm(u,Tm(v,Tm(u,a)))))
uv=mul(u,v)
print("hom T_{uv}=T_vT_u on A:",eq(Tm(uv,a),Tm(v,Tm(u,a))), " T_{uv}=T_uT_v:",eq(Tm(uv,a),Tm(u,Tm(v,a))))
