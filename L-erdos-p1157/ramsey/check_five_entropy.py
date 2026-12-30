"""Independent exact checks of five-entropy.md, except the displayed real constants."""
from collections import Counter
from itertools import combinations, product
from math import log
from check_cyclic_subsquares import binary, bose, divisions, chein
from check_prism_chart import direct, quaternion, symmetric
from check_triple_joins import cyclic


def classified():
    # Keep one triple fixed, restoring the factor binom(8,3)/5 by symmetry.
    edges = [frozenset(s) for s in combinations(range(8), 3)]
    first = edges[0]
    rest = [e for e in edges if len(e & first) < 2]
    counts = Counter()
    for tail in combinations(rest, 4):
        if any(len(x & y) >= 2 for x, y in combinations(tail, 2)):
            continue
        five = (first,)+tail
        points = frozenset().union(*five)
        pasch = [q for q in combinations(five, 4) if len(frozenset().union(*q)) == 6]
        triangles = [(x, y, z) for x, y, z in combinations(five, 3)
                     if (x & y) and (y & z) and (x & z) and not (x & y & z)]
        assert triangles
        if pasch:
            assert len(points) in (7, 8) and len(pasch) == 1
            q, = pasch
            assert set(Counter(i for e in q for i in e).values()) == {2}
            last, = [e for e in five if e not in q]
            assert len(last & frozenset().union(*q)) == 9 - len(points)
        else:
            for x, y, z in triangles:
                span = (x & y) | (y & z) | (x & z)
                assert len(span) == 3
                for _ in range(3):
                    span = span.union(*(e for e in five if len(span & e) >= 2))
                assert span == points
        counts[len(points), bool(pasch)] += 1
    assert all(56*n % 5 == 0 for n in counts.values())
    print("labelled systems on subsets of [8]", {k: 56*n//5 for k, n in counts.items()})


def intercalates(t, steiner=False):
    m = len(t)
    left, _ = divisions(t)
    counts = [Counter() for _ in range(4)]
    blocks = Counter()
    for x, u, y in product(range(m), repeat=3):
        v = left[x][t[u][y]]
        if t[u][v] != t[x][y]:
            continue
        w = ((x, y), (x, v), (u, y), (u, v))
        for c, hit in zip(w, counts):
            hit[c] += 1
        if x == u:
            assert y == v
            continue
        assert y != v
        if steiner:
            parts = (x, u, y, v, t[x][y], t[u][y])
            assert len(set(parts)) == 6
            q = frozenset(frozenset((a, b, t[a][b])) for a, b in w)
            assert len(q) == 4
            blocks[q] += 1
    assert all(hit == counts[0] for hit in counts)
    c = counts[0]
    if steiner:
        assert all(mult == 24 for mult in blocks.values())
        assert all(c[x, x] == 1 for x in range(m))
        assert all(c[x, y] == c[y, t[x][y]] == c[y, x] for x, y in c)
        assert sum(c.values()) == m*m+24*len(blocks)
        if m <= 9:
            all_blocks = sorted({frozenset((x, y, t[x][y])) for x, y in c if x != y}, key=sorted)
            actual = {frozenset(q) for q in combinations(all_blocks, 4)
                      if len(frozenset().union(*q)) == 6}
            assert actual == set(blocks)
    return c, len(blocks)


if __name__ == "__main__":
    classified()
    for name, t in [("Fano", binary(7)), ("PG15", binary(15)), ("Bose9", bose(3)),
                    ("Bose15", bose(5)), ("Fano^2", direct(binary(7), binary(7)))]:
        c, p = intercalates(t, True)
        print(name, sum(c.values()), p, sorted(Counter(c.values()).items()))
        if name == "Fano":
            assert p == 7 and Counter(c.values()) == Counter({1: 7, 5: 42})
        if name == "Fano^2":
            assert sum(c.values()) == 217**2
    for name, t in [("C6", cyclic(6)), ("S3", symmetric(3)), ("Q8", quaternion()),
                    ("S3xC2", direct(symmetric(3), cyclic(2))), ("Chein", chein())]:
        c, _ = intercalates(t)
        if name != "Chein":
            assert set(c.values()) == {sum(t[x][x] == 0 for x in range(len(t)))}
        print(name, sorted(Counter(c.values()).items()))
    print("Fano exponents", 3+6*log(5)/(7*log(7)), 3+log(31/7)/log(7))
