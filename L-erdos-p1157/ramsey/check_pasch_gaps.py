"""Fano relabellings, trade labels and independent Pasch and loop counts."""
from collections import Counter
from itertools import permutations, product, combinations_with_replacement
from check_pasch_profile import projective, direct_pasch


def images():
    points = range(1, 8)
    base = frozenset(frozenset((x, y, x ^ y)) for x in points for y in points if x != y)
    systems = Counter()
    for vals in permutations(points):
        perm = (0,) + vals
        new = frozenset(frozenset(perm[x] for x in B) for B in base)
        systems[new] += 1
        t = len(base-new)
        assert t in (0, 4, 6, 7)
        if vals == (2, 1, 3, 4, 5, 6, 7):
            assert t == 4
        if vals == (2, 4, 3, 1, 5, 6, 7):
            assert t == 6
        labels = []
        check = [0]*8
        for B in new-base:
            x, y, z = B
            h = x ^ y ^ z
            assert h
            labels.append(h)
            for x in B:
                check[x] ^= h
        assert not any(check)
        assert sorted(Counter(labels).values()) == {0: [], 4: [4], 6: [2]*3, 7: [1]*7}[t]
    assert set(systems.values()) == {168}
    print("relabellings", sum(systems.values()), "distinct",
          dict(Counter(len(base-A) for A in systems)))
    return base, list(systems)


def audit(n, base, new):
    table = projective(n)
    for B in new:
        for i, j, k in permutations(B):
            table[i, j] = k
    incidence = direct_pasch(table)
    t = len(base-new)
    assert 4*(n*(n-1)*(n-3)//24 - t*(n-7)) == sum(incidence.values())
    loop = [[0]*(n+1) for _ in range(n+1)]
    for i in range(1, n+1):
        loop[0][i] = loop[i][0] = i
        for j in range(1, n+1):
            if i != j:
                loop[i][j] = table[i, j]
    error = 0
    for i, j in product(range(n+1), repeat=2):
        k = loop[i][j]
        d = sum(loop[i][loop[j][x]] != loop[k][x] for x in range(n+1))
        assert d == (n-3-incidence[frozenset((i,j,k))] if i and j and i != j else 0)
        error += d
    assert error == 24*t*(n-7)
    return (n+1)**2


def weights():
    counts = Counter()
    for r in range(1, 4):
        for t in range(1, 8):
            for vals in combinations_with_replacement(range(1, 1 << r), t):
                w = [sum(bin(a & x).count("1") % 2 for x in vals) for a in range(1, 1 << r)]
                if all(k >= 4 and k % 2 == 0 for k in w):
                    counts[t, r, tuple(sorted(Counter(vals).values()))] += 1
    assert set(counts) == {(4,1,(4,)), (6,1,(6,)), (6,2,(2,2,2)),
                           (7,2,(1,3,3)), (7,3,(1,)*7)}
    print("even functional weights", dict(counts))


if __name__ == "__main__":
    weights()
    A, systems = images()
    entries = sum(audit(n, A, B) for n in (7, 15, 31, 63) for B in systems)
    print("system checks", 4*len(systems), "ordered loop distances", entries)
