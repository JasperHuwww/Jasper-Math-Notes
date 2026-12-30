"""Independent finite face and span checks for fano-links."""
from collections import Counter
from itertools import product, permutations, combinations

from check_grid_ramsey import projective, sublines, sub, mult


def charts(n, binary, stats, keep=lambda x, y, s: True):
    add = (lambda x, y: x ^ y) if binary else (lambda x, y: (x+y) % n)
    diff = (lambda x, y: x ^ y) if binary else (lambda x, y: (x-y) % n)
    faces = [set() for _ in range(4)]
    pre = Counter()
    cells = set()
    for a, c, p, d in product(range(n), repeat=4):
        x1, x2 = diff(p, a), diff(d, c)
        y1, y2 = add(c, p), add(a, d)
        s = add(a, c)
        assert add(x1, s) == y1 and add(x2, s) == y2
        f, g = diff(y2, x1), diff(y1, x2)
        if binary:
            assert f == g == add(p, d)
        positions = [(x1, y1, s), (x2, y2, s), (x1, y2, f), (x2, y1, g)]
        if not all(keep(*pos) for pos in positions):
            continue
        if x1 == x2:
            assert len(set(positions)) == 1
            word = (a, c, p, d)
            for i in range(4):
                face = word[:i]+word[i+1:]
                assert face not in faces[i]
                faces[i].add(face)
            stats["chart roots"] += 1
        else:
            assert len(set(positions)) == 4
            pre[tuple(positions)] += 1
            stats["proper"] += 1
            cells.add(frozenset(positions))
    assert max(pre.values(), default=0) <= n
    return cells


def main():
    stats = Counter()
    for m in (3, 5, 6, 7):
        charts(m, False, stats)
    for m in (4, 8, 16):
        charts(m, True, stats, lambda x, y, s: (x+y+2*s) % 5 != 0)

    plane = projective()
    parent = {pair: L for L in plane for pair in permutations(L, 2)}
    assert len(parent) == 420
    points = list(product(sub, repeat=2))
    directions = [(1, a) for a in sub]+[(0, 1)]
    reps = [(x, y, 1) for x, y in points]+[(x, y, 0) for x, y in directions]
    index = {tuple(mult(c, a) for a in v): i for i, v in enumerate(reps) for c in sub if c}
    assert len(index) == 63
    for A in plane:
        x, y = sorted(A)[:2]
        for z in set(range(21))-A:
            binary = {i: index[tuple((a if i & 1 else 0) ^ (b if i & 2 else 0) ^
                                      (c if i & 4 else 0) for a, b, c in zip(reps[x], reps[y], reps[z]))]
                      for i in range(1, 8)}
            assert len(set(binary.values())) == 7
            lines = set()
            for i, j in combinations(range(1, 8), 2):
                block = parent[binary[i], binary[j]]
                assert binary[i ^ j] in block
                lines.add(block)
            assert len(lines) == 7 and A in lines
            for four in combinations(lines, 4):
                if len(set.intersection(*[set(line) for line in four])):
                    continue
                if all(not set.intersection(*[set(line) for line in three])
                       for three in combinations(four, 3)):
                    assert len(set.union(*[set(line) for line in four])) == 14
                    stats["projective lifts"] += 1
            stats["projective roots"] += 1

    design = sublines()
    derive = [L for L in design if 16 in L]
    c = sub[2]
    invX = {mult(1 ^ c, x): x for x in range(16)}
    invS = {mult(c, s): s for s in range(16)}
    assigned = {}
    for x, s in permutations(range(16), 2):
        X, S = mult(1 ^ c, x), mult(c, s)
        y = X ^ S
        block, = [L for L in derive if {x, y, s} <= L]
        assigned[X, y, S] = block
    good = charts(16, True, stats, lambda X, y, S: invX[X] != invS[S])
    for result in good:
        if len({invX[x] for x, y, s in result} | {y for x, y, s in result} |
               {invS[s] for x, y, s in result}) < 6:
            continue
        lifts = {assigned[z] for z in result}
        if len(lifts) == 4:
            assert len(set.union(*[set(line) for line in lifts])) <= 11
            stats["subline lifts"] += 1
    assert stats["subline lifts"] and stats["projective lifts"] == 7*21*16
    print(stats)


if __name__ == "__main__":
    main()

