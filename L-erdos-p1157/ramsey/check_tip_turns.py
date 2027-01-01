"""Exact reflection, charged target and partially defined response checks."""
from collections import Counter, defaultdict
from itertools import combinations, product
from fractions import Fraction as Q

from check_shared_pin import tables, raw
from check_prism_pages import norm2, rational_rank

stats = Counter()


def pattern():
    edges = [('i','j','t'),('r','b','t'),('r','j','v'),
             ('x','b','c'),('x','l','v'),
             ('i','l','w'),('i','p','c'),('a','l','c')]
    target = ('i','l','c')
    names = sorted(set(sum(edges, ())))
    assert len(names) == 12
    assert all(len(set(e) & set(f)) <= 1 for e, f in combinations(edges, 2))
    masks = [sum(1 << names.index(x) for x in e) for e in edges+[target]]
    sums = [0]
    for x in masks[:-1]:
        sums.extend([y ^ x for y in sums])
    assert [i for i, t in enumerate(sums) if t == masks[-1]] == [31]
    assert rational_rank(edges, names) == 8
    assert rational_rank(edges+[target], names) == 9
    stats["template masks"] += len(sums)


def centered(n, records, F, G):
    """Check the exact errors before any asymptotic mask replacements."""
    R = range(n)
    for i, row in records.items():
        cnt1, cnt2 = Counter(), Counter()
        for (b,v), wt in row.items():
            cnt1[b] += wt
            cnt2[v] += wt
        for x in R:
            A = {b: int((x,b) in F) for b in cnt1}
            C = {v: int((x,v) in G) for v in cnt2}
            U = {b: A[b]*(2*int((i,F.get((x,b))) in G)-1) for b in cnt1}
            V = {v: C[v]*(1-2*int((i,G.get((x,v))) in F)) for v in cnt2}
            for h in (1, 2):
                def cells(count, signs):
                    points, sm = Counter(), Counter()
                    for y,k in count.items():
                        points[y%h] += k
                        sm[y%h] += k*signs[y]
                    return {y: Q(sm[y%h],points[y%h]) for y in count}

                p, q = cells(cnt1,U), cells(cnt2,V)
                def residual(ct, mask, signs, mean):
                    out = {y: signs[y]-2*mask[y]*mean[y] for y in ct}
                    assert sum(k*out[y]**2 for y,k in ct.items()) == sum(
                        k*(mask[y]-2*mean[y]**2+2*(2*mask[y]-1)*mean[y]**2)
                        for y,k in ct.items())
                    return out

                u = residual(cnt1,A,U,p)
                v0 = residual(cnt2,C,V,q)
                s, t = Q(0), Q(0)
                for (b,v), weight in row.items():
                    s += weight*u[b]*v0[v]
                    corr = U[b]*V[v] - U[b]*q[v] - p[b]*V[v] + p[b]*q[v]
                    err = ((1-2*C[v])*U[b]*q[v] + (1-2*A[b])*p[b]*V[v]
                           + (4*A[b]*C[v]-1)*p[b]*q[v])
                    t += weight*(corr+err)
                assert s == t
                stats["centering tests"] += 1


def audit(n, T):
    R = range(n)
    F = {(x,b): c for x,b,c in T}
    G = {(x,c): b for x,b,c in T}
    H = {(b,c): x for x,b,c in T}
    V = defaultdict(Counter)
    labels = defaultdict(list)
    for x,b,c in T:
        for x1,l,v in T:
            if x1 == x:
                V[b,v][l,c] += 1
                labels[b,v].append((x,l,c))
    squared = Counter()
    for p,row in V.items():
        for q,a in row.items():
            assert V[q][p] == a == 1
            for z,d in V[q].items():
                squared[p,z] += a*d
    pages, _ = raw([(j,u,x) for x,j,u in T])
    cubes = sum(norm2(count) for count in pages.values())
    assert norm2(squared) <= cubes
    stats["strict grid"] += int(norm2(squared) < cubes)
    m, alt = Counter(), Counter()
    rec = defaultdict(Counter)
    triples = []
    left, right = set(), set()
    for r,j,t in product(R,repeat=3):
        if (j,t) not in H or (r,t) not in G or (r,j) not in F or H[j,t] == r:
            continue
        i, b, v = H[j,t], G[r,t], F[r,j]
        m[i,b,v] += 1
        rec[i][b,v] += 1
        triples.append((i,j,t,r,b,v))
        assert (i,b,r) not in left and (i,v,r) not in right
        left.add((i,b,r))
        right.add((i,v,r))
        assert (i,F[r,b]) in G and (i,G[r,v]) in F
    for i,j,t in T:
        for (b,v),a in V[j,t].items():
            alt[i,b,v] += a
    assert alt == m + Counter(T)
    W, from_m = Counter(), Counter()
    for (i,b,v),k in m.items():
        for (l,c),a in V[b,v].items():
            from_m[i,l,c] += k*a
    hits = inj = 0
    collisions = set()
    for i,j,t,r,b,v in triples:
        for x,l,c in labels[b,v]:
            W[i,l,c] += 1
            if (i,l) not in F or (i,c) not in G or (l,c) not in H:
                continue
            hits += 1
            if H[l,c] == i or (i,b) in F or (i,v) in G or (b,v) in H:
                continue
            if x in (r,i) or l in (j,b) or c in (t,v):
                continue
            a, p, w = H[l,c], G[i,c], F[i,l]
            if a == r:
                assert (a,l,c,x,b,v) not in collisions
                collisions.add((a,l,c,x,b,v))
                continue
            assert len({i,r,x,a}) == len({j,b,l,p}) == len({t,v,c,w}) == 4
            inj += 1
    assert W == from_m
    assert norm2(W) <= min(n**2*norm2(m), n*cubes)
    actual = sum(W[q] for q in T)
    assert actual == norm2(m) + sum(m[q] for q in T) <= hits
    for a in range(3):
        lines = Counter()
        for q,k in W.items():
            lines[q[:a]+q[a+1:]] += k
        assert max(lines.values(),default=0) <= n*n
    centered(n,rec,F,G)
    stats["records"] += sum(W.values())
    stats["pins"] += len(triples)
    stats["returns"] += actual
    stats["missing hits"] += hits-actual
    stats["retained injective"] += inj
    stats["pivot collisions"] += len(collisions)
    stats["orientations"] += 1


if __name__ == "__main__":
    pattern()
    for n,T in tables():
        for i in range(3):
            audit(n,[a[i:]+a[:i] for a in T])
        stats["tables"] += 1
    # Embed the actual finite pattern, then vary its ambient table.
    base = [(0,0,0),(1,1,0),(1,0,1),(2,1,2),(2,2,1),
            (0,2,3),(0,3,2),(3,2,2)]
    for e in product(range(4),repeat=3):
        if all(sum(a == b for a,b in zip(e,f)) < 2 for f in base):
            audit(4,base+[e])
    audit(4,base)
    assert stats['retained injective'] > 0
    print(sorted(stats.items()))
