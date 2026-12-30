"""Finite accounting checks for multiplicity-gap.md and the overlay inequalities."""
from collections import Counter, defaultdict
from itertools import product, combinations
from random import Random
from math import comb
from check_codex_pivots import partial_latin


def check(n, edges, rng, stats):
    V = range(n)
    out = [dict() for _ in V]
    for x, y, z in edges:
        out[x][z] = y
    ins = [set(m) for m in out]
    ys = [set(m.values()) for m in out]
    reverse = [{b: a for a, b in m.items()} for m in out]
    events = Counter()
    for x, p in product(V, repeat=2):
        sx = ins[x] & ins[p]
        sy = ys[x] & ys[p]
        b1 = sum(out[x][i] in sy and out[p][i] in sy for i in sx)
        b2 = sum(reverse[x][j] in sx and reverse[p][j] in sx for j in sy)
        assert 2*len(sy)+len(sx) <= len(out[x])+len(out[p])+b1
        assert 2*len(sx)+len(sy) <= len(out[x])+len(out[p])+b2
        stats['ordered overlays'] += 1
        if x == p:
            continue
        for i in sx:
            j, k = out[x][i], out[p][i]
            if j in sy and k in sy:
                box = frozenset(((x, j, i), (p, k, i), (p, j, reverse[p][j]),
                                 (x, k, reverse[x][k])))
                assert len(box) == 4 and len(set(a for a, b, c in box)) == 2
                assert len(set(b for a, b, c in box)) == 2
                assert len(set(c for a, b, c in box)) <= 3
                events[box] += 1
    assert max(events.values(), default=0) <= 12
    stats['box descriptions'] += sum(events.values())
    stats['different boxes'] += len(events)
    r = rng.randrange(1, min(n, 4)+1)
    left = [[rng.randrange(-2, 3) for _ in range(r)] for x in V]
    right = [[rng.randrange(-2, 3) for _ in range(r)] for y in V]
    rows = [{j for j in V if sum(a*b for a, b in zip(row, right[j])) > 0}
            for row in left]
    for size in (1, 2, n):
        sample = rng.choices(list(V), k=size)
        patterns = {tuple(j in row for j in sample) for row in rows}
        assert len(patterns) <= sum(comb(size, k) for k in range(min(r, size)+1))
        stats['pattern bounds'] += 1
    groups = defaultdict(list)
    for x in V:
        groups[rng.randrange(1+n//3)].append(x)
    budget = 0
    for part in groups.values():
        q = len(part)
        J = rng.choice([ys[part[0]], rows[part[0]], set(rng.sample(list(V), n//2))])
        size = sum(len(ys[x] & J) for x in part)
        common = sum(sum(out[x].get(z) in J for x in part)**2 for z in V)
        successes = sum(1 for x, p in product(part, repeat=2)
                        for i in ins[x] & ins[p]
                        if out[x][i] in J & ys[p] and out[p][i] in J & ys[x])
        assert size*size <= n*common
        assert common-successes <= 2*q*(q*len(J)-size)
        budget += successes
        stats['common-output groups'] += 1
    assert budget <= 12*len(events)+n*n
    stats['systems'] += 1


if __name__ == '__main__':
    rng = Random(1157172)
    counts = Counter()
    for edges in partial_latin(3):
        check(3, edges, rng, counts)
    for n in (5, 6, 9, 12, 16):
        for _ in range(35):
            p, q, r = [rng.sample(range(n), n) for _ in range(3)]
            rho = rng.uniform(.3, .92)
            edges = [(p[i], q[j], r[(i+j) % n]) for i, j in product(range(n), repeat=2)
                     if rng.random() < rho]
            check(n, edges, rng, counts)
    print(dict(counts))

