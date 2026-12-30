"""Direct rectangle and prism counts for prism-overlap.md."""
from collections import Counter, defaultdict
from itertools import product
from random import Random

from check_codex_centre import triangles
from check_codex_pivots import partial_latin


def sumsq(a):
    return sum(x*x for x in a.values())


def check(n, E, rng, stats, binary=False):
    edges = list(E)
    arcs, xy, xz, yz = triangles(n, edges)
    degree = Counter(s for x, s, t in edges)
    dom = range(n)
    pairs = list(product(dom, repeat=2))
    directions = defaultdict(set)
    outputs = defaultdict(set)
    support = set()
    for x, s, t in edges:
        for y, j, u in edges:
            if t == u:
                directions[s, j].add((x, y))
            if x == y:
                outputs[s, j].add((t, u))
            if s == j:
                support.add(((x, y), (t, u)))
    assert len(support) == sumsq(degree)
    # Independent ordered rectangle histogram.
    histogram = Counter()
    for x, y in pairs:
        common = [s for s in dom if (x, s) in xy and (y, s) in xy]
        for s, j in product(common, repeat=2):
            histogram[xy[x, s], xy[x, j], xy[y, s], xy[y, j]] += 1
    N = sumsq(histogram)
    sumL = sumV = joint = 0
    gram = {}
    for d, e in product(pairs, repeat=2):
        u = len(directions[d] & directions[e])
        v = len(outputs[d] & outputs[e])
        gram[d, e] = min(u, v)
        sumL += u*u
        sumV += v*v
        joint += u*v
    assert sumL == N == sumV and joint <= N
    keys = defaultdict(list)
    full = Counter()
    for a, s, t in edges:
        for b in dom:
            if (b, t) in yz:
                r = yz[b, t]
                if (r, s) in xy:
                    full[a, b, xy[r, s]] += 1
    for d in pairs:
        for e, v in product(directions[d], outputs[d]):
            keys[e, v].append(d)
    assert sum(len(ds)**2 for ds in keys.values()) == joint
    assert sum(len(keys[key]) for key in support) == sumsq(full)
    assert sumsq(full)**2 <= len(support)*joint
    if binary:
        assert sumsq(full) == n**4 and joint == N == n**5
        stats['binary equalities'] += 1

    marked = set(edge for edge in edges if rng.randrange(6))
    valid = defaultdict(list)
    for a, b, c, r, s, t in arcs.values():
        if all(x in marked for x in [(a, s, t), (r, b, t), (r, s, c)]):
            valid[a, b, c].append((s, r, t))
    restricted = defaultdict(set)
    for choices in valid.values():
        for (s, r, t), (j, w, u) in product(choices, repeat=2):
            key = ((r, w), (t, u))
            assert key in support and (s, j) in keys[key]
            restricted[key].add((s, j))
            stats['marked pairs'] += 1
            stats['distinct marked pairs'] += s != j
    assert sum(len(ds) for ds in restricted.values()) == sum(len(R)**2 for R in valid.values())
    for selected in [restricted, {key: keys[key] for key in support}]:
        for cutoff in sorted({1, max(n//3, 1), n}):
            bad = 0
            for ds in selected.values():
                for d in ds:
                    good = [e for e in ds if gram[d, e] >= cutoff]
                    bad += len(good) < cutoff
                    if d[0] != d[1]:
                        assert sum(len(set(d+e)) < 4 for e in good) <= 4
            assert bad*bad <= 3*cutoff*n**7
            stats['bad-list bounds'] += 1
    stats['systems'] += 1


def main():
    stats = Counter()
    rng = Random(95484)
    for n in range(1, 4):
        for edges in partial_latin(n):
            check(n, edges, rng, stats)
    for n in [1, 2, 4, 8, 16]:
        check(n, [(x, s, x^s) for x, s in product(range(n), repeat=2)],
              rng, stats, binary=True)
    for n in range(4, 15):
        for trial in range(9):
            A, B = (rng.sample(range(n), n) for _ in range(2))
            check(n, [(x, s, (A[x]+B[s]) % n)
                      for x, s in product(range(n), repeat=2)
                      if rng.randrange(3)], rng, stats)
    print(dict(stats))


if __name__ == '__main__':
    main()
