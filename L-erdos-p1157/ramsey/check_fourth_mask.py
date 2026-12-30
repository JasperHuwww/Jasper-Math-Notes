"""Exact finite checks for fourth-mask.md. The asymptotic inputs are hand proofs."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import prod
from random import Random

rng = Random(1157893)


def op(v, s):
    return v ^ s if v != s else s


def flags(b):
    alphabet = range(1, b+1)
    num = 0
    by_pattern = Counter()
    for z in product(alphabet, repeat=3):
        u, v, w = z
        l, a = len(set(z)), len({v, w})
        pat = (u == v, u == w, v == w)
        by_pattern[pat] += 1
        moves = Counter()
        forced = {}
        for s in alphabet:
            y = tuple(op(t, s) for t in z)
            f = (s == v, s == w)
            assert f == (s == y[1], s == y[2])
            assert tuple(op(t, s) for t in y) == z
            assert (y[0] == y[1], y[0] == y[2], y[1] == y[2]) == pat
            if any(f):
                assert f not in forced
                forced[f] = y
            else:
                moves[y] += 1
            num += 1
        assert len(forced) == a and sum(moves.values()) == b-a
        diffs = tuple(t ^ u for t in z)
        expected = Counter(tuple(t ^ d for d in diffs)
                           for t in alphabet if t not in diffs)
        assert len(expected) == b-l+1
        expected[z] -= 1
        if u not in {v, w}:
            expected[tuple(op(t, u) for t in z)] += 1
        assert moves == +expected
    assert len(by_pattern) == 5
    return num


def conditional(bases):
    letters = list(product(*(range(1, b+1) for b in bases)))
    masks = list(product((False, True), repeat=len(bases)))
    table = {(u, y): tuple(op(i, j) for i, j in zip(u, y))
             for u, y in product(letters, repeat=2)}
    match = {(u, y): tuple(i == j for i, j in zip(u, y)) for u, y in table}
    g, h = [{z: rng.randint(-3, 3) for z in table} for _ in range(2)]
    r = {z: rng.randint(-2, 2) for z in masks}
    direct = walked = 0
    examples = 0
    for u, y in table:
        s = table[u, y]
        direct += sum(g[x, y]*h[u, table[x, s]]*r[match[x, table[x, s]]]
                      for x in letters)**2
        for v in letters:
            x = table[v, s]
            assert match[x, y] == match[u, v]
            assert match[x, v] == match[s, v]
            for w in letters:
                walked += (g[x, y]*g[table[w, s], y]*h[u, v]*h[u, w]
                           * r[match[s, v]]*r[match[s, w]])
            p = (s, x, v, tuple(i if a else 0 for i, a in zip(x, match[x, v])))
            assert all(i ^ j ^ k ^ l == 0 for i, j, k, l in zip(*p))
            examples += 1
    assert direct == walked
    return examples


def multipliers(bases):
    bits = list(product((0, 1), repeat=len(bases)))
    val = {a: rng.randint(-9, 9) for a in bits}
    mu = {a: prod(Q(1 if i else b-1, b) for i, b in zip(a, bases)) for a in bits}
    nu = {a: prod(Q(1 if i else b+1, b+2) for i, b in zip(a, bases)) for a in bits}
    coef = {a: prod(Q(1, b+1) for i, b in zip(a, bases) if i) for a in bits}
    for s in bits:
        avoids = [a for a in bits if not any(i*j for i, j in zip(a, s))]
        for law, weight in [(nu, coef), (mu, mu)]:
            avg = sum(law[a]*val[tuple(i*(1-j) for i, j in zip(a, s))]
                      for a in bits)
            assert avg*sum(weight[a] for a in avoids) == sum(
                val[a]*weight[a] for a in avoids)
    return 2*len(bits)


def scalar():
    b = 1023
    # Rational upper bounds on the two square roots used in Section 2.
    assert Q(993, 1000)**2 > Q(63, 64)
    assert 1-(Q(993, 1000)+Q(2, b-2))**2 > Q(1, 100)
    assert Q(1001, 1000)**2 > 1+Q(1, b-1)+Q(2, (b-2)**2)
    assert Q(142, 100)**2 > 2
    assert Q(1001, 1000)+Q(142, 100)*(Q(1, 8)+Q(2, b-2)) < Q(119, 100)
    assert Q(119, 100)**2 < Q(3, 2)
    assert Q(1, 100)*(b-2) > Q(1, 4)
    assert Q(b-2, 2*b) > Q(1, 4)


if __name__ == "__main__":
    scalar()
    print("local moves", sum(flags(b) for b in (3, 7, 15, 31)))
    print("base triples", sum(conditional(bs) for bs in ((3,), (7,), (3, 7), (3, 3, 3))))
    print("ratio identities", sum(multipliers(bs) for bs in
        ((3,), (3, 7), (7, 15, 31, 63), (3, 7, 7, 31, 63, 127, 255))))

