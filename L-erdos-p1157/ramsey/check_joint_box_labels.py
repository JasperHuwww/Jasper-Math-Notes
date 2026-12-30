"""Finite audit of joint-box-labels.md. No asymptotic inference."""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from random import Random
from math import comb as len_combinations
from check_synchronized_boxes import box, paired, norm

rng = Random(1157237)
count = Counter()


def profiles(E):
    result = {}
    data = paired(E)
    for a in data[0]:
        table = {}
        for (r, c), s in box(data, a).items():
            if (r[0], c[1]) in E:
                table[r, c] = s, E[r[0], c[1]]
        result[a] = table
    return result


def invert(f):
    g = {b: a for a, b in f.items()}
    assert len(g) == len(f)
    return g


def composition(left, right):
    g = invert(right)
    return {i: g[j] for i, j in left.items() if j in g}


def verify_grid(E, P, n):
    recoveries = Counter()
    for a, table in P.items():
        by_pair = defaultdict(list)
        for pos, labels in table.items():
            by_pair[labels].append(pos)
        for (s, e), positions in by_pair.items():
            for ((x, p), (u, z)), ((y, q), (t, v)) in permutations(positions, 2):
                if ((x, p), (t, v)) not in table:
                    continue
                if len({x, p, y, q}) != 4 or len({u, z, t, v}) != 4:
                    continue
                b, d = table[(x, p), (t, v)]
                assert len({s, e, b, d}) == 4
                A = [(p, s, z), (x, b, t), (y, e, v)]
                B = [(p, b, v), (x, e, z), (y, s, t)]
                add = [(x, d, v), (x, s, u), (q, s, v)]
                assert all(E[i, k] == j for i, j, k in A+B+add)
                for i, j in permutations(range(6), 2):
                    assert sum(m == t for m, t in zip((A+B)[i], (A+B)[j])) == ((i < 3) != (j < 3))
                for j in range(4):
                    assert sum(len(set(part)) for part in zip(*(A+B+add[:j]))) == 9+j
                recoveries[tuple(A+B)] += 1
    assert max(recoveries.values(), default=0) <= n*n
    count["aligned_triangles"] += sum(recoveries.values())
    count["grids"] += len(recoveries)


def families(P, A):
    # Compress equal restrictions with their exact multiplicities.
    family = Counter()
    for a, table in P.items():
        buckets = Counter(table.values())
        h = {}
        for s, e in sorted(buckets, key=lambda x: -buckets[x]):
            if s not in h and e not in h.values():
                h[s] = e
        T = []
        for ((x, p), (u, v)), (s, e) in table.items():
            if h.get(s) == e and (x, u) in A:
                T.append((x, s, u, p, e, v))
        if T:
            family[tuple(sorted(T))] += 1
    for T, m in family.items():
        maps = [{v[i]: v[i+3] for v in T} for i in range(3)]
        f, h, g = maps
        assert all((f[x], h[s], g[u]) == (p, e, v) for x, s, u, p, e, v in T)
        yield m, T, f, h, g


def separate_returns(E):
    # Use two column orderings of the S3 table on an abstract split box.
    H = range(6)
    T = {(x,u): (E[x,u], E[x,(u+1)%6]) for x,u in product(H,repeat=2)}
    # Any two Latin labellings give a partial Latin square in the three quadrants.
    U = {}
    for (x,u), (s,e) in T.items():
        U[x,u] = U[x+6,u+6] = s
        U[x,u+6] = e+6
    assert len({(x,s) for (x,u),s in U.items()}) == len(U)
    assert len({(u,s) for (x,u),s in U.items()}) == len(U)
    for x,y in permutations(H,2):
        for u in H:
            s,e = T[x,u]
            v, = [v for v in H if T[y,v][0] == s]
            w, = [w for w in H if T[y,w][1] == e]
            if v == w:
                continue
            assert len({u,v,w}) == 3
            p,q,z,V,W = x+6,y+6,u+6,v+6,w+6
            A = [(x,v),(x,w),(x,z),(y,v),(y,w),(y,W),(p,z),(p,V),(p,W),(q,V),(q,W)]
            for j in range(4):
                cells = A+[(x,u),(x,V),(x,W)][:j]
                assert len(set(cells)) == 11+j
                span = len({i for i,k in cells})+len({k for i,k in cells})+len({U[c] for c in cells})
                assert span <= 14+j
                count["separate_tests"] += 1
    assert count["separate_tests"] > 0


def directed(E, n):
    base = range(n)
    T = {(s,u): r for (r,u),s in E.items()}
    P = {(r,s): u for (r,u),s in E.items()}
    indices = defaultdict(set)
    load = defaultdict(set)
    for t,v in permutations(base, 2):
        arcs = {}
        for x,y in product(base, repeat=2):
            b = E.get((x,t))
            p = T.get((b,v))
            s, e = E.get((y,t)), E.get((y,v))
            z = P.get((x,e))
            if None in (p,s,e,z) or z != P.get((p,s)):
                continue
            arcs[x,y] = x,p,s,e
            count["arcs"] += 1
        triples = 0
        for (x,y), a in arcs.items():
            _,p,s,e = a
            for r in base:
                if (x,r) not in arcs or (r,y) not in arcs:
                    continue
                l = E[r,t]
                assert P[p,E[x,t]] == v
                assert E[T[s,P[r,e]],v] == l and E[x,P[p,l]] == E[r,v]
                assert T[s,t] == y and r not in indices[a,t]
                indices[a,t].add(r)
                load[t,v].add(a)
                count["transitive"] += 1
                triples += len({x,r,y}) == 3
        d = sum((x,t) in E for x in base)
        a0 = sum(x != y for x,y in arcs)
        assert 4*a0*a0 <= 2*d*(a0*d+triples)
        assert 4*n*triples >= max(2*a0-d*d,0)**2
        count["threshold_tests"] += 1
        # The d=1 test, enumerating ordered walks including repeated positions.
        for (x,r), left in arcs.items():
            for y in base:
                if (r,y) not in arcs:
                    continue
                right = arcs[r,y]
                for i,j in arcs:
                    if (x,j) not in arcs or (i,y) not in arcs:
                        continue
                    walk = (left[:2], arcs[x,j][2:], arcs[i,j][:2], right[2:])
                    assert (walk[0][0],T[walk[1][0],t],walk[2][0],T[walk[3][0],t]) == (x,j,i,y)
                    count["walks"] += 1
    assert len({a for a,t in indices}) <= n**3
    assert all(len(L) <= n**2 for L in load.values())


def transport(E, T, f, h, g):
    local = {(x,u): s for x,s,u,p,e,v in T}
    inverse = {(x,s): u for x,s,u,p,e,v in T}
    for t,v in g.items():
        if t == v:
            continue
        rows = [x for x in f if (x,t) in local]
        arcs = {(x,y) for x,y in permutations(rows, 2) if (x,local[y,t]) in inverse}
        for x,y in arcs:
            b = local[x,t]
            s = local[y,t]
            u = inverse[x,s]
            assert E[f[x],v] == b and E[y,v] == h[s]
            assert E[f[x],g[u]] == s and E[x,g[u]] == h[s]
            count["transferred_arcs"] += 1
        count["transferred_triangles"] += sum(
            (x,r) in arcs and (r,y) in arcs and (x,y) in arcs
            for x,r,y in permutations(rows, 3))
    # Rotate the source among all three cells of (9).
    for x,s,u,p,e,v in T:
        assert E[p,v] == s and E[x,v] == e and E[x,u] == s
        assert invert(f)[p] == x and invert(g)[v] == u and invert(h)[e] == s
        count["axes"] += 3


def verify(E, A, n, group=None, deep=True):
    assert A.items() <= E.items()
    P = profiles(E)
    Q = profiles(A)
    m = {a: Counter(T.values()) for a, T in Q.items()}
    assert sum(sum(c*c for c in M.values()) for M in m.values()) <= n*norm(A)
    if group:
        H, mul, inv = group
        for ((x, p), _), T in P.items():
            g = mul(p, inv(x))
            C = {mul(mul(inv(y), g), y) for y in H}
            assert len(T) == n*n
            assert set(Counter(T.values()).values()) == {n//len(C)}
            assert all(mul(inv(y), mul(g, y)) == mul(e, inv(s))
                       for ((y, _), _), (s, e) in T.items())
            count["group_anchors"] += 1
    verify_grid(E, P, n)
    directed(E, n)
    F = list(families(P, A))
    load = Counter()
    for m0, T, f, h, g in F:
        transport(E, T, f, h, g)
        for i in g.items():
            load[i] += m0
        for x, s, u, p, e, v in T:
            assert A[x, u] == E[p, v] == s and E[x, v] == e
            assert f[x] == p and g[u] == v and h[s] == e
    assert max(load.values(), default=0) <= n*n
    count["systems"] += 1
    if not deep:
        return
    anchors = Counter()
    records = Counter()
    aggregated = 0
    for (ma, T, f, h, g), (mb, S, f1, h1, g1) in product(F, repeat=2):
        X, Y, Z = composition(f, f1), composition(h, h1), composition(g, g1)
        # Compare separate row and label coverage with the composite maps.
        rows = {(x, v) for x, s, u, p, e, v in S}
        labels = {(s, v) for x, s, u, p, e, v in S}
        first = {(x, u): s for x, s, u, p, e, v in T if (x, v) in rows and (s, v) in labels}
        second = {(x, u): s for x, s, u, p, e, v in T
                  if x in X and s in Y and u in Z and s in h1 and x in f1
                  and (X[x], s, Z[u], p, h1[s], v) in S and (x, Y[s], Z[u], f1[x], e, v) in S}
        assert first == second
        count["pair_checks"] += ma*mb
        count["composites"] += ma*mb*len(first)
        for (x0, u0), s0 in first.items():
            a = ((x0, X[x0]), (u0, Z[u0]))
            assert a in Q
            anchors[a] += ma*mb
            per_class = Counter()
            for (x, u), s in first.items():
                if (x0, u) not in first or (x, u0) not in first:
                    continue
                key = (x, X[x]), (u, Z[u])
                assert Q[a][key] == (s, Y[s])
                records[a, key] += ma*mb
                per_class[s, Y[s]] += 1
            assert len(per_class) <= n and all(r <= m[a][key] for key, r in per_class.items())
            aggregated += ma*mb*sum(per_class.values())
    assert max(anchors.values(), default=0) <= n**5
    assert max(records.values(), default=0) <= n**5
    assert sum(records.values()) == aggregated
    for j in range(1, n+1):
        small = sum(r for (a, edge), r in records.items() if m[a][Q[a][edge]] < j)
        assert small <= (j-1)*n**9
        assert aggregated-small <= n**5*sum(c for M in m.values() for c in M.values() if c >= j)
    count["reboxed"] += aggregated


def classify(E, H, mul, inv):
    n = len(H)
    commute = sum(mul(a,b) == mul(b,a) for a,b in product(H, repeat=2))
    square = Counter(mul(x,x) for x in H)
    Q = sum(s*s for s in square.values())
    i = square[0]
    assert i*i <= Q <= commute
    inter = sum(E[x,t] == E[p,z] and E[x,z] == E[p,t] for x,p in combinations(H,2)
                for t,z in combinations(H,2))
    assert inter*4 == n*n*(i-1)
    cells = [(x,s,u) for (x,u),s in E.items()]
    masks = [(1 << x) | (1 << (n+s)) | (1 << (2*n+u)) for x,s,u in cells]
    weight = [bin(j).count("1") for j in range(1 << (3*n))]
    K = P = other = 0
    for a,b,c,d,e,f in combinations(masks,6):
        w = a|b|c|d|e|f
        if weight[w] > 9:
            continue
        F = (a,b,c,d,e,f)
        if weight[w] == 9 and (a^b^c^d^e^f) == 0:
            # Eighteen incidences on nine vertices, each multiplicity even.
            if any(x & y and y & z and z & x for x,y,z in combinations(F,3)):
                P += 1
            else:
                K += 1
        else:
            assert any(weight[w0|w1|w2|w3|w4] == 8 for w0,w1,w2,w3,w4 in combinations(F,5))
            other += 1
    assert 6*K == n*n*(commute-n-2*(n-1))
    assert 2*P == n*n*(Q-n-2*(i-1))
    print("order, commuting pairs, I, K, P, other", n,commute,inter,K,P,other)
    count["six_sets_examined"] += len_combinations(n*n, 6)


def glue():
    # A concrete family in Z/43Z. Fix (p,s,z),(p,b,v) of (4).
    n = 43
    p, s, b = 0, 0, 1
    z, v = s, b
    old = {(p, z), (p, v)}
    pool = []
    for x in range(n):
        t = (x+b) % n
        y = (t-s) % n
        e = (z-x) % n
        u = (x+s) % n
        q = (v-s) % n
        d = (v-x) % n
        if not (len({x,p,y,q}) == len({t,z,v,u}) == len({s,e,b,d}) == 4):
            continue
        assert (v-y) % n == e
        pool.append(({(x,t),(x,z),(y,t),(y,v)}, [(x,v),(x,u),(q,v)]))
    def vertices(A):
        return {v for x,u in A for v in ((0,x),(1,(u-x) % n),(2,u))}
    for j in range(4):
        H = old | set(pool[0][1][:j]) | pool[0][0]
        for K, _ in pool[1:]:
            if len(vertices(K) - vertices(H)) == 4:
                H |= K
            assert len(vertices(H)) == len(H)+3
            count["glue_checks"] += 1
        assert len(H) >= 30


if __name__ == "__main__":
    for n in range(2, 8):
        H = list(range(n))
        E = {(x,u): (u-x) % n for x,u in product(H, repeat=2)}
        verify(E, E, n, (H, lambda x,y: (x+y) % n, lambda x: (-x) % n))
        if n <= 6:
            classify(E, H, lambda x,y: (x+y)%n, lambda x: (-x)%n)
        for _ in range(6):
            W = {k: v for k,v in E.items() if rng.random() < 0.79}
            A = {k: v for k,v in W.items() if rng.random() < 0.65}
            verify(W, A, n, deep=n<=5)
    H = list(range(6))
    group = list(permutations(range(3)))
    mul = lambda x, y: group.index(tuple(group[x][i] for i in group[y]))
    inv = lambda x: group.index(tuple(group[x].index(i) for i in range(3)))
    E = {(x,u): mul(inv(x), u) for x,u in product(H, repeat=2)}
    verify(E, E, 6, (H, mul, inv))
    classify(E, H, mul, inv)
    separate_returns(E)
    glue()
    print(dict(count))
