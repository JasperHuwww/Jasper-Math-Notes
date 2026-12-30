"""Finite integer checks of short-extensions §7 and of the real rounding kernel."""
from collections import Counter
from itertools import product
from math import asin, asinh, factorial, sin
from random import Random

from check_codex_pivots import partial_latin


def test(n, e, counts):
    v = range(n)
    xy, xz, yz = ({(row[i], row[j]) for row in e}
                  for i, j in [(0, 1), (0, 2), (1, 2)])
    f = [[2 * int((x, y) in xy) - 1 for y in v] for x in v]
    B = max(sum(abs(sum(a * b for a, b in zip(row, signs))) for row in f)
            for signs in product([-1, 1], repeat=n))
    assert 3 * B * B >= n ** 3
    T = sum((x, z) in xz and (y, z) in yz for x, y in xy for z in v)
    degree = [[sum(row[i] == j for row in e) for j in v] for i in range(3)]
    D = [sum(a * a for a in axis) for axis in degree]
    for i in [0, 1]:
        assert sum(abs(2 * a - n) for a in degree[i]) <= B
        assert abs(4 * D[i] - n ** 3) <= 3 * n * B
    assert 4 * D[2] >= n ** 3 - 2 * n * B
    assert abs(2 * T - D[2]) <= n * B
    for i in range(3):
        assert 4 * (D[i] - 2 * T) <= 9 * n * B
    counts['partial squares'] += 1
    counts['positive excesses'] += sum(x > 2 * T for x in D)
    counts['degree comparisons'] += 3


def main():
    counts = Counter()
    for n in range(1, 4):
        for e in partial_latin(n):
            test(n, e, counts)
    rng = Random(501935)
    for n in range(4, 12):
        for trial in range(12):
            a, b = rng.sample(range(n), n), rng.sample(range(n), n)
            e = [(x, y, (a[x] + b[y]) % n) for x, y in product(range(n), repeat=2)
                 if rng.randrange(12) <= trial]
            test(n, e, counts)
    c = asinh(1)
    weights = [c ** k / factorial(k) for k in range(1, 32, 2)]
    assert abs(sum(weights) - 1) < 1e-14
    for j in range(-1000, 1001):
        x = j / 1000
        z = sum((-1) ** i * x ** (2 * i + 1) * a for i, a in enumerate(weights))
        assert abs(z - sin(c * x)) < 1e-14 and abs(asin(z) - c * x) < 1e-14
        counts['rounding kernel values'] += 1
    print(dict(counts))


if __name__ == '__main__':
    main()
