"""Small exact checks for rational translations and character transfer.

These checks do not infer any Galois action or asymptotic gap from data.
"""
from collections import Counter
from itertools import product
from random import Random
from check_codex_affine_lines import Field

rng = Random(737355)
total = Counter()


def field_tests(K, i, j):
    m, p, U = K.q-1, K.p, K.U
    a, d, mul, inv = K.add, K.sub, K.mul, K.inv
    P, Q = p**i, p**j

    def power(x, n):
        y = 1
        for _ in range(n % m):
            y = mul[y][x]
        return y

    mu = {t for t in U if power(t, Q//P-1) == 1}
    forb = {mul[power(x, P-1)][power(y, Q-1)] for x, y in product(U, repeat=2)}
    c = next(t for t in U if t not in forb)
    h = {s: {} for s in U}
    for x, y in product(U, repeat=2):
        s = d[mul[x][y]][mul[c][mul[power(x, P)][power(y, Q)]]]
        h[s][x] = y
    assert all(len(set(f.values())) == m for f in h.values())

    def ok(x, y):
        return mul[x][inv[y]] not in mu

    pairs = [(x, y) for x, y in product(U, repeat=2) if ok(x, y)]
    idx = {pair: j for j, pair in enumerate(pairs)}
    nbr = [[idx[h[s][x], h[s][y]] for s in U] for x, y in pairs]
    neigh = [set(lst) for lst in nbr]
    assert all(len(lst) == m for lst in neigh)
    for x, y in pairs:
        assert sum(ok(x, z) and ok(y, z) for z in U) == m-2*len(mu)
        for t in U:
            z, w = mul[x][t], mul[y][t]
            val = len(neigh[idx[x, y]] & neigh[idx[z, w]])
            assert val == (m if power(t, P-1) == 1 else 0)
            total["proportional codegrees"] += 1
    for _ in range(6000):
        k, l = rng.randrange(len(pairs)), rng.randrange(len(pairs))
        x, y = pairs[k]
        z, w = pairs[l]
        if mul[x][w] != mul[y][z]:
            assert len(neigh[k] & neigh[l]) <= Q**2
            total["independent pairs"] += 1

    # A vertex sum has pair phases with the claimed triple consistency.
    f = [[rng.randrange(p) for _ in K.F] for _ in range(3)]
    const = rng.randrange(p)
    for _ in range(4000):
        s = rng.choice(U)
        x, y, z = [rng.choice(U) for _ in range(3)]
        if not (ok(x, y) and ok(x, z) and ok(y, z)):
            continue
        def value(t):
            return f[0][t]-f[1][h[s][t]]+f[2][s]
        def left(t, v):
            return f[0][t]-f[0][v]+const
        def right(t, v):
            return f[1][h[s][t]]-f[1][h[s][v]]+const
        assert value(x)-value(y) == left(x, y)-right(x, y)
        assert left(x, y)+left(y, z)-left(x, z) == const
        assert right(x, y)+right(y, z)-right(x, z) == const
        total["triple identities"] += 1
    if K.q != 9:
        return
    # Path sums in the Eisenstein integers, represented by cyclotomic
    # histograms. Compare HS squares for lengths 2,4,5, including adjoints.
    assert p == 3
    for mode in range(3):
        weights = {(x, s): (0 if mode == 0 else
                            f[0][x]-f[1][h[s][x]]+f[2][s]
                            + (rng.randrange(3) if mode == 2 else 0))
                   for x in U for s in U}
        steps = [[], []]
        for k, (x, y) in enumerate(pairs):
            for s, l in zip(U, nbr[k]):
                e = (weights[x, s]-weights[y, s]) % p
                steps[0].append((k, l, e))
                steps[1].append((l, k, -e))
        n = len(pairs)
        cur = [[[int(k == l), 0, 0] for l in range(n)] for k in range(n)]
        vals = {}
        for length in range(1, 6):
            nxt = [[[0, 0, 0] for _ in pairs] for _ in pairs]
            for k, l, e in steps[(length-1) % 2]:
                for source in range(n):
                    for r in range(p):
                        nxt[source][l][(r+e) % p] += cur[source][k][r]
            cur = nxt
            if length in (2, 4, 5):
                vals[length] = sum(x*x+y*y+z*z-x*y-y*z-z*x
                                   for row in cur for x, y, z in row)
                total["even trace moments"] += 1
        if mode == 0:
            plain = vals
            assert plain[2] == sum(len(i & j)**2 for i, j in product(neigh, repeat=2))
        if mode == 1:
            assert vals == plain
        for l in vals:
            assert 0 <= vals[l] <= plain[l]
        assert vals[5] <= m*m*vals[4]
    total["pair marginal vertices"] += len(pairs)


def character_fit():
    for k in range(1, 6):
        n = 1 << k
        for _ in range(200):
            f = [rng.choice([-1, 1]) for _ in range(n)]
            fourier = [sum((-1)**bin(i & j).count("1")*f[j] for j in range(n))
                       for i in range(n)]
            triple = sum(f[x]*f[y]*f[x ^ y] for x, y in product(range(n), repeat=2))
            assert sum(v**3 for v in fourier) == n*triple
            assert sum(v*v for v in fourier) == n*n
            assert triple <= n*max(fourier)
            total["pointwise Fourier fits"] += 1
    for order, z in ((4, 2), (8, 2), (8, 4), (9, 3), (12, 4), (15, 5)):
        size = order//z
        rep = [i+z*rng.randrange(size) for i in range(z)]
        for u, v, b in product(range(order), range(order), range(size)):
            x, y, s = u % z, v % z, (v-u) % z
            carry = (rep[y]-rep[x]-rep[s]) % order
            assert carry % z == 0
            actual = ((v-u-z*b-rep[s]) % order)//z
            yi = ((v-rep[y]+carry) % order)//z
            xi = ((u-rep[x]) % order)//z
            assert actual == (yi-xi-b) % size
            total["quotient carries"] += 1
        for alpha, beta, gamma in product(range(size), repeat=3):
            fourth = (alpha+beta-gamma) % order
            assert (alpha+beta-gamma-fourth) % order == 0
            assert fourth % size == (alpha+beta-gamma) % size
            total["balanced extensions"] += 1


def noise():
    # The designated phase is unbiased on distinct cells. One fair shift
    # per base cell is reused for every projected lift coordinate.
    for order, z in ((4, 2), (8, 2), (8, 4), (9, 3), (12, 4), (15, 5)):
        size = order//z
        for _ in range(50):
            lifts = [rng.randrange(order) for j in range(4)]
            exps = [rng.randrange(order) for j in range(3)]
            exps.append((exps[0]+exps[1]-exps[2]) % order)
            coeff = [exps[0], exps[1], -exps[2], -exps[3]]
            shift = sum(i*j for i, j in zip(coeff, lifts)) % order
            hist = Counter(sum(a*(b+z*t) for a, b, t in zip(coeff, lifts, choices)) % order
                           for choices in product(range(size), repeat=4))
            if all(a % size == 0 for a in coeff):
                assert hist == Counter({shift: size**4})
                quotient = sum(a//size*(b % z) for a, b in zip(coeff, lifts)) % z
                assert quotient*size == shift
                total["quotient sectors"] += 1
            else:
                assert len(hist) > 1 and len(set(hist.values())) == 1
                assert all(hist[(j+z*a) % order] == hist[j] for a in coeff for j in range(order))
                total["noise sectors"] += 1
    assert 2*7**8 < 8**8
    for m in range(2, 20):
        for _ in range(60):
            signs = [[rng.choice([1, 1, 1, -1]) for _ in range(m)] for s in range(m)]
            pairing = sum(u*v for row in signs for u in row for v in row)
            assert m*pairing >= sum(map(sum, signs))**2
            total["biased pairings"] += 1


if __name__ == "__main__":
    for p, poly, i, j in [(3, [1, 0], 1, 2), (3, [1, 2, 0], 1, 2),
                          (2, [1, 1, 0, 0], 2, 4), (2, [1, 1, 0, 0, 0, 0], 2, 4),
                          (5, [2, 0], 1, 2)]:
        field_tests(Field(p, poly), i, j)
    character_fit()
    noise()
    print(dict(total))
