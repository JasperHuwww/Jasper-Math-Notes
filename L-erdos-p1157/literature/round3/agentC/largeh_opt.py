"""Agent C (round 3): the large-h branch inside the Gini-signs scalar family.

Gini signs (6) with rho = g_* = 0 (no h_D loss) gives a LOWER bound on the deleted score
    k S_D >= A - t e/2 - (alpha r_R + beta r_D) - e J - b0 p,
and opposite charge (8) bounds alpha r_R + beta r_D <= alpha/2 + K e (g_* = 0).
Common cut rates (8) (cyclic parity charge, K_+^Y = o(1)) gives, after the bookkeeping
discussed in arbitrary-deletion.md section 4, the UPPER bound S_D <= e - h/4.
Together:  e (1 - t + K + J - b0) >= A - alpha/2 - b0 + k h/4.
This script maximises the resulting e_max(h) over the parameters and reports the
h needed to beat the pooled-charge record and the h needed for e = 1/4.
Floating point (NUMERICAL EVIDENCE); the ceiling argument in the note is exact.
"""
import math, random

C = .2432; B = (1 + C) / 6; q = .6525


def price(alpha, lam, t):
    b = .60 - alpha; W = b + .20; k = 1 - 1.5 * t
    a = q * lam; ell = 2 * a * C; d = ell * ell / (4 * a)
    Z = lambda w: k - lam - w
    K = lambda w: (w - t) / 6 - ell - .26 * Z(w)
    if not (0 < alpha <= .1 and t >= 0 and k > 0 and lam > 0): return None
    if not (Z(W) >= -.1 and K(b) <= 0 and ell <= (b - t) / 6 and 2 * (t + d / B) < b): return None
    hp = 25 * max(0, K(W)) ** 2 / (4 * a + 2.24 * max(0, Z(W))) + 50 / 3 * max(0, -Z(W))
    hm = max(d / (b - t) ** 2, (B * t + d) / b ** 2)
    eta = B - 2 * max(hp / 4, hm * b * b / (.36 - 2 * alpha))
    if eta < 0: return None
    return (1 - t) / 3 - B * (b - t) + a * (C * C - .0485), k


def emax(x, h, gamma):
    z, y, lam, t = x
    if not (0 < z < 1 and 0 < y < 1): return -1
    sigma = 32 / (4 + y) ** 2 - 1
    J = 8 * y * y / (4 + y) ** 2
    alpha = sigma * (1 - z) ** 2 / 2
    beta = sigma - alpha
    M = beta - alpha
    if M <= 0: return -1
    P = price(alpha, lam, t)
    if P is None: return -1
    A, k = P
    b0 = 2.867 * math.sqrt(gamma)
    den = 1 - t + M / (2 - z) + J - b0
    if den <= 0: return -1
    return (A - alpha / 2 - b0 + k * h / 4) / den


def opt(h, gamma, seed=0, iters=40000):
    rng = random.Random(seed)
    x = [.53, .77, .24, .0]; fx = emax(x, h, gamma)
    if fx < 0:
        x = [.5, .75, .2, 0.0]; fx = emax(x, h, gamma)
    st = [.02, .02, .02, .01]
    for i in range(iters):
        s = 1 if i < iters // 2 else .1
        y = [a + rng.gauss(0, b * s) for a, b in zip(x, st)]
        y[3] = max(0.0, y[3])
        fy = emax(y, h, gamma)
        if fy > fx: x, fx = y, fy
    return x, fx


if __name__ == "__main__":
    gamma = 1e-10
    for h in [0, 1e-3, .01, .02, .05, .1, .2, .3, .4, .5]:
        best = max((opt(h, gamma, s) for s in range(3)), key=lambda r: r[1])
        print("h=%-6g e_max=%.6f params(z,y,lam,t)=%s" % (h, best[1], ["%.4f" % v for v in best[0]]))
