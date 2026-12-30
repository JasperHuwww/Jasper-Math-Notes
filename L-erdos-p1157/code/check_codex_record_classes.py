"""Sampled centres, compatibility of roles, recombination and the two charges."""
from collections import Counter, defaultdict
from itertools import product
from random import Random

rng = Random(1157310)
stats = Counter()


def trial(n, m, xor, force=None):
    r = n//m
    A = lambda x: x % r
    op = (lambda x, i: x ^ i) if xor else (lambda x, i: (x+i) % n)
    E = {(x, i): op(x, i) for x, i in product(range(n), repeat=2)
         if rng.random() < .72}
    if force is not None:
        # Force three generating records on two middle labels.
        t, u, i, j, k = 0, 1, 2, 4, 12
        must, forbidden = set(), set()
        for h, s in ((i, j), (i, k), (i ^ j ^ k, k)):
            a, x, p, l = h ^ t, s ^ t, s ^ u, h ^ t ^ u
            w = h ^ p
            must.update([(a,h), (x,s), (x,h), (a,l), (p,s), (p,l), (p,h), (u^h,h)])
            forbidden.update([(a,s), (u^h,s), (x,x^w)])
        (must if force else forbidden).add((u^j, i^t^u^j^k))
        assert not (must & forbidden)
        for e in must:
            E[e] = op(*e)
        for e in forbidden:
            E.pop(e, None)
    T = {(i, t): x for (x, i), t in E.items()}
    M = {(x, t): i for (x, i), t in E.items()}
    graph = {}
    for a0, x0, i0 in product(range(r), repeat=3):
        b = x0, op(a0, i0) % r
        d = a0, op(x0, i0) % r
        assert (b, d) not in graph
        graph[b, d] = i0
    for side in range(2):
        N = defaultdict(set)
        for a, b in graph:
            if side:
                a, b = b, a
            N[a].add(b)
        for L in N.values():
            assert len(L) == len({x for x, _ in L}) == len({z for _, z in L})
    triangles = []
    actual, holes = defaultdict(set), defaultdict(set)
    fibres = defaultdict(set)
    for (x, j), t in E.items():
        for i in range(n):
            if (i, t) not in T or (x, i) not in E or i == j:
                continue
            a, v = T[i, t], E[x, i]
            if (a, j) in E or (a, v) in M or (j, v) in T:
                continue
            b, d = (A(x), A(t)), (A(a), A(v))
            assert graph[b, d] == A(i)
            record = a, i, t, x, j, v
            triangles.append(record)
            actual[j, b].add((x, t))
            holes[j, d].add((a, v))
            fibres[j, b, d].add(record)
    G = defaultdict(set)
    for (j, b, d), data in fibres.items():
        assert len(data) <= m*m
        assert len(actual[j, b]) <= m and len(holes[j, d]) <= m
        assert len({(e[0], e[-1], e[1]) for e in data}) == len(data)
        assert len({(e[3], e[2], e[1]) for e in data}) == len(data)
        G[j].add((b, d))
    choices = {}
    for j in G:
        for b, d in G[j]:
            choices[j, b, d] = {(s, t) for s, t in G[j] if (b, t) in G[j] and (s, d) in G[j]}
        B, D = {x for x, _ in G[j]}, {y for _, y in G[j]}
        c4 = sum(len(choices[j, b, d]) for b, d in G[j])
        assert c4*len(B)**2*len(D)**2 >= len(G[j])**4
        stats['squares'] += c4
    for _ in range(6):
        sample = {e for e in graph if rng.randrange(r*r) == 0}
        assigned = {j: rng.choice(sorted(G[j] & sample)) for j in G if G[j] & sample}
        degree = lambda b: sum((b, t) in graph for s, t in sample)
        degree2 = lambda d: sum((s, d) in graph for s, t in sample)
        BC, UV = defaultdict(set), defaultdict(set)
        for j, b, d in choices:
            if assigned.get(j) in choices[j, b, d]:
                BC[b].add(assigned[j])
                UV[d].add(assigned[j])
                stats['covered fibres'] += 1
        for lists, bound in ((BC, degree), (UV, degree2)):
            for pair in lists:
                assert len(lists[pair]) <= bound(pair)
            for name in sample:
                pool = {pair for pair in lists if name in lists[pair]}
                assert len(pool) == len({x for x, _ in pool}) == len({z for _, z in pool})
    # For reassembly use the actual quotient j partition on these boards.
    graph_edges = set()
    ti, tx = {}, {}
    for a, i, t, x, j, v in triangles:
        assert (j, x, i) not in graph_edges
        assert (j, a, v, i) not in ti and (j, a, v, x) not in tx
        graph_edges.add((j, x, i))
        ti[j, a, v, i] = x
        tx[j, a, v, x] = i
    buckets = defaultdict(dict)
    for (j, a, v, i), x in ti.items():
        for p in range(n):
            if (j, a, v, p) not in tx or (j, p, i) not in graph_edges:
                continue
            l = tx[j, a, v, p]
            t, u, w = E[x, j], E[p, j], E[p, i]
            assert E[a, i] == t and E[a, l] == u and E[x, i] == E[p, l] == v
            stats['recombinations'] += 1
            if (x, w) not in M:
                key = t, u, A(i), A(j)
                buckets[key][i, j] = x, p, a, l, v, w
    pos, neg = set(), set()
    for (t, u, I, J), data in buckets.items():
        assert len(data) <= m*m
        regions = {tuple(map(A, v)) for v in data.values()}
        assert len(regions) == 1
        for axis in (0, 1):
            for d in (4, 5):
                assert len({(ij[axis], val[d]) for ij, val in data.items()}) == len(data)
        jvw = {(j, val[4], val[5]) for (_, j), val in data.items()}
        for (i, j), (x, p, a, l, v, w) in data.items():
            for k in range(n):
                if (i, k) not in data:
                    continue
                X, P, a1, l1, V, W = data[i, k]
                star = (P, v) in M and (X, w) not in M
                assert (k, v, w) not in jvw or star
                if not star:
                    continue
                stats['star tests'] += 1
                stats['nontriangle star tests'] += (k, v, w) not in jvw
                assert l1 == l and a1 == a
                if (p, V) in M:
                    assert (P, E[p, l]) in M and (p, E[P, l]) in M
                    key = l, p, P, i, u
                    assert key not in pos
                    pos.add(key)
                    stats['positive star or repeat'] += 1
                    stats['double-positive or repeat'] += (k, v, w) in jvw
                else:
                    assert (p, E[X, i]) not in M and (X, E[p, i]) not in M
                    key = i, p, X, j, k
                    assert key not in neg and A(j) == A(k)
                    neg.add(key)
                    stats['negative star'] += 1
                    stats['double-negative'] += (k, v, w) in jvw
                stats['off diagonal'] += j != k and (k, v, w) in jvw
    stats['records'] += sum(map(len, buckets.values()))
    stats['boards'] += 1


for n, m, xor in ((8, 4, True), (12, 4, False), (16, 4, True), (16, 8, True)):
    for _ in range(20):
        trial(n, m, xor)
for positive in (False, True):
    trial(16, 8, True, positive)
assert stats['double-negative'] > 0 and stats['off diagonal'] > stats['double-negative']
print(dict(stats))
