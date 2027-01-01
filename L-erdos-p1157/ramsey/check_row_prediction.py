"""Exact constants and finite counting identities for row-prediction.md."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from random import Random

stats = Counter()
rng = Random(1536)
d = Q(1, 15)
cap = Q(191, 100)


def min_size(q):
    return 4*d/(Q(1, 4)+3*d*q)


def min_p(q):
    return 1/(1-min_size(q))


def min_q(p):
    return (4*d/(1-1/p)-Q(1, 4))/(3*d)


a = min_p(cap)
b = min_q(cap)


def constants():
    assert min_size(cap) == Q(100, 237)
    assert 2*min_size(cap) > 1-1/cap
    assert a == Q(237, 137) and b == Q(1691, 1092)
    assert 2*a+b-5 == Q(1255, 149604)
    assert a > Q(5, 3) > b > Q(3, 2)
    assert cap+2*b-5 == Q(193, 27300)
    assert 2*(12*b-1)**2 > 192
    assert (16*cap/(cap-1)-20-9)/3 == Q(139,91)
    assert 2+2*min_q(Q(2)) == Q(29,6)
    for k in range(1093):
        q = b+(cap-b)*k/1092
        p = min_p(q)
        assert p+2*q >= cap+2*b
        assert min_q(p) == q
        lo = (16/(1-1/Q(15,8))-12*q-9)/3
        hi = (11-5*q)/2
        assert 4*d*(q-1) == 2*(1-3*d*(q+2+Q(2,3)*hi))
        assert lo-hi == Q(41,14)-3*q/2 >= Q(89,1400)
        stats["rational levels"] += 1


def palettes():
    for m in range(1, 16):
        for k in range(1, m+1):
            stats["size tests"] += 1
            if a*k <= m <= cap*k:
                assert 2*k > m and Q(m,k) <= Q(15,8)
                stats["admissible sizes"] += 1
    # Test the obstruction for two axes using the same nonflat support.
    for states in product((a,b), repeat=3):
        if states.count(a) >= 2:
            assert sum(states) > 5
            stats["triple exclusions"] += 1
    # The calibration sum works with unequal levels. It uses only the
    # marked sum at each point and the same mask on every colour.
    for _ in range(300):
        m,k = rng.choice([(7,4),(9,5),(11,6),(13,7),(14,8),(15,8)])
        n = rng.randint(8,50)
        levels = [Q(m,k)]*m+[Q(1)]*(15-m)
        if m == 7 and rng.randrange(2):
            levels[0] += Q(1, 500)
            levels[1] -= Q(1, 500)
            marks = [({0,1} | set(rng.sample(range(2,m),k-2))) if rng.randrange(2)
                     else set(rng.sample(range(2,m),k)) for _ in range(n)]
        else:
            marks = [set(rng.sample(range(m),k)) for _ in range(n)]
        mask = [rng.randrange(2) for _ in range(n)]
        ell = Q(sum(mask),n)
        pu = [p*Q(sum(flag for flag,J in zip(mask,marks) if i>=m or i in J),n)
              for i,p in enumerate(levels)]
        assert sum(pu) == 15*ell
        assert sum(x*(x-ell) for x in pu) == sum((x-ell)**2 for x in pu)
        stats["marked sums"] += 1


if __name__ == "__main__":
    assert __debug__
    constants()
    palettes()
    print(dict(stats))
