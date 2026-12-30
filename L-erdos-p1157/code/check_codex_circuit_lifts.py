"""Finite certificate for circuit-lifts.md. All inputs are fixed and local.

A face omitting position i carries one copy of every old vertex and
cell. Coincident copies are permitted unless explicitly separated.
"""
from collections import Counter
from itertools import combinations


Q4 = [(0, 4, 1), (3, 5, 2), (6, 5, 1), (0, 5, 7), (3, 4, 8),
      (9, 4, 2), (6, 10, 2), (0, 11, 2), (0, 12, 8)]
L4 = (1, 3, 5, 7, 8)
L5 = [(2, 3, 12, 16, 19, 34), (2, 3, 12, 16, 18, 32)]
L6 = [(2, 5, 6, 54, 55, 65, 145), (1, 2, 30, 38, 50, 66, 107)]


def vertices(edges):
    return {x for e in edges for x in e}


def close(edges, initial):
    known = set(initial)
    while True:
        n = len(known)
        for a, b, c in edges:
            if (a in known) + (b in known) + (c in known) >= 2:
                known.update((a, b, c))
        if n == len(known):
            return known


def chart(edges):
    side = {}
    link = {}
    for a, b, c in edges:
        for i, t in enumerate((a, b, c)):
            assert side.setdefault(t, i) == i
        for x, y, z in ((a, b, c), (c, a, b), (b, c, a)):
            assert (x, y) not in link and (y, x) not in link
            link[x, y] = link[y, x] = z
    assert set(side) == set(range(len(side)))
    return link


def start():
    # Order of the old leaves is X, Z, Z, X. The other cell joins
    # positions 0 and 2. Each three determine a triangle on the diagonal.
    link = chart(Q4)
    roots = (0, 1, 2, 3)
    assert close(Q4, roots) == vertices(Q4)
    parents = [set() for _ in range(3)]
    for i, substitute in enumerate((6, 7, 8, 9)):
        x, a, y, c = [substitute if i == j else j for j in roots]
        s = link[x, a]
        assert s == link[c, y]
        for group, e in zip(parents, ((x, s, a), (c, s, y), (x, link[x, y], y))):
            group.add(e)
    assert all(len(group) == 3 for group in parents)
    assert set.union(*parents) == set(Q4)
    # Within either side cell a pair of different copies recovers
    # equality of the old diagonal from the two common leaves and the cell.
    tri = [(0, 4, 1), (3, 4, 2), (0, 5, 2)]
    for e in tri:
        pairs = [(i, j) for i, j in combinations(roots, 2)
                 if close(tri, (set(roots) - {i, j}) | set(e)) == vertices(tri)]
        assert any(set(combinations(J, 2)) <= set(pairs)
                   for J in combinations(roots, 3))


def check_leaves(edges, leaves):
    V = vertices(edges)
    assert len(set(leaves)) == len(leaves)
    for t in leaves:
        assert close(edges, set(leaves) - {t}) == V
    # Check that every one of the leaves occurs after at most k-1
    # cells when starting with any k of k+1 leaves.
    for t in leaves:
        layer = {frozenset(set(leaves) - {t})}
        for _ in range(len(leaves) - 2):
            new = set()
            for A in layer:
                for e in edges:
                    if len(A.intersection(e)) == 2:
                        new.add(A.union(e))
            layer = new
        assert any(t in A for A in layer)


def rings(edges, limit):
    adj = {x: [] for x in vertices(edges)}
    for a, b, c in edges:
        for x, y, z in ((a, b, c), (c, a, b), (b, c, a)):
            adj[x].append((y, z))
            adj[y].append((x, z))

    def follow(path, out):
        for j, z in adj[path[-1]]:
            if z in path or z in out:
                continue
            if j == path[0] and len(path) >= 3 and path[1] < path[-1]:
                yield path, out + [z]
            if j > path[0] and j not in path + out and len(path) < limit:
                yield from follow(path + [j], out + [z])

    for v in adj:
        yield from follow([v], [])


def single(edges, fixed):
    V = vertices(edges)
    for inside, outside in rings(edges, 5):
        if not fixed.issuperset(outside):
            continue
        extras = fixed - close(edges, inside)
        for J in combinations(sorted(extras), 5 - len(inside)):
            if close(edges, inside + list(J)) == V:
                return len(inside)
    return 0


def doubled(edges, fixed, key):
    # First copy has names 0..34. In the second copy only vertices
    # outside the common closure are renamed, in increasing order.
    name = dict(zip(sorted(vertices(edges) - fixed), range(35, 70)))
    whole = list(edges)
    for e in edges:
        if not fixed.issuperset(e):
            whole.append(tuple(name.get(i, i) for i in e))
    cases = {
        (1, 3, 4): ([1, 9, 35, 12], [0, 5], 3),
        (1, 4, 11): ([4, 11, 16, 43], [1, 2], 7)
    }
    inside, J, drop = cases[key]
    link = chart(whole)
    outside = [link[inside[i-1], inside[i]] for i in range(4)]
    assert len(set(inside + outside)) == 8
    assert close(whole, inside + J) == vertices(whole)
    assert drop in outside and len(set(outside + J)) == 6
    assert drop in close(whole, set(outside + J) - {drop})


def separate(edges, leaves, distinguished, scarcity):
    V = vertices(edges)
    d = len(leaves)
    pos = range(d)
    common = {}
    tests = Counter()
    good = {e: set() for e in distinguished}
    for i, j in combinations(pos, 2):
        K = close(edges, set(leaves) - {leaves[i], leaves[j]})
        assert not K.intersection((leaves[i], leaves[j]))
        common[i, j] = K
        for e in distinguished:
            if K.issuperset(e):
                tests["merged"] += 1
                continue
            fixed = close(edges, K.union(e))
            if fixed == V:
                tests["diagonal"] += 1
            elif scarcity:
                assert d == 6
                length = single(edges, fixed)
                if length:
                    tests["cycle" + str(length)] += 1
                else:
                    doubled(edges, fixed, (i, j, edges.index(e)))
                    tests["double"] += 1
            else:
                tests["unused"] += 1
                continue
            good[e].add((i, j))
    selected = {}
    for e, pairs in good.items():
        selected[e] = max((J for size in range(1, d + 1)
                           for J in combinations(pos, size)
                           if set(combinations(J, 2)) <= pairs),
                          key=lambda J: (len(J), J))
    return common, selected, tests

def lift(edges, leaves, distinguished, scarcity=False):
    check_leaves(edges, leaves)
    common, selected, stats = separate(edges, leaves, distinguished, scarcity)
    pos = range(len(leaves))
    # Only the identifications forced by known common inputs are made.
    code = {}
    for x in sorted(vertices(edges)):
        labels = list(pos)
        for (i, j), K in common.items():
            if x in K:
                a, b = labels[i], labels[j]
                labels = [min(a, b) if h in (a, b) else h for h in labels]
        for i in pos:
            code[x, i] = x, labels[i]
    idx = {v: i for i, v in enumerate(sorted(set(code.values())))}
    lift_v = {key: idx[v] for key, v in code.items()}

    def copy(e, i):
        return tuple(lift_v[x, i] for x in e)

    out = sorted({copy(e, i) for e in edges for i in pos})
    marked = {copy(e, i) for e in selected for i in selected[e]}
    assert len(marked) == sum(map(len, selected.values()))
    chart(out)
    roots = []
    for j, x in enumerate(leaves):
        group = {lift_v[x, i] for i in pos if i != j}
        assert len(group) == 1
        roots.append(group.pop())
    assert close(out, roots) == vertices(out)
    print("order", len(leaves), "formal cells", len(out),
          "vertices", len(vertices(out)), "distinguished", len(marked), dict(stats))
    return out, marked


def main():
    start()
    q, d = lift(Q4, L4, set(Q4))
    assert len(d) == len(q) == 30
    for branch in (0, 1):
        h, m = lift(q, L5[branch], d, branch == 1)
        assert len(m) == (106, 129)[branch]
        assert len(vertices(h)) == len(h) + 6
        g, final = lift(h, L6[branch], m)
        assert len(final) == (378, 433)[branch]


if __name__ == "__main__":
    main()
