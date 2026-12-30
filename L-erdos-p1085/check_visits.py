"""Exact finite checks for quadrangle-visits.md."""

from fractions import Fraction as Q
from random import Random


def exponents():
    thresholds = []
    for v in [Q(1,3),Q(52,155),Q(4,11)]:
        rho = Q(1,3)-2*v/3
        h = Q(2,3)-5*v/6
        g = Q(10,27)
        k = 3*v-1
        b = (rho-k)/2
        d = Q(1,2)-v
        assert b <= Q(1,18)
        assert 1+rho+2*d-2*b == 1+v
        assert 1+2*d < 1+v+b
        for a in [Q(0),d]:
            m = rho+4*(a-b)/5
            assert m > 0
            assert 1+m+2*d-2*a == Q(3,2)-3*m/2 == 1+v+6*(b-a)/5
        t1 = 1-5*v/2
        t2 = (1+10*v)/27
        assert rho+b == t1
        assert t2 > rho and (t1 == t2) == (v == Q(52,155))
        assert 5*v < 2 and 5*v+rho+h-2*t2 < 2
        assert 5*v+5*rho/2+2*h-9*t2/2 == 2
        assert Q(10,3)+2+1-Q(27,2) == -Q(43,6)
        z = min(t1,t2)
        assert rho+z < Q(93,200) and 1+rho+2*v < 2
        thresholds.append(((3*rho+z+g+3*v-1)/2, (11*rho/2+5*z/2+2*g+4*v-1)*2/9))
    maxima = tuple(max(col) for col in zip(*thresholds))
    assert thresholds[1] == maxima == (Q(3629,8370),Q(17486,37665))
    assert max(maxima) < Q(93,200)
    print("required exponents", *maxima, "margin", Q(93,200)-max(maxima))


def test_split():
    rng = Random(1085)
    tested = 0
    for _ in range(500):
        pairs = [(rng.randrange(31),rng.randrange(31)) for _ in range(50)]
        second = 0
        for r in range(1,61):
            total = sum(a+b for a,b in pairs if a+b >= r)
            high = sum(b for a,b in pairs)
            low = sum(a for a,b in pairs if 2*a >= r)
            assert total <= 2*(high+low)
            second += total
            tested += 1
        assert second == sum((a+b)**2 for a,b in pairs)
    print("tail splits", tested)


if __name__ == '__main__':
    exponents()
    test_split()
