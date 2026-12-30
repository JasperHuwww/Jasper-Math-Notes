"""Finite checks for row-orbits.md. No removal or general word theorem is tested."""
from collections import Counter
from itertools import permutations, product
from random import Random

from check_cyclic_subsquares import binary, bose, direct, divisions


def cycle(P, y):
    orbit = [y]
    while P[orbit[-1]] != y:
        orbit.append(P[orbit[-1]])
        assert len(orbit) <= len(P)
    return tuple(orbit)


def template_counts():
    all_counts = Counter()
    for n in (3, 7, 15, 31):
        T = binary(n)
        L, _ = divisions(T)
        types = Counter()
        for x, u in product(range(n), repeat=2):
            P = [L[x][e] for e in T[u]]
            for y in range(n):
                C = cycle(P, y)
                assert 6 % len(C) == 0
                expected = 1 if x == u else 3 if y in (x, u, T[x][u]) else 2
                assert len(C) == expected
                types[len(C)] += 1
        assert types[1] == n*n and types[3] == 3*n*(n-1)
        assert types[2] == n*(n-1)*(n-3)
        all_counts.update(types)
        for a, b in permutations(range(n), 2):
            c = T[a][b]
            tally = Counter()
            for x, u, Y in ((a, b, (a, b, c)), (b, a, (a, c, b)), (a, b, (c, a, b))):
                P = [L[x][e] for e in T[u]]
                assert cycle(P, Y[0]) == Y
                for j in range(12):
                    for i, row in enumerate((x, u)):
                        if row == Y[j % 3]:
                            assert row in (a, b)
                            tally[i, j] += 1
            assert len(tally) == 24 and set(tally.values()) == {1}
            # The old C works in the first two columns, but uses c in the third.
            assert cycle([L[a][e] for e in T[c]], b) == (b, a, c)
            all_counts["pair"] += 1
    print("binary periods and template", dict(all_counts))


def simplex():
    rng = Random(1157781)
    count = Counter()
    for m in (2, 3, 4, 6, 9):
        J = list(product(range(2), range(6)))
        for _ in range(5):
            z = [rng.randrange(m) for e in J]
            hits = set()
            faces = set()
            for a, b, c in product(range(m), repeat=3):
                z[0], z[6], z[1] = a, b, c
                p = -sum(i*w for (i, j), w in zip(J, z)) % m
                q = sum(j*w for (i, j), w in zip(J, z)) % m
                g = sum(z) % m
                hits.add((p, q, g))
                for l, (i, j) in enumerate(J):
                    row = (p+i*g) % m
                    col = (q-j*g) % m
                    assert row == sum((i-u)*w for (u, v), w in zip(J, z) if i != u) % m
                    assert col == sum((v-j)*w for (u, v), w in zip(J, z) if j != v) % m
                    if g == 1:
                        faces.add((l, tuple(z[:l]+z[l+1:])))
                    count["slots"] += 1
            assert len(hits) == m**3
            assert len(faces) == len(J)*m*m
            count["faces"] += len(faces)
            count["fibres"] += 1
    print("simplex", dict(count))


def lifted(T, S, x, u, y):
    # Test all cells above the first slot and a repeated reserve column.
    points = set()
    blocks = set()
    m = len(S)

    def add(i, a, b):
        edge = frozenset((i*m+a, y*m+b, T[i][y]*m+S[a][b]))
        assert len(edge) == 3 and edge not in blocks
        blocks.add(edge)
        points.update(edge)

    for a, b in product(range(m), repeat=2):
        add(x, a, b)
    add(u, 0, 0)
    assert len(points) <= 3*m+2
    return len(blocks)


def reflection(T):
    n = len(T)
    L, _ = divisions(T)
    assert T == L
    out = Counter()
    S = binary(3)
    for x, u in permutations(range(n), 2):
        P = [L[x][e] for e in T[u]]
        seen, cycles = set(), {}
        for y in range(n):
            if y in seen:
                continue
            C = cycle(P, y)
            seen.update(C)
            if set(C).isdisjoint((x, u)):
                assert T[x][u] not in C
                cycles[frozenset(C)] = C
        slots, edges = [], set()
        for D, C in cycles.items():
            R = frozenset(T[x][y] for y in C)
            assert R != D and R in cycles and R == frozenset(T[u][y] for y in C)
            assert not (R & D)
            out["good"] += 1
            if min(R) < min(D):
                continue
            out["kept"] += 1
            if n <= 21 or out["kept"] % 101 == 0:
                out["lifts"] += lifted(T, S, x, u, C[0])
            for y in C:
                for i in (x, u):
                    block = frozenset((i, y, T[i][y]))
                    assert len(block) == 3 and block not in edges
                    slots.append(block)
                    edges.add(block)
        out["blocks"] += len(edges)
        assert len(edges) == n-3
        if n <= 21 or x == 0:
            points = set()
            for h, e in enumerate(slots, 1):
                points.update(e)
                assert len(points) <= h+3
                out["prefixes"] += 1
    assert out["good"] == 2*out["kept"]
    print("Steiner", n, dict(out))


def cosets():
    counts = Counter()
    for d in range(3, 9):
        T = binary(2**d-1)
        m = 2**(d-2)
        for x, y in product(range(m), repeat=2):
            i, j = m+x-1, 2*m+y-1
            assert T[i][j] == 3*m+(x ^ y)-1
            counts["coset cells"] += 1
    for T in (binary(3), binary(7), bose(5)):
        n = len(T)
        for index in range(1, 8):
            rows, cols, entries = set(), set(), set()
            for x, y in product(range(n), repeat=2):
                r = tuple(x if index >> j & 1 else j for j in range(3))
                c = tuple(y if index >> j & 1 else 2-j for j in range(3))
                v = tuple(T[i][z] for i, z in zip(r, c))
                assert v == tuple(T[x][y] if index >> j & 1 else T[j][2-j]
                                  for j in range(3))
                rows.add(r)
                cols.add(c)
                entries.add(v)
                counts["line cells"] += 1
            assert len(rows) == len(cols) == len(entries) == n
    print("reserves", dict(counts))


if __name__ == "__main__":
    template_counts()
    simplex()
    cosets()
    for table in (binary(7), bose(5), direct(binary(3), binary(7)),
                  direct(binary(7), bose(5))):
        reflection(table)
