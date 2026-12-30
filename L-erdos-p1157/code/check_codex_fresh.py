"""Exact finite counts for fresh-flip.md including all exceptional angles."""
from collections import Counter, defaultdict
from itertools import product
from random import Random
from check_codex_pivots import partial_latin


def check(n, E, rng, stats, every_fibre=False):
    V = range(n)
    xy = {(x, s): v for x, s, v in E}
    xz = {(x, v): s for x, s, v in E}
    yz = {(s, v): x for x, s, v in E}
    assert len(xy) == len(xz) == len(yz) == len(E)
    costs = Counter()
    for x, u in xz:
        for p in V:
            if x != p and (p, u) in xz and (x, xz[p, u]) in xy and (p, xz[x, u]) in xy:
                costs[x, p] += 1
    fib = defaultdict(list)
    for a, s, t in E:
        for b in V:
            if (a, b) in xy or (b, t) not in yz:
                continue
            r = yz[b, t]
            if (r, s) not in xy:
                continue
            c = xy[r, s]
            if (a, c) in xz or (b, c) in yz:
                continue
            fib[a, b, c].append(s)
    groups = []
    for (a, b, c), cols in fib.items():
        assert len(cols) == len(set(cols))
        U = {p for p in V if (p, b) in xy and (((p, c) in xz) != ((a, xy[p, b]) in xz))}
        assert b not in cols
        groups.append((U, cols))
        stats['outer triples'] += 1
        stats['discrepant fibres'] += bool(U)
        if len(cols) > 1 and U:
            stats['repeated discrepant fibres'] += 1
    if not every_fibre and len(groups) > 14:
        groups = rng.sample(groups, 14)
    groups.append((set(rng.sample(list(V), rng.randrange(n+1))),
                   rng.sample(list(V), rng.randrange(1, n+1))))
    for U, cols in groups:
        m = len(cols)
        row_mass = Counter()
        pair_mass = Counter()
        total_cost = 0
        for v in V:
            J = {xz[p, v] for p in U if (p, v) in xz}
            rows = [yz[s, v] for s in cols if (s, v) in yz]
            q = len(rows)
            assert q == len(set(rows))
            row_mass.update(rows)
            pair_mass.update(product(rows, repeat=2))
            miss = sum((x, y) not in xy for x in rows for y in J)
            original = sum((p, s) in xy for p in U for s in cols)
            flip = sum(((p, s) in xy) == ((yz[s, v], xz[p, v]) in xy)
                       for s in cols if (s, v) in yz for p in U if (p, v) in xz)
            assert miss <= original+flip
            a = q*len(J)-miss
            inputs = Counter(u for x in rows for u in V if xz.get((x, u)) in J)
            assert a == sum(inputs.values())
            joint = sum(z*z for z in inputs.values())
            charge = sum(costs[x, p] for x, p in product(rows, repeat=2) if x != p)
            assert a*a <= n*joint
            assert joint <= 2*q*miss + q*n + charge
            total_cost += charge
            stats['fresh matching tests'] += 1
            stats['nonempty common inputs'] += joint > 0
        # The law on v and the two column choices has denominator n*m^2.
        assert max(row_mass.values(), default=0) <= m
        assert max(pair_mass.values(), default=0) <= m
        assert total_cost <= m*sum(costs.values())
        stats['subprobability bounds'] += 1


if __name__ == '__main__':
    rng = Random(1157173)
    cnt = Counter()
    for E in partial_latin(3):
        check(3, E, rng, cnt, True)
    for n in (5, 6, 8, 11, 13):
        for _ in range(18):
            p, q, r = [rng.sample(range(n), n) for _ in range(3)]
            rho = rng.uniform(.35, .76)
            E = [(p[i], q[j], r[(i+j) % n]) for i, j in product(range(n), repeat=2)
                 if rng.random() < rho]
            check(n, E, rng, cnt)
    print(dict(cnt))

