"""Arithmetic checks for the variable dyadic jump obstruction."""
from math import lcm,isqrt
from pathlib import Path
import re


def prime(n):
    return n >= 2 and all(n%d for d in range(2,isqrt(n)+1))


def order(p):
    t = 1
    for j in range(1,p):
        t = 2*t%p
        if t == 1:
            return j


def passes(t,l,z,p):
    r = ((2 << z)*(1+(1 << l)*t)-2)%p
    return all((1+(1<<j)*v)%p for v in (t,r) for j in range(l+1))


def main():
    source = Path(__file__).with_name('OrbitJumpExponent.lean').read_text()
    primes = list(map(int,re.search(r'def largeSet : List ℕ := \[([0-9,]+)\]',source).group(1).split(',')))
    M = int(re.search(r'def largePeriod : ℕ := (\d+)',source).group(1))
    assert all(prime(p) and p<=467 and order(p)==p-1 for p in primes)
    assert lcm(*(p-1 for p in primes)) == M
    print(len(primes),"primes, period and last index",M,(M-2)//4)
    for l in range(8,17):
        ps=[p for p in range(2,2*l+3) if prime(p)]
        found = [z for z in range(1,4*l+2)
                 if all(any(passes(t,l,z,p) for t in range(p)) for p in ps)]
        assert found == ([20] if l == 8 else [])
    assert all(passes(504240,8,20,p) for p in range(2,19) if prime(p))
    print("l=8 gives z=20 only, no survivors at 9 through 16")
    for lo,hi,bases in [(17,26,[11,13,19]),(27,50,[11,19,29]),
                         (51,464,[11,19,29,53]),(465,(M-2)//4,primes)]:
        assert all(p<=lo+2 and prime(p) and order(p)==p-1 for p in bases)
        assert 4*hi+1 < lcm(*(p-1 for p in bases))
    print("finite interval coverage checked")


if __name__ == "__main__":
    main()
