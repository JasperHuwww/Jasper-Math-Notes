"""Standalone check of triangle-splitting.md with fixed witnesses.

No dependency on the program which found the diagram or the witnesses.
"""
from collections import Counter
from itertools import combinations, product

CELLS = (
    (0,1,6), (2,3,7), (4,5,8), (9,1,7),
    (0,10,7), (11,3,6), (2,12,6), (4,13,7),
    (4,3,14), (2,15,8), (2,5,16), (17,5,7),
    (9,5,18), (19,1,8), (4,1,20), (4,21,18),
    (19,22,7), (23,1,14), (24,5,14), (23,5,25),
    (4,26,25), (19,27,14), (28,15,7), (9,15,29),
    (2,1,30), (2,31,29), (32,1,16), (2,33,18),
    (32,34,7), (0,5,35), (36,10,8), (4,10,37),
    (4,38,35), (36,39,7), (40,10,14), (40,5,41),
    (4,42,41), (36,43,14), (0,15,44), (2,10,45),
    (2,46,44), (47,10,16), (2,48,35), (47,49,7),
    (4,50,6), (11,51,8), (11,5,52), (53,5,6),
    (19,54,6), (55,51,6), (0,51,56), (11,1,57),
    (11,58,56), (59,1,52), (11,60,35), (59,61,6),
    (4,12,62), (63,1,62), (64,5,62), (63,5,65),
    (4,66,65), (19,67,62), (68,15,6), (32,69,6),
)
CANDIDATES = [
    [21,22,2,(0, 2, 3, 4, 5, 18),(2, 4, 5)],
    [21,31,2,(0, 2, 3, 4, 5, 18),(2, 5, 18)],
    [22,31,2,(0, 1, 2, 4, 5, 9),(1, 4, 9)],
    [24,28,2,(0, 1, 2, 3, 4, 5),(2, 3, 4)],
    [24,55,2,(1, 2, 3, 4, 5, 11),(3, 4, 11)],
    [25,29,[2, 4, 9, 23],(2, 4, 5, 9),(5,)],
    [25,56,[0, 4, 11, 23],(0, 4, 5, 11),(5,)],
    [26,27,2,(0, 1, 2, 4, 5, 23),(1, 4, 23)],
    [26,31,[2, 4, 9, 23],(2, 4, 5, 9),(5,)],
    [26,33,[2, 4, 9, 23],(2, 4, 5, 9),(5,)],
    [26,34,[1, 3, 5, 26],(1, 3, 4, 5),(4,)],
    [26,58,[0, 4, 11, 23],(0, 4, 5, 11),(5,)],
    [26,60,[0, 4, 11, 23],(0, 4, 5, 11),(5,)],
    [26,61,[1, 3, 5, 26],(0, 1, 3, 5),(0,)],
    [27,31,2,(0, 1, 2, 4, 5, 9),(1, 5, 9)],
    [27,33,[1, 3, 5, 27],(1, 3, 4, 5),(4,)],
    [27,34,[2, 4, 19, 32],(1, 2, 4, 5),(1,)],
    [27,58,2,(0, 1, 2, 4, 5, 11),(0, 1, 5)],
    [27,60,[1, 3, 5, 27],(1, 3, 4, 5),(4,)],
    [27,61,[1, 3, 5, 27],(0, 1, 3, 5),(0,)],
    [28,55,2,(0, 1, 2, 3, 4, 5),(2, 3, 4)],
    [29,56,[0, 2, 9, 11],(0, 2, 4, 5, 9),(4, 5)],
    [31,58,[0, 2, 9, 11],(0, 2, 4, 5, 11),(4, 5)],
    [33,34,2,(0, 1, 2, 4, 5, 9),(1, 2, 9)],
    [33,60,[0, 2, 9, 11],(0, 2, 5, 9),(5,)],
    [33,61,[1, 3, 5, 33],(0, 1, 3, 5),(0,)],
    [34,60,[1, 3, 5, 34],(1, 2, 3, 5),(2,)],
    [34,61,[1, 3, 5, 34],(0, 1, 3, 5),(0,)],
    [38,39,2,(1, 2, 3, 4, 5, 35),(2, 4, 5)],
    [38,46,2,(1, 2, 3, 4, 5, 35),(2, 5, 35)],
    [38,54,2,(0, 1, 2, 3, 4, 5),(0, 1, 4)],
    [38,58,2,(0, 2, 3, 4, 5, 51),(0, 4, 51)],
    [39,42,1,(1, 2, 3, 4, 5, 10),(1, 2, 3)],
    [39,43,1,(1, 2, 3, 4, 5, 10),(1, 2, 3)],
    [39,46,2,(0, 1, 2, 4, 5, 10),(0, 4, 10)],
    [39,54,2,(0, 1, 2, 3, 4, 5),(0, 1, 4)],
    [39,58,2,(0, 2, 3, 4, 5, 51),(0, 4, 51)],
    [39,66,[0, 2, 4, 63],(0, 2, 3, 4, 5),(3, 5)],
    [39,67,2,(0, 1, 2, 3, 4, 5),(0, 1, 5)],
    [40,63,[0, 2, 4, 40],(0, 2, 3, 4),(3,)],
    [41,44,[0, 2, 4, 40],(0, 2, 4, 5),(5,)],
    [41,65,[0, 2, 4, 63],(0, 2, 3, 4, 5),(3, 5)],
    [42,43,2,(1, 2, 4, 5, 10, 40),(4, 10, 40)],
    [42,46,[0, 2, 4, 40],(0, 2, 4, 5),(5,)],
    [42,48,[0, 2, 4, 40],(0, 2, 3, 4),(3,)],
    [42,49,[3, 5, 10, 42],(0, 2, 3, 5),(0,)],
    [42,66,[0, 2, 4, 63],(0, 2, 3, 4, 5),(3, 5)],
    [42,67,[0, 2, 4, 40],(0, 1, 2, 4, 5),(1, 5)],
    [42,69,[0, 2, 4, 40],(0, 1, 2, 4, 5),(1, 5)],
    [43,46,2,(0, 1, 2, 4, 5, 10),(0, 5, 10)],
    [43,48,[3, 5, 10, 43],(3, 4, 5, 10),(4,)],
    [43,49,[3, 5, 10, 43],(0, 2, 3, 5),(0,)],
    [43,66,[0, 2, 4, 63],(0, 2, 3, 4, 5),(3, 5)],
    [43,67,[1, 3, 10, 12],(1, 3, 4, 5, 10),(4, 5)],
    [43,69,[3, 5, 10, 43],(0, 1, 2, 3, 5),(0, 1)],
    [44,65,[0, 2, 4, 63],(0, 2, 4, 5),(5,)],
    [45,57,2,(1, 2, 3, 4, 5, 11),(1, 2, 3)],
    [46,54,2,(0, 1, 2, 3, 4, 5),(0, 1, 4)],
    [46,58,2,(0, 2, 3, 4, 5, 51),(0, 4, 51)],
    [46,66,[0, 2, 4, 63],(0, 2, 4, 5),(5,)],
    [46,67,2,(0, 1, 2, 3, 4, 5),(0, 1, 5)],
    [47,59,[6, 7, 16, 52],(2, 3, 5, 6),(2,)],
    [48,49,2,(0, 1, 2, 4, 5, 10),(0, 2, 10)],
    [48,66,[0, 2, 4, 63],(0, 2, 4, 5),(5,)],
    [48,67,[1, 5, 12, 48],(1, 4, 5, 12),(4,)],
    [48,69,2,(0, 1, 2, 3, 4, 5),(0, 1, 2)],
    [49,61,[6, 7, 16, 52],(0, 1, 7, 16),(0,)],
    [49,66,[0, 2, 4, 63],(0, 2, 3, 4, 5),(3, 5)],
    [49,67,[1, 5, 12, 49],(0, 1, 2, 3, 5),(0, 3)],
    [49,69,2,(0, 1, 2, 3, 4, 5),(0, 1, 5)],
    [51,58,1,(1, 2, 3, 4, 5, 6),(1, 2, 3)],
    [54,58,2,(0, 1, 2, 4, 5, 11),(0, 1, 4)],
    [60,61,2,(0, 1, 2, 4, 5, 11),(0, 1, 5)],
    [64,68,2,(1, 2, 3, 4, 5, 12),(2, 4, 12)],
    [66,67,2,(1, 2, 3, 4, 5, 63),(1, 4, 63)],
    [66,69,[1, 5, 12, 66],(0, 1, 2, 5),(0,)],
    [67,69,[1, 5, 12, 67],(0, 1, 2, 5),(0,)]
]

SEEDS = set(range(6))
V = set(range(70))


def diagram():
    assert len(set(CELLS)) == 64
    assert sum(len(set().union(*Q)) == 6 for Q in combinations(CELLS, 3)) == 66
    spans4 = Counter(len(set().union(*Q)) for Q in combinations(CELLS, 4))
    assert min(spans4) == 8 and spans4[8] == 2201
    parts = [set(axis) for axis in zip(*CELLS)]
    assert [len(S) for S in parts] == [20, 30, 20]
    assert set.union(*parts) == V
    for i, j in combinations(range(3), 2):
        assert len({(e[i], e[j]) for e in CELLS}) == 64
    # a s t p b z r d c
    # 0 1 2 3 4 5 6 7 8
    prior = {tuple(v for e in es for v in e) for es in product(CELLS, repeat=3)}
    pools = [None] * 4
    pools[3] = prior
    for level, (i, j) in [(2, (2, 5)), (1, (3, 6)), (0, (1, 7))]:
        pools[level] = {q for q in pools[level+1] if q[i] == q[j]}
    current = [sum(CELLS[:3], ())]
    for level, fixed, live in [(3, (6, 7), (0, 1, 3, 4)),
                                (2, (1,), (4, 2, 7, 8)),
                                (1, (), (0, 2, 6, 8))]:
        following = []
        assert set(current) <= pools[level]
        for face in combinations(live, 3):
            def projection(q):
                return tuple(q[k] for k in fixed + face)
            index = {projection(q): q for q in pools[level-1]}
            assert len(index) == len(pools[level-1])
            following.extend(index[projection(q)] for q in current)
        current = following
    assert len(current) == 64 and len(set(current)) == 41
    assert len({(q[0], q[4], q[8]) for q in current}) == 41
    assert {q[k:k+3] for q in current for k in (0, 3, 6)} == set(CELLS)
    assert all(q[0] != q[6] and q[1] != q[4] and q[2] != q[8] for q in current)
    return parts


def closure(E, items):
    known = set(items)
    while True:
        targets = {v for e in E if len(e-known) == 1 for v in e-known}
        if not targets:
            return known
        known |= targets


def verify_rectangle(eq, out, basis, given):
    # A rectangle + two further values determine the entire assignment.
    # The four entries + these values need only five generators.
    columns = {tuple(eq(t) for t in e) for e in CELLS}
    E = [set(e) for e in columns]
    targets = {eq(v) for v in V}
    for k in range(3):
        places = [e for e in columns if e[k] in out]
        for selection in combinations(places, 4):
            sizes = [len(set(q)) for q in zip(*selection)]
            if set(e[k] for e in selection) != set(out):
                continue
            if sorted(sizes) != [2, 2, 4]:
                continue
            if len({e[:k]+e[k+1:] for e in selection}) != 4:
                continue
            base = set(sum(selection, ()))
            for extra in [()] + [(j,) for j in SEEDS]:
                aux = set(given) | set(extra)
                support = set(basis) | set(extra)
                if len(aux) > 2 or len(support) > 5:
                    continue
                if not set(out) | aux <= closure(E, support):
                    continue
                if closure(E, base | aux) == targets:
                    return True
    return False


def verify_masks(eq, kind, basis, active):
    # Sweep through all possible disjoint-mask derivations, using the full diagram.
    E = [set(eq(x) for x in e) for e in CELLS]
    assert len(set(basis)) == 6 and len(set(active)) == 3 and set(active) <= set(basis)
    assert closure(E, basis) == {eq(v) for v in V}
    can = {v: set() for v in V}
    for v in basis:
        can[v].add(frozenset({v} if v in active else ()))
    while True:
        start = sum(map(len, can.values()))
        for e in E:
            for a in e:
                b, c = e-{a}
                for B, C in product(can[b], can[c]):
                    if not (B & C):
                        can[a].add(B | C)
                for A, B, C in product(can[a], can[b], can[c]):
                    if kind == 1 and A-(B | C):
                        return True
                    if kind == 2 and len(A) == len(B) == len(C) == 2 and len({A, B, C}) == 3:
                        return True
        if sum(map(len, can.values())) == start:
            return False


def verify():
    parts = diagram()
    assert closure([set(e) for e in CELLS], SEEDS) == V
    pairs = {(i, j) for S in parts for i, j in combinations(sorted(S), 2)}
    counts = Counter()
    for i, j, kind, basis, extra in CANDIDATES:
        pairs.remove((i, j))
        def eq(t):
            return i if t == j else t
        if type(kind) is list:
            assert verify_rectangle(eq, kind, basis, extra), (i, j)
            counts['four entries'] += 1
        else:
            assert verify_masks(eq, kind, basis, extra), (i, j)
            counts['Latin triangle' if kind == 2 else 'one live input'] += 1
    # Instead of expanding terms, freeze five original vertices.
    # A derived quantity is fixed (0) or injective in the live input (1).
    for root in SEEDS:
        state = {u: int(u == root) for u in SEEDS}
        for number, e in enumerate(CELLS, 6):
            assert max(e) == number
            a, b = sorted(e)[:2]
            if a in state and b in state and state[a]+state[b] <= 1:
                state[max(e)] = state[a]+state[b]
        separated = {(i, j) for i, j in pairs if i in state and j in state and state[i] != state[j]}
        counts['five frozen'] += len(separated)
        pairs -= separated
    assert not pairs
    assert sum(counts.values()) == 815
    print(dict(counts))


if __name__ == '__main__':
    verify()
