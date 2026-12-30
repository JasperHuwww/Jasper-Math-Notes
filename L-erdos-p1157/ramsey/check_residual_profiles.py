"""Integer tests of Gram-window sampling and residual-profile accounting."""
from collections import Counter, defaultdict
from itertools import product
from random import Random

from check_local_completion import boards

rng = Random(1157318)
stats = Counter()


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def sgn(v):
    return int(v > 0) - int(v < 0)


def test_loads(n, P):
    for transposed in (False, True):
        table = {(x, b): (t, (x, b, t)) for (x, b), t in P.items()}
        if transposed:
            table = {(t, b): (x, (x, b, t)) for (x, b), t in P.items()}
        index = {(x, u): b for (x, b), (u, _) in table.items()}
        for d in (1, 2, n):
            deg = Counter()
            load = Counter()
            for x in range(n):
                for y in range(x):
                    if max(deg[x], deg[y]) >= d:
                        continue
                    deg[x] += 1
                    deg[y] += 1
                    pair = Counter()
                    for u in range(n):
                        if (x,u) not in index or (y,u) not in index:
                            continue
                        b, s = index[x,u], index[y,u]
                        if (x,s) not in table or (y,b) not in table:
                            continue
                        cells = {table[a,j][1] for a,j in product((x,y),(b,s))}
                        assert len(cells) == 4 and sum(len(set(z)) for z in zip(*cells)) <= 7
                        pair.update(cells)
                        load.update(cells)
                        stats["four-cell tests"] += 1
                    assert max(pair.values(), default=0) <= 2
            assert max(load.values(), default=0) <= 2*d
            stats["degree caps"] += 1


def test_gram(n, P, _edges):
    test_loads(n, P)
    R = range(n)
    T = {(s, t): x for (x, s), t in P.items()}
    G = {(x, t) for (x, b), t in P.items()}
    S = {s for s in R if rng.randrange(3)}
    labels = defaultdict(dict)
    for (a, s), t in P.items():
        if s not in S:
            continue
        for b in S:
            if (b, t) not in T or (a, b) in P:
                continue
            x = T[b, t]
            if (x, s) not in P:
                continue
            c = P[x, s]
            if (a, c) in G or (b, c) in T:
                continue
            labels[a, b][s] = c
    g = [[2*((x, c) in G)-1 for x in R] for c in R]
    counts = Counter()
    masses = Counter()
    for (a, b), lookup in labels.items():
        dist = Counter(lookup.values())
        active = [p for p in R if (p, b) in P]
        vector = [sum(w*g[c][p] for c, w in dist.items()) for p in R]
        gram = 0
        for c, d in product(dist, repeat=2):
            mult = dist[c]*dist[d]
            gram += mult * dot(g[c], g[d])
            x = sum(g[c][p] != g[d][p] for p in active)
            y = sum(g[c][p]*g[d][p] != 2*((p, b) in P)-1 for p in R)
            assert 2*y == dot(g[c], g[d])+n-2*len(active)+4*x
            counts[b, c, d] += mult
            masses[c, d] += mult
            stats["Hamming identities"] += 1
        assert gram == dot(vector, vector)
        assert gram*len(active) >= sum(vector[p]*g[P[p, b]][a] for p in active)**2
        stats["probe tests"] += 1
    assert max(counts.values(), default=0) <= n*n
    for b in R:
        for c in R:
            assert sum(counts[b, c, d] for d in R) <= n*n
    for L in (1, 2, n):
        for (c, d), mass in masses.items():
            if mass >= L*n:
                assert max(counts[b, c, d] for b in R)*L <= n*mass
                stats["conditional caps"] += 1
    stats["hosts"] += 1


def test_projection(n):
    R = range(n)
    tags = rng.choices(list(R), k=n)
    used = sorted(set(tags), key=lambda k: -tags.count(k))
    removed = set(used[:rng.randrange(len(used))])
    orth = [[(-1)**(bin(x & tag).count('1')) for x in R] for tag in tags]
    signs = [rng.choice((-1, 1)) for _ in R]
    g = [[t*s for t, s in zip(col, signs)] for col in orth]
    U = [col if t not in removed else [0]*n for col, t in zip(g, tags)]
    counts = Counter(t for t in tags if t not in removed)
    assert sum(dot(a, b)**2 for a in U for b in U) == n*n*sum(v*v for v in counts.values())
    A = [rng.randrange(2) for _ in R]
    f = [2*x-1 for x in A]
    for c, d in product(R, repeat=2):
        u, v = U[c], U[d]
        left = sum((x-w*y)**2 for x, y, w in zip(u, v, f))
        cross = sum(x*y*w for x, y, w in zip(u, v, A))
        assert left == dot(u, u)+dot(v, v)+2*dot(u, v)-4*cross
        assert sum((x-y)**2 for x, y in zip(u, v)) <= sum((x-y)**2 for x, y in zip(g[c], g[d]))
        stats["residual identities"] += 1
    stats["Walsh hosts"] += 1


def test_skew(n, exact):
    R = range(n)
    w = [[0]*n for _ in R]
    block = [rng.randrange(3) for _ in R]
    for x in R:
        for y in range(x):
            if block[x] == block[y]:
                w[x][y] = rng.randrange(-8, 9)
                w[y][x] = -w[x][y]
            if not exact and rng.randrange(5) == 0:
                w[x][y] = rng.randrange(-8, 9)
    v = [[max(-3, min(t, 3)) for t in row] for row in w]
    action = [[-sgn(v[a][p])*v[p][a] for p in R] for a in R]
    vectors, images, errors = [], [], []
    for _ in R:
        signs = [rng.choice((-1, 1)) for _ in range(3)]
        z = [(signs[k] if exact or rng.randrange(3) else -signs[k])
             if rng.randrange(3) else 0 for k in block]
        Lz = [dot(row, z) for row in action]
        err = [[abs(z[a]*v[a][p]+z[p]*v[p][a]) for p in R] for a in R]
        vectors.append(z)
        images.append(Lz)
        errors.append(err)
        for a in R:
            if z[a]:
                signal = sum(abs(v[a][p]) for p in R if z[p])
                budget = sum(err[a][p] for p in R if z[p])
                assert abs(Lz[a]-z[a]*signal) <= budget
                if exact:
                    assert budget == 0
                stats["action bounds"] += 1
    for t, j in product(R, repeat=2):
        z, u = vectors[t], vectors[j]
        A = {a for a in R if z[a] and u[a]}
        D = {a for a in A if z[a] != u[a]}
        for a in D:
            cross = sum(abs(v[a][p]) for p in A-D)
            err = sum(errors[t][a][p]+errors[j][a][p] for p in A-D)
            assert 2*cross <= err
            mass = sum(abs(v[a][p]) for p in A)
            assert 2*(mass-3*len(D)) <= err
            if exact:
                assert not cross
            stats["mismatch charges"] += 1
        for margin in (1, 3):
            good = {a for a in D if images[t][a]*z[a] >= margin and images[j][a]*u[a] >= margin}
            assert 4*margin**2*len(good) <= sum((a-b)**2 for a, b in zip(images[t], images[j]))
            stats["cover bounds"] += 1
    stats["skew matrices"] += 1


if __name__ == "__main__":
    for data in boards():
        test_gram(*data)
    for n in (4, 8, 16, 32):
        for _ in range(12):
            test_projection(n)
            test_skew(n, False)
            test_skew(n, True)
    print(dict(stats))
