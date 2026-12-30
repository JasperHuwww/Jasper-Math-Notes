#!/usr/bin/env python3
"""Agent D (round 3): independent exact tests of the closed-walk conflict bounds.

  (a) ordered-conflicts.md (1):  total weight of closed 2k-walks having an ordered
      conflict between distinct slots <= 4k sqrt(k kappa T_{2k} T_{2k-2}),
      and the finer per-(supplier slot, direction) bound sqrt(k kappa T_{2k} T_{2k-2}).
      kappa = max_{e,v} |B_e cap delta(v)| / d_v.   (k = 2, 3 by enumeration)
  (b) rare-strips.md (4), length 22, test slot 0, supplier slot s:
      s >= 4 : count <= kappa_m sqrt(T_{2s-2} T_{42-2s})         (the proved intermediate bound)
      s <= 3 : count <= sqrt(kappa_m) T_{21-s} exactly when 21-s is even (s=1,3);
               for s=2 the consequence count <= sqrt(kappa_m) (odd trace) is
               replaced by Cauchy: T_{19} <= sqrt(T_{18} T_{20}).
      kappa_m = max_{e,v} |B_e cap delta(v)| / m, m = min degree.
Walk weights are products of P entries; on closed walks this equals prod 1/d_v, so the
random-walk matrix R = D^{-1}A gives exact rational counts and even traces.
Conflict relations are arbitrary and directed (no symmetry), including adversarial
'hub' relations where every test edge uses the same few suppliers.
Python 3.9 stdlib only.  No limiting statement is tested.
"""
from fractions import Fraction as Q
from itertools import product
from random import Random

def random_bipartite(rng, n1, n2, p):
    while True:
        E = [(i, n1 + j) for i in range(n1) for j in range(n2) if rng.random() < p]
        deg = [0] * (n1 + n2)
        for a, b in E:
            deg[a] += 1
            deg[b] += 1
        if all(d > 0 for d in deg):
            return n1 + n2, E, deg

def adjacency(N, E):
    adj = [[] for _ in range(N)]
    for a, b in E:
        adj[a].append(b)
        adj[b].append(a)
    return adj

def key(a, b):
    return (a, b) if a < b else (b, a)

def conflicts(rng, E, adj, mode):
    edges = [key(a, b) for a, b in E]
    B = {}
    if mode == "random":
        for e in edges:
            B[e] = set(f for f in edges if rng.random() < 0.25)
    elif mode == "hub":
        hub = rng.randrange(len(adj))
        star = set(key(hub, x) for x in adj[hub])
        for e in edges:
            B[e] = set(star)
    elif mode == "self_avoid_hub":
        # suppliers are the edges at the endpoint of e of larger degree (local hubs)
        for e in edges:
            a, b = e
            v = a if len(adj[a]) >= len(adj[b]) else b
            B[e] = set(key(v, x) for x in adj[v] if key(v, x) != e)
    else:  # sparse: one supplier per test, many tests sharing it
        f0 = rng.choice(edges)
        for e in edges:
            B[e] = {f0} if rng.random() < 0.7 else {rng.choice(edges)}
    return B

def kappas(N, adj, B):
    deg = [len(a) for a in adj]
    m = min(deg)
    k_oc = Q(0)
    k_rs = Q(0)
    for e, S in B.items():
        for v in range(N):
            c = sum(1 for x in adj[v] if key(v, x) in S)
            k_oc = max(k_oc, Q(c, deg[v]))
            k_rs = max(k_rs, Q(c, m))
    return k_oc, k_rs

def matmul(A, B):
    n = len(A)
    return [[sum(A[i][l] * B[l][j] for l in range(n) if A[i][l]) for j in range(n)]
            for i in range(n)]

def rw(N, adj):
    R = [[Q(0)] * N for _ in range(N)]
    for v in range(N):
        for x in adj[v]:
            R[v][x] = Q(1, len(adj[v]))
    return R

def powers(R, top):
    N = len(R)
    I = [[Q(int(i == j)) for j in range(N)] for i in range(N)]
    P = [I]
    for _ in range(top):
        P.append(matmul(P[-1], R))
    return P

def trace(M):
    return sum(M[i][i] for i in range(len(M)))

def closed_walks(adj, L):
    N = len(adj)
    for v0 in range(N):
        stack = [(v0, [v0])]
        while stack:
            v, path = stack.pop()
            if len(path) == L:
                if v0 in adj[v]:
                    yield path
                continue
            for x in adj[v]:
                stack.append((x, path + [x]))

def test_oc(N, adj, B, k, stats):
    deg = [len(a) for a in adj]
    L = 2 * k
    k_oc, _ = kappas(N, adj, B)
    R = rw(N, adj)
    P = powers(R, L)
    T2k, T2k2 = trace(P[L]), trace(P[L - 2])
    total = Q(0)
    per = {}
    for w in closed_walks(adj, L):
        wt = Q(1)
        for v in w:
            wt /= deg[v]
        ed = [key(w[i], w[(i + 1) % L]) for i in range(L)]
        bad = False
        for sup in range(L):
            for direction in (1, -1):
                # tests among the k edges after the supplier in this direction
                hit = any(ed[sup] in B[ed[(sup + direction * t) % L]] for t in range(1, k + 1))
                if hit:
                    per[(sup, direction)] = per.get((sup, direction), Q(0)) + wt
                    bad = True
        if bad:
            total += wt
        # sanity: 'bad' equals 'some ordered conflict between distinct slots'
        anyc = any(ed[j] in B[ed[i]] for i in range(L) for j in range(L) if i != j)
        assert anyc == bad
    rhs_sq = k * k_oc * T2k * T2k2
    for v in per.values():
        assert v * v <= rhs_sq
        stats["oc per-slot bounds"] += 1
    assert total * total <= 16 * k * k * rhs_sq
    stats["oc total bounds"] += 1
    if total > 0:
        stats["oc nonzero totals"] += 1
    # tightness record
    if rhs_sq > 0 and per:
        ratio = max(v * v for v in per.values()) / rhs_sq
        stats["oc max squared ratio"] = max(stats["oc max squared ratio"], float(ratio))

def test_rs22(N, adj, B, stats):
    deg = [len(a) for a in adj]
    _, k_rs = kappas(N, adj, B)
    R = rw(N, adj)
    P = powers(R, 42)
    T = {j: trace(P[j]) for j in range(0, 43, 2)}
    for s in range(1, 12):
        cnt = Q(0)
        for i in range(N):
            for j in adj[i]:
                e = key(i, j)
                # row vector e_j R^{s-1}
                x = P[s - 1][j]
                # supplier step restricted to B_e
                y = [Q(0)] * N
                for a in range(N):
                    if x[a]:
                        for b2 in adj[a]:
                            if key(a, b2) in B[e]:
                                y[b2] += x[a] / deg[a]
                # close with R^{21-s} back to i, first step weight 1/d_i
                back = sum(y[c] * P[21 - s][c][i] for c in range(N) if y[c])
                cnt += back / deg[i]
        if s >= 4:
            assert cnt * cnt <= k_rs * k_rs * T[2 * s - 2] * T[42 - 2 * s]
            stats["rs long bounds"] += 1
        elif (21 - s) % 2 == 0:
            assert cnt * cnt <= k_rs * T[21 - s] * T[21 - s]
            stats["rs short bounds (exact form)"] += 1
        else:
            assert cnt ** 4 <= k_rs * k_rs * T[20 - s] * T[22 - s]
            stats["rs short bounds (Cauchy form)"] += 1
        if cnt > 0:
            stats["rs nonzero counts"] += 1

if __name__ == "__main__":
    rng = Random(20261229)
    stats = {"graphs": 0, "oc per-slot bounds": 0, "oc total bounds": 0,
             "oc nonzero totals": 0, "oc max squared ratio": 0.0,
             "rs long bounds": 0, "rs short bounds (exact form)": 0, "rs short bounds (Cauchy form)": 0, "rs nonzero counts": 0}
    modes = ["random", "hub", "self_avoid_hub", "sparse"]
    for trial in range(24):
        n1, n2 = rng.choice([(2, 3), (3, 3), (3, 4), (4, 4)])
        N, E, deg = random_bipartite(rng, n1, n2, rng.choice([0.6, 0.8, 1.0]))
        adj = adjacency(N, E)
        B = conflicts(rng, E, adj, modes[trial % 4])
        for k in (2, 3):
            test_oc(N, adj, B, k, stats)
        if trial < 12:
            test_rs22(N, adj, B, stats)
        stats["graphs"] += 1
    print(stats)
