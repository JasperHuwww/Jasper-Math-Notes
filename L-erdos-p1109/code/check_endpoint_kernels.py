"""Exact finite checks for the residue projections and runtime kernel identities.

Gaussian grids test normalization only. The last check is a finite-group
obstruction, not a squarefree integer example.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import exp, fsum, log, pi, sqrt
from random import Random


def phi(z):
    return z*z/(1+z)


def convex():
    rng = Random(313)
    for _ in range(500):
        v,z = [F(rng.randrange(200),rng.randrange(1,100)) for _ in range(2)]
        assert phi(z)-phi(v)-(1-1/(1+v)**2)*(z-v)==(z-v)**2/((1+z)*(1+v)**2)
    return 500


def collision():
    rng = Random(314)
    n = 0
    for _ in range(40):
        b = rng.sample(range(48),12)
        f = {x:rng.randrange(1,9) for x in b}
        q = rng.randrange(3,12)
        good = set(rng.sample(range(q),rng.randrange(1,q+1)))
        differences,sums = Counter(),Counter()
        for x,y in product(b,repeat=2):
            if {x%q,y%q} <= good:
                differences[x-y,y%q] += f[x]*f[y]
                sums[x+y,y%q] += f[x]*f[y]
        collisions = [0,0]
        for x,y,z in product(b, repeat=3):
            w = x+y-z
            if w not in f or not {u%q for u in (x,y,z,w)} <= good:
                continue
            weight = f[x]*f[y]*f[z]*f[w]
            if z%q==y%q:
                assert x%q==w%q
                collisions[0]+=weight
            if z%q==x%q:
                assert y%q==w%q
                collisions[1]+=weight
            n += 1
        assert collisions[0]==sum(t*t for t in differences.values())
        assert collisions[1]==sum(t*t for t in sums.values())
    return n


def detailed_balance():
    rng = Random(316)
    n = 0
    for q in (5,7,9,13):
        D = [rng.randrange(1,13) for _ in range(q)]
        for z in range(q):
            R = [sum(D[w]*D[(u+w-z)%q] for w in range(q)) for u in range(q)]
            Q = [D[u]*R[u] for u in range(q)]
            K = [[F(D[v]*D[(u+v-z)%q],R[u]) for v in range(q)] for u in range(q)]
            for u,v in product(range(q), repeat=2):
                assert Q[u]*K[u][v]==Q[v]*K[v][u]
                n+=1
            assert all(sum(row)==1 for row in K)
            assert all(sum(Q[u]*K[u][v] for u in range(q))==Q[v] for v in range(q))
            # Verify contraction with actual positive/negative masses.
            w = [rng.randrange(30) for _ in range(q)]
            P = [F(x,sum(w)) for x in w]
            A = [F(x,sum(Q)) for x in Q]
            P1 = [sum(P[u]*K[u][v] for u in range(q)) for v in range(q)]
            B = range(1,q-1)
            eps = len(B)*min(K[u][v] for u,v in product(B,repeat=2))
            def tv(U,V):
                return sum(abs(x-y) for x,y in zip(U,V))/2
            assert tv(P,A) <= 2-sum(P[u]+A[u] for u in B)+tv(P,P1)/eps
    return n


def gaussian():
    c = log(3*sqrt(3)/4)
    assert abs(log(9/8)/2+log(3/2)/2-c)<1e-14
    assert abs(exp(c)*(sqrt(2/3)*pi**(-.25))**2-sqrt(3)/(2*sqrt(pi)))<1e-14
    n = 0
    for s in (7,11,15):
        for z in (-2.,-.3,0.,.7,1.3):
            for m,var in ((0,.5),(-z/2,1/3),(z/3,4/9)):
                grid = [exp(-(j/s-m)**2/(2*var))/sqrt(2*pi*var)/s
                        for j in range(-9*s,9*s+1)]
                assert abs(fsum(grid)-1)<1e-13
                assert abs(fsum(x*x for x in grid)*s-1/sqrt(4*pi*var))<1e-13
                assert abs(-fsum(x*log(s*x) for x in grid)-log(2*pi*exp(1)*var)/2)<1e-12
                n += 1
    return n


def parity_model():
    # Graph lift over F_2^4. All nonzero internal shifts accept
    # exactly one half of the hidden vertices for every base position.
    V = range(16)
    def Q(y):
        return ((y&1)*((y>>1)&1)) ^ (((y>>2)&1)*((y>>3)&1))
    def B(y,u):
        return Q(y^u)^Q(y)^Q(u)
    checks=0
    for u,v in product(V,repeat=2):
        if not u or not v or u==v:
            continue
        for b0,b1,b2,b3 in product(range(2),repeat=4):
            def ok(y,t,a,b):
                return (Q(y)^a)==(Q(y^t)^b)
            assert sum(ok(y,u,b0,b1) for y in V)==8
            count=sum(ok(y,u,b0,b1) and ok(y,v,b0,b2)
                      and ok(y,u^v,b0,b3) for y in V)
            assert count==(4 if (b0^b1^b2^b3)==B(u,v) else 0)
            checks+=1
    return checks


if __name__=="__main__":
    print("convex gaps",convex(),"collision tuples",collision())
    print("detailed balance",detailed_balance(),"Gaussian kernels",gaussian())
    print("finite parity model",parity_model())
