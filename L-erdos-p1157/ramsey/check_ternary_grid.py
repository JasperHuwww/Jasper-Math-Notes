"""Exact finite checks for ternary-grid.md. No outside packages."""
from collections import Counter
from itertools import combinations, permutations, product


H = [(x, y, (-x-y) % 3) for x in range(3) for y in range(3)]


def axes(i):
    return (i+1) % 3, (i+2) % 3, i


def tests(i):
    x, y, z = axes(i)
    for p, q in combinations(H, 2):
        if p[z] == q[z]:
            def cross(p, q):
                return next(t for t in H if t[x] == p[x] and t[y] == q[y])
            yield cross(q, p), p, q, cross(p, q)


def check_patterns():
    table = [list(tests(i)) for i in range(3)]
    def fibre(p):
        return (p[0]-p[1]) % 3
    for squares in table:
        assert len(squares) == 9
        for r, p, q, s in squares:
            t = tuple((-a-b) % 3 for a, b in zip(p, q))
            assert len({fibre(p), fibre(q), fibre(r)}) == 3
            assert {r, s, t} == {u for u in H if fibre(u) == fibre(r)}
    counts = [Counter() for _ in range(3)]
    for bits in product(range(2), repeat=9):
        f = dict(zip(H, bits))
        d = q = 0
        for k, squares in enumerate(table):
            for a, b, c, e in squares:
                if f[b] and f[c]:
                    d += not (f[a] or f[e])
                    q += f[a] and f[e]
            if not (d or q):
                counts[k][sum(bits)] += 1
        assert sum(bits) <= 3+d+q
    assert [max(c) for c in counts] == [6, 5, 3]
    assert counts[-1] == {0: 1, 1: 9, 2: 9, 3: 21}
    print("512 marks, passing by number of axes:", counts)


def check_law(b):
    def op(x, y):
        return x ^ y if x != y else x
    triples = [(x, y, op(x, y)) for x in range(1, b+1)
               for y in range(1, b+1)]
    blocks = {tuple(sorted(t)) for t in triples if t[0] != t[1]}
    assert len(blocks)*6 == b*(b-1)
    laws = []
    for i in range(3):
        x, y, z = axes(i)
        lookup = {(a[x], a[y]): a for a in triples}
        assert len(lookup) == b*b
        law = Counter()
        for a, u, c in product(range(1, b+1), repeat=3):
            v = op(a, op(u, c))
            if a != u and c not in (a, u, op(a, u)):
                u, v = a, c
            law[lookup[a,c], lookup[u,c], lookup[a,v], lookup[u,v]] += 1
        laws.append(law)
    maps = []
    for t in triples:
        maps.append((dict.fromkeys(H, t), (1 if t[0] == t[1] else b-2)))
    for block in blocks:
        for phi in permutations(block):
            for t in range(3):
                maps.append(({p: (phi[p[0]], phi[(p[1]+t) % 3],
                                  phi[(p[2]-t) % 3]) for p in H}, 1))
    assert sum(w for _, w in maps) == b**3
    for point in H:
        c = Counter()
        for m, w in maps:
            c[m[point]] += w
        assert c == Counter({t: b for t in triples})
    for i in range(3):
        for square in tests(i):
            c = Counter()
            for m, w in maps:
                c[tuple(m[p] for p in square)] += w
            assert c == laws[i]
    print("order", b, "9 marginals, 27 full laws checked in integer units", b**3)


if __name__ == "__main__":
    check_patterns()
    for b in (3, 7, 15, 31):
        check_law(b)

