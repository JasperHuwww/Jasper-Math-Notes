"""Independent finite tests of the simultaneous ternary experiment."""
from collections import Counter
from itertools import combinations, permutations, product
from check_cyclic_subsquares import binary, divisions, rectangles, slots

T = [(a, b, (-a-b) % 3) for a, b in product(range(3), repeat=2)]
axes = list(permutations(range(3)))
stats = Counter()


def angles():
    for perm in axes:
        a, b, c = perm
        inv = {(e[a], e[b]): i for i, e in enumerate(T)}
        for i, j in permutations(range(9), 2):
            if T[i][c] != T[j][c]:
                continue
            k, l = inv[T[j][a], T[i][b]], inv[T[i][a], T[j][b]]
            yield perm, (k, i, j, l)


def local():
    P = set()
    for perm, (k, i, j, l) in angles():
        P.add((tuple(sorted((i, j))), tuple(sorted((k, l)))))
        e = tuple((-a-b) % 3 for a, b in zip(T[i], T[j]))
        p = {(T[h][0]-T[h][1]) % 3 for h in (k, l, T.index(e))}
        assert len(p) == 1 and len({k, l, T.index(e)}) == 3
    assert len(P) == 27
    counts, two = Counter(), Counter()
    for mask in range(512):
        A = {j for j in range(9) if (mask >> j) & 1}
        bad = Counter(next(v for v in range(3) if T[i][v] == T[j][v])
                      for (i, j), (k, l) in P if i in A and j in A
                      and ((k in A) == (l in A)))
        if not bad:
            counts[len(A)] += 1
        if not bad[0] and not bad[1]:
            two[len(A)] += 1
    assert counts == {0: 1, 1: 9, 2: 9, 3: 21}
    assert max(two) == 5
    print("error-free size counts, three and two pivots", dict(counts), dict(two))
    return P


def coupled(n):
    A = binary(n)
    blocks = sorted({tuple(sorted((x, y, A[x][y]))) for x, y in permutations(range(n), 2)})
    assert len(blocks) == n*(n-1)//6
    expected = Counter()
    for x, u, y, v in rectangles(A, divisions(A)[0], range(n), range(n)):
        if x == u:
            weight = 1 if x == y else n-2
        elif y in (x, u, A[x][u]):
            weight = 1
        else:
            continue
        expected[(x, y), (u, y), (x, v), (u, v)] += weight
    assert sum(expected.values()) == n**3
    # In integer units 1/n^3, every block, sign and translation choice has mass 1.
    maps = []
    for B in blocks:
        for t, i, j in product((1, -1), range(3), range(3)):
            M = [tuple(B[(t*x+s) % 3] for x, s in zip(e, (i, j, -i-j))) for e in T]
            assert all(A[x][y] == z for x, y, z in M)
            maps.append((M, 1))
    for x, y in product(range(n), repeat=2):
        maps.append(([(x, y, A[x][y])]*9, 1 if x == y else n-2))
    for p in range(9):
        counts = Counter()
        for M, w in maps:
            counts[M[p]] += w
        assert len(counts) == n*n and set(counts.values()) == {n}
        stats['point atoms'] += len(counts)
    for (a, b, c), K in angles():
        counts = Counter()
        for M, w in maps:
            assert M[K[1]][c] == M[K[2]][c]
            rect = tuple((M[i][a], M[i][b]) for i in K)
            counts[rect] += w
        assert counts == expected
        stats['oriented comparisons'] += 1
        stats['angle atoms'] += len(counts)
    stats['maps'] += len(maps)


def vertex_colours(P):
    tally = Counter()
    for L in product(range(3), repeat=9):
        orientation = [tuple(L[3*v+e[v]] for v in range(3)) for e in T]
        allowed = sum(1 << i for i, t in enumerate(orientation) if len(set(t)) == 3)
        mask = allowed
        while True:
            if all(not ((mask >> i) & (mask >> j) & 1) or
                   ((mask >> k) & 1)+((mask >> l) & 1) == int(orientation[i] == orientation[j])
                   for (i, j), (k, l) in P):
                tally[bin(mask).count("1")] += 1
            if not mask:
                break
            mask = (mask-1) & allowed
    print("single-vertex-set relaxation", dict(tally))
    assert max(tally) == 6 and tally[6] == 18


if __name__ == "__main__":
    P = local()
    for n in (3, 7, 15, 31):
        coupled(n)
    vertex_colours(P)
    print(dict(stats))
