"""Exact tests of the mixed polynomial and two-track identities.

The algebraic descent, boundary and monodromy arguments are not finite tests.
"""
from collections import Counter, defaultdict
from itertools import product
from math import gcd
from random import Random
from check_codex_affine_lines import Field


def run(field, i, j, count):
    K = field
    q, p, U, F = K.q, K.p, K.U, K.F
    P, Q = p**i, p**j
    add, sub, mul, inv = K.add, K.sub, K.mul, K.inv
    rng = Random(260729+q)
    g = gcd(P-1, Q-1)
    a0, b0 = (P-1)//g, (Q-1)//g

    def power(x, n):
        if not x:
            assert n >= 0
            return int(n == 0)
        t = 1
        e = n % (q-1)
        while e:
            if e % 2:
                t = mul[t][x]
            e //= 2
            x = mul[x][x]
        return t

    def summ(values):
        t = 0
        for z in values:
            t = add[t][z]
        return t

    def tr(x):
        y, t, n = x, 0, q
        while n > 1:
            t = add[t][y]
            y = power(y, p)
            n //= p
        assert t < p
        return t

    def mon(x, y, a, b):
        return mul[power(x, a)][power(y, b)]

    def w(x, y):
        return mon(x, y, P-1, Q-1)

    def word(x, y):
        return mul[mul[x][y]][sub[1][w(x, y)]]

    # c=1 on the enlarged pair variety. Zero letters are required for
    # this test, so this is not the Latin square in the counting theorem.
    edge = [(x, y) for x, y in product(U, repeat=2) if word(x, y) == 1]
    row_zero = {y: [x for x in U if word(x, y) == 0] for y in U}
    col_zero = {x: [y for y in U if word(x, y) == 0] for x in U}
    seen = 0
    pairs = [(x, y, xx, yy) for x, y in edge for xx, yy in edge if w(x, y) != w(xx, yy)]
    rng.shuffle(pairs)
    for x, y, xx, yy in pairs[:140]:
        if not (row_zero[y] and row_zero[yy] and col_zero[x]):
            continue
        b, bb = rng.choice(row_zero[y]), rng.choice(row_zero[yy])
        if not col_zero[b]:
            continue
        u = rng.choice([l for l in U if l != bb and col_zero[l]])
        v = rng.choice([l for l in U if l != u and l != xx])
        R = [(x, xx), (b, bb), (b, u), (x, u), (x, v)]
        tx = rng.choice(col_zero[x])
        C = [(y, yy), (rng.choice(col_zero[b]), 0),
             (0, rng.choice(col_zero[u])), (tx, 0), (tx, 0)]
        for position, (left, right) in enumerate(zip(R, R[1:]+R[:1])):
            assert mul[left[0]][right[1]] != mul[left[1]][right[0]]
            column = C[position]
            assert any(column)
            for k, row in enumerate((left, right)):
                assert word(row[0], column[0]) == word(row[1], column[1]) == int(position+k == 0)
            count["invertible adjacent pairs"] += 1
        t = mon(x, y, a0, b0)
        assert power(t, g) == w(x, y)
        assert power(x, b0-a0) == mul[power(mul[x][y], b0)][inv[t]]
        seen += 1
        for a, d in product(range(1, 7), repeat=2):
            def diff(row, col):
                return sub[mon(row[0], col[0], a, d)][mon(row[1], col[1], a, d)]
            lhs = summ(sub[diff(R[h], C[h])][diff(R[(h+1) % 5], C[h])]
                       for h in range(5))
            rhs = sub[sub[mon(x, y, a, d)][mon(b, y, a, d)]][
                sub[mon(xx, yy, a, d)][mon(bb, yy, a, d)]]
            assert lhs == rhs
            lam = rng.choice(U)
            lo, hi = power(lam, Q-1), power(lam, 1-P)
            lhs1 = sub[diff((mul[x][lo], mul[xx][lo]), (mul[y][hi], mul[yy][hi]))][
                diff((mul[b][lo], mul[bb][lo]), (mul[y][hi], mul[yy][hi]))]
            wt = (Q-1)*a-(P-1)*d
            assert lhs1 == mul[rhs][power(lam, wt)]
            count["specialized monomials"] += 1
    count["boards"] += seen
    # Check the derivative of each monomial on the critical locus supplied
    # by two opposite positions and affine zeros.
    for _ in range(80):
        x, y = rng.choice(U), rng.choice(U)
        lam = rng.choice(U)
        xx, yy = mul[x][power(lam, Q-1)], mul[y][power(lam, 1-P)]
        assert w(x, y) == w(xx, yy)
        for e, h in product(range(-1, 5), range(-1, 4)):
            if min(e+(P-1)*h, e+(Q-1)*h) <= 0:
                continue
            def deriv(x, y):
                z, t = mul[x][y], w(x, y)
                return mul[mul[power(z, e)][power(t, h)]][add[h % p][mul[(e-h) % p][t]]]
            assert deriv(xx, yy) == mul[deriv(x, y)][power(lam, e*(Q-P))]
            count["weighted differentials"] += 1

    # Frobenius coalescence and zero-weight reduction in the prime field.
    def split(n):
        assert n
        k = 0
        while n % p == 0:
            n //= p
            k += 1
        return n, k

    roots = {power(z, p): z for z in F}
    for _ in range(120):
        x, y, lam = rng.choice(U), rng.choice(U), rng.choice(U)
        xx, yy = mul[x][power(lam, Q-1)], mul[y][power(lam, 1-P)]
        poly = [(rng.choice(U), rng.randrange(1, 12), rng.randrange(1, 12))
                for _ in range(8)]
        poly += [(rng.choice(U), a0*e, b0*e) for e in (1, p, p*p, p+1)]
        raw = summ(mul[z][mon(xx, yy, a, b)] for z, a, b in poly)
        weights = [(Q-1)*a-(P-1)*b for z, a, b in poly]
        J = max([i]+[split(wt)[1] for wt in weights if wt])
        comb = defaultdict(int)
        zero = defaultdict(int)
        for (z, a, b), wt in zip(poly, weights):
            if wt:
                f, h = split(wt)
                term = power(mul[z][mon(x, y, a, b)], p**(J-h))
                comb[f] = add[comb[f]][term]
            else:
                assert a % a0 == b % b0 == 0 and a//a0 == b//b0
                f, h = split(a//a0)
                for _ in range(h):
                    z = roots[z]
                zero[f] = add[zero[f]][z]
        out = summ(mul[z][power(lam, f*p**J)] for f, z in comb.items())
        t = mon(x, y, a0, b0)
        out = add[out][summ(mul[z][power(t, f)] for f, z in zero.items())]
        assert tr(out) == tr(raw)
        count["trace reductions"] += 1
    for z in F:
        hist = Counter(tr(sub[v][z]) for v in F)
        assert len(hist) == p
        sizes = Counter(add[sub[power(t, p)][t]][z] for t in F)
        assert all(sizes[j] == (p if tr(j) == tr(z) else 0) for j in F)
        count["trace fibres"] += q
    count["fields"] += 1


if __name__ == "__main__":
    total = Counter()
    for p, poly, i, j in [(3, [1, 0], 1, 2), (3, [1, 2, 0], 1, 2),
                          (2, [1, 1, 0, 0], 2, 4), (2, [1, 1, 0, 0, 0, 0], 2, 4),
                          (5, [2, 0], 1, 2)]:
        run(Field(p, poly), i, j, total)
    assert total["boards"] >= 100
    print(dict(total))
