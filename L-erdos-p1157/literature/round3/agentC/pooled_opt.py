"""Agent C (round 3): re-optimisation of the pooled-charge deletion fraction (7).

Reimplements, from pooled-charge.md sections 3-4 and gini-signs.md section 4 (t=0, rho=0),
the scalar map (z0, y, lam, g0) -> lower bound on liminf e, and maximises it.
Floating point search only; exact certification is in pooled_cert.py.
Python 3.9 stdlib only.
"""
import math, random, sys

C = .2432; B = (1 + C) / 6; q = .6525


def vertex_eta(alpha, lam):
    """Available reserve eta of gini-signs section 4 with t=0, rho=0 (None if infeasible)."""
    t = 0.0
    b = .60 - alpha; W = b + .20; k = 1.0
    a = q * lam; ell = 2 * a * C; d = ell * ell / (4 * a)
    Z = lambda w: k - lam - w
    K = lambda w: (w - t) / 6 - ell - .26 * Z(w)
    if not (0 < alpha <= .1 and lam > 0): return None
    if not (Z(W) >= -.1 and K(b) <= 0 and ell <= (b - t) / 6 and 2 * (t + d / B) < b):
        return None
    hp = 25 * max(0, K(W)) ** 2 / (4 * a + 2.24 * max(0, Z(W))) + 50 / 3 * max(0, -Z(W))
    hm = max(d / (b - t) ** 2, (B * t + d) / b ** 2)
    eta = B - 2 * max(hp / 4, hm * b * b / (.36 - 2 * alpha))
    return eta if eta >= 0 else None


def bound(z, y, lam, g, gamma):
    if not (0 < z < 1 and 0 < y < 1 and 0 < g <= .04): return -1
    sigma = 32 / (4 + y) ** 2 - 1
    J = 8 * y * y / (4 + y) ** 2
    a = (sigma - g) * (1 - z) ** 2 / 2
    beta = sigma - a
    M = beta - a - g
    if not (0 < a <= .1 and g <= a and M > 0 and 2 * g <= z * (beta - a)): return -1
    eta = vertex_eta(a, lam)
    if eta is None or eta <= 0: return -1
    eta = min(eta, B)
    A = 1 / 3 - B * (.60 - a) + q * lam * (C * C - .0485)
    b0 = 2.867 * math.sqrt(gamma)
    den = 1 + M / (2 - z) + J - b0
    if den <= 0: return -1
    r = (A - a / 2 - b0) / den
    # e0 must exceed r (we take e0=r+tiny) and satisfy g*sqrt(e0) <= .08 eta
    if g * math.sqrt(r) > .08 * eta: return -1
    return r


def optimise(gamma, start, iters=200000, seed=1):
    rng = random.Random(seed)
    x = list(start); fx = bound(*x, gamma)
    step = [.01, .01, .01, .002]
    for it in range(iters):
        s = 1.0 if it < iters / 2 else .1
        y = [xi + rng.gauss(0, si * s) for xi, si in zip(x, step)]
        fy = bound(*y, gamma)
        if fy > fx:
            x, fx = y, fy
    return x, fx


if __name__ == "__main__":
    rows = [(1e-10, (.53505, .76757, .24305, .02977)),
            (1e-6, (.54027, .77024, .24165, .03015)),
            (1 / 40000, (.56167, .78085, .23619, .03170)),
            (1 / 10000, (.57256, .78656, .23345, .03319)),
            (1 / 2500, (.60403, .78332, .23208, .02895))]
    for gamma, st in rows:
        f0 = bound(*st, gamma)
        best = (st, f0)
        for seed in range(4):
            x, fx = optimise(gamma, st, iters=60000, seed=seed)
            if fx > best[1]: best = (x, fx)
        print("gamma=%g published-params %.6f  optimised %.7f at %s" %
              (gamma, f0, best[1], ["%.5f" % v for v in best[0]]))
        sys.stdout.flush()
