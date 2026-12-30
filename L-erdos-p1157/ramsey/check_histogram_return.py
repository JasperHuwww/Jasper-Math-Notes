"""Exact finite checks for histogram-return and phase-masks.

The calculations test return normalization, the two distinct laws,
and the signed monomial pullback, including weights on the whole rectangle.
"""
from collections import Counter
from itertools import product
from fractions import Fraction
from random import Random
from check_pinned_comparison import heisenberg
from check_cyclic_subsquares import divisions, rectangles, slots, chein
from check_transport_characters import reduced

rng = Random(170637)


def cyclic(n):
    return [[(x+y) % n for y in range(n)] for x in range(n)]


def local(t):
    n = len(t)
    return [tuple(n*x+y for x, y in slots(rect))
            for rect in rectangles(t, divisions(t)[0], range(n), range(n))]


def rank2(v):
    a = {}
    for z in v:
        while z:
            p = z.bit_length()
            if p not in a:
                a[p] = z
                break
            z ^= a[p]
    return len(a)


def rankcheck(t):
    rects = local(t)
    full, edge = [], []
    for a, b, c, d in rects:
        z = [(1 << a) ^ (1 << x) for x in (d, b, c)]
        full.append(sum(x << (len(t)**2*j) for j, x in enumerate(z)))
        edge.append(z[0])
    # The gradient characters on the jump image are precisely those
    # factoring through the two-end vector. Test using independent orbits.
    groups = []
    left = set(range(len(t)**2))
    while left:
        group = [left.pop()]
        for x in group:
            for a, b, c, d in rects:
                if x == a and d in left:
                    left.remove(d)
                    group.append(d)
        groups.append(group)
    assert rank2(edge) == len(t)**2-len(groups)
    assert rank2(full) >= rank2(edge)
    return len(t), len(groups), rank2(edge), rank2(full)


def return_laws(t, m, length):
    R = local(t)
    n = len(t)
    groups = Counter()
    two = Counter()
    four = Counter()
    for r in product(R, repeat=length):
        words = tuple(zip(*r))
        h = [tuple(s.count(c) % m for c in range(n*n)) for s in words]
        groups[words[0], words[3]] += 1
        if h[0] == h[3]:
            two[words[0], words[3]] += 1
            if h.count(h[0]) == 4:
                four[words[0], words[3]] += 1
    assert len(groups) == len(R)**length
    assert two and four
    # R is a subset of R2, so the TV distance is exactly the ratio below.
    tv = Fraction(len(two)-len(four), len(two))
    diag = 0
    for a, d in two:
        if a == d:
            assert (a, d) in four
            diag += 1
    assert diag == (n*n)**length
    return (n, m, length, len(two), len(four), tv)


def template_maps():
    # Three independent images with a reserved common uniform branch.
    # A two-element template projection is tested after the whole map returns.
    # Counting integer weights lets us test nontrivial composite moduli.
    choices = Counter(product(range(2), repeat=3))
    for a in range(2):
        choices[a, a, a] += 4
    stats = []
    for m in (2, 3, 4, 6):
        cnt = Counter({(0, 0): 1})
        for N in range(1, 21):
            nxt = Counter()
            for (p, q), k in cnt.items():
                for (a, b, c), v in choices.items():
                    nxt[(p+b-a) % m, (q+c-a) % m] += k*v
            cnt = nxt
            assert sum(cnt.values()) == 16**N
            if N <= 4:
                brute = Counter()
                for w in product(choices, repeat=N):
                    v = 1
                    for a in w:
                        v *= choices[a]
                    x, y, z = [sum(col) for col in zip(*w)]
                    brute[(y-x) % m, (z-x) % m] += v
                assert cnt == brute
            # Conditional minimum and maximum return probabilities given
            # the entire image of a fixed template letter, parametrized by weight.
            if N in (1, 4, 20):
                byword = []
                for total in range(N+1):
                    cond = Counter({(0, 0): 1})
                    for j in range(N):
                        nxt = Counter()
                        for (p, q), k in cond.items():
                            for (a, b, c), v in choices.items():
                                if a == int(j < total):
                                    nxt[(p+b-a) % m, (q+c-a) % m] += k*v
                        cond = nxt
                    assert sum(cond.values()) == 8**N
                    byword.append(Fraction(cond[0, 0], 8**N))
                dep = max(abs(x-Fraction(1, m*m)) for x in byword)
                if N == 20:
                    stats.append((m, float(dep)))
    return stats


def apply_mono(M, vector, m):
    return tuple((c+vector[i]) % m for i, c in M)


def mult(A, B, m):
    # A(B f) on additive exponents.
    return tuple((B[i][0], (c+B[i][1]) % m) for i, c in A)


def inv(M, m):
    rev = [None]*len(M)
    for i, (j, c) in enumerate(M):
        rev[j] = i, -c % m
    return tuple(rev)


def monomial(t):
    n = len(t)
    I = range(n)
    num = 0
    for m in (2, 3, 4, 6, 9):
        phases = {r: rng.randrange(m) for r in local(t)}
        row = divisions(t)[0]
        T = {}
        for u, y in product(I, repeat=2):
            s = t[u][y]
            T[u, y] = tuple((row[x][s], phases[n*x+y, n*u+y, n*x+row[x][s], n*u+row[x][s]])
                            for x in I)
        for u0, y0 in product(I, repeat=2):
            for u, y in product(I, repeat=2):
                A = mult(inv(T[u, y0], m), T[u0, y0], m)
                B = T[u0, y]
                R = mult(inv(B, m), mult(T[u, y], A, m), m)
                if u == u0 or y == y0:
                    assert R == tuple((x, 0) for x in I)
                f = [rng.randrange(m) for _ in I]
                assert apply_mono(B, apply_mono(R, apply_mono(inv(A, m), f, m), m), m) == apply_mono(T[u, y], f, m)
                num += n
    return num


if __name__ == "__main__":
    tables = [cyclic(2), cyclic(3), cyclic(4), list(reduced(5))[10],
              heisenberg(), chein()]
    print("order, orbits, two-end rank, four-slot rank", list(map(rankcheck, tables)))
    for n, m, k in [(2, 2, 4), (2, 3, 5), (2, 4, 5), (3, 2, 3), (3, 3, 3)]:
        print("returns and joint TV", return_laws(cyclic(n), m, k))
    print("maximum single-slot conditional return errors at length 20", template_maps())
    print("monomial terms", sum(map(monomial, tables[:5])))

