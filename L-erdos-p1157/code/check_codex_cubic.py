"""Rational endpoint and support checks for diffuse-rows §7."""
from fractions import Fraction as Q
from itertools import product


t = Q(2, 9)


def main():
    def poly(x):
        return (1 + x)*(3 + x)*(x - t)/2

    def residual(x):
        return poly(x) - (1 - x)*(1 + t)**2/8 - 2*(1 - t)**2

    a, b = Q(647012, 10**6), Q(647013, 10**6)
    assert residual(a) < 0 < residual(b)
    assert (2*b-1)**2 < Q(8646,10**5)
    points = 0
    for v, q in product([Q(i, 1000) for i in range(-1000,1001)], [t, Q(3,5), a, b, Q(4,5), Q(1)]):
        p = (1+v)**2*(v-t)/2
        c = (1+v)*max(0,v-t)
        slope = (3*q**2 + 2*(4-t)*q + 3 - 4*t)/2
        line = poly(q)+slope*(v-q)
        assert p <= c and c+p >= -(1+v)*(1+t)**2/8
        assert poly(v)-line == (v-q)**2*(v+2*q+4-t)/2
        assert line <= poly(v) <= c+p and slope > 0
        points += 1
    print(points, 'support tests, endpoint signs', residual(a), residual(b))


if __name__ == '__main__':
    main()
