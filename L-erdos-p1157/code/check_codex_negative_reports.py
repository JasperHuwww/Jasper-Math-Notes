"""Exact finite checks for the two probe charges of negative-reports.md."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from random import Random

stats = Counter()
rng = Random(1157348)


def tangent(delta=None, params=None):
    if params is None:
        c = Q(1, 3) + delta
        m = Q(1, 3) - delta / 2
        upper = delta**2*(Q(1, 4)+2*(1+delta)/5)
    else:
        bias, gamma, milli_m, milli_x = params
        c, m = 1-gamma, Q(milli_m, 1000)
        a = (1+bias)/2
        assert m < 1-a
        upper = (1-a-m)**2 + a*(2-3*a)/2
    k = 2 - m / c
    R = k - 1
    x = R/2 if params is None else Q(milli_x, 1000)
    r = k - x/2
    assert 0 < x < 1 and x < r < k < 2
    assert 2*(k-r) == x

    def h(t):
        return t * max(k-t, 0)**2

    def line(t):
        return h(r) + (t-r)*(k-r)*(k-3*r)

    assert line(k) <= 0 and line(2) <= line(k)
    for t in (0, x/2, x, r, k, 2):
        assert line(t) - t*(k-t)**2 == (r-t)**2*(x-t)
        assert h(t) >= line(t) - (r-t)**2*max(0, x-t)
        stats["tangent tests"] += 1

    # L(t) = (r-x)^2 (x-t)_+ + integral (s-t)_+ L''(s) ds.
    for t in (0, x/3, x):
        a = x-t
        assert (r-x)**2*a + (4*r+2*x-6*t)*a**2/2 - 2*a**3 == (r-t)**2*a
        stats["hinge expansions"] += 1
    mass = x*x*(r*r-2*r*x/3+x*x/6)/2
    assert mass == (r-x)**2*x*x/2 + (4*r+2*x)*x**3/6 - 3*x**4/4
    margin = c*c*(line(1)-mass/(1-3*x/4)) - upper
    assert margin > 0
    if params is None:
        y = 2*R
        assert margin * 64*(1-3*x/4)*(9-6*R)/delta**2 == cubic(y)
    stats["strict margins"] += 1
    return margin


def cubic(y):
    return Q(153, 5)+Q(1267, 80)*y-Q(19497, 320)*y*y+Q(1035, 64)*y**3


def probe():
    # An arbitrary posterior on the four types, deterministic output
    # on equal ends and balanced output on the two other types.
    w = [rng.randrange(11) for _ in range(4)]
    if not sum(w):
        return
    law = dict(zip(product((0, 1), repeat=2), [Q(i, sum(w)) for i in w]))
    v = law[1, 1] - law[0, 0]
    d = law[1, 1] + law[0, 0]
    yes = sum(q*Q(i+j, 2) for (i, j), q in law.items())
    no = sum(q*(i+j)*(1-Q(i+j, 2)) for (i, j), q in law.items())
    assert yes == (1+v)/2 and no == (1-d)/2 <= yes
    stats["posterior means"] += 1
    if yes:
        t = 1+v
        assert t*(1-(1-d)/t)**2 == 2*law[1, 1]**2/yes
        stats["positive costs"] += 1


def negative():
    # Active units, including sets on which a charged bit is not rare.
    for i in range(1, 22):
        l = Q(i, 21)
        for j in range(22):
            C = l*Q(j, 21)*2
            D = l-C/2
            for k in range(7):
                z = min(C/2, 2*D)
                I = z * Q(k, 6)
                J = z - I
                if any(b > D or (D-b)**2 > 8*b for b in (I, J)):
                    continue
                assert max(0, l-3*C/4)**2 <= 2*C
                stats["negative tests"] += 1
                for x in (Q(1, 20), Q(1, 4), Q(2, 3), Q(1)):
                    assert x*l-C <= x*x/(2*(1-3*x/4))
                    stats["negative hinges"] += 1


assert cubic(0) > 0 and cubic(1) > 0 and 6*1035*320 < 2*19497*64
print("cubic endpoints", cubic(0), cubic(1))
for i in range(1, 301):
    tangent(Q(i, 1800))
for params in [
    (Q(31, 100), Q(1001, 2000), 271, 213),
    (Q(14, 45), Q(101, 200), 273, 211),
    (Q(315, 1000), Q(520, 1000), 277, 203),
    (Q(320, 1000), Q(543, 1000), 284, 188),
    (Q(325, 1000), Q(570, 1000), 293, 166),
    (Q(330, 1000), Q(606, 1000), 306, 125),
    (Q(332, 1000), Q(629, 1000), 316, 88),
    (Q(333, 1000), Q(648, 1000), 324, 50)
]:
    print("bias", params[0], "exponent", params[1], "margin", tangent(params=params))
for _ in range(500):
    probe()
negative()
print(dict(stats))
