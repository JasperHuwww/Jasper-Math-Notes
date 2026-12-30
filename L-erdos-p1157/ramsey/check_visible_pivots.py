"""Finite verifications of the sign and multiplicity steps of visible-pivots.md.

No asymptotic or cut estimate is inferred from these arbitrary partial squares.
"""
from collections import Counter, defaultdict
from itertools import permutations
from random import Random


def tables(rng):
    for n in (5, 6, 7, 8, 9, 10, 11, 12):
        for j in range(12):
            P = [dict() for _ in range(n)]
            if j % 3 == 2:
                # A greedy partial Latin square.
                triples = [(x, b, t) for x in range(n) for b in range(n) for t in range(n)]
                rng.shuffle(triples)
                seen = set()
                for x, b, t in triples:
                    if x not in P[b] and t not in P[b].values() and (x, t) not in seen:
                        P[b][x] = t
                        seen.add((x, t))
            else:
                for x in range(n):
                    for b in range(n):
                        if rng.random() < (.55 if j % 3 == 0 else .82):
                            P[b][x] = x ^ b if n == 8 else (x+b) % n
            yield P, j % 4


def check(P, mode, rng, stats, marked=False):
    n = len(P)
    X = range(n)
    T = [{t: x for x, t in p.items()} for p in P]
    M = [dict() for t in X]
    V = [set() for t in X]
    full = [set() for t in X]
    color = {}
    for b in X:
        for x, t in P[b].items():
            assert x not in M[t] and len(T[b]) == len(P[b])
            M[t][x] = b
            full[t].add(x)
            if marked and (rng.random() < .18 or (x + 2*t) % 7 == 0):
                continue
            V[t].add(x)
            if mode == 0 or rng.random() < .83:
                color[b, t] = rng.randrange(1 + mode % 2)

    def g(x, t):
        return 1 if x in full[t] else -1

    def W(b, t, a, p):
        assert a in V[t] or a in P[b]
        if a in P[b]:
            return g(p, P[b][a])
        r, s = T[b][t], M[t][a]
        return -g(p, P[s].get(r, 0))

    def mixed(b, t, u, a, p):
        assert a in V[t] and p in V[u]
        return W(b, t, a, p) == -W(b, u, p, a)

    for t, u in permutations(X, 2):
        J = [j for j in X if (j,t) in color and color[j,t] == color.get((j,u))]
        for j in J:
            for a in V[t]:
                for p in V[u]:
                    stats['mixed'] += 1
                    if mixed(j, t, u, a, p):
                        continue
                    for z in P[j].values():
                        if (color.get((j,z)) == color[j,t] and a in V[z] and p in V[z]):
                            if marked and (not V[t].intersection(V[z]) or not V[u].intersection(V[z])):
                                continue
                            stats['failed_bridges'] += 1
                            assert (W(j,t,a,p) != W(j,z,a,p) or
                                    not mixed(j,z,z,a,p) or
                                    W(j,u,p,a) != W(j,z,p,a))

        arrays = defaultdict(list)
        for j in J:
            x, p = T[j][t], T[j][u]
            for i in X:
                if i == j or (i,t) not in color or (i,u) not in color:
                    continue
                if x not in P[i] or p not in P[i]:
                    continue
                v, w = P[i][x], P[i][p]
                stats['rectangles'] += 1
                if g(p,v) != g(x,w):
                    arrays[v,w].append(j)
                for k in J:
                    a, b, c = T[i][t], T[k][u], T[k][t]
                    terms = [W(i,t,x,b), -W(j,t,a,b), W(j,u,b,a), -W(k,u,p,a),
                             W(k,t,a,p), -W(i,t,c,p), W(i,t,p,c)]
                    assert terms[0] == g(b,v) and terms[-1] == g(c,w)
                    assert (terms[1] == terms[2]) == mixed(j,t,u,a,b)
                    assert (terms[3] == terms[4]) == mixed(k,u,t,p,a)
                    # p is actual at i, even if invisible at t.
                    if marked and p not in V[t]:
                        stats['actual outside marked visibility'] += 1
                    assert terms[-1] == W(i,u,p,c)
                    stats['chains'] += 1
                    stats['all_steps'] += int(len(set(terms)) == 1)
                    if g(b,v) != g(c,w):
                        assert any(h != l for h,l in zip(terms, terms[1:]))
        for (v,w), reps in arrays.items():
            failures = {k for k in J if g(T[k][u], v) != g(T[k][t], w)}
            assert len(reps) == len(set(reps)) and set(reps) <= failures
            stats['retained'] += len(reps)
            stats['arrays'] += 1
            stats['multiple'] += int(len(reps)>1)


if __name__ == "__main__":
    rng = Random(12271157)
    counts = Counter()
    for P, mode in tables(rng):
        check(P, mode, rng, counts)
        counts['squares'] += 1
    print(dict(counts))
