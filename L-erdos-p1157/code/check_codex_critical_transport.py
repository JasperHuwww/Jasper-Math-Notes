"""Exact finite checks for sparse-angles and critical-transport. No limit claims."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product, permutations
from random import Random

rng = Random(501349)
stats = Counter()


def avg(values):
    seq = list(values)
    return sum(seq, Q(0))/len(seq)


def model(A, I, J, label):
    classes = {l: [x for x in I if label[x] == l] for l in set(label)}
    A0 = {(x, y): avg(A[u, y] for u in classes[label[x]]) for x in I for y in J}
    norm = max(sum(max(0, sign*sum(A[x, y]-A0[x, y] for x in I if mask >> x & 1))
                   for y in J) for mask, sign in product(range(1 << len(I)), [-1, 1]))
    return A0, norm/(len(I)*len(J)), avg(max(0, v) for v in A0.values())


def inspect(sizes, E):
    a, b, c = sizes
    X, Y, Z = map(range, sizes)
    yz = {(y, z): x for x, y, z in E}
    xz = {(x, z): y for x, y, z in E}
    xy = {(x, y): z for x, y, z in E}
    assert len(yz) == len(xz) == len(xy) == len(E)
    f = {(x, y): 2*((x, y) in xy)-1 for x in X for y in Y}
    g = {(x, z): 2*((x, z) in xz)-1 for x in X for z in Z}
    l = [rng.randrange(1+rng.randrange(3)) for x in X]
    L = sorted(set(l))
    K = len(L)
    f0, cf, pf = model(f, X, Y, l)
    g0, cg, pg = model(g, X, Z, l)

    def ker(I):
        pairs = {(i, j): rng.randrange(2) for i in I for j in I if i < j}
        mu = Q(2*sum(pairs.values()), len(I)**2)
        return {(i, j): pairs.get((min(i, j), max(i, j)), 0)-mu for i in I for j in I}

    U, V, W = map(ker, (X, Y, Z))
    # Row projection (6) and class tests (1).
    proj = {(i, u): avg(U[x, u] for x in X if l[x] == i) for i in L for u in X}
    assert sum(U[x, u]*proj[l[x], u] for x in X for u in X) == sum(
        proj[l[x], u]**2 for x in X for u in X)
    assert sum(abs(proj[l[x], u]) for x in X for u in X) == sum(
        abs(sum(U[x, u] for x in X if l[x] == i)) for i in L for u in X)
    stats["row projections"] += 1

    pairs = [(x, y, u, v, z) for x, y, z in E for u in X if (u, z) in xz
             for v in [xz[u, z]]]
    for mode in range(3):
        data = {(j, u): rng.randrange(3) for j in L for u in X}
        D = {(x, u): Q(data[l[x], u], 2) for x in X for u in X}
        if mode == 1:
            D = {(x, u): D[u, x] for x in X for u in X}
        if mode == 2:
            D = {(x, u): Q(1) for x in X for u in X}

        def lin(d):
            left = sum(d[x, u]*f[x, v] for x, y, u, v, z in pairs)
            right = sum(d[x, u]*f[x, v]*(1+g[x, z]) for (v, z), u in yz.items() for x in X)
            assert 2*left == right
            return left

        B = sum(D[x, u] for x, y, u, v, z in pairs if f[x, v] == f[u, y] == -1)
        P = sum(D[x, u] for x, y, u, v, z in pairs if f[x, v] == f[u, y] == 1)
        assert 2*(P-B) == lin(D)+lin({(x, u): D[u, x] for x in X for u in X})
        # The masks in this script use [0,1] factors. A signed factor
        # on one side of a rectangle costs at most twice the cut norm.
        load = avg((D[x, u]+D[u, x])*(-f[x, v]) for x in X for u in X for v in Y)
        error = Q(b, 2*a)*(pf+pg+2*K*(cf+cg)) + Q(b, 4*c)*(2*pf+4*cf)
        assert Q(B-P, a*a*c) <= Q(b, 8*c)*load+error
        stats["two-pivot bounds"] += 1

    # Test (10) with the actual term lost on changing G to half.
    aa = {(i, x): avg(U[x, u]*(l[u] == i) for u in X) for i in L for x in X}
    M = {(i, v, z): 2*avg(V[y, v]*((y, z) in yz and l[yz[y, z]] == i) for y in Y)
         for i in L for v in Y for z in Z}
    N = {(i, v, z): 2*avg(W[z, w]*((v, w) in yz and l[yz[v, w]] == i) for w in Z)
         for i in L for v in Y for z in Z}
    for x, y, z in E:
        for i in L:
            raw = Q(2, a)*sum(U[x, u]+V[y, xz[u, z]] for u in X if l[u] == i and (u, z) in xz)
            err = avg(g[u, z]*U[x, u]*(l[u] == i) for u in X)
            assert raw-err == aa[i, x]+Q(b, a)*M[i, y, z]
            stats["one-cell identities"] += 1
    # (11), including the correction in each of the two removals.
    test = {key: 1 if M[key]+N[key] > 0 else -1 for key in M}
    raw1 = raw2 = err1 = err2 = Q(0)
    for x, y, z in E:
        for v in Y:
            t = test[l[x], v, z]
            raw1 += 4*((x, v) in xy)*V[y, v]*t
            err1 += 2*f[x, v]*V[y, v]*t
    for x, v, w in E:
        for z in Z:
            t = test[l[x], v, z]
            raw2 += 4*((x, z) in xz)*W[z, w]*t
            err2 += 2*g[x, z]*W[z, w]*t
    raw = 4*sum((V[y, v]+W[z, xy[x, v]])*test[l[x], v, z]
                for x, y, z in E for v in Y if (x, v) in xy)
    assert raw == raw1+raw2
    assert (raw1-err1)/(a*b*b) == Q(c, a*b*c)*sum(M[k]*test[k] for k in M)
    assert (raw2-err2)/(a*b*b) == Q(c*c, b*a*b*c)*sum(N[k]*test[k] for k in N)
    stats["pivot changes"] += 1

    # Cubic skew cancellation. The matrix need not itself be skew.
    h = {(x, y): Q(rng.randrange(-4, 5), 4) for x in X for y in Y}
    for x, y, z in E:
        total = err = Q(0)
        for r, u in product(X, repeat=2):
            if (r, z) not in xz or (u, z) not in xz:
                continue
            v, w = xz[r, z], xz[u, z]
            total += h[x, v]*h[u, v]*h[u, y]
            err += abs(h[x, v]+h[r, y])+abs(h[u, v]+h[r, w])+abs(h[u, y]+h[x, w])
            stats["three-slot products"] += 1
        assert 2*abs(total) <= err
        assert total == sum(h[x, v]*h[u, v]*h[u, y] for u in X for v in Y
                            if (u, z) in xz and (v, z) in yz)
    stats["tables"] += 1


for a, b, c in ((2, 3, 5), (3, 3, 3), (3, 5, 6), (4, 4, 6), (5, 5, 5)):
    for rep in range(6):
        candidates = list(product(range(a), range(b), range(c)))
        rng.shuffle(candidates)
        edges = []
        for e in candidates:
            if all(sum(u == v for u, v in zip(e, other)) < 2 for other in edges):
                edges.append(e)
        if rep % 2:
            edges = [e for e in edges if rng.randrange(3)]
        for p in permutations(range(3)):
            inspect([ (a, b, c)[i] for i in p ], [tuple(e[i] for i in p) for e in edges])
print(dict(stats))
