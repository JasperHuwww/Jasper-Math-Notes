"""Finite tests for fractional routing and separator rounding.

These checks do not test either external separator theorem.
"""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod


def check_routes(k):
    u = (2, 1, 1)
    # Triangle of terminals, with an additional central vertex 3.
    paths = {(0,1): [((0,3,1), Q(1,6)), ((0,1), Q(1,4))],
             (0,2): [((0,3,2), Q(1,3)), ((0,1,2), Q(1,6))],
             (1,2): [((1,3,2), Q(1,5)), ((1,2), Q(1,7))]}
    draws, usage = [], defaultdict(Q)
    total = Q()
    for (a,b), choices in paths.items():
        d = u[a]*u[b]
        law = []
        for p,f in choices:
            assert p[0] == a and p[-1] == b and len(set(p)) == len(p)
            law.append((p, f/(k*d)))
            total += f
            for v,w in zip(p,p[1:]):
                usage[tuple(sorted((v,w)))] += f
        law.append(((), 1-sum(q for p,q in law)))
        assert min(q for p,q in law) >= 0
        draws.extend([law]*d)
    assert max(usage.values()) <= 1
    mass = edges = Q()
    first, second = defaultdict(Q), defaultdict(Q)
    for result in product(*draws):
        prob = prod(q for p,q in result)
        mass += prob
        edges += prob*sum(bool(p) for p,q in result)
        visits = Counter(v for p,q in result for v in p)
        for v,r in visits.items():
            first[v] += prob*r
            second[v] += prob*r*(r-1)
    assert mass == 1 and edges == total/k
    for v in range(4):
        individual = [sum(q for p,q in law if v in p) for law in draws]
        assert first[v] == sum(individual) <= sum(f for e,f in usage.items() if v in e)/k
        assert second[v] == first[v]**2-sum(q*q for q in individual)
        assert 0 < second[v] <= first[v]**2
    return prod(map(len,draws))


def check_ports():
    checked = 0
    for d in range(1,9):
        for r in range((d+1)//2):
            for damaged in combinations(range(d*d),r):
                cells = set(range(d*d))-set(damaged)
                row = next(y for y in range(d) if all(y*d+x in cells for x in range(d)))
                stack, reached = [row*d], {row*d}
                while stack:
                    z = stack.pop()
                    y,x = divmod(z,d)
                    for a,b in [(y+1,x),(y-1,x),(y,x+1),(y,x-1)]:
                        if 0 <= a < d and 0 <= b < d and a*d+b in cells and a*d+b not in reached:
                            stack.append(a*d+b)
                            reached.add(a*d+b)
                lost = set(range(d))-reached
                assert lost <= {z%d for z in damaged}
                assert len(lost) <= r and 2*len(lost) < d
                checked += 1
    return checked


def check_scales():
    t = Q(5,36)
    for w in [Q(1,3),Q(4,11)]:
        R, s = Q(1,3)-2*w/3, 1-2*w
        for a in [Q(0), w/2, w]:
            k = 3*w-1-3*a
            assert k+1 <= 1+w-a == (4+k)/3
            assert (4+k)/3-k == 1+s+2*a
            assert (3-(s+2*a))/2 == 1+w-a
        j = max(Q(0),s-2*t,2*s-9*t/2)
        assert 2*R+2*j+1+s <= 1+2*w
        assert 1+w+3*R+2*t <= Q(35,18)
        r = Q(2,27)
        assert 1+s-2*r < 1+w and 1+2*s-9*r/2 <= 1+w
    # Logarithmic powers in the original, weaker uniform bound at w=n^(1/3).
    assert 2+Q(8,3)+2*(4-2*10) < 0 and 7-9 < 0


if __name__ == "__main__":
    check_scales()
    print("path draws", sum(check_routes(k) for k in (Q(1,2), Q(1), Q(7,3))))
    print("grid deletions", check_ports())
    print("partition scales passed")
