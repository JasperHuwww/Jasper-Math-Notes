"""Exact checks for arbitrary lifts and for dual differences in S_3."""
from collections import Counter
from itertools import permutations, product, combinations

S = tuple(permutations(range(3)))
identity = S[0]
mult = {(x, y): tuple(x[i] for i in y) for x, y in product(S, repeat=2)}
inv = {x: tuple(x.index(i) for i in range(3)) for x in S}
stats = Counter()


def dual(corners):
    # Assigning each triangle of face points the three signed edge
    # differences checks the Latin relations even across a dual loop.
    size = 1+max(max(t) for t in corners)
    pairs = sorted(set((i, j) for t in corners for i, j in combinations(sorted(t), 2)))
    loads = Counter()
    for x in product(S, repeat=size):
        diff = {(i, j): mult[inv[x[i]], x[j]] for i, j in pairs}
        for i, j, k in corners:
            assert mult[diff[i, j], diff[j, k]] == diff[i, k]
            stats["corner triples"] += 1
            stats["order sensitive"] += mult[diff[j, k], diff[i, j]] != diff[i, k]
        loads[tuple(diff.values())] += 1
    assert min(loads.values()) == max(loads.values()) == len(S)
    assert len(loads) == len(S)**(size-1)
    stats["face assignments"] += sum(loads.values())


def representative_test():
    # Normal subgroup of S_3 x C_m, take every choice of representatives.
    m = 37
    for i, j, x, y in product(range(m), range(m), S, S):
        xy = ((i+j) % m, mult[x, y])
        yx = ((j+i) % m, mult[y, x])
        comm = (xy[0]-yx[0]) % m, mult[xy[1], inv[yx[1]]]
        assert comm[0] == 0
        stats["bounded commutators"] += 1
        stats["nonidentity"] += comm[1] != identity


if __name__ == "__main__":
    representative_test()
    dual(list(combinations(range(4), 3)))
    # Triangular prism, then the local dual around a bridge with
    # repeated outer face 0 and different opposite faces 1 and 4.
    dual([tuple(sorted((i, j, k))) for i, j in ((0,1),(1,2),(2,0)) for k in (3,4)])
    dual(list(combinations(range(4), 3)) + [(0, 0, 1), (0, 0, 4)])
    print(dict(stats))
