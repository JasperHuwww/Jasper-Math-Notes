"""Verify the finite sign identities in centre-split sections 8 and 9."""
from collections import Counter
from itertools import combinations, permutations, product
from random import Random


def corank(rows, d):
    pivots = {}
    for value in rows:
        while value:
            bit = value.bit_length()-1
            if bit in pivots:
                value ^= pivots[bit]
            else:
                pivots[bit] = value
                break
    return d-len(pivots)


def check(A, stats):
    n = len(A)
    pairs = list(combinations(range(n), 2))
    basis = {e: 1 << k for k, e in enumerate(pairs)}

    def ab(i, j):
        return basis[min(i, j), max(i, j)]
    cycles = []
    for i, j, k in combinations(range(n), 3):
        if A[i][j] == A[j][k] == A[k][i]:
            cycles.append(ab(i, j) ^ ab(j, k) ^ ab(k, i))
    dim = corank(cycles, len(pairs))
    stats['tournaments'] += 1
    stats['cycle space forces cut'] += dim == n-1
    assert dim >= n-1
    common = True
    for i, j in pairs:
        I = {k for k in range(n) if A[k][i] and A[k][j]}
        O = {k for k in range(n) if A[i][k] and A[j][k]}
        links = {k: set() for k in I | O}
        for k, l in product(O, I):
            if not A[k][l]:
                continue
            r = ab(i, k) ^ ab(j, k) ^ ab(i, l) ^ ab(j, l)
            e = ab(i, k) ^ ab(k, l) ^ ab(i, l)
            f = ab(j, k) ^ ab(k, l) ^ ab(j, l)
            assert e ^ f == r
            stats['two-cycle eliminations'] += 1
            links[k].add(l)
            links[l].add(k)
        if not I or not O:
            common = False
        else:
            visited = {next(iter(O))}
            stack = list(visited)
            while stack:
                for k in links[stack.pop()]:
                    if k not in visited:
                        visited.add(k)
                        stack.append(k)
            common &= visited == I | O
    if common:
        common = all(any(A[i][r] and A[j][r] and A[k][r] for r in range(n))
                     for i, j, k in combinations(range(n), 3))
    if common:
        assert cycles and dim == n-1
        stats['full exact hypotheses'] += 1


def tournament(n, orientation):
    A = [[False]*n for _ in range(n)]
    for (i, j), bit in zip(combinations(range(n), 2), orientation):
        A[i][j] = bit
        A[j][i] = not bit
    return A


if __name__ == '__main__':
    stats = Counter()
    rng = Random(1157176)
    for n in range(3, 7):
        for bits in product((False, True), repeat=n*(n-1)//2):
            check(tournament(n, bits), stats)
    for n in (10, 14, 18, 30, 45, 70):
        for _ in range(4):
            check(tournament(n, (bool(rng.getrandbits(1)) for _ in range(n*(n-1)//2))), stats)
    for q in (7, 11, 19, 23, 31, 43, 59, 71):
        residues = {j*j % q for j in range(1, q)}
        check(tournament(q, ((i-j) % q in residues for i, j in combinations(range(q), 2))), stats)
    assert stats['full exact hypotheses']
    print(dict(stats))
