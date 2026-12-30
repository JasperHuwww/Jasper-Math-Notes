"""Agent C (round 3): exact rational certificates for arbitrary-deletion.md.

Independent re-implementation (does not import any ramsey/ checker) of
  * the vertex-price reserve of gini-signs.md section 4 (finite tests only; the pointwise
    consequences of those tests are hand-proved there),
  * the pooled-charge ratio (7)  [unconditional-in-h record],
  * the deficit-branch ratio  e(1-t+K+J-b0) >= A - alpha/2 - b0 + k*kappa
    (gini-signs (6) with rho=g_*=0, S_D = e - kappa, opposite-charge (8) with g_*=0),
  * the relaxation-obstruction witness W1 and the analytic ceiling constants.
All arithmetic uses fractions.Fraction; sqrt(gamma) only enters via b0 = 2.867/root with
gamma = 1/root^2 exactly.  Python 3.9 stdlib.
"""
from fractions import Fraction as F
import random

C = F("0.2432"); B = (1 + C) / 6; q = F("0.6525"); c1 = C * C - F("0.0485")


def reserve(alpha, lam, t):
    """Return (A, k, eta) or raise if a finite test of gini-signs section 4 fails (rho = 0)."""
    b = F("0.60") - alpha; W = b + F("0.20"); k = 1 - F(3, 2) * t
    a = q * lam; ell = 2 * a * C; d = ell * ell / (4 * a)
    Z = lambda w: k - lam - w
    K = lambda w: (w - t) / 6 - ell - F("0.26") * Z(w)
    assert 0 < alpha <= F("0.1") and t >= 0 and k > 0 and lam > 0
    assert Z(W) >= F("-0.1") and K(b) <= 0 and ell <= (b - t) / 6 and 2 * (t + d / B) < b
    hp = 25 * max(F(0), K(W)) ** 2 / (4 * a + F("2.24") * max(F(0), Z(W))) + F(50, 3) * max(F(0), -Z(W))
    hm = max(d / (b - t) ** 2, (B * t + d) / b ** 2)
    eta = B - 2 * max(hp / 4, hm * b * b / (F("0.36") - 2 * alpha))
    assert eta >= 0
    A = (1 - t) / 3 - B * (b - t) + a * c1
    return A, k, eta


def jy(y): return F(32) / (4 + y) ** 2 - 1
def hy(y): return 8 * y * y / (4 + y) ** 2


def pooled(z, y, lam, g, root):
    """pooled-charge (7) with t=0; returns the ratio (e0 is then taken just above it)."""
    sigma = jy(y); J = hy(y); a = (sigma - g) * (1 - z) ** 2 / 2; beta = sigma - a; M = beta - a - g
    assert 0 < z < 1 and 0 < y < 1 and 0 < a <= F("0.1") and 0 < g <= min(a, F("0.04"))
    assert M > 0 and 2 * g <= z * (beta - a)
    A, k, eta = reserve(a, lam, F(0)); eta = min(eta, B)
    b0 = F("2.867") / root
    den = 1 + M / (2 - z) + J - b0; assert den > 0
    r = (A - a / 2 - b0) / den
    return r, g, eta


def deficit(z, y, lam, t, root, kappa):
    sigma = jy(y); J = hy(y); a = sigma * (1 - z) ** 2 / 2; beta = sigma - a; M = beta - a
    assert 0 < z < 1 and 0 < y < 1 and M > 0
    A, k, eta = reserve(a, lam, t)
    b0 = F("2.867") / root
    den = 1 - t + M / (2 - z) + J - b0; assert den > 0
    return (A - a / 2 - b0 + k * kappa) / den


def main():
    n = 0
    print("== 1. pooled-charge record (published parameters, independent recomputation)")
    for root, data, goal in [(100000, (53505, 76757, 24305, 2977), 14096),
                             (1000, (54027, 77024, 24165, 3015), 13924),
                             (200, (56167, 78085, 23619, 3170), 13226),
                             (100, (57256, 78656, 23345, 3319), 12342),
                             (50, (60403, 78332, 23208, 2895), 10489),
                             (50, (55984, 77651, 23623, 3555), 10510)]:  # last: agent C re-optimised
        z, y, lam, g = (F(v, 100000) for v in data)
        r, g, eta = pooled(z, y, lam, g, root)
        goal = F(goal, 100000)
        e0 = goal + F(1, 10 ** 5)  # e0 just above goal, below r
        assert goal < e0 < r or goal < r
        e0 = min(e0, r)
        assert e0 * g * g <= (F("0.08") * eta) ** 2, "cap condition"
        assert r - goal > F(1, 10 ** 6)
        print("  gamma=1/%d^2  ratio=%.7f > %s  (margin %.2e)" % (root, r, goal, float(r - goal))); n += 1

    print("== 2. deficit branch: e_max(kappa) certified rows (gamma=1e-10, root=1e5)")
    rows = [  # kappa, (z,y,lam,t)*1e5 from deficit_table.py, claimed lower bound for e_max
        (F(0), (50936, 75461, 15762, 6757), F("0.13890")),
        (F(1, 400), (50691, 75344, 27133, 0), F("0.14062")),
        (F(1, 200), (50033, 74999, 27312, 0), F("0.14239")),
        (F(1, 100), (48800, 74438, 27648, 0), F("0.14595")),
        (F(1, 40), (46560, 73299, 28295, 0), F("0.15670")),
        (F(1, 20), (41032, 70493, 27440, 0), F("0.17484")),
        (F(1, 10), (34486, 67211, 26257, 0), F("0.21227")),
        (F(1, 8), (34504, 67171, 26257, 0), F("0.23112")),
        (F(3, 20), (34483, 67219, 26257, 0), F("0.24998")),
    ]
    for kappa, data, goal in rows:
        z, y, lam, t = (F(v, 100000) for v in data)
        r = deficit(z, y, lam, t, 100000, kappa)
        ok = r > goal
        print("  kappa=%-6s e_max >= %.7f  claimed %s  %s" % (kappa, r, float(goal), "OK" if ok else "FAIL"))
        assert ok; n += 1

    print("== 3. deficit branch at exact quarter: kappa* certificates")
    for root, kap, data in [(100000, F("0.1501"), (34491, 67200, 26252, 0))]:
        z, y, lam, t = (F(v, 100000) for v in data)
        r = deficit(z, y, lam, t, root, kap)
        print("  gamma=1e-10 kappa=%s  e_max=%.7f  (>1/4: %s)" % (kap, r, r > F(1, 4))); assert r > F(1, 4); n += 1
    # gamma = 1/120000: sqrt(gamma) <= 1/346.41 ; use root = 34641/100 (root^2 = 1199.99.. *100) -> b0 upper bound
    root = F(34641, 100)  # (346.41)^2 < 120000, so b0 = 2.867/root >= 2.867*sqrt(1/120000)
    assert root * root < 120000
    kap = F("0.1563"); z, y, lam, t = (F(v, 100000) for v in (34491, 67200, 26252, 0))
    r = deficit(z, y, lam, t, root, kap)
    print("  gamma=1/120000 kappa=%s e_max=%.7f (>1/4: %s)" % (kap, r, r > F(1, 4))); assert r > F(1, 4); n += 1

    print("== 4. ceiling constants and witness W1")
    L0max = q * F("0.4") * c1
    pooled_ceiling = F(1, 3) - F(3, 5) * B + L0max  # numerator bound; denominators >= 1-b0, ratio decreasing in b0
    print("  pooled family: ratio <= %.6f < 1/4" % pooled_ceiling); assert pooled_ceiling < F(1, 4); n += 1
    # identity behind min_y (j/8 + h/4) = 7/72 at y = 1/2
    for i in range(0, 2001):
        y = F(i, 1000)
        lhs = jy(y) / 8 + hy(y) / 4 - F(7, 72)
        assert (4 + 2 * y * y) / (4 + y) ** 2 - F(2, 9) == 4 * (2 * y - 1) ** 2 / (9 * (4 + y) ** 2)
        assert lhs >= 0
    n += 1
    gap_gini = -F(5, 24) + F(3, 5) * B - L0max + F(7, 72)
    print("  W1 vs Gini family: LHS-RHS >= %.6f > 0" % gap_gini); assert gap_gini > 0; n += 1
    pooled_rhs = F(1, 3) - F(3, 5) * B + L0max + F(1, 10) * (B - F(1, 8)) - F(7, 72)
    print("  W1 vs pooled family: RHS <= %.6f < e = 1/4" % pooled_rhs); assert pooled_rhs < F(1, 4); n += 1
    # random admissible tuples: evaluate the actual inequalities at W1 exactly
    rng = random.Random(1157003); tested = 0
    e, SD, rR, rD = F(1, 4), F(1, 8), F(3, 8), F(1, 8)
    while tested < 3000:
        z = F(rng.randint(1, 999), 1000); y = F(rng.randint(1, 999), 1000)
        lam = F(rng.randint(1, 400), 1000); t = F(rng.randint(0, 180), 1000) * rng.choice([0, 1])
        sigma = jy(y); a = sigma * (1 - z) ** 2 / 2; beta = sigma - a
        try:
            A, k, eta = reserve(a, lam, t)
        except AssertionError:
            continue
        if beta - a <= 0: continue
        rhs = A - t * e / 2 - a * rR - beta * rD - e * hy(y)
        assert k * SD >= rhs, (z, y, lam, t)
        # pooled form (t = 0 only) with best possible g0 <= a and r_RD <= r_D
        if t == 0:
            g = min(a, F("0.04"))
            assert e >= A - a * rR - beta * rD + g * rD - e * hy(y)
        # rho > 0 variant of Gini (6): extra -k h_D loss, gain g_* r_RD with g_* <= eta(.36-2a)/2, r_RD <= r_D
        gst = eta * (F("0.36") - 2 * a) / 2
        assert k * SD >= rhs - k * (e - SD) + gst * rD
        tested += 1
    print("  W1 satisfies Gini (6) [rho=0] and pooled (6) at %d random admissible tuples" % tested); n += 1
    # other inequalities at W1
    f4 = lambda d: d * (4 - d) / (4 + d)
    assert SD + e * f4(F(1, 2)) >= F("0.18838")  # label cycles (13) unmarked, r = e/2
    assert SD - (F(1, 3) - SD) <= 2 * (e - rD)    # tip costs (21)
    assert F(1, 3) - SD >= F(1, 12) + F(3, 10 ** 7)  # minority refinement (1)
    hW = F(3, 8)
    assert F(1, 3) - SD >= F(1, 3) - e + hW / 4  # cyclic parity (8) as stated, Pi = 0
    assert F(1, 3) - SD >= F(1, 3) - e + hW / 3  # refined parity (section 4.1), Pi = 0 (equality)
    assert e - SD >= hW / 3                       # kappa >= (h - Pi)/3
    assert (F(1, 3) - SD) / (1 - e) <= F("0.44853")  # private probes cap on low-multiplicity list
    print("  W1 also satisfies label-cycles (13), tip-costs (21), minority-refinement (1), parity (8), private-probe cap"); n += 1
    # refined parity, pointwise: arc 1 agrees, arcs 2,3 fail (non-monochromatic cycle)
    grid = [F(i, 20) for i in range(21)]
    for d1 in grid:
        for d2 in grid:
            for d3 in grid:
                assert d1 * d2 + d2 * d3 + d3 * d1 <= F(3, 2) * (d2 + d3)
    assert F(1) * 1 + 1 * 1 + 1 * 1 == F(3, 2) * 2  # tightness at D = 1 on the whole cycle
    print("  refined parity pointwise inequality D1D2+D2D3+D3D1 <= 3/2 (D2+D3) on 9261 grid points (tight)"); n += 1
    print("all %d certificate groups passed" % n)


if __name__ == "__main__":
    main()
