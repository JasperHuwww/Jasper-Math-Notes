"""Exact integer checks of occupied-diagonal §9 on nonflat spectra.

A sign matrix is built from rows of a Walsh matrix, with multiplicities.
Each group with multiplicity m gives one squared singular value n*m.
This tests both orientations, including the case of ties at the cutoff.
"""
from collections import Counter
from random import Random


def transpose(mat):
    return [list(row) for row in zip(*mat)]


def check(g, low, threshold, pairs, stats):
    n = len(g)
    high = [[u-v for u, v in zip(row, lrow)] for row, lrow in zip(g, low)]
    for mat in (low, high):
        assert all(sum(x*x for x in row) <= n for row in mat + transpose(mat))
    for c in range(n):
        low_sum = 0
        for a in range(n):
            def value(mat):
                return sum(mat[a][z]*g[p][c] for p, z in pairs)
            q = value(low)
            h = value(high)
            assert q+h == value(g)
            low_sum += q*q
            assert h*h <= n*sum(x*x for x in high[a])
            stats['entry checks'] += 1
        assert low_sum <= threshold*n*n
        stats['low square bounds'] += 1


rng = Random(1157179)
stats = Counter()
for n in (4, 8, 16, 32):
    for _ in range(10):
        labels = [rng.randrange(n//2) for _ in range(n)]
        mult = Counter(labels)
        g = [[(-1)**bin(i & j).count('1') for j in range(n)] for i in labels]
        pairs = [(p, z) for p, z in enumerate(rng.sample(range(n), n)) if rng.random() < .72]
        for threshold in (1, 2, 4):
            low = [row if mult[i] <= threshold else [0]*n for i, row in zip(labels, g)]
            check(g, low, threshold, pairs, stats)
            check(transpose(g), transpose(low), threshold, pairs, stats)
            assert sum(x for x in mult.values() if x > threshold)*threshold <= sum(
                x*x for x in mult.values())
print(dict(stats))

