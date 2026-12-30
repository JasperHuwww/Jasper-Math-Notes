"""Finite audit of the compressed S(2,5) lift over AG(2,5), including actual pair inverses."""
from itertools import combinations, product
from collections import defaultdict
from random import Random

rng = Random(11571049)
V = tuple(product(range(5), repeat=2))


def interp(x, v, y, w, t):
    return (v + (w-v)*(t-x)*pow((y-x) % 5, -1, 5)) % 5


def line(x, y):
    return tuple(sorted(tuple((a+t*(b-a)) % 5 for a, b in zip(x, y)) for t in range(5)))


def mul(a, b):
    # Powers of a root of X^2+X+1 have binary representatives 1,2,3.
    return 0 if a*b == 0 else 1+(a+b-2) % 3


lines = sorted({line(x, y) for x, y in combinations(V, 2)})
assert len(lines) == 30
through = {p: [i for i, B in enumerate(lines) if p in B] for p in V}
basis = [next(p for p in V if p not in B) for B in lines]
roles = [{p: i for i, p in enumerate(B)} for B in lines]
for B in lines:
    assert all(tuple(interp(0, a, 1, b, t) for a, b in zip(B[0], B[1])) == p
               for t, p in enumerate(B))

# Build tests and independently factor the bipartite graph at each unordered cross.
uses = defaultdict(list)
tests = [[] for _ in lines]
angles = []
for z in V:
    for i, j in combinations(through[z], 2):
        X, U = [tuple(x for x in lines[v] if x != z) for v in (i, j)]
        cover = set()
        for a, h in product(range(1, 4), range(4)):
            links = tuple((x, U[mul(a, s) ^ h]) for s, x in enumerate(X))
            assert len(set(u for x, u in links)) == 4
            for xu, yv in combinations(links, 2):
                cover.add((xu, yv))
            A = {z: (0, None)}
            D = {z: (0, None)}
            for t, (p, u) in enumerate(links, 1):
                A[p] = (t, u)
                D[u] = (t, p)
                key = (i, j, a, h)
                uses[min(p, u), max(p, u)].append((i if p < u else j, j if p < u else i, key))
            tests[i].append((z, j, a, h, A))
            tests[j].append((z, i, a, h, D))
        assert len(cover) == 72
        angles.append((z, i, j))

labels = {}
for (p, u), edges in uses.items():
    parts = {i for i, j, key in edges}
    assert len(parts) == 5 and len(edges) == 60
    for s in range(12):
        chosen = {}

        def augment(i, seen):
            for x, j, key in edges:
                if x != i or j in seen:
                    continue
                seen.add(j)
                if j not in chosen or augment(chosen[j][0], seen):
                    chosen[j] = (i, j, key)
                    return True
            return False

        assert all(augment(i, set()) for i in sorted(parts))
        for edge in chosen.values():
            i, j, key = edge
            edges.remove(edge)
            labels[p, u, key] = labels[u, p, key] = s
    assert not edges

# Coordinate keys are (neighbour, slot), where slot 12 denotes the sail.
def field():
    return rng.randrange(5)


def point(x):
    return ({(u, s): field() for u in V if u != x for s in range(13)},
            {(a, h, j): field() for a, h, j in product(range(1, 4), range(4), through[x][:-1])},
            (field(), field(), field()))


def evaluate(g, p):
    return (g[0]+g[1]*p[0]+g[2]*p[1]) % 5


def colour(x, X, y, Y):
    c = [(X[0][y, s]+Y[0][x, s]) % 5 for s in range(12)]
    ss = [0, 0]
    for p, P, u, U in ((x, X, y, Y), (y, Y, x, X)):
        ss[int(p < u)] = (P[0][u, 12]+evaluate(U[2], p)) % 5
    return tuple(c+ss)


def star(P, a, h, i, j):
    return (P[1].get((a, h, i), 0)-P[1].get((a, h, j), 0)+int(i > j)) % 5


def completion(i, x, X, y, Y):
    B = lines[i]
    coords = {p: {} for p in B}
    hats = {p: {} for p in B}
    potentials = {p: {} for p in B}
    C = colour(x, X, y, Y)
    t = roles[i]

    def value(v, w, p):
        return interp(t[x], v, t[y], w, t[p])

    for s in range(12):
        H = {x: (0, 0), y: ((int(x < y)*C[s]-X[0][y, s]) % 5,)*2}
        for v in B:
            if v not in (x, y):
                H[v] = ((int(x < v)*C[s]-X[0][v, s]) % 5,
                        (int(y < v)*C[s]+H[y][0]-Y[0][v, s]) % 5)
        for p in B:
            for u in B:
                if p != u:
                    coords[p][u, s] = (int(p < u)*C[s]+value(*H[p], u)-value(*H[u], p)) % 5
    G = {x: X[2], y: Y[2]}
    w = basis[i]
    for v in B:
        if v not in G:
            readings = ((x, (C[12+int(x < v)]-X[0][v, 12]) % 5),
                        (y, (C[12+int(y < v)]-Y[0][v, 12]) % 5),
                        (w, value(evaluate(X[2], w), evaluate(Y[2], w), v)))
            possible = [g for g in product(range(5), repeat=3) if all(
                evaluate(g, u) == target for u, target in readings)]
            G[v], = possible
    for u in V:
        if u in B:
            for p in B:
                if p != u:
                    coords[p][u, 12] = (C[12+int(p < u)]-evaluate(G[u], p)) % 5
        else:
            a = X[0][u, 12]-C[12+int(x < u)]-t[x]**2
            b = Y[0][u, 12]-C[12+int(y < u)]-t[y]**2
            for p in B:
                coords[p][u, 12] = (value(a, b, p)+t[p]**2+C[12+int(p < u)]) % 5
    for z, j, a, h, R in tests[i]:
        key = (min(i, j), max(i, j), a, h)
        back = int(i > j)

        def read(p, P):
            if p == z:
                return star(P, a, h, i, j)
            u = R[p][1]
            s = labels[p, u, key]
            return (P[0][u, s]-back*C[s]) % 5

        l, m = read(x, X), read(y, Y)
        for p in B:
            v = interp(R[x][0], l, R[y][0], m, R[p][0])
            if p == z:
                hats[z][a, h, j] = (v-back) % 5
            else:
                u = R[p][1]
                s = labels[p, u, key]
                assert (u, s) not in coords[p]
                coords[p][u, s] = (v+back*C[s]) % 5
    for p in B:
        for a, h in product(range(1, 4), range(4)):
            anchor = hats[p].get((a, h, through[p][-1]), 0)
            for j in through[p][:-1]:
                potentials[p][a, h, j] = (anchor-hats[p].get((a, h, j), 0)) % 5
        assert len(coords[p])+len(potentials[p])+3 == 375
    actual = {p: (coords[p], potentials[p], G[p]) for p in B}
    assert actual[x] == X and actual[y] == Y
    return C, actual


def run():
    inverses = sails = opposite = 0
    for i, B in enumerate(lines):
        x, y = rng.sample(B, 2)
        C, D = completion(i, x, point(x), y, point(y))
        for p, u in combinations(B, 2):
            assert completion(i, p, D[p], u, D[u]) == (C, D)
            inverses += 1
        for v in V:
            if v in B:
                continue
            for g in product(range(5), repeat=3):
                assert sum((D[p][0][v, 12]+evaluate(g, p)) % 5 == C[12+int(p < v)]
                           for p in B) <= 2
                sails += 1
    for z, i, j in angles:
        Z = point(z)
        x = next(p for p in lines[i] if p != z)
        u = next(p for p in lines[j] if p != z)
        C, A = completion(i, z, Z, x, point(x))
        U = point(u)
        for s in range(12):
            U[0][z, s] = (C[s]-Z[0][u, s]) % 5
        U[0][z, 12] = (C[12+int(u < z)]-evaluate(Z[2], u)) % 5
        U = (U[0], U[1], ((C[12+int(z < u)]-Z[0][u, 12]) % 5, 0, 0))
        E, D = completion(j, z, Z, u, U)
        assert E == C
        pairs = [(p, v) for p in A if p != z for v in D if v != z]
        values = {(p, v): colour(p, A[p], v, D[v]) for p, v in pairs}
        for (p, v), (q, w) in combinations(pairs, 2):
            if p != q and v != w:
                assert not values[p, v] == values[q, w] == C
                opposite += 1
    print('Bases, pair recoveries, sail probes, opposite tests',
          len(lines), inverses, sails, opposite)


if __name__ == '__main__':
    run()

