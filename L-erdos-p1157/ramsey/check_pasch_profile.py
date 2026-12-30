"""Independent finite Pasch counts by enumerating pencils of three blocks
of the intersection graph. Compare to the per-cell completion statistic.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from check_line_products import multiplication


def projective(b, swapped=False):
    pi = {x: x for x in range(1, b+1)}
    if swapped:
        pi[1], pi[2] = 2, 1
    return {(x, y): (pi[pi[x] ^ pi[y]] if x != y else x) for x, y in product(pi, repeat=2)}


def inverse_eight_lines():
    mul = multiplication(8)
    unit = range(1, 8)
    inv = {x: next(y for y in unit if mul(x, y) == 1) for x in unit}

    def scale(t, x):
        return mul(t, x % 8) ^ (mul(t, x // 8) << 3)

    table = projective(63)
    for x in range(1, 64):
        for t in range(2, 8):
            table[x, scale(t, x)] = scale(inv[inv[t] ^ 1], x)
    return table


def direct_pasch(table):
    blocks = {frozenset((x, y, z)) for (x, y), z in table.items() if x != y}
    points = {x for x, _ in table}
    assert len(blocks)*6 == len(points)*(len(points)-1)
    incident = {x: [B for B in blocks if x in B] for x in points}
    # Each candidate consists of B and a block through each of its points.
    # Choose the first two adjacent blocks which must intersect off B.
    counts = Counter()
    for B in blocks:
        x, y, z = B
        for C in incident[x]:
            if C == B:
                continue
            for w in C - {x}:
                u, = C - {w, x}
                v = table[y, w]
                if table[u, v] == z:
                    assert len({x, y, z, w, u, v}) == 6
                    counts[B] += 1
    assert sum(counts.values()) % 4 == 0
    return counts


def audit(table, swapped=False):
    points = {x for x, _ in table}
    n = len(points)
    D = direct_pasch(table)
    p = {}
    defects = Counter()
    for (u, y), s in table.items():
        assert table[y, u] == s and table[u, s] == y
        assert table[u, u] == u
        hits = sum(table[x, y] == table[u, table[x, s]] for x in points)
        assert hits == 1 + D[frozenset((u, y, s))]
        p[u, y] = F(hits, n)
        if isinstance(u, int) and s != u ^ y:
            defects[u] += 1
    if swapped:
        assert sum(defects.values()) == 7*n-18 and max(defects.values()) == n-2
    P = sum(D.values())//4
    ratio = F(16*P**2, n*(n-1)//6 * sum(d*d for d in D.values()))
    mean = sum(p.values()) / n**2
    second = sum(t*t for t in p.values()) / n**2
    assert (mean - F(1, n))**2 / (second - 2*mean/n + F(1, n*n)) == ratio*F(n-1, n)
    print("order", n, "Pasches", P, "histogram", sorted(Counter(D.values()).items()),
          "defects", sum(defects.values()), "max degree", max(defects.values(), default=0))
    return p


if __name__ == "__main__":
    for n in (7, 15, 31, 63):
        ordinary = audit(projective(n))
        renamed = audit(projective(n, True), True)
        assert ordinary == renamed
    p = audit(inverse_eight_lines())
    assert sum(v < F(1, 2) for v in p.values()) == 7*63
    t1 = projective(7)
    t2 = projective(7, True)
    combined = {((r, u), (c, y)): (s, z)
                for (r, c), s in t1.items() for (u, y), z in t2.items()}
    both, first, second = audit(combined), audit(t1), audit(t2, True)
    for ((r, u), (c, y)), val in both.items():
        assert val == first[r, c]*second[u, y]
    print("product identities", len(both))
