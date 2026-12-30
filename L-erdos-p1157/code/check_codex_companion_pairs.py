"""Finite accounting for companion-pairs and the elementary abelian orbits."""
from collections import Counter
from itertools import product, permutations, combinations
from random import Random

C = Counter()
rng = Random(5466407)


def partner(n,T):
    M = [{i:j for i,j,z in T if z == t} for t in range(n)]
    Q = [{i:t for i,j,t in T if y == j} for y in range(n)]
    I = [set(q) for q in Q]
    H = [set(q.values()) for q in Q]
    A = [set(m) for m in M]
    B = [set(m.values()) for m in M]
    G = [{t for i,j,t in T if i == x} for x in range(n)]
    for x in range(n):
        X = G[x]
        for z,s in permutations(X,2):
            y,u = M[z][x],M[s][x]
            Y,U = H[y],H[u]
            assert y != u
            common = I[y]&I[u]
            good = X & Y & U
            miss = (X & (Y^U))
            same = good.copy()
            common_t = Y & U
            p = {i:Q[y][i] for i in common}
            q = {i:Q[u][i] for i in common}
            pos = {i for i in common if p[i] in U and q[i] in Y}
            both = set(p.values()) & set(q.values())
            assert both <= common_t
            W = len(set(p.values()) & U)+len(set(q.values()) & Y)
            cut = {i for i in common if (i in A[z]) == (p[i] in X)
                   or (i in A[s]) == (q[i] in X) or i in A[z]^A[s]}
            # Common rows outside the first domain generally see two positive crosses.
            assert len(common-A[z]) <= len(pos)+len(cut)+2*len(miss)
            # If a t in the quarter strip is supplied by a common row, charge
            # the row to a positive pair, an activation failure or a missing output.
            bad_t = good & (set(p.values()) | set(q.values()))
            charge = 2*len(pos)+2*len(cut)+2*len(miss)
            assert len(bad_t) <= charge
            assert W <= len(common_t)-len(good)+len(both)+charge
            negs = common_t-(set(p.values()) | set(q.values()))
            assert len(negs) >= len(good)-charge
            C["strips"] += 1
            r = next((i for i in A[z] if M[z][i] == u), None)
            if r not in A[s] or M[s][r] != y:
                continue
            R = G[r]
            F = (X|R) & (Y|U)
            exc = ((X^R)&(Y|U))|((Y^U)&(X|R))
            assert F <= (X & Y) | exc
            assert (len(Y^U)+len(X^R) <= 2*n+2*len(X&Y)+2*len(exc)
                    -len(X)-len(Y)-len(R)-len(U))
            C["pasches"] += 1


def orbit(n):
    V = set(range(n))
    identity = tuple(range(n))
    invol = [p for p in permutations(V) if all(p[p[i]] == i and p[i] != i for i in V)]
    def test(G):
        A = {0}
        for p in G:
            A |= {p[i] for i in A}
        assert len(A) & (len(A)-1) == 0
        assert len(G)+1 <= len(A) <= 2**len(G)
        for t in A:
            m = {0:t}
            pairs = [(0,t)]
            while pairs:
                i,j = pairs.pop()
                for p in [identity]+G:
                    k,l = p[j],p[i]
                    if k not in m:
                        pairs.append((k,l))
                        m[k] = l
                    assert m[k] == l
            assert set(m) == set(m.values()) == A
            for p in G:
                assert all(m[p[i]] == p[m[i]] for i in A)
            C["translation_completions"] += 1
        C["commuting_families"] += 1
    def rec(G, rest):
        test(G)
        for i,p in enumerate(rest):
            rec(G+[p],[q for q in rest[i+1:] if all(p[j] != q[j] and p[q[j]] == q[p[j]] for j in V)])
    rec([],invol)


for n in range(2,12):
    for trial in range(17):
        T = []
        p = rng.sample(range(n), n)
        for i,j in product(range(n),repeat=2):
            t = (i^j) if trial % 2 else ((i+j)%n)
            if t < n and rng.randrange(10) <= trial%10:
                T.append((i,j,p[t]))
        partner(n,T)
for n in [2,4,6,8]:
    orbit(n)
print("passed",dict(C))
