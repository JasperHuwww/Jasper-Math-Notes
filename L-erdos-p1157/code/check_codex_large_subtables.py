"""Integer checks for large-subtables.md and approximate-subtables.md."""
from collections import Counter
from itertools import combinations, permutations, product
from random import Random

rng = Random(24917)
counts = Counter()


def family(n, size):
    return [frozenset(s) for s in combinations(range(n), size)]


def check_cost(table):
    n = len(table)
    for k in range(1, n+1):
        cand = family(n, k)
        squares = [(a, b, frozenset(table[x][y] for x in a for y in b))
                   for a, b in product(cand, repeat=2)]
        exact = [s for s in squares if len(s[2]) == k]
        for j in range(1, n+1):
            box_sets = family(n, j)
            for x, y, z in product(box_sets, repeat=3):
                if not exact:
                    continue
                d = sum(table[i][l] not in z for i in x for l in y)
                for a, b, c in rng.sample(exact, min(len(exact), 2)):
                    p, q, r = len(x ^ a), len(y ^ b), len(z ^ c)
                    assert 3*d >= k*(p+q+r)-2*(p*q+p*r+q*r)
                    counts["single-change estimates"] += 1


def binary(dim):
    v = set(range(1, 2**dim))

    def cell(i, j):
        return i ^ j if i != j else i

    # In any subsquare, one row and the output set determine the
    # column set by Steiner division, and conversely for one column.
    seen = set()
    for k in range(1, len(v)+1):
        for c0 in combinations(v, k):
            c = frozenset(c0)
            for x in v:
                b = frozenset(cell(x, z) for z in c)
                y = min(b)
                a = frozenset(cell(y, z) for z in c)
                if x != min(a) or not all(cell(i, j) in c for i, j in product(a, b)):
                    continue
                assert (a, b, c) not in seen
                seen.add((a, b, c))
                if a & b:
                    assert a == b == c
                    g = a | {0}
                    assert {i ^ j for i, j in product(g, repeat=2)} == g
                    counts["projective"] += 1
                else:
                    g = {x ^ i for i in a}
                    assert g == {y ^ i for i in b} == {x ^ y ^ i for i in c}
                    assert {i ^ j for i, j in product(g, repeat=2)} == g
                    counts["cosets"] += 1
    h = (1 << (dim-1))
    a = frozenset(range(h, 2*h))
    c = frozenset(range(1, h+1))
    assert sum(cell(i, j) not in c for i, j in product(a, repeat=2)) == h-1
    assert min(len(a ^ u)+len(a ^ w)+len(c ^ z) for u, w, z in seen) >= h


def walk():
    # A nonassociative loop. Every increment includes identity and all
    # minimum positive probabilities are checked after each step.
    loop = [[0, 1, 2, 3, 4], [1, 0, 3, 4, 2], [2, 4, 0, 1, 3],
            [3, 2, 4, 0, 1], [4, 3, 1, 2, 0]]
    assert all(set(r) == set(range(5)) for r in loop+list(zip(*loop)))
    assert any(loop[x][loop[y][z]] != loop[loop[x][y]][z]
               for x, y, z in product(range(5), repeat=3))
    for _ in range(50):
        distribution = {(0, 0): 1}
        steps = growth = 0
        for _ in range(45):
            inc = [(0, 0)] + [(rng.randrange(5), rng.randrange(5)) for i in range(3)]
            result = Counter()
            for ((x, y), weight), (a, b) in product(distribution.items(), inc):
                result[loop[x][a], loop[y][b]] += weight
            assert set(distribution) <= result.keys()
            inc_size = len(result) > len(distribution)
            assert min(result.values()) >= (1 if inc_size else 4) * min(distribution.values())
            growth += inc_size
            steps += 1
            assert growth <= 24 and result[0, 0] >= 4**(steps-growth)
            distribution = result
            counts["walk steps"] += 1
    check_cost(loop)


def sections():
    # A global ternary sum relation across several coordinates, including
    # order nine, which has no additive section of reduction modulo three.
    for moduli in [(9, 3), (3, 3, 3)]:
        pts = list(product(*(range(m) for m in moduli)))
        tag = {x: sum(x) % 3 for x in pts}
        n = len(pts)
        triples = [(x, y, tuple((a+b) % m for a, b, m in zip(x, y, moduli)))
                   for x, y in product(pts, repeat=2)]
        for _ in range(3):
            a, b = rng.randrange(3), rng.randrange(3)
            tags = (a, b, (a+b) % 3)
            retained = {t for t in triples if all(tag[x] == k for x, k in zip(t, tags))
                        and rng.randrange(2)}
            for order in permutations(range(3)):
                perm = lambda t: tuple(t[i] for i in order)
                rows, cols, syms = [set(x for x in pts if tag[x] == k) for k in perm(tags)]
                marks = {perm(t) for t in retained}
                row = {(y, z): x for x, y, z in map(perm, triples)}
                col = {(x, z): y for x, y, z in map(perm, triples)}
                out = {(x, y): z for x, y, z in map(perm, triples)}
                active = Counter()
                for x, y, s in product(pts, repeat=3):
                    u, v = row[y, s], col[x, s]
                    a0 = x in rows and y in cols
                    d0 = u in rows and v in cols
                    b0 = u in rows and y in cols
                    c0 = x in rows and v in cols
                    assert (a0 and d0) == (b0 and c0) == (b0 and x in rows)
                    if a0 and d0:
                        assert s in syms
                    if (u, y, s) in marks:
                        assert (not a0 or (x in rows and s in syms))
                        assert (not d0 or (v in cols and s in syms))
                        if (x, v, s) in marks:
                            assert a0 and d0
                            active[x, y] += 1
                    counts["ambient rectangles"] += 1
                m = len(rows)
                for x, y in product(rows, cols):
                    assert out[x, y] in syms
                    assert active[x, y] == sum((row[y, s], y, s) in marks
                                               and (x, col[x, s], s) in marks for s in syms)
                    counts["activation loads"] += 1
                for l in range(1, len(moduli)+1):
                    for I in combinations(range(len(moduli)), l):
                        key = lambda x: tuple(x[i] for i in I)
                        sa, sb = Counter(map(key, rows)), Counter(map(key, cols))
                        h = Counter(map(key, pts))
                        pa = sum(v for i, v in sa.items() if 2*n*v >= m*h[i])
                        pb = sum(v for i, v in sb.items() if 2*n*v >= m*h[i])
                        assert pa*pb*4 >= m*m
                        counts["slice bounds"] += 1


if __name__ == "__main__":
    walk()
    check_cost([[((x+y) % 4) for y in range(4)] for x in range(4)])
    binary(2)
    binary(3)
    binary(4)
    sections()
    print(dict(counts))
