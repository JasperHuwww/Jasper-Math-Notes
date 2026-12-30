"""Finite checks for pair-centres.md. Only the singular truncation uses floats."""
from collections import Counter
from itertools import product
from math import sqrt
from random import Random

from check_isolated_arcs import systems, latin_hist
from check_missing_energy import decompose


def box(n, hist, J, counts):
    X = range(n)
    value = sum(m * sum(line[a]*line[b]*line[c]*line[d] for line in J)**2
                for (a,b,c,d), m in hist.items())
    octs = sum(m*m for m in hist.values())
    diag, left, coeff = decompose(J)
    for C in (0.65, 1, 1.4, 2):
        keep = [i for i in X if diag[i][i] <= n*C*C]
        low = [[sum(left[k][i]*coeff[k][j] for k in keep) for j in X] for i in X]
        tail = sqrt(sum((low[i][j]-J[i][j])**2 for i,j in product(X, repeat=2)))/n
        err = low_cost = 0
        for (a,b,c,d), m in hist.items():
            val = sum(line[a]*line[b]*line[c]*line[d] for line in J)
            new = sum(row[a]*line[b]*line[c]*line[d] for row,line in zip(low,J))
            err += m*abs(val-new)
            low_cost += m*abs(new)
        assert err/n**5 <= tail+1e-8
        assert low_cost/n**5 <= C*sqrt(octs/n**5)+1e-8
        assert value/n**6 <= (err+low_cost)/n**5+1e-8
        counts["truncations"] += 1
        counts["unbounded_heads"] += int(max(abs(v) for row in low for v in row)>1.00001)
    return value


def check(n, edges, counts, rng):
    X = range(n)
    P = [dict() for _ in X]
    T = [dict() for _ in X]
    g = [[-1]*n for _ in X]
    h = [[-1]*n for _ in X]
    for x,b,t in edges:
        assert x not in P[b] and t not in T[b] and g[x][t]<0
        P[b][x], T[b][t], g[x][t], h[b][t] = t,x,1,1
    hist = latin_hist(n, edges)
    bound = min(box(n,hist,J,counts) for J in (g,h))
    C, mix, const = {}, {}, {}
    expanded = 0
    for b,s in product(X,repeat=2):
        eligible = product(P[b].keys() & P[s].keys(), T[b].keys() & T[s].keys())
        C[b,s] = 0
        for p,t in eligible:
            C[b,s] += g[p][t]*g[T[b][t]][P[s][p]]
        mix[b,s] = const[b,s] = 0
        for p,y in P[s].items():
            terms = [h[s][t]*g[p][t]*g[r][y] for r,t in P[b].items()]
            expanded += sum(terms)**2
            if p in P[b]:
                mix[b,s] += sum(terms)
                const[b,s] += sum(g[p][t]*g[r][y] for r,t in P[b].items())
        assert 2*C[b,s] == mix[b,s]+const[b,s]
    for b,s in product(X,repeat=2):
        counts["ordered_pairs"] += 1
        for sign in (-1,1):
            delta = baseline = 0
            for p,t in product(P[b].keys() & P[s].keys(), T[b].keys() & T[s].keys()):
                L = g[T[b][t]][P[s][p]]
                R = g[T[s][t]][P[b][p]]
                if g[p][t] == sign:
                    delta += int(L==R==1)-int(L==R==-1)
                baseline += L+R
            assert 4*delta == baseline+sign*(C[b,s]+C[s,b])
            counts["nonzero_differences"] += int(delta!=0)
    assert expanded**4 <= n**14*bound
    assert sum(map(abs,mix.values()))**2 <= n**3*expanded
    counts["box_tests"] += 1
    # The single-product estimate with explicit flip errors and support S.
    S = {b for b in X if (3*b+n)%5<3}
    V = [[[g[r][P[b][p]] if p in P[b] else 0 for p in X]
          for b in X] for r in X]
    failures = 0
    gram = 0
    for r in X:
        for b in S:
            if r not in P[b]:
                continue
            t = P[b][r]
            for p in X:
                base = g[p][t]
                U = (2*int(p in P[b])-1)*base
                loss = int(p in P[b] and base==g[r][P[b][p]])
                assert abs(2*V[r][b][p]+base+U)==4*loss
                failures += loss
        gram += sum(abs(sum(u*v for u,v in zip(V[r][b],V[r][s])))
                    for b in S if r in P[b] for s in X)
    tot = 0
    for b in S:
        for s in X:
            new = sum(sum(u*v for u,v in zip(V[r][b],V[r][s]))
                      for r,t in P[b].items() if t in T[s])
            tot += abs(C[b,s]+new)
    assert tot<=2*n*failures
    assert sum(abs(C[b,s]) for b in S for s in X)<=gram+tot
    counts["U_flip_errors"] += failures
    counts["U_pairs"] += len(S)*n
    for trial in range(4):
        S = set(rng.sample(list(X),rng.randint(1,n)))
        D = {(a,b) for a,b in product(X,repeat=2) if
             (a in S and b in S if trial==0 else
              ((a in S)!=(b in S)) if trial==1 else rng.randrange(2))}
        D |= {(b,a) for a,b in D}
        m = Counter()
        for b,s in D:
            for t in T[b].keys() & T[s].keys():
                a,r = T[s][t],T[b][t]
                if r not in P[s]:
                    continue
                c = P[s][r]
                if a not in P[b] and g[a][c]<0 and h[b][c]<0:
                    m[a,b,c] += 1
        D_edges = [e for e in edges if trial or e[1] in S]
        octs = sum(x*x for x in latin_hist(n,D_edges).values())
        assert sum(x*x for x in m.values())**2 <= n**3*octs
        counts["graphs"] += 1
        counts["triangles"] += sum(m.values())


if __name__ == "__main__":
    rng = Random(1157207)
    counts = Counter()
    for n,E in systems():
        check(n,E,counts,rng)
    print(dict(counts))
