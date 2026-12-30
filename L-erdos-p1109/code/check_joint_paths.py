"""Finite checks for joint-lift-paths.md. Operator entries use floating point."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product, permutations
from math import prod, sqrt
from random import Random


def local_estimate():
    counts = Counter()
    for p in (3, 5, 7):
        for sizes in product(range(3), repeat=p):
            m = sum(sizes)
            if not m:
                continue
            nu = [F(n, m) for n in sizes]
            u = F(1, p)
            g = [(x-u)/(x+u) for x in nu]
            h = [x-sum(g)*u for x in g]
            d = sum((x-u)**2/(x+u) for x in nu)
            assert sum(h) == 0 and sum(x*y for x,y in zip(h, nu)) == d
            assert sum(x*x*u for x in h) <= d
            tv = sum(abs(x-u) for x in nu)/2
            assert 2*tv*tv <= d
            step = sum(sqrt(float(nu[v]*nu[-v])) for v in range(1, p))
            assert 1-step <= float(2*u+4*d)+1e-12
            counts["conditional"] += 1
    return counts


def matrix(vertices, primes, p):
    q = prod(t*t for t in primes if t != p)
    groups = defaultdict(list)
    for k, x in enumerate(vertices):
        groups[x % q, x % p].append(k)
    rows = [[] for _ in vertices]
    for (a, v), left in groups.items():
        right = groups.get((a, -v % p), [])
        if v and right:
            w = 1/sqrt(len(left)*len(right))
            for i in left:
                for j in right:
                    rows[i].append((j, w))
    return rows


def apply(mat, x):
    return [sum(x[j]*weight for j, weight in row) for row in mat]


def verify(vertices, primes, complete=False):
    m = len(vertices)
    mats = {p: matrix(vertices, primes, p) for p in primes}
    x = [1/sqrt(m)]*m
    avg = lambda v: sum(v)/sqrt(m)
    y = x
    for p in primes:
        y = [(u+v)/2 for u, v in zip(y, apply(mats[p], y))]
    loss = sum(1-avg(apply(mats[p], x)) for p in primes)
    assert 1-avg(y) <= loss+1e-10
    scores = []
    endpoints = [set() for _ in vertices]
    for mask in product((False, True), repeat=len(primes)):
        z = x
        active = [p for p, flip in zip(primes, mask) if flip]
        for p in reversed(active):
            z = apply(mats[p], z)
        f = sum(v > 0 for v in z)/m
        assert avg(z)**2 <= f+1e-10
        scores.append(avg(z))
        for i, v in enumerate(z):
            reach = {i}
            for p in active:
                reach = {b for a in reach for b, _ in mats[p][a]}
            assert bool(reach) == (v > 0)
            if complete and all(vertices[i] % p for p in primes):
                assert reach
            assert not (endpoints[i] & reach)
            endpoints[i].update(reach)
            for a in reach:
                for p in primes:
                    diff, total = vertices[i]-vertices[a], vertices[i]+vertices[a]
                    if p in active:
                        assert total % p == 0 and total % (p*p) != 0
                    else:
                        assert diff % (p*p) == 0
    assert abs(sum(scores)/len(scores)-avg(y)) < 1e-10
    return len(scores)


def path_checks():
    primes = (3, 5, 7)
    n = prod(primes)**2
    vertices = [i for i in range(1, n+1) if all(1 <= i % (p*p) <= p for p in primes)]
    assert len(vertices) == prod(primes)
    rng = Random(1109)
    count = 0
    noncommuting = 0
    for a in range(9):
        sample = vertices if not a else [i for i in vertices if rng.random() < 0.79]
        mats = [matrix(sample, primes, p) for p in primes]
        vec = list(range(len(sample)))
        if apply(mats[0], apply(mats[1], vec)) != apply(mats[1], apply(mats[0], vec)):
            noncommuting += 1
        for order in permutations(primes):
            count += verify(sample, order, a == 0)
    assert noncommuting > 0
    return {"masks": count, "noncommuting": noncommuting}


if __name__ == "__main__":
    print(dict(local_estimate()))
    print(path_checks())

