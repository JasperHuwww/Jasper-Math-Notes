"""Exact finite checks for diffuse-blocks sections 6 and 7."""
from collections import Counter
from itertools import product
from math import comb
from fractions import Fraction
from random import Random

rng = Random(9348)
stats = Counter()


def walsh(i, x):
    return (-1)**bin(i & x).count("1")


def signs():
    for d in range(1, 5):
        r = 1 << d
        A = range(r)
        for h in range(1, 8):
            shifts = [rng.randrange(r) for i in range(h)]
            c = Counter(shifts)
            for x in A:
                for y in A:
                    assert sum(c[x ^ y ^ z] for z in A) == h
            for i in A:
                z = sum(walsh(i, x) for x in shifts)
                for y, t in product(A, repeat=2):
                    a = sum(c[x ^ y ^ t]*walsh(i, x) for x in A)
                    assert a == walsh(i, y ^ t)*z
                    stats["list eigenvalues"] += 1
    # Lower Taylor sums of the exponential moment and a rational upper bound
    # on the remainder in these finite cases.
    for h in range(1, 30):
        upper = 0
        for j in range(h+1):
            t = Fraction((2*j-h)**2, 4*h)
            term = total = 1
            for k in range(1, 40):
                term *= t/k
                total += term
            upper += comb(h, j)*(total+term*t/40/(1-t/41))
        assert upper <= 3*2**h
        stats["mgf"] += 1


def lines():
    for p in (2, 3, 5, 7):
        V = list(product(range(p), repeat=2))
        L = [[(i, a*i % p) for i in range(p)] for a in range(p)]
        L.append([(0,i) for i in range(p)])
        for k, l in V[1:]:
            profile = [Counter((k*x+l*y) % p for x, y in line) for line in L]
            assert sum(v[0] == p for v in profile) == 1
            assert all(len(v) in (1, p) for v in profile)
            stats["annihilators"] += 1
        for m in range(1, 26):
            h = min(p+1, m)
            for i in range(m):
                assert max(Counter((i+j) % h for j in range(m)).values())*h <= m+h
                stats["assignment bounds"] += 1
        for line in L:
            u = {v: rng.randrange(-8, 9) for v in V}
            for k in (0, 1, 2):
                # Translate x, y or t in the law y-x-t in L.
                c = 0
                for a, b in product(V, repeat=2):
                    s = 0
                    for v in V:
                        x, y, t = [(v,a,b), (a,v,b), (a,b,v)][k]
                        if tuple((y[j]-x[j]-t[j]) % p for j in range(2)) in line:
                            s += u[v]
                    c += s*s
                assert c == len(V)*sum(sum(u[((a+x)%p, (b+y)%p)] for x, y in line)**2
                                       for a, b in V)
                stats["part exchanges"] += 1


def projection():
    for r in range(2, 8):
        A = range(r)
        for _ in range(50):
            masks = [[rng.randrange(2) for x in A] for j in range(3)]
            c = Counter()
            h = 7
            for l in range(h):
                p = rng.sample(A, r)
                for x, y in product(A, repeat=2):
                    if rng.randrange(3):
                        c[x,y,p[(x+y)%r]] += 1
            for k in range(3):
                U, V, W = masks[k:]+masks[:k]
                D = {u[k:]+u[:k]: v for u,v in c.items()}
                diff = sq = 0
                for y, t in product(A, repeat=2):
                    assert sum(D.get((x,y,t),0) for x in A) <= h
                    z = sum((r*U[x]-sum(U))*D.get((x,y,t),0) for x in A)
                    diff += z*V[y]*W[t]
                    sq += z*z
                assert diff**2 <= r*r*sq
                stats["class domination"] += 1


if __name__ == "__main__":
    signs()
    lines()
    projection()
    print(dict(stats))
