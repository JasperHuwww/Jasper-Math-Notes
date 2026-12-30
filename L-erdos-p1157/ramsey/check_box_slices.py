"""Exact finite checks of box-slices.md and common-bilinear.md."""
from collections import Counter
from fractions import Fraction
from itertools import product
from random import Random

rng = Random(1157911)


def parity(x):
    return bin(x).count("1") & 1


def form(M, x, y):
    return sum(parity(r & y) for i, r in enumerate(M) if x >> i & 1) & 1


def rank(rows):
    pivots = {}
    for x in rows:
        while x:
            j = x.bit_length()
            if j not in pivots:
                pivots[j] = x
                break
            x ^= pivots[j]
    return len(pivots)


def alt(M):
    return [r ^ sum((s >> i & 1) << j for j, s in enumerate(M))
            for i, r in enumerate(M)]


def bilinear_checks(d):
    n = 1 << d
    V = range(n)
    count = 0
    for M in product(V, repeat=d):
        F = [[form(M, x, y) for y in V] for x in V]
        for x, u, y in product(V, repeat=3):
            v = u ^ x ^ y
            assert F[u][y] == F[x][y] ^ F[y][y] ^ F[v][u] ^ F[v][v] ^ F[v][x]
            count += 1
        if not any(alt(M)):
            q = [sum(((M[i] >> j) & 1) * (1 if i == j else 2)
                     for i in range(d) for j in range(i, d)
                     if (x >> i) & (x >> j) & 1) for x in V]
            assert all((q[x ^ y]-q[x]-q[y]-2*F[x][y]) % 4 == 0
                       for x, y in product(V, repeat=2))
    return count


def actual(b):
    def B(x, y):
        return x if x == y else x ^ y

    P = range(1, b+1)
    background = set()
    counts = Counter()
    laws = Counter()
    for x, u, y in product(P, repeat=3):
        v = B(x, B(u, y))
        cells = ((x, y), (u, v), (u, y), (x, v))
        flags = tuple(i for i, (a, c) in enumerate(cells) if a == c)
        counts[flags] += 1
        if not flags:
            background.add((x, u, y, v))
        else:
            for i, pair in enumerate(cells):
                if i not in flags:
                    laws[i, pair] += 1
    assert counts == Counter({(0, 1, 2, 3): b, (0, 1): b*(b-1),
                              (2,): b*(b-1), (3,): b*(b-1), (): b*(b-1)*(b-2)})
    assert len(laws) == 4*b*(b-1) and set(laws.values()) == {2}
    assert background == {(x, u, y, x ^ y ^ u) for x, y, u in product(P, repeat=3)
                          if x != y and u != y and x ^ y ^ u}
    return b**3


def freeze():
    # The cube uses base points encoded by x+4*y and two binary sites.
    V = range(4)
    cnt = 0
    for _ in range(24):
        F = [rng.choice((-1, 1)) for _ in range(16)]
        cubes = {}
        for g, h, k in product(V, repeat=3):
            a, b, c = g, h*4, k*5
            cubes[g, h, k] = sum(F[x]*F[x^a]*F[x^b]*F[x^c]*F[x^a^b]*
                                  F[x^a^c]*F[x^b^c]*F[x^a^b^c] for x in range(16))
        energy = {}
        for masks in product(V, repeat=3):
            terms = [v for dirs, v in cubes.items()
                     if all(not (d & m) for d, m in zip(dirs, masks))]
            energy[masks] = Fraction(sum(terms), len(terms)*16)
        for masks, value in energy.items():
            shared = masks[0] & masks[1] & masks[2]
            assert 0 <= energy[0, 0, 0] <= energy[shared, shared, shared] <= value <= 1
            for i in range(3):
                for bit in (1, 2):
                    larger = list(masks)
                    larger[i] |= bit
                    assert value <= energy[tuple(larger)]
                    cnt += 1
    return cnt


def squares():
    # Independent random unary signs and forms in dimension 3.
    d = 3
    V = range(1 << d)
    for _ in range(512):
        M = [[rng.randrange(8) for _ in range(d)] for _ in range(4)]
        fields = []
        for m in M:
            a, b, c = [[rng.choice((-1, 1)) for i in V] for _ in range(3)]
            fields.append([[a[x]*b[y]*c[x ^ y] * (-1)**form(m, x, y) for y in V] for x in V])
        F, G, H, W = fields
        val = sum(F[u][y]*G[x][y]*H[u][x^y^u]*W[x][x^y^u]
                  for x, y, u in product(V, repeat=3))
        ranks = [rank(alt([s ^ t for s, t in zip(m, n)])) for m in M for n in M]
        assert val**4 * (1 << max(ranks)) <= 512**4
    return 512


def patching():
    # Check the nine blocks also with high-rank changes on the omitted strips.
    n = 32
    mask = (1 << n)-1
    for _ in range(1024):
        J = [0]*4
        for i in range(n):
            J[rng.randrange(4)] |= 1 << i
        parts = [J[0], J[1], mask ^ J[0] ^ J[1]]
        I = rng.getrandbits(n)
        F = alt([rng.getrandbits(n) for _ in range(n)])
        anchors = []
        for j in J[:3]:
            a, b = rng.getrandbits(n), rng.getrandbits(n)
            noise = alt([b if a >> i & 1 else 0 for i in range(n)])
            allowed = mask ^ j
            anchors.append([(F[i] ^ noise[i]) & allowed if allowed >> i & 1 else 0
                            for i in range(n)])
        T = [0]*n
        for s, p in enumerate(parts):
            for t, q in enumerate(parts):
                z = next(z for z in range(3) if z != s and z != t and z < 2) if {s,t} != {0,1} else 2
                assert not J[z] & (p | q)
                for i in range(n):
                    if p >> i & 1:
                        T[i] |= anchors[z][i] & q
        assert not any(alt(T)) and all(not (r >> i & 1) for i, r in enumerate(T))
        assert rank([(F[i] ^ T[i]) & ~I for i in range(n) if not I >> i & 1]) <= 18
    return 1024


if __name__ == "__main__":
    print("bilinear", sum(bilinear_checks(d) for d in (1, 2, 3)))
    print("projective", sum(actual(b) for b in (3, 7, 15, 31)))
    print("freeze", freeze())
    print("squares", squares())
    print("patches", patching())
