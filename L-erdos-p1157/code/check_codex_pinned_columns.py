"""Exact joint law on one specified matching, plus the finite path certificate."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from random import Random

from check_codex_extreme_rectangles import build


def sample_law(w, rng):
    rect, f = build(w-1, rng)
    n = len(f)
    h = [0]*n
    xside = [dict() for _ in f]
    zside = [dict() for _ in f]
    for x, row in enumerate(rect):
        for i, z in enumerate(row):
            if f[x] & (1 << i):
                xside[x][i] = z
                zside[z][i] = x
                h[z] |= 1 << i
    places = defaultdict(list)
    for z, val in enumerate(h):
        places[val].append(z)
    for x, val in enumerate(f):
        z = places[((1 << (w-1))-1) ^ val].pop()
        xside[x][w-1] = z
        zside[z][w-1] = x
    checked = 0
    for side, other in ((xside, zside), (zside, xside)):
        for pin in range(w):
            freq = Counter((len(row), len(other[row[pin]]))
                           for row in side if pin in row)
            absent = Counter(len(row) for row in side if pin not in row)
            d1 = sum(freq.values())
            rest = Q(sum(map(len, side))-d1, w-1)
            e = d1-rest
            for a in range(1, w+1):
                for b in range(1, w+1):
                    assert freq[a, b] == (
                        2*(rest-e)*int(a+b>w)/(w*(w+1))
                        +2*e*int(a+b == w+1)/w)
                    if a+b > w:
                        assert sum(freq[a, t] for t in range(b+1, w+1)) == absent[b]
                    checked += 1
    return checked


def scalar_test(w=20001):
    m = (w-1)//2
    zeta = Q(1, 10**9)
    c = Q(1, 10**30)
    assert 20*w**4*c < zeta
    lo = -Q(1, 1000)
    hi = Q(31, 1000)
    assert 2*(1+w*lo)/(w*(w+1)) < -zeta
    r = 200
    a = Q((m+1+r)*(m-r), w*(m+1))
    b = Q((m+1+r)*(m+2+r), 2*w*(m+1))
    assert b > Q(1, 4)
    assert a+b*(lo+hi) > (2+lo+hi)/4+4*zeta
    z = [0, 0]
    high = [0, 0]
    lower = [0, 0]
    for j in range(1, w+1):
        v = max(0, 2*j-w-1)
        band = j > m
        for u in range(2):
            # Denominator w*(w+1)^2 for Z, w*(w+1) for the other sums.
            cell = 2*(j+u*(w+1-j))
            z[u] += (1-u)*v*(v+1)+2*u*v*(w+1)
            z[u] += j*((1-4*band)*cell+4*band*(w+1))
            if band:
                high[u] += cell
            if j >= m+1-r:
                lower[u] += 2*cell-2*(w+1)
    assert lower[0] == w*(w+1)*a
    assert lower[1] == w*(w+1)*(a+2*b)
    den = w*(w+1)**2
    assert Q(z[0], den) == (Q(3, 4)-Q(1, 2*(w+1)))/w
    assert Q(z[1], den) == -Q(1, w)
    for u in (lo, hi):
        assert ((1-u)*z[0]+u*z[1])/den+8*zeta < Q(38, 10**6)
        assert ((1-u)*high[0]+u*high[1])/(w*(w+1))-zeta > Q(749, 1000)
    eps = Q(1, 100)
    mass = (2*(1-lo)/(w+1)*(2*eps*(w+1)+1)
            +2*hi/w*(eps*(w+1)+1)+zeta)
    assert mass < Q(42, 1000)
    assert Q(76, 10**6)+c < Q(77, 10**6)
    assert Q(749, 1000)-(Q(154, 10**6)/eps+mass)/2 > Q(72, 100)
    assert Q(72, 100) > (2*(1+hi)+c)/3


def main():
    rng = Random(704)
    total = sum(sample_law(w, rng) for w in range(3, 10))
    scalar_test()
    print(total, "pinned bins and width 20001 finite path certificate passed")


if __name__ == "__main__":
    main()
