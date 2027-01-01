"""Exact finite checks for the old-output truncations in eight-endpoint-bridge."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from random import Random

rng = Random(1199)
totals = Counter()


def latin(h):
    rows, cols, symbols = (rng.sample(range(h), h) for _ in range(3))
    return [tuple(symbols[(rows[a] + cols[u]) % h] for u in range(h))
            for a in range(h)]


def inverse(p):
    return tuple(p.index(i) for i in range(len(p)))


def gram_check(h, m, lam, theta):
    tags = range(h)
    pivots = range(m)
    pts = list(product(tags, repeat=2))
    ps = list(permutations(tags))
    old = [[latin(h) for _ in range(3)] for _ in pivots]
    images, fibres = {}, {}
    matrix = Counter()
    den = m*h*h
    for r, (p, q, _) in enumerate(old):
        for a in tags:
            for x in pts:
                y = p[a][x[0]], q[a][x[1]]
                images[r, a, x] = y
                fibres.setdefault((r, y), {})[a] = x
        for y in pts:
            row = list(fibres[r, y].values())
            assert len(set(row)) == h
            matrix.update(product(row, repeat=2))
    assert max(matrix.values()) <= m*h
    small = {y: {x for x in pts if matrix[x, y]*h >= lam*den} for y in pts}
    assert max(map(len, small.values()))*lam <= h
    membership = {}
    for (r, q), f in fibres.items():
        for x in f.values():
            count = sum(x in small[y] for y in f.values())
            membership[r, q, x] = count
            totals["discard" if count >= h*theta else "retain"] += 1
    diag = Counter()
    off = Counter()
    kept = Counter()
    for r, (p, q, v) in enumerate(old):
        for a, b in product(tags, repeat=2):
            for x in pts:
                out = images[r, a, x]
                y = fibres[r, out][b]
                if max(membership[r, out, z] for z in (x, y)) >= h*theta:
                    continue
                kept[x, y] += 1
                for pi in ps:
                    # At both V tags use the same pi, including on the way back.
                    perm = tuple(pi[v[b][inverse(v[a])[inverse(pi)[i]]]] for i in tags)
                    for z in pts:
                        dest = perm[z[0]], perm[z[1]]
                        (diag if a == b else off)[(x, z), (y, dest)] += 1
                        totals["entries"] += 1
    assert all(value == kept[y, x] for (x, y), value in kept.items())
    assert all(value == off[y, x] and y != x for (x, y), value in off.items())
    assert all(x == y and value*h <= den*len(ps) for (x, y), value in diag.items())
    for x in pts:
        assert sum(kept[x, y] for y in pts if x in small[y]) <= theta*den
    tr2 = sum(v*v for v in kept.values())
    assert tr2 <= (lam+theta)*h*den**2
    assert sum(v*v for v in off.values()) <= 2*h*tr2*len(ps)**2
    assert sum(diag.values()) <= h**3*den*len(ps)
    if sum(kept.values()) == h*h*den:
        assert sum(diag.values()) == h**3*den*len(ps)
    # Check target Jensen before integrating. Each target preimage has the
    # same q over a. Supply an arbitrary bounded field depending on all tags.
    for r, (_, _, v) in enumerate(old):
        for out in pts:
            f = fibres[r, out]
            for z in pts:
                vals = [rng.randrange(-5, 6) for _ in tags]
                left = 0
                right = {y: F(0) for y in f.values()}
                for a, x in f.items():
                    count = membership[r, out, x]
                    if count < theta*h:
                        continue
                    left += vals[a]
                    for y in f.values():
                        if x in small[y]:
                            right[y] += F(vals[a]*h, count)*theta
                assert left*h*theta == sum(right.values())
                assert left*left*h*theta**2 <= sum(v*v for v in right.values())
                totals["jensen"] += 1
    totals["grams"] += 1


def mask_check(h):
    # Uniform conjugation of a weighted product permutation with neither
    # coordinate fixed gives the mean weight on the off-diagonal walk.
    ps = list(permutations(range(h)))
    n = len(ps)
    pts = list(product(range(h), repeat=2))
    for _ in range(8):
        der = [p for p in ps if all(i != v for i, v in enumerate(p))]
        p, q = rng.choices(der, k=2)
        d = {x: rng.randrange(8) for x in pts}
        ar = Counter()
        for a, b in product(ps, repeat=2):
            for (i, j), val in d.items():
                ar[(a[i], b[j]), (a[p[i]], b[q[j]])] += val
        for x, y in product(pts, repeat=2):
            proper = all(i != j for i, j in zip(x, y))
            assert ar[x, y]*(h*(h-1))**2 == n*n*sum(d.values())*proper
            totals["masked"] += 1


def lists(m):
    # Use a non-group presentation too. Box labels are (pivot, input).
    table = latin(m)
    inv = [inverse(p) for p in table]
    for j, s, t in product(range(m), repeat=3):
        if s == t:
            continue
        for r, a, b, c in permutations(range(m), 4):
            z = table[r][j]
            l, k = inv[r][s], inv[r][t]
            src = {(e, inv[e][u]) for e in (a, b) for u in (s, t)}
            middle = {(r, v) for v in (l, k, j)}
            dst = {(c, inv[c][z])}
            assert len(src | middle | dst) == 5+len(middle) <= 8
            totals["lists"] += 1


if __name__ == "__main__":
    for h in (2, 3, 4):
        for m in (3, 5):
            for lam, theta in [(F(1, 4), F(1, 3)), (F(3, 5), F(4, 5)),
                               (F(9, 10), F(9, 10))]:
                gram_check(h, m, lam, theta)
        mask_check(h)
    for m in (4, 5, 6):
        lists(m)
    print(dict(totals))
