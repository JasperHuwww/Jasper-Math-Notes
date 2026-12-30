"""Exact path, mask, cycle, projection and sign checks. No asymptotic inference."""
from collections import Counter, defaultdict
from itertools import product
from random import Random

from check_local_completion import boards

rng = Random(1157314)
counts = Counter()
lines = [
    "d|e e|d",
    "d|kol l|kod lod|k lok|d",
    "e|joi i|joe ioe|j ioj|e",
    "ioj|kol iol|koj ioloj|k iolok|j iol|jok i|jokol l|jokoi loi|jok lok|joi",
]
chains = [[tuple(x.split("|")) for x in line.split()] for line in lines]


def verify_arrows():
    for chain in chains:
        for (u, v), (s, t) in zip(chain, chain[1:]):
            assert (len(u)+len(v)) % 2 == 0
            if len(u) == len(s):
                assert u[:-1]+v[-1] == s and v[:-1]+u[-1] == t and u[-1] != v[-1]
            elif len(u) < len(s):
                assert u+v[-2:] == s and v[:-2] == t and v[-1] != v[-2]
            else:
                assert v+u[-2:] == t and u[:-2] == s and u[-1] != u[-2]
            counts["arrows"] += 1


def check(n, P):
    R = range(n)
    T = {(i, t): x for (x, i), t in P.items()}
    M = {(x, t): i for (x, i), t in P.items()}
    assert len(P) == len(T) == len(M)
    S = {i for i in R if rng.randrange(5)}
    switch = {k: rng.randrange(2) for k in P}

    def g(x, t):
        return 2*((x, t) in M)-1

    def swap_bad(x, t, i, j):
        return g(T[i, t], P[x, j]) == g(T[j, t], P[x, i])

    def flip_bad(x, r, i):
        return g(x, P[r, i]) == g(r, P[x, i])

    tips, legs, tests = defaultdict(Counter), {}, {}
    labels = defaultdict(dict)
    moves = defaultdict(dict)
    by_arc, by_end, direct = Counter(), Counter(), Counter()
    equalities = set()
    for t, a, b in product(R, repeat=3):
        if (a, t) not in T or (b, t) not in T:
            continue
        y, r = T[a, t], T[b, t]
        if (r, a) not in P:
            continue
        z = P[r, a]
        if (y, b) in P or (y, z) in M or (b, z) in T:
            continue
        tips[y, b][z] += 1
        assert (z, b, a) not in legs and a not in labels[y, b]
        legs[z, b, a] = y
        labels[y, b][a] = z
        tests[y, b, a] = {q for q in R if (q, b) in P and (q, a) in P
                          and g(q, z) == g(y, P[q, b])}
        if a not in S or b not in S or switch[y, a] != switch[r, b]:
            continue
        for d in S:
            if (y, d) not in P:
                continue
            w = P[y, d]
            u, v = (d, z) in T, (b, w) in T
            if u == v:
                equalities.add((t, d, a, b))
            if not (u and v):
                continue
            x, p = T[d, z], T[b, w]
            arc = (y, a, r, b)
            assert T[a, P[x, d]] == r and M[p, P[y, d]] == b
            assert (y, a) not in moves[x, p, d]
            moves[x, p, d][y, a] = (r, b)
            by_arc[arc] += 1
            by_end[x, p] += 1
            counts["shift"] += 1
            counts["distinct endpoints"] += int(x != p)
            for q in R:
                if (d, q) not in T:
                    continue
                j = T[d, q]
                if (j, b) not in P or (a, P[j, b]) not in T:
                    continue
                k = T[a, P[j, b]]
                failures = [swap_bad(r, P[k, a], a, b), flip_bad(j, x, d),
                            flip_bad(k, y, a), swap_bad(j, w, d, b)]
                assert (g(x, q) != g(p, q)) == (sum(failures) % 2 == 1)
                counts["masked comparisons"] += 1
                counts["clean comparisons"] += int(not any(failures))
    assert all(v <= n for v in by_arc.values())
    for move in moves.values():
        assert len(set(move.values())) == len(move)
    for t in R:
        U = [a for a in S if (a, t) in T]
        for a, b, d in product(U, repeat=3):
            cyc = [(t, d, a, b), (t, a, b, d), (t, b, d, a)]
            if not all(i in labels[T[i, t], j] for _, _, i, j in cyc):
                continue
            if len({switch[T[i, t], i] for i in (a, b, d)}) > 1:
                continue
            assert sum(item in equalities for item in cyc) in (1, 3)
            counts["cycles"] += 1

    gram = Counter()
    for key, dist in tips.items():
        for z, v in product(dist, repeat=2):
            gram[z, v] += dist[z]*dist[v]
    for (z, b, a), y in legs.items():
        for d, v in labels[y, b].items():
            direct[z, v] += 1
            for q in tests[y, b, a] & tests[y, b, d]:
                assert g(q, z) == g(q, v)
                counts["active tests"] += 1
    assert direct == gram
    assert sum(gram.values()) == sum(sum(v.values())**2 for v in tips.values())
    assert sum(gram[i, i] for i in R) == sum(v*v for C in tips.values() for v in C.values())
    counts["resampled"] += sum(gram.values())
    for A in [gram, by_end]:
        B = Counter()
        for i, j, k in product(R, repeat=3):
            B[i, j] += A[i, k]*A[j, k]
        assert sum(B[i, i] for i in R) == sum(u*u for u in A.values())
        assert sum(B.values()) == sum(sum(A[i, k] for i in R)**2 for k in R)
        assert all(B[i, j]**2 <= B[i, i]*B[j, j] for i, j in B)
        counts["gram identities"] += 1
    counts["boards"] += 1

    if n > 4:
        return
    loads = [Counter() for _ in chains]
    failures = 0
    for t, x, i, j, k, l, o in product(R, repeat=7):
        abc = dict(i=i, j=j, k=k, l=l, o=o)

        def walk(v, row, word):
            for s in word:
                v = P[v, abc[s]] if row else T[abc[s], v]
                row = not row
            return v, row

        def value(pair):
            u, row = walk(t, False, pair[0])
            v, other = walk(x, True, pair[1])
            assert row != other
            return g(u, v) if row else g(v, u)

        try:
            d = abc["d"] = M[x, walk(x, True, "joi")[0]]
            e = abc["e"] = M[x, walk(x, True, "kol")[0]]
            values = [[value(pair) for pair in chain] for chain in chains]
        except KeyError:
            continue
        for keys, counter in zip([(d, e), (d, k, o, l), (e, j, o, i),
                                  (i, j, k, l, o)], loads):
            counter[t, x, keys] += 1
        assert values[0][0] == values[1][0] and values[0][-1] == values[2][0]
        assert values[1][-1] == values[3][-1] and values[2][-1] == values[3][0]
        bad = sum(u == v for row in values for u, v in zip(row, row[1:]))
        assert bad % 2 == 1
        failures += bad
        counts["closed diagrams"] += 1
    for counter, bound in zip(loads, [n**3, n, n, 1]):
        assert max(counter.values(), default=0) <= bound
    scalar = sum(swap_bad(x, t, i, j) for x, t, i, j in product(R, repeat=4)
                 if (x, i) in P and (x, j) in P and (i, t) in T and (j, t) in T)
    assert failures <= 15*n**3*scalar


if __name__ == "__main__":
    verify_arrows()
    for n, P, _ in boards():
        check(n, P)
    for n in (3, 4):
        check(n, {(x, i): (x+i) % n for x, i in product(range(n), repeat=2)})
    print(dict(counts))
