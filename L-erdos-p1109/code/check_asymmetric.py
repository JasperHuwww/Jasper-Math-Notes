"""Exact finite checks for the local arithmetic and the polynomial constructions.

This script uses only the standard library. The examples do not test asymptotic
bounds. All probability and Fourier-transform checks here use rational numbers.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, gcd, isqrt, prod


def chi(x, p):
    s = pow(x, (p - 1) // 2, p)
    return -1 if s == p - 1 else s


def b(a, c, p):
    return F(chi(a-c, p) - chi(-a-c, p), 2)


def mean(values):
    values = list(values)
    return sum(values, F(0)) / len(values)


def calibration():
    counts = Counter()
    for p in (3, 5, 7, 11, 13, 17, 19, 23, 29):
        r = range(1, (p+1)//2)
        mat = [[b(a, c, p) for a in r] for c in range(p)]
        for c, e in product(range(p), repeat=2):
            inner = sum(x*y for x, y in zip(mat[c], mat[e]))
            assert 4*inner == p*((c == e) - chi(-1, p)*((c+e) % p == 0)) + chi(-1, p) - 1
            counts["shift_gram"] += 1
        for a, d in product(r, repeat=2):
            assert 2*sum(b(a, c, p)*b(d, c, p) for c in range(p)) == p*(a == d)
            counts["label_gram"] += 1
        for i, a in product(range(p), r):
            actual = mean(b(a, i-z*z, p) for z in range(p))
            assert 2*actual == (a == i) - ((a+i) % p == 0)
            counts["conic"] += 1
        half = pow(2, -1, p)
        for z in range(p):
            i = (1 + z*z)*half % p
            assert 2*chi(2, p)*b(i, half, p) == 1 - (z == 0) - chi(-z*z-2, p)
            counts["half_shift"] += 1
    return counts


def mask_check():
    bits = [(5, 1), (5, 2), (7, 1), (7, 2)]
    truth = list(product((-1, 1), repeat=len(bits)))
    def score(w):
        a, b1, c, d = w
        return (a+c+a*b1-c*d)**2 + (1+a)*(1+c)
    coef = {}
    for mask in product((0, 1), repeat=len(bits)):
        support = [bit for bit, on in zip(bits, mask) if on]
        coef[tuple(support)] = mean(score(w)*prod(v for v, on in zip(w, mask) if on) for w in truth)
    diagonal = sum(a * 2**len(S) *
                   mean(prod(b(r, 1-z*z, p) for p, r in S) for z in range(35))
                   for S, a in coef.items() if len(set(p for p, r in S)) == len(S))
    assert diagonal == mean(score(w) for w in truth if w[0] == w[2] == 1)
    count = 0
    for theta, lam in product([F(0), F(1, 3), F(1)], [F(0), F(1, 4), F(1, 2)]):
        direct = F(0)
        for z in range(35):
            biases = [lam*b(r, 1-z*z, p) for p, r in bits]
            for w in truth:
                prob = prod((1-theta)+theta*prod(1+w[k]*biases[k] for k in (j, j+1))
                            for j in (0, 2))/16
                direct += score(w)*prob/35
        expanded = sum(a*theta**len(set(p for p, r in S))*lam**len(S) *
                       mean(prod(b(r, 1-z*z, p) for p, r in S) for z in range(35))
                       for S, a in coef.items())
        assert direct == expanded
        count += 1
    return {"prime_masks": count, "diagonal_functional": 1}


def binomial_check():
    count = 0
    for d in range(1, 9):
        for a in range(1, d+1):
            for m, x in product([F(-1), F(-1, 3), F(0), F(1, 7), F(1)], repeat=2):
                terms = [comb(d, j)*x**j*(m-x)**(d-j) for j in range(d+1)]
                assert m**d - sum(terms[a:]) == sum(terms[:a])
                if x == 0:
                    assert sum(terms[a:]) == 0
                if x == m:
                    assert m**d == sum(terms[a:])
                count += 1
    return {"binomial_tail": count}


def squarefree_part(n):
    assert n != 0
    t = 1
    for j in range(2, isqrt(abs(n))+1):
        while n % (j*j) == 0:
            t *= j
            n //= j*j
    return n, t


def binary_checks():
    classes = defaultdict(list)
    for c, i in product(range(1, 140), repeat=2):
        if i == c:
            continue
        d, x = squarefree_part(c*c-i*i)
        g = gcd(i, x)
        assert c % g == 0
        u, v, h = i//g, x//g, (c//g)**2
        assert gcd(v, h) == 1
        root = u*pow(v, -1, h) % h
        assert (root**2+d) % h == 0
        classes[d, h, root].append((u, v))
    count = 0
    for (d, h, root), points in classes.items():
        u, v = points[0]
        seen = set()
        for a, z in set(points):
            w, rem = divmod(u*z-v*a, h)
            t, extra = divmod(u*a+d*v*z, h)
            assert rem == extra == 0 and t*t+d*w*w == 1 and (w, t) not in seen
            seen.add((w, t))
            count += 1
    return {"binary_solutions": count}


def patterns():
    count = 0
    words = list(product((-1, 1), repeat=4))
    def swap(w):
        return w[1], w[0], w[3], w[2]
    # Numerators in twelfths for a >= h >= 0 and |theta| <= 1.
    least = F(1)
    for s in range(-12, 13):
        for a in range(25):
            for h in range(a+1):
                if a+h > 12+s or a > 12-s:
                    continue
                density = {}
                for w in words:
                    x, y, z, t = w
                    density[w] = 12 + s*prod(w)+a*(x-y)//2+h*(z-t)//2
                assert min(density.values()) >= 0 and sum(density.values()) == 12*16
                mass = F(sum(min(density[w], density[swap(w)]) for w in words
                             if w != swap(w)), 12*16)
                assert mass == F(36-s-2*a-h, 48)
                least = min(least, mass)
                count += 1
    assert least == F(1, 6)
    special = {w: (1+w[0])*(1+prod(w)) for w in words}
    assert sum(special.values()) == 16
    assert all(not special[w]*special[swap(w)] for w in words if w != swap(w))
    # A two-element set can have opposite patterns without opposite residues.
    example = None
    for p in (7, 11, 13, 17, 19, 23, 29, 31):
        good = [i for i in range(1, 300) if i % 4 == 1 and squarefree_part(i)[1] == 1]
        word = {i: tuple(chi(j-c, p) for c in (1, 2) for j in (i, -i)) for i in good}
        for i, j in combinations(good, 2):
            if (0 not in word[i] and word[i] != word[j] and word[i] == swap(word[j])
                    and (i+j) % p != 0 and squarefree_part(i+j)[1] == 1):
                example = p, i, j, word[i], word[j]
                break
        if example:
            break
    assert example
    return {"two_shift_grid": count, "opposite_pattern_example": example}


def tuple_amplification():
    cases = 0
    primes = [3, 5, 7, 11]
    for r in range(1, 6):
        coef = Counter(prod(t) for t in product(primes, repeat=r))
        assert sum(a*a for a in coef.values()) <= prod(range(1, r+1))*len(primes)**r
        pair_sum = sum(a*b for n, a in coef.items() for m, b in coef.items()
                       if isqrt(n*m)**2 == n*m)
        assert pair_sum <= prod(range(1, 2*r, 2))*len(primes)**r
        cases += 1
    return {"square_pair_sieve": cases}


def cubic():
    counts = Counter()
    for p in (5, 7, 11, 13, 17, 19, 23, 29):
        image = [(z**3+z) % p for z in range(p)]
        roots = Counter(image)
        collisions = sum(n*n for n in roots.values())
        diag = sum((3*z*z+1) % p == 0 for z in range(p))
        assert collisions == 2*p-chi(-3, p)-diag
        assert max(roots.values()) <= 3
        means = [[F(roots[(a-c) % p]-roots[(-a-c) % p], 3) for a in range(p)]
                 for c in range(p)]
        assert mean(means[c][(z+c) % p] for z in image for c in range(p)) == F(collisions-p, 3*p)
        counts["cubic_collision"] += 1
        for c, d in product(range(p), repeat=2):
            proj = F(4, p)*sum(b(r, d, p)*means[c][r] for r in range(1, (p+1)//2))
            u = sum(chi(z+c-d, p) for z in image)
            v = sum(chi(-z-c-d, p) for z in image)
            assert proj == F(2*(u-v), 3*p) and max(u*u, v*v) <= 4*p
            counts["cubic_projection"] += 1
    return counts


if __name__ == "__main__":
    for check in (calibration, mask_check, binomial_check, binary_checks, patterns, tuple_amplification, cubic):
        print(dict(check()))

