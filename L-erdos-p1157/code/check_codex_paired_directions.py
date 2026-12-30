"""Exact finite checks of paired-directions.md on actual partial Latin tables."""
from collections import Counter, defaultdict
from itertools import permutations, product
from random import Random


def latin(E):
    project = {}
    for x, y, z in E:
        assert (x, y) not in project
        project[x, y] = z
    return project


def deficit(M, L):
    # Ordered path pairs, including possible diagonal paths.
    total = 0
    for i, j in product(M, repeat=2):
        hit = sum(M[i][r] == M[j][r] for r in M[i].keys() & M[j].keys())
        miss = sum(L[i][c] != L[j][c] for c in L[i].keys() & L[j].keys())
        total += hit*miss
    return total


def choose(records, parts, target):
    bins = defaultdict(Counter)
    key = lambda t: tuple(t[pos] for pos in parts)
    for t in records:
        bins[key(t)][t[target]] += 1
    H = {k: counts.most_common(1)[0][0] for k, counts in bins.items()}
    return [t for t in records if t[target] == H[key(t)]], H


def test(n, E, counts, abelian=False):
    P = latin(E)
    T = latin((x, z, y) for x, y, z in E)
    A = latin((y, z, x) for x, y, z in E)
    M, L = {}, {}
    for x, b in product(range(n), repeat=2):
        M[x, b] = {P[x, y]: P[b, y] for y in range(n) if (x, y) in P and (b, y) in P}
        L[x, b] = {T[x, d]: T[b, d] for d in range(n) if (x, d) in T and (b, d) in T}
    DY, DZ = deficit(M, L), deficit(L, M)
    counts['Y conflicts'] += DY
    counts['Z conflicts'] += DZ
    counts['asymmetric'] += DY != DZ
    if abelian:
        assert not DY and not DZ
    cutoff = max(1, n//3)
    records = []
    for (x, b), m in M.items():
        if min(len(m), len(L[x, b])) < cutoff:
            continue
        for c, y in L[x, b].items():
            if (x, y) not in P:
                continue
            d, z = P[x, c], P[x, y]
            assert m[z] == d
            for r, s in m.items():
                t = T[x, r]
                assert P[b, t] == s
                records.append((r, s, x, b, c, d, y, z))
                if abelian:
                    assert (r-s-y+c) % n == (r-s-z+d) % n == 0
                    counts["abelian checks"] += 1
    chosen, H = choose(records, (0, 1, 4), 6)
    assert len(chosen)*n**4 >= len(records)**2 - n**3*DY
    kept, J = choose(chosen, (0, 1, 5), 7)
    assert len(kept)*n**6 >= cutoff**2 * len(chosen)**2 - n**5*(DY+DZ)

    # Count both error payments with an arbitrary extra probe in the overlap.
    bins = defaultdict(list)
    for r, s, x, b, c, d, y, z in chosen:
        bins[r, s, d].append(((x, b), z))
    bad_y, bad_z = set(), set()
    for (r, s, d), data in bins.items():
        tests = 0
        assert len(data) <= n
        for (i, z), (j, w) in product(data, repeat=2):
            for c0 in L[i].keys() & L[j].keys():
                tests += 1
                if z == w:
                    continue
                if L[i][c0] != L[j][c0]:
                    key = (i, j, r, c0, d)
                    assert M[i][r] == M[j][r] and key not in bad_y
                    bad_y.add(key)
                else:
                    y0 = L[i][c0]
                    I, K = i[::-1], j[::-1]
                    key = (I, K, y0, d, r)
                    assert L[I][y0] == L[K][y0] == c0
                    assert M[I][d] == z and M[K][d] == w and key not in bad_z
                    bad_z.add(key)
        assert n*tests >= cutoff**2 * len(data)**2
        counts["overlap probes"] += tests
    assert len(bad_y) <= DY*n and len(bad_z) <= DZ*n
    counts["first paid"] += len(bad_y)
    counts["second paid"] += len(bad_z)

    # Verify all face witnesses at each fixed r without using the omitted value.
    for r in range(n):
        U = {(s, b, c, d): (x, y, z) for R, s, x, b, c, d, y, z in kept if R == r}
        if not U:
            continue
        maps = [{} for j in range(4)]
        for row, e in U.items():
            for j, lookup in enumerate(maps):
                k = row[:j]+row[j+1:]
                assert k not in lookup
                lookup[k] = e
        counts["fixed anchors"] += 1
        images = set()
        for row in product(range(n), repeat=4):
            E0, E1, E2, E3 = (p.get(row[:k]+row[k+1:]) for k, p in enumerate(maps))
            if None in (E0, E1, E2, E3):
                continue
            s, b, c, d = row
            x, y, z = E3
            X, Y, Z = E0
            assert X == A[c, d] and Y == T[b, d]
            assert M[x, b][r] == s
            assert E1 == (X, y, J[r, s, d]) and E2 == (x, Y, J[r, s, d])
            assert (E0, E1, E2, E3, d) not in images
            images.add((E0, E1, E2, E3, d))
            counts["new" if row not in U else "original"] += 1
            if (X, Y) == (x, y):
                assert E0 == E1 == E2 == E3
            else:
                assert X != x and Y != y
                counts["boxes"] += 1
    counts["tables"] += 1


def main():
    counts = Counter()
    rng = Random(923109)
    for n in range(2, 8):
        add = [(x, y, (x+y) % n) for x, y in product(range(n), repeat=2)]
        test(n, add, counts, True)
        for _ in range(4):
            test(n, [e for e in add if rng.randrange(4)], counts, True)
    # The noncommutative table is a control for the two different directions.
    pi = list(permutations(range(3)))
    mult = [(i, j, pi.index(tuple(p[k] for k in q))) for i, p in enumerate(pi)
            for j, q in enumerate(pi)]
    test(6, mult, counts)
    for _ in range(14):
        test(6, [e for e in mult if rng.randrange(5)], counts)
    for n in range(4, 9):
        for _ in range(10):
            # Maximal packing of random admissible triples, preserving both keys.
            triples = list(product(range(n), repeat=3))
            rng.shuffle(triples)
            chosen = []
            seen = set()
            for e in triples:
                pairs = {(k, e[:k]+e[k+1:]) for k in range(3)}
                if seen.isdisjoint(pairs):
                    seen.update(pairs)
                    chosen.append(e)
            test(n, chosen, counts)
    print(dict(counts))
    assert min(counts.values()) > 0


if __name__ == "__main__":
    main()
