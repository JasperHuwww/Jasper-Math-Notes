"""Two-step endpoint multiplicities and masked conditional prediction identities."""
from collections import Counter, defaultdict
from itertools import product
from math import lcm, prod
from random import Random

rng = Random(1157385)
counts = Counter()


def run(n, trial):
    S = range(n)
    pairs = list(product(S, repeat=2))
    symbols = rng.sample(list(S), n)
    board = {(x, b):symbols[(x+b) % n] for x, b in pairs if rng.randrange(5) < 3}
    T = {(b, z):x for (x, b), z in board.items()}
    G = {(x, z) for (x, b), z in board.items()}
    def left(s, a, z):
        return (2*((a, z) in G)-1) if (s, z) in T else 0
    def right(b, c, z):
        return (2*((T[b, z], c) in G)-1) if (b, z) in T else 0
    edges = {}
    for (x, b), t in board.items():
        for s in S:
            if (s, t) not in T or (x, s) not in board:
                continue
            a, c = T[s, t], board[x, s]
            if (a, b) in board or (a, c) in G or (b, c) in T:
                continue
            if trial % 2 and rng.randrange(5) == 0:
                continue
            edges[(s, a), (b, c)] = x
    counts["boards"] += 1
    counts["listed edges"] += len(edges)
    if not edges:
        return
    for reverse in (False, True):
        X, Y = (right, left) if reverse else (left, right)
        L = defaultdict(dict)
        for u, v in edges:
            if reverse:
                u, v = v, u
            assert v[0] not in L[u]
            L[u][v[0]] = v
        neighbors = defaultdict(list)
        for u, D in L.items():
            for v in D.values():
                neighbors[v].append(u)
        paths, via = Counter(), Counter()
        for v, U in neighbors.items():
            assert len({u[0] for u in U}) == len(U)
            for u, w in product(U, repeat=2):
                paths[u, w] += 1
                via[u, w, v[0]] += 1
                for z in S:
                    a, b, c = X(*u, z), Y(*v, z), X(*w, z)
                    if a*b*c:
                        assert (a != c) <= (a != b)+(b != c)
                        counts["two-edge comparisons"] += 1
        assert max(via.values()) == 1
        for u, w in product(L, repeat=2):
            assert paths[u, w] == sum(L[w].get(j) == v for j, v in L[u].items())
            counts["integer endpoint formulas"] += 1
            if not reverse:
                s, a = u
                j, ap = w
                t, tp = board[a, s], board[ap, j]
                actual = 0
                for b, c in pairs:
                    if (s, c) not in T or (j, c) not in T:
                        continue
                    x, xp = T[s, c], T[j, c]
                    if board.get((x, b)) != t or board.get((xp, b)) != tp:
                        continue
                    if (u, (b, c)) in edges and (w, (b, c)) in edges:
                        actual += 1
                assert paths[u, w] == actual
                counts["real paired matchings"] += 1
                counts["off-diagonal repeated endpoints"] += (u != w and actual > 1)
        # Exact centering of a product conditional on an extra index and a fixed label.
        for r in {u[0] for u in L}:
            probes = [rng.randrange(n) for _ in range(4)]
            Z = [tuple(X(r, a, z) for z in probes) for a in S]
            weights = [rng.randrange(6) for _ in S]
            if not sum(weights):
                continue
            mass, signs = Counter(), Counter()
            for a in S:
                for i, t in enumerate(Z[a]):
                    mass[Z[a][:i]] += weights[a]
                    signs[Z[a][:i]] += weights[a]*t
            scale = lcm(*(m for m in mass.values() if m))
            d = {}
            for a in S:
                if not weights[a]:
                    continue
                d[a] = [scale*t-signs[Z[a][:i]]*(scale//mass[Z[a][:i]])
                        for i, t in enumerate(Z[a])]
                for i, z in enumerate(probes):
                    if (r, z) not in T:
                        assert d[a][i] == 0
                        counts["padded predictions"] += 1
                    for v in L.get((r, a), {}).values():
                        q = Y(*v, z)
                        if q and Z[a][i] == q:
                            assert d[a][i]*q >= 0
                            counts["active prediction signs"] += 1
            other = [rng.randint(-2, 2) for _ in probes]
            value = sum(weights[a]*prod(9*scale+u*v for u, v in zip(ds, other))
                        for a, ds in d.items())
            assert value == sum(weights)*(9*scale)**len(probes)
            counts["weighted normalizations"] += 1


for n in (4, 5, 6, 7, 8, 9):
    for trial in range(35):
        run(n, trial)
for k, x in sorted(counts.items()):
    print(k, x)

