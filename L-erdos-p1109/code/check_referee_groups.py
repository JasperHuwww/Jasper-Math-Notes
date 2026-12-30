"""Exact finite checks for referee-growing-groups.md, sections 2 and 3.

No sampling or asymptotic inference. The test stresses overlapping total-
degree constraints, empty groups and degree exceeding a count grid's size.
"""

from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import comb, factorial, floor, isqrt, prod


def weights(grid, x):
    return {a: prod(((x-b)/(a-b) for b in grid if b != a), start=F(1)) for a in grid}


@lru_cache(maxsize=None)
def local_rule(n, j, v):
    assert 0 <= j <= n
    x = v * n
    if 1000 * (j + 1) >= n:
        lo = min(floor(x), n - j)
        return weights(range(lo, lo + j + 1), x)
    d = isqrt(n // (j + 1))
    out = {}
    for r in range(d):
        grid = [floor(x) + r + h * d for h in range(j + 1)]
        for a, w in weights(grid, x).items():
            assert 0 <= a <= n and a not in out
            assert (a - x)**2 <= n * (j + 1)
            assert abs(w) * factorial(j) <= (j+1)**j * 2**j
            out[a] = w / d
    assert len(out) == d * (j + 1)
    return out


@lru_cache(maxsize=None)
def moment(n, j, v, e):
    if j < 0:
        return F(0)
    return sum(a**e * w for a, w in local_rule(n, j, v).items())


def tuples(sizes, t):
    for js in product(*(range(min(t, n)+1) for n in sizes)):
        if sum(js) <= t:
            yield js


def check_tensor(sizes, t):
    nodes = ([F(3, 5)] if t == 0 else
             [F(11, 20) + F(a, 10*t) for a in range(t+1)])
    endpoint = weights(nodes, F(1))
    indices = list(tuples(sizes, t))
    assert len(indices) <= comb(t + len(sizes), t)
    count = 0
    for exponents in tuples([t] * len(sizes), t):
        at_one = F(0)
        for v in nodes:
            # Full-grid interpolation equals evaluation after grid reduction.
            full = prod(moment(n, n, v, e) for n, e in zip(sizes, exponents))
            sparse = sum(prod(moment(n, j, v, e) - moment(n, j-1, v, e)
                              for n, j, e in zip(sizes, js, exponents))
                         for js in indices)
            assert sparse == full
            at_one += endpoint[v] * sparse
        assert at_one == prod(n**e for n, e in zip(sizes, exponents))
        count += 1
    return count


def main():
    if not __debug__:
        raise RuntimeError("Run without -O so assertions are active")
    local = 0
    for j in (0, 1, 2, 6):
        for v in (F(11, 20), F(3, 5), F(13, 20)):
            for n in (1000*(j+1), 1000*(j+1)+1, 77777):
                for e in range(j+1):
                    assert moment(n, j, v, e) == (n*v)**e
                    local += 1
    tensor = sum(check_tensor(sizes, t)
                 for sizes in ([], [1], [1, 2], [3, 4], [2, 3, 7], [1, 2, 2, 3])
                 for t in (0, 1, 2, 4, 6))
    print("local monomial checks / sparse tensor and endpoint checks:", local, tensor)


if __name__ == "__main__":
    main()
