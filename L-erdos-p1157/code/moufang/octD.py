import numpy as np, sys
exec(open('oct5.py').read().split('N=3000')[0])
eq=lambda A,B:(A==B).all(axis=(1,2))
Tm=lambda U,A: ldiv(U,mul(A,U))
N=1500
def randA(N):
    a=rng.integers(0,p,(N,D,7)); a[:,:2]=0; a[:,2,1:]=0; return a        # t^3<e1> + t^4 O + t^5 O
def randC(N):
    c=rng.integers(0,p,(N,D,7)); c[:,0]=0; c[:,1,1:]=0; return c        # t^2<e1> + t^3.. 
x,y,z=[rng.integers(0,p,(N,D,7)) for _ in range(3)]
print("Moufang:",eq(mul(z,mul(x,mul(z,y))),mul(mul(mul(z,x),z),y)).mean(), "global semi-hom:",eq(Tm(mul(mul(x,y),x),z),Tm(x,Tm(y,Tm(x,z)))).mean())
a,b=randA(N),randA(N); u,v=x,y
print("A abelian:",eq(mul(a,b),mul(b,a)).mean()," nuclear (u,a,v):",eq(mul(mul(u,a),v),mul(u,mul(a,v))).mean())
print("Lemma S on A:",eq(Tm(mul(mul(u,v),u),a),Tm(u,Tm(v,Tm(u,a)))).mean(), " hom:",eq(Tm(mul(u,v),a),Tm(v,Tm(u,a))).mean())
c,d=randC(N),randC(N)
inC=lambda U: eq(Tm(U,a),a)
print("c in C:",inC(c).mean(),"d in C:",inC(d).mean(),"cd in C:",inC(mul(c,d)).mean()," c\\d in C:",inC(ldiv(c,d)).mean())
# C normal? T_u(c) in C ?
print("T_u(c) in C:",inC(Tm(u,c)).mean())
