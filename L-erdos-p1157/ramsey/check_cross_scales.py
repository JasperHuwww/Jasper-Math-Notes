"""Integer checks for the four simultaneous slots and the rank comparisons."""
from collections import Counter
from itertools import product
from random import Random

rng = Random(1157354)
stats = Counter()


def parity(i):
    return (-1) ** bin(i).count("1")


def band(n, k, d):
    """Integer Walsh expansion, entry units 1/d, distinct modes on each side."""
    rows, cols = (rng.sample(range(n), k) for _ in range(2))
    t = d // next(u for u in range(1, d + 1) if u*u >= k)
    pieces = [([rng.choice([-1, 1]) * t] * n, [parity(j & c) for j in range(n)])
              for c in cols]
    for (a, _), r in zip(pieces, rows):
        for i in range(n):
            a[i] *= parity(i & r)
    mat = [[sum(a[i]*b[j] for a, b in pieces) for j in range(n)] for i in range(n)]
    assert all(sum(x*x for x in line) <= n*d*d for line in mat + list(zip(*mat)))
    return mat, pieces


def product_check(q, factors, n, k):
    """Check a separable expansion of the padded product, over the integers."""
    assert len(factors) == k
    for i, j in product(range(n), repeat=2):
        assert q[i][j] == sum(a[i]*b[j] for a, b in factors)
    stats["product expansions"] += 1
    return sum(x*x for row in q for x in row)


def proper_classes():
    # The slot exchange is (A B C D J L) -> (J L D C A B).
    for bits in product(range(2), repeat=6):
        if not 0 < sum(bits) < 6:
            continue
        a, b, c, d, j, l = bits
        if c+d == 1:
            kind = "one of C,D"
        elif not c:
            if a+b == 0:
                a, b = j, l
            assert a+b > 0
            kind = "neither C,D"
        else:
            if a+b == 2:
                a, b = j, l
            assert a+b < 2
            kind = "both C,D"
        stats[kind] += 1


proper_classes()
assert sum(stats.values()) == 62
for n in (4, 8, 16):
    I = range(n)
    d = 4
    for case in range(6):
        sizes = [rng.choice([k for k in (1, 2, 4, 8, 16) if k <= n]) for _ in range(4)]
        if case == 0:
            sizes = [n]*4
        (A, aa), (B, bb), (C, cc), (D, dd) = [band(n, k, d) for k in sizes]
        mats = (A, B, C, D)
        perm = [rng.sample(I, n) for _ in range(3)]
        edges = [(perm[0][p], perm[1][b], perm[2][(p+b) % n])
                 for p, b in product(I, repeat=2) if case == 0 or rng.randrange(5)]
        T = {(b, t): p for p, b, t in edges}
        P = {(b, p): t for p, b, t in edges}
        assert len(T) == len(P) == len(edges)
        total = 0
        errs = [[0]*4 for _ in (1, 2)]
        for (p, b, t), (x, s, z) in product(edges, repeat=2):
            a0, b0, c0, d0 = map(abs, (A[p][s], B[s][t], C[x][t], D[p][z]))
            total += a0*b0*c0*d0
            partners = (b0*c0*d0, a0*c0*d0, a0*b0*d0, a0*b0*c0)
            for i, (v, partner) in enumerate(zip((a0, b0, c0, d0), partners)):
                for h in (1, 2):
                    errs[h-1][i] += max(0, v-h*d)*partner
        stats["edge pairs"] += len(edges)**2
        for i, M in enumerate(mats):
            assert total <= n*n*d**3 * sum(abs(x) for row in M for x in row)
            for h in (1, 2):
                assert h * errs[h-1][i] <= n**4*d**4
                stats["nonzero clipping costs"] += int(errs[h-1][i] > 0)
                stats["clipping bounds"] += 1
        norms = [0]*3
        for z in I:
            q = [[B[s][t]*C[T[s, z]][t] if (s, z) in T else 0 for s in I] for t in I]
            factors = [([v[t]*w[t] for t in I],
                        [u[s]*l[T[s, z]] if (s, z) in T else 0 for s in I])
                       for (u, v), (l, w) in product(bb, cc)]
            norms[0] += product_check(q, factors, n, sizes[1]*sizes[2])
        for x in I:
            q = [[A[p][s]*D[p][P[s, x]] if (s, x) in P else 0 for s in I] for p in I]
            factors = [([u[p]*l[p] for p in I],
                        [v[s]*w[P[s, x]] if (s, x) in P else 0 for s in I])
                       for (u, v), (l, w) in product(aa, dd)]
            norms[1] += product_check(q, factors, n, sizes[0]*sizes[3])
        for b in I:
            q = [[A[T[b, t]][s]*B[s][t] if (b, t) in T else 0 for t in I] for s in I]
            factors = [([v[s]*l[s] for s in I],
                        [u[T[b, t]]*w[t] if (b, t) in T else 0 for t in I])
                       for (u, v), (l, w) in product(aa, bb)]
            norms[2] += product_check(q, factors, n, sizes[0]*sizes[1])
        assert max(norms) <= n**3*d**4
        stats["mean norm bounds"] += len(norms)
        stats["tables"] += 1
print(dict(stats))

