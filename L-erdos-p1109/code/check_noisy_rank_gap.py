"""Finite checks for the two versions of the rank obstruction.

All scalar inequalities in the first two functions use exact rationals.
The final two routines are finite numerical or combinatorial checks.
No asymptotic or distributional assertion follows from running them.
"""
from fractions import Fraction as Q
from itertools import combinations
from math import factorial, sqrt
from random import Random


def fixed_gap():
    m, delta, eta, sigma, p0 = Q(8, 11), Q('2e-9'), Q('1e-12'), Q('.001'), Q('.015')
    x = Q(11, 43)
    assert (x + x**3 / 3) / 2 > Q('.13')
    assert sum(Q(1, factorial(j)) for j in range(6)) > Q('2.7')
    assert Q('2.7')**14 > 1 + sigma**-2
    rho = [Q(j, 10000) for j in range(1, 21)]
    charge = sum(Q('.59') * r / 10000 / (1 - rho[-1]) + 2 * eta * 14 / p0 for r in rho)
    margin = Q('.13') * (m * rho[-1]**2 / 2 - charge) - 11 * delta
    assert margin > Q('8e-10') > 20 * Q('1e-11')
    assert 1 - Q('.59') / m < Q('.19')
    assert m * (1 - 2*Q('.095')) < Q('.59')
    assert 2*Q('.152') + m*(1 - 4*Q('.152')) < Q('.59')
    for r in rho:
        u = 2*r/(1-r)
        integral = ((1+26*u)**5 - 1)/(5*u)
        assert integral < Q('32.014') < Q('32.02')
        assert Q('32.02')*r*2/eta/Q('.96')**2 < Q('1.4e11')
    noise = Q('32.02') * sigma**2
    assert noise / Q('1.53') < Q('.000033')
    assert 1 - (Q('.96')**2 + Q('.000033')) / Q('.936') > p0
    assert 1 - (Q('.96')**2 + Q('.000033')) / Q('.935') < p0
    assert (1-Q('.936'))*Q('1.53') > Q('.095')
    assert 1 - (Q('.90')**2 + 2*noise/Q('.89'))/Q('.824') > p0
    assert (1-Q('.824'))*Q('.89') > Q('.152')
    assert Q('25.8') - Q('.095') > Q('25.7')
    assert (Q('32.02') - Q('25.7')) / (Q('1.45')**2-1) < Q('5.74')
    count = Q('25.8') - Q('5.74') - Q('1.53') - 2*Q('.89')
    assert count == Q('16.75')
    c = Q('.808')
    for s in (Q('.96'), Q('1.45')):
        for t in (Q('.96'), Q('1.45')):
            assert (s*s+t*t-Q('.90')**2)/(2*s*t) < c
    t0, t1 = Q(1), 1/c
    for _ in range(2, 24):
        t0, t1 = t1, 2*t1/c - t0
    correction = Q('1.4e11')/t1**2
    assert correction < Q('.018') and count/Q('1.018') > Q('16.4') > Q(2*24,3)
    print("20 layers: margin >=", float(margin), "Chebyshev correction", float(correction))


def growing_gap():
    m = Q(8, 11)
    assert Q('.72') < m
    assert Q('1.5')*Q('.99')**2 == Q('1.47015') > Q('.75') + Q('.5')
    assert Q('.001') + Q('.6')*Q('.1') < Q('.062')
    assert 1 - Q('2e-6')/Q('.01') > Q('.999')
    assert Q('.72') - Q('.062')*Q('2.03')/Q('.999') > Q('.59')
    assert (1 - Q('.01'))*Q('.1') > Q('.098')
    assert m*(1 - 2*Q('.098')) < Q('.59')
    assert 2*Q('.99')*Q('.52') > 1
    assert 2*Q('2.03')/100/Q('.999') < 1
    assert 2*Q('2.03') < 5
    assert Q('5.5') < Q(600, 32)
    assert 5+Q(96, 16) < 13 < Q(96, 4)
    assert Q(3, 4)**2 == Q(9, 16) > Q(1, 2)
    assert 2-Q('.1')-Q('.5') == Q('1.4')
    assert 12*Q('.15') > Q('1.02')
    assert 2*Q('1e-7')*(2**12-1) < Q('.01')
    # The tilted channel on each scalar eigenline, with B^2 instead of B.
    v = Q(1, 5)
    for r in (Q(1, 3), Q(4, 3)):
        rp = (r-v)/(1-v)
        b2, cov = (1-v)*(rp/r)**2, v*rp/r
        assert rp > 0 and b2*r + cov == rp
        assert cov-Q('.1')*b2*r >= 0
        assert v/(r-v) >= Q(3, 17)
        assert 1/v + 1/rp - 1 == 1/cov
    assert Q(1, 3)*Q(4, 3)**2 == Q(16, 27)
    print("Growing-band and covariance comparisons passed")


def cap_count():
    rng = Random(1109)
    for trial in range(100):
        dim = 2 + trial % 6
        vectors = []
        for _ in range(25):
            x = [rng.gauss(0, 1) for _ in range(dim)]
            length = sqrt(sum(t*t for t in x))
            vectors.append([t/length for t in x])
        gram = [[abs(sum(a*b for a, b in zip(x, y))) for x in vectors] for y in vectors]
        for t in (.5, .75, .9, .99):
            deg = [sum(x >= t*t/2 for x in row) for row in gram]
            for row in gram:
                assert sum(1/d for x, d in zip(row, deg) if x >= t) <= 2/t**2 + 1e-12
    print("100 spherical cap tests passed")


def balancing():
    # Test the greedy weight identity in dimension three for rational columns.
    def det(rows):
        (a,b,c),(d,e,f),(g,h,i) = rows
        return a*(e*i-f*h) - b*(d*i-f*g) + c*(d*h-e*g)

    rng = Random(330)
    for _ in range(100):
        n = 8
        rows = [(1, j, j*j) for j in range(n)]
        weights = [rng.randint(-15, 15) for _ in rows]
        x = sorted((n*v-sum(weights) for v in weights), reverse=True)
        assert sum(x) == 0
        bases = [J for J in combinations(range(n), 3) if det([rows[i] for i in J])]
        max_weight = max(sum(x[i] for i in J) for J in bases)
        assert max_weight == sum((min(3, j)-Q(3*j,n))*(x[j-1]-x[j]) for j in range(1,n))
        assert not any(x) or max_weight > 0
    print("100 greedy basis identities passed")


if __name__ == "__main__":
    fixed_gap()
    growing_gap()
    cap_count()
    balancing()
