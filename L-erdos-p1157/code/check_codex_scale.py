"""Finite accounting for scale-transfer.md. No asymptotic inference."""
from collections import Counter, defaultdict
from itertools import product
from random import Random

from check_codex_centre import triangles
from check_codex_pivots import partial_latin


def sign(test):
    return 2*int(test)-1


def trial(n, edges, rng, stats):
    arcs, xy, xz, yz = triangles(n, edges)
    v = range(n)
    m = Counter(tr[:3] for tr in arcs.values())
    left, right = defaultdict(dict), defaultdict(dict)
    for a, b, c, r, s, t in arcs.values():
        assert s not in left[a, b] and s not in right[c, b]
        left[a, b][s] = c
        right[c, b][s] = a
        stats["occurrences"] += 1
        for p in v:
            if (p, b) not in xy:
                continue
            z = xy[p, b]
            W = sign((p, c) in xz)*sign((a, z) in xz)
            X, Y = sign((p, t) in xz), sign((r, z) in xz)
            f, h = sign((p, s) in xy), sign((s, z) in yz)
            if X == Y:
                stats["angle errors"] += 1
                continue
            ex, ez = Y == 1 and W != f, X == 1 and W != h
            u, w = f*X, h*Y
            err = abs(-W*(u+w)-2*int(f != h))
            assert err == 4*int((ex or ez) and f != h)
            stats["mixed checks"] += 1
            stats["charged failures"] += err > 0
    for table in (left, right):
        for row in table.values():
            hist = Counter(row.values())
            assert sum(hist.values()) <= n
            for l in range(1, max(hist.values())+1):
                labels = {q for q in row.values() if hist[q] >= l and rng.randrange(3)}
                assert len(labels) <= n//l
                stats["rank budgets"] += 1
    assert sum(m.values()) == len(arcs)
    stats["systems"] += 1


def access(n, edges, rng, stats):
    # Use nA, multiplying by four at each step. All intermediate terms are integers.
    maps = [{} for _ in range(n)]
    for p, b, z in edges:
        maps[b][p] = z
    grid = list(product(range(n), repeat=2))
    moves = defaultdict(list)
    for P in maps:
        for i, j in product(P, repeat=2):
            moves[i, P[j]].append((j, P[i]))
    u = [rng.randrange(2) for _ in range(n)]
    w = [rng.randrange(2) for _ in range(n)]
    test = {(p, z): u[p]*w[z] for p, z in grid}
    D = {k: rng.randrange(-8, 9) for k in grid}
    mass = {k: D[k]**2 for k in grid}
    def apply(f):
        return {k: 4*sum(f[l] for l in moves[k]) for k in grid}
    def pairing(f, g):
        return sum(f[k]*g[k] for k in grid)
    mask = test
    energy = mass
    for _ in range(4):
        assert pairing(mask, mass) == pairing(test, energy)
        mask, energy = apply(mask), apply(energy)
        stats["transport identities"] += 1
    moved = apply(mass)
    error = sum(abs(moved[k]-n*mass[k]) for k in grid)
    correction = sum(abs(4*len(moves[k])-n)*mass[k] for k in grid)
    flips = sum((D[k]+D[l])**2 for k in grid for l in moves[k])
    differences = sum((D[k]-D[l])**2 for k in grid for l in moves[k])
    assert max(0, error-correction)**2 <= 16*flips*differences
    stats["weighted checks"] += 1


def main():
    stats = Counter()
    rng = Random(880113)
    for n in (1, 2, 3):
        for E in partial_latin(n):
            trial(n, E, rng, stats)
    for n in (4, 5, 6, 8, 11, 12, 16, 20):
        for seed in range(36):
            x, y = (rng.sample(range(n), n) for _ in range(2))
            E = [(a, b, (x[a]+y[b]) % n) for a, b in product(range(n), repeat=2)
                 if rng.randrange(5) < 1+seed % 4]
            trial(n, E, rng, stats)
            access(n, E, rng, stats)
    print(dict(stats))


if __name__ == "__main__":
    main()
