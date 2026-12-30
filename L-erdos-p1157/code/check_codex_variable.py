"""Finite accounting checks for variable-tests.md and rotation-weights.md."""
from collections import Counter, defaultdict
from itertools import permutations, product
from random import Random

from check_codex_pivots import partial_latin


def restricted(n, maps, keep, counts):
    # Repetitions and arbitrary nonuniform output marginals are allowed.
    # Work in counts, with k^2 n^2 as common denominator.
    k = len(maps)
    ins = Counter()
    outs = Counter()
    err = 0
    restricted_maps = [{i: j for i, j in m.items() if j in keep} for m in maps]
    ranges = [set(m.values()) for m in maps]
    for m in restricted_maps:
        assert len(set(m.values())) == len(m)
        ins.update(m.keys())
        outs.update(m.values())
    for i, j in product(range(k), repeat=2):
        x, y = restricted_maps[i], restricted_maps[j]
        err += sum(x[u] in ranges[j] and y[u] in ranges[i] for u in x.keys() & y.keys())
    size = sum(ins.values())
    h = len(keep)
    common = sum(v*v for v in ins.values())
    alt = sum(v*(k-v) for v in outs.values())
    assert size*size <= n*common
    assert common <= 2*alt+err
    assert h*alt <= h*size*k-size*size
    assert alt <= k*(h*k-size)
    counts['common input estimates'] += 1


def check(n, edges, rng, counts):
    xy = {(x, y): t for x, y, t in edges}
    xz = {(x, t): y for x, y, t in edges}
    yz = {(y, t): x for x, y, t in edges}
    assert len(edges) == len(xy) == len(xz) == len(yz)
    rows = [dict() for _ in range(n)]
    by_t = [dict() for _ in range(n)]
    for x, y, t in edges:
        rows[x][y] = t
        by_t[t][x] = y
    keep = {t for t in range(n) if rng.getrandbits(1)}
    restricted(n, rng.choices(rows, k=n+1), keep, counts)
    marks = {e[:2] for e in edges if rng.randrange(5)}
    steps = Counter()
    moved = Counter()
    first = Counter()
    weight = {(p, s): rng.randrange(12) if (p, s) not in xy else 0
              for p, s in product(range(n), repeat=2)}
    for t, m in enumerate(by_t):
        for a, p in product(m, repeat=2):
            s, d = m[a], m[p]
            steps[p, s, t] = (a, d)
            assert yz[s, t] == a and xz[p, t] == d
            moved[a, d] += weight[p, s]
            counts['moves'] += 1
        for a, r, p in permutations(m, 3):
            s, b, d = m[a], m[r], m[p]
            if (r, s) not in xy or (p, b) not in xy or (a, d) not in xy:
                continue
            c, z, u = xy[r, s], xy[p, b], xy[a, d]
            if any(k in xy for k in ((a, b), (p, s), (r, d))):
                continue
            counts['directed cycles'] += 1
            if (p, c) in xz and (a, z) in xz or (p, c) not in xz and (a, z) not in xz:
                continue
            counts['cyclic discrepancies'] += 1
            if any(k in xz for k in ((a, c), (p, u), (r, z))):
                continue
            if any(k in yz for k in ((b, c), (s, u), (d, z))):
                continue
            if not {(r, b), (r, s), (p, b)} <= marks:
                continue
            if ((p, c) in xz) != ((r, u) in xz):
                i, j, k = p, a, r
                dest = (p, b)
                counts['first rotation'] += 1
            else:
                i, j, k = r, p, a
                dest = (r, s)
                counts['second rotation'] += 1
            l, h = m[i], m[j]
            v, w = xy[j, l], xy[k, h]
            assert ((k, v) in xz) != ((i, w) in xz)
            assert (i, h) not in xy and (i, v) not in xz and (h, v) not in yz
            assert steps[k, l, t] == dest and dest in marks
            first[k, l, t, h] += 1
    assert max(first.values(), default=0) <= 2
    multiplicity = Counter()
    for p, s, t, b in first:
        multiplicity[p, s, t] += 1
    assert max(multiplicity.values(), default=0) <= n
    assert sum(moved[i] for i in marks) == sum(
        weight[p, s] for (p, s, t), dest in steps.items() if dest in marks)
    assert sum(weight[p, s]*v for (p, s, t), v in multiplicity.items()) <= n*sum(
        moved[i] for i in marks)
    counts['systems'] += 1


if __name__ == '__main__':
    rng = Random(1157169)
    counts = Counter()
    for edges in partial_latin(3):
        check(3, edges, rng, counts)
    assert counts['systems'] == 11776
    for n in (6, 8, 11, 13, 17, 23):
        for _ in range(80):
            p, q, r = [rng.sample(range(n), n) for _ in range(3)]
            rho = rng.uniform(.32, .72)
            edges = [(p[i], q[j], r[(i+j) % n]) for i, j in product(range(n), repeat=2)
                     if rng.random() < rho]
            check(n, edges, rng, counts)
    assert min(counts['first rotation'], counts['second rotation']) > 0
    print(dict(counts))

