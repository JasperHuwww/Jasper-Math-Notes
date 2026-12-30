"""Finite endpoint, sign, interpolation and occupancy checks.
The asymptotic lower bounds in the three-prime notes are not finite-test claims.
"""
from collections import Counter
from itertools import combinations
from math import comb, cos, prod, pi, isqrt, sqrt
from random import Random
from fractions import Fraction
from cmath import exp


def fourier(law, t):
    return sum(v*exp(2j*pi*t*n) for n, v in law.items())


def lawful_pair(x, y):
    return all((x+y) % (d*d) for d in range(2, isqrt(x+y)+1))


def laws(A):
    shifts = sorted({x-y for x in A for y in A})
    rows = {h: {x for x in A if x+h in A} for h in shifts}
    E = sum(len(X)**2 for X in rows.values())
    sums = Counter(x+y for x in A for y in A)
    assert E == sum(v*v for v in sums.values())
    d = {h: Fraction(len(X)**2, E) for h, X in rows.items()}
    ends = {}
    nu, left, right = Counter(), Counter(), Counter()
    for h, X in rows.items():
        law = Counter()
        for x in X:
            for n in (x, x+h):
                law[n] += Fraction(1, 2*len(X))
            left[x] += d[h]/len(X)
            right[x+h] += d[h]/len(X)
        ends[h] = law
        for n in law:
            nu[n] += d[h]*law[n]
    assert nu == left == right and sum(nu.values()) == 1
    assert max(nu.values()) <= Fraction(len(A)**2, E)
    assert sum(d[h]*sum(t*t for t in ends[h].values()) for h in rows) <= Fraction(len(A)**2, E)
    for t in (0, 0.125, -0.5, 0.432, 1, 1.095, 1/49, 1/9+7/25-15/49):
        sh = {h: sum(exp(2j*pi*t*x) for x in X) for h, X in rows.items()}
        for h in rows:
            centered = exp(1j*pi*h*t)*sh[h]/len(rows[h])
            assert abs(fourier(ends[h], t)-cos(pi*h*t)*centered) < 1e-10
        C = sum(abs(v)**2 for v in sh.values())/E
        assert abs(fourier(d, t)-C) < 1e-10
        assert C+1e-10 >= abs(fourier(nu, t))**2
    return nu


def scores(nu, rng):
    phase, score, label = [], [], []
    for p in (3, 5, 7):
        m = p*p
        mu = Counter()
        for n, v in nu.items():
            mu[n % m] += v
        assert all((-x) % m not in mu for x in mu)
        b = [fourier(nu, a/m).imag for a in range(m)]
        norm = sqrt(sum(x*x for x in b))
        assert norm >= 1-1e-11
        g = {n: (m/(2*norm))*float(mu[n % m]-mu[-n % m]) for n in nu}
        assert abs(sum(nu[n]*g[n] for n in nu)-norm) < 1e-10
        for n in nu:
            assert abs(-1j*sum(b[a]*exp(2j*pi*n*a/m) for a in range(1, m))/norm-g[n]) < 1e-10
        a = rng.randrange(1, m)
        label.append(b[a]/norm)
        phase.append(a/m)
        score.append(g)
    v = fourier(nu, sum(phase))
    assert abs((prod(-1j*b for b in label)*v).real + prod(label)*v.imag) < 1e-11
    return sum(nu[n]*prod(g[n] for g in score) for n in nu)


def two_sets(A, B):
    P = (3, 5, 7, 11, 13)
    tests = []
    for S in (A, B):
        t = []
        for p in P:
            m = p*p
            R = {x % m for x in S}
            lam = len(R)/m
            phi = [((a in R)-lam)/sqrt(lam*(1-lam)) for a in range(m)]
            assert abs(sum(phi)) < 1e-10 and abs(sum(x*x for x in phi)-m) < 1e-9
            assert all(abs(phi[n % m]-sqrt((1-lam)/lam)) < 1e-10 for n in S)
            t.append(Fraction(m-len(R), len(R)))
        tests.append(t)
    products = [a*b for a, b in zip(*tests)]
    assert min(products) >= 1
    assert prod(sum(sqrt(prod(t)) for t in combinations(v, 3)) for v in tests) >= comb(len(P), 3)**2-1e-8


def exponents():
    for i in range(1001):
        delta = Fraction(i, 10**6)
        M = Fraction(8, 11)-delta
        rho = 11*M-8
        B = 1-M-rho
        assert B < Fraction(29, 100)
        Q = B/3
        assert 10*Q < 1
        assert 11*Q-1 == 44*delta
        assert B-Fraction(3, 11)*(1-2*Q) < Q
        assert 1-M+30*(1-M)/3-3 == -rho
    for i in range(251):
        beta = Fraction(i, 1000)
        assert Fraction(7, 10) < 8/(11+beta)
    assert Fraction(11, 15)-Fraction(8, 11) == Fraction(1, 165)


if __name__ == "__main__":
    rng = Random(110932)
    exponents()
    max_card = 0
    for _ in range(150):
        V = list(range(1, 120))
        rng.shuffle(V)
        A = set()
        for x in V:
            if lawful_pair(x, x) and all(lawful_pair(x, y) for y in A):
                A.add(x)
        max_card = max(len(A), max_card)
        nu = laws(A)
        assert scores(nu, rng) > 0
        # The second set need not meet any within-set restriction.
        other = {x for x in range(1, 180) if all(lawful_pair(x, y) for y in A)}
        two_sets(A, other)
    print("150 endpoint laws, signed scores and two-set tests passed, largest M", max_card)
    print("1001 shift and 251 energy exponent checks passed")

