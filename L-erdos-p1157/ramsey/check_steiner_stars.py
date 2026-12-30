"""Independent incidence tests for steiner-stars.md. Small base systems only."""
from itertools import combinations, product
from random import Random

rng = Random(11571043)


def binary(k):
    V = tuple(range(1, 2**k))
    return V, lambda x, y: x ^ y


def affine(k):
    V = tuple(product(range(3), repeat=k))
    return V, lambda x, y: tuple((-i-j) % 3 for i, j in zip(x, y))


def cyclic13():
    V = tuple(range(13))
    third = {}
    for a in range(13):
        for i, j in ((1, 4), (2, 7)):
            b = (a, (a+i) % 13, (a+j) % 13)
            for x, y in combinations(b, 2):
                z, = set(b) - {x, y}
                assert (x, y) not in third
                third[x, y] = third[y, x] = z
    return V, lambda x, y: third[x, y]


def bit():
    return rng.randrange(2)


def xor(values):
    value = 0
    for v in values:
        value ^= v
    return value


def run(V, F, repetitions):
    def block(x, y):
        return tuple(sorted((x, y, F(x, y))))

    base = sorted({block(x, y) for x, y in combinations(V, 2)})
    assert len(base)*6 == len(V)*(len(V)-1)
    pairs = {z: [tuple(t for t in B if t != z) for B in base if z in B] for z in V}
    for v in V:
        rng.shuffle(pairs[v])
        assert sorted(x for a in pairs[v] for x in a) == [x for x in V if x != v]
    alpha = {}
    for x, u in combinations(V, 2):
        for z in V:
            if z in block(x, u) or (z, x, u) in alpha:
                continue
            queue = [(z, bit())]
            while queue:
                s, h = queue.pop()
                if (s, x, u) in alpha:
                    assert alpha[s, x, u] == h
                    continue
                alpha[s, x, u] = alpha[s, u, x] = h
                queue.extend((F(p, s), h ^ 1) for p in (x, u))
    assert len(alpha) == len(V)*(len(V)-1)*(len(V)-3)

    def pred(C, p, x):
        B = block(p, x)
        i = B.index(p)
        k = [y for y in B if y != p].index(x)
        return (C[i+2] >> k) & 1 if i < 2 else ((C[2] ^ C[3]) >> k) & 1

    def star(z, a, r):
        return ('p', r, a)

    def keys(p):
        return ([(i, x) for i in range(3) for x in V if x != p] +
                [star(p, a, r) for a in pairs[p][:-1] for r in (0, 1)] + ['pad'])

    coord = {p: keys(p) for p in V}
    assert all(len(set(k)) == 4*len(V)-5 for k in coord.values())

    def point(p):
        return {key: bit() for key in coord[p]}

    def colour(x, X, y, Y):
        B = block(x, y)
        l = [None]*3
        for p, P in ((x, X), (y, Y)):
            v, w = [t for t in B if t != p]
            l[B.index(p)] = P[2, v] + 2*P[2, w]
        l[l.index(None)] = xor(t for t in l if t is not None)
        return (X[0, y] ^ Y[0, x], X[1, y] ^ Y[1, x], *l[:2])

    def complete(x, X, y, Y):
        z = F(x, y)
        B = block(x, y)
        C = colour(x, X, y, Y)
        values = {x: X, y: Y, z: {}}
        Z = values[z]
        Z['pad'] = X['pad'] ^ Y['pad']
        for p in (x, y):
            Z[2, p] = pred(C, z, p)
            for i in (0, 1):
                Z[i, p] = C[i] ^ values[p][i, z]
        for u in V:
            if u not in B:
                Z[2, u] = 1 ^ X[2, u] ^ Y[2, u] ^ xor(pred(C, p, u) for p in B)
        for t in B:
            a = tuple(p for p in B if p != t)
            for r in (0, 1):
                diffs = {a: 0}
                for c in pairs[t]:
                    if a == c:
                        continue
                    reverse = pairs[t].index(a) > pairs[t].index(c)
                    rhs = int(not reverse)
                    missing = None
                    for k, p in enumerate(a):
                        u = c[k ^ r]
                        i = alpha[t, p, u]
                        if reverse:
                            rhs ^= C[i]
                        if p == z:
                            missing = (i, u)
                        else:
                            rhs ^= values[p][i, u]
                    if t == z:
                        diffs[c] = rhs
                    else:
                        assert missing is not None and missing not in Z
                        Z[missing] = rhs ^ values[t].get(star(t, a, r), 0) ^ values[t].get(star(t, c, r), 0)
                if t == z:
                    for c in pairs[t][:-1]:
                        Z[star(t, c, r)] = diffs[c] ^ diffs[pairs[t][-1]]
        assert set(Z) == set(coord[z])
        return Z

    inverse = sails = crosses = 0
    for B in base:
        for i in range(repetitions):
            x, y, z = rng.sample(B, 3)
            X, Y = point(x), point(y)
            Z = complete(x, X, y, Y)
            D = {x: X, y: Y, z: Z}
            C = colour(x, X, y, Y)
            for p in B:
                for q in B:
                    if q != p:
                        assert colour(p, D[p], q, D[q]) == C
                        assert complete(p, D[p], q, D[q]) == D[F(p, q)]
                        inverse += 1
            for u in V:
                if u not in B:
                    # Even a perfectly chosen common centre cannot fix a wrong spoke bit.
                    assert any(D[p][2, u] != pred(C, p, u) for p in B)
                    sails += 1
    for z in V:
        for a, c in combinations(pairs[z], 2):
            for i in range(repetitions):
                Z = point(z)
                # Condition the same actual pivot on feasible colours in BOTH blocks.
                C = (bit(), bit(), rng.randrange(4), rng.randrange(4))
                D = {z: Z}
                for x, y in (a, c):
                    X = point(x)
                    for w in (x, y):
                        Z[2, w] = pred(C, z, w)
                    for w in (z, y):
                        X[2, w] = pred(C, x, w)
                    for j in (0, 1):
                        X[j, z] = C[j] ^ Z[j, x]
                    D[x] = X
                for x, y in (a, c):
                    D[y] = complete(z, Z, x, D[x])
                    assert colour(x, D[x], y, D[y]) == C
                matches = 0
                for x in a:
                    for u in c:
                        W = complete(x, D[x], u, D[u])
                        matches += colour(x, D[x], u, D[u]) == C
                        assert colour(x, D[x], F(x, u), W) == colour(x, D[x], u, D[u])
                assert matches <= 1
                for r in (0, 1):
                    assert 1 == xor(colour(x, D[x], u, D[u])[alpha[z, x, u]] ^ C[alpha[z, x, u]]
                                    for x, u in zip(a, c[::1-2*r]))
                    crosses += 1
    print(len(V), inverse, sails, crosses)
    return inverse, sails, crosses


if __name__ == '__main__':
    counts = [run(*data, repetitions) for data, repetitions in (
        (binary(2), 64), (binary(3), 64), (affine(2), 32), (cyclic13(), 16),
        (binary(4), 16), (affine(3), 3), (binary(5), 2))]
    print('Totals for oriented completions, external sail tests and disjoint matchings',
          *(sum(col) for col in zip(*counts)))

