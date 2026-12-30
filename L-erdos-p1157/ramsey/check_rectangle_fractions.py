"""Finite accounting for rectangle-fractions.md. No asymptotic cut estimates assumed."""
from collections import Counter
from itertools import product
from random import Random

rng = Random(1157356)
stats = Counter()


def finite_hole(I, J, GS, G, I0, rho_n):
    n = len(I0)
    a, b = len(I), len(J)
    def mass(T, P, Q):
        return sum((x, z) in T for x in P for z in Q)
    hole = mass(GS, I, J)
    row = mass(GS, I, I0)
    col = mass(GS, I0, J)
    out = mass(GS, I0, I0-J)
    er = abs(2*row - rho_n*a)
    ec = abs(2*col - rho_n*b)
    eo = abs(2*out - rho_n*(n-b))
    rr = abs(2*mass(G, I, I0-J)-a*(n-b))
    cc = abs(2*mass(G, I0-I, J)-(n-a)*b)
    assert a*(rho_n+b-n) <= er + 2*hole + rr
    assert b*(rho_n+a-n) <= ec + 2*hole + cc
    assert rho_n*(a+b-n) <= er + eo + 2*hole
    stats["hole tests"] += 1


def board(n, E, S):
    R = set(range(n))
    P = {(j, x): u for x, j, u in E}
    T = {(j, u): x for x, j, u in E}
    G = {(x, u) for x, j, u in E}
    GS = {(x, u) for x, j, u in E if j in S}
    assert len(T) == len(P) == len(G) == len(E)
    A = [{x for x in R if (o, x) in P} for o in range(n)]
    B = [{u for u in R if (o, u) in T} for o in range(n)]
    assert sum(len(B[j] & B[o]) for j, o in product(S, repeat=2)) == sum(
        sum(int(u in B[j]) for j in S)**2 for u in R)
    rects = []
    for j, o in product(S, repeat=2):
        for u, v in product(B[j] & B[o], repeat=2):
            if rng.randrange(4):
                rects.append(((j, o, u, v), (T[j,u], T[j,v], T[o,u], T[o,v])))
    q = Counter(lam for _, lam in rects)
    swapped = Counter((a, x, r, y) for _, (x, a, y, r) in rects)
    assert all(swapped[a,x,r,y] == count for (x,a,y,r), count in q.items())
    L = [(row, lam) for row, lam in rects if q[lam] <= n//2]
    W = Counter((y, r) for _, (_, _, y, r) in L)
    assert sum(W.values()) == len(L) and max(W.values(), default=0) <= len(S)**2
    stats["list occurrences"] += len(rects)
    stats["selected occurrences"] += len(L)
    # Exact orthogonal projections on groups of columns, denominator n!.
    d = prod_int(range(1, n+1))
    g = {(r, z): 2*int((r, z) in G)-1 for r, z in product(R, repeat=2)}
    groups = {z: rng.randrange(1+n//2) for z in R}
    D, U = {}, {}
    for r, z in product(R, repeat=2):
        block = [t for t in R if groups[t] == groups[z]]
        D[r,z] = sum(g[r,t] for t in block)*(d//len(block))
        U[r,z] = d*g[r,z]-D[r,z]
    for r in R:
        s = sum(U[r,z]**2 for z in R)
        assert s == d*sum(U[r,z]*g[r,z] for z in R)
        for t in (d//6, d//2, d):
            J = {z for z in R if abs(U[r,z]) >= t}
            assert max(s-n*t*d, 0)**2 <= len(J)*s*d*d
            I = {y for y in R if W[y,r] > 0}
            finite_hole(I, J, GS, G, R, len(S))
            assert t*t*sum((y,z) in GS for y,z in product(I,J)) <= sum(
                W[y,r]*U[r,z]**2 for y,z in GS)
    def integral(graph, M):
        return sum(W[y,r]*M[r,z]**2 for y,z in graph for r in R)
    m0 = d*d*sum(W[y,r] for y,z in GS for r in R)
    r2, d2 = integral(GS, U), integral(GS, D)
    assert (m0-d2)**2 <= 2*r2*(m0+d2)
    assert d2 <= integral(G, D)
    stats["nonzero projection tests"] += int(d2*r2 > 0)
    for cutoff in (1, 2, 4):
        Ry = {y: {r for r in R if W[y,r] >= cutoff} for y in R}
        errors = sum(int(r not in Ry[y]) for _, (_,_,y,r) in L)
        assert errors <= (cutoff-1)*n*n
        good = Counter((j,o,u) for (j,o,u,v), (_,_,y,r) in L if r in Ry[y])
        candidates = 0
        for j,o in product(S, repeat=2):
            for u in B[j] & B[o]:
                y = T[o,u]
                V = {P[o,r] for r in A[o] & Ry[y]}
                allowed = {v for v in B[j] & B[o] if T[o,v] in Ry[y]}
                assert B[j] & V == allowed
                errF = abs(2*len(V)-len(Ry[y]))
                errH = abs(2*len(allowed)-len(V))
                assert 4*good[j,o,u] <= 4*len(allowed) <= len(Ry[y])+errF+2*errH
                candidates += len(allowed)
                stats["triple bounds"] += 1
        assert len(L) <= errors+candidates
    stats["boards"] += 1


def prod_int(seq):
    a = 1
    for b in seq:
        a *= b
    return a


for n in range(3, 10):
    for case in range(8):
        p,q,r = (rng.sample(range(n), n) for _ in range(3))
        E = [(p[x], q[j], r[(x+j) % n]) for x,j in product(range(n),repeat=2)
             if rng.randrange(10) >= case]
        S = set(rng.sample(range(n), n if not case else rng.randrange(1, n+1)))
        board(n, E, S)
        board(n, [(z,j,x) for x,j,z in E], S)
print(dict(stats))

