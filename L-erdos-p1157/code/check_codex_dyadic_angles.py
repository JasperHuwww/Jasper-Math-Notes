"""Finite checks for dyadic-angles and positive-cost. Only logarithms use floats."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from math import log1p
from random import Random

rng = Random(501685)
counts = Counter()


def clip(x, s):
    return min(s, max(-s, x))


def phi(x, s):
    return x*x-max(0, abs(x)-s)**2


def remainder(x, y, s):
    return phi(x, s)-phi(y, s)-2*clip(y, s)*(x-y)


def mean(xs):
    a = list(xs)
    return sum(a, Q(0))/len(a)


def cut(F, a, b):
    return max(sum(max(0, sign*sum(F[x, y] for x in range(a) if (s >> x) & 1))
                   for y in range(b)) for sign, s in product((-1, 1), range(1 << a)))


def parts(elems, key):
    B = defaultdict(list)
    for i in elems:
        B[key(i)].append(i)
    return list(B.values())


def scalar():
    for s, x, u in product([1, 2, 4, 8, 16], range(-16, 17), range(-16, 17)):
        # Integer homogeneity in (3) and (4).
        assert remainder(x, u, s) >= (clip(x, s)-clip(u, s))**2
        assert 0 <= 2*phi(x, s)-phi(x, 2*s) <= 2*clip(x, s)**2
        assert 2*abs(x)*s-s*s <= phi(x, s) <= 2*abs(x)*s
        counts["dyadic scalars"] += 1
    for i in range(120):
        q = Q(i, 119)
        assert sum(min(q, Q(1, 2**k))**2*2**k for k in range(1, 19)) <= 4*q

    # Exact substochastic transfer of a uniform interval of starting indices.
    for L, c in product(range(1, 7), (1, 2, 4, 13)):
        mass = [0]+[int(i > L) for i in range(1, 2*L+1)]
        denom = 1
        for step in range(16*(c+1)*L):
            assert max(mass) <= denom
            errors = [rng.randrange(10) for _ in mass]
            assert sum(p*b for p, b in zip(mass, errors)) <= denom*sum(errors)
            mass = [0]+[c*x+y for x, y in zip(mass[1:], mass[2:]+[0])]
            denom *= c+1
            counts["walk steps"] += 1
        assert sum(mass)*2**L <= denom*L


def check_costs():
    def breg(d, x, r, plus):
        def val(s):
            t = max(0, s) if plus else abs(s)
            return (d+t)*log1p(t/d)-t
        deriv = 0 if plus and r < 0 else (1 if r >= 0 else -1)*log1p(abs(r)/d)
        return val(x)-val(r)-(x-r)*deriv
    # Positive-cost (3), with unscaled inputs up to eight.
    seq = list(range(-8, 9))
    for d in (1, 2, 4, 8):
        D = {(x, r, plus): breg(d, x, r, plus)
             for x, r, plus in product(seq, seq, (True, False))}
        for x, y, r, s in product(seq, seq, range(1, 9), seq):
            q = max(0, x+y)/2
            P = D[x, r, True]+D[y, s, True]+q
            A = D[x, r, False]+D[y, s, False]+q
            if r <= d and 0 < s <= d:
                assert P+1.e-10 >= r*s/(8*d)
                counts["small pairs"] += 1
            if min(r, s) > d:
                assert P+1.e-10 >= (r+s)/8
                counts["large pairs"] += 1
            if r > d and 4*abs(s) <= r:
                assert A+1.e-10 >= r/96
                counts["mixed pairs"] += 1


def check_table(a, b, c, E, width):
    X, Y, Z = range(a), range(b), range(c)
    match = [{y: x for x, y, z in E if z == i} for i in Z]
    F = {(x, y) for x, y, z in E}
    f = {(x, y): 2*int((x, y) in F)-1 for x in X for y in Y}
    initial = [rng.randrange(2) for x in X]
    old = parts(X, lambda x: initial[x])
    fine = [(initial[x], rng.randrange(2)) for x in X]
    new = parts(X, lambda x: fine[x])
    u = {(x, y): mean(f[t, y] for t in R) for R in old for x in R for y in Y}
    f0 = {(x, y): mean(f[t, y] for t in R) for R in new for x in R for y in Y}
    err = cut({k: f[k]-f0[k] for k in f}, a, b)
    joint = []
    loads = Counter()
    for R in old:
        r = len(R)
        U = {y: u[R[0], y] for y in Y}
        for z in Z:
            C = [y for y in match[z] if match[z][y] in R]
            bins = parts(C, lambda y: U[y]//width)
            for I, J in product(bins, repeat=2):
                pairs = list(product(I, J))
                p = mean(f[match[z][d], y] for y, d in pairs)
                t = mean(f[match[z][y], d] for y, d in pairs)
                p0 = mean(f0[match[z][d], y] for y, d in pairs)
                t0 = mean(f0[match[z][y], d] for y, d in pairs)
                q = mean(f[match[z][d], y] == f[match[z][y], d] for y, d in pairs)
                assert abs(p+t) <= 2*q
                assert len(pairs)*max(abs(p-p0), abs(t-t0)) <= err
                for y, d in pairs:
                    mass = Q(1, a*b*r)
                    loads[match[z][d], y] += mass
                    joint.append((mass, U[y], U[d], p, t, p0, t0, q))
                counts["ordered bin products"] += 1
    assert all(v <= Q(1, a*b) for v in loads.values())
    sums = 0
    for s in [Q(1, 2**i) for i in range(7)]:
        gain = mean(phi(f0[k], s)-phi(u[k], s) for k in f)
        assert gain == mean(remainder(f0[k], u[k], s) for k in f)
        integral = 0
        actual = model = front = clipped_bad = 0
        for mass, y, d, p, t, p0, t0, q in joint:
            integral += mass*(clip(y, s)-clip(p0, s))**2
            actual += mass*(clip(p, s)+clip(t, s))**2
            model += mass*((clip(p, s)-clip(p0, s))**2+(clip(t, s)-clip(t0, s))**2)
            front += mass*(clip(y, s)+clip(d, s))**2
            clipped_bad += mass*min(s, q)**2
        assert integral <= 2*gain+10*width
        assert actual <= 4*clipped_bad
        assert front <= 5*(2*integral+model+actual)
        sums += clipped_bad/s
        single = mean(clip(v, s)**2 for v in u.values())
        v = mean((2*Q(sum(x in match[z].values() for x in R), len(R))-1)**2
                 for R in old for _ in R for z in Z)
        assert single <= 8*front+4*s*s*(mean(w*w for w in u.values())+Q(c, b)*v)
        counts["clipped comparisons"] += 1
    assert sums <= 4*sum(w*t[-1] for w, *t in joint)
    counts["orientations"] += 1


scalar()
check_costs()
for run in range(40):
    a, b, c = [rng.randint(2, 6) for _ in range(3)]
    board = list(product(range(a), range(b), range(c)))
    rng.shuffle(board)
    E = set()
    for e in board:
        if all(sum(u == v for u, v in zip(e, old)) <= 1 for old in E):
            E.add(e)
    width = rng.choice((Q(1, 4), Q(2, 3), Q(3, 2)))
    check_table(a, b, c, E, width)
    check_table(a, c, b, {(x, z, y) for x, y, z in E}, width)
print(dict(counts))
