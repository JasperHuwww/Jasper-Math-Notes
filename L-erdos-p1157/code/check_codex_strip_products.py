"""Finite restriction, Walsh, path and spectral tests for strip-products.md."""
from collections import Counter, defaultdict
from itertools import product
from math import sqrt
from random import Random

rng = Random(1157353)
stats = Counter()


def times(v):
    out = 1
    for x in v:
        out *= x
    return out


def eigenvalues(a):
    """Jacobi on a small real symmetric matrix, for numerical diagnostics."""
    n = len(a)
    a = [list(row) for row in a]
    for _ in range(100*n*n):
        x, i, j = max((abs(a[i][j]), i, j) for i in range(n) for j in range(i))
        if x < 1e-14:
            break
        t = (a[j][j]-a[i][i])/(2*a[i][j])
        t = (1 if t >= 0 else -1)/(abs(t)+sqrt(1+t*t))
        c = 1/sqrt(1+t*t)
        s = t*c
        a[i][i] -= t*a[i][j]
        a[j][j] += t*a[i][j]
        a[i][j] = a[j][i] = 0.
        for k in range(n):
            if k not in (i, j):
                x, y = a[i][k], a[j][k]
                a[i][k] = a[k][i] = c*x-s*y
                a[j][k] = a[k][j] = s*x+c*y
    else:
        raise AssertionError("Jacobi iteration limit")
    vals = sorted((a[i][i] for i in range(n)), reverse=True)
    assert min(vals) > -1e-10
    return vals


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def walsh(h, trials):
    signs = list(product((-1, 1), repeat=h))
    chars = {v: [times(a for i, a in enumerate(v) if k >> i & 1)
                 for k in range(1 << h)] for v in signs}
    dist = Counter(trials)
    diag = Counter(tuple(a*b for a, b in zip(x, y)) for x, y in trials)
    for x, y in dist:
        assert all(chars[x][i]*chars[y][i] == chars[tuple(
            a*b for a, b in zip(x, y))][i] for i in range(1 << h))
    for u in signs:
        for v in signs:
            assert sum(dot(chars[x], chars[u])*dot(chars[y], chars[v])*k
                       for (x, y), k in dist.items()) == 4**h*dist[u, v]
            assert sum(dot(chars[w], [a*b for a, b in zip(chars[u], chars[v])])*k
                       for w, k in diag.items()) == 2**h*diag[tuple(
                           a*b for a, b in zip(u, v))]
            stats["Walsh entries"] += 1


def check_board(n, E):
    indices = range(n)
    P = {(a, b): z for a, b, z in E}
    T = {(b, z): a for a, b, z in E}
    G = {(a, z) for a, b, z in E}
    assert len(E) == len(G) == len(P) == len(T)
    A = [set(x for x, j in P if j == b) for b in indices]
    Z = [set(z for j, z in T if j == b) for b in indices]
    def g(p, z):
        return 2*int((p, z) in G)-1

    V = {(b, s): {p for p in A[b] & A[s] if P[p, b] in Z[s]}
         for b in indices for s in indices}
    data = defaultdict(list)
    m = Counter()
    rep = {}
    back = {}
    for (b, s), rows in V.items():
        for r in rows:
            t, c = P[r, b], P[r, s]
            a = T[s, t]
            if (a in A[b] or c in Z[b] or (a, c) in G or rng.randrange(7) == 0):
                continue
            assert (b, s, a) not in rep and (b, s, c) not in back
            data[b].append((s, t, a, c))
            rep[b, s, a] = c
            back[b, s, c] = a
            m[a, b, c] += 1
            for p in A[b]:
                z = P[p, b]
                L, U = g(a, z), g(p, c)
                I, J = 2*int(p in A[s])-1, 2*int(z in Z[s])-1
                for sigma in (-1, 1):
                    X = I if g(p, t) == sigma else J
                    assert 2*X == I+J+sigma*g(p, t)*(I-J)
                    assert L*U == X+2*int(X < L*U)-2*int(X > L*U)
                    assert p not in V[b, s] or X == 1
                    stats["baseline entries"] += 1
    if not m:
        return
    stats["boards"] += 1
    weights = [[[m[a, b, c] for b in indices for c in indices] for a in indices],
               [[m[a, b, c] for b in indices for a in indices] for c in indices]]
    trace = sum(k*k for k in m.values())
    for blocks in weights:
        assert max(map(sum, blocks)) <= n*n
        assert max(map(sum, zip(*blocks))) <= n
    covs = [[[dot(u, v) for u in block] for v in block] for block in weights]
    for cov in covs:
        assert sum(cov[i][i] for i in indices) == trace
    eigs = [eigenvalues([[x/n**3 for x in row] for row in cov]) for cov in covs]
    for vals in eigs:
        assert max(vals) <= 1+1e-10
        assert abs(sum(vals)-trace/n**3) < 1e-9

    # Compare paths enumerated by letters with paths enumerated by endpoints.
    hits = Counter()
    steps = defaultdict(list)
    for (b, s, a), c in rep.items():
        assert P[T[b, P[a, s]], s] == c
        for j in indices:
            if (b, j, c) not in back:
                continue
            a1 = back[b, j, c]
            assert T[j, P[T[j, c], b]] == a1
            strip = {P[p, b] for p in V[b, s] & V[b, j]}
            steps[a].append((a1, strip, b, c))
            hits[a, a1] += 1
    assert all(hits[a, i] == covs[0][a][i] for a in indices for i in indices)
    for a in indices:
        final = Counter()
        for a1, strip, b, c in steps[a]:
            for a2, strip2, d, w in steps[a1]:
                final[a2] += 1
                stats["four-edge paths"] += 1
                for z in strip & strip2:
                    v = (g(a, z), g(T[b, z], c), g(a1, z), g(T[d, z], w), g(a2, z))
                    assert int(v[0] != v[-1]) <= sum(int(i != j) for i, j in zip(v, v[1:]))
                    stats["common path probes"] += 1
        assert all(final[i] == dot(covs[0][a], covs[0][i]) for i in indices)

    for h in (1, 2, 3):
        vecs = list(product(indices, repeat=h))
        C = {c for c in indices if rng.randrange(5)}
        mark = {v for v in vecs if rng.randrange(4)}
        d, e = rng.choice(list(T))[0], rng.choice(list(T))[0]
        D = {v: [times(g(x, c) for x in v)*int(v in mark and c in C)
                 for c in indices] for v in vecs}
        den = n**(h+1)
        cols = list(zip(*D.values()))
        spec = eigenvalues([[dot(u, v)/den for u in cols] for v in cols])
        for mode in (0, 1):
            if not mode:
                rows = {z: tuple(T[d, zi] for zi in z) for z in vecs if set(z) <= Z[d]}
                dest = {a: P[a, d] for a in A[d]}
            else:
                rows = {p: tuple(T[d, P[x, e]] for x in p) for p in vecs
                        if set(p) <= A[e] and all(P[x, e] in Z[d] for x in p)}
                dest = {c: P[T[e, c], d] for c in Z[e] if T[e, c] in A[d]}
            assert len(set(rows.values())) == len(rows)
            assert len(set(dest.values())) == len(dest)
            norm = raw = restricted = defects = 0
            samples = []
            for v, y in rows.items():
                if y not in mark:
                    continue
                vec = [D[y][dest[a]] if a in dest else 0 for a in indices]
                norm += sum(vec[i]*vec[j]*covs[mode][i][j]
                            for i in indices for j in indices)
                for b in indices:
                    if not set(v) <= (A[b] if mode else Z[b]):
                        continue
                    p = v if mode else tuple(T[b, z] for z in v)
                    z = tuple(P[x, b] for x in p)
                    out = [(-1)**h*times(g(x, j) for x in p) if not mode
                           else times(g(j, k) for k in z)
                           for j in indices]
                    restricted += sum(vec[i]*out[j]*weights[mode][i][b*n+j]
                                      for i in indices for j in indices)
                    for s, t, a, c in data[b]:
                        i = c if mode else a
                        if dest.get(i) not in C:
                            continue
                        l = tuple(g(a, k) for k in z)
                        u = tuple(g(x, c) for x in p)
                        samples.append((l, u))
                        raw += times(l)*times(u)
                        for x, k in zip(p, z):
                            if mode:
                                defects += int(g(x, c) == g(T[e, c], P[x, e]))
                                defects += int(g(T[e, c], P[x, e]) == g(T[d, P[x, e]], dest[c]))
                            else:
                                defects += int(g(a, k) == g(T[d, k], dest[a]))
                        stats["rotated products"] += 1
            assert abs(restricted-raw) <= 2*defects
            assert restricted**2 <= norm*n**(h+2)
            v2 = norm/(den*n**3)
            assert v2 <= sum(spec[:(trace+n**3-1)//n**3])+1e-9
            for k in range(n+1):
                assert v2 <= sum(spec[:k])+(eigs[mode]+[0])[k]+1e-9
                stats["spectral bounds"] += 1
            if samples:
                walsh(h, samples)
                stats["nonempty rotations"] += 1


for n in (4, 5, 6, 7, 8, 9):
    for trial in range(10):
        add = (lambda i, j: i ^ j) if n in (4, 8) and trial % 2 else lambda i, j: (i+j) % n
        E = [(x, b, add(x, b)) for x in range(n) for b in range(n)
             if rng.random() < .67]
        check_board(n, E)
assert stats["common path probes"] and stats["rotated products"]
print(dict(stats))
