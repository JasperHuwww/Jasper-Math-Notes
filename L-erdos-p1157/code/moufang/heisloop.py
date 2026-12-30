# BCH loop of the Heisenberg-type Malcev algebra: Moufang check + A=<e1,e2> abelian normal, maximality via greedy at Lie level
import numpy as np, sys
p=int(sys.argv[1]); n=int(sys.argv[2])
exec(open('heis.py').read().split("rng=np.random.default_rng(0)")[0].replace("p=int(sys.argv[1]); n=int(sys.argv[2])",""))
inv=lambda a: pow(a,-1,p)
def bv(X,Y): return np.einsum('ni,nj,ijk->nk',X,Y,C)%p
def mul(X,Y):
    XY=bv(X,Y); return (X+Y+inv(2)*XY+inv(12)*(bv(X,XY)+bv(Y,bv(Y,X))))%p
rng=np.random.default_rng(1); N=4000
x,y,z=[rng.integers(0,p,(N,d)) for _ in range(3)]
eq=lambda A,B:(A==B).all(1).mean()
print("left Moufang:",eq(mul(z,mul(x,mul(z,y))),mul(mul(mul(z,x),z),y)),
      " middle Moufang:",eq(mul(mul(z,x),mul(y,z)),mul(z,mul(mul(x,y),z))),
      " assoc rate:",eq(mul(mul(x,y),z),mul(x,mul(y,z))))
