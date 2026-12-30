"""Exact finite checks for rare-strips.md using integer-scaled Markov powers."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import lcm, prod
from random import Random

from check_isolated_arcs import systems


def walk(n, adjacency, rng, stats):
    # Skip isolates and use the exact stationary similarity of P.
    vertices = [i for i in range(2*n) if adjacency[i]]
    if not vertices:
        return
    degree = {i: len(adjacency[i]) for i in vertices}
    m = min(degree.values())
    scale = lcm(*degree.values())
    L = Q(2*n, m)
    jump = {(i, j): scale//degree[i] for i in vertices for j in adjacency[i]}
    edges = [e for e in jump if e[0] < e[1]]
    # Directed error relation on undirected edges. Some suppliers can be
    # bad for many tests, even when each individual test has low load.
    supply = {}
    bound = 0
    for e in edges:
        allowed = {i: rng.randrange(1, m+1) for i in vertices}
        bad = []
        for i, j in edges:
            if allowed[i] and allowed[j] and rng.randrange(3) != 0:
                bad.extend([(i, j), (j, i)])
                allowed[i] -= 1
                allowed[j] -= 1
        hist = Counter(i for i, _ in bad)
        bound = max(bound, max(hist.values(), default=0))
        supply[e] = supply[e[::-1]] = bad
    kappa = Q(bound, m)
    powers = [{(i, j): int(i == j) for i in vertices for j in vertices}]
    for length in range(1, 37):
        prev = powers[-1]
        powers.append({(i, j): sum(jump[i, k]*prev[k, j] for k in adjacency[i])
                       for i in vertices for j in vertices})
    traces = {j: Q(sum(powers[j][i, i] for i in vertices), scale**j)
              for j in range(2, 37, 2)}
    T = traces[22]
    assert T >= 1 and traces[2] <= L
    for j in range(2, 23, 2):
        assert traces[j]**20 <= T**20 * L**(22-j)
    for s in range(1, 12):
        # Direct marked two-slot count in the nonsymmetric walk measure.
        raw = sum(v*powers[s-1][j, a]*jump[a, b]*powers[21-s][b, i]
                  for (i, j), v in jump.items() for a, b in supply[i, j])
        rev = sum(v*powers[21-s][j, a]*jump[a, b]*powers[s-1][b, i]
                  for (i, j), v in jump.items() for a, b in supply[i, j])
        assert raw == rev
        cost = Q(raw, scale**22)
        stats['nonzero conflict counts'] += int(raw > 0)
        if s <= 3:
            assert cost**10 <= T**10 * kappa**5 * L**2
            # The marked row sum, before taking its square root.
            for i in vertices:
                row_sum = sum(jump[i, j]*powers[s-1][j, a]*jump[a, b]
                              for j in adjacency[i] for a, b in supply[i, j])
                assert Q(row_sum, scale**(s+1)) <= kappa
            stats['short bounds'] += 1
        else:
            assert cost**2 <= kappa**2*traces[2*s-2]*traces[42-2*s]
            assert cost**5 <= T**5*kappa**5*L**2
            stats['long bounds'] += 1
    stats['graphs'] += 1


def parity(rng, stats):
    # Randomly repeated vertices permitted. Labels are formal slots.
    vertices = [(j%2, rng.randrange(5)) for j in range(22)]
    signs = (-1, 1)
    oracle = [[1]*22 for _ in range(22)]
    for i in range(22):
        for j in range(i):
            oracle[i][j] = rng.choice(signs)
            oracle[j][i] = -oracle[i][j]
    data = [{v: rng.choice(signs) for v in set(vertices)} for _ in range(22)]
    pred = [[row[vertices[j]]*row[vertices[(j+1)%22]] for j in range(22)]
            for row in data]
    scalar = [pred[j][j] for j in range(22)]
    failures = sum(oracle[i][j] != pred[i][j]*scalar[j]
                   for i, j in product(range(22), repeat=2))
    assert failures % 2 == 1
    stats['parities'] += 1


def tips(n, E, rng, stats):
    R = range(n)
    F = {(i, b): t for i, b, t in E}
    G = {(i, t): b for i, b, t in E}
    H = {(b, t): i for i, b, t in E}
    for c in R:
        records = []
        for r, s, t in product(R, repeat=3):
            if F.get((r, s)) != c or (r, t) not in G or (s, t) not in H:
                continue
            a, b = H[s, t], G[r, t]
            if (a, b) in F or (a, c) in G or (b, c) in H:
                continue
            records.append((b, s, t, a, rng.randrange(1, 6)))
        if not records:
            continue
        for i, j in ((0, 1), (0, 2), (1, 2)):
            assert len({(e[i], e[j]) for e in records}) == len(records)
        stats['tables'] += 1
        stats['records'] += len(records)
        total = sum(e[4] for e in records)
        for sigma in (-1, 1):
            for p in R:
                mass = Y = positive = test = wrong = err = lower = 0
                sign = 2*int((p, c) in G)-1
                for b, s, t, a, wt in records:
                    x = 2*int((p, b) in F)-1
                    h = 2*int((p, s) in F)-1
                    v = sigma*(2*int((p, t) in G)-1)
                    lower += wt*(x+h+v+x*h+x*v+h*v)
                    err += wt*int(x*h*v == 1)
                    if x < 0:
                        continue
                    g = 2*int((a, F[p, b]) in G)-1
                    mass += 2*wt
                    Y += 2*wt*g
                    positive += wt*int(sign*g == 1)
                    if h == v == 1:
                        test += wt
                        wrong += wt*int(sign*g == -1)
                assert mass + sign*Y == 4*positive
                assert test <= positive + wrong
                assert 8*test == 2*err + lower
                assert err <= mass + sign*Y + 4*wrong - Q(lower, 2)
                stats['probe expansions'] += 1
                stats['with baseline failures'] += int(wrong != 0)
                stats['with lower terms'] += int(lower != 0)
    stats['boards'] += 1


def scalars(stats):
    assert 22*21*Q(1, 1000) < 1
    assert (2*11-1)*11 % 2
    assert Q(1, 10**6)*16 < 1
    for s in range(1, 12):
        if s <= 3:
            assert Q(1+s, 20) <= Q(1, 5)
        else:
            loss = Q(max(0, 22-(2*s-2))+max(0, 22-(42-2*s)), 40)
            assert loss <= Q(2, 5)
    for k in range(1, 81):
        # xi is in full n^3 units. All powers below are rational.
        xi = Q(1, 2**k)
        delta = xi/32
        c5 = (delta/(16*10**6))**5*(delta/32)**2
        r = c5/2**40
        g = r**4/2**20
        assert r <= Q(1, 2**40)
        assert 26*g <= (r/80)**3
        assert (r/80)**3+8*r/80 < r/6
        assert 2*g < 1 and 26 < 36
        assert Q(1, 48)-16*g/r**4 > Q(1, 64)
        assert (8*r)**5 / c5 < (r*r/192)**2
        stats['parameter choices'] += 1


if __name__ == '__main__':
    rng = Random(642)
    stats = Counter()
    for n in range(1, 11):
        for step in (2, 4, 6, 8, 10):
            adj = [set() for _ in range(2*n)]
            for i, j in product(range(n), range(n, 2*n)):
                if rng.randrange(10) < step:
                    adj[i].add(j)
                    adj[j].add(i)
            walk(n, adj, rng, stats)
    for _ in range(1000):
        parity(rng, stats)
    for n, E in systems():
        tips(n, E, rng, stats)
    scalars(stats)
    print(dict(stats))

