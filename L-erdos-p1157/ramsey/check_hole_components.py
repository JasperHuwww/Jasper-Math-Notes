"""Exact finite checks of the local implications in hole-components."""
from collections import Counter
from itertools import permutations, product, combinations
from random import Random

from check_fano_roots import binary, cyclic
from check_pasch_inheritance import prepare, deficits


def check_system(V, S, records, P, stats):
    states, charges = deficits(V, S, records, stats)
    holes = {x: {v for v in V if x != v and (v, x) not in P} for x in V}
    for (B, t), (triangle, edges, missing) in states.items():
        if triangle or edges or missing or charges[B, t][0]:
            continue
        for a in B:
            u = P[a, t]
            assert states[B, u][0]
            assert any(B in four and u in six for four, six, opp in records)
            stats["leaf triangles"] += 1
    for w in V:
        U = holes[w]
        for t in V:
            p = sum(t in six and six <= U for _, six, _ in records)
            K = sum((a,t) in P and (b,t) in P
                    and (a,P[b,t]) in P and P[a,P[b,t]] == P.get((b,P[a,t]))
                    for a,b in permutations(sorted(U), 2))
            assert 4*p <= K
            stats["kernel rows"] += 1
            stats["positive restricted point"] += p > 0
            stats["exterior squares"] += (t not in U)*K
    stats["selections"] += 1


def compose(p, q):
    return tuple(p[j] for j in q)


def components(n, gens):
    unused = set(range(n))
    parts = []
    while unused:
        C = {min(unused)}
        while True:
            C1 = C | {g[t] for g in gens for t in C}
            if C == C1:
                break
            C = C1
        parts.append(frozenset(C))
        unused -= C
    return parts


def check_perm(stats):
    for n in (4, 6):
        I = tuple(range(n))
        inv = [p for p in permutations(I) if compose(p,p) == I]
        match = [p for p in inv if all(i != j for i,j in enumerate(p))]
        for size in (1, 2):
            for gens in combinations(match, size):
                K = components(n, gens)
                central = [p for p in inv if all(compose(p,g) == compose(g,p) for g in gens)]
                images = {p: tuple(K.index({p[t] for t in C}) for C in K) for p in central}
                for p, q, r in product(central, repeat=3):
                    a, b, c = images[p], images[q], images[r]
                    for i, C in enumerate(K):
                        hits = [sum(x[y[t]] == z[t] for t in C)
                                for x,y,z in permutations((p,q,r))]
                        assert all(h in (0, len(C)) for h in hits)
                        stats["component tests"] += 1
                        if not any(hits):
                            continue
                        if a[i] == b[i] == i:
                            assert c[i] == i and all(p[q[t]] == q[p[t]] for t in C)
                            stats["fixed"] += 1
                        if a == b:
                            assert c[i] == i or c[a[i]] == a[i]
                            stats["repeated"] += 1
                            stats["other fixed"] += c[i] != i


def main():
    stats = Counter()
    rng = Random(1157970)
    for n, L in ((7, binary(7)), (13, cyclic(13, [(0,1,4),(0,2,7)])), (15,binary(15))):
        for drop in (0, .07, .19, .32, .5):
            S = [e for e in sorted(L) if rng.random() >= drop]
            P, good = prepare(S, Counter())
            for records in (good, [e for e in good if rng.random() < .75]):
                # Include one isolated point so U can be the original active set.
                check_system(set(range(n+1)), S, records, P, stats)
    check_perm(stats)
    for field in ("positive restricted point","leaf triangles","fixed","other fixed"):
        assert stats[field] > 0, field
    print(stats)


if __name__ == "__main__":
    main()
