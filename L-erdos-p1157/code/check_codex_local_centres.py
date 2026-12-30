"""Finite accounting checks for local-centres.md. No asymptotic inference."""
from collections import Counter, defaultdict
from itertools import product, permutations
from random import Random

from check_codex_centre import triangles
from check_codex_pivots import partial_latin


def sg(test):
    return 2*int(test)-1


def trial(n, edges, rng, stats, large=False):
    arcs, xy, xz, yz = triangles(n, edges)
    v = range(n)
    S, C, D = ({i for i in v if rng.randrange(4)} for _ in range(3))
    if large:
        S, C, D = (set(v), set(v), set(v))
    M = Counter(rec[:3] for rec in arcs.values())
    F = lambda p, b: sg((p, b) in xy)
    H = lambda b, t: sg((b, t) in yz)
    G = lambda p, t: sg((p, t) in xz)
    A = {b: {t for t in D if (b, t) in yz} for b in S}
    raw, central = {}, {}
    for b, s in product(S, repeat=2):
        test = [(F(yz[b, t], s), H(s, t)) for t in A[b]]
        d = sum(f*h for f, h in test)
        cnt = test.count((1, 1))
        assert 4*cnt == len(test)+sum(f+h for f, h in test)+d
        assert d == 2*sum(f == h for f, h in test)-len(test)
        for slack in (0, 1, 2):
            assert (d >= -2*slack) == (sum(f == h for f, h in test)+slack >= len(test)/2)
        raw[b, s], central[b, s] = d, cnt
        stats["mask checks"] += 1
    tab = defaultdict(dict)
    for a, b, c, r, s, t in arcs.values():
        if b not in S or s not in S or t not in D:
            continue
        assert F(r, s) == H(s, t) == 1
        assert s not in tab[a, b]
        tab[a, b][s] = c
        for p in C:
            if (p, b) not in xy:
                continue
            z = xy[p, b]
            W = G(p, c)*G(a, z)
            X, f, h = G(p, t), F(p, s), H(s, z)
            U = f*X
            err = W != (f if X < 0 else h)
            assert abs(W*U - (X-(1+X)*(f != h))) == 2*err
            stats["one-product signs"] += 1
    for (a, b), row in tab.items():
        for l in range(1, n+1):
            vals = {c for c in row.values() if M[a, b, c] >= l}
            assert len(vals)*l <= n
            stats["rank checks"] += 1
    for b, s in product(S, repeat=2):
        times = A[b] & A[s]
        angle = sum((F(yz[b, t], s)+F(yz[s, t], b))//2 for t in times)
        assert central[b, s]+central[s, b] == len(times)+angle
        stats["common output counts"] += 1
    for a, p in product(C, repeat=2):
        common = {j for j in S if (a, j) in xy and (p, j) in xy}
        pos, neg, bias = 0, 0, 0
        terms = []
        for j in S:
            if (a, j) not in xy:
                continue
            u = xy[a, j]
            f, g = F(p, j), G(p, u)
            bias += f*g
            pos += f == g == 1
            neg += f == 1 and g == -1
            terms.append((f, g))
            if f == 1 and g == -1:
                z = xy[p, j]
                for s in S:
                    if (a, s) not in xy or (s, u) not in yz:
                        continue
                    x, c = yz[s, u], xy[a, s]
                    if (x, j) in xy or (x, c) in xz or (j, c) in yz:
                        stats["discarded paths"] += 1
                        continue
                    assert arcs[u, a, x] == (x, j, c, a, s, u)
                    assert (F(p, s)*G(p, c) == G(x, z)) == (G(x, z)*G(p, c) == F(p, s))
                    stats["path identities"] += 1
        assert 4*pos == len(terms)+sum(f+g for f, g in terms)+bias
        assert 4*neg == len(terms)+sum(f-g for f, g in terms)-bias
        rev = sum(G(a, xy[p, j]) == 1 for j in common)
        assert pos+rev-len(common) == sum((G(a, xy[p, j])+G(p, xy[a, j]))//2 for j in common)
        stats["bias checks"] += 1
    if n <= 6:
        cells = {(x, z): b for x, b, z in edges if b in S and z in D}
        for a, r, p in permutations(v, 3):
            if a != min(a, r, p):
                continue
            for t, u, z in permutations(D, 3):
                cycle = [(a,t), (r,t), (r,u), (p,u), (p,z), (a,z)]
                if not all(e in cells for e in cycle):
                    continue
                def test(i, j):
                    x, w = cycle[i]
                    b = cells[cycle[j]]
                    return F(x, b)*H(b, w)
                val = 1
                for i in range(6):
                    assert test(i, i) == 1
                    for j in range(i):
                        val *= test(i, j)*test(j, i)
                assert val == 1
                stats["cycle products"] += 1
    stats["systems"] += 1


def movement(n, E, rng, stats):
    # For A=4/n times a symmetric integral adjacency M, let B=2n.
    # V_d=sum_{i<=d} (M/B)^i 1_R, evaluated as integer B^d V_d.
    P = [dict() for _ in range(n)]
    for x, b, z in E:
        P[b][x] = z
    grid = list(product(range(n), repeat=2))
    nbr = defaultdict(list)
    for row in P:
        for i, j in product(row, repeat=2):
            nbr[i, row[j]].append((j, row[i]))
    I, J = ({i for i in range(n) if rng.randrange(3)} for _ in range(2))
    def act(a):
        return {q: sum(a[y] for y in nbr[q]) for q in grid}
    start = {q: int(q[0] in I and q[1] in J) for q in grid}
    w, last, scale = start, start, 1
    for _ in range(6):
        scale *= 2*n
        aw = act(w)
        w = {q: scale*start[q]+aw[q] for q in grid}
        last = act(last)
        lhs, rem = act(w), act(last)
        assert all(lhs[q] == 2*n*(w[q]-scale*start[q])+rem[q] for q in grid)
        threshold = rng.randint(1, scale)
        L = {q: int(w[q] >= threshold) for q in grid}
        flow = sum(L[y] for q in grid if not L[q] for y in nbr[q])
        assert flow == sum(1-L[y] for q in grid if L[q] for y in nbr[q])
        assert threshold*flow <= sum(lhs[q] for q in grid if not L[q])
        stats["flux checks"] += 1
    # In a binary or cyclic group an exact invariant is the sum of indices
    # for the matching x -> x+b. Check metric transport on all supported pairs.
    pattern = [rng.randrange(2) for _ in range(n)]
    kernel = {(x,z): pattern[(x+z) % n] for x,z in grid}
    for b in range(n):
        for x, y in product(range(n), repeat=2):
            dx = sum(kernel[x,z] != kernel[y,z] for z in range(n))
            dz = sum(kernel[p,(x+b)%n] != kernel[p,(y+b)%n] for p in range(n))
            assert dx == dz
            stats["metric checks"] += 1


def main():
    stats = Counter()
    rng = Random(323915)
    for n in (1, 2, 3):
        for E in partial_latin(n):
            trial(n, E, rng, stats)
    for n in (4, 5, 6, 8, 11, 13, 16):
        for i in range(16):
            x, y = (rng.sample(range(n), n) for _ in range(2))
            E = [(a, b, (x[a]+y[b]) % n) for a, b in product(range(n), repeat=2)
                 if rng.randrange(5) <= i%5]
            trial(n, E, rng, stats, i%4 == 0)
            movement(n, E, rng, stats)
    print(dict(stats))


if __name__ == "__main__":
    main()
