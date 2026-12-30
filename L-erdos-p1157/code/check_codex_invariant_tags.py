"""Finite identities for invariant-tags.md and tagged-rate.md."""
from collections import Counter
from itertools import product
from math import comb
from random import Random

rng = Random(20261230)
tally = Counter()


def relabel(p, row, col, swap):
    def l(i, j):
        if swap:
            i, j = j, i
        return p[2*(i ^ row)+(j ^ col)]
    return tuple(l(i, j) for i, j in product(range(2), repeat=2))


def orbit_counts():
    for d in range(1, 13):
        orbits = set()
        for p in product(range(d), repeat=4):
            if any(not (p[i] or p[j]) for i, j in [(0, 1), (2, 3), (0, 2), (1, 3)]):
                continue
            orbit = [relabel(p, *g) for g in product(range(2), repeat=3)]
            orbits.add(min(orbit))
            tally["active products"] += 1
        assert len(orbits) == 3*comb(d+2, 4)
        tally["orbits"] += len(orbits)


def test_partial(n):
    k = range(n)
    M = [{x: (s-x) % n for x in k if rng.randrange(5)} for s in k]
    T = [[rng.randrange(3) for y in k] for x in k]
    F = [[rng.randint(-2, 2) for y in k] for x in k]
    G = [[sum(F[i][v]*F[j][v] for v in k) for j in k] for i in k]
    H = [[sum(F[u][i]*F[u][j] for u in k) for j in k] for i in k]
    mixed = other = change = diag = cross = 0
    for m in M:
        for i, j in product(m, repeat=2):
            mixed += G[i][j]*H[m[i]][m[j]]
            a, b = F[i][m[j]], F[j][m[i]]
            change += (a-b)**2
            diag += a*a
            cross += a*b
        other += sum(sum(F[i][v]*F[u][m[i]] for i in m)**2
                     for u, v in product(k, repeat=2))
    assert mixed == other
    assert change == 2*(diag-cross)
    # Check the composition of two partial rectangle moves against the norm identity.
    t = rng.randrange(3)
    f = [[F[i][j]*int(T[i][j] == t) for j in k] for i in k]

    def bx(a, b, x, y, u, v):
        return a[x][u]*a[x][v]*b[y][u]*b[y][v]

    maps = [{j: i for i, j in m.items()} for m in M]
    pulls = [[[f[q[v]][m[x]] if v in q and x in m else 0 for v in k] for x in k]
             for m, q in zip(M, maps)]
    norm = total = 0
    for i, j, x, y in product(k, repeat=4):
        norm += sum(bx(p, p, i, j, x, y) for p in pulls)**2
        for s, m in enumerate(M):
            q = maps[s]
            if i in m and j in m and x in q and y in q:
                total += bx(f, f, i, j, x, y)*sum(
                    bx(p, p, q[x], q[y], m[i], m[j]) for p in pulls)
    assert total == norm
    tally["partial boards"] += 1
    tally["rectangle tests"] += n**4


def test_rounding():
    # Coordinates are scaled by the reciprocal mesh. The 0/1 rounding choices
    # are enumerated with exact probabilities for a three-dimensional row.
    for a in product(range(6), repeat=3):
        cov = [[0]*3 for _ in range(3)]
        for sample in product(range(5), repeat=3):
            h = [5*int(s < u)-u for s, u in zip(sample, a)]
            for i, j in product(range(3), repeat=2):
                cov[i][j] += h[i]*h[j]
        assert all(cov[i][j] == (125*a[i]*(5-a[i]) if i == j else 0)
                   for i, j in product(range(3), repeat=2))
        tally["lattice rows"] += 1


if __name__ == "__main__":
    orbit_counts()
    for n in range(2, 8):
        for _ in range(10):
            test_partial(n)
    test_rounding()
    print(dict(tally))
