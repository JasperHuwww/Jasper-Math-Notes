"""Exhaustive small incidence projections and independent slope checks."""
from collections import Counter
from itertools import combinations, product
from functools import lru_cache

stats = Counter()


@lru_cache(None)
def parts(n):
    if n == 1:
        return [(0,)]
    return [w+(a,) for w in parts(n-1) for a in range(max(w)+2)]


def linear(S):
    return all(len({(e[i], e[j]) for e in S}) == len(S)
               for i, j in combinations(range(3), 2))


def span(S):
    return sum(len(set(z)) for z in zip(*S))


def intercalate(S):
    return any(span(F) == 6 for F in combinations(S, 4))


def is_grid(S):
    def hit(e, f):
        return any(x == y for x, y in zip(e, f))
    if span(S) != 9:
        return False
    neigh = {f for f in S if hit(S[0], f) and f != S[0]}
    return len(neigh) == 3 and all(hit(e, f) == ((e in neigh) != (f in neigh))
                                   for e, f in combinations(S, 2))


def rank5(M):
    M = [list(r) for r in M]
    if not M:
        return 0
    j, k = len(M[0]), 0
    for i in range(j):
        a = next((h for h in range(k, len(M)) if M[h][i] % 5), None)
        if a is None:
            continue
        M[k], M[a] = M[a], M[k]
        for b in range(k+1, len(M)):
            z = M[b][i]*pow(M[k][i], -1, 5)
            M[b] = [(x-z*y) % 5 for x, y in zip(M[b], M[k])]
        k += 1
    return k


def check_projection(S, maps, grid):
    P = [tuple(f[x] for f, x in zip(maps, e)) for e in S]
    F = sorted(set(P))
    if not linear(F):
        return
    groups = {f: [i for i in range(6) if P[i] == f] for f in F}
    if any(intercalate([S[i] for i in idx]) for idx in groups.values()):
        return
    s = len(F)
    stats["support "+str(s)] += 1
    assert s in (1, 3, 4, 6)
    if grid:
        stats["grid projections"] += 1
        assert s in (1, 3, 6)
        if s == 6:
            assert is_grid(F)
    if s == 3:
        assert span(F) == 6 and all(len(v) == 2 for v in groups.values())
        for i in range(3):
            c = Counter(e[i] for e in F)
            for x, d in c.items():
                a = {e[i] for e, p in zip(S, P) if p[i] == x}
                assert len(a) == d
        return
    if s == 6:
        return
    V = sorted({(i, v) for e in S for i, v in enumerate(e)})
    M = [[int(e[i] == v) for i, v in V] for e in S]
    if s == 1:
        assert rank5(M) >= 5
    else:
        assert s == 4 and span(F) == 6
        D = [[x-y for x, y in zip(M[i], M[J[0]])] for J in groups.values() for i in J[1:]]
        assert rank5(D) == 2


def templates():
    for a, b, c in ((2, 3, 3), (2, 3, 4), (3, 3, 3)):
        for cells in combinations(product(range(a), range(b)), 6):
            if span(cells) != a+b:
                continue
            for z in parts(6):
                if max(z)+1 != c:
                    continue
                S = [(x, y, w) for (x, y), w in zip(cells, z)]
                if not linear(S):
                    continue
                stats["templates"] += 1
                grid = is_grid(S)
                for maps in product(parts(a), parts(b), parts(c)):
                    check_projection(S, maps, grid)


def slopes():
    for p in (5, 7, 11):
        for a, b, c in product(range(1, p), repeat=3):
            # x + a*y, y + b*z, x + c*c*z, with either matching allowed.
            def link(dx, dy, r):
                return any((dx+s*r*dy) % p == 0 for s in (1, -1))
            possible = any(link(x, y, a) and link(y, 1, b) and link(x, 1, c*c)
                           for x, y in product(range(1, p), repeat=2))
            assert possible == (a*b % p in (c*c % p, -c*c % p))
            stats["slope triples"] += 1
    for j in range(1, 11):
        D = {sum(x*3**i for i, x in enumerate(w)) for w in product(range(2), repeat=j)}
        for x, y in combinations(D, 2):
            assert (x+y) % 2 or (x+y)//2 not in D
            stats["digit pairs"] += 1


if __name__ == "__main__":
    templates()
    slopes()
    print(dict(stats))


def grids(A):
    rows = sorted({i for i, j in A})
    inv = {(x, z): y for (x, y), z in A.items()}
    cols = {x: {y for i, y in A if i == x} for x in rows}
    assert len(inv) == len(A) == len({(y, z) for (x, y), z in A.items()})
    count = 0
    for a, b, c in combinations(rows, 3):
        for u in cols[a].intersection(cols[b]):
            v = inv.get((c, A[a, u]))
            if (b, v) not in A:
                continue
            w = inv.get((a, A[b, v]))
            if (c, w) in A and A[c, w] == A[b, u]:
                assert len({u, v, w}) == 3
                count += 1
    return count


def crossings(A):
    out = []
    for i, j, k in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
        F = {((x, y, z)[i], (x, y, z)[j]): (x, y, z)[k] for (x, y), z in A.items()}
        M = {}
        for (x, y), z in F.items():
            M.setdefault(z, []).append((x, y))
        out.append(sum((a, v) in F and (b, u) in F
                       for L in M.values() for a, u in L for b, v in L))
    return out


def balanced(m, l):
    A = {(x, (x+a) % m): x*a % m for x in range(1, m) for a in range(x, m)}
    assert len(A) == m*(m-1)//2 and grids(A) == 0
    triangles = [(e, f, h) for e in A for f in A for h in A
                 if e[1] == f[1] and e[0] == h[0] and A[f] == A[h] and f != h]
    r = {}
    for u in sorted(A, key=lambda a: -sum(a in T for T in triangles)):
        for t in range(1, l):
            r[u] = t
            if all((r[e]*r[f]) % l not in (r[h]**2 % l, -r[h]**2 % l)
                   for e, f, h in triangles if e in r and f in r and h in r):
                break
        else:
            raise AssertionError((m, l, u))

    def lifted(R, shift):
        out = {}
        for e, z in A.items():
            b = (e[0]**2+e[1])*shift % l
            a = R[e]
            for i, j in product(range(l), repeat=2):
                k = ((b-i-a*j)*pow(a, -2, l)) % l
                out[e[0]*l+i, e[1]*l+j] = z*l+k
        return out

    add = lifted(dict.fromkeys(A, 1), 0)
    K0 = grids(add)
    assert crossings(add) == [v*l**3 for v in crossings(A)]
    expected = m*(m-1)*l*l*(l-1)*(l-2)//12
    for j in (0, 1, 3):
        new = lifted(r, j)
        assert grids(new) == expected
        assert crossings(new) == crossings(add)
    assert K0 == expected + len(triangles)*l**3*(l-1)//2
    if triangles:
        assert K0 > expected
    print("base, fibre, triangles, original, changed", m, l, len(triangles), K0, expected)


if __name__ == "__main__":
    for m, l in ((5, 5), (7, 11), (11, 17)):
        balanced(m, l)
