"""Arithmetic checks for the density slope and the omitted factors."""
from fractions import Fraction
from itertools import product, combinations
from math import isqrt, prod


def check_constants():
    primes = [p for p in range(2, 501)
              if all(p%d != 0 for d in range(2, isqrt(p)+1))]
    a = prod(1-Fraction(1,p*(p-1)) for p in primes) * Fraction(997,998)
    q = Fraction(18553191,10000000)
    assert a > Fraction(3736,10000)
    assert q * Fraction(3736,10000) > Fraction(693147181,10**9)
    assert (2+q)**508 < 2**989
    assert Fraction(508,989)>Fraction(19,37)>Fraction(20,39)
    print("prefix primes, margin over 0.3736",len(primes),float(a-Fraction(3736,10000)))


def check_caps():
    n = 0
    for ds in product([1,2,3,7,16,19,64],repeat=4):
        for t in range(8):
            c = prod(min(1<<t,d) for d in ds)
            assert 1 <= c <= prod(ds)
            if c < 1<<t:
                assert c == prod(ds)
            for j in range(len(ds)+1):
                for skipped in combinations(range(len(ds)), j):
                    f = prod(d for i,d in enumerate(ds) if i not in skipped)
                    assert c <= f << (t*j)
                    n += 1
    print("ordered cap and omission comparisons",n)


if __name__ == "__main__":
    check_constants()
    check_caps()
