"""Finite bookkeeping tests for masked-tests.md and simultaneous-weights.md."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import sqrt
from random import Random

from check_anchor_walk import dot, frame


def signs(cnt):
    for u, f, h, r, q in product([-1, 1], [-1, 1], [-1, 1], range(-6, 8), range(-5, 6)):
        if u == 1 or (f == h == -1 and r == 1):
            assert -r*u == 1-u-r
            cnt['forced identities'] += 1
        assert -r*u == 1-u-r+2*(u == -1)*(r-1)
        assert -r*u*q >= (1-u-r)*q-2*(u == -1)*(max(0, 1-r)*max(0, q)
                                                    + abs(r-1)*max(0, -q))
        cnt['one-sided identities'] += 1
    for i in range(1, 101):
        d = Q(i, 100)
        v = 2*d/(4+d)
        assert v*v == 2*(v-2*v*v/d)
        assert d-2*v == d*d/(4+d)
        assert Q(1, 2)*(d-d*d/(4+d)) == v
        assert (d/4)*d-2*(d/4)**2 == d**2/8
        cnt['endpoint constants'] += 1


def energy(x):
    return sum(dot(v, v) for v in x)/len(x)**2


def inner(x, y):
    return sum(dot(v, w) for v, w in zip(x, y))/len(x)**2


def scale(x, a):
    return [[t*a for t in col] for col in x]


def basis(x):
    # frame expects sum of squared entries n*n. Restore the operator scaling.
    n = len(x)
    weight = energy(x)
    if not weight:
        return [0.]*n, [[float(i == j) for j in range(n)] for i in range(n)]
    vals, vectors = frame(scale(x, 1/sqrt(weight)), n)
    return [v*weight/n for v in vals], vectors


def project(x, vectors):
    return [[sum(dot(v, col)*v[i] for v in vectors) for i in range(len(col))] for col in x]


def random_rank(rng, n, k, allowed):
    vectors = [[rng.uniform(-1, 1)*a for a in allowed] for _ in range(k)]
    x = [[0.]*n for _ in range(n)]
    for v in vectors:
        for i in range(n):
            mult = rng.uniform(-1, 1)
            x[i] = [a + mult*b for a, b in zip(x[i], v)]
    return scale(x, 1/sqrt(max(1.e-20, energy(x))))


def arrays(n, rng, cnt):
    ix = range(n)
    allowed = [rng.randrange(2) for _ in ix]
    allowed[rng.randrange(n)] = 1
    fixed = [[int(a and rng.randrange(4) == 0) for a in allowed] for _ in ix]
    free = [[a-z for a,z in zip(allowed, col)] for col in fixed]
    w = [[t*rng.uniform(-6, 3) for t in col] for col in free]
    r = [[a+b for a,b in zip(z, v)] for z,v in zip(fixed, w)]
    square, vec = basis(r)
    assert abs(sum(square)-energy(r)) < 1.e-8
    for k in range(1, n+1):
        top = project(r, vec[:k])
        assert abs(energy(top)-sum(square[:k])) < 1.e-8
        unit = scale(top, 1/sqrt(max(1.e-20, energy(top))))
        assert abs(inner(unit, r) - sqrt(energy(top))) < 1.e-8
        candidates = [random_rank(rng, n, k, allowed) for _ in range(3)]
        mix = [[sum(m[j][i] for m in candidates)/3 for i in ix] for j in ix]
        assert energy(mix) <= 1+1.e-8
        restricted = [[t*b for t,b in zip(col, z)] for col,z in zip(mix, free)]
        dual = inner(mix, fixed)-sqrt(energy(w)*energy(restricted))
        assert dual <= inner(mix, r)+1.e-8 <= sqrt(sum(square[:k]))+2.e-8
        cnt['matrix dual bounds'] += 1
        sigma = rng.uniform(0, 1)
        tail = project(r, [u for u,v in zip(vec, square) if v <= sigma*sigma])
        assert abs(energy(tail)-inner(r, tail)) < 1.e-8
        g = [rng.choice([-1, 1]) for _ in ix]
        test = [[rng.choice([-1, 1]) for i in ix] for j in ix]
        _, b = basis(test)
        y = [[a*z for a,z in zip(g, col)] for col in tail]
        assert energy(project(y, b[:k])) <= k*sigma**2+1.e-8
        J = rng.sample(list(ix), rng.randrange(1, n+1))
        mu = [sum(tail[j][i] for j in J)/len(J) for i in ix]
        assert dot(mu, mu)/n <= sigma**2*n/len(J)+1.e-8
        cnt['tail and mean bounds'] += 1


def layers(n, rng, cnt):
    ix = range(n)
    B = [i for i in ix if rng.randrange(3)]
    h = [Q(rng.randrange(9), 128) for _ in ix]
    v = [Q(rng.randrange(11), 10) for _ in ix]
    L = [Q(rng.randrange(-4, 9), 5) for _ in ix]
    phi = sum(min(v[i], v[j]) for i in B for j in B)/Q(n*n)
    d = [Q(sum(v[i] >= Q(t, 10) for i in B), n) for t in range(1, 11)]
    assert phi == sum(x*x for x in d)/10
    deficit = phi/16-sum(h[i]*v[i] for i in B)/n
    best, primal = Q(0), Q(0)
    for bits in product([0, 1], repeat=len(B)):
        E = [i for i, t in zip(B, bits) if t]
        best = max(best, Q(len(E)**2, 16*n*n)-sum((h[i] for i in E), Q(0))/n)
        primal = max(primal, sum((v[i]-L[i] for i in E), Q(0))/n)
        cnt['subset payoffs'] += 1
    assert deficit <= best
    assert primal == sum((max(0, v[i]-L[i]) for i in B), Q(0))/n
    # Lower-tail extremizer on a uniform grid. Shuffle to break any order with v.
    q = [Q(j+1, 4*n) for j in ix]
    rng.shuffle(q)
    assert sum(q[i]*v[i] for i in B)/n >= phi/8
    cnt['rational layer tests'] += 1


if __name__ == '__main__':
    rng = Random(1157122)
    cnt = Counter()
    signs(cnt)
    for n in range(2, 10):
        for j in range(12):
            arrays(n, rng, cnt)
            for _ in range(4):
                layers(n, rng, cnt)
    print(dict(cnt))
