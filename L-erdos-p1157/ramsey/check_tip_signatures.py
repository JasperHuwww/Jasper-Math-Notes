"""Exact local mass, projection, pattern and walk checks on partial Latin tables."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product, combinations

from check_shared_pin import tables
from check_prism_pages import rational_rank


stats = Counter()


def pattern():
    edges = [('x','b','c'),
             ('i','d','e'),('a','b','e'),('a','d','v'),
             ('i','f','g'),('h','u','g'),('h','f','c'),
             ('x','u','w'),('x','p','v'),('j','u','v')]
    target = ('x','u','v')
    assert all(len(set(e) & set(f)) <= 1 for e, f in combinations(edges, 2))
    names = sorted(set(sum(edges, ())))
    assert len(names) == 15
    assert all(len({j for e in edges for j in range(3) if v == e[j]}) == 1 for v in names)
    masks = [sum(1 << names.index(x) for x in e) for e in edges+[target]]
    sums = [0]
    for x in masks[:-1]:
        sums.extend([y ^ x for y in sums])
    assert [i for i, t in enumerate(sums) if t == masks[-1]] == [127]
    r = rational_rank(edges, names)
    assert r == 10 and rational_rank(edges+[target], names) == 11
    stats["template masks"] += len(sums)


def matmul(P, Qm):
    n = len(P)
    return [[sum(P[i][t]*Qm[t][j] for t in range(n)) for j in range(n)] for i in range(n)]


def walk(W):
    """Use a rectangular nonnegative matrix with no need for square roots."""
    rows = [i for i, row in enumerate(W) if sum(row)]
    if not rows:
        return
    cols = [j for j in range(len(W[0])) if sum(W[i][j] for i in rows)]
    deg = [sum(W[i]) for i in rows]
    cd = {j: sum(W[i][j] for i in rows) for j in cols}
    P = [[sum(Q(W[i][j]*W[t][j], d*cd[j]) for j in cols)
          for t in rows] for i, d in zip(rows, deg)]
    assert all(sum(row) == 1 for row in P)
    power = P
    for _ in range(3):
        value = sum(d*a*a/e for d, row in zip(deg, power) for e, a in zip(deg, row))
        square = matmul(power, power)
        assert value == sum(r[i] for i, r in enumerate(square))
        power = matmul(power, P)
        stats["rational walk tests"] += 1


def signs(u):
    return 2*int(u)-1


def audit(n, T):
    R = range(n)
    pairs = list(product(R, repeat=2))
    F = {(x, b): c for x, b, c in T}
    G = {(x, c): b for x, b, c in T}
    H = {(b, c): x for x, b, c in T}
    f = {j: signs(j in F) for j in pairs}
    g = {j: signs(j in G) for j in pairs}
    h = {j: signs(j in H) for j in pairs}
    m = Counter()
    for a, j, t in product(R, repeat=3):
        if (j,t) in H and (a,t) in G and (a,j) in F and H[j,t] != a:
            m[H[j,t], G[a,t], F[a,j]] += 1
    alt = Counter()
    for (a,b,t), (i,j,t2) in product(T, repeat=2):
        if t2 == t and i != a and (a,j) in F:
            alt[i,b,F[a,j]] += 1
    assert m == alt
    tables_y, tables_z = defaultdict(Counter), defaultdict(Counter)
    for (i, b, v), k in m.items():
        tables_y[i,v][b] += k
        tables_z[i,b][v] += k
    for rows in (tables_y, tables_z):
        assert all(sum(row.values()) <= n for row in rows.values())
    Y = sum(sum(a*f[x,u] for u, a in row.items())**2
            for row in tables_y.values() for x in R)
    Z = sum(sum(a*g[x,v] for v, a in row.items())**2
            for row in tables_z.values() for x in R)
    HV = sum(sum(a*h[u,v] for v, a in row.items())**2
             for row in tables_z.values() for u in R)
    HU = sum(sum(a*h[u,v] for u, a in row.items())**2
             for row in tables_y.values() for v in R)
    lin = [0]*6
    theta, hit, total = 0, 0, 0
    mass = Counter()
    for x,b,c in T:
        for i in R:
            for u, a in tables_y[i,c].items():
                for v, r in tables_z[i,b].items():
                    A,B,C = f[x,u],g[x,v],h[u,v]
                    total += a*r
                    mass[x,u,v] += a*r
                    theta += (A*B*C == 1)*a*r
                    hit += (A == B == C == 1)*a*r
                    for j, t in enumerate((A,B,C,A*B,A*C,B*C)):
                        lin[j] += a*r*t
    assert 8*hit == sum(lin)+2*theta
    assert all(v*v <= n**5*b for v, b in zip(lin,(Y,Z,min(HV,HU),min(Y,Z),HV,HU)))
    gram = Counter()
    for (i,b,v), a in m.items():
        for j in R:
            gram[i,j] += a*m[j,b,v]
    assert sum(t*t for t in mass.values()) <= n*sum(t*t for t in gram.values())
    stats["crossed assignments"] += total
    stats["positive parity"] += theta
    stats["three owners"] += hit

    for (i,b), row in tables_z.items():
        if not row:
            continue
        L = [c for c in R if g[i,c] == -1 and h[b,c] == 1]
        if not L:
            continue
        W = [[m[i,u,c] for c in L] for u in R]
        walk(W)
        for v1,v2 in product(row, repeat=2):
            rows = {u:h[u,v1]*h[u,v2] for u in R}
            cols = {c:g[H[b,c],v1]*g[H[b,c],v2] for c in L}
            err = crossing = 0
            for j,c in enumerate(L):
                x = H[b,c]
                for u in R:
                    w = W[u][j]
                    crossing += w*(rows[u] != cols[c])
                    err += w*sum(f[x,u]*g[x,v]*h[u,v] == 1 for v in (v1,v2))
            assert crossing <= err
            stats["quotient tests"] += 1
            stats["nonzero crossing"] += int(crossing > 0)
    stats["orientations"] += 1


if __name__ == "__main__":
    pattern()
    for n, T in tables():
        for i in range(3):
            audit(n, [e[i:]+e[:i] for e in T])
        stats["tables"] += 1
    print(sorted(stats.items()))
