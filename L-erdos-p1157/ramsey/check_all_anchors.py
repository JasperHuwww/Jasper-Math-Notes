"""Finite tests of all-anchor-projection and the shared triangle budget."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement
from math import comb, ceil
from random import Random

stats = Counter()


def size(x):
    return bin(x).count("1")


def component_test():
    for s, v, length in [(2, 5, 6), (3, 5, 6), (4, 6, 5)]:
        edges = [sum(1 << x for x in e) for e in combinations(range(v), s)]
        for row in combinations_with_replacement(edges, length):
            for k in range(3, length + 2):
                if (length * ((s - 1) * (k - 2) + 1) <= v * (k - 2)):
                    continue
                def works(sub):
                    mask = 0
                    for e in sub:
                        mask |= e
                    return size(mask) <= (s - 1) * (k - 1) + 1
                assert any(works(c) for c in combinations(row, k - 1))
                stats["multilist"] += 1


def check(n, t, blocks):
    if not blocks:
        return
    r = size(next(iter(blocks)))
    ell = r - t
    s = ell + 1
    B = comb(r, t - 1)
    d = Q(len(blocks) * comb(r, t), comb(n, t))
    assert all(size(a & b) < t for a, b in combinations(blocks, 2))
    rows = {e: [f & ~e for f in blocks if size(f & e) == t - 1] for e in blocks}
    stats["hosts"] += 1
    stats["repeat"] += sum(len(v) - len(set(v)) for v in rows.values())
    length = sum(map(len, rows.values()))
    assert length >= len(blocks) * B * ((n - t + 1) * d / s - 1)
    n4 = 0
    for k in range(3, min(len(blocks), 6) + 1):
        cap = min(k, 1 + (r - 1) * B)
        limit = max(Q((n - r) * (k - 2), ell * (k - 2) + 1), k - 2)
        roots = Counter()
        cnt = 0
        for c in combinations(blocks, k):
            mask = 0
            for b in c:
                mask |= b
            if size(mask) > k * ell + t + 1:
                continue
            cnt += 1
            R = [a for a in c if all(b == a or size(a & b) == t - 1 for b in c)]
            assert len(R) <= cap
            roots.update(R)
        for a, row in rows.items():
            assert roots[a] >= len(row) - limit
        assert cap * cnt >= length - len(blocks) * limit
        if k == 4:
            n4 = cnt
        stats["witnesses"] += cnt
        stats["roots"] += sum(roots.values())
    charge = 0
    for a, b in combinations(blocks, 2):
        p = a & b
        if size(p) != t - 1:
            continue
        joins = []
        for f in blocks:
            if f in (a, b):
                continue
            if size(f & p) == t - 2 and size(f & a) == size(f & b) == t - 1:
                joins.append(f)
        for x, y in combinations(joins, 2):
            assert size(x | y | a | b) <= 4 * ell + t + 1
            if x & p != y & p:
                stats["cross"] += 1
            charge += 1
    assert charge <= 6 * n4
    stats["charge"] += charge


def finite():
    rng = Random(1469)
    for n, t, r in [(7, 2, 3), (10, 2, 3), (11, 3, 4), (11, 4, 5),
                    (11, 5, 6), (12, 4, 6), (13, 3, 5), (11, 6, 7)]:
        edges = [sum(1 << x for x in e) for e in combinations(range(n), r)]
        for trial in range(24):
            rng.shuffle(edges)
            row = []
            for e in edges:
                if all(size(e & x) < t for x in row):
                    row.append(e)
                    if len(row) >= 8 + trial % 6:
                        break
            check(n, t, row)
    fano = sorted({sum(1 << (x - 1) for x in (a, b, a ^ b))
                   for a, b in combinations(range(1, 8), 2)})
    for k in range(1, 8):
        for H in combinations(fano, k):
            check(7, 2, H)
    for t, r, result in [(3, 4, (4, 3, 3, 2)), (4, 5, (7, 6, 5, 4)),
                         (3, 5, (8, 7, 6, 6)), (5, 6, (11, 9, 7, 7))]:
        l = r - t
        z = Q(comb(r, t-1), l+1)
        assert tuple(ceil(z * (l + Q(1, k-2))) - 1 for k in (4, 5)) + (
            int(z*l), ceil(z*l) - 1) == result
    assert min(stats["cross"], stats["repeat"]) > 0


if __name__ == "__main__":
    component_test()
    finite()
    print(stats)
