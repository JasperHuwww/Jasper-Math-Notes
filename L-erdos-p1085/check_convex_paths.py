"""Finite checks for the convex-path selection and the cap count."""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from check_four_shifts import grid, turn, cyclic


def check_constants():
    c = Q(3, 128)-Q(1, 1600)-Q(4, 10000)-Q(1, 80)-Q(2, 100000)
    assert c > Q(1, 200)
    assert Q(1, 200)**2/4 - 2*Q(1, 10**7) > Q(1, 200000)


def bad_graphs():
    # 0 denotes no heavy line. Each index can have two missing labels.
    alphabet = [(i, j) for i, j in product(range(3), repeat=2) if i == 0 or i != j]
    n = 6
    m = 0
    tested = 0
    for word in product(alphabet, repeat=n):
        edges = {(i, j) for i, j in combinations(range(n), 2)
                 if word[i][0] and word[i][0] == word[j][1]}
        assert all((i, j) not in edges or (j, k) not in edges or (i, k) not in edges
                   for i, j, k in combinations(range(n), 3))
        m = max(m, len(edges))
        tested += 1
    assert 4*m == n*n
    return tested, m


def transform(pt):
    # A rotation and uniform rescaling with integer coefficients.
    x, y = pt
    return 17*x+y, 17*y-x


def slope(c, p):
    return Q(p[0]-c[0], c[1]-p[1])


def sqdist(x, y):
    return sum((a-b)**2 for a, b in zip(x, y))


def sign_above(p, g):
    c, r2 = g
    dy = p[1]-c[1]
    if dy >= 0:
        return 1
    d = r2-sqdist(c, p)
    return (d > 0) - (d < 0)


def check_double_cut(g, u, v, p, t):
    c, r2 = g
    assert u[0] < p[0] < v[0] and turn(u, p, v) > 0
    assert sign_above(p, g) > 0
    assert all(z[1] > p[1]+t*(z[0]-p[0]) for z in (u, v))
    line_dist2 = (c[1]-p[1]-t*(c[0]-p[0]))**2/(1+t*t)
    assert 0 < r2-sqdist(c, p) <= r2-line_dist2 < Q(sqdist(u, v), 4)


def test_caps(points, circles):
    tests = total = 0
    for c, t, row in circles:
        # The grid lists are counterclockwise. Try all original lists,
        # plus triples exposing the case of a long complementary gap.
        for poly in (row, row[:3]):
            h = len(poly)
            caps = []
            for x, y in zip(poly, poly[1:]+poly[:1]):
                cap = {z for z in points if z not in (x, y) and
                       sqdist(z, c) <= t and turn(x, y, z) <= 0}
                if turn(c, x, y) > 0:
                    assert all(max(sqdist(x, z), sqdist(y, z)) < sqdist(x, y) for z in cap)
                caps.append(cap)
                total += len(cap)
            assert len(set.union(*caps)) == sum(map(len, caps))
            # Deliberately varying positive measures, scaled by a common factor.
            def mass(j, s):
                return sum(1+((x+3*j)*(2+y)) % 13 for x, y in s)
            prefix = set()
            flux = 0
            for i, cap in enumerate(caps):
                prefix |= cap
                if i < h-1:
                    flux += mass(i, prefix)-mass(i+1, prefix)
            assert sum(mass(j, s) for j, s in enumerate(caps)) == mass(h-1, prefix)+flux
            tests += 1
    assert total > 0
    return tests, total


def test_stabbing(points, circles):
    # Exact line/disk intersection. The two roots must lie strictly
    # on the arc side of the directed chord. Use integral numerators.
    directions = set(product(range(-3, 4), repeat=2)) - {(0, 0)}
    directions.update([(9, 5), (9, -5)])
    checks = max_hits = long_checks = 0
    for c, t, row in circles:
        edges = [(i, r, a, row[(i+r+1) % len(row)])
                 for i, a in enumerate(row) for r in range(len(row)-1)]
        for u in points:
            hit = defaultdict(set)
            for dx, dy in directions:
                den = dx*dx+dy*dy
                normal = (u[0]-c[0])*dy-(u[1]-c[1])*dx
                rad = den*t-normal*normal
                if rad <= 0:
                    continue
                fx, fy = den*c[0]+normal*dy, den*c[1]-normal*dx
                for i, r, a, b in edges:
                    sx, sy = b[0]-a[0], b[1]-a[1]
                    side = sx*(fy-den*a[1])-sy*(fx-den*a[0])
                    if side < 0 and side**2 > rad*(sx*dy-sy*dx)**2:
                        hit[r].add(i)
            for r in range(len(row)-1):
                assert len(hit[r]) <= (2 if sqdist(u, c) > t else 1)*(2*r+1)
                long_checks += int(r > 0)
            max_hits = max(max_hits, len(hit[0]))
            checks += 1
    assert max_hits == 2
    return checks, max_hits, long_checks


def test_arcs(circles):
    # Form genuine lower-half paired occurrences on a rotated grid.
    # No asymptotic degree requirement for these small geometry tests.
    pairs = defaultdict(list)
    for c, t, marks in circles:
        c = transform(c)
        r2 = t*290
        row = list(map(transform, marks))
        for i, p in enumerate(row):
            a, b = row[i-1], row[(i+1) % len(row)]
            if max(a[1], p[1], b[1]) >= c[1]:
                continue
            if min(turn(c, a, p), turn(c, p, b)) <= 0:
                continue  # a complementary long gap can contain both extrema
            assert a[0] < p[0] < b[0]
            assert slope(c, a) < slope(c, p) < slope(c, b)
            pairs[p].append((slope(c, p), a, b, (c, r2)))
    paths = defaultdict(list)
    for p, occ in pairs.items():
        for u, v in combinations(sorted(occ), 2):
            if u[0] >= v[0]:
                continue
            a, b = u[1], v[2]
            assert turn(a, p, b) > 0
            paths[a, b].append((p, u[3], v[3]))
    types = defaultdict(int)
    cases = defaultdict(int)
    for (a, b), rows in paths.items():
        for (p, C, D), (q, E, F) in combinations(sorted(rows), 2):
            if p == q or len({C, D, E, F}) < 4:
                continue
            if any(sum(sqdist(c, z) == t for z in (a, p, b, q)) != 2
                   for c, t in (C, D, E, F)):
                continue
            assert a[0] < p[0] < q[0] < b[0]
            signs = sign_above(p, E), -sign_above(q, D)
            assert 0 not in signs
            types[signs] += 1
            s = Q(q[1]-p[1], q[0]-p[0])
            left = Q(p[1]-a[1], p[0]-a[0])
            right = Q(b[1]-q[1], b[0]-q[0])
            if s <= left or s >= right:
                z, v = (p, q) if s <= left else (q, p)
                lo, hi = Q(z[1]-a[1], z[0]-a[0]), Q(b[1]-z[1], b[0]-z[0])
                for t in ((2*lo+hi)/3, (lo+2*hi)/3):
                    assert all(x[1] > z[1]+t*(x[0]-z[0]) for x in (a, b))
                    assert v[1] < z[1]+t*(v[0]-z[0])
                cases["nested"] += 1
            def choices(l, r):
                return [(lo+hi)/2 for lo, hi in ((l, min(s, r)), (max(s, l), r)) if lo < hi]
            for tp, tq in product(choices(slope(C[0], p), slope(D[0], p)),
                                  choices(slope(E[0], q), slope(F[0], q))):
                if tp > s > tq:
                    assert signs == (-1, 1)
                    cases["forced meeting"] += 1
                elif tp < s < tq:
                    assert turn(a, p, q) > 0 and turn(p, q, b) > 0
                    if signs[0] == 1:
                        check_double_cut(E, a, q, p, tp)
                        cases["p cut"] += 1
                    if signs[1] == -1:
                        check_double_cut(D, p, b, q, tq)
                        cases["q cut"] += 1
                    cases["chain"] += 1
                else:
                    cases["outside"] += 1
    return sum(map(len, paths.values())), dict(types), dict(cases)


def triple_circles(size):
    pts = list(product(range(size), repeat=2))
    family = defaultdict(set)
    for a, b, d in combinations(pts, 3):
        den = 2*turn(a, b, d)
        if not den:
            continue
        s, t = sqdist(a, b), sqdist(a, d)
        c = (a[0]+Q(s*(d[1]-a[1])-t*(b[1]-a[1]), den),
             a[1]+Q(t*(b[0]-a[0])-s*(d[0]-a[0]), den))
        if c[1] > 0:
            family[c, sqdist(c, a)].update((a, b, d))
    return [(c, r, cyclic(c, marks)) for (c, r), marks in family.items()]


if __name__ == "__main__":
    check_constants()
    print("Heavy-line label words and maximum bad edge count:", bad_graphs())
    P, family = grid()
    print("Polygons and cap memberships:", test_caps(P, family))
    print("Point/circle tests, maximum twice-cut gaps, long tests:", test_stabbing(P, family))
    print("Convex paths, signs and line cases:", test_arcs(triple_circles(5)))
