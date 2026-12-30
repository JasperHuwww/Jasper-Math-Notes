"""Exact checks for binary-factors.md sections 7 to 9."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product, permutations
from math import prod
from random import Random
from check_cyclic_subsquares import binary, rectangles, divisions, slots

stats = Counter()
rng = Random(1157775)


def coupling(n):
    t = binary(n)
    g = range(n)
    inv = divisions(t)[0]
    blocks = {tuple(sorted((x, y, t[x][y]))) for x, y in product(g, repeat=2) if x != y}
    positions = [Counter() for _ in range(4)]
    for L in blocks:
        cells = list(permutations(L, 2))
        actual, expected = Counter(), Counter()
        for r in rectangles(t, inv, L, L):
            z = slots(r)
            x, u, y, v = r
            if x == u and x != y:
                backgrounds = [(x, y)]*6
                mass = (n-1)*(n-2)
            else:
                backgrounds = cells
                mass = 2 if x == u else n-1
            for b in backgrounds:
                changed = tuple((i, j) if i == j else b for i, j in z)
                actual[changed] += mass
                for pos in range(4):
                    positions[pos][z[pos], changed[pos]] += mass
                stats['backgrounds'] += 1
        for r, s in cells:
            for b in cells:
                dr, ds = (r, r), (s, s)
                expected[dr, dr, dr, dr] += 1
                expected[b, b, b, b] += (n-1)*(n-2)
                expected[dr, b, b, ds] += n-1
                expected[b, dr, b, b] += n-1
                expected[b, b, dr, b] += n-1
        assert actual == expected and sum(actual.values()) == 36*n*n
        stats['blocks'] += 1
    for table in positions:
        denom = sum(table.values())//n**2
        for x, y in product(g, repeat=2):
            p = (x, y)
            if x == y:
                assert table[p, p] == denom
            else:
                for q in permutations((x, y, t[x][y]), 2):
                    predicted = Q(1, 3*n)+(p == q)*(1-Q(2, n))
                    assert Q(table[p, q], denom) == predicted
                    stats['slot_checks'] += 1
        assert sum(table.values()) == denom*n**2


def mask_test(sizes):
    r = len(sizes)
    all_masks = range(2**r)
    law = Counter()
    marginal = Counter()
    for word in product(range(4), repeat=r):
        A, C, D = tuple(sum(1 << i for i in range(r) if word[i] == j)
                        for j in (1, 2, 3))
        mass = prod(1 if j else sizes[i]-2 for i, j in enumerate(word))
        law[A, C, D] += mass
        marginal[A] += mass
    den = prod(n+1 for n in sizes)
    assert sum(law.values()) == den
    for n in sizes:
        p = Q(1, n+1)
        for k in (1, 2):
            v = (1-k*p)*(p/(1-k*p)-p)**2+k*p*p*p
            assert v/(p*(1-p)) == (Q(2, n*(n-1)) if k == 2 else Q(1, n*n))
    b = min(sizes)
    for k in range(64):
        f = [rng.randrange(10) < 8 for _ in all_masks]
        fs = [rng.randrange(10) < 8 for _ in all_masks]
        g = [a*v for a, v in zip(f, fs)]
        rho = Q(sum(marginal[i]*g[i] for i in all_masks), den)
        pair = triple = mixed = 0
        for (a, c, d), v in law.items():
            pair += g[c]*g[d]*v
            triple += g[a]*g[c]*g[d]*v
            mixed += g[a]*f[c]*f[d]*v
        assert mixed >= triple
        assert abs(Q(pair, den)-rho*rho) <= Q(1, 4*b)
        assert 16*(Q(triple, den)-rho*Q(pair, den))**2 <= Q(2, b*(b-1))
        stats['mask_tests'] += 1
        stats['mask_atoms'] += len(law)


if __name__ == '__main__':
    for size in (7, 15, 31):
        coupling(size)
    for sizes in [(7,), (7, 15), (15, 15, 31), (7, 7, 15, 31, 63), (31,)*6]:
        mask_test(sizes)
    print(dict(stats))
