"""Finite exact checks for the fixed-pair construction and order estimates."""

from fractions import Fraction as F
from itertools import product
from check_rank_geometry import rank


def sub(u, v):
    return u[0] - v[0], u[1] - v[1]


def dot(u, v):
    return u[0] * v[0] + u[1] * v[1]


def circle_point(r, t):
    return r * (1 - t*t) / (1 + t*t), r * 2*t / (1 + t*t)


def connector(a, b, j):
    x, y = sub(b, a)
    m = (j+1) * 10**24
    c = ((a[0]+b[0])/2 - m*y, (a[1]+b[1])/2 + m*x)
    r2 = dot(sub(c, a), sub(c, a))
    assert r2 == dot(sub(c, b), sub(c, b))
    # sin(turn/2)^2, with turn less than pi
    assert dot((x, y), (x, y)) * 10**30 < 4*r2
    return c, r2


def slack(g, a):
    v = sub(g[0], a)
    return dot(v, v) - g[1]


def verify_crossing(d, e, a, p, b, q):
    assert slack(d, a)*slack(d, q) < 0
    assert slack(e, p)*slack(e, b) < 0
    # Each connector gap therefore meets the other full circle. Both gaps
    # are in the disk of radius 4 by the chord and sagitta bounds. The
    # midpoint of the two intersections lies outside it, so they meet there
    # in the same point. Use the radical axis to find the midpoint.
    h = sub(e[0], d[0])
    lam = (d[1] - e[1] + dot(h, h)) / (2 * dot(h, h))
    foot = tuple(x + lam*y for x, y in zip(d[0], h))
    assert dot(foot, foot) > 16


def check_cells(k):
    s = k**3
    x = [circle_point(1, F(i+1, 10**10*s)) for i in range(s)]
    y = [circle_point(2, F(3*s+j+1, 10**10*s)) for j in range(s)]
    fixed = [((F(0), F(0)), F(r*r)) for r in (1, 2)]
    pencils = {(i, j): [connector(x[i], y[j], t) for t in range(k)]
               for i, j in product(range(s), repeat=2)}
    count = 0
    for i, j in product(range(s-1), repeat=2):
        a, p, b, q = x[i], x[i+1], y[j], y[j+1]
        for d, e in product(pencils[i+1, j], pencils[i, j+1]):
            verify_crossing(d, e, a, p, b, q)
            table = [[slack(c, z) for c in (fixed[0], d, fixed[1], e)]
                     for z in (a, p, b, q)]
            assert all((table[t][u] == 0) == (u == t or (u+1) % 4 == t)
                       for t, u in product(range(4), repeat=2))
            assert rank(table) == 4
            count += 1
    return count


def check_weights(k, dense):
    s, w = k**3, k**4
    # Collapse the 40s identical terms of the auxiliary contribution.
    def mu(i, j):
        if (i < s) == (j < s):
            return k * (abs(i-j) == 1)
        i, j = sorted((i, j))
        return k * (dense or (5*i + 3*j) % 7 < 5)

    deg = [40*w + sum(mu(i, j) for j in range(2*s)) for i in range(2*s)]
    assert all(40*w <= d <= 42*w for d in deg)
    for d in deg:
        assert 10*(d+(s+2)*k+2) <= 11*d
    gamma = [F(w, d) for d in deg]
    mass = F(0)
    cells = 0
    # Here epsilon = 1/1000. This verifies the weight bounds, independently
    # of whether a small k suffices for the asymptotic rich-line cutoff.
    U = F(s*k*k, 1000)
    for a, b in product(range(s-1), range(s, 2*s-1)):
        p, q = a+1, b+1
        if not (mu(p, b) and mu(a, q)):
            continue
        W = 20*s*k*k + sum(gamma[t]*mu(a, t)*mu(t, b) for t in range(2*s))
        assert 20*s*k*k <= W <= 42*s*k*k
        value = U * gamma[p] * gamma[q] / W
        assert value >= F(1, 1000*42**3)
        mass += value * mu(p, b)*mu(a, q)
        cells += 1
    assert cells and mass >= F(cells*k*k, 1000*42**3)
    return cells


def check_exponents():
    w, R = F(4, 11), F(1, 8)
    assert 1 + 2*w + 2*R + F(1, 44) == 2
    assert 5*w + F(2, 11) == 2
    assert 1 + 2*w + R + F(13, 88) == 2
    assert F(9, 5) - w/5 == 1 + 2*w
    assert F(9, 5) - F(1, 2)*F(6, 5) == F(6, 5)
    m, h, t, cutoff = F(7, 18), F(10, 27), F(3, 20), F(13, 25)
    assert 2 - 2*F(1, 3) - m == F(17, 18)
    assert F(6, 11)*F(17, 18) + F(9, 11) == F(4, 3)
    assert 3 - F(9, 2)*h == F(4, 3)
    # Each expression is affine in the exponent of w.
    traces, pairs = [], []
    for v in (F(1, 3), F(4, 11)):
        r = (F(1, 2) - v)*F(2, 3)
        assert 3*v - 1 <= r and 2*r + t < cutoff
        x = 2 + 2*r - v
        traces.append((x, x+m-2*t, x+2*m-F(9, 2)*t))
        pairs.append((r+1+2*v, 4*r+t+1+h+3*v-2*cutoff,
                      8*r+F(5, 2)*t+1+2*h+4*v-F(9, 2)*cutoff))
    assert tuple(map(max, zip(*traces))) == (F(17, 9), F(89, 45), F(239, 120))
    assert tuple(map(max, zip(*pairs))) == (
        F(20, 11), F(17671, 5940)-F(26, 25), F(10789, 5400))
    assert max(map(max, traces + pairs)) < 2
    print("minimum exponent margin:", 2-max(map(max, traces + pairs)))
    shifts = []
    for v in (F(1, 3), F(4, 11)):
        r0, m, r = (F(1, 2)-v)*F(2, 3), F(19, 18)-2*v, F(17, 9)-5*v
        assert r > 0
        shifts.append((r+5*v, 1+v+r0+m, 1+v+r0+2*m-F(7, 2)*r))
    powers = tuple(map(max, zip(*shifts)))
    assert powers == (F(17, 9), F(11, 6), F(41, 22))
    assert max(powers) + F(1, 10) < 2
    assert F(13, 3)+F(4, 3)+10+1+F(83, 33) < 20
    print("shift bound exponents:", [str(e) for e in powers])


def check_shift_identity():
    # Finite combinatorial example for equation (2) in the shift note.
    # Keep only some copies and intermediates. Use the original denominator.
    from random import Random
    rng = Random(1085)
    m, w = 17, 11
    mu, keep = [[0]*m for _ in range(m)], [[0]*m for _ in range(m)]
    for i, j in product(range(m), repeat=2):
        if i < j:
            mu[i][j] = mu[j][i] = rng.randrange(7)
            keep[i][j] = keep[j][i] = rng.randrange(mu[i][j]+1)
    gamma = [min(F(1), F(w, sum(row))) for row in mu]
    samples = 0
    for a, b in product(range(m), repeat=2):
        W = sum(gamma[p]*mu[a][p]*mu[p][b] for p in range(m))
        if a == b or W < 1:
            continue
        for q in range(m):
            if q in (a, b) or not keep[q][a]:
                continue
            full = sum(gamma[p]*gamma[q]*mu[a][p]*mu[p][b]/W for p in range(m))
            pruned = sum(gamma[p]*gamma[q]*keep[a][p]*keep[p][b]/W
                         for p in range(m) if p != q and p % 3)
            assert pruned <= full == gamma[q]
            samples += 1
    return samples


def check_disjoint_normals():
    points = [circle_point(1, F(j, 5)) for j in range(-9, 10)]
    cases = 0
    for r, s, displacement in product(range(1, 5), range(1, 5), range(9)):
        if abs(r-s) < displacement < r+s:
            continue
        for u, v in product(points, repeat=2):
            c = sub((r*u[0], r*u[1]), (displacement+s*v[0], s*v[1]))
            # The two sides of the inequality are nonnegative. Square it
            # to avoid floating-point square roots.
            value = 2-2*abs(dot(u, v))
            assert value**2 <= 4*dot(c, c)*(F(1, r)+F(1, s))**2
            cases += 1
    return cases


if __name__ == "__main__":
    check_exponents()
    print("ordered shift normalizations:", check_shift_identity())
    print("normal comparisons:", check_disjoint_normals())
    print("full-rank crossing quadruples:", check_cells(2))
    for k in (2, 3):
        print("k, dense cells, masked cells:", k, check_weights(k, True),
              check_weights(k, False))
