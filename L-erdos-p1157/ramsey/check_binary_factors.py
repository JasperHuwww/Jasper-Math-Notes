"""Exact finite checks for binary-factors.md. No numerical eigensolver."""
from check_cyclic_subsquares import binary, bose, direct, divisions, rectangles
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from random import Random

stats = Counter()
rng = Random(1157771)


def large_cosets(r):
    n = 2**r-1
    k = (n+1)//4
    t = binary(n)
    left, right = divisions(t)
    g = range(n)
    count = Counter()
    for i, j in product(range(1, n+1), repeat=2):
        if i == j:
            continue
        def pair(x):
            return (bin(i & (x+1)).count('1') % 2, bin(j & (x+1)).count('1') % 2)
        a = [x for x in g if pair(x) == (0, 1)]
        b = [x for x in g if pair(x) == (1, 0)]
        assert len(a) == len(b) == k
        for x, u, y, v in rectangles(t, left, a, b):
            assert (x+1) ^ (u+1) == (y+1) ^ (v+1)
            assert pair(t[x][y]) == (1, 1)
            count[x, u, y, v] += 1
        stats['charts'] += 1
    assert sum(count.values()) == k**3*n*(n-1)
    original = list(rectangles(t, left, g, g))
    kinds = [set() for _ in range(4)]
    for x, u, y, v in original:
        case = (int(x != y) if x == u else 2+int(y not in (x, u, t[x][u])))
        kinds[case].add(count[x, u, y, v])
    assert kinds[0] == kinds[2] == {0}
    assert len(kinds[1]) == len(kinds[3]) == 1
    assert min(kinds[1]) > 0 and min(kinds[3]) > 0
    i, w = n*(n-1)*(n-3), n*(n-1)
    while i:
        a = min(i, w*(k-1))
        assert a % (k-1) == 0
        assert Q(a, k-1) <= w
        i, w = i-a, w+a
        stats['stages'] += 1
    assert w == n*(n-1)*(n-2)
    blocks = {tuple(sorted((x, y, t[x][y]))) for x, y in product(g, repeat=2) if x != y}
    small = Counter()
    for H in blocks:
        for x, u, y, v in rectangles(t, left, H, H):
            mass = (n-1 if x != u else (2 if x == y else (n-1)*(n-2)))
            small[x, u, y, v] += mass
    for x, u, y, v in original:
        weight = (1 if x == y else n-2) if x == u else int(y in (x, u, t[x][u]))
        assert small[x, u, y, v] == weight*(n-1)
        stats['mixture'] += 1
    assert sum(small.values()) == n**3*(n-1)


def one_factor(t):
    n = len(t)
    g = range(n)
    left, right = divisions(t)
    trials = Counter()
    for x, u, y, v in rectangles(t, left, g, g):
        a, c, d = x == y, x == v, u == y
        assert a == (u == v)
        trials[a, x, c, u, d] += 1
        stats['flags'] += 1
    for a, x, c, u, d in product((0, 1), g, (0, 1), g, (0, 1)):
        z = trials[a, x, c, u, d]
        assert z == trials[a, u, d, x, c]
        if a:
            expected = int(c == d == (x == u))
        elif c and d:
            expected = 0
        elif c or d:
            expected = int(x != u)
        else:
            expected = n-1 if x == u else n-3
        assert z == expected
        stats['matrix_atoms'] += 1
    h = Q(1, n-1)
    for c, d in product((0, 1), repeat=2):
        same = trials[0, 0, c, 0, d]
        other = trials[0, 0, c, 1, d]
        denom = sum(trials[0, 0, c, j, s] for j, s in product(g, range(2)))
        assert Q(same+(n-1)*other, denom) == ((1-h, h), (1, 0))[c][d]
        assert Q(same-other, denom) == ((2*h*h, -h*h), (-h, 0))[c][d]
    assert (h+h*h)**2 >= h**4+h**3


def masks(factors, iterations):
    t = [[0]]
    coords = [()]
    for m in factors:
        t = direct(t, m)
        coords = [v+(j,) for v in coords for j in range(len(m))]
    n = len(t)
    g = range(n)
    b = min(map(len, factors))
    loss = Q(1, 4*(b-1))
    tags = [[sum((p == q) << k for k, (p, q) in enumerate(zip(x, y)))
             for y in coords] for x in coords]
    weights = Counter(tags[0])
    assert all(weights == Counter(row) for row in tags)
    flag = list(weights)
    pairs = list(product(g, repeat=2))
    for k in range(iterations):
        f = {a: [rng.randrange(10) < 6+(k % 4) for x in g] for a in flag}
        def test(x, y):
            return f[tags[x][y]][x] and f[tags[x][y]][y]
        mass = Q(sum(weights[a]*sum(f[a]) for a in flag), n*n)
        assert Q(sum(test(x, y) for x, y in pairs), n*n) <= mass
        assert mass == Q(sum(f[tags[x][y]][x] for x, y in pairs), n*n)
        first = second = 0
        cond1, cond2 = Counter(), Counter()
        for s in g:
            pi = t[s]
            for x, u in pairs:
                y, v = pi[u], pi[x]
                a, c, d = tags[x][y], tags[x][v], tags[u][y]
                assert a == tags[u][v]
                hit = f[a][x] and f[c][x]
                cond1[a] += hit
                first += hit and f[a][u] and f[d][u]
                other = f[a][x] and f[a][v] and test(x, v)
                cond2[a, s] += other
                out = other and f[a][u] and f[a][y] and test(u, y)
                assert out == (test(x, y) and test(u, y) and test(x, v) and test(u, v))
                second += out
                stats['factorizations'] += 1
        for a in flag:
            for s in g:
                assert cond2[a, s] == weights[a]*sum(
                    f[a][x] and f[a][t[s][x]] and test(x, t[s][x]) for x in g)
        lower1 = sum(Q(v*v, n**5*weights[a]) for a, v in cond1.items())
        lower2 = sum(Q(v*v, n**4*weights[a]) for (a, s), v in cond2.items())
        assert Q(first, n**3)+loss >= lower1 >= mass**4
        assert Q(second, n**3)+loss >= lower2 >= max(0, mass**4-loss)**2
        stats['joint_masks'] += 1


def asymmetric():
    t = binary(7)
    pi = t[0]
    rows = {x for x in range(7) if x <= pi[x]}
    cols = {pi[x] for x in rows}
    assert rows & cols == {0}
    def test(x, y):
        return x != y or (x in rows and y in cols)
    def H(x):
        return x in rows and pi[x] in cols and test(x, pi[x])
    mean = Q(sum(map(H, range(7))), 7)
    count = Q(sum(H(x) and H(pi[x]) for x in range(7)), 7)
    assert mean == Q(4, 7) and count == Q(1, 7) < mean**2-Q(1, 24)
    stats['asymmetric'] += 1


if __name__ == '__main__':
    asymmetric()
    for r in range(3, 6):
        large_cosets(r)
    small = binary(3)
    f = binary(7)
    a = direct(small, small)
    z = bose(5)
    for t in (small, f, a, binary(15), z, bose(7), binary(31)):
        one_factor(t)
    for factors, N in [([z], 10), ([f, small], 12), ([small, small, small], 12),
                       ([f, a], 4), ([small, z], 5)]:
        masks(factors, N)
    print(dict(stats))
