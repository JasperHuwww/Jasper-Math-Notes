"""Exact finite checks of the local limited-independence atom manuscript."""
from fractions import Fraction as F
from itertools import combinations
from math import comb, prod


def extended_choose(n, j):
    return comb(n, j) if n >= 0 else (-1)**j * comb(-n+j-1, j)


def H(m, j, y):
    return sum(extended_choose(y, a) * extended_choose(m-y, j-a) * (-1)**(j-a)
               for a in range(j+1))


def check(m, t):
    a, e = divmod(t, 2)
    M = m-e
    K = sum(comb(M, j) for j in range(a+1))
    w = [F(comb(m, i), 2**m) for i in range(m+1)]
    for j in range(a+1):
        for y in range(M+1):
            assert H(M, j, y-1) - H(M, j, y) == 2*sum(
                (-1)**d * H(M, j-d, y) for d in range(1, j+1))
    upper = [F(x, m)**e * F(sum(H(M, j, x-e) for j in range(a+1)), K)**2
             for x in range(m+1)]
    assert upper[m] == 1 and min(upper) >= 0
    assert sum(p*q for p, q in zip(upper, w)) == F(1, (2**e)*K)
    optimum = F(1)
    for zeros in combinations(range(m), t):
        values = [prod((F(x-z, m-z) for z in zeros), start=F(1)) for x in range(m+1)]
        if min(values) < 0:
            continue
        if e:
            assert zeros[0] == 0
        assert all(b == c+1 for b, c in zip(zeros[e+1::2], zeros[e::2]))
        optimum = min(optimum, sum(p*q for p, q in zip(values, w)))
    ratio = (2**e)*K*optimum
    assert 0 < ratio <= 1
    # Lower bound in (1), squared after moving nonnegative terms.
    assert (1-ratio)**2 * (M-a+1) <= (3-ratio)**2 * a


def main():
    if not __debug__:
        raise RuntimeError("Run without -O so assertions are active")
    cases = 0
    for m in range(1, 11):
        for t in range(m):
            check(m, t)
            cases += 1
    for m, t in [(21, 2), (25, 3), (30, 2), (31, 3)]:
        check(m, t)
        cases += 1
    print("extreme LP, adjacent roots, shift and atom cases:", cases)


if __name__ == "__main__":
    main()
