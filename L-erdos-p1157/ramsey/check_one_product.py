"""Finite accounting checks for one-product.md. The limiting argument is separate."""
from collections import Counter, defaultdict
from itertools import product
from math import sqrt
from random import Random

from check_missing_energy import decompose, dot, norm2, systems, transpose
from check_signed_discrepancy import head

TOL = 1.e-6


def truncation(A, rank):
    n = len(A)
    K, R, C = decompose(A)
    idx = sorted(range(n),key=lambda d: -K[d][d])
    D = [[sum(R[d][p]*C[d][s] for d in idx[:rank]) for s in range(n)] for p in range(n)]
    for B, B0 in ((D,A),(transpose(D),transpose(A))):
        for r,v in zip(B,B0):
            assert abs(dot(r,r)-dot(r,v)) < TOL and dot(r,r) <= n+TOL
    return D, (sqrt(max(0,K[idx[rank]][idx[rank]])) if rank<n else 0.)


def check_angle(A, D, tail, rank, matchings, rng, stats):
    n = len(A)
    X = range(n)
    phi = [rng.choice([-1,1]) for _ in X]
    J = [[a*d for a,d in zip(aa,dd)] for aa,dd in zip(A,D)]
    first, second = 0., 0.
    weights = defaultdict(int)
    swapped = defaultdict(int)
    for M in matchings:
        full = restricted = 0.
        for i,j in product(M,repeat=2):
            s,t = M[i],M[j]
            full += (A[i][t]+A[j][s])**2
            restricted += (D[i][t]+D[j][s])**2
            first += phi[i]*J[i][t]
            second += phi[i]*J[j][s]
            weights[i,t] += phi[i]
            swapped[j,s] += phi[i]
        assert sqrt(restricted) <= sqrt(full)+2*sqrt(2*rank)*tail+TOL
        stats['angle_projections'] += 1
    assert abs(first-sum(w*J[i][s] for (i,s),w in weights.items()))<TOL
    assert abs(second-sum(w*J[i][s] for (i,s),w in swapped.items()))<TOL


def check(n, edges, rng, stats):
    X = range(n)
    P = [dict() for _ in X]
    T = [dict() for _ in X]
    M = [dict() for _ in X]
    g = [[-1]*n for _ in X]
    for i,b,t in edges:
        assert i not in P[b] and t not in T[b] and g[i][t]<0
        P[b][i],T[b][t],M[t][i],g[i][t] = t,i,b,1
    f = [[2*int(p in P[s])-1 for s in X] for p in X]
    S = {s for s in X if rng.random()<.78}
    U = [[[f[p][s]*g[p][P[s][a]] if a in P[s] and s in S else 0
           for s in X] for p in X] for a in X]
    for i,j in [(1,1),(2,1),(2,2),(n,n)]:
        D,df = truncation(f,i)
        R,dg = truncation(g,j)
        check_angle(f,D,df,i,M,rng,stats)
        check_angle(g,R,dg,j,P,rng,stats)
        test = energy = 0.
        for a in X:
            Z = [[D[p][s]*R[p][P[s][a]] if a in P[s] and s in S else 0
                  for s in X] for p in X]
            energy += norm2(Z)
            val = sum(dot(z,u) for z,u in zip(Z,U[a]))
            assert val**2 <= head(U[a],i*j)*norm2(Z)+TOL
            test += val
            stats['product_projections'] += 1
        eval_h = sum(f[p][s]*D[p][s]*g[p][t]*R[p][t]
                     for p,s,t in product(X,S,X) if t in T[s])
        assert energy<=n**3+TOL and abs(test-eval_h)<TOL
    tri = defaultdict(list)
    for b,s in product(X,repeat=2):
        for r,t in P[b].items():
            if r in P[s] and t in T[s]:
                c,a = P[s][r],T[s][t]
                if a not in P[b] and c not in T[b] and g[a][c] == -1:
                    tri[a,b,c].append((s,r,t))
    holes = defaultdict(list)
    for (a,b,c),lst in tri.items():
        if b not in S:
            continue
        picked = [(s,r,t) for s,r,t in lst if s in S and rng.random()<.85]
        if not picked:
            continue
        holes[a,b].extend((s,r,t,c) for s,r,t in picked)
        for sig in (-1,1):
            for p,z in P[b].items():
                W = g[p][c]*g[a][z]
                D0 = V0 = fails = 0
                for s,r,t in picked:
                    d = f[p][s]+sig*g[p][t]
                    u = U[a][p][s]
                    D0 += d
                    V0 += sig*u
                    fails += int(W == -1 and f[p][s]==1 and g[p][t]==sig)
                    assert d <= 1+sig*u
                    stats['tests'] += 1
                N = len(picked)
                assert D0 <= N*W + abs(V0) + 4*fails
                if W==-1:
                    assert D0 == -N - V0 + 4*fails
                    stats['discrepant_fibres'] += 1
    for (a,b),lst in holes.items():
        N = len(lst)
        assert len({s for s,r,t,c in lst}) == N == len({t for s,r,t,c in lst})
        for sig in (-1,1):
            for p,z in P[b].items():
                w = g[a][z]
                D = [f[p][s]+sig*g[p][t] for s,r,t,c in lst]
                G = [g[p][c] for s,r,t,c in lst]
                W = [v*w for v in G]
                q = sum(W)
                lhs = sum(d*g0*g1 for d,g0 in zip(D,G) for g1 in G)
                assert lhs == dot(D,W)*q
                rem = sum(2*(sig*U[a][p][s]-4*int(f[p][s]==1 and g[p][t]==sig))
                          for s,r,t,c in lst if g[p][c]!=w)
                assert dot(D,W) == sum(D)+N-q+rem
                stats['hole_sums'] += 1
    stats['boards'] += 1


if __name__ == '__main__':
    rng = Random(77423)
    stats = Counter()
    for n,E in systems():
        check(n,E,rng,stats)
    print(dict(stats))
