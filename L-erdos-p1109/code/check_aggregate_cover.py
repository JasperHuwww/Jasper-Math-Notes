"""Exact regressions for the two covering thresholds and marginal correction."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt, prod
from random import Random


def solve(a, b):
    rows = [r[:] + [v] for r, v in zip(a, b)]
    for i in range(len(rows)):
        j = next(j for j in range(i, len(rows)) if rows[j][i])
        rows[i], rows[j] = rows[j], rows[i]
        rows[i] = [v/rows[i][i] for v in rows[i]]
        for k, row in enumerate(rows):
            if k != i and row[i]:
                rows[k] = [v-row[i]*w for v, w in zip(row, rows[i])]
    return [r[-1] for r in rows]


def legal(s, band):
    return all((x-y) % (p*p) and (x+y) % (p*p)
               for x, y in combinations(s, 2) for p in band)


def correct(classes, quotas, band, signed_only=False):
    # Exchangeable positions in each class allow the same potential per class.
    allx = sum(classes, [])
    target = {x: F(k, len(c)) for c, k in zip(classes, quotas) for x in c}
    basis = sum((c[:-1] for c in classes), [])
    sets = [sum(t, ()) for t in product(*(combinations(c, k) for c, k in zip(classes, quotas)))
            if legal(sum(t, ()), band)]
    counts = Counter((x, y) for s in sets for x, y in product(s, repeat=2))
    mu = {x: F(counts[x, x], len(sets)) for x in allx}
    assert max(abs(mu[x]-target[x]) for x in allx) > 0
    gram = [[F(counts[x, y], len(sets))-mu[x]*mu[y] for y in basis] for x in basis]
    potentials = dict(zip(basis, solve(gram, [target[x]-mu[x] for x in basis])))
    intercept = 1-sum(v*mu[x] for x, v in potentials.items())
    weights = [(intercept+sum(potentials.get(x, 0) for x in s))/len(sets) for s in sets]
    assert sum(weights) == 1
    assert (min(weights) < 0) if signed_only else (min(weights) > 0)
    actual = Counter()
    for s, w in zip(sets, weights):
        for x in s:
            actual[x] += w
    assert actual == target
    print("signed only" if signed_only else "corrected family", band, list(map(len, classes)), quotas, len(sets),
          "min multiplier", float(min(weights)*len(sets)))
    return actual


def real_cells():
    W = [x for x in range(1, 15001, 4)
         if all(x % (i*i) for i in range(2, isqrt(x)+1))]
    band = [5, 7]
    active = 11
    correct([W[:18]], [3], band + [active])
    sides = [[x for x in W if (x-i) % active**2 == 0][:n]
             for i, n in [(1, 13), (-1, 12)]]
    assert list(map(len, sides)) == [13, 12]
    correct(sides, [1, 3], band, signed_only=True)
    for m, band in [(3, [5, 7]), (4, [7, 13])]:
        h = m//3
        a = correct(sides, [h, m-h], band)
        b = correct(sides, [m-h, h], band)
        bias = (m-h-F(m*len(sides[0]), 25))/(m-2*h)
        assert 0 < bias < 1
        assert all(bias*a[x]+(1-bias)*b[x] == F(m, 25) for x in sum(sides, []))


def two_step():
    for sizes in [(4, 5), (5, 6, 7), (8, 11)]:
        V = list(product(*(range(k) for k in sizes)))
        F1 = prod(1-F(1, k) for k in sizes)
        x = V[0]
        def kernel(x, y):
            return F(all(i != j for i, j in zip(x, y)))/F1-1
        norm = 0
        for w in V:
            t = sum(kernel(x, y)*kernel(y, w) for y in V)/len(V)
            theory = prod(1-F(2-int(i == j), k)
                          for i, j, k in zip(x, w, sizes))/F1**2-1
            assert t == theory
            norm += abs(t)/len(V)
        print("two-step", sizes, norm, "square sum", sum(F(1, k*k) for k in sizes))


def greedy():
    rng = Random(1109)
    for it in range(1000):
        m = 5
        sizes = [127, 139]
        quota = [rng.randint(1, m-1)]
        quota.append(m-quota[0])
        classes = [list(range(sizes[0])), list(range(sizes[0], sum(sizes)))]
        n = sum(sizes)
        adj = [{(i+j) % n for j in range(-2, 3)} for i in range(n)]
        D = max(map(len, adj))
        assert 4*D*m <= min(sizes)
        weights = [rng.randint(-5, 7)**3 for _ in range(n)]
        base = [sorted((weights[v] for v in c), reverse=True)[m*D] for c in classes]
        color = {i: a for a, c in enumerate(classes) for i in c}
        remaining = set(range(n))
        chosen = []
        left = quota[:]
        for _ in range(m):
            v = max((i for i in remaining if left[color[i]]),
                    key=lambda i: weights[i]-base[color[i]])
            assert weights[v] >= base[color[v]]
            chosen.append(v)
            remaining.difference_update(adj[v])
            left[color[v]] -= 1
        assert sum(weights[i] for i in chosen) >= sum(
            F(k, len(c))*sum(weights[i] for i in c) for c, k in zip(classes, quota))
    print("weighted quota tests", it+1)


def covers():
    checked = 0
    for m in range(3, 10):
        for r in range(1, m):
            q = (m+r-1)//r
            lists = [set(s) for s in combinations(range(m), r)]
            groups = [set(range(i, min(i+r, m))) for i in range(0, m, r)]
            assert len(groups) == q and all(any(g <= s for s in lists) for g in groups)
            for s in lists:
                # The q-1 differences are zero only at equal group totals.
                # If any group is covered, no common positive mass remains.
                possible = all(g-s for g in groups)
                if possible:
                    reps = [min(g-s) for g in groups]
                    assert len(set(reps)) == q
                else:
                    assert any(g <= s for g in groups)
                checked += 1
            # For rank d=q-2 on the real line's moment curve, every d+1
            # lists have a common survivor by the union bound.
            assert (q-1)*r < m
    print("cover checks", checked)


if __name__ == "__main__":
    real_cells()
    two_step()
    greedy()
    covers()

