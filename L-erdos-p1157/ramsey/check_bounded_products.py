"""Exact local laws, simultaneous column lists and compact arrays in bounded-products.md."""
from collections import Counter
from itertools import product
from math import gcd
from random import Random
from check_cyclic_subsquares import binary, bose, chein, direct, divisions
from check_prism_chart import symmetric

rng = Random(1157779)
stats = Counter()


def move(a, left, x, u):
    return [left[x][z] for z in a[u]]


def period(p, y):
    z = p[y]
    length = 1
    while z != y:
        length += 1
        z = p[z]
    return length


def period_test(T, width):
    b = len(T)
    g = range(b)
    left = divisions(T)[0]
    s = 1
    for x, u, y in product(g, repeat=3):
        p = move(T, left, x, u)
        l = period(p, y)
        assert T[x][p[y]] == T[u][y]
        s = s//gcd(l, s)*l
        stats['local_periods'] += 1
    multiplicity = 2 if b <= 9 else 1
    counts = [Counter() for _ in range(2*width+4)]
    common = Counter()
    for x, u in product(g, repeat=2):
        p = move(T, left, x, u)
        for starts in product(g, repeat=multiplicity):
            cols = []
            for y in starts:
                z = y
                for j in range(min(s, width)):
                    cols.append(z)
                    z = p[z]
            while len(cols) < width:
                cols.append(p[cols[-1]])
            a = [(row, y) for row in (x, u) for y in cols[:width]]
            a += [(row, y) for row in (x, u) for y in (starts[0], p[starts[0]])]
            for i, e in enumerate(a):
                counts[i][e] += 1
            if len(set(a)) == 1:
                common[a[0]] += 1
    for cnt in counts:
        assert len(cnt) == b*b and set(cnt.values()) == {b**multiplicity}
        stats['marginals'] += len(cnt)
    assert len(common) == b*b and min(common.values()) >= 1
    return s


def random_product(systems, s, k):
    d = 1
    while 4**d < k:
        d += 1
    t = (k+1)//2
    m = (t+s-1)//s
    # Active copies are numerous to avoid periods that are not generic.
    groups = [i % d for i in range(len(systems))]
    rows, cols = [[], []], [[] for _ in range(t)]
    for T in systems:
        b = len(T)
        x, u = rng.randrange(b), rng.randrange(b)
        rows[0].append(x)
        rows[1].append(u)
        p = [T[x].index(z) for z in T[u]]
        for i in range(m):
            y = rng.randrange(b)
            for r in range(min(s, t-i*s)):
                cols[i*s+r].append(y)
                y = p[y]
    rows = list(map(tuple, rows))
    cols = list(map(tuple, cols))
    def entry(x, y):
        return tuple(T[r][c] for T, r, c in zip(systems, x, y))
    def cell(x, y):
        return x, y, entry(x, y)
    def check(cells, bound):
        assert len(set(cells)) == len(cells)
        vertices = sum(len(set(z)) for z in zip(*cells))
        assert vertices <= bound
        assert all(len(set(e)) == 3 for e in cells)
        assert len({frozenset(e) for e in cells}) == len(cells)
        stats['unordered_positions'] += len(cells)
    # A finite draw can have a smaller period. Count it instead of mistaking it for a failure.
    if len(set(cols)) != t:
        stats['short_or_repeated'] += 1
        return
    for i in range(1, t):
        if i % s:
            assert entry(rows[0], cols[i]) == entry(rows[1], cols[i-1])
        else:
            assert entry(rows[1], cols[i-1]) == entry(rows[0], cols[i-s])
    if not t % s:
        assert entry(rows[1], cols[-1]) == entry(rows[0], cols[t-s])
    trail = [cell(x, y) for y in cols for x in rows]
    for h in range(4, k+1):
        check(trail[:h], h+3)
        seen = trail[:h]
        assert seen[0][0] == rows[0] and seen[1][0] == rows[1]
        assert [e[1] for e in seen[::2*s]] == cols[:(h+1)//2:s]
        stats['two_row_prefixes'] += 1
    for j in range(1, d+1):
        def vectors(v):
            return [tuple(v[z[g % j]][i] for i, g in enumerate(groups))
                    for z in product(range(2), repeat=j)]
        a, c = vectors(rows), vectors(cols[:2])
        full = [cell(r, y) for r in a for y in c]
        assert len({e[2] for e in full}) <= 3**j
        check(full, 2**(j+1)+3**j)
        assert full[0][:2] == (rows[0], cols[0])
        assert full[-len(c)][:2] == (rows[1], cols[0])
        stats['compact_arrays'] += 1
    stats['large_samples'] += 1


if __name__ == '__main__':
    a = binary(3)
    hosts = [a, binary(7), binary(15), direct(a, a), bose(5), bose(7), chein(), symmetric(3)]
    periods = [period_test(T, 9) for T in hosts]
    for chosen in ([0], [1], [3], [4], [5], [0, 1, 4], [2, 3, 5]):
        s = 1
        for i in chosen:
            s = (s//gcd(s, periods[i]))*periods[i]
        for k in (4, 5, 6, 9, 15, 17, 26, 33, 65):
            # Prime repeat number avoids alignment of the types with a group partition.
            seq = [hosts[i] for i in chosen for _ in range(83)]
            for _ in range(3):
                random_product(seq, s, k)
    assert stats['large_samples'] > 160
    print('periods', periods)
    print(dict(stats))
