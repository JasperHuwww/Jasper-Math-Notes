"""Integer checks for the two-step projection and same-pivot duplication."""
from collections import Counter
from itertools import permutations, product
from random import Random

rng = Random(1200)
stats = Counter()


def random_perm(h):
    return tuple(rng.sample(range(h), h))


def latin(h):
    r, c, t = (random_perm(h) for _ in range(3))
    return [tuple(t[(r[a]+c[u]) % h] for u in range(h)) for a in range(h)]


def inner(x, y):
    return sum(a*b for a, b in zip(x, y))


def vec(p):
    return tuple(int(y == j) for y in p for j in range(len(p)))


def projected_moments(h):
    tags = range(h)
    perm = list(permutations(tags))
    basis = [tuple((int(x == i)-int(x == 0))*(int(y == j)-int(y == 0))
                   for x, y in product(tags, repeat=2))
             for i, j in product(range(1, h), repeat=2)]
    pv = [vec(p) for p in perm]
    for q in basis:
        image = tuple(sum(p[i]*inner(p, q) for p in pv) for i in range(h*h))
        assert tuple(t*(h-1) for t in image) == tuple(len(perm)*t for t in q)
        stats["covariance"] += 1
    for _ in range(16):
        left, right = latin(h), latin(h)
        for r in right:
            mats = [vec(tuple(r.index(y) for y in l)) for l in left]
            for i, j in product(tags, repeat=2):
                assert inner(mats[i], mats[j]) == h*(i == j)
                stats["orthogonal"] += 1
            q = rng.sample(range(3*h*h), h*h)
            def proj(v):
                return tuple(sum(w[i]*inner(w, v) for w in mats)
                             for i in range(h*h))
            assert proj(proj(q)) == tuple(h*t for t in proj(q))
            stats["projections"] += 1


def centered(h):
    raw = [rng.randrange(-2, 3) for _ in range(h)]
    return tuple(v*h-sum(raw) for v in raw)


def verify(m, h):
    # Random per-box presentation. The shuffled data are held fixed below.
    names, tags = range(m), range(h)
    table = {(r, j): latin(h) for r, j in product(names, repeat=2)}
    pi = {e: random_perm(h) for e in table}
    H = {(r, j, a): tuple(pi[r, j][v] for v in grid[a])
         for (r, j), grid in table.items() for a in tags}
    fields = [{(j, s, t, v, w): centered(h)
               for j, s, t, v, w in product(names, names, names, tags, tags)}
              for _ in range(2)]
    f, g = fields
    pairs = list(product(tags, repeat=2))
    def matrix(d, j, s, t):
        rows = [d[j, s, t, v, w] for v, w in pairs]
        return {(u, b): sum(row[u]*row[b] for row in rows) for u, b in pairs}
    inv_counts = Counter()
    direct = lhs = residual = const = traced = 0
    for j, s, t, r in product(names, repeat=4):
        if s == t:
            continue
        z, l, k = (j-r) % m, (r+s) % m, (r+t) % m
        i1, i2 = (j+s) % m, (j+t) % m
        assert (z+l) % m == i1 and (z+k) % m == i2
        inv_counts[i1, i2, j, z] += 1
        P, Q = matrix(f, j, s, t), matrix(g, z, l, k)
        assert not any(sum(P[u, b] for u in tags) for b in tags)
        for a in tags:
            p = H[r, j, a]
            sup = sum(P[u, b]*Q[p[u], p[b]] for u, b in pairs)
            low = 0
            for v, w in pairs:
                x, y = H[r, l, a].index(v), H[r, k, a].index(w)
                q = pi[r, l].index(v), pi[r, k].index(w)
                assert q == (table[r, l][a][x], table[r, k][a][y])
                keep = int((sum(q)+x+2*y+l+k+r) % 3 != 1)
                A = f[j, s, t, v, w]
                C = g[z, l, k, x, y]
                B = tuple(C[p[u]] for u in tags)
                direct += keep*inner(A, B)**2
                for u, b in pairs:
                    val = keep*B[u]*B[b]
                    lhs += val*A[u]*A[b]
                    residual += val*(h*h*A[u]*A[b]-P[u, b])
                    low += val*P[u, b]
                stats["duplicated"] += 1
            assert 0 <= low <= sup
            const += low
            traced += sup
            stats["psd"] += 1
    assert lhs == direct
    assert h*h*direct == residual+const
    assert const <= traced
    assert len(inv_counts) == m**3*(m-1) and set(inv_counts.values()) == {1}
    stats["invariants"] += len(inv_counts)


if __name__ == "__main__":
    for h in range(2, 6):
        projected_moments(h)
    for m in (2, 3, 4, 5):
        for h in (2, 3, 4):
            verify(m, h)
    print(dict(stats))
