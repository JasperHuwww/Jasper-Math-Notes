"""Exact finite checks for shadow-frames, frame-probes and frame-examples.

Use rational dot products in the nonorthonormal coordinate basis.
These checks do not certify the compactness or removal steps.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random

rng = Random(774108)
stats = Counter()
matchings = [[(0, 1), (2, 3)], [(0, 2), (1, 3)], [(0, 3), (1, 2)]]


def sign(t):
    assert t
    return 1 if t > 0 else -1


def model(groups):
    M = sum(groups[0])
    h = {(g, i): a for g, row in enumerate(groups) for i, a in enumerate(row)}
    assert all(sum(row) == M for row in groups)
    inds = [[i for i in h if i[0] == g] for g in range(4)]
    sides = [[(i, j, s) for a, b in matching
              for i, j, s in product(inds[a], inds[b], (-1, 1))]
             for matching in matchings]
    mass = {}
    roots = {}
    norm = {i: Q(M, 2 * h[i]) for i in h}
    for side in sides:
        gram = Counter()
        for u in side:
            i, j, s = u
            mass[u] = Q(h[i] * h[j], 4 * M * M)
            roots[u] = {i: 1, j: s}
            for a, b in product(roots[u], repeat=2):
                gram[a, b] += mass[u] * roots[u][a] * roots[u][b]
        assert sum(mass[u] for u in side) == 1
        for a, b in product(h, repeat=2):
            assert gram[a, b] * norm[a] == Q(a == b, 4)
    dot = {(u, v): sum(norm[i]*t*roots[v].get(i, 0) for i, t in roots[u].items())
           for u, v in product(roots, repeat=2)}
    for side, other in zip(sides, sides[1:]+sides[:1]):
        E = 0
        for u in side:
            assert sum(2 * mass[v] * abs(dot[u, v]) for v in other) == 1
            for v in other:
                E += 4 * mass[v] * mass[u] * dot[u, v]**2
                if dot[u, v]:
                    assert abs(dot[u, v]) < min(dot[u, u], dot[v, v])
        assert E == Q(len(h), 4)

    entries = []
    pos = neg = 0
    check_pair = Counter()
    for u, v, w in product(*sides):
        d = dot[u, v]*dot[v, w]*dot[w, u]
        if not d:
            continue
        stats['class triangles'] += 1
        val = 8 * mass[u] * mass[v] * mass[w] * abs(d)
        # Decide the support directly from the indices and class signs.
        involved = set(u[:2]+v[:2]+w[:2])
        supported = len(involved) == 3 and u[2]*v[2]*w[2] == -1
        if d > 0:
            neg += val
        else:
            pos += val
        assert supported == (d < 0)
        if supported:
            entries.append((u, v, w))
            for a, b in ((u, v), (v, w), (w, u)):
                check_pair[a, b] += 1
                assert check_pair[a, b] == 1
            assert len({mass[a]*mass[b]*abs(dot[a, b])
                        for a, b in ((u, v), (v, w), (w, u))}) == 1
            for i in h:
                assert (roots[u].get(i, 0)
                        - sign(dot[u, v])*roots[v].get(i, 0)
                        - sign(dot[u, w])*roots[w].get(i, 0)) == 0
    assert pos == Q(1, 4) and neg - pos == Q(len(h), 8)
    for k in range(3):
        side = sides[k]
        other = sides[(k+1) % 3]+sides[(k+2) % 3]
        classes = defaultdict(list)
        for u in side:
            classes[tuple(abs(dot[u, v]) for v in other)].append(u)
        for us in classes.values():
            assert len(us) in (2, 4)
            marked = [e[k:]+e[:k] for e in entries if e[k] in us]
            codes = set()
            for u in us:
                codes.add(tuple(u in ab for ab in combinations(us, 2)) if len(us) > 2
                          else (u == us[0],))
            assert len(codes) == len(us)
            for u, v, w in marked:
                for a, b in combinations(us, 2):
                    bit = sign(dot[a, v]*dot[b, v]*dot[a, w]*dot[b, w]) < 0
                    assert bit == (u in (a, b))
                    stats['pair coordinates'] += 1
                if len(us) == 2:
                    # Use the sum of all coordinates outside this index pair.
                    def phi(x):
                        return sum(t for i, t in roots[x].items() if i not in us[0][:2])
                    a = us[0]
                    bit = sign(dot[a, v]*phi(v)*dot[a, w]*phi(w)) < 0
                    assert bit == (u == a)
                    stats['two-line coordinates'] += 1
    return h, sides, entries, dot


def physical(data, N):
    h, sides, entries, dot = data
    M = sum(h[i] for i in h if i[0] == 0)
    n = 4 * M*M * N
    table = []
    for classes in entries:
        indices = sorted(set(sum((u[:2] for u in classes), ())))
        for x, y in product(range(N), repeat=2):
            perms = {i: rng.sample(range(h[i]), h[i]) for i in indices}
            for vals in product(*(range(h[i]) for i in indices)):
                d = dict(zip(indices, vals))
                row = []
                for u, tag in zip(classes, (x, y, x ^ y)):
                    row.append((u, d[u[0]], d[u[1]], tag))
                    for i in u[:2]:
                        d[i] = perms[i][d[i]]
                table.append(tuple(row))
    assert len(table) == n*n//M
    for k in range(3):
        deg = Counter(e[k] for e in table)
        assert len(deg) == n and set(deg.values()) == {4 * M*N}
        assert len({(e[k], e[(k+1) % 3]) for e in table}) == len(table)
    stats['physical entries'] += len(table)
    for a in range(N):
        def twist(x):
            i, j, s = x[0]
            return (i, j, s * (-1)**(bin(a & x[3]).count('1') % 2))
        for x, y, z in table:
            u, v, w = map(twist, (x, y, z))
            assert dot[u, v]*dot[v, w]*dot[w, u] < 0
            stats['functional tests'] += 1
    if all(t == 1 for t in h.values()):
        cells = {(x, y): z for x, y, z in table}
        if M == 2:
            adjacency = [set((e[j], e[(j+1) % 3]) for e in table)
                         for j in range(3)]
            # Precompute the two incident neighbourhoods.
            from_y, to_x = defaultdict(set), defaultdict(set)
            for y, z in adjacency[1]:
                from_y[y].add(z)
            for z, x in adjacency[2]:
                to_x[x].add(z)
            common = {(y, x): from_y[y] & to_x[x] for x, y in adjacency[0]}
            def change(x):
                i, j, s = x[0]
                return (i, j, -s if x[3] % 2 else s)
            def value(t):
                return sign(dot[t[0], t[1]])*sign(dot[t[1], t[2]])*sign(dot[t[2], t[0]])
            for x, y in adjacency[0]:
                for z in common[y, x]:
                    stats['boundary triangles'] += 1
                    stats['boundary changes'] += int(value((x[0], y[0], z[0])) *
                        value((change(x), change(y), change(z))) < 0)
            assert stats['boundary triangles'] == 6*stats['boundary changes']
        for x, y, z in table:
            for a in range(1, N):
                x2, y2 = x[:3]+(x[3]^a,), y[:3]+(y[3]^a,)
                assert cells[x2, y2] == z and cells[x, y2] == cells[x2, y] != z
                stats['ordered intercalates'] += 1


for groups in ([[1]]*4, [[1, 1]]*4, [[2, 1], [1, 2], [1, 1, 1], [2, 1]],
               [[1, 3], [2, 2], [1, 1, 2], [3, 1]]):
    data = model(groups)
    physical(data, 4 if max(data[0].values()) > 1 else 8)
print(dict(stats))
