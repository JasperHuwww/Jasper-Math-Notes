"""Integer/rational checks of binary-inverse.md and projective-gap.md."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from random import Random

rng = Random(10772861)


def chi(k, x):
    return (-1)**bin(k & x).count("1")


def mul(x, y):
    return x if x == y else x ^ y


def one(b):
    P = range(1, b+1)
    for x, y in product(P, repeat=2):
        law = Counter((mul(x, z), mul(y, z)) for z in P)
        if x == y:
            assert law == {(u, u): 1 for u in P}
        else:
            s = x ^ y
            target = Counter((u, u ^ s) for u in P if u not in (x, s))
            target.update([(x, s), (s, y)])
            assert law == target
    for s in P:
        pdp = Counter()
        for x in P:
            if x != s:
                pdp.update([x ^ s, x])
        assert pdp == {u: 2 for u in P if u != s}
    assert F(b-1, b)-F(1, b)-F(2, b*(b-1)) == 1-F(2, b-1)
    a = 1-F(1, 2*b)
    assert 1-F(2, b-1)+F(3, 2*b) <= a and F(3, b)+F(8, 3*b) <= a
    assert (a-1+F(2, b-1))*(a-F(3, b)) >= F(4, b*b)
    # Fourier law by direct finite averaging. Distinct indices give
    # zero in the full group. Restriction plus diagonal costs at most 6/b.
    K = range(b+1) if b <= 7 else range(8)
    for i, j, k in product(K, repeat=3):
        value = sum(chi(i, x)*chi(j, y)*chi(k, mul(x, y)) for x, y in product(P, repeat=2))
        if i == j == k:
            assert value == (b*b-b-1 if i else b*b)
        else:
            assert abs(value) <= 6*b
    return b*b, len(K)**3


def centred(a, b):
    f = [[rng.randrange(-9, 10) for _ in range(b)] for _ in range(a)]
    rows = list(map(sum, f))
    cols = list(map(sum, zip(*f)))
    return [[a*b*f[i][j]-a*rows[i]-b*cols[j]+sum(rows)
             for j in range(b)] for i in range(a)]


def contraction(a, b):
    f = centred(a, b)
    assert not any(map(sum, f)) and not any(map(sum, zip(*f)))
    norm = sum(x*x for r in f for x in r)
    for g in (f, list(zip(*f))):
        m, n = len(g), len(g[0])
        energy = 0
        both = Counter()
        for j, k in product(range(n), repeat=2):
            diag = sum(r[j]*r[k] for r in g)
            off = sum(g[x][j]*g[y][k] for x, y in product(range(m), repeat=2) if x != y)
            assert off == -diag
            energy += diag*diag
            both[True, j == k] += diag
            both[False, j == k] += off
        assert energy <= norm*norm
        assert both == {(i, j): norm*(1 if i == j else -1)
                        for i, j in product((False, True), repeat=2)}
    # Projection given sum on *two* tail coordinates. A common prefix
    # is not imposed. Integer correlations on the full group test Parseval.
    N = (a+1)*(b+1)
    A = [x*(b+1)+y for x in range(1, a+1) for y in range(1, b+1)]
    h = [dict(zip(A, sum(F0, []))) for F0 in (f, centred(a, b), centred(a, b))]
    sums = Counter(x ^ y for x, y in product(A, repeat=2))
    E = [0]*N
    for g in h:
        for i in range(N):
            coeff = sum(g[x]*chi(i, x) for x in A)
            if not (i % (b+1)) or not (i // (b+1)):
                assert coeff == 0
            E[i] += coeff*coeff
    left = 0
    for t in range(N):
        w = (a if t <= b else a-1)*(b if t % (b+1) == 0 else b-1)
        assert sums[t] == w
        for g, k in product(h, repeat=2):
            left += sum(g[x]*k.get(x ^ t, 0) for x in A)**2
    assert N*left == sum(e*e for e in E)


def boolean_tests(m):
    # All positive-support pairs, tested by all s in the first support.
    # B = s+C for all such s and equal nonzero sizes.
    H = range(m)
    good = 0
    for mask in range(1, 1 << m):
        C = {x for x in H if mask >> x & 1}
        if len(C)*3 < m:
            continue
        translates = Counter(tuple(sorted(c ^ x for c in C)) for x in H)
        for B, count in translates.items():
            if count >= len(C):
                assert len(B) == len(C) and len(C) in (m, m//2)
                good += 1
    # Independent random subspace jumps mixed with a no-jump atom.
    for _ in range(32):
        law = [F(i == 0) for i in H]
        freq = [F(1)]*m
        for _ in range(6):
            a, b = rng.randrange(m), rng.randrange(m)
            U = {0, a, b, a ^ b}
            p = F(rng.randrange(1, 9), 9)
            law = [p*law[x]+(1-p)*sum(law[x ^ y] for y in U)/len(U) for x in H]
            for i in H:
                if chi(i, a)*chi(i, b) != 1 or chi(i, a) != 1:
                    freq[i] *= p
        for i in H:
            assert freq[i] == sum(chi(i, x)*law[x] for x in H)
        for x in H:
            assert (law[x] > 0) == all(chi(i, x) == 1 for i in H if freq[i] == 1)
    return good


if __name__ == "__main__":
    print("local pairs and Fourier tests", [one(n) for n in (7, 15, 31)])
    for a, b in ((7, 7), (15, 7), (7, 15)):
        for _ in range(12):
            contraction(a, b)
    print("centred tests", 36)
    print("admissible support pairs", [boolean_tests(m) for m in (1, 2, 4, 8, 16)])
    for d in range(1, 100):
        for i in range(d+1):
            for j in range(d+1-i):
                k = d-i-j
                assert (i*j == j*k == k*i) == (i == j == k or d in (i, j, k))
    print("finite tag tests through denominator 99 passed")
