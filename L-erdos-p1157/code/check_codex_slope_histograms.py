"""Exact finite checks of the affine histogram and overlap arguments."""

from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from math import comb, factorial, perm
from random import Random

rng = Random(788466)
cnt = Counter()


def moments(n):
    for l in range(1, n+1):
        for k in range(1, min(l, 4)+1):
            y1 = y2 = diag = 0
            x = rng.sample(range(n), l)
            den = perm(n, l)
            for y in permutations(range(n), l):
                h = Counter((b-a) % n for a, b in zip(x, y))
                v = [comb(t, k) for t in h.values()]
                tot = sum(v)
                y1 += tot
                y2 += tot*tot
                diag += sum(z*z for z in v)
            mean = Fraction(n*comb(l, k), perm(n, k))
            assert Fraction(y1, den) == mean
            assert Fraction(y2-diag, den) <= mean**2
            assert Fraction(diag, den) == n*sum(
                Fraction(perm(l, 2*k-r), perm(n, 2*k-r)*factorial(r)*factorial(k-r)**2)
                for r in range(k+1) if 2*k-r <= l)
            cnt["overlap laws"] += 1
            cnt["partial injections"] += den


def histograms(q, d):
    V = list(product(range(q), repeat=d))
    n = len(V)
    def maps(x, y):
        return [(a, tuple((v-a*u) % q for u, v in zip(x, y))) for a in range(1, q)]

    for _ in range(8):
        square = {}
        for s in V:
            for x, y in zip(V, rng.sample(V, n)):
                square.setdefault((x, y), s)
        for order in permutations(range(3)):
            triples = [(x, y, s) for (x,y), s in square.items()]
            data = [(e[order[0]], e[order[1]], e[order[2]]) for e in triples]
            P = Counter()
            C = Counter()
            pairs = Counter()
            threes = Counter()
            chart = {s: [maps(i, j) for i, j, u in data if u == s] for s in V}
            maxmass = 0
            for s, hits in chart.items():
                m = Counter(z for h in hits for z in h)
                maxmass += max(m.values(), default=0)
                for (a, b), t in m.items():
                    P[a] += perm(t, 2)
                    C[a] += perm(t, 3)
                for u, v in permutations(hits, 2):
                    shared = set(u).intersection(v)
                    assert len(shared) <= 1
                    for a, b in shared:
                        pairs[a] += 1
                for u, v, w in permutations(hits, 3):
                    for a, b in set(u).intersection(v, w):
                        threes[a] += 1
            assert pairs == +P and threes == +C, (pairs, P, threes, C)
            assert sum(C.values()) <= n*n*maxmass
            assert sum(P.values()) <= n**3
            assert all(C[a] <= n*P[a] for a in C)
            cnt["oriented histograms"] += 1


if __name__ == "__main__":
    for size in range(2, 8):
        moments(size)
    for parameters in [(2, 2), (3, 1), (3, 2), (5, 1), (7, 1), (11, 1)]:
        histograms(*parameters)
    for key, value in sorted(cnt.items()):
        print(f"{key}: {value}")
