"""Exact local checks for mixed-cells.md. No limit steps are tested."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from random import Random

d = Q(1, 15)
stats = Counter()
rng = Random(1535)


def verify_matrices(blocks, t=4):
    def sets(e, k):
        return [frozenset(s) for s in combinations(sorted(e), k)]
    faces = {q for e in blocks for q in sets(e, t)}
    for e, h in combinations(blocks, 2):
        pivot = e & h
        assert len(pivot) == 3 and len(e) == len(h) == 6
        for ys, zs in product(permutations(e-h), permutations(h-e)):
            matrices = []
            for axis in sets(pivot, 2):
                matrices.append([[int(axis | {y, z} in faces)
                                  for z in zs] for y in ys])
            for a, b, c in permutations(matrices):
                mixed = sum(a[i][0]+a[0][i] for i in [1, 2])
                def score(m):
                    return 2*m[0][0]+sum(m[i][j] for i in (1, 2) for j in (1, 2))
                for u, v in product((0, 1), repeat=2):
                    cost = 2*mixed + u*score(b) + v*score(c)
                    assert cost <= 2+2*a[0][0]
                    stats["masked comparisons"] += 1
                    if cost == 2+2*a[0][0]:
                        stats["equalities"] += 1
                    if cost > 2:
                        stats["corner needed"] += 1


def pivot_weights():
    # A small link with edge-disjoint cliques built greedily.
    for _ in range(60):
        size = rng.randrange(12, 38)
        groups = [[] for _ in range(size)]
        seen = set()
        for attempt in range(size*size):
            points = sorted(rng.sample(range(size), 4))
            edges = set(permutations(points, 2))
            if edges & seen:
                continue
            seen |= edges
            for x in points:
                groups[x].append([v for v in points if v != x])
        labels = [rng.randrange(6) for _ in range(size)]
        # P is constant in its first coordinate per part.
        p = [[rng.randrange(16) for _ in labels] for _ in range(6)]
        value = Q(0)
        for x, blocks in enumerate(groups):
            by_part = [[] for _ in p]
            for g in blocks:
                for y in g:
                    by_part[labels[y]].append((y, [u for u in g if u != y]))
            for part in by_part:
                if not part:
                    continue
                total = 0
                for (y, partners), (yp, partnersp) in product(part, repeat=2):
                    total += sum(p[labels[y]][z] for z in partnersp)
                    total += sum(p[labels[yp]][z] for z in partners)
                    stats["list pairs"] += 1
                value += Q(total, len(part))
        assert value == 4*sum(p[labels[y]][z] for y, z in seen)
        stats["weighted link sums"] += 1


def scalar():
    assert 4*(Q(4,7)-Q(3,8)) == Q(11,14)
    assert Q(11,14)-Q(3,5)-Q(13,21)/5 == Q(13,210)
    for k in range(1001):
        p = Q(7,4)+Q(k,8000)
        r = 1-1/p
        f = (11-5*p)/(3*(p-1))
        assert 0 < f <= 1
        assert 6*Q(2,3)*(p*d-d) == 4*(1-3*d*(p+2+(p-1)*f))/2
        lower = 4*(4*d/r-3*p*d)
        upper = 1-3*d*(2-f)
        gap = lower-upper
        assert gap == (10-12*(p-1)**2)/(15*(p-1))
        assert gap >= Q(13,210)
        stats["scalar tests"] += 1


if __name__ == "__main__":
    assert __debug__
    w = frozenset(range(5))
    verify_matrices([(w-{x}) | {5+2*x, 6+2*x} for x in w])
    k = frozenset({0, 1})
    verify_matrices([k | {2, 3, 4, 5}] +
                    [k | {x, 6, 7+2*j, 8+2*j} for j, x in enumerate(range(2, 6))])
    assert stats["corner needed"] > 0
    pivot_weights()
    scalar()
    print(dict(stats))
