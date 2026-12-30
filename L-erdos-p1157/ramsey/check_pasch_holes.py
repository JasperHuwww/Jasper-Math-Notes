"""Exact maximum over the independent triangle-free choices for small H."""
from fractions import Fraction as Q
from itertools import combinations as choose
from collections import Counter


def count(x):
    return bin(x).count("1")


def build(n):
    edges = list(choose(range(n), 2))
    bit = {e: 1 << i for i, e in enumerate(edges)}
    tri = [sum(bit[e] for e in choose(t, 2)) for t in choose(range(n), 3)]
    cut = [sum(bit[e] for e in edges if not any(mask >> a & 1 for a in e))
           for mask in range(1 << n)]
    return edges, tri, cut


def test(n, stats):
    edges, tri, cut = build(n)
    opt = [0]*(1 << len(edges))
    best = 0
    for H in range(len(opt)):
        # If H contains a triangle, every feasible subgraph omits an edge of it.
        for f in tri:
            if H & f == f:
                opt[H] = max(opt[H ^ e] for e in bits(f))
                break
        else:
            opt[H] = count(H)
        nb = [0]*n
        for e in bits(H):
            a, b = edges[e.bit_length()-1]
            nb[a] |= 1 << b
            nb[b] |= 1 << a
        mass = sum(opt[H & cut[nb[t]]] for t in range(n))
        raw = 5*(n*n-2*count(H))*n+22*mass
        assert raw*22 <= 119*n**3
        value = raw+10*mass-10*count(H)*n+5*sum(count(z)**2 for z in nb)
        assert 3*value <= 16*n**3
        best = max(best, raw)
    stats["graphs"] += len(opt)
    stats["fibre maxima"] += n*len(opt)
    print(n, Q(best, n**3))


def bits(mask):
    while mask:
        yield mask & -mask
        mask &= mask-1


def coefficients(stats):
    for n in range(3, 31):
        for d in range(3, 3*n+1):
            for m in range(1, min(n, d//2)+1):
                S = min(2*m*d, d*(d-m))
                assert 22**2*(2*m+d-n)*S <= 4*m*(22*d-9*n)**2
                assert 8*(2*m+d-n)*S <= 3*m*(3*d-n)**2
                stats["scalar cases"] += 1


def equality():
    for scale in (1, 2, 4):
        n = 22*scale
        nb = [set() for _ in range(n)]
        for a in range(11*scale):
            for b in range(11*scale, n):
                if (b-a) % 11 in {0, 1, 2}:
                    nb[a].add(b)
                    nb[b].add(a)
        assert all(len(s) == 3*scale for s in nb)
        x = sum(len(nb[a]-nb[t]) for t in range(n) for a in range(n) if a not in nb[t])
        assert 5*(1-Q(3, 22))+11*Q(x, n**3) == Q(119, 22)
        n = 18*scale
        nb = [set() for _ in range(n)]
        for a in range(9*scale):
            for b in range(9*scale, n):
                if (b-a) % 9 in {0, 1}:
                    nb[a].add(b)
                    nb[b].add(a)
        assert all(len(s) == n//9 for s in nb)
        x = sum(len(nb[a]-nb[t]) for t in range(n) for a in range(n) if a not in nb[t])
        assert 5*(1-Q(1, 9))+16*Q(x, n**3)-5*(Q(1, 9)-Q(1, 81)) == Q(16, 3)


if __name__ == "__main__":
    stats = Counter()
    for n in range(1, 7):
        test(n, stats)
    coefficients(stats)
    equality()
    print(stats)

