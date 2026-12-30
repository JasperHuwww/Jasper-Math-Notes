"""Integer and matrix checks for parity-circuit.md, seed 11571036."""
from collections import Counter
from itertools import combinations, product, zip_longest
from random import Random

from check_long_circuit import vec, prefix, diff, sums, masks as old, bits

rng = Random(11571036)
stats = Counter()
tile = [0, 2, 1, 6, 0, 4, 1, 0]


def masks(d):
    if d == 5:
        return [31,30,28,6,11,10,8,23,1,3,7,27,22,5,19,18,
                14,20,13,24,16,17,4,12,21,29,26,15,2,9,25]
    x = [i for i in range(1, 2**d) if bin(i).count("1") % 2]
    y = [i for i in range(1, 2**d) if not bin(i).count("1") % 2]
    return [t for pair in zip_longest(x, y) for t in pair if t]


def path(d):
    return [(m, 7-j if h % 2 else j) for h, m in enumerate(masks(d))
            for j in range(7)]


def rows(d):
    return [tuple(x*y for x in vec(m, d) for y in vec(tile[j], 3))
            for m, j in path(d)]+[(0,)*(3*d)]


def qcols(d):
    return [(i, s) for i in range(1, 7) for t in (1, 2)
            for s in combinations(range(d), t)]


def Q(d):
    return [tuple(int(j == i and all(m >> k & 1 for k in s))
                  for i, s in qcols(d)) for m, j in path(d)]+[(0,)*len(qcols(d))]


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def draw(R):
    w = rng.choices(range(-5, 6), k=len(R[0]))
    return [dot(row, w) for row in R]


def member(z, d):
    lookup = {(m, i): a for (m, i), a in zip(path(d), z)}
    assert not z[-1]
    for (m, i), a in lookup.items():
        if i in (0, 7):
            assert not a
        else:
            J = [1 << k for k in range(d) if m >> k & 1]
            single = sum(lookup[j, i] for j in J)
            pairs = sum(lookup[j+k, i] for j, k in combinations(J, 2))
            assert a == pairs+(2-len(J))*single
    stats["quadratic mask sequences"] += 1


def verify(d):
    R, Z = rows(d), Q(d)
    n = len(R)-1
    if d == 5:
        from check_long_circuit import det
        for t in (masks(d)[:5], masks(d)[-5:]):
            assert abs(det([vec(x, 5) for x in t])) == 1
        assert all(bin(x).count("1") % 2 != h % 2 for h, x in enumerate(masks(d)))
    assert len(set(masks(d))) == (1 << d)-1
    for s in range(1, d):
        for I in combinations(range(d), s):
            assert sum((-1)**h*all(m >> j & 1 for j in I)
                       for h, m in enumerate(masks(d))) == 0
    M = [list(t) for t in zip(*R)]
    B = [list(t) for t in zip(*Z)]
    for a in M:
        for c in M:
            assert not dot(sums(a[:8]), diff(c[:8]))
            assert not dot(sums(a), diff(c))
            assert not dot(diff(a), [(-1)**i*x for i, x in enumerate(diff(c))])
    for a in M+B:
        for c in M+B:
            if d == 5 or a in M or c in M:
                assert not dot(sums(a), diff(c))
                stats["skew pairings"] += 1
    for j in range(4 if d == 5 else 1):
        a, b, c = [draw(Z if j == i else R) for i in range(1, 4)]
        la, lc, lb = sums(a), sums(c), sums(b)
        da, dc, db = diff(a), diff(c), diff(b)
        assert not dot([x*y for x, y in zip(la, lc)], db)
        assert not dot([(-1)**i*x*y for i, (x, y) in enumerate(zip(da, dc))], lb)
        P = [0]
        S = prefix(x*y for x, y in zip(la, db))
        T = prefix(x*y for x, y in zip(lc, db))
        V = prefix(x*y*z for x, y, z in zip(la, lc, db))
        for i in range(n):
            P.append(-P[-1]-V[i]+la[i]*T[i]+lc[i]*S[i]-la[i]*lc[i]*b[i])
        assert not P[-1]
        K = [0]+diff(lc)+[0]
        def J(i, s, a, S):
            return ((i-s) % 2)*S[i]-(a[s]-(-1 if (i-s) % 2 else 1)*a[i])*b[i]
        for s in range(n+1):
            X = [J(i, s, a, S) for i in range(n+1)]
            for u in (s-1, s+1):
                if 0 <= u <= n:
                    assert X[u] == S[u]-(a[s]+a[u])*b[u]
            assert dot(K[:s], X[:s]) == P[s] and not dot(K, X)
            if j == 0:
                member(X, d)
        for v in range(1, n):
            Z0 = prefix((a[i+(i-v) % 2]-a[v])*dc[i] for i in range(n))
            assert not Z0[-1] and not dot(diff(lb), Z0[1:-1])
            if j == 0:
                member(Z0, d)
            X = [x-Z0[v] for x in Z0]
            assert X[v-1:v+2] == [0]*3
            Je = [J(i, v, a, S) for i in range(v+1)]
            for t, s in product((v-1, v+1), repeat=2):
                U, L = a[v]+a[t], c[v]+c[s]
                Jf = [J(i, s, c, T) for i in range(v+1)]
                G = prefix((x-U)*y for x, y in zip(la, dc))
                G = [x-G[v] for x in G]
                mid = last = 0
                for i in range(v):
                    mid += (la[i]-U)*((c[i]-c[s])*db[i]-Jf[i+1]+Jf[i])
                    mid += (Je[i+1]+Je[i]-S[i]+U*b[i])*dc[i]
                    last += (la[i]-U)*(Jf[i+1]-Jf[i])
                    last += (X[i+1]+X[i]-G[i]-(la[i]-U)*(c[i+1]-c[s]))*db[i]
                assert not mid and not last
                stats["mixed triples"] += 1


def compose(x, y, q):
    out = list(x)
    for i, j in combinations(range(5), 2):
        out[5*i+j] = (x[5*i+j]+y[5*i+j]+sum(x[5*i+k]*y[5*k+j]
                                             for k in range(i+1, j))) % q
    return tuple(out)


I = (0,)*25


def inv(x, q):
    out = list(I)
    for i in reversed(range(5)):
        for j in range(i+1, 5):
            out[5*i+j] = (-x[5*i+j]-sum(x[5*i+k]*out[5*k+j]
                                         for k in range(i+1, j))) % q
    return tuple(out)


def kernel(R, q):
    # The columns {1,2,4} in each unit mask give a signed basis.
    K = [tuple(x-y for x, y in zip(R[i+1], R[i-1])) for i in range(1, len(R)-1)]
    z = [rng.randrange(q) for k in K]
    for j, v in enumerate(zip(*K)):
        i = next(i for i, x in enumerate(K) if x[j] and sum(map(abs, x)) == 1)
        z[i] = (z[i]-K[i][j]*dot(v, z)) % q
    assert all(not dot(v, z) % q for v in zip(*K))
    return [0]+z+[0]


def matrix(q):
    R, Z = rows(5), Q(5)
    def rand(k):
        return tuple(rng.randrange(q) if j-i >= k else 0
                     for i in range(5) for j in range(5))
    for _ in range(12):
        t = [rand(1) for x in R[0]]
        z = [rand(2) for x in Z[0]]
        u = [kernel(R, q) for _ in range(3)]
        start = rand(1)
        g = start
        prev = I
        for i in range(1, len(R)):
            a = I
            for b, m in zip(R[i]+Z[i], t+z):
                if b:
                    a = compose(a, m, q)
            v = list(I)
            v[3], v[9], v[4] = (x[i] for x in u)
            if i < len(R)-1:
                v[4] = (v[4]+rng.randrange(q)) % q
            a = compose(a, v, q)
            h = compose(g, compose(inv(a, q), prev, q), q)
            assert compose(prev, inv(h, q), q) == compose(a, inv(g, q), q)
            prev, g = a, h
            stats["matrix steps"] += 1
        assert prev == I and g == start
        stats["class-four closures"] += 1


def obstruction():
    R = [tuple(x*y for x in vec(m, 4) for y in vec(j, 5))
         for m in old for j in bits]+[(0,)*20]
    a, b = [0]*466, [0]*466
    for m in (1, 2, 3):
        i = 31*old.index(m)
        a[i+1] = b[i+2] = 1 if m < 3 else -1
    for x in zip(*R):
        assert not dot(a[1:], diff(sums(x))) and not dot(b[1:], diff(sums(x)))
    assert dot(sums(a), diff(b)) == 3
    prev = g = I
    for x, y in zip(a, b):
        v = list(I)
        v[2], v[14] = x % 2, y % 2
        g = compose(g, compose(inv(v, 2), prev, 2), 2)
        prev = v
    assert g[4] == 1 and sum(g) == 1
    stats["old kernel obstruction"] += 1


if __name__ == "__main__":
    obstruction()
    verify(4)
    verify(5)
    for q in (2, 3, 4, 5, 8, 9):
        matrix(q)
    print(dict(stats))
