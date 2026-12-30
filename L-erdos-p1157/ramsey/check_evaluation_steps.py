"""Checks for the central readings and projection obstruction in evaluation-steps."""
from collections import Counter
from itertools import product
from random import Random

rng=Random(11571005)
stats=Counter()

def test(p):
    def mul(x,y):
        a,c,b=x
        h,k,l=y
        return ((a+h)%p,(c+k)%p,(b+l+c*h)%p)
    def inv(x):
        a,c,b=x
        return -a%p,-c%p,(a*c-b)%p
    def coords(x):
        a,c,b=x
        return (tuple((t*a+b)%p for t in range(p)),c)
    pts=list(product(range(p),repeat=3))
    for x,y in product(pts,repeat=2):
        X,i=coords(x)
        Y,j=coords(y)
        assert coords(mul(x,y))==(tuple((X[t]+Y[(t+i)%p])%p for t in range(p)),(i+j)%p)
        z=mul(mul(x,y),mul(inv(x),inv(y)))
        assert z==(0,0,(x[1]*y[0]-y[1]*x[0])%p)
        stats["readings"]+=1
    zero=(0,)*4
    def add(x,y):
        return tuple((u+v)%p for u,v in zip(x,y))
    def rnd():
        return tuple(rng.randrange(p) for _ in zero)
    for dim in range(5):
        S={zero}
        for _ in range(dim):
            v=rnd()
            while v in S:v=rnd()
            S={add(x,tuple(t*y%p for y in v)) for t in range(p) for x in S}
        assert len(S)==p**dim
        for base in [zero,rnd(),rnd(),rng.choice(sorted(S))]:
            M=[add(base,x) for x in S]
            old=sum(x==zero for x in M)
            assert all((x!=zero or p**dim*old>=len(M)) for x in M)
            stats["translate slots"]+=len(M)
            stats["sharp point masses"]+=old

if __name__=="__main__":
    for p in (2,3,5,7):test(p)
    print(stats)
