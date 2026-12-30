"""Finite checks for line-products and the different-symbol estimate.

No sampling or external packages. Field elements use the polynomial basis.
"""
from collections import Counter
from fractions import Fraction
from itertools import product


def multiplication(q):
    modulus = {2: 3, 4: 7, 8: 11, 16: 19}[q]

    def multiply(x, y):
        z = 0
        while y:
            if y & 1:
                z ^= x
            x <<= 1
            if x >= q:
                x ^= modulus
            y >>= 1
        return z

    return multiply


def audit(q, dim, filling, steiner=False):
    mul = multiplication(q)
    unit = range(1, q)
    m, a = q**dim, q - 1
    b = m - 1
    points = range(1, m)
    inverse = {x: next(y for y in unit if mul(x, y) == 1) for x in unit}
    if filling == "inverse":
        phi = {t: 1 if t == 1 else mul(t, inverse[t ^ 1]) for t in unit}
    elif filling == "ordinary":
        phi = {t: 1 if t == 1 else t ^ 1 for t in unit}
    else:
        phi = {t: mul(2, mul(t, t)) for t in unit}
    assert sorted(phi.values()) == list(unit)
    assert sorted(mul(phi[t], inverse[t]) for t in unit) == list(unit)
    defect_ratios = {t for t in unit if phi[t] != (1 ^ t)}

    def scale(t, x):
        out = 0
        k = 1
        while x:
            out += k * mul(t, x % q)
            k *= q
            x //= q
        return out

    times = [[scale(t, x) for t in range(q)] for x in range(m)]
    ratio = [[0] * m for _ in range(m)]
    sq = [[0] * m for _ in range(m)]
    solve = [[0] * m for _ in range(m)]
    for x in points:
        for t in unit:
            ratio[x][times[x][t]] = t
        for y in points:
            t = ratio[x][y]
            z = times[x][phi[t]] if t else x ^ y
            sq[x][y] = z
            solve[x][z] = y
        assert sorted(sq[x][1:]) == list(points)
    for y in points:
        assert sorted(sq[x][y] for x in points) == list(points)
        if steiner:
            assert sq[y][y] == y
            for x in points:
                assert sq[x][y] == sq[y][x] and sq[x][sq[x][y]] == y

    internal, external = Counter(), Counter()
    r1 = r3 = bad_equal = 0
    for x in points:
        for y in points:
            t = ratio[x][y]
            span = {times[x][i] ^ times[y][j]: (i, j)
                    for i, j in product(range(q), repeat=2)}
            for u in points:
                v = solve[x][sq[u][y]]
                labels = t, ratio[u][y], ratio[x][v], ratio[u][v]
                if labels[1] in defect_ratios and sq[x][y] == sq[u][v]:
                    assert ratio[x][u]
                    bad_equal += 1
                if t and ratio[x][u]:
                    assert all(labels)
                    r1 += 1
                elif any(labels):
                    assert not ratio[x][u]
                    if t:
                        assert v == u ^ times[x][1 ^ t]
                    if labels[1]:
                        assert v == x ^ times[u][phi[labels[1]]]
                    if labels[2]:
                        assert y == u ^ times[x][phi[labels[2]]]
                    if labels[3]:
                        assert y == x ^ times[u][1 ^ labels[3]]
                    internal[labels] += 1
                elif u in span:
                    assert v == x ^ y ^ u
                    i, j = span[u]
                    assert i and (1 ^ j)
                    assert mul(i, 1 ^ j) != mul(j, 1 ^ i)
                    external[i, j] += 1
                else:
                    assert v == x ^ y ^ u
                    r3 += 1
    w = b * (b - a)
    assert r1 == b * a**2 and r3 == w * (m - q**2)
    assert len(internal) == 4*a - 1 and set(internal.values()) == {w}
    assert len(external) == 1 + a*(q-2) and set(external.values()) == {w}
    assert bad_equal <= b * a * len(defect_ratios)
    if filling == "inverse" and q == 8:
        assert len(defect_ratios) == 7
        x, y, z = 1, 2, q
        assert sq[sq[x][y]][z] != sq[x][sq[y][z]]
    print(q, dim, filling, b**3, len(internal), len(external), bad_equal)
    return b**3


def masses():
    checks = 0
    for q in (2, 4, 8, 16):
        for d in range(6, 11):
            a, b = q-1, q**d-1
            k = q**(d-2)
            step = Fraction(b-a, b*b)
            assert Fraction(a, b*b) + step == Fraction(1, b)
            for L in (4*a-1, 5*a, 6*a+2, 2*q*q):
                if L * step + Fraction(a*a, b*b) > 1:
                    continue
                for h in range(L-4*a+2):
                    H, T = b - (q*q-1), 1
                    for _ in range(2):
                        move = min(H-h, (k-1)*T)
                        H -= move
                        T += move
                    assert H == h
                    types = a * (q-2)
                    left = L - (4*a-1) - h
                    if types:
                        assert T >= left
                    for used in {0, left if types else 0}:
                        final = T + types - used
                        rem = 1 - Fraction(a*a, b*b) - L * step
                        assert final * step == rem + (left-used)*step
                        checks += 1
    return checks


if __name__ == "__main__":
    total = sum(audit(*params) for params in (
        (2, 4, "ordinary", True), (4, 3, "inverse", True),
        (4, 3, "twisted"), (8, 2, "inverse", True), (8, 2, "twisted"),
        (16, 2, "inverse", True)))
    print("checked rectangle outcomes", total)
    print("exact mass checks", masses())
