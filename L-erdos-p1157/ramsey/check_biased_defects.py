"""Exact finite checks of biased-slices (2) and biased-defects (1).

Tests intermediate equalities. These sizes do not test limiting constants.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product, permutations
from random import Random


def slice_checks():
    # Two sites of two bits each, least significant pair first.
    uniform = range(16)
    w = ((1, 0, 3, 0), (0, 2, 0, 6))  # divided by 3
    assert sum(map(sum, w)) == 12
    value = [[(x >> (2*i)) & 3 for x in uniform] for i in range(2)]
    directions = ((1, 4), (2, 8), (3, 12))

    def subgroup(j, frozen):
        a, b = directions[j]
        return tuple(v for v in (0, a, b, a ^ b) if not v & frozen)

    def projection(g, frozen):
        steps = subgroup(2, frozen)
        return [sum(g[x ^ h] for h in steps) * (4 // len(steps)) for x in uniform]

    def moment_on_fiber(f, i, letter, frozen):
        # Literal three-direction cube with last increment zero on i.
        moves = [subgroup(j, frozen) for j in (0, 1)]
        last = subgroup(2, 3 << (2*i))
        s = 0
        for x in uniform:
            if value[i][x] == letter:
                for a, b, c in product(*moves, last):
                    s += (f[x]*f[x ^ a]*f[x ^ b]*f[x ^ a ^ b] *
                          f[x ^ c]*f[x ^ a ^ c]*f[x ^ b ^ c]*f[x ^ a ^ b ^ c])
        return F(s, 4*len(moves[0])*len(moves[1])*len(last))

    rng = Random(934)
    checks = Counter()
    for _ in range(80):
        f = [rng.choice((-1, 1)) for _ in uniform]
        for S in (1, 2, 3):
            selected = [i for i in range(2) if S & (1 << i)]
            frozen = sum(3 << (2*i) for i in selected)
            moves = [subgroup(j, frozen) for j in (0, 1)]
            squares = [0, 0]
            for a, b in product(*moves):
                g = [f[x]*f[x ^ a]*f[x ^ b]*f[x ^ a ^ b] for x in uniform]
                p = projection(g, 0)
                residual = []
                for i in selected:
                    pi = projection(g, 3 << (2*i))
                    residual.append([pi[x]-p[x] for x in uniform])
                    squares[i] += sum(w[i][value[i][x]] * pi[x]**2 for x in uniform)
                if len(selected) == 2:
                    assert sum(t*u for t, u in zip(*residual)) == 0
                    checks["orthogonal"] += 1
                assert sum(t*t for row in residual for t in row) <= 16*16
            for i in selected:
                direct = 0
                for t in range(4):
                    m = moment_on_fiber(f, i, t, frozen)
                    assert m >= moment_on_fiber(f, i, t, 3 << (2*i))
                    direct += F(w[i][t], 12) * m
                    checks["monotone"] += 1
                assert direct == F(squares[i], 3*16*16*len(moves[0])*len(moves[1]))
                checks["square"] += 1
    print("directional", dict(checks))


def match_checks():
    # Unrelated supports with nonuniform row, column and symbol laws.
    # A branch of mask size k has constant reference atom mass after summing orders.
    D = (((0, 0, 1),), ((1, 0, 0), (0, 1, 0)),
         ((0, 0, 1), (0, 1, 0), (1, 0, 0)), ((1, 1, 1), (0, 0, 1)))
    add = tuple((x, y, x ^ y) for x, y in product(range(2), repeat=2))
    n = 2**len(D)
    den = sum(map(len, D))
    for k in (1, 2):
        weighted = Counter()
        masklaw = Counter()
        for order in permutations(range(len(D)), k):
            mask = frozenset(order)
            prob = F(1)
            for i in order:
                prob *= F(len(D[i]), den)
            masklaw[mask] += prob
            choices = [D[i] if i in mask else add for i in range(len(D))]
            for i in choices:
                prob /= len(i)
            for row in product(*choices):
                r, c, s = tuple(zip(*row))
                weighted[r, c, s, mask] += prob
        norm = sum(masklaw.values())
        assert sum(weighted.values()) == norm
        assert len(set(weighted.values())) == 1
        by_symbol = defaultdict(list)
        for (r, c, s, J), weight in weighted.items():
            by_symbol[s].append((r, c, J, weight/norm))
        mass = Counter()
        pairs = Counter()
        tests = 0
        for s, terms in by_symbol.items():
            for (u, y, J, a), (x, v, K, b) in product(terms, repeat=2):
                mass[J, K] += n*a*b
                if J.isdisjoint(K):
                    p = tuple(i ^ j for i, j in zip(x, y))
                    j = tuple(i ^ h ^ l for i, h, l in zip(u, y, s))
                    z = tuple(i ^ h for i, h in zip(p, j))
                    assert all(x[i] == p[i] ^ y[i] and x[i] == z[i] ^ u[i] ^ s[i] for i in J)
                    private1 = tuple((u[i], y[i], s[i]) for i in sorted(J))
                    private2 = tuple((x[i], v[i], s[i]) for i in sorted(K))
                    pairs[J, K, private1, private2, z] += 1
                    tests += 1
        assert sum(mass.values()) == n * sum(sum(t[3] for t in ts)**2 for ts in by_symbol.values())
        for J, K in product(masklaw, repeat=2):
            if J.isdisjoint(K):
                assert mass[J, K] == masklaw[J]*masklaw[K]/norm**2
        assert set(pairs.values()) == {4**(len(D)-2*k)}
        assert len(pairs) == n * len({p[:-1] for p in pairs})
        print("common symbol", k, len(weighted), tests, sum(mass.values()))


if __name__ == "__main__":
    slice_checks()
    match_checks()
