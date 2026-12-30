"""Finite charge tests with empirical deficits explicit. No removal or BGT test."""
from collections import Counter
from itertools import product, permutations
from random import Random

rng = Random(1157324)
stats = Counter()
G = list(permutations(range(3)))
one = G[0]
M = {(x,y):tuple(x[i] for i in y) for x,y in product(G,repeat=2)}
I = {x:tuple(x.index(i) for i in range(3)) for x in G}
scale = 10**7


def mul(x,y):
    return M[x[0],y[0]], x[1]+y[1]


def inv(x):
    return I[x[0]], -x[1]


def dist(x,y):
    return scale*(x[0]!=y[0])+abs(x[1]-y[1])


def quotient(x,y):
    return mul(x,inv(y))


def points(radius):
    return [(g,rng.randint(-radius,radius)) for g in G]


def test(m):
    # Units chosen just for the finite implication after sampling.
    eps, w = 3, 11
    s = 4*w
    R = (4*3**m-3)*w
    seq = [0]
    for j in range(m):
        u = 3**j*s
        step = rng.choice([-1,1])*rng.randint(u+1, 2*u)
        seq += [v+step for v in seq]
    shifts = [(one,j) for j in seq]
    assert len(shifts)==2**m and max(map(abs,seq)) <= R-w
    X, Y, Z = points(15), points(30), points(20)
    for x in X:
        for q in (eps,4*eps):
            counts = {u:0 for u in shifts}
            lower = upper = 0
            for z in Z:
                ds = min(dist(mul(x,z),y) for y in Y)
                lower += ds<=q
                upper += ds<=R+q-eps
                hits = []
                for u in shifts:
                    if any(dist(mul(mul(x,u),z),y)<=w+q-eps for y in Y):
                        counts[u] += 1
                        hits.append(u)
                assert len(hits)<=int(ds<=R+q-eps)
                stats['pointwise bounds'] += 1
                stats['nontrivial hits'] += bool(hits)
            assert max(0,2**m*lower-upper)<=sum(max(0,lower-b) for b in counts.values())
            stats['row comparisons'] += 1
    for q in (eps, 4*eps, R, R+3*eps):
        direct = sum(dist(quotient(x,z),quotient(y,t))<=q
                     for x,z,y,t in product(X,repeat=4))
        sliced = 0
        for t in X:
            labels = [quotient(y,t) for y in X]
            for x,z in product(X,repeat=2):
                sliced += any(dist(mul(x,inv(z)),l)<=q for l in labels)
        assert direct==sliced<=len(X)**3
        stats['energy identities'] += 1
    # Finite Cauchy with actual collisions at the boundary.
    B = Counter()
    for x,y in product(X,repeat=2):
        a,b = quotient(x,y)
        B[a,b//3]+=1
    assert len(B)*sum(v*v for v in B.values())>=len(X)**4
    stats['covers'] += 1


if __name__ == '__main__':
    for m in range(1,7):
        for _ in range(8):
            test(m)
    print(dict(stats))
