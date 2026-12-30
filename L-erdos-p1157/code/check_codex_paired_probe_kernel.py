"""Exact finite coupling tests for paired-probe-kernel.md."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, permutations, product
from random import Random

stats = Counter()
rng = Random(1157344)


def reduce_row(pivots, x, add=False):
    x = dict(x)
    while x:
        k = min(x)
        if k not in pivots:
            if add:
                pivots[k] = {i: Q(y, x[k]) for i, y in x.items()}
            return False
        t = x[k]
        for j, value in pivots[k].items():
            u = x.get(j, 0) - t * value
            if u:
                x[j] = u
            else:
                x.pop(j, None)
    return True


def tensor(x, y):
    result = Counter()
    for (i, a), (j, b) in product(x.items(), y.items()):
        result[min(i, j), max(i, j)] += a * b
    return {k: v for k, v in result.items() if v}


def test_couplings(n, perms, groups):
    # Couplings are mixtures within each group. All groups together
    # cover each pair equally often, including groups of different sizes.
    ids = list(range(n))
    all_pairs = Counter((x, p[x]) for idx in sum(groups, []) for p in [perms[idx]]
                        for x in ids)
    assert len(all_pairs) == n*n and len(set(all_pairs.values())) == 1
    edges = [Counter((x, perms[i][x]) for i in g for x in ids) for g in groups]
    basis = {}
    for graph in edges:
        columns = [{x: 1, n+z: 1} for x, z in graph]
        for v, w in combinations_with_replacement(columns, 2):
            reduce_row(basis, tensor(v, w), True)
    stats["coupling families"] += 1
    # Every mixed product of centered tests belongs to the row span.
    for i, j in product(ids[1:], repeat=2):
        assert reduce_row(basis, tensor({0: -1, i: 1}, {n: -1, n+j: 1}))
        stats["mixed identities"] += 1
    for I, J in product(combinations(ids, n//2), repeat=2):
        ok = any(all(sum(graph[x, z] for z in J) == sum(graph[q, y] for q in I)
                     for graph in edges for x, y in zip(I, partner))
                 for partner in permutations(J))
        active = {**{i: 1 for i in I}, **{n+j: 1 for j in J}}
        hit = reduce_row(basis, tensor(active, active))
        if ok:
            assert hit
            stats["matched tests"] += 1
        elif not hit:
            stats["failures without intensity balance"] += 1
        else:
            stats["passing despite imbalance"] += 1


def transposition_example():
    # Three classes, four atoms each. Every active fraction is strict.
    ids = list(range(3))
    perm = [tuple((b-i) % 3 for i in ids) for b in ids]
    assert all(p[p[i]] == i for p in perm for i in ids)
    assert Counter((i, p[i]) for p in perm for i in ids) == Counter(product(ids, ids))
    alpha = [Q(1, 4), Q(1, 2), Q(3, 4)]
    assert sum(alpha) == Q(3, 2)
    for p in perm:
        for i in ids:
            assert 0 < alpha[p[i]] == alpha[p.index(i)] < 1
        for x in product(range(-3, 4), repeat=3):
            y = [x[p[i]] for i in ids]
            d = [x[i]+y[i] for i in ids]
            assert (d[0]-d[1])*(d[0]-d[2])*(d[1]-d[2]) == 0
            stats["cubic evaluations"] += 1
    d = [2*x for x in alpha]
    assert (d[0]-d[1])*(d[0]-d[2])*(d[1]-d[2]) == -Q(1, 4)


for n in (2, 4, 6):
    ids = list(range(n))
    for neg in (False, True):
        base = [[(b+(-x if neg else x)) % n for x in ids] for b in ids]
        for j in range(5):
            out = rng.sample(ids, n)
            perms = [[out[p[x]] for x in ids] for p in base]
            parts = [[i] for i in ids] if j < 2 else [ids[:j], ids[j:]]
            test_couplings(n, perms, [g for g in parts if g])
    if n == 4:
        perms = list(permutations(ids))
        test_couplings(n, perms, [[i] for i in range(len(perms))])
transposition_example()
assert stats["failures without intensity balance"] > 0
print(dict(stats))
