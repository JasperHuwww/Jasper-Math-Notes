"""Independent finite tests for cyclic-subsquares.md, using integer masses."""
from collections import Counter, defaultdict
from itertools import combinations, product
from check_prism_chart import direct, symmetric


def chein():
    m = symmetric(3)
    inv = [r.index(0) for r in m]

    def mul(i, j):
        a, b = i % 6, j % 6
        if i < 6:
            return m[a][b] if j < 6 else m[b][a]+6
        return m[a][inv[b]]+6 if j < 6 else m[inv[b]][a]

    t = [[mul(i, j) for j in range(12)] for i in range(12)]
    assert t[0] == list(range(12)) == [r[0] for r in t]
    assert any(mul(mul(i, j), k) != mul(i, mul(j, k))
               for i, j, k in product(range(12), repeat=3))
    for a, u, v in product(range(12), repeat=3):
        assert mul(mul(a, u), mul(v, a)) == mul(mul(a, mul(u, v)), a)
    return t


def binary(n):
    assert n & (n+1) == 0
    return [[(x ^ y)-1 if x != y else x-1 for y in range(1, n+1)]
            for x in range(1, n+1)]


def bose(p):
    t = [[i if i == j else None for j in range(3*p)] for i in range(3*p)]

    def add(a, b, c):
        for i, j, k in [(a, b, c), (b, c, a), (c, a, b)]:
            assert t[i][j] is None and t[j][i] is None
            t[i][j] = t[j][i] = k

    for a in range(p):
        add(3*a, 3*a+1, 3*a+2)
    for a, b in combinations(range(p), 2):
        c = ((a+b)*pow(2, -1, p)) % p
        for i in range(3):
            add(3*a+i, 3*b+i, 3*c+(i+1) % 3)
    return t


def divisions(t):
    g = range(len(t))
    assert all(set(r) == set(g) for r in t)
    assert all(set(c) == set(g) for c in zip(*t))
    return ([[r.index(s) for s in g] for r in t],
            [[c.index(s) for s in g] for c in zip(*t)])


def rectangles(t, inv, rows, cols):
    for x, u, y in product(rows, rows, cols):
        v = inv[x][t[u][y]]
        assert v in cols and ((x == u) == (y == v))
        yield x, u, y, v


def closure(t, left, right, r):
    x, u, y, v = r
    a, b, s = {x, u}, {y, v}, set()
    while True:
        size = len(a)+len(b)+len(s)
        s.update(t[i][j] for i in a for j in b)
        a.update(right[j][k] for j in b for k in s)
        b.update(left[i][k] for i in a for k in s)
        if len(a)+len(b)+len(s) == size:
            assert len(a) == len(b) == len(s)
            return tuple(tuple(sorted(d)) for d in (a, b, s))


def cyclic(t, D):
    a, b, s = D
    row = {t[i][b[0]]: i for i in a}
    col = {t[a[0]][j]: j for j in b}
    z = t[a[0]][b[0]]
    d = len(s)
    for generator in s:
        w = [z]
        for j in range(d-1):
            w.append(t[row[w[-1]]][col[generator]])
        if len(set(w)) == d and all(t[row[w[i]]][col[w[j]]] == w[(i+j) % d]
                                   for i, j in product(range(d), repeat=2)):
            return {row[k]: -i % d for i, k in enumerate(w)}, {
                col[k]: i for i, k in enumerate(w)}
    return None


def slots(r):
    x, u, y, v = r
    return ((x, y), (u, y), (x, v), (u, v))


def audit(name, t, expect=True):
    from math import gcd
    n = len(t)
    g = range(n)
    left, right = divisions(t)
    owners = defaultdict(set)
    law = Counter(rectangles(t, left, g, g))
    assert len(law) == n**3
    for r in law:
        if r[0] != r[1]:
            owners[closure(t, left, right, r)].add(r)
    charts = {D: cyclic(t, D) for D in owners}
    bad = [D for D in owners if charts[D] is None]
    print(name, 'orders', dict(sorted(Counter(len(D[0]) for D in owners).items())),
          'failures', sum(len(owners[D]) for D in bad))
    assert bool(bad) != expect
    if bad:
        D = max(bad, key=lambda a: len(a[0]))
        print('obstruction', min(owners[D]), D)
        return
    for D in sorted(owners, key=lambda a: -len(a[0])):
        a, b, s = D
        d = len(a)
        row, col = charts[D]
        selected = set(rectangles(t, left, a, b))
        assert len(selected) == d**3 and all(law[r] >= 1 for r in selected)
        changed = set()
        diff = Counter()
        for r in selected:
            x, u, y, v = r
            step = (row[u]-row[x]) % d
            assert step == (col[y]-col[v]) % d
            if gcd(d, step) != 1:
                continue
            changed.add(r)
            new = (x, x, y, y)
            assert law[r] == 1
            law[r] -= 1
            law[new] += 1
            for i, (h, k) in enumerate(zip(slots(r), slots(new))):
                diff[i, h] -= 1
                diff[i, k] += 1
        assert changed == owners[D] and not any(diff.values())
    assert all(law[r] == (n if r[0] == r[1] else 0) for r in law)


def blocks(t):
    n = len(t)
    g = range(n)
    left, right = divisions(t)
    assert all(t[x][x] == x for x in g)
    assert t == left == right
    counts, records = Counter(), Counter()
    for r in rectangles(t, left, g, g):
        if r[0] == r[1]:
            counts['trivial'] += 1
            continue
        cells = slots(r)
        if any(i == j for i, j in cells):
            counts['diagonal'] += 1
            continue
        edges = tuple(sorted(tuple(sorted((i, j, t[i][j]))) for i, j in cells))
        if len(set(edges)) < 4:
            counts['duplicate'] += 1
            continue
        span = len(set().union(*edges))
        assert span <= 7
        counts[span] += 1
        records[edges] += 1
    assert sum(counts.values()) == n**3
    assert counts['duplicate'] <= 36*n*n and counts['trivial'] == n*n
    assert max(records.values(), default=0) <= 24*6**4
    print('STS', n, dict(counts), 'sets', len(records))


if __name__ == '__main__':
    c3 = binary(3)
    f = binary(7)
    a = direct(c3, c3)
    b = bose(5)
    for name, t in [('C6', [[(i+j) % 6 for j in range(6)] for i in range(6)]),
                    ('S3', symmetric(3)), ('Chein12', chein()),
                    ('Fano', f), ('PG15', binary(15)), ('AG9', a)]:
        audit(name, t)
    audit('Bose15', b, False)
    for t in (f, a, binary(15), b, direct(f, c3), direct(f, a)):
        blocks(t)
