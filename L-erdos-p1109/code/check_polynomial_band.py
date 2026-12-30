"""Finite verification of the graph and lifting counts. No asymptotic tests."""
from collections import Counter
from math import gcd, isqrt
from random import Random


def primes(y):
    return [p for p in range(3, y+1, 2) if all(p%d for d in range(2, isqrt(p)+1))]


def split(p, a):
    h = next(t for t in range(1, p*p) if t*t % (p*p) == 2)
    assert a % p
    field = [(x,y) for x in range(p) for y in range(p) if (x*x+h*x*y+y*y-2*a)%p == 0]
    assert len(field) in (p-1, p+1)
    good = [(x,y) for x,y in field if x*y*(2*x+h*y)*(2*y+h*x)%p]
    assert len(good) >= p-9
    m = p*p
    edges = []
    for x,y in good:
        for i in range(p):
            xx = x+i*p
            err = (xx*xx+h*xx*y+y*y-2*a)//p
            yy = y+p*((-err*pow(2*y+h*xx, -1, p))%p)
            assert (xx*xx+h*xx*yy+yy*yy-2*a)%m == 0
            assert ((2*a-xx*xx-yy*yy)**2-2*xx*xx*yy*yy)%m == 0
            edges.append((xx,yy))
    assert len(set(edges)) == len(good)*p
    assert max(Counter(x for x,y in edges).values(), default=0) <= 2
    assert max(Counter(y for x,y in edges).values(), default=0) <= 2


def check(p, f):
    d = len(f)-1
    D = d & -d
    assert p % (2*D) == 1
    assert any((pow(x,d,p)+1)%p == 0 for x in range(1,p))
    m = p*p
    def val(x):
        return sum(c*x**i for i,c in enumerate(f)) % m
    def deriv(x):
        return sum(i*c*x**(i-1) for i,c in enumerate(f) if i) % p
    field = Counter(val(x)%p for x in range(p) if deriv(x))
    full = Counter(val(x) for x in range(m) if deriv(x))
    assert max(full.values()) <= d
    pts = sum(c*field[-v%p] for v,c in field.items())
    edges = sum(c*full[-v%m] for v,c in full.items())
    assert edges == p*pts
    # Weil lower estimate after the deletions used in the proof.
    assert pts >= p+1-(d-1)*(d-2)*p**0.5-d-2*d*(d-1)
    missing = full[0]+sum(min(full[v],full[-v%m]) for v in full if 0 < v < m-v)
    assert 2*d*missing >= edges
    return edges


if __name__ == "__main__":
    rng = Random(1109290)
    pairs = tested = edges = 0
    for p in primes(113):
        if p%8 in (1,7):
            for a in range(1,min(11,p)):
                split(p,a)
                pairs += 1
        for d in range(1,9):
            if p <= 2*d or p%(2*(d & -d)) != 1:
                continue
            for _ in range(4):
                f = [rng.randrange(p*p) for i in range(d)]+[rng.randint(1,p-1)]
                edges += check(p, f)
                tested += 1
    print(pairs, "split conics and", tested, "varying polynomials passed,", edges, "nonsingular lifted edges")

