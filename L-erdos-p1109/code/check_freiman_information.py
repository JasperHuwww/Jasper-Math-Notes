"""Finite regression tests for the entropy, lift and tensor notes.

Only the finite formulas are tested. The synthetic coupling below has
exact common marginals but is not assumed to be a maximizing law.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import exp, gcd, isqrt, log, prod, sqrt


def entropy(prob):
    return sum(-float(t)*log(t) for t in prob if t)


def information():
    n = 0
    # Probability proportional to the product of four positive weights
    # on an equation in a finite cyclic group, with matched marginals
    # by translation symmetry for constant weights on the group.
    for q in range(2, 13):
        for beta in (F(1, 200), F(1, 40), F(1, 10)):
            mu = F(1, q)
            law = {x + ((x[0]+x[1]-x[2]) % q,): mu**3
                   for x in product(range(q), repeat=3)}
            assert all(Counter(t[i] for t in law) == Counter({j:q*q for j in range(q)})
                       for i in range(4))
            c = q**float(beta)
            d = 3*log(q)-entropy(law.values())
            assert abs(d-(float(beta)*log(q)-log(c))) < 1e-10
            n += 1
    # Nontrivial real additive equations. Product-binomial coupling,
    # uniform on the six bit patterns per coordinate with equal side sums.
    patterns = [t for t in product((0, 1), repeat=4) if sum(t[:2]) == sum(t[2:])]
    assert len(patterns) == 6
    for d in range(1, 7):
        total = 6**d
        counts = Counter(tuple(sum(col) for col in zip(*seq))
                         for seq in product(patterns, repeat=d))
        marg = [Counter() for _ in range(4)]
        pair = Counter()
        for row, w in counts.items():
            for i, t in enumerate(row):
                marg[i][t] += w
            pair[row[:2]] += w
        assert all(m == marg[0] for m in marg)
        mu = {x:F(w, total) for x, w in marg[0].items()}
        h = entropy(mu.values())
        kl = 3*h-entropy(F(w, total) for w in counts.values())
        kl2 = sum(w/total*log(F(w, total)/(mu[a]*mu[b]))
                  for (a, b), w in pair.items())
        kl3 = sum(w/total*log(F(w, pair[a,b])/mu[c])
                  for (a, b, c, _), w in counts.items())
        assert abs(kl-kl2-kl3) < 1e-11
        gain = F(0)
        dual = 0.
        for row, w in counts.items():
            a, b, c, z = (F(2*x-d) for x in row)
            assert a+b == c+z
            for pred, val in ((-a/3, b), ((a+b)/2, c)):
                logmgf = log(sum(float(v)*exp(pred*(2*x-d)/d) for x, v in mu.items()))
                assert logmgf <= pred**2/(2*d)+1e-12
                dual += w/total*(float(pred*val/d)-logmgf)
                gain += F(w, total)*(pred*val-pred**2/2)/d
        assert gain == F(2,9)
        assert kl+1e-11 >= dual >= float(gain)-1e-11
        n += 1
    return n


def constants():
    c = log(3*sqrt(3)/4)
    d = 18*c/11*exp(c/(3*log(3)))
    assert .46348094 < d < .46348095 and 2*d < .926962
    assert .59984458 < d+3/22 < .59984459
    for ell in (10, 30, 100, 300, 1000, 3000):
        beta = c/(2*ell)
        delta = (1+beta)/(3-beta)
        assert (5/12)**1.05/delta > 1 and 3*(1/6)**1.05/delta > 1
        logdim = ell-log(ell)+log(d)
        j = int((.5*logdim+2*log(logdim))/log(1/delta))+1
        assert (3*delta)**j > exp(2*beta*logdim/(3*log(3)))
        assert j*log(3*delta)-c/(3*log(3)) < 3*log(ell)/ell
    return 6


def sf(x):
    return all(x % (i*i) for i in range(2, isqrt(x)+1))


def lifts():
    b = [1,37,73,109]
    assert all(sf(x+y) for x,y in product(b, repeat=2))
    assert len({x % 4 for x in b}) == 1
    assert len({x % 25 % 4 for x in b}) == 3
    assert not all(sf(x % 25 + y % 25) for x,y in product(b, repeat=2))
    for p in (5,7):
        q = p*p
        u = pow(36, -1, q)
        assert [((x-1)*u+q//2) % q-q//2 for x in b] == list(range(4))
    n = 0
    for x,y,z,t in product(b, repeat=4):
        assert ((x+y-z-t) % 25 == 0) == (x+y == z+t)
        n += 1
    # Nontrivial two-dimensional example. The extra primes give
    # nonbasis lifts that are exact linear combinations on the grid.
    primes = (5,7,11,13)
    forms = ((1,0),(0,1),(1,1),(2,-1))
    q = prod(p*p for p in primes)
    qp = 25*49
    coeff = [q//(p*p)*pow(q//(p*p), -1, p*p) for p in primes]
    grid = list(product(range(-1,2), repeat=2))
    points = {}
    for i,j in grid:
        values = [i*a+j*b for a,b in forms]
        x = sum(c*t for c,t in zip(coeff,values)) % q
        assert all(4*abs(y) < p*p and (x-y) % (p*p) == 0
                   for y,p in zip(values,primes))
        points[i,j] = sum(c*t for c,t in zip(coeff,values))
    for a,b,c,d in product(grid, repeat=4):
        diff = points[a]+points[b]-points[c]-points[d]
        assert (diff % qp == 0) == (diff == 0)
        n += 1
    return n


def det(a):
    if len(a) == 1:
        return a[0][0]
    return sum((-1)**i*t*det([row[:i]+row[i+1:] for row in a[1:]])
               for i,t in enumerate(a[0]) if t)


def tensor():
    primes = (5,7,11,13,17,19)
    q = prod(p*p for p in primes)
    x = (1,0,q)
    ys = [(1,p*p,0) for p in primes]
    n = 0
    for k in (1,2,3):
        slots = list(combinations_with_replacement(range(3), k))
        def power(v):
            return [prod(v[i] for i in slot) for slot in slots]
        # Vandermonde rank k+1. Prime factors outside a chosen basis
        # are required in all minors of the augmented matrix as well.
        for p,y in zip(primes,ys):
            assert all((u-v) % (p*p) == 0 for u,v in zip(power(x),power(y)))
        for basis in combinations(ys, k+1):
            mat = list(zip(*(power(v) for v in (x,)+basis)))
            g = 0
            for rows in combinations(mat, k+2):
                m = det(list(rows))
                assert m % q == 0
                g = gcd(g,m)
                n += 1
            assert g != 0
    return n


if __name__ == "__main__":
    print("information cases", information())
    print("constant checks", constants())
    print("lift comparisons", lifts())
    print("tensor minors", tensor())
