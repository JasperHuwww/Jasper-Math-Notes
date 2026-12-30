"""Finite accounting checks for common-outputs.md. No asymptotic tests."""
from collections import Counter, defaultdict
from itertools import product, combinations
from math import sqrt

from check_missing_energy import decompose, systems, dot, low

TOL = 1.e-6


def audit(n,E,stats):
    X = range(n)
    pairs = list(product(X,repeat=2))
    P,T = [[{} for _ in X] for _ in range(2)]
    g = [[-1]*n for _ in X]
    for i,b,t in E:
        assert i not in P[b] and t not in T[b] and g[i][t]<0
        P[b][i],T[b][t],g[i][t] = t,i,1
    def mask(b,s):
        return {p for p,z in P[b].items() if p in P[s] and z in T[s]}
    table = defaultdict(dict)
    roots = defaultdict(list)
    for b,s in pairs:
        for i in mask(b,s):
            t,c = P[b][i],P[s][i]
            a = T[s][t]
            if a in P[b] or c in T[b] or g[a][c]>0:
                continue
            assert a not in table[b,s] and c not in table[b,s].values()
            table[b,s][a] = c
            roots[a,b,c].append(s)
    stats['triangles'] += sum(map(len,roots.values()))
    stats['repetitions'] += sum(len(J)>1 for J in roots.values())
    cost = Counter()
    for sigma in (-1,1):
        for (b,s),C in list(table.items()):
            for a,c in C.items():
                t = P[s][a]
                for p,z in P[b].items():
                    W = g[p][c]*g[a][z]
                    bit = (p in P[s]) if g[p][t]==sigma else (z in T[s])
                    cost[sigma,a,b,s] += (W!=2*bit-1)
        for (a,b,c),S in roots.items():
            for s,j in product(S,repeat=2):
                A = [u for u,d in table[b,s].items() if table[b,j].get(u)==d]
                assert a in A and len({P[j][u] for u in A})==len(A)
                diff = mask(b,s)-mask(b,j)
                E0 = sum(cost[sigma,u,b,s]+cost[sigma,u,b,j] for u in A)
                forced = cut = 0
                for p in diff:
                    z = P[b][p]
                    if p not in P[j] and z not in T[j]:
                        forced += len(A)
                    else:
                        assert (p in P[j])!=(z in T[j])
                        vals = [g[p][P[j][u]] for u in A]
                        forced += sum((v==sigma)!=(p in P[j]) for v in vals)
                for flag in (0,1):
                    I = [p for p in diff if (p in P[j])==flag and
                         (P[b][p] in T[j])!=flag]
                    cut += abs(sum(g[p][P[j][u]] for p in I for u in A))
                assert forced<=E0
                assert len(A)*len(diff)<=2*E0+cut
                stats['mask_checks'] += 1
                stats['proper_masks'] += s!=j
                stats['distinct_inputs'] += max(len(A)-1,0)*(s!=j)

    bad = set()
    for j,k in pairs:
        if j==k:
            continue
        for z in T[j].keys() & T[k].keys():
            if T[j][z] in P[k] and T[k][z] in P[j]:
                bad.add((j,k,z))
    for (a,b,c),S in roots.items():
        for s in S:
            I = mask(b,s)
            J = [j for j in S if len(I-mask(b,j))<=n//4]
            hit = [sum(T[j].get(z) in I for j in J) for z in X]
            assert n*dot(hit,hit)>=sum(hit)**2
            total = 0
            for j,k in product(J,repeat=2):
                js = [z for z in X if T[j].get(z) in I and T[k].get(z) in I]
                total += len(js)
                if j!=k:
                    assert len(js)<=sum((j,k,z) in bad for z in js)+len(I-P[j].keys())+len(I-P[k].keys())
                    stats['fresh_pairs'] += 1
            assert total==dot(hit,hit)
    if n<=6:
        N = sum(sum(len({e[i] for e in four}) for i in X if i<3)<=7
                for four in combinations(E,4))
        assert len(bad)<=12*N
        stats['config_checks'] += 1

    dec = decompose(g)
    energy = sum(4**j*sum(row[i]>4**j*n for i,row in enumerate(dec[0]))
                 for j in range(5))
    assert 3*energy<=4*n
    for L in (1.,1.5,2.5):
        B,k = low(dec,L*sqrt(n))
        def col(a,b,c):
            return [B[p][c]*g[a][P[b][p]] if p in P[b] else 0 for p in X]
        rho = .2
        lists = defaultdict(lambda:defaultdict(set))
        for (b,s),C in list(table.items()):
            if not C:
                continue
            I = mask(b,s)
            D = [p for p,z in P[b].items() if (p in P[s])==(z in T[s])]
            Y = {a:col(a,b,c) for a,c in C.items()}
            Z = [sum(row[p] for row in Y.values()) for p in X]
            assert all(dot(row,row)<=n+TOL for row in Y.values())
            assert abs(dot(Z,Z)-sum(dot(x,y) for x in Y.values() for y in Y.values()))<TOL
            for a,c in C.items():
                for u,d in C.items():
                    corr = dot(Y[a],Y[u])/n
                    vals = [dot(Y[a],col(u,b,v))/n for v in X]
                    assert abs(corr-vals[d])<TOL and dot(vals,vals)<=L**2+TOL
                    assert sum(abs(v)>=rho for v in vals)*rho**2<=L**2+TOL
                    if abs(corr)>=rho:
                        lists[a,b,c][u,d].add(s)
                    stats['list_bounds'] += 1
            for l in (1,2,3):
                for large,rows in ((True,I),(False,D)):
                    cols = [c for a,c in C.items() if (len(roots[a,b,c])>=l)==large]
                    residual = sum(B[p][c]*(g[p][c]-B[p][c]) for p in rows for c in cols)
                    H2 = sum((g[p][c]-B[p][c])**2 for p in rows for c in cols)
                    assert abs(residual)<=sqrt(k*H2)*L*sqrt(n)+TOL
                    stats['rectangle_bounds'] += 1
        for root,groups in lists.items():
            S = roots[root]
            m = len(S)
            ordered = Counter()
            for group in groups.values():
                for s,j in product(group,repeat=2):
                    ordered[s,j] += 1
            total = sum(map(len,groups.values()))
            K = L**2/rho**2
            assert sum(ordered.values())*n*K+TOL>=total**2
            assert max(ordered.values())<=n
            eta = total/(n*m)
            gamma = eta*eta/(2*K)
            assert max(sum(ordered[s,j]>=gamma*n for j in S) for s in S)>=gamma*m-TOL
            stats['stars'] += 1
            stats['distinct_pairs'] += sum(v for (s,j),v in ordered.items() if s!=j)
    stats['boards'] += 1


if __name__=='__main__':
    stats = Counter()
    for n,E in systems():
        audit(n,E,stats)
    # Repeated output stress cases with cyclic translations of order two.
    for n in (6,8,10,12):
        audit(n,[(a,b,(a+b)%n) for a,b in product(range(n),repeat=2)
                 if a%2==b%2 or (a+2*b)%5 not in (0,1)],stats)
    print(dict(stats))
