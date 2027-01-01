"""Exact shape and local inequality checks for saturated-wedges.md."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations, product

stats = Counter()
d = Q(1, 15)


def subsets(points, size):
    return [frozenset(s) for s in combinations(sorted(points), size)]


def check_configuration(name, blocks):
    vertices = frozenset().union(*blocks)
    assert len(blocks) == 5 and all(len(e) == 6 for e in blocks)
    assert all(len(e & f) == 3 for e, f in combinations(blocks, 2))
    owners = {q: i for i, e in enumerate(blocks) for q in subsets(e, 4)}
    assert len(owners) == 75
    saturated = {}
    for i, j in combinations(range(5), 2):
        e, f = blocks[i], blocks[j]
        t = e & f
        axes = subsets(t, 2)
        for xs, ys in product(permutations(e-t), permutations(f-t)):
            hits = [{(a, b) for a, x in enumerate(xs) for b, y in enumerate(ys)
                     if h | {x, y} in owners} for h in axes]
            n = sum(map(len, hits))
            saturated[i, j] = saturated[j, i] = n == 3
            if name == "simplex":
                assert n == 3 and hits[0] == hits[1] == hits[2]
            elif i == 0:
                assert n == 3 and sorted(map(len, hits)) == [0, 0, 3]
                star = next(s for s in hits if s)
                assert any(len({v[k] for v in star}) == 1 for k in (0, 1))
            else:
                assert n == 1
            if n == 3:
                for h, low in permutations(range(3), 2):
                    diagonal = sum(a == b for a, b in hits[h])
                    assert len(hits[h]) <= len(hits[low]) + 3*diagonal
                    stats["axis comparisons"] += 1
            stats["ordered lists"] += 1

    for boundary in subsets(vertices, 5):
        for core in subsets(boundary, 2):
            q = [core | pair for pair in subsets(boundary-core, 2)]
            if not all(face in owners for face in q):
                continue
            ranks = [owners[face] for face in q]
            full = all(face in owners for face in subsets(boundary, 4))
            if len(set(ranks)) < 3:
                assert full and len(set(ranks)) == 1
                stats["internal"] += 1
            elif all(saturated[i, j] for i, j in combinations(ranks, 2)):
                assert full and name == "simplex"
                stats["forced triangles"] += 1
            else:
                assert not full and name == "pencil"
                assert sum(saturated[i, j] for i, j in combinations(ranks, 2)) == 2
                stats["two saturated only"] += 1


def check_lists():
    def cap(flags):
        k = sum(flags)
        cells = sum(2*d for x, y in product(flags, repeat=2) if x or y)
        if k >= 2:
            return cells
        return 9*d + 6*k*d
    for marks in product((False, True), repeat=6):
        total = 9*d + cap(marks[:3]) + cap(marks[3:])
        if all(marks):
            assert total == 3
        else:
            assert total <= Q(43, 15)
        stats["position tests"] += 1


if __name__ == "__main__":
    assert __debug__
    w = frozenset(range(5))
    check_configuration("simplex", [(w-{x}) | {5+2*x, 6+2*x} for x in w])
    k = frozenset({0, 1})
    check_configuration("pencil", [k | {2, 3, 4, 5}] +
                        [k | {x, 6, 7+2*j, 8+2*j} for j, x in enumerate(range(2, 6))])
    check_lists()
    assert stats["two saturated only"] == 6
    assert stats["forced triangles"] == 10
    print(dict(stats))
