"""Exact endpoint bounds and finite six-slot tests for harmonic-balance.md."""
from collections import Counter
from fractions import Fraction as R
from itertools import product
from math import factorial

stats = Counter()
A, B = R(769, 1800), R(431, 1800)
p = R("3.14159265")
eps = R(1, 10**6)


def atan_bounds(d):
    x = R(1, d)
    s = sum((-1)**i*x**(2*i+1)/(2*i+1) for i in range(10))
    return s, s+x**21/21


def trig(x, parity):
    # x is the coefficient of pi. Evaluate at p. The argument error
    # and Taylor remainder together are less than 10^(-8).
    assert 0 <= x <= 1
    return sum((-1)**(j//2)*(p*x)**j/factorial(j)
               for j in range(parity, 24, 2))


def sn(x):
    return trig(x, 1)


def cs(x):
    return trig(x, 0)


def tangent(v, m, a):
    f = (m*m+B*m+R(7, 225)-A+A*a
         +8/(5*p)*cs((m+v)/2)-16/(15*p)*sn(3*a/4)*cs(3*v/4))
    dm = B+2*m-R(4, 5)*sn((m+v)/2)
    da = A-R(4, 5)*cs(3*a/4)*cs(3*v/4)
    joint = A-R(4, 5)*(sn((m+v)/2)+cs(3*v/2))
    stats["supporting planes"] += 1
    return f, dm, da, joint


def scalars():
    lo, hi = atan_bounds(5)
    u, w = atan_bounds(239)
    assert p < 16*lo-4*w < 16*hi-4*u < p+R(4, 10**9)
    assert R(22, 7)**24 / factorial(24) < R(6, 10**9)
    # Error eps covers each displayed value, including replacing 1/pi.
    assert A+B == R(2, 3) and A/2-R(1, 9) == R(41, 400)
    f, dm, _, joint = tangent(R(".39066"), R(".20064"), R(".39066"))
    assert f-eps > R(".00043")
    assert max(abs(joint), abs(dm))+eps < R(".00001")
    f, dm, da, _ = tangent(R(0), R(0), R(".428"))
    assert f-eps > R(".008") and dm > eps and abs(da)+eps < R(".001")
    f, dm, da, _ = tangent(R(1, 3), R(".16"), R(".304"))
    assert f-eps > R(".0038") and max(abs(dm), abs(da))+eps < R(".001")
    assert sn(R(".095"))+eps < 5*B/4 < sn(R(".1"))-eps
    assert cs(R(".15"))-eps > R(".89") and cs(R(".1425"))+eps < R(".91")
    assert (5*A/4/R(".89"))**2 + R(".79")**2 < 1
    assert (3*R(22, 7)/5)**2*(R(".91")**2-(5*A/4)**2) < R("1.41")**2
    assert (3*p/5)*cs(R(1, 4))*2-eps > R("2.66")
    assert 2*R(22, 7)*R(".867")/5 < R("1.09")
    assert R("1.09")*(R(1, 2)+1/R("2.66")) < 1
    c = 2*p*cs(R(1, 4))/5-eps
    assert 2*c/(2-c) > R("1.58")
    assert B+R(1, 3) > R(4, 5)*sn(R(1, 4))+eps
    assert 8/p**2*(1-R(2, 3)*sn(R(3, 8)))**2-eps > R(".1195")


def words():
    for length in range(2, 10):
        n = 2*length
        for x in product((1, -1), repeat=n):
            U = tuple((-1)**i*x[i]*(1-2*(x[i-1] == x[i] == x[(i+1) % n]))
                      for i in range(n))
            active = tuple(x[i-1] != x[i] for i in range(0, n, 2))
            changes = sum(s != U[i-1] for i, s in enumerate(U))
            if changes == 0:
                assert 3*sum(active) >= length
                stats["constant doubles"] += 1
            if changes == 2 and len(set(U[::2])) == 2:
                assert sum(U[i-2] != U[i] for i in range(0, n, 2)) == 2
                stats["changing cycles"] += 1
            run = U*3
            for i in range(length):
                if not any((active*2)[i:i+3]):
                    j = n+2*i-1
                    assert len(set(run[j:j+6])) > 1
                    stats["inactive triples"] += 1
            stats["words"] += 1


if __name__ == "__main__":
    scalars()
    words()
    print(dict(stats))
