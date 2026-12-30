"""Finite exact checks for quadrangle-short-matching.md."""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random


def exponents():
    t = Q(1,6) - Q(1,2000)
    margin = Q(1,400) - max(Q(0), Q(1,3)-2*t, Q(1,3)+Q(7,18)-9*t/2) - Q(1,2000)
    assert margin > 0
    assert 2001 * Q(1,2000) > 1
    assert Q(3,50) - Q(1,400) - Q(1,18) > 0
    assert Q(1,40)-Q(1,400) == Q(9,400)
    assert Q(1,9)-Q(6,50)+Q(3,200) == Q(11,1800)
    for w in (Q(1,3), Q(4,11)):
        h, r = Q(2,3) - 5*w/6, Q(1,3) - 2*w/3
        I, lam = 1+w, 5*w-1
        assert h + 2*r < lam
        assert 1+Q(1,400)-Q(3,50)+h < I
        assert 1-Q(9,400) < 2-2*w-Q(3,200)
        assert 2-2*w + Q(3,50)+Q(1,40)+2*r < I+w
        assert 2-2*w - Q(3,200)+Q(6,50)+2*r < I+w
        assert I+2*r+h <= Q(35,18)
        assert I+3*r+2*t <= 2-Q(1,1000)
        assert 2*r+Q(19,11) < 2
    return margin


def matchings(xs):
    if not xs:
        yield ()
        return
    a, rest = xs[0], xs[1:]
    yield from matchings(rest)
    for i, b in enumerate(rest):
        for suffix in matchings(rest[:i]+rest[i+1:]):
            yield ((a,b),)+suffix


def select(n, pairs):
    k = n//2
    graph = [set() for _ in range(2*k)]
    for x,y in list(pairs)+[(2*i,2*i+1) for i in range(k)]:
        if max(x,y) < 2*k:
            graph[x].add(y)
            graph[y].add(x)
    color = {}
    for u in range(2*k):
        if u not in color:
            color[u] = 0
            stack = [u]
            while stack:
                x = stack.pop()
                for y in graph[x]:
                    if y in color:
                        assert color[x] != color[y]
                    else:
                        color[y] = 1-color[x]
                        stack.append(y)
    chosen = [u for u in range(2*k) if color[u]]
    assert len(chosen) == k
    assert all(x not in chosen or y not in chosen for x,y in pairs)
    return chosen


def test_lists():
    nwords = 0
    steps = set()
    for n in range(2,12):
        for pairs in matchings(list(range(n))):
            chosen = select(n, pairs)
            nwords += 1
            steps.update(y-x for x,y in zip(chosen,chosen[1:]))
    assert steps == {1,2,3}
    return nwords


def make_ball(graph, x, r):
    seen = {x}
    todo = {x}
    for _ in range(r):
        todo = {z for y in todo for z in graph[y]}-seen
        if not todo:
            break
        seen |= todo
    return seen


def test_balls():
    # Finite affine-plane lines have the needed intersection property.
    # This tests the distribution identity only, not a real incidence bound.
    p = 7
    pts = list(product(range(p), repeat=2))
    lines = [{(x,(a*x+b)%p) for x in range(p)} for a,b in pts]
    lines += [{(x,y) for y in range(p)} for x in range(p)]
    rng = Random(1085)
    counts = 0
    for _ in range(20):
        graph = {x:set() for x in pts}
        for u,v in combinations(pts,2):
            if rng.randrange(19) == 0:
                graph[u].add(v)
                graph[v].add(u)
        balls = {(x,r):make_ball(graph,x,r) for x in pts for r in (1,2,3,6,9,18,27,54,81)}
        labels = {x:[J for J in lines if x in J and len(J & balls[x,1]) >= 2] for x in pts}
        incoming = defaultdict(Q)
        for x in pts:
            s = next(s for s in (1,3,9,27) if len(balls[x,3*s]) <= 2*len(balls[x,s]))
            for y in balls[x,s]:
                assert balls[x,1] <= balls[y,2*s] <= balls[x,3*s]
                incoming[y,s] += Q(len(labels[x]),len(balls[x,s]))
        assert sum(incoming.values()) == sum(map(len,labels.values()))
        for (y,s),mass in incoming.items():
            B = balls[y,2*s]
            total = sum(len(J & B) for J in lines if len(J & B) >= 2)
            assert mass * len(B) <= 2*total
            counts += 1
    return counts


def test_moment():
    # Inversion models carriers through one fixed anchor as straight lines.
    pts = list(product(range(5),repeat=2))
    lines = set()
    for a,b in combinations(pts,2):
        lines.add(tuple(i for i,v in enumerate(pts) if
                     (v[0]-a[0])*(b[1]-a[1]) == (v[1]-a[1])*(b[0]-a[0])))
    rng = Random(263)
    checks = 0
    for _ in range(100):
        weights = [rng.randrange(10) for _ in pts]
        d = sum(weights)
        total = 0
        for line in lines:
            m = sum(weights[i] for i in line)
            total += sum(weights[i]*(m-weights[i]) for i in line)
            assert sum(weights[i]*(m-weights[i])**2 for i in line) <= m**3
            checks += 1
        assert total == d*d-sum(x*x for x in weights)
    return checks


if __name__ == "__main__":
    print("Power slack in carrier list average:", exponents())
    print("Ordered matching selections:", test_lists())
    print("Recipient/radius bounds:", test_balls())
    print("Weighted line moments:", test_moment())
