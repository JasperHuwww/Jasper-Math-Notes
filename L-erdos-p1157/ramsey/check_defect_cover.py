"""Finite bookkeeping tests for defect-cover.md. No asymptotic inference."""
from collections import Counter
from itertools import product
from random import Random

rng = Random(107955)
counts = Counter()


def check(n, edges):
    edges = sorted(edges)
    rows = range(n)
    xy = {(i, j): k for i, j, k in edges}
    yz = {(j, k): i for i, j, k in edges}
    xz = {(i, k): j for i, j, k in edges}
    assert len(edges) == len(xy) == len(yz) == len(xz)
    A = [{j for j in rows if (i, j) in xy} for i in rows]
    H = [{j for j in rows if (j, k) in yz} for k in rows]
    U = {e: set(rows) - (A[e[0]] ^ H[e[2]]) for e in edges}
    N = {(p, s): {b for b in A[p] if (s, xy[p, b]) in yz}
         for p, s in product(rows, repeat=2)}
    for (p, s), ns in N.items():
        assert len(ns) == sum((p, z) in xz and (s, z) in yz for z in rows)

    arm = 0
    for r, z in product(rows, repeat=2):
        ends = [(yz[b, z], xy[r, b]) for b in A[r] & H[z]]
        arm += sum((p, c) in xz and (q, t) in xz
                   for (p, t), (q, c) in product(ends, repeat=2))
    word = 0
    for r in rows:
        for t, c in product([xy[r, b] for b in A[r]], repeat=2):
            for z in rows:
                b, s = xz[r, t], xz[r, c]
                if (b, z) in yz and (s, z) in yz:
                    word += (yz[b, z], c) in xz and (yz[s, z], t) in xz
    assert arm == word
    counts['both_orders'] += arm

    d = {e: set() for e in edges}
    lifts = [Counter() for _ in range(5)]
    for e, p in product(edges, rows):
        r, s, c = e
        witness = (A[r] - H[c]) & N[p, s]
        if len(witness) <= rng.randrange(1 + n // 4):
            d[e].add(p)
        for b in witness:
            counts['witness'] += 1
            t, z = xy[r, b], xy[p, b]
            lifts[0][r, z, b, s] += 1
            lifts[1][r, s, t, p] += 1
            if (s, t) not in yz:
                continue
            a, q = yz[s, t], yz[s, z]
            lifts[2][a, b, p] += 1
            lifts[3][a, q, s] += 1
            lifts[4][r, s, b] += 1
            if ((p, c) in xz) == ((q, t) in xz):
                continue
            if ((q, t) in xz) == ((a, z) in xz):
                continue
            assert ((a, z) in xz) == ((p, c) in xz)
            counts['forced_agreement'] += 1
    for ctr, bound in zip(lifts, (1, 1, n, n, n)):
        assert max(ctr.values(), default=0) <= bound

    delta = n10 = n01 = change = pairs = base = restricted = 0
    num = sum(map(len, d.values()))
    for s, p in product(rows, repeat=2):
        ee = [e for e in edges if e[1] == s and p in d[e]]
        pairs += len(ee) ** 2
        ns = N[p, s]
        change += sum(int(b in A[r]) - int(b in H[c])
                      for r, _, c in ee for b in ns)
        for e in ee:
            r, _, c = e
            n10 += len(ns & (A[r] - H[c]))
            n01 += len(ns & (H[c] - A[r]))
            delta += len((U[e] & A[p]) ^ ns)
            base += len(U[e] & A[p]) - len(ns)
        restricted += sum(len(A[p] & (U[e] ^ U[e2]))
                          for e, e2 in product(ee, repeat=2))
    assert n10 - n01 == change
    assert delta == base + 2 * (n10 + n01)
    assert pairs * n * n >= num * num
    assert restricted <= 2 * n * delta
    projected = all_dist = excess = joint = 0
    for s in rows:
        group = [e for e in edges if e[1] == s]
        for e, e2 in product(group, repeat=2):
            diff = U[e] ^ U[e2]
            pp = d[e] & d[e2]
            joint += len(pp)
            all_dist += len(pp) * len(diff)
            projected += sum(len(A[p] & diff) for p in pp)
            excess += sum(1 if b in A[p] else -1 for p in pp for b in diff)
    assert joint == pairs
    assert projected == restricted
    assert 2 * restricted == all_dist + excess
    counts.update(arrays=1, joint=pairs, list_mass=num)


for n in (1, 2, 3):
    all_edges = [(i, j, (i+j) % n) for i, j in product(range(n), repeat=2)]
    for mask in range(1 << (n*n)):
        check(n, [e for k, e in enumerate(all_edges) if (mask >> k) & 1])
for n in (4, 5, 6, 8, 10, 11, 12, 16, 20):
    for _ in range(12):
        prob = rng.uniform(.25, .83)
        a, b, c = [rng.sample(range(n), n) for _ in range(3)]
        check(n, [(a[i], b[j], c[(i+j) % n])
                  for i, j in product(range(n), repeat=2) if rng.random() < prob])
print(counts)

