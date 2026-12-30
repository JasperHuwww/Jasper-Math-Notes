"""Exact low-dimensional checks for horizontal-rings. No numerical spectra."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd


def ring_tests(p, exponent):
    n = p**exponent
    rows = list(product(range(n), repeat=2))
    layers = Counter()
    chars = 0
    for a in range(n):
        rad = [(x,y) for x,y in rows if a*x % n == 0 and a*y % n == 0]
        order = n//gcd(a,n)
        layers[order] += 1
        assert n*n == len(rad)*order**2
        if order == p:
            assert a % (n//p) == 0
        # The character sum for A^2 at row difference (x,y) averages a
        # uniform subgroup of residues. It vanishes unless that subgroup is zero.
        for x,y in rows:
            step = gcd(n,a*x,a*y)
            hits = Counter(a*(x*t-y*s) % n for s,t in rows)
            assert hits == {z: n*step for z in range(0,n,step)}
            assert (step == n) == ((x,y) in rad)
            chars += 1
    print("modulus", n, "radical tests", chars, "inverse magnitudes", dict(layers))


def projection_test():
    p,n = 3,9
    rows = list(product(range(n), repeat=2))
    def mark(i,j,z):
        return int((i == j == 0) == (4*z<n or 4*z>3*n))

    cnt = Counter((i%p,j%p,z%p) for i,j,z in product(range(n),repeat=3)
                  if mark(i,j,z))
    full = reduced = 0
    for i,j,z,s,t in product(range(n),repeat=5):
        w = (z+i*t-j*s) % n
        full += mark(i,j,z)*mark(s,t,w)
        reduced += cnt[i%p,j%p,z%p]*cnt[s%p,t%p,w%p]
    before = Fraction(full,n**5)
    after = Fraction(reduced,n**5*(n//p)**6)
    assert before == Fraction(1261,6561) and after == Fraction(11827,59049)
    assert before < after
    print("mean",Fraction(sum(cnt.values()),n**3),"walk",before,"projected walk",after)

    # In dimension two, take the line cutting out first coordinate zero.
    P = [(i,j) for i,j in rows if i%p == 0]
    for a,b in product(range(n), repeat=2):
        law = Counter(((a*x+b*u)%n,(a*y+b*v)%n) for x,y in P for u,v in P)
        if a % p or b % p:
            assert law == {z:len(P) for z in P}
        else:
            assert len(law)<len(P)
    fibres = 0
    for x,y in P:
        for i,j,z in product(range(p),repeat=3):
            values = Counter(((s+x)%n,(t+y)%n,(w+s*y-t*x)%n)
                             for s,t,w in product(range(i,n,p),range(j,n,p),range(z,n,p)))
            assert len(values)==(n//p)**3
            assert all((u%p,v%p,b%p)==(i,(j+y)%p,(z+i*y-j*x)%p)
                       for u,v,b in values)
            fibres += 1
    print("hyperplane step laws",n**2,"translated reduced fibres",fibres)


if __name__ == "__main__":
    for p,l in [(3,2),(5,2),(3,3)]:
        ring_tests(p,l)
    projection_test()
