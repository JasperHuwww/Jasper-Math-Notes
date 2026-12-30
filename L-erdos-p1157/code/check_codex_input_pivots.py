"""Finite identities for input-boundary, input-monodromy, input-spectrum
and input-tag-discrepancy. No tests for geometric irreducibility.
"""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd
from random import Random

from check_codex_affine_lines import Field

counts = Counter()
rng = Random(19776531)


def setup(K):
    m = K.mul

    def power(x, n):
        y = 1
        while n:
            if n % 2:
                y = m[y][x]
            x = m[x][x]
            n //= 2
        return y

    def add(*xs):
        y = 0
        for x in xs:
            y = K.add[y][x]
        return y

    return power, add


def exponents():
    for p, k, i, j in product((2, 3, 5, 7), range(1, 21), range(1, 10), range(1, 10)):
        if i == j:
            continue
        P, Q = p**i, p**j
        e = Fraction(1-P, Q-1)
        assert e != -1-e and e != e*Q/P and -1-e != (-1-e)/P
        assert (e == (-1-e)/P) == (e*Q/P == -1-e) == (Q == P*P)
        counts["exponent lists"] += 1
        if Q != P*P:
            continue
        n = p**k-1
        g = gcd(n, P-1)
        for a in range(1, min(g, 67)):
            # Odd-characteristic exponent of -1, or zero in characteristic two.
            exceptional = (a+(n//2 if p % 2 else 0)) % g == 0
            rational = (a*(P+1)) % gcd(n, Q-1) == 0
            assert exceptional == rational
            if exceptional:
                assert p % 2 and gcd(n, Q-1) == g
            counts["cyclic classes"] += 1


def translations(K, P):
    power, add = setup(K)
    m, sub = K.mul, K.sub
    assert P*P == K.q and K.p % 2 == 1

    def L(t):
        result = 0
        u = 1
        while u < P:
            result = add(result, power(t, u))
            u *= K.p
        return result

    for A in K.U:
        if add(A, power(A, P)):
            continue
        got = set()
        for x, y in product(K.F, repeat=2):
            u = m[A][m[power(x, P)][y]]
            v = m[A][m[power(y, P)][x]]
            lhs = m[A][sub[power(add(y, x), P+1)][power(y, P+1)]]
            rhs = add(sub[u][power(u, P)], m[A][power(x, P+1)])
            assert lhs == rhs
            assert sub[L(u)][power(L(u), K.p)] == sub[u][power(u, P)]
            got.add(sub[L(u)][L(v)])
            counts["translation comparisons"] += 1
        assert len(got) == K.p
        counts["nonzero commutator images"] += 1


def table(K, i, j):
    p, U, m, sub = K.p, K.U, K.mul, K.sub
    P, Q = p**i, p**j
    power, add = setup(K)
    forbidden = {m[power(x, P-1)][power(y, Q-1)] for x, y in product(U, repeat=2)}
    allowed = [x for x in U if x not in forbidden]
    assert allowed
    # One example of each sign class present.
    examples = {}
    for c in allowed:
        t = next((t for t in U if power(t, P-1) == sub[0][c]), None)
        examples[bool(t and Q == P*P)] = (c, t)
    for exc, (c, t) in examples.items():
        def M(x, y):
            return sub[m[x][y]][m[c][m[power(x, P)][power(y, Q)]]]

        def trace(x):
            terms = [x]
            y = p
            while y < K.q:
                terms.append(power(x, y))
                y *= p
            return add(*terms)

        if exc:
            tags = {y: {v: trace(m[t][m[power(y, P)][v]]) for v in U} for y in U}

        def tag(y, v):
            return tags[y][v]

        T = {x: {y: M(x, y) for y in U} for x in U}
        inv = {x: {v: y for y, v in T[x].items()} for x in U}
        assert all(set(I) == set(U) for I in inv.values())
        invx = {y: {T[x][y]: x for x in U} for y in U}
        assert all(set(I) == set(U) for I in invx.values())
        if Q == P*P:
            assert exc == any(power(t0, Q-1) == power(K.inv[c], P+1) for t0 in U)
        if exc:
            counts["exceptional tables"] += 1
        else:
            counts["ordinary tables"] += 1
        phase = {}
        if exc:
            for a, y in product(U, repeat=2):
                v = m[t][m[a][power(y, P+1)]]
                phase[a, y] = trace(add(v, v))
        for a, y, z in product(U, repeat=3):
            b = invx[z][T[a][y]]
            pasch = T[a][z] == T[b][y]
            assert pasch == (y == z or (y == sub[0][z] and a == sub[0][b]))
            counts["opposite comparisons"] += 1
            if exc:
                assert tag(y, T[a][z]) == tag(z, T[a][y])
                assert tag(y, T[a][y]) == phase[a, y]
                counts["tag identities"] += 1

        # Test both forward and reverse readings on the very same word.
        for sample in range(160):
            w = [rng.choice(U) for _ in range(10)]
            if sample % 5 == 0:
                w[5:] = w[:5][::-1]
            a, b = w[::2], w[1::2]
            R, C = [], []
            for x in U:
                y, v, z = [x], x, []
                for A, B in zip(a, b):
                    y.append(inv[B][T[A][y[-1]]])
                    z.append(inv[A][v])
                    v = T[B][z[-1]]
                if y[-1] == x:
                    R.append(y[:-1])
                if v == x:
                    C.append(z)
            for vecs, transpose in ((R, False), (C, True)):
                for v in vecs:
                    for l in range(5):
                        r = (l-1 if transpose else l+1) % 5
                        B = b[r if transpose else l]
                        assert T[a[l]][v[l]] == T[B][v[r]]
                        counts["cyclic entries"] += 1
            if Q == P*P and R and C:
                for _ in range(10):
                    y, z = rng.choice(R), rng.choice(C)
                    terms = [m[power(z[l], P)][sub[m[a[l]][y[l]]][m[b[l]][y[(l+1) % 5]]]]
                             for l in range(5)]
                    I = add(*terms)
                    assert m[power(I, Q)][power(c, P+1)] == I
                    counts["pairing identities"] += 1
                    counts["nonzero pairings"] += int(bool(I))
            if exc:
                for y in R:
                    lhs, rhs = 0, 0
                    for l, (A, B) in enumerate(zip(a, b)):
                        z = y[(l+1) % 5]
                        lhs = add(lhs, sub[tag(y[l], T[A][y[l]])][tag(z, T[B][z])])
                        rhs = add(rhs, m[t][sub[m[A][power(y[l], P+1)]][m[B][power(z, P+1)]]])
                    assert lhs == trace(add(rhs, rhs))
                    counts["return phases"] += 1


if __name__ == "__main__":
    exponents()
    translations(Field(3, [1, 0]), 3)
    translations(Field(3, [2, 1, 0, 0]), 9)
    for K, ij in [(Field(3, [1, 0]), [(1, 2), (2, 1)]),
                  (Field(3, [1, 2, 0]), [(1, 2), (2, 1), (2, 4), (1, 3)]),
                  (Field(5, [1, 1, 0]), [(1, 2), (2, 1)]),
                  (Field(2, [1, 1, 0, 0]), [(2, 4), (4, 2)])]:
        for i, j in ij:
            table(K, i, j)
    print(dict(counts))
    assert counts["nonzero pairings"] and counts["exceptional tables"]
