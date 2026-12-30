"""Exact finite accounting for polynomial-slopes.md and companion notes.

No floating-point spectral tests. No finite computation proves a limit estimate.
"""
from collections import Counter, defaultdict
from itertools import product
from math import isqrt
from random import Random

from check_codex_affine_lines import Field


def verify(K, totals):
    F, U, q, p = K.F, K.U, K.q, K.p
    a, d, m, inv = K.add, K.sub, K.mul, K.inv
    rng = Random(95403 + q)

    def power(x, n):
        out = 1
        for _ in range(n):
            out = m[out][x]
        return out

    def div(x, y):
        return m[x][inv[y]]

    def dot(v, w):
        out = 0
        for x, y in zip(v, w):
            out = a[out][m[x][y]]
        return out

    def product_map(g, h):
        b, c, t = g
        x, y, z = h
        return (a[b][m[t][x]], a[c][div(y, t)], m[t][z])

    def inverse(g):
        b, c, t = g
        return (d[0][div(b, t)], d[0][m[c][t]], inv[t])

    def phase(g, z):
        return a[m[z][g[0]]][div(g[1], z)]

    def norm2(C):
        return sum(x*x for x in C.values())

    for _ in range(48):
        X = [rng.choice(F) for _ in range(7)]
        A = [rng.choice(U) for _ in range(6)]
        nxt = Counter(m[t][d[x][y]] for t, x, y in product(A, X, X))
        assert norm2(nxt) == sum(
            norm2(Counter(d[x][m[div(t, s)][y]] for x, y in product(X, X)))
            for s, t in product(A, A))
        totals["additive cross energies"] += 1
        H = set((rng.choice(F), rng.choice(F), rng.choice(U))
                for _ in range(6))
        quot = Counter(product_map(g, inverse(h)) for g, h in product(H, H))
        left = Counter(product_map(inverse(g), h) for g, h in product(H, H))
        assert norm2(quot) == norm2(left)
        B = {g for g, mass in quot.items() if 2*mass*len(H)**2 >= norm2(quot)}
        assert (0, 0, 1) in B and B == set(map(inverse, B))
        # Two-fold form of the popular-product tuple bound.
        max_rep = {}
        for g, h in product(B, B):
            z = product_map(g, h)
            max_rep[z] = max(max_rep.get(z, 0), quot[g]*quot[h])
        assert sum(max_rep.values()) <= len(H)**2 * len(left)
        totals["popular products"] += 1
        for g, h in product(H, H):
            for z in U:
                assert phase(product_map(g, h), z) == a[phase(g, z)][phase(h, m[g[2]][z])]
                totals["group matrix products"] += 1

    # Orthogonality in the complete dual group before orbit restriction.
    for e in [1, 2]:
        pts = [tuple(rng.choice(F) for _ in range(e)) for _ in range(13)]
        hist = [0]*p
        for t in product(F, repeat=e):
            ft = [dot(t, b) % p for b in pts]
            for i, j in product(ft, ft):
                hist[(i-j) % p] += 1
        assert len(set(hist[1:])) == 1
        assert hist[0]-hist[1] == q**e*norm2(Counter(pts))
        totals["full Plancherel identities"] += 1

    # Directed pencil paths with multiplicities. Delete at a fixed integer
    # threshold, leaving the exact light-link bound in the original units.
    if q <= 11:
        for _ in range(6):
            moves = [(rng.choice(U), rng.choice(F)) for _ in range(6)]
            moves += [(inv[t], d[0][div(b, t)]) for t, b in moves]
            arcs = [[(i, a[m[t][i]][b]) for i in F] for t, b in moves]
            masses = Counter(pair for row in arcs for pair in row)
            for threshold in [2, 4, 6]:
                thick = [{x for x in row if masses[x] >= threshold} for row in arcs]
                kept = Counter()
                for i, j, k in product(range(len(moves)), repeat=3):
                    if len(thick[i]) > 1 or len(thick[k]) > 1:
                        continue
                    if any((v, w) in thick[j] for _, v in thick[i] for w, _ in thick[k]):
                        continue
                    for x, y in arcs[i]:
                        z = arcs[j][y][1]
                        kept[x, arcs[k][z][1]] += 1
                for (u, v), count in kept.items():
                    assert count == kept[v, u]
                    assert count <= 3*(threshold-1)*len(moves)**2
                    totals["retained pencils"] += 1

    # Proper subfields, scalar direction transport and dimension descent.
    size = p
    while size < q:
        H = {x for x in U if power(x, size) == x}
        if len(H) == size-1:
            def direction(x):
                return min(m[x][u] for u in H)
            reps = {direction(x) for x in U}
            assert len(reps)*len(H) == q-1
            owned = {}
            for c, L in product(reps, reps):
                target = direction(div(L, c))
                assert (L, target) not in owned
                owned[L, target] = c
                for t in H:
                    h = m[c][t]
                    assert direction(div(L, h)) == target
                    assert direction(m[h][target]) == L
                    totals["direction transitions"] += 1
            traces = {x for x in U if a[x][inv[x]] in H | {0}}
            assert all(x in H or power(x, size) == inv[x] for x in traces)
            for x, y in product(U, U):
                if x not in H:
                    assert len({m[v][x] for v in H} & H) == 0
                assert len([c for c in reps if div(m[c][y], x) in H]) == 1
                totals["unique exceptional cosets"] += 1
        size *= p

    r = isqrt(q)
    if r*r != q:
        return
    bar = [power(x, r) for x in F]
    norm = [m[x][bar[x]] for x in F]
    trace = [a[x][bar[x]] for x in F]
    N = [x for x in U if norm[x] == 1]
    assert len(N) == r+1
    for _ in range(400):
        h, k, z = (rng.choice(N) for _ in range(3))
        b, c, R, T = (rng.choice(F) for _ in range(4))
        B = div(d[b][c], k)
        C = d[c][div(b, div(h, k))]
        i = d[m[R][b]][m[h][bar[m[T][b]]]]
        j = d[m[R][c]][m[k][bar[m[T][c]]]]
        lhs = a[m[m[z][R]][B]][div(m[T][C], z)]
        rhs = m[z][div(d[i][j], k)]
        assert trace[lhs] == trace[rhs]
        totals["quadratic phase projections"] += 1

    for kappa in N:
        for u in F:
            v = m[kappa][bar[u]]
            Op = [d[v][m[kappa][bar[O]]] for O in F]
            for h in N:
                for b in F:
                    pencil = d[b][m[m[kappa][h]][bar[b]]] == d[v][m[h][u]]
                    centres = [O for O in F if a[m[h][O]][b] == Op[O]]
                    assert len(centres) == (r if pencil else 0)
                    totals["centre equations"] += 1
                    if not pencil:
                        continue
                    for x in F:
                        y = a[m[h][x]][b]
                        for O in centres:
                            assert norm[d[x][O]] == norm[d[y][Op[O]]]
                        possible = Counter()
                        for X, O in product(F, centres):
                            if norm[d[x][O]] == norm[d[X][O]]:
                                possible[X] += 1
                        assert sum(value >= 2 for value in possible.values()) <= 2
                        assert all(value in (1, r) for value in possible.values())
                        totals["circle multiplicities"] += 1
    for c, R, T in product(U, U, U):
        exception = norm[m[c][div(T, R)]] == 1
        for h in N:
            slope = m[c][h]
            Rp, Tp = m[slope][T], div(R, slope)
            assert exception == (norm[m[c][div(Tp, Rp)]] == 1)
            totals["exceptional block moves"] += 1


if __name__ == "__main__":
    counts = Counter()
    fields = [(2, [0]), (3, [0]), (2, [1, 1]), (5, [0]), (7, [0]),
              (2, [1, 1, 0]), (3, [1, 0]), (2, [1, 1, 0, 0]), (5, [2, 0])]
    for args in fields:
        verify(Field(*args), counts)
    for name in sorted(counts):
        print(name, counts[name])
