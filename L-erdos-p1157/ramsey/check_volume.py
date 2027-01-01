"""Integral projector tests for the three opposite-cell operators."""
from fractions import Fraction as Q
from itertools import product, permutations
from math import gcd, isqrt, prod
from random import Random
from check_two_arm_wedge import tables


def extra():
    v=list(product(range(3),repeat=3))
    yield 'H27',[[v.index(((a+x)%3,(b+y)%3,(c+z+a*y)%3))
                    for x,y,z in v] for a,b,c in v]
    v=list(product(range(7),range(3)))
    yield 'C7:C3',[[v.index(((a+2**b*x)%7,(b+y)%3))
                      for x,y in v] for a,b in v]
    v=[s for s in permutations(range(4)) if sum(x>y for i,x in enumerate(s)
                                               for y in s[i+1:])%2==0]
    yield 'A4',[[v.index(tuple(a[x] for x in b)) for b in v] for a in v]


def norm(v):
    r=0
    for x in v:r=gcd(x,r)
    return [x//r for x in v] if r else v


def add(vs):
    return [sum(t) for t in zip(*vs)]


def check(name,G,rng):
    n=len(G)
    inv=[v.index(0) for v in G]
    I=range(n)
    pts=[(x,y,inv[G[x][y]]) for x,y in product(I,repeat=2)]
    def edge(p,d,s):
        u=list(p)
        k=(d+1)%3
        j=(d+2)%3
        u[k]=G[p[k]][s]
        u[j]=G[s][p[j]]
        u[d]=inv[G[u[k]][u[j]]]
        return n*u[0]+u[1]
    A=[[[edge(p,d,s) for s in I] for p in pts] for d in range(3)]
    def read(t):
        a,b,c=t
        return (G[a][inv[b]],G[b][inv[c]],G[c][inv[a]])
    for _ in range(60):
        start=[rng.randrange(n) for _ in range(3)]
        p=read(start)
        for i in range(3):
            s=rng.randrange(n)
            u=start[:]
            u[i]=G[u[i]][s]
            u[(i+2)%3]=G[u[(i+2)%3]][inv[s]]
            b=start[(i+1)%3]
            h=G[G[b][s]][inv[b]]
            assert pts[edge(p,(i+2)%3,h)]==read(u)
    def T(d,v):
        return [sum(v[j] for j in rr) for rr in A[d]]
    def R(v):
        return add([T(i,v) for i in range(3)])
    def bottom(v):
        # R here denotes 3n times the Markov operator.
        den={0,1,3}
        for d in range(2,isqrt(n)+1):
            den.update((d,3*d,-3*d))
            if d>3:den.add(-d)
        for b in sorted(den):
            t=R(v)
            v=norm(t if b==0 else [b*x-3*n*y for x,y in zip(t,v)])
            if not any(v):return v
        assert R(v)==[-n*x for x in v]
        return v
    def annihilate(v):
        # First apply R B. All operators here are unnormalized.
        w=[T(i,v) for i in range(3)]
        v=R(add([T(i,w[j]) for i,j in permutations(range(3),2)]))
        for d in range(1,10):
            v=norm([3*n*x-d*y for x,y in zip(v,R(v))])
        assert not any(v)
    e=bottom([1]+[0]*(n*n-1))
    count=0
    if any(e):
        assert sum(x**3 for x in e)==0
        annihilate([x*x for x in e])
        count=1
        for rep in range(4):
            w=bottom([rng.randrange(-5,6) for p in pts])
            assert sum(x**3 for x in w)==sum(x*x*y for x,y in zip(w,e))==0
            annihilate([x*y for x,y in zip(w,e)])
            annihilate([x*x for x in w])
            count+=2
    print(name,n,count,flush=True)
    return count


if __name__=="__main__":
    rng=Random(11571324)
    assert 27*prod(Q(3*(i+1),i+3) for i in range(1,10))==Q(531441,22)
    gs=list(tables())+list(extra())
    print("totals",len(gs),sum(check(name,G,rng) for name,G in gs))
