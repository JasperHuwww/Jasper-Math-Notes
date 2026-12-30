"""Scope and fibre checks for cross-patterns.md, not a removal proof."""
from collections import Counter, defaultdict
from itertools import combinations, product
from random import Random

rng = Random(1157298)
stats = Counter()


def patterns(h):
    # Axes 0,1,2. Axis 1 carries a joint mark.
    cells = [{(a, i) for i in range(3)} for a in range(h)]
    marks = cells + [{(a, 1) for a in range(h)}]
    tests = [frozenset((u, v)) for left, right in combinations(cells, 2)
             for u in left for v in right if u[1] != v[1]]
    assert len(set(tests)) == 3*h*(h-1)
    for T in tests:
        for output in T:
            if output[1] == 1:
                continue
            test, = T-{output}
            a, b = output[0], test[0]
            args = cells[a]-{output}
            fixed = (b, 3-output[1]-test[1])
            assert fixed in cells[b] and fixed != test
            for S in marks + tests:
                if S == T:
                    continue
                sources = S & cells[a]
                if output in sources:
                    sources = args
                if (S & cells[b])-{fixed}:
                    assert len(sources) <= 1
                stats['scope'] += 1


def rectangles(a, d):
    rows, labels = list(range(a)), list(range(a, a+d))
    tests = [(x, y, t) for x in rows for y in labels
             for t in (rows[:x]+labels[:y-a])]
    assert len({frozenset(T) for T in tests}) == len(tests)
    marks = [rows, labels]+list(combinations(rows+labels, 2))
    for T in tests:
        for S in tests+marks:
            if T != S:
                assert len(set(T) & set(S)) <= 2
                stats['rectangle_scope'] += 1


def table(n):
    v = range(n)
    a, b, c = (rng.sample(v, n) for _ in range(3))
    E = {(i, j): c[(a[i]+b[j]) % n] for i, j in product(v, repeat=2)
         if rng.randrange(4)}
    Inv = {(j, u): i for (i, j), u in E.items()}
    G = {(i, u) for (i, j), u in E.items()}
    D = {(b, s) for b, s in product(v, repeat=2) if rng.randrange(4)}
    mark = {(x, b) for x, b in E if rng.randrange(5)}
    graph = Counter()
    via = Counter()
    arrays = Counter()
    via2 = Counter()
    A = {(b, s, p) for b, s, p in product(v, repeat=3) if rng.randrange(3)}
    J = {(b, s, t) for b, s, t in product(v, repeat=3) if rng.randrange(3)}
    for ((i, b), t), ((p, s), u) in product(E.items(), repeat=2):
        if (b, s) in D and (i, b) in mark and (p, s) in mark:
            graph[(i, s) in E, (p, b) in E, (s, t) in Inv, (b, u) in Inv,
                  (p, t) in G, (i, u) in G] += 1
        if (b, s, p) in A and (b, s, t) in J:
            arrays[b, s, (p, t) in G, (i, u) in G] += 1
    for u in v:
        for (b, t), i in Inv.items():
            pos = ((b, u) in Inv, (i, u) in G)
            if (i, b) not in mark:
                continue
            for s in v:
                if (s, u) not in Inv or (b, s) not in D:
                    continue
                p = Inv[s, u]
                if (p, s) not in mark:
                    continue
                mask1 = (p, b) in E
                mask2 = ((s, t) in Inv, (p, t) in G)
                via[(i, s) in E, mask1, mask2[0], pos[0], mask2[1], pos[1]] += 1
    for s in v:
        for (b, t), i in Inv.items():
            if (b, s, t) not in J:
                continue
            for u in v:
                if (s, u) in Inv and (b, s, Inv[s, u]) in A:
                    via2[b, s, (Inv[s, u], t) in G, (i, u) in G] += 1
    assert via == graph and via2 == arrays
    stats.update(boards=1, joint=sum(via.values()), moving=sum(via2.values()))

    for b in v:
        occurrences = defaultdict(set)
        col = Counter()
        for (a, s), t in E.items():
            if (b, t) not in Inv or (Inv[b, t], s) not in E or s == b:
                continue
            r = Inv[b, t]
            c = E[r, s]
            if (a, b) in E or (a, c) in G or (b, c) in Inv:
                continue
            occurrences[a, c].add(s)
            col[s, c] += 1
            assert Inv[s, c] == r and E[r, b] == t and Inv[s, t] == a
        assert max(col.values(), default=0) <= 1
        stats['triangles'] += sum(col.values())
        stats['repeated'] += sum(len(V)>1 for V in occurrences.values())


for k in range(2, 9):
    patterns(k)
for a, d in product(range(1, 8), repeat=2):
    rectangles(a, d)
for n in range(3, 12):
    for _ in range(20):
        table(n)
assert stats['repeated'] > 0
print(dict(stats))
