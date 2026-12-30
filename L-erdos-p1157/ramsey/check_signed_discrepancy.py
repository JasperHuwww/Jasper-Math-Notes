"""Numerical and counting tests for signed-discrepancy.md."""
from collections import Counter
from itertools import product
from math import sqrt
from random import Random

from check_missing_energy import decompose, dot, norm2, systems

TOL = 1.e-6


def head(a, k):
    K, _, _ = decompose(a)
    return sum(sorted([max(0., row[j]) for j,row in enumerate(K)],reverse=True)[:k])


def grid(n, edges, stat, rng):
    X = range(n)
    pairs = list(product(X,repeat=2))
    P = [dict() for _ in X]
    T = [dict() for _ in X]
    g = [[-1]*n for _ in X]
    for i,b,t in edges:
        assert i not in P[b] and t not in T[b] and g[i][t]<0
        P[b][i],T[b][t],g[i][t] = t,i,1
    f = [[2*int(p in P[s])-1 for s in X] for p in X]
    by_outer = {}
    triple_keys = set()
    for b,s in pairs:
        for r,t in P[b].items():
            if r not in P[s] or t not in T[s]:
                continue
            a,c = T[s][t],P[s][r]
            if a in P[b] or c in T[b] or g[a][c] == 1:
                continue
            assert (c,t,s) not in triple_keys
            triple_keys.add((c,t,s))
            by_outer.setdefault((a,b),{})[s] = (r,t,c)
    assert sum(map(len,by_outer.values())) == len(triple_keys)
    stat['triangles'] += len(triple_keys)
    for (a,b),lst in by_outer.items():
        cnt = Counter(c for r,t,c in lst.values())
        stat['collisions'] += sum(v*(v-1)//2 for v in cnt.values())
    new_table = {}
    for (a,b),lst in by_outer.items():
        for s,(r,t,c) in lst.items():
            assert t not in new_table.setdefault((b,a),{})
            new_table[b,a][t] = c
            assert T[b][t] == r and P[s][a] == t and T[s][c] == r
            stat['reindexed'] += 1
            for xi in (-1,1):
                mask = [p for p,z in P[b].items() if g[a][z] == xi]
                w = [g[p][c]*g[a][P[b][p]] for p in mask]
                for sigma in (-1,1):
                    tested = [int(g[p][t] == sigma) for p in mask]
                    diff = sum(v*(x<0) for v,x in zip(tested,w))
                    errors = sum(g[p][c] != sigma*g[p][t]*g[a][P[b][p]] for p in mask)
                    assert errors == sum(x>0 for x in w)-sum(tested)+2*diff
                    stat['masked_identities'] += 1
    used = set()
    for (b,a),row in new_table.items():
        for t,c in row.items():
            assert (b,t,c) not in used
            used.add((b,t,c))
    assert len(used) == len(triple_keys)
    K, rows, coeff = decompose(g)
    order = sorted(X,key=lambda a: -K[a][a])
    for k in sorted(set([0,1,2,n//2,n])):
        U = [[sum(rows[d][p]*coeff[d][v] for d in order[:k])
              for v in X] for p in X]
        assert all(dot(row,row) <= n+TOL for row in U)
        tail = sqrt(max(0.,1-norm2(U)/n**2))
        for S in (set(X), {s for s in X if rng.random() < 0.7}):
            fS = [[x*int(s in S) for s,x in enumerate(row)] for row in f]
            rank = (k+1)**2
            bound = sqrt(head(fS,rank))/n
            for sigma in (-1,1):
                mass = actual = approx = err = energy = 0.
                for (a,b),lst in by_outer.items():
                    if b not in S:
                        continue
                    Z = [[0.]*n for _ in X]
                    for s,(r,t,c) in lst.items():
                        if s not in S:
                            continue
                        for p,z in P[b].items():
                            bit = g[p][t] == sigma and g[p][c] != g[a][z]
                            val = (1+sigma*U[p][t])*(1-g[a][z]*U[p][c])/4
                            Z[p][s] = val
                            mass += bit
                            actual += bit*(p in P[s])
                            approx += f[p][s]*val
                            err += (bit-val)**2
                    if rank < n and norm2(Z)>1.e-10:
                        assert norm2(Z)-head(Z,rank) <= TOL
                        stat['proper_rank_checks'] += 1
                    assert abs(sum(dot(x,y) for x,y in zip(fS,Z))) <= n*bound*sqrt(norm2(Z))+TOL
                    energy += norm2(Z)
                assert energy <= n**4+TOL and sqrt(err)/n**2 <= tail+TOL
                assert abs(approx)/n**4 <= bound+TOL
                assert abs(2*actual-mass)/n**4 <= bound+tail+TOL
                stat['inequalities'] += 1
                if k == n:
                    assert abs(2*actual-mass-approx) < TOL
                    stat['exact_restorations'] += 1
    stat['boards'] += 1


if __name__ == '__main__':
    rng = Random(48973)
    stats = Counter()
    for n,E in systems():
        grid(n,E,stats,rng)
    print(dict(stats))
