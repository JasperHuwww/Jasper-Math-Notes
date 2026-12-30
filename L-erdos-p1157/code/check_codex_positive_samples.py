"""Check the finite loss, erased matrix and adaptive prediction calculations."""
from fractions import Fraction as Q
from random import Random
from itertools import product
from collections import Counter

rng = Random(496564)
C = Counter()


def regret(n, jcount, k, b, steps):
    # The weight on every expert has an exact product formula.
    # A threshold of 1/b corresponds to t' = log b.
    sets = [[set(rng.sample(range(n), k)) for x in range(n)] for _ in range(jcount)]
    weights = [Q(1,jcount)]*jcount
    bad = [0]*jcount
    prod = Q(1)
    misses = 0
    for _ in range(steps):
        x,z = rng.randrange(n),rng.randrange(n)
        a = [Q(z in W[x],k) for W in sets]
        p = sum(r*v for r,v in zip(weights,a))
        misses += p < Q(1,b)
        prod *= p+Q(1,b)
        for j in range(jcount):
            bad[j] += not a[j]
            weights[j] *= (a[j]+Q(1,b))/(p+Q(1,b))
        assert sum(weights) == 1
        for w,h in zip(weights,bad):
            assert jcount*prod*w == (Q(1,k)+Q(1,b))**(_+1-h)*Q(1,b)**h
            assert jcount*prod*k**(_+1)*b**h >= 1
            C["expert_products"] += 1
        assert prod*b**misses <= 2**(_+1)
        C["floor_rounds"] += 1


def erased(n,l):
    A, B, D, E = Counter(), Counter(), Counter(), Counter()
    losses = 0
    for _ in range(l):
        trial = rng.sample(range(n), n)
        m = {x:y for x,y in enumerate(trial) if rng.randrange(3)}
        r = {x:y for x,y in m.items() if rng.randrange(4)}
        losses += len(m)-len(r)
        for M,T,H in ((m,A,D),(r,B,E)):
            for x,i in product(M,repeat=2):
                T[(x,M[i]),(i,M[x])] += 1
            for x,j in product(M,M.values()):
                H[x,j] += 1
    assert sum((D-E).values()) <= 2*n*losses
    vals = {(i,j):rng.choice([-1,1]) for i,j in product(range(n), repeat=2)}
    for t in (0,1,l//3,l):
        R = {x for x in vals if D[x]-E[x] <= t}
        for x in vals:
            assert D[x]-E[x] == sum(A[x,y]-B[x,y] for y in vals)
            C["erased_row_sums"] += 1
        q = sum((A[x,y]-B[x,y])*vals[x]*vals[y] for x,y in product(R,repeat=2))
        assert abs(q) <= t*len(R)
        C["trimmed_forms"] += 1
    for T,H in ((A,D),(B,E)):
        q = sum(a*vals[x]*vals[y] for (x,y),a in T.items())+sum(H.values())
        if T is A:
            high = q
        else:
            assert 0 <= q <= high
        C["operator_energies"] += 1


def shadows(n):
    def latin():
        p = rng.sample(range(n),n)
        return {(x,y):p[(x+y)%n] for x,y in product(range(n),repeat=2) if rng.randrange(2)}
    E,D = latin(),latin()
    if not E:
        return
    assert len(D)*len(E)-n*n*len(E.keys() & D.keys()) == (
        len(E)*(len(E.keys() ^ D.keys())-len(E))+(2*len(E)-n*n)*len(E.keys() & D.keys()))
    for i in range(2):
        def cols(T):
            return [{a[i] for a,z in T.items() if z == v} for v in range(n)]
        A,B = cols(E),cols(D)
        diff = 0
        for a in E.keys() & D.keys():
            z,w = E[a],D[a]
            diff += abs(len(A[z]^A[w])-len(B[z]^B[w]))
        assert diff <= 2*n*sum(len(a^b) for a,b in zip(A,B))
        C["marginal_bounds"] += 1


for n in range(2,10):
    for _ in range(14):
        regret(n,9,rng.randrange(1,n+1),rng.randrange(2,12),15)
        erased(n,11)
        shadows(n)
print("passed",dict(C))
