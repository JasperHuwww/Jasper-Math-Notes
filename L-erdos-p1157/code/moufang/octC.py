# class-4 octonion loop, A = t^2<e1> + t^3 O + t^4 O (abelian, normal, non-nuclear). Sample C = {u: T_u|A = id}?
import numpy as np, sys
exec(open('oct.py').read().split('N=3000')[0])
def randA(N):
    a=rng.integers(0,p,(N,D,7)); a[:,0]=0; a[:,1,1:]=0; return a
Tm=lambda U,A: ldiv(U,mul(A,U))
eq=lambda A,B:(A==B).all(axis=(1,2))
# candidate C elements: degree-1 part along e1 only (commutes with t^2 e1), others free? test which commute with A
def randC(N):
    c=rng.integers(0,p,(N,D,7)); c[:,0,1:]=0; return c
N=1500
c,d=randC(N),randC(N); a=randA(N)
inC=lambda U: eq(Tm(U,a),a)
print("sampled c in C:",inC(c).mean(),"d in C:",inC(d).mean())
cd=mul(c,d); print("cd in C:",inC(cd).mean(), " cdc in C:",inC(mul(mul(c,d),c)).mean())
# random u: how often in C
u=rng.integers(0,p,(N,D,7)); print("random u in C:",inC(u).mean())
