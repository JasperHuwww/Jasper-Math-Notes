"""Exact finite tests for the rank-four and rank-five notes. No asymptotic claims."""

from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt
from random import Random


def sub(z, w):
    return z[0] - w[0], z[1] - w[1]


def mul(z, w):
    a, b = z
    c, d = w
    return a * c - b * d, a * d + b * c


def norm(z):
    return z[0] ** 2 + z[1] ** 2


def div(z, w):
    a, b = w
    return mul(z, (F(a, norm(w)), F(-b, norm(w))))


def residue(z, q):
    return tuple((x.numerator * pow(x.denominator, -1, q)) % q for x in z)


def check_shapes():
    # Small parameter sample, not the full exponent box.
    q, j = 1000003, 4096
    ys = [F(1 + 29 * q + q * a, j * (1 + 29 * q)) for a in range(5)]
    w, ratio = {}, {}
    for a, y in enumerate(ys):
        for t in range(1, 4):
            w[a, t] = sub(div((1, 0), (t, -y)), (0, F(1, 2 * y)))
            ratio[a, t] = div((t, -y), (t, -ys[0]))
            assert norm(w[a, t]) == 1 / (4 * y * y)
            assert residue(w[a, t], q) == residue(w[0, t], q)
            assert residue(ratio[a, t], q) == (1, 0)
    rng = Random(1085)
    exps = {tuple(rng.randrange(2) for _ in range(12)) for _ in range(96)}
    exps.add((0,) * 12)
    switches, radii, count = set(), set(), 0
    for u in sorted(exps):
        scale = (F(1), F(0))
        for bit, (a, t) in zip(u, product(range(1, 5), range(1, 4))):
            if bit:
                scale = mul(scale, ratio[a, t])
        for y in ys:
            r2 = norm(scale) / (4 * y * y)
            assert r2 not in radii
            radii.add(r2)
        for s, t in combinations(range(1, 4), 2):
            chords = [sub(w[a, s], w[a, t]) for a in range(5)]
            for a, b in product(range(5), repeat=2):
                adj = div(mul(ratio[b, s], ratio[b, t]), mul(ratio[a, s], ratio[a, t]))
                assert mul(scale, chords[a]) == mul(mul(scale, adj), chords[b])
                count += 1
            for a, b in [(1, 2), (3, 4)]:
                diff = mul(scale, sub(chords[a], chords[b]))
                key = (s, t, min(diff, (-diff[0], -diff[1])))
                assert norm(diff) and key not in switches
                switches.add(key)
    print("radii, chord transfers, switched differences:", len(radii), count, len(switches))


def check_residues():
    groups = {}
    x = 120
    for a, b in product(range(-x, x + 1), repeat=2):
        n = a * a + b * b
        if 0 < n <= x * x:
            groups.setdefault(n, []).append((a, b))
    for n, points in groups.items():
        tau = sum(1 + (u * u != n) for u in range(1, isqrt(n) + 1) if n % u == 0)
        assert len(points) <= 4 * tau
        for j in range(9):
            q = 2 ** j
            assert len({(a % q, b % q) for a, b in points}) <= 4 * q
    print("norms, norm/modulus pairs:", len(groups), len(groups) * 9)


def on_sphere(p, rng):
    a, b = (rng.randrange(-1000, 1001) for _ in range(2))
    r = a * a + b * b
    return tuple(x + F(y, 1 + r) for x, y in zip(p, (2 * a, 2 * b, r - 1)))


def slack(p, q):
    return sum((x - y) ** 2 for x, y in zip(p, q)) - 1


def rank(rows):
    a = [list(row) for row in rows]
    r = 0
    for j in range(len(a[0])):
        pivot = next((i for i in range(r, len(a)) if a[i][j]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        for i in range(r + 1, len(a)):
            ratio = F(a[i][j], a[r][j])
            a[i] = [x - ratio * y for x, y in zip(a[i], a[r])]
        r += 1
    return r


def check_minors():
    rng = Random(1085)
    cases = 0
    for s in range(1, 6):
        for t, u, distance in product(range(s + 1), range(s + 1), (1, 2)):
            bs = [(0, 0, 0)] * t + [(4, 5, 6)] * (s - t)
            aa = [(0, 0, distance)] * u + [(4, 5 + distance, 6)] * (s - u)
            xs = [on_sphere(b, rng) for b in bs]
            ys = [on_sphere(a, rng) for a in aa]
            assert all(slack(x, b) == 0 for x, b in zip(xs, bs))
            assert all(slack(y, a) == 0 for y, a in zip(ys, aa))
            forced = (s == 5 and (len(set(bs)) == 1 or len(set(aa)) == 1)) or (
                s == 4 and len(set(bs)) == len(set(aa)) == 1 and slack(aa[0], bs[0]) == 0
            )
            assert (rank([[slack(x, y) for y in ys] for x in xs]) < s) == forced
            cases += 1
    anchors = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), (2, 0, 0)]
    matrix = [[slack(x, b) for b in anchors] for x in (on_sphere(p, rng) for p in anchors)]
    count = 0
    for s in range(1, 6):
        for ii, jj in product(combinations(range(5), s), repeat=2):
            assert (rank([[matrix[i][j] for j in jj] for i in ii]) < s) == (s == 1 and ii == jj)
            count += 1
    print("anchor patterns, fixed-basis minors:", cases, count)


if __name__ == "__main__":
    check_shapes()
    check_residues()
    check_minors()
