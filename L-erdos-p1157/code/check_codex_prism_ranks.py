"""Local verification of finite identities from prism-ranks.md."""
from collections import Counter
from fractions import Fraction
from itertools import product
from random import Random

from check_codex_centre import triangles
from check_codex_pivots import partial_latin


def pooled(n, E, coords, rng, stats):
    arcs, xy, xz, yz = triangles(n, E)
    x, y, z = coords
    ix = range(n)
    delta = rng.randrange(1 + n // 4)
    S = {b for b in ix if y[b] <= delta}
    D = [[rng.randrange(-9, 10) for _ in ix] for _ in ix]
    sign = lambda p, t: 1 if (p, t) in xz else -1
    lt, rt = {}, {}
    seen = set()
    for a, b, c, r, s, t in arcs.values():
        assert (b, c, t) not in seen
        seen.add((b, c, t))
        if b not in S or s not in S:
            continue
        for p in ix:
            if (p, b) not in xy:
                continue
            w = xy[p, b]
            l = (p, s) in xy
            h = (s, w) in yz
            if l and not h:
                key = (b, s, t, xy[p, s])
                assert key not in lt
                lt[key] = r, p, a, D[a][w], sign(p, c)
            if h and not l:
                key = (s, b, w, t)
                assert key not in rt
                rt[key] = r, p, a, D[p][c], sign(a, w)
    stats["triangles"] += len(seen)
    for k in lt.keys() & rt.keys():
        r, p, a, value, sgn = lt[k]
        i, j, v, value2, sgn2 = rt[k]
        assert i == p and j == a and value == value2
        assert abs(x[r] - x[a]) <= 2 * delta
        stats["preserved placements"] += 1
        stats["sign exceptions"] += sgn2 != sgn
    for inner, outer in ((0, 0), (0, n // 2), (n // 6, n // 3)):
        def weight(i, j):
            return int(x[i] <= inner and x[j] <= outer) + int(x[i] <= outer and x[j] <= inner)
        def pair(d):
            return sum(weight(i, j)*v*g for i, j, a, v, g in d.values())
        sq = first = unmatched = shifted = 0
        for k in lt.keys() | rt.keys():
            w1, w2, g1, g2 = 0, 0, 0, 0
            if k in lt:
                r, p, a, v, g1 = lt[k]
                w1 = weight(r, p)
            if k in rt:
                i, j, other, v, g2 = rt[k]
                w2 = weight(i, j)
            if g1 == g2:
                shifted += abs(w1-w2)
                if w1 != w2:
                    assert min(abs(x[r]-inner), abs(x[r]-outer)) <= 2*delta
            else:
                unmatched += 1
            first += abs(w1*g1-w2*g2)
            sq += abs(w1*g1-w2*g2)*v*v
        assert (pair(lt)-pair(rt))**2 <= first*sq
        assert first <= shifted + 4*unmatched
        boundary = sum(abs(q-j) <= 2*delta for q in x for j in (inner, outer))
        assert shifted <= n * len(S)**2 * boundary
        stats["pooled tests"] += 1
        stats["window changes"] += shifted


def matched_references(n, E, coords, rng, stats):
    x, y, z = coords
    radius = lambda a: min(a, n-a)
    v = range(n)
    nu = rng.randrange(1, max(n//4, 2))
    u = rng.randrange(max(n//5, 1))
    d = 2*u + 1
    for a0 in range(0, n, nu):
        P = {i for i in v if a0 <= x[i] < a0+nu and radius(x[i]) <= u}
        reference = {}
        for i, j, t in E:
            if i in P:
                reference[t] = radius(y[j])
        changing = Counter()
        for i, j, t in E:
            if i not in P:
                continue
            assert abs(radius(y[j])-reference[t]) <= nu
            if radius(z[t]) <= u:
                assert reference[t] <= d
            if (radius(y[j]) <= d) != (reference[t] <= d):
                assert abs(radius(y[j])-d) <= nu
                changing[i] += 1
            stats["local weights"] += 1
        stats["weight changes"] += sum(changing.values())
        assert max(changing.values(), default=0) <= sum(abs(radius(t)-d) <= nu for t in y)


def restricted_grams(n, rng, stats):
    # Explicit orthogonal expansion with both bases Walsh and decreasing weights.
    V = range(n)
    chars = [[1-2*(bin(i & t).count("1") % 2) for t in V] for i in V]
    weights = sorted((rng.randrange(8) for _ in V), reverse=True)
    total = sum(w*w for w in weights)
    if not total:
        return
    ell = rng.randrange(1, n)
    C = rng.sample(list(V), rng.randrange(1, n+1))
    a, b = ([sum(weights[i]*chars[i][p] for i in range(k))
             for p in V] for k in (n, ell))
    sqerr = 0
    for c, t in product(V, repeat=2):
        full = sum(a[p ^ c]*a[p ^ t] for p in C)
        gram = sum(b[p ^ c]*b[p ^ t] for p in C)
        diff = sum(weights[i]**2*(chars[i][c]-chars[i][t])**2 for i in range(ell))
        diagonal = sum(b[p ^ t]**2 for p in C)
        assert (diagonal-gram)**2 <= diagonal*n*diff
        sqerr += (full-gram)**2
        stats["restricted overlaps"] += 1
    assert sqerr <= 4*n**4 * total * weights[ell]**2
    stats["Gram truncations"] += 1


def main():
    stats = Counter()
    rng = Random(1157208)
    for n in (1, 2, 3):
        for E in partial_latin(n):
            pooled(n, E, ([0]*n,)*3, rng, stats)
            stats["small systems"] += 1
    for n in (7, 11, 17, 23, 31):
        for _ in range(20):
            coords = tuple(rng.sample(range(n), n) for __ in range(3))
            x, y, z = coords
            target = {v: i for i, v in enumerate(z)}
            E = [(i, j, target[(x[i]+y[j]) % n]) for i, j in product(range(n), repeat=2)
                 if rng.randrange(10) < 6]
            pooled(n, E, tuple([min(i, n-i) for i in u] for u in coords), rng, stats)
            matched_references(n, E, coords, rng, stats)
    for n in (4, 8, 16, 32):
        for _ in range(40):
            restricted_grams(n, rng, stats)
    L = Fraction(15, 32)+Fraction(1, 1000)
    assert (Fraction(499, 1000)-L)**2 > 4*Fraction(7, 10)/3500
    assert Fraction(499, 1000)**2/L-Fraction(3, 2)+Fraction(500, 501) > Fraction(1, 40)
    print(dict(stats))


if __name__ == "__main__":
    main()

