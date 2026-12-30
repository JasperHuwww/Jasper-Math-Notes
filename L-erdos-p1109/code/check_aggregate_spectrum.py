"""Finite integer and rational checks for aggregate-spectrum.md and the research plan."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from random import Random


def verify(A, p):
    # Exponent histograms check both Fourier identities at every numerator at once.
    m = p*p
    sums = Counter(a+b for a, b in product(A, repeat=2))
    diffs = Counter(a-b for a, b in product(A, repeat=2))
    assert all(s % m for s in sums)
    assert m*sum(c for s, c in sums.items() if not s % m)-len(A)**2 == -len(A)**2
    plus, minus = Counter(), Counter()
    for h in diffs:
        B = [x for x in A if x+h in A]
        assert len(B) == diffs[h]
        for x, y in product(B, repeat=2):
            assert all((x+y+j*h) % m for j in range(3))
            plus[x+y+h] += 1
            minus[x-y] += 1
    assert plus == Counter({s: c*c for s, c in sums.items()})
    assert minus == Counter({d: c*c for d, c in diffs.items()})
    assert sum(plus.values()) == sum(minus.values())


def budgets():
    for denom in range(101, 501):
        u = F(1, denom)
        v = u/10
        b = F(15, 4)-u
        assert (1-v)/b-F(4, 15) == u/(6*b) > 0
        assert 4*(4-b)-6*u == 1-2*u
        assert 4*F(1, 4)+4*u-3*v/2-4*u < 1
        assert -1+v+4-8*u == 3-8*u+v
        # Check the second prime scale in its smaller valid range.
        t = u/100
        u2 = 76*t/(1+20*t)
        assert 0 < u2 < F(1, 100)
        assert (F(15, 4)-u2)*(1+20*t) == F(15, 4)-t
        assert (1+20*t)*(1-u2/10) == 1+F(62, 5)*t > 1-t/10+10*t
    for j in range(1, 101):
        s = F(j, 100)
        k = s/6
        assert 3*k < min(1, s)
        assert 1-s+2*k < 1-2*k and 1-s+4*k < 1-k


if __name__ == "__main__":
    rng = Random(1109)
    for p in (3, 5, 7, 11, 13):
        for trial in range(50):
            signs = {j if rng.randrange(2) else p*p-j for j in range(1, (p*p+1)//2)}
            A = {i for i in range(1, 55) if i % (p*p) in signs and rng.randrange(5)}
            assert A
            verify(A, p)
    budgets()
    print("250 prime-square examples, 400 exponent and 100 concentration budgets passed")

