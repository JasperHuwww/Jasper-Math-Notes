"""Finite bookkeeping tests for moving-rectangles.md, including varying masks."""
from collections import Counter, defaultdict
from itertools import product, combinations
from math import prod
from random import Random


def trial(n, rng, stats):
    V = range(n)
    table = {}
    for s in V:
        for b, c in enumerate(rng.sample(V, n)):
            if rng.random() < .9:
                table[b, s] = c
    K = max(Counter((b, c) for (b, s), c in table.items()).values(), default=0)
    y = rng.randrange(n)
    Z = {(b, s): (c-y) % n for (b, s), c in table.items()}
    F = [[int(rng.random() < .78) for b in V] for x in V]
    D = [{x for x in V if rng.random() < .84} for s in V]
    def f(x, b):
        return 2*F[x][b]-1

    def inside(tests, b, w, cols):
        return all(F[p][b] and F[p][w] and all(p in D[s] for s in cols)
                   for p in tests)

    arms = defaultdict(dict)
    for (b, s), z in Z.items():
        for w in V:
            if (w, s) in Z and inside([z], b, w, [s]) and Z[w, s] in D[s]:
                arms[table[b, s]][s, w] = (b, Z[w, s], z)
    groups = defaultdict(list)
    for q, graph in arms.items():
        counts = Counter()
        for (s, w), (b, x, z) in graph.items():
            for S, W in graph:
                B, X, zp = graph[S, W]
                assert z == zp
                if X not in D[s] or x not in D[S]:
                    continue
                signs = [f(X, b), f(X, w), f(x, B), f(x, W)]
                complete = inside([X], b, w, [s]) and inside([x], B, W, [S])
                assert 16*int(complete) == prod(1+h for h in signs)
                counts['xi'] += prod(signs) == 1
                counts['adjacent'] += (prod(signs) == 1 and (s == S or w == W))
                if complete:
                    groups[b, B, w, W].append((s, S))
        stats.update(counts)
        assert all(m <= K for m in Counter((w, x) for (s, w), (b, x, z) in graph.items()).values())
        for _ in range(120):
            a, c, e = rng.sample(V, 3)
            u, v, t = rng.sample(V, 3)
            cycle = [(a, u), (a, v), (c, v), (c, t), (e, t), (e, u)]
            if not all(r in graph for r in cycle):
                continue
            def H(edge, p):
                s, w = edge
                b = graph[edge][0]
                return f(p, b)*f(p, w)
            x = [graph[r][1] for r in cycle]
            assert prod(H(r, z0) for r in cycle for z0 in x) == 1
            lhs = prod(H(cycle[i], x[j])*H(cycle[j], x[i]) for i, j in combinations(range(6), 2))
            assert lhs == prod(H(cycle[i], x[i]) for i in range(6))
            stats['cycles'] += 1
    for (b, B, w, W), pairs in groups.items():
        def left(k):
            return [Z[b, k], Z[w, k]]
        def right(k):
            return [Z[B, k], Z[W, k]]
        by_j = defaultdict(set)
        for (s, S), (j, J0) in product(pairs, repeat=2):
            assert Z[b, s] == Z[B, S]
            if not all(p in D[S] for p in left(j)) or not all(p in D[j] for p in right(S)):
                continue
            assert inside(left(s)+left(j), B, W, [S])
            assert inside(right(S), b, w, [s, j])
            by_j[j].add((s, S))
            stats['first extensions'] += 1
        for j, extended in by_j.items():
            for (s, S), (s0, J) in product(extended, repeat=2):
                if not all(p in D[s] for p in right(J)) or not all(p in D[J] for p in left(s)):
                    continue
                assert inside(left(s)+left(j), B, W, [S, J])
                assert inside(right(S)+right(J), b, w, [s, j])
                stats['double extensions'] += 1
                if len({s, j, S, J}) == 4 and len({b, w, B, W}) == 4:
                    stats['distinct columns and rows'] += 1
    stats['tables'] += 1


if __name__ == '__main__':
    data = Counter()
    rng = Random(1157178)
    for n in (5, 7, 9):
        for _ in range(40):
            trial(n, rng, data)
    print(dict(data))

