"""Exact finite Fourier and radical tests for horizontal-boundary.md."""
from collections import Counter
from itertools import product, combinations
from fractions import Fraction as Q
from math import prod
from random import Random

rng = Random(77818)
tot = Counter()


def matrix(x, m):
    rows = [[0]*m for _ in range(m)]
    for (i, j), a in zip(combinations(range(m), 2), x):
        rows[i][j], rows[j][i] = a, -a
    return rows


def rank(rows, p):
    basis = {}
    for orig in rows:
        v = [a % p for a in orig]
        for j in range(len(v)):
            if v[j]:
                if j not in basis:
                    inv = pow(v[j], -1, p)
                    basis[j] = [a*inv % p for a in v]
                    break
                v = [(a-v[j]*b) % p for a, b in zip(v, basis[j])]
    return len(basis)


def dot(v, w, p):
    return sum(a*b for a, b in zip(v, w)) % p


def char(a):  # rational sum when all nonzero phase counts coincide
    assert min(a[1:]) == max(a[1:])
    return a[0]-a[1]


def a0(m, p):
    return prod(1-Q(1, p**j) for j in range(1, m, 2))


def coeff(m, p, k):
    return (-1)**k*a0(m, p)/prod(p**(m-2*j+1)-1 for j in range(1, k+1))


def count(m, p, i):
    return Q(prod(p**m-p**j for j in range(2*i)),
             prod((p**(2*j)-1)*p**(2*j-1) for j in range(1, i+1)))


def phase_sum(m, p, c):
    return Q(p**m*(p**c-p-1)+p, p*(p*p-1))


def board(m, p, exhaustive):
    N = p**m
    freqs = {x: rank(matrix(x, m), p)//2
             for x in product(range(p), repeat=m*(m-1)//2)}
    for i, t in Counter(freqs.values()).items():
        assert t == count(m, p, i)
    full = [x for x in freqs if 2*freqs[x] == m]
    planes = [x for x in freqs if freqs[x] == 1]
    cases = list(freqs) if exhaustive else rng.sample(list(freqs), 30)+[[0]*(m*(m-1)//2)]
    vectors = list(product(range(p), repeat=m))
    radicals = {}
    for arg in cases:
        x = tuple(arg)
        u = [0]*p
        for y in full:
            u[dot(x, y, p)] += 1
        assert Q(char(u), len(freqs)) == coeff(m, p, freqs[x])
        u = [0]*p
        for y in planes:
            u[dot(x, y, p)] += 1
        assert char(u) == phase_sum(m, p, m-2*freqs[x])
        tot["Fourier inputs"] += 1
        if not exhaustive or m == 2 or tot["quotient boards"] < 30:
            # Explicitly sum over rank-two characters vanishing along r.
            M = matrix(x, m)
            rows = {r: [0]*p for r in vectors}
            for y in planes:
                if y not in radicals:
                    A = matrix(y, m)
                    radicals[y] = [r for r in vectors if all(dot(row, r, p) == 0 for row in A)]
                a = dot(y, x, p)
                for r in radicals[y]:
                    rows[r][a] += 1
            c = m-2*freqs[x]
            for r in vectors[1:]:
                inside = rank(M+[r], p) == 2*freqs[x]
                cp = c+1 if inside else c-1
                assert char(rows[r]) == phase_sum(m-1, p, cp)
                tot["quotient rows"] += 1
            tot["quotient boards"] += 1
    if m == 4 and p == 3:
        # Count raising pairs by rank of sum, compare to symplectic decompositions.
        k = 0
        for x, y in product(planes, repeat=2):
            k += freqs[tuple((a+b) % p for a, b in zip(x, y))] == 2
        # Disjoint complements to a plane: p^4 choices, (p-1) coefficients.
        assert k == len(planes)*p**4*(p-1)
        tot["plane pairs"] += len(planes)**2


def limiting(p):
    for j in range(1, 21):
        m = 8*j+20
        N = [count(m, p, i) for i in [1, j]]
        # Probability a random 2-plane misses a fixed 2j-space.
        prob = Q((p**m-p**(2*j))*(p**m-p**(2*j+1)),
                 (p**m-1)*(p**m-p))
        b = -Q(1, p**j)*prod(N)*prob*prod(coeff(m, p, i) for i in (1, j, j+1))/(1-a0(m, p))
        a = a0(m, p)
        phi = prod(1-Q(1, p**(2*i)) for i in range(1, j+1))
        expected = -a**3/(p*(1-a)*(1-Q(1, p**2))*phi)
        assert abs(b-expected) < Q(1, p**(4*j+10))
        tot["boundary trials"] += 1
    b = [Q(1)]
    for d in range(1, 46):
        b.append(b[-1]/(p**d-1))
        assert b[d] == (b[d]+b[d-1])/p**d
    for q in range(1, 14, 2):
        odd = sum((-p**q)**d*v for d, v in enumerate(b))
        assert abs(odd) < Q(1, p**200)
        tot["truncated odd moments"] += 1


if __name__ == "__main__":
    for p in (3, 5, 7):
        board(2, p, True)
        limiting(p)
    board(4, 3, True)
    board(4, 5, False)
    print(dict(tot))
