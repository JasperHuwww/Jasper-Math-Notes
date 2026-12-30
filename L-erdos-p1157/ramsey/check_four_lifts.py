"""Independent finite tests for steiner-stars sections 7 to 10."""
from itertools import combinations
from collections import defaultdict
from random import Random

rng = Random(11571045)


def parity(x):
    return bin(x).count("1") % 2


def block(x, y):
    return tuple(sorted((x, y, x ^ y)))


def direction(p, u):
    B = block(p, u)
    return int(B[(B.index(p)+1) % 3] != u)


def plane_tests(k, trials):
    V = range(1, 2**k)
    blocks = sorted({block(x, y) for x, y in combinations(V, 2)})
    D = 3*(len(V)-1)+k
    assert D >= 8
    lifts = {}
    basis = {}
    for h in V:
        groups = defaultdict(list)
        for B in blocks:
            if h not in B:
                groups[tuple(sorted(min(p, p ^ h) for p in B))].append(B)
        for lines in groups.values():
            assert len(lines) == 4
            rng.shuffle(lines)
            for i, B in enumerate(lines):
                lifts[B, h] = i
            for B, E in combinations(lines, 2):
                z, = set(B) & set(E)
                assert {p ^ h for p in B if p != z} == set(E)-{z}
    for B in blocks:
        U = {0, *B}
        rest = []
        order = list(V)
        rng.shuffle(order)
        for u in order:
            if u not in U:
                U |= {u ^ v for v in U}
                rest.append(u)
        assert len(rest) == k-2
        basis[B] = rest

    # Store the selected four bits at p towards u in the order A0,A1,L,g.
    def random_point():
        return (rng.randrange(2**k), rng.getrandbits(len(V)+1),
                rng.getrandbits(2*(len(V)+1)))

    def clean(p, P):
        g, l, a = P
        return g, l & ~(1 | (1 << p)), a & ~(3 | (3 << (2*p)))

    def reading(P, u):
        g, l, a = P
        return ((a >> (2*u)) & 3) | (((l >> u) & 1) << 2) | (parity(g & u) << 3)

    def transfer(p, u, bits, C):
        return ((bits ^ C) & 3) | ((((bits >> 3) ^ (C >> (2+direction(u, p)))) & 1) << 2) | (
            (((bits >> 2) ^ (C >> (2+direction(p, u)))) & 1) << 3)

    def colour(x, X, y, Y):
        a = reading(X, y)
        b = reading(Y, x)
        return ((a ^ b) & 3) | ((((a >> 2) ^ (b >> 3)) & 1) << (2+direction(x, y))) | (
            (((b >> 2) ^ (a >> 3)) & 1) << (2+direction(y, x)))

    def solve(x, X, y, Y, chosen=None):
        B = block(x, y)
        z = x ^ y
        C = colour(x, X, y, Y)
        g, l, a = 0, 0, 0
        data = {x: transfer(x, z, reading(X, z), C),
                y: transfer(y, z, reading(Y, z), C)}
        # Enumerate functionals instead of using an inversion algorithm.
        gs = [v for v in range(2**k) if all(parity(v & p) == data[p] >> 3 for p in (x, y))
              and all(not parity((v ^ X[0] ^ Y[0]) & p) for p in basis[B])]
        assert len(gs) == 1
        g = gs[0]
        for u in V:
            if u == z:
                continue
            if u in B:
                l |= ((data[u] >> 2) & 1) << u
                a |= (data[u] & 3) << (2*u)
            else:
                h = u ^ z
                q = lifts[B, h] ^ reading(X, x ^ h) ^ reading(Y, y ^ h)
                a |= (q & 3) << (2*u)
                w = 1 ^ ((X[1] ^ Y[1]) >> u)
                for p in B:
                    w ^= C >> (2+direction(p, u))
                l |= (w & 1) << u
        return (g, l, a)

    def adjust(p, P, u, bits):
        g, l, a = P
        if parity(g & u) != bits >> 3:
            g ^= u & -u
        return (g, (l & ~(1 << u)) | (((bits >> 2) & 1) << u),
                (a & ~(3 << (2*u))) | ((bits & 3) << (2*u)))

    inv = sails = matchings = pasches = 0
    for _ in range(trials):
        x, y = rng.sample(V, 2)
        z = x ^ y
        B = block(x, y)
        X, Y = clean(x, random_point()), clean(y, random_point())
        Z = solve(x, X, y, Y)
        P = {x: X, y: Y, z: Z}
        C = colour(x, X, y, Y)
        for p in B:
            for q in B:
                if p != q:
                    assert colour(p, P[p], q, P[q]) == C
                    assert solve(p, P[p], q, P[q]) == P[p ^ q]
                    inv += 1
        for u in V:
            if u in B:
                continue
            expected = [transfer(p, u, reading(P[p], u), C) >> 3 for p in B]
            assert sum(expected) % 2 == 1
            sails += 1
        if k > 2:
            u = rng.choice([p for p in V if p not in B])
            v = u ^ z
            U = adjust(u, clean(u, random_point()), z, transfer(z, u, reading(Z, u), C))
            W = solve(z, Z, u, U)
            assert colour(u, U, v, W) == C
            assert sum(colour(p, P[p], q, Q) == C for p in (x, y)
                       for q, Q in ((u, U), (v, W))) <= 1
            for p, q in ((x, y), (y, x)):
                h = p ^ u
                assert (colour(p, P[p], u, U) ^ colour(q, P[q], v, W)) & 3 == (
                    lifts[B, h] ^ lifts[block(u, v), h]) != 0
                matchings += 1
        # Perturb one of the free coordinates, staying in the same subtable.
        if k > 2:
            w = rng.choice([p for p in V if p not in B])
            X2 = (X[0], X[1] ^ (1 << w), X[2])
            Y2 = solve(x, X2, z, Z)
            assert Y2 != Y
            assert solve(x, X, y, Y2) == solve(x, X2, y, Y) != Z
            assert colour(x, X, y, Y2) == colour(x, X2, y, Y) == C
            pasches += 1
    return inv, sails, matchings, pasches


if __name__ == '__main__':
    counts = [plane_tests(k, 400) for k in range(2, 7)]
    print('Oriented inverses, sail obstructions, opposite pairings, actual Pasches',
          *(sum(col) for col in zip(*counts)))

