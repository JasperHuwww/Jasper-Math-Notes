"""Small exact checks for affine-flags and its new inputs. No limit inference."""
from collections import Counter
from itertools import product
from random import Random

from check_codex_affine_lines import Field


def check_fields(K, counts):
    a, d, m, inv, q, p = K.add, K.sub, K.mul, K.inv, K.q, K.p
    F, U = K.F, K.U
    rng = Random(48513+q)

    def div(x, y):
        return m[x][inv[y]]

    def lin(x, coeff):
        out = 0
        for c in coeff:
            out = a[out][m[c][x % p]]
            x //= p
        return out

    def trace0(x):
        return x % p

    def zero_mass(hist):
        assert len(set(hist[1:])) == 1
        return hist[0]-hist[1]

    degree, order = 0, 1
    while order < q:
        degree += 1
        order *= p
    forms = [list(F)] + [[lin(x, [0]*(degree-1)+[1]) for x in F]]
    for _ in range(9):
        coeff = [rng.choice(F) for _ in range(degree)]
        forms.append([lin(x, coeff) for x in F])

    for R, T in product(F, F):
        if not (R or T):
            continue
        for slope, z in product(U, U):
            w = inv[m[slope][z]]
            assert m[z][m[slope][T]] == div(T, w)
            assert div(R, m[z][slope]) == m[w][R]
            x, y, b = [rng.choice(F) for _ in range(3)]
            before = a[m[div(R, z)][div(d[y][b], slope)]][m[m[z][T]][a[m[slope][x]][b]]]
            after = a[m[div(T, w)][x]][m[m[w][R]][y]]
            assert d[before][after] == m[d[m[z][T]][m[w][R]]][b]
            counts["frequency entries"] += 1
        for slope in U:
            vals = {z: d[m[z][T]][div(R, m[slope][z])] for z in U}
            assert max(Counter(vals.values()).values()) <= 2
            for _ in range(3):
                x, t = rng.choice(U), rng.choice(U)
                assert a[vals[m[t][x]]][vals[div(x, t)]] == m[a[t][inv[t]]][vals[x]]
                counts["trace progressions"] += 1

    # Tr(P_a P_c) for every nonzero rank. The numerator is compared to
    # q^4 / R before normalization. Work with integer cyclotomic histograms.
    for L in forms:
        R = len(set(L))
        V = [rng.choice([-1, 0, 1]) for _ in F]

        def B(x, y):
            return trace0(m[x][L[y]])

        kernels = {}
        for slope, y, Y in product(U, F, F):
            h = [0]*p
            for b in F:
                h[B(div(d[y][Y], slope), b)] += V[a[y][b]]*V[a[Y][b]]
            kernels[slope, y, Y] = h
        for _ in range(20):
            first, second = rng.choice(U), rng.choice(U)
            if first == second:
                continue
            h = [0]*p
            for y, Y in product(F, F):
                c, e = kernels[first, y, Y], kernels[second, y, Y]
                v = d[y][Y]
                delta = d[div(v, first)][div(v, second)]
                if any(B(delta, b) for b in F):
                    continue
                for i, j in product(range(p), repeat=2):
                    h[(i-j) % p] += c[i]*e[j]
            # On the surviving differences the paired transforms may
            # depend on the embedding of the p-th roots. The upper bound
            # follows by the absolute sum. Check all omitted differences.
            assert sum(map(abs, h))*R <= q**4
            if q <= 9:
                for v in F:
                    delta = d[div(v, first)][div(v, second)]
                    if not any(B(delta, b) for b in F):
                        continue
                    hist = [0]*p
                    for y in F:
                        c, e = kernels[first, y, d[y][v]], kernels[second, y, d[y][v]]
                        for i, j in product(range(p), repeat=2):
                            hist[(i-j) % p] += c[i]*e[j]
                    assert zero_mass(hist) == 0
                    counts["orthogonal differences"] += 1
            counts["projector overlaps"] += 1

        # A product test for the mixed term, including transposition, and
        # the two diagonal tags at equal or unequal edge records.
        M = rng.choice(forms)
        for slope in U:
            b = rng.choice(F)
            mixed = {(x, X): (B(x, m[slope][X]) + trace0(m[X][M[m[slope][x]]])) % p
                     for x, X in product(F, F)}
            rank = len({tuple(mixed[x, X] for x in F) for X in F})
            image = set(L)
            dual = {tuple(trace0(m[X][M[m[slope][x]]]) for x in F) for X in F}
            row = {tuple(trace0(m[x][t]) for x in F) for t in image}
            joint = {tuple((u+v) % p for u, v in zip(l, r)) for l, r in product(row, dual)}
            assert len(joint) <= rank*min(len(row), len(dual))
            counts["rank image bounds"] += 1
            for x, X in product(F, F):
                left = B(x, a[m[slope][X]][b])+trace0(m[X][M[a[m[slope][x]][b]]])
                right = mixed[x, X]+B(x, b)+trace0(m[X][M[b]])
                assert (left-right) % p == 0
                counts["crossed tags"] += 1
                if x == X:
                    counts["self tags"] += 1

    # Every vertical-free doubled graph with full projection is additive.
    for _ in range(240):
        L = rng.choice(forms)
        Y = {(x, L[x]) for x in F if rng.randrange(3)} | {(0, 0)}
        X = {(x, L[x]) for x in F if rng.randrange(3)} | {(0, 0)}
        h, t = rng.choice(U), rng.choice(U)
        A = {x for x in X if (m[h][x[0]], m[h][x[1]]) in Y}
        dif = {(d[x][z], d[y][w]) for (x, y), (z, w) in product(A, A)}
        T = {(a[x][m[t][z]], a[y][m[t][w]]) for (x, y), (z, w) in product(dif, dif)}
        if len(set(i for i, _ in T)) < q:
            continue
        if len(T) > q:
            counts["vertical obstructions"] += 1
            continue
        if any((a[x][z], a[y][w]) not in T for (x, y), (z, w) in product(T, T)):
            counts["triple-sum obstructions"] += 1
            continue
        graph = dict(T)
        assert all(graph[a[i][j]] == a[graph[i]][graph[j]] for i, j in product(F, F))
        assert A <= T
        counts["two-dilate graphs"] += 1


def flags(counts):
    # Finite dual (F_2)^4. Compare a test integrated on a D fibre against
    # an independent H event with the unique Fourier translation rule.
    def orth(D, x):
        return all(not (bin(d & x).count("1") & 1) for d in D)

    def sign(i, x):
        return 1-2*(bin(i & x).count("1") & 1)

    space = range(16)
    rng = Random(77665)
    for k in range(5):
        D = set(range(1 << k))
        for _ in range(14):
            vectors = [((i << k) ^ rng.randrange(1 << k)) for i in
                       [1 << j for j in range(4-k)]]
            H = {0}
            for h in vectors:
                H |= {x ^ h for x in H}
            assert H & D == {0}
            h0 = rng.choice(sorted(H))
            e = rng.choice(space)
            test = [int(sign(h0, t) == sign(h0, e)) for t in space]
            for t, i in product(space, space):
                fibre = [x for x in space if orth(D, t ^ x)]
                matches = [h for h in H if (i ^ h) in D]
                assert len(matches) == 1
                h = matches[0]
                left = sum(sign(i, s)*test[s] for s in fibre)
                right = sign(i ^ h, t)*sum(sign(h, s)*test[s] for s in space)
                assert left*16 == right*len(fibre)
                counts["fibre character formulas"] += 1


if __name__ == "__main__":
    counts = Counter()
    for params in [(2, [0]), (3, [0]), (2, [1, 1]), (5, [0]), (7, [0]),
                   (2, [1, 1, 0]), (3, [1, 0]), (2, [1, 1, 0, 0])]:
        check_fields(Field(*params), counts)
    flags(counts)
    for name in sorted(counts):
        print(name, counts[name])
