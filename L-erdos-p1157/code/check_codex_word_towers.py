"""Exact finite checks for the word and lifting identities. Python 3.9+."""

from collections import Counter
from itertools import permutations, product
from random import Random


def conjugation():
    def mul(g, h):
        return tuple(g[i] for i in h)

    def inv(g):
        return tuple(g.index(i) for i in range(len(g)))

    total = wrong = 0
    for degree in [3, 4]:
        group = list(permutations(range(degree)))
        for h, t in product(group, repeat=2):
            z = mul(inv(t), mul(inv(h), t))
            assert mul(z, inv(t)) == inv(mul(h, t))
            wrong += mul(t, mul(inv(h), inv(t))) != z
            total += 1
    assert wrong
    print("Inverse shift multipliers", total, "reversed conjugations rejected", wrong)


def twisted():
    near = list(product(range(3), repeat=3))
    far = [(i, u, v) for i in range(2) for u, v in product([1, -1], repeat=2)]
    identity = (0, 0, 0), (0, 1, 1)

    def action(g, a):
        i, u, v = g
        return u*a[i] % 3, v*a[1-i] % 3, (-1)**i*u*v*a[2] % 3

    def times(a, b):
        return ((a[0]+b[0]) % 3, (a[1]+b[1]) % 3,
                (a[2]+b[2]+a[0]*b[1]-a[1]*b[0]) % 3)

    def compose(g, h):
        i, u, v = g
        return i ^ h[0], u*h[1+i], v*h[2-i]

    def product_pair(a, b):
        return times(a[0], action(a[1], b[0])), compose(a[1], b[1])

    group = list(product(near, far))
    inverse = {a: next(b for b in group if product_pair(a, b) == identity)
               for a in group}
    assert all(product_pair(b, a) == identity for a, b in inverse.items())
    for g, a, b in product(far, near, near):
        assert action(g, times(a, b)) == times(action(g, a), action(g, b))
    for g, h, a in product(far, far, near):
        assert action(compose(g, h), a) == action(g, action(h, a))
    rng = Random(541013)
    total = negative = 0
    for _ in range(5000):
        inputs = [rng.choice(group) for _ in range(3)]
        for _ in range(2):
            start = rng.choice(group)
            for _ in range(3):
                actual = start
                a, q = start
                for _ in range(rng.randrange(12)):
                    h, g = letter = rng.choice(inputs)
                    if rng.randrange(2):
                        actual = product_pair(actual, inverse[letter])
                        q = compose(q, inverse[letter][1])
                        a = times(a, action(q, tuple(-x % 3 for x in h)))
                        negative += 1
                    else:
                        actual = product_pair(actual, letter)
                        a = times(a, action(q, h))
                        q = compose(q, g)
                assert actual == (a, q)
                total += 1
    print("Twisted slots", total, "inverse occurrences", negative)


def supplement():
    # Coordinates on the central product of C8 and D8 times C3 semidirect C2.
    group = list(product(range(8), range(2), range(2), range(3), range(2)))
    one = group[0]

    def mul(g, h):
        i, a, b, x, r = g
        j, c, d, y, s = h
        return (i+j+4*b*c) % 8, a ^ c, b ^ d, (x+(-1)**r*y) % 3, r ^ s

    def fiber(g):
        return g[0] % 2, g[4]

    inv = {g: next(h for h in group if mul(g, h) == one) for g in group}
    factors = [
        [g for g in group if g[0] % 4 == g[3] == g[4] == 0],
        [g for g in group if g[0] % 2 == g[1] == g[2] == g[3] == g[4] == 0],
        [g for g in group if g[0] == g[1] == g[2] == g[4] == 0],
    ]
    supplement = [g for g in group if g[1] == g[2] == g[3] == 0]
    for part in factors + [supplement]:
        assert all(mul(g, h) in part for g, h in product(part, repeat=2))
    for j, part in enumerate(factors):
        assert all(mul(mul(h, g), inv[h]) in part for g, h in product(part, group))
        for earlier in factors[:j]:
            assert all(mul(g, h) == mul(h, g) for g, h in product(part, earlier))
    assert len(set(factors[0]) & set(factors[1])) == 2
    assert all(mul(g, g) != one for g in group if fiber(g)[0])
    assert len(set(map(fiber, supplement))) == 4
    for g, h in product(supplement, repeat=2):
        if fiber(g) == (1, 0) and fiber(h) == (0, 1):
            powers = {one}
            for _ in range(8):
                powers |= {mul(x, g) for x in powers}
            assert powers | {mul(x, h) for x in powers} == set(supplement)
    masses = Counter(mul(mul(a, b), c) for a, b, c in product(*factors))
    assert set(masses) == {g for g in group if fiber(g) == (0, 0)}
    counts = Counter(mul(mul(a, b), mul(c, d))
                     for a, b, c, d in product(*factors, supplement))
    assert set(counts) == set(group) and set(counts.values()) == {8}
    print("Nonsplit group", len(group), "factor sizes", list(map(len, factors)),
          "minimal supplement", len(supplement), "uniform multiplicity", counts[one])


if __name__ == "__main__":
    conjugation()
    twisted()
    supplement()
