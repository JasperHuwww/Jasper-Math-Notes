"""Exact two-order propagation and translated conditional step tests."""

from itertools import permutations, product
from random import Random

rng = Random(639)


def mul(a,b):
    return tuple(a[i] for i in b)


def inv(a):
    return tuple(a.index(i) for i in range(len(a)))


def propagate():
    tested = 0
    for u in product((-1,0,1),repeat=7):
        for v in product((-1,1),repeat=7):
            defects = [u[i]+v[(i+1)%7]+u[(i+1)%7]+v[i] for i in range(7)]
            assert sum((-1)**i*d for i,d in enumerate(defects))==2*(u[0]+v[0])
            tested += 1
    return tested


def shifts():
    points = list(permutations(range(4)))
    generators = [(1,2,3,0),(0,3,2,1)]
    H = {points[0]}
    for _ in range(8):
        H.update({mul(a,b) for a in H for b in generators})
    assert len(H)==8
    cosets = {frozenset(mul(x,p) for p in H) for x in points}
    assert len(cosets)==3
    S = [min(z) for z in cosets]
    assert len({frozenset(mul(mul(x,p),inv(x)) for p in H) for x in points})>1
    def raw(x,y,g):
        t = mul(x,g)
        z = mul(y,g)
        return (x,y),(t,z),(x,z),(t,y)
    tests = 0
    for _ in range(7):
        u,v = rng.choices(points,k=2)
        for h in H:
            g = mul(mul(u,h),v)
            target = {raw(x,y,g) for x,y in product(points,repeat=2)}
            seen = set()
            for a,b,p,q in product(S,S,H,H):
                A,B,D,F = raw(p,q,h)
                def cell(pair,s,t):
                    return mul(mul(a,pair[0]),s),mul(mul(b,pair[1]),t)
                actual = (cell(A,inv(u),inv(u)),cell(B,v,v),
                          cell(D,inv(u),v),cell(F,v,inv(u)))
                assert actual in target and actual not in seen
                seen.add(actual)
                tests += 1
            assert seen==target
    return tests


if __name__=="__main__":
    print('two orders',propagate(),'coset shifts',shifts())
