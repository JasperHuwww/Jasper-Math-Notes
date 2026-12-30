"""Finite accounting for abelian-steps, linear-cones and sparse-slopes."""

from collections import Counter
from itertools import product
from random import Random

rng = Random(485216)
cnt = Counter()


def group(p, d):
    W = list(product(range(p), repeat=d))
    G = list(product(range(1, p), W))
    one = G[0]

    def mul(g, h):
        a, x = g
        b, y = h
        return a*b % p, tuple((u+a*v) % p for u, v in zip(x, y))

    def inv(g):
        a, x = g
        h = pow(a, -1, p)
        return h, tuple(-h*u % p for u in x)

    invs = {x: inv(x) for x in G}
    prod = {(x, y): mul(x, y) for x, y in product(G, repeat=2)}
    F = {(x, y) for x, y in prod if rng.randrange(4)}
    table = {(x, y): prod[y, invs[x]] for x, y in prod}
    steps = Counter()
    for x, y in F:
        for X, Y in F:
            if (x, Y) not in F or (X, y) not in F or table[x, Y] != table[X, y]:
                continue
            g = prod[invs[x], X]
            assert Y == prod[y, invs[g]]
            assert (table[x, y] == table[X, Y]) == (prod[g, g] == one)
            steps[g] += 1
            cnt["matching squares"] += 1

    uses = Counter()
    exact = 0
    for z in W:
        H = [(a, tuple((1-a)*v % p for v in z)) for a in range(1, p)]
        assert all(prod[x, y] == prod[y, x] and prod[x, y] in H for x, y in product(H, repeat=2))
        uses.update(H)
        left = {frozenset(prod[x, h] for h in H) for x in G}
        representatives = [next(iter(c)) for c in left]
        assert len(representatives) == len(W)
        for x0, y0 in product(representatives, repeat=2):
            for u, v, g in product(H, repeat=3):
                x = prod[x0, u]
                y = prod[y0, v]
                X = prod[x0, prod[u, g]]
                Y = prod[y0, prod[v, invs[g]]]
                if (x, y) in F and (x, Y) in F and (X, y) in F and (X, Y) in F:
                    exact += prod[g, g] != one
                cnt["coset steps"] += 1
    assert uses[one] == len(W)
    assert all(uses[g] == int(g[0] != 1) for g in G if g != one)
    assert exact == sum(val for g, val in steps.items() if g[0] != 1 and prod[g, g] != one)
    cnt["excluded translation steps"] += sum(val for g, val in steps.items() if g[0] == 1 and g != one)
    cnt["seven-vertex steps in subgroups"] += exact


def cone(p, d):
    F = range(p)
    V = list(product(F, repeat=d))
    n = len(V)
    W = list(product(V, repeat=2))
    zero = V[0]

    def plus(u, v):
        return tuple((i+j) % p for i, j in zip(u, v))

    def times(a, x):
        return tuple(tuple(i*a % p for i in v) for v in x)

    def add(x, y):
        return plus(x[0], y[0]), plus(x[1], y[1])

    def dot(u, v):
        return sum(i*j for i, j in zip(u, v)) % p

    def ortho(x, y):
        return (dot(x[0], y[1])+dot(x[1], y[0])) % p == 0

    def sumset(A, B):
        return {add(x, y) for x, y in product(A, B)}

    for trial in range(4):
        mat = rng.choices(V, k=d)
        dual = [tuple(-a % p for a in row) for row in zip(*mat)]
        graph = [(u, tuple(dot(u, row) for row in mat)) for u in V]
        opposite = {(u, tuple(dot(u, row) for row in dual)) for u in V}
        assert all(ortho(x, y) for x, y in product(graph, opposite))
        U = [x if rng.randrange(3) else (x[0], rng.choice(V)) for x in graph]
        Y = [y if rng.randrange(3) else (y[0], rng.choice(V)) for y in opposite]
        normal = {x: sum(ortho(x, y) for y in Y) for x in W}
        assert sum((p*z-n)**2 for z in normal.values()) <= p*p*n**3
        assert sum(normal[x] for x in graph) == n*len(opposite.intersection(Y)) + (
            n-len(opposite.intersection(Y)))*(n//p)
        cnt["normal masses"] += len(W)
        for _ in range(300):
            x, y = rng.choices(U, k=2)
            a, b = rng.choices(F, k=2)
            assert normal[add(times(a, x), times(b, y))] >= sum(ortho(x, z) and ortho(y, z) for z in Y)
            cnt["common orthogonality sums"] += 1

        # Exact reconstruction. Adding a bad graph point must either violate
        # the projection size condition or exhibit a nonzero vertical vector.
        for change in (False, True):
            edges = rng.sample(graph, n//p+1)
            if change:
                x = edges[0]
                edges[0] = (x[0], plus(x[1], V[1]))
            T = {times(a, x) for a, x in product(F, edges)}
            T2 = sumset(T, T)
            assert len({x[0] for x in T2}) == n
            T4 = sumset(T2, T2)
            T6 = sumset(T4, T2)
            bad = [v for u, v in T6 if u == zero and v != zero]
            if bad:
                assert len(sumset(T6, T)) >= p*len(edges)
                cnt["vertical obstructions"] += 1
            else:
                lift = dict(T2)
                assert len(lift) == len(T2) == n
                assert all(plus(lift[x], lift[y]) == lift[plus(x, y)] for x, y in product(V, repeat=2))
                assert all(times(a, x) in T2 for a, x in product(F, T2))
                cnt["linear reconstructions"] += 1


def slopes():
    for m in (3, 4, 7, 10, 16, 22):
        for _ in range(8):
            A = rng.choices(range(m), k=rng.randrange(1, 2*m+1))
            p = Counter((i-j) % m for i, j in product(A, repeat=2))

            def convolution(f, g):
                h = Counter()
                for (i, c), (j, z) in product(f.items(), g.items()):
                    h[(i+j) % m] += c*z
                return h

            prodlaw = Counter({0: 1})
            ratios = Counter({0: 1})
            for j in range(1, 7):
                old = ratios[0]
                ratios = convolution(ratios, p)
                prodlaw = convolution(prodlaw, Counter(A))
                assert ratios[0] == sum(w*w for w in prodlaw.values())
                assert ratios[0] <= old*len(A)**2
                assert convolution(ratios, ratios)[0] == sum(w*w for w in ratios.values())
                cnt["slope collision identities"] += 1


if __name__ == "__main__":
    for parameters in [(3, 1), (5, 1), (7, 1), (3, 2)]:
        group(*parameters)
    for parameters in [(2, 2), (3, 2), (2, 3), (5, 2)]:
        cone(*parameters)
    slopes()
    for key, n in sorted(cnt.items()):
        print(f"{key}: {n}")
