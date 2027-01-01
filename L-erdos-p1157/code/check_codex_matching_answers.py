"""Integer checks for the load test, two answers and five marginals."""

from collections import Counter, defaultdict
from itertools import product
from random import Random

rng = Random(71314)
stats = Counter()


def raw(n,T):
    # A rectangle is read in its four slots, including coincidences.
    owner = {(y,z):x for x,y,z in T}
    pages = defaultdict(Counter)
    for (y,z),x in owner.items():
        for (p,u),s in owner.items():
            if (y,u) in owner and (p,z) in owner:
                pages[owner[y,u],s,owner[p,z]][x] += 1
    return [[sum(w[i]*w[j] for w in pages.values()) for j in range(n)] for i in range(n)]


def square(A):
    return [[sum(p*q for p,q in zip(x,y)) for y in A] for x in A]


def check(n,T):
    S = range(n)
    F = {(x,y):z for x,y,z in T}
    G = {(x,z):y for x,y,z in T}
    H = {(y,z):x for x,y,z in T}
    f = lambda i,j: 2*((i,j) in F)-1
    g = lambda i,j: 2*((i,j) in G)-1
    assert len(T)==len(F)==len(G)==len(H)
    X = raw(n,T)
    Y = raw(n,[(y,x,z) for x,y,z in T])
    loads = Counter()
    for a,b,z in T:
        for i,j in product(S,repeat=2):
            if (i,z) in G and (j,z) in H:
                loads[i,j] += X[i][a]*Y[b][j]
    assert max(loads.values(), default=0)<=n**8
    for A,den in [(X,n**4),(square(X),n**8)]:
        assert all(sum(row)<=den for row in A)
        W = [x for x in S if rng.randrange(3)]
        P = [[A[x][s]*((x in W)*(s in W)+1) for s in S] for x in S]
        h = 2*den
        deg = [sum(row) for row in P]
        trace = sum(P[x][x] for x in S)
        for mask in range(1<<n):
            rows = {x for x in S if mask>>x&1}
            size = sum(x in rows for x,y,z in T)
            mass = sum(A[x][s] for x,s in product(rows,repeat=2))
            j = 1 if den==n**4 else 2
            assert mass*(n*n)**(8*j) >= size**(8*j)*den*n
            stats['subsets'] += 1
        # The fixed-length law, its three owner marginals and both holes.
        base, wing1, wing2, tip1, tip2 = [Counter() for _ in range(5)]
        load_f, load_g, row_sign = Counter(), Counter(), Counter()
        Vz = Wz = Vy = Wy = Wx = sq = diag = 0
        all_tuples = Counter()
        for x,y,z in T:
            state = Counter()
            for s in S:
                a = P[x][s]
                u,p = F.get((s,y)),G.get((s,z))
                state[(u is not None,p is not None)] += a
                if p is not None:
                    load_f[s,y] += a
                    row_sign[x,y,z] += a*f(s,y)
                    Vz += a*((x,p) not in F and (s,y) not in F)
                    Wz += a*((x,p) in F and (s,y) in F)
                if u is not None:
                    Vy += a*((x,u) not in G and (s,z) not in G)
                    Wy += a*((x,u) in G and (s,z) in G)
                if p is None or u is None:
                    continue
                stats['meeting records'] += 1
                base[x,y,z] += a
                wing1[s,p,z] += a
                wing2[s,y,u] += a
                all_tuples[s,y,z] += 1
                sq += a*a
                if x==s:
                    diag += a
                    continue
                assert y!=p and z!=u and (s,y,z) not in T
                if (p,u) in H:
                    Wx += a
                if (x,p) not in F and (x,u) not in G:
                    tip1[x,p] += a
                    tip2[x,u] += a
                    stats['two holes'] += 1
                    if (p,u) not in H:
                        stats['three holes'] += 1
            b = sum(P[x][s] for s in S if (s,z) in G)
            c = state[True,True]
            assert c==base[x,y,z] and 2*c-b==row_sign[x,y,z]
            assert sum(state.values())==deg[x]
            assert sum(abs(2*state[i,j]-(b if j else deg[x]-b))
                       for i,j in product(range(2),repeat=2)) <= (
                        4*abs(2*c-b)+2*abs(sum(P[x][s]*f(s,y) for s in S)))
        assert all(v==1 for v in all_tuples.values())
        assert sq <= n*sum(t*t for row in P for t in row)
        assert diag<=n*trace
        assert max(load_f.values(), default=0)<=h
        for s,p,z in T:
            assert wing1[s,p,z]==sum(P[s][x] for x in S if (x,z) in G and (s,G[x,z]) in F)
        for s,y,u in T:
            assert wing2[s,y,u]==sum(P[s][x] for x in S if (x,y) in F and (s,F[x,y]) in G)
        gaps = [0,0]
        for x,p in product(S,repeat=2):
            val = 0
            for s in S:
                if (s,p) in F:
                    z = F[s,p]
                    val += P[x][s]*((x,z) in G)
                    load_g[x,z] += P[x][s]
            assert 2*val-sum(P[x][s] for s in S if (s,p) in F)==sum(
                P[x][s]*g(x,F[s,p]) for s in S if (s,p) in F)
            if (x,p) not in F:
                assert val>=tip1[x,p]
                gaps[0]+=val-tip1[x,p]
            u = p
            rev = sum(P[x][s] for s in S if (s,u) in G and (x,G[s,u]) in F)
            if (x,u) not in G:
                assert rev>=tip2[x,u]
                gaps[1]+=rev-tip2[x,u]
        assert max(load_g.values(), default=0)<=h
        assert gaps[0]<=Vz+Wy and gaps[1]<=Vy+Wz
        stats['matrix tests']+=1
        stats['hole tests']+=2*n*n


for n in range(2,10):
    for _ in range(35):
        p = rng.random()
        T = [(i,j,(i+j)%n) for i,j in product(range(n),repeat=2) if rng.random()<p]
        # Independent reversal of any roles in the actual table.
        perm = rng.sample(range(3),3)
        check(n,[tuple(e[i] for i in perm) for e in T])

for n in range(3,60,2):
    # Both matrices are (2I + doubling + its transpose) / 4.
    def K(i,j):
        return 2*(i==j)+(j==2*i%n)+(i==2*j%n)
    load = sum(K(a,z)*K((z-a)%n,z) for z,a in product(range(n),repeat=2))
    assert load>=n
    stats['reverse examples']+=1
print(sorted(stats.items()))
