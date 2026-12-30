"""Exact algebra and bounded bookkeeping for mixed-output-charge.md."""
from fractions import Fraction as Q
from itertools import product
from random import Random
from collections import Counter


def sign(a, b):
    """Sign of a + b sqrt(2)."""
    if a*b >= 0:
        return int(a+b > 0) - int(a+b < 0)
    return (1 if a > 0 else -1)*((a*a > 2*b*b) - (a*a < 2*b*b))


def scalar():
    # b0 = 29/36 - 4 sqrt(2)/9.
    d, e = Q(29,36), -Q(4,9)
    assert sign(d-Q(7,40), e) == 1
    assert sign(Q(1,4)-d, -e) == 1
    q = Q(5,8)
    p0, p1 = q*q+3-2*q, 2*q-2
    assert sign(q*q-2*(d*p0+2*e*p1), -2*(d*p1+e*p0)) == 1
    count = 0
    for j in range(1201):
        x = Q(j,1200)
        y = (1+x)/8
        T = 1-x*x
        t = 2*y*y+y/3-Q(1,9)
        assert 288*t == 9*x*x+30*x-11
        assert 2*y*y+(8*y-1)*y-4*y*y == 6*y*y-y
        if x <= Q(1,3):
            assert Q(1,3)-x*x >= T/4
        if Q(1,3) <= x <= Q(1,2):
            q = 1-2*y
            r0 = Q(1,2)-y-y/(1-2*y)
            v0 = 8*(1+x)*r0
            assert 0 <= v0 <= T
            assert 2*y*y+(2*q-1)*y-q*q*(Q(1,2)-y-r0) == 0
            assert T-v0 == 2*(1+x)*(3*x-1)/(3-x)
            assert 24*(1+x)*Q(7,40)-(1+3*x)*(3-x) == 3*(x-Q(3,5))*(x-Q(2,3)) >= 0
            assert sign(Q(1,3)-x*x-T/4+d*(T-v0), e*(T-v0)) >= 0
        if x >= Q(1,2):
            assert (1+x)*(5-2*x)-6 == (1-x)*(2*x-1) >= 0
        count += 1
    for a, b in product(range(41), repeat=2):
        eta, q = Q(a,40), Q(b,40)
        # Test both slacks exactly, retaining the sqrt(2) coefficient.
        for rho in [0,1-eta]:
            slack = ((1-2*q)*eta+q*q+(3-2*q)*rho-eta*(1-eta+rho),
                     (2*q-2)*rho)
            if not rho:
                assert slack == ((eta-q)**2,0)
            else:
                assert slack == (2*(eta-1)**2+(1-q)**2, 2*(eta-1)*(1-q))
            assert sign(*slack) >= 0
            count += 1
    return count


def probes(rng):
    # The accounting identity with exact finite failures restored.
    checks = Counter()
    for _ in range(1500):
        v = [(rng.randrange(2),rng.randrange(2),rng.choice([-1,1]))
             for _ in range(rng.randrange(1,60))]
        h = sum(w==1 for i,j,w in v)
        y = sum(i*j for i,j,w in v)
        z = sum(i==j==0 and w==1 for i,j,w in v)
        r = sum(i!=j and w==-1 for i,j,w in v)
        err = sum(i==j==1 and w==-1 for i,j,w in v)
        assert h == sum(i+j for i,j,w in v)-y+z-r-err
        checks["retained columns"] += 1
    # Plant both triangles and extend the table using fresh labels.
    a,r,k,i = range(4)
    t,c,u,w = range(4)
    b,s = range(2)
    for A,B,C,D in product([-1,1],repeat=4):
        P = {(a,s):t,(r,b):t,(r,s):c,(k,b):u,(i,s):u,(i,b):w}
        cross = [(i,t,A),(k,t,B),(a,w,C),(k,c,D),
                 (i,c,B),(r,u,-B),(a,u,-A),(r,w,-A)]
        for label,(row,z,value) in enumerate(cross,2):
            if value == 1:
                P[row,label] = z
        M = {(p,z):l for (p,l),z in P.items()}
        H = {(l,z):p for (p,l),z in P.items()}
        assert len(P)==len(M)==len(H)
        assert (a,c) not in M and (k,w) not in M
        assert (b,c) not in H and (s,w) not in H
        assert (a,b) not in P and (k,s) not in P
        def g(p,z):
            return 2*int((p,z) in M)-1
        def probe(row,mid,sym,other,p):
            z = P[p,mid]
            assert ((p,other) in P) != ((other,z) in H)
            return g(row,z)*g(p,sym)
        first = [probe(a,b,c,s,p) for p in (i,k)]
        second = [probe(k,s,w,b,p) for p in (a,r)]
        assert first == second == [B*C,-A*D]
        checks["planted opposite pairs"] += 1
    return checks


if __name__ == "__main__":
    print(scalar(), "algebra tests")
    print(dict(probes(Random(542))))
