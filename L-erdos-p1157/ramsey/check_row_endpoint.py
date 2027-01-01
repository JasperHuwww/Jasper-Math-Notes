"""Exact local checks accompanying row-endpoint.md."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb

a, b = Q(39, 23), Q(17, 12)
d = Q(1, 15)
stats = Counter()


def h(p):
    return Q(4,3)*p/(p-1)-Q(5, 4)


def local_bounds():
    assert 4*d/(Q(1,4)+6*d) == Q(16, 39)
    assert 1-1/a == Q(16,39) and h(2) == b and h(a) == 2
    assert 3*a > 5
    assert (5+Q(2,100)-Q(25,12))**2 < Q(32,3)
    assert (15+12*Q(31,20))/(12*Q(31,20)-1) == Q(21,11)
    assert Q(21,11) + Q(31,10) > 5 and Q(21,11)+a+b > 5
    assert Q(21,11) + 2*b < 5
    assert (32-12*Q(31,20)-9)/3 == Q(22,15)
    assert Q(22,15)/2 > Q(8,15)
    assert 2*(12*b-1)**2 > 192
    for i in range(1201):
        p = a+(2-a)*i/1200
        q = h(p)
        assert 2*p+q-Q(2,100)>5
        for ell in (p, q):
            if ell < Q(31,20):
                assert p+a+b>5
            if Q(31,20)<=ell<=Q(5,3):
                assert p+2*ell > 5
        stats["level boundaries"] += 1


def mark_counts():
    for m in range(1,16):
        for k in range(1,m+1):
            if 2*k < m or k*a > m:
                continue
            assert 3*k>m
            stats["common-support sizes"] += 1
        assert 16*m - 34*Q(m-1,2) == 17-m >= 2
        if m%2:
            continue
        masks = [sum(1<<j for j in subset) for subset in combinations(range(m), m//2)]
        for x in masks:
            y = x ^ ((1<<m)-1)
            assert not x & y and bin(y).count("1") == m//2
            # At any disjoint half masks all m colours cross the isolated cut.
            assert (15-m)*d < 1
            stats["complementary masks"] += 1
        for p in (a, Q(9,5), Q(19,10), Q(1999,1000)):
            assert Q(m,2)+1/p > Q(m+1,2)
            stats["mixed size tests"] += 1


def reversals():
    # A row state is (classification, level) on one axis at the triple.
    levels = [('F', Q(1))]
    levels.extend(('C', p) for p in (a, Q(7,4), Q(19,10), Q(2)))
    levels.extend(('R', q) for q in (Q(5,3), Q(17,10), Q(7,4), Q(15,8), Q(2)))
    for triple in product(levels, repeat=3):
        if sum(x for _, x in triple)>5:
            continue
        cost = change = charge = Q(0)
        for i, (state,q) in enumerate(triple):
            if state != "R":
                continue
            f = 0
            others = Q(0)
            for j, (kind,ell) in enumerate(triple):
                if i == j or kind == 'F':
                    continue
                f += 1
                others += ell-1
                if kind == 'C':
                    charge += ell
            cost += others
            change += (q-1)*f
            # A common completion is dominated by all three row levels.
            z = min(x for _,x in triple)
            assert 2*(z-1)<=4*(2-q)
            if z > 1:
                assert q==z==Q(5,3)
                stats["triple equalities"] += 1
        assert cost >= change-charge/2
        if not charge:
            assert cost == change
        stats["ordered triple laws"] += 1


def payment():
    for i in range(81):
        p = a+(2-a)*i/80
        r = 1-1/p
        for j in range(81):
            q = Q(5,3)+Q(j,240)
            g = (16/r-12*q-9)/3
            if g>1:
                continue
            lhs = 5*q-11+3*(q-1)*g
            assert lhs == 16/r-34+(2-q)*(12*q+16-16/r)
            assert lhs >= 16/r-34+4*(2-q)
            assert 3*(q-1)>Q(3,2)
            for z in (Q(1), Q(1,2), Q(5,3)):
                # Equality value read directly from the six weights and four demands.
                B = ((1-2*d*(q-z))/(3*d)-q-2)
                assert 5*q-11+3*B == 2*(z-1)
            stats["transport bounds"] += 1


if __name__ == "__main__":
    assert __debug__
    local_bounds()
    mark_counts()
    reversals()
    payment()
    assert stats['complementary masks'] == sum(comb(m,m//2) for m in range(2,15,2))
    print(dict(stats))
