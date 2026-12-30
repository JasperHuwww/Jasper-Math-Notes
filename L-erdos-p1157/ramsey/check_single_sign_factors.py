"""Finite checks for the two swaps, saturation blocks and signed path bounds.

The boards need not have vanishing centre signs. Keep their flip defects.
The compactness, cut and moving-glue limits are hand arguments.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import ceil, sqrt
from random import Random

from check_missing_energy import decompose, systems, norm2
from check_pivot_transfer import projection

TOL = 1.e-5


def boards(n, edges, counts, rng):
    X = range(n)
    pairs = list(product(X, repeat=2))
    P = [{} for _ in X]
    T = [{} for _ in X]
    for i, b, t in edges:
        assert i not in P[b] and t not in T[b]
        P[b][i], T[b][t] = t, i
    f = [[2*int(i in P[b])-1 for b in X] for i in X]
    h = [[2*int(t in T[b])-1 for t in X] for b in X]
    cells = {(i, t) for i, b, t in edges}
    assert len(cells) == len(edges)
    g = [[2*int((i, t) in cells)-1 for t in X] for i in X]
    dec = decompose(g)
    l = rng.randint(1, n)
    D, op = projection(dec, l)
    L = [[max(0., min(1., g[i][t]*D[i][t])) for t in X] for i in X]
    dx = [[sum(abs(L[i][t]-L[j][t]) for t in X) for j in X] for i in X]
    dz = [[sum(abs(L[i][t]-L[i][w]) for i in X) for w in X] for t in X]
    at = defaultdict(dict)
    mult = Counter()
    signed = Counter()
    for b, s in pairs:
        U = set(P[b]).intersection(P[s])
        R = {i for i in P[b] if P[b][i] in T[s]}
        V = U.intersection(R)
        a = {i:T[s][P[b][i]] for i in R}
        raw = projected = 0.
        for i, p in product(V, repeat=2):
            c, z, t = P[s][i], P[b][p], P[b][i]
            flip = g[i][P[s][p]] + g[p][c]
            mismatch = g[p][c] - g[a[i]][z]
            d = g[i][P[s][p]] + g[a[i]][z]
            assert d == flip - mismatch
            assert mismatch*mismatch == 2*(1-g[p][c]*g[a[i]][z])
            raw += d*d
            projected += (D[i][P[s][p]] + D[a[i]][z])**2
            counts["restricted_swaps"] += 1
        assert sqrt(projected) <= sqrt(raw) + 2*sqrt(2*l)*op + TOL
        counts["projected_bounds"] += 1
        delta = {(i,p):abs(L[i][P[s][p]]-L[a[i]][P[b][p]]) for i,p in product(R,U)}
        u = {i:sum(delta[i,p] for p in V) for i in R}
        v = {p:sum(delta[i,p] for i in R) for p in U}
        for i, j in product(R, repeat=2):
            assert abs(u[i]-u[j]) <= dx[i][j]+dx[a[i]][a[j]]+TOL
            counts["axis_bounds"] += 1
        for p, r in product(U, repeat=2):
            assert abs(v[p]-v[r]) <= dz[P[s][p]][P[s][r]]+dz[P[b][p]][P[b][r]]+TOL
            counts["axis_bounds"] += 1
        for i in V:
            x, c, t = a[i], P[s][i], P[b][i]
            if x in P[b] or c in T[b] or g[x][c] > 0:
                continue
            assert s not in at[x,b]
            at[x,b][s] = (i,c,t)
            mult[x,b,c] += 1
            for p,z in P[b].items():
                W = g[p][c]*g[x][z]
                I, J = int(p in P[s]), int(z in T[s])
                X0, X1 = g[p][t], g[i][z]
                signed["test"] -= W*(f[p][s]*X0+h[s][z]*X1)
                signed["negatives"] += (I*X0+J*X1)*(W == -1)
                signed["linear"] += I*X0 + J*X1
                signed["defect"] += W*(X0+X1)
                assert 2*I*X0*(W == -1) == I*X0 - I*X0*W
                counts["signed_records"] += 1
    assert signed["test"] == 4*signed["negatives"]-2*signed["linear"]+signed["defect"]
    assert sum(mult.values()) == sum(len(entries) for entries in at.values())
    counts["signed_boards"] += 1
    # Raw auxiliary averages on a,p,s and their upper envelope.
    C, load = Counter(), Counter()
    k = rng.randint(1, n)
    adj, _ = projection(decompose(f), k)
    for (x,b), entries in at.items():
        high = {s for s,(i,c,t) in entries.items() if mult[x,b,c] >= sqrt(n)}
        symbols = {entries[s][1] for s in high}
        assert len(symbols)*sqrt(n) <= len(entries)+TOL
        value = norm = 0.
        for s,(i,c,t) in entries.items():
            for p,z in P[b].items():
                W = g[p][c]*g[x][z]
                C[x,p,s] += W
                load[x,p,s] += 1
                if s in high:
                    d = (1+adj[p][s])*W
                    norm += d*d
                    value += d*g[p][t]
        rank = (k+1)*len(symbols)
        assert abs(value) <= sqrt(norm*norm2(projection(dec, rank)[0]))+TOL
        counts["high_rank_tests"] += 1
    for x,s,t in edges:
        common = {b for b in X if t in T[b] and x not in P[b]}
        for p in X:
            upper = sum(p in P[b] for b in common)
            assert abs(C[x,p,s]) <= load[x,p,s] <= upper
            counts["envelopes"] += 1
    # Keep the whole varying path mask before swapping the order of b and j.
    mass = norm_c = norm_d = corr = expanded = err = 0
    for x,j,u in edges:
        for p,z in P[j].items():
            if g[p][u] > 0:
                continue
            for s in X:
                if x not in P[s] or u not in T[s]:
                    continue
                i = T[s][u]
                cval, dval = C[x,p,s]/n, D[i][z]
                mass += 1
                norm_c += cval*cval
                norm_d += dval*dval
                corr += cval*dval
                err += max(0., abs(cval)-1/8)
                for b in X:
                    if p in P[b] and s in at.get((x,b), {}):
                        expanded += g[p][at[x,b][s][1]]*g[x][P[b][p]]*dval/n
    assert abs(corr-expanded) < TOL
    assert abs(corr) <= sqrt(norm_c*norm_d)+TOL
    assert norm_c <= mass/64+2*err+TOL
    counts["path_terms"] += mass
    for _ in range(10):
        rows = {i for i in X if rng.randrange(2)}
        cols = {t for t in X if rng.randrange(2)}
        for_mask = [(i,t) for i in rows for t in cols]
        restricted = [[g[i][t] if i in rows and t in cols else 0 for t in X] for i in X]
        sub = decompose(restricted)
        dot = sum(g[i][t]*D[i][t] for i,t in for_mask)
        sq = sum(D[i][t]**2 for i,t in for_mask)
        assert norm2(projection(sub,l)[0])+TOL >= 2*dot-sq
        assert abs(dot-sq) <= sqrt(l*sq)*op+TOL
        r = rng.randint(l,n)
        assert sqrt(norm2(projection(sub,r)[0])) <= sqrt(sq)+sqrt(r)*op+TOL
        counts["rectangle_tests"] += 1


def quotients(counts):
    for q in range(1,7):
        X = range(q)
        free = [p for p in permutations(X) if all(p[i]!=i and p[p[i]]==i for i in X)]
        found = 0
        for family in combinations(free,q-1):
            if len({p[0] for p in family}) != q-1:
                continue
            T = {tuple(X), *family}
            if not all(p[r[i]] == r[p[i]] for p,r in combinations(T,2) for i in X):
                continue
            assert all(tuple(p[r[i]] for i in X) in T for p,r in product(T,repeat=2))
            assert all({p[i] for p in T} == set(X) for i in X)
            found += 1
        assert bool(found) == (q in (1,2,4))
        counts["regular_families"] += found
    for q in (2,4,8):
        X = range(q)
        for mask in range(1,2**q-1):
            a = [(mask>>i)&1 for i in X]
            cols = [tuple(a[x^z] for x in X) for z in X]
            if len(set(cols)) < q:
                continue
            assert (F(sum(a),q).denominator & (F(sum(a),q).denominator-1)) == 0
            counts["reduced_masks"] += 1
            for b,s,i,p in product(X,repeat=4):
                assert a[i^s^p] == a[(s^b^i)^b^p] == a[p^s^i]
                assert (cols[b^i] == cols[s^i]) == (b==s)
                counts["translation_tests"] += 1
            for u0,v0 in product(X,repeat=2):
                w0 = u0^v0
                keep = [(u,v) for u,v in product(X,repeat=2)
                        if cols[v^u0]==cols[u^v] and cols[v^w0]==cols[u]]
                assert keep == [(u0,v0)]
                counts["unique_blocks"] += 1
                for v in X:
                    if a[v]:
                        continue
                    alternatives = [a[u^w0] for u in X if a[u^v^u0]]
                    assert alternatives and ((0 in alternatives) == (v!=v0))
                    counts["zero_blocks"] += 1
    # A cyclic table satisfies only the first swap.
    q = 3
    P = lambda b,i:(b-i)%q
    A = lambda i,z:int(i==z)
    assert all(A(i,P(b,p))==A(p,P(b,i)) for b,i,p in product(range(q),repeat=3))
    fails = sum(A(i,P(s,p))!=A(P(s,P(b,i)),P(b,p)) for b,s,i,p in product(range(q),repeat=4))
    assert fails > 0
    counts["cyclic_second_failures"] = fails


def exact(counts):
    for f,h in product((-1,1), repeat=2):
        for d,e in product((0,1),repeat=2):
            R, Z = F(f*d-h*e,2), F(f-h,2)
            if f!=h:
                assert R*Z == F(d+e,2)
            else:
                assert Z==0
            counts["mixed_checks"] += 1
    assert 16*F(1,256)==F(1,16) and 16*2*F(1,8)==4
    assert (F(1,2)*8)*F(1,4)==1
    assert F(1,2)*F(1,16)*F(1,2)==F(1,64)
    assert F(1,2)**4/(2*(32+F(1,2)**2))==F(1,1032)
    # Test the positive root by bracketing its square with rationals.
    for sign,b in [(-1,F(42440,10**6)),(1,F(42442,10**6))]:
        assert 1-9*b>0
        assert sign*(9*b-(1-9*b)**2)>0
    assert F(1,529)<F(42440,10**6)


if __name__ == "__main__":
    counts = Counter()
    rng = Random(575)
    exact(counts)
    quotients(counts)
    for n,E in systems():
        boards(n,E,counts,rng)
    print(dict(counts))

