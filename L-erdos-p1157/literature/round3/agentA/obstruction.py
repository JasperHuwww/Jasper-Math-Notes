"""Agent A (round 3) -- [RELAXATION OBSTRUCTION] certificates (exact rationals).

Exhibits explicit finite label configurations that satisfy every inequality of a
relaxation and leave a NEGATIVE excess bound even at gamma -> 0 (b0 = 0).  This shows
that the relaxation (with the stated fixed J-threshold theta) cannot certify that h.
It says nothing about the true host problem: the configurations need not come from any
partial Latin square.

  python3 obstruction.py refined R2       # refined relaxation of certify.py, theta=.3535^2
  python3 obstruction.py codex R2         # scalar-optimal Codex relaxation (certify_codex.py)
Floating point only proposes the configuration; feasibility and the sign of the excess
are then checked exactly (u-values are squares of rationals, so sqrt(u) is exact).
"""
import math
import sys
from fractions import Fraction as F
from certify import sqrt_up, Delta
import explore


def ratsq(x, den=10 ** 6):
    """rational y^2 close to x>=0 with y rational."""
    y = F(round(math.sqrt(max(x, 0.0)) * den), den)
    return y


def g_exact(y, eps, rho):
    u = y * y
    return u * (F(1, 4) - u) / 2 - (u * eps + y * rho) / 4


def verify(r, eps, rho, xth, atoms_nonJ, atoms_J, mode):
    """atoms: lists of (weight, y) with u=y^2; M set to max(0,g) (minimal).  Exact checks."""
    r2 = r * r
    theta = xth * xth
    nu = eps * eps + rho * rho
    assert nu <= r2
    if mode == 'refined':
        bud_tot = r2 / 2 - nu / 4
    else:
        bud_tot = r2 / 2
    alpha = sum(w for w, y in atoms_J)
    assert alpha + sum(w for w, y in atoms_nonJ) == 1
    for w, y in atoms_nonJ:
        assert w >= 0 and y * y < theta
    for w, y in atoms_J:
        assert w >= 0 and theta <= y * y <= F(1, 4)
    Mn = [(w, y, max(F(0), g_exact(y, eps, rho))) for w, y in atoms_nonJ]
    MJ = [(w, y, max(F(0), g_exact(y, eps, rho))) for w, y in atoms_J]
    EMn = sum(w * m for w, y, m in Mn)
    EMJ = sum(w * m for w, y, m in MJ)
    if mode == 'refined':
        assert EMn + EMJ <= bud_tot, 'budget'
    else:
        assert EMn <= bud_tot and EMJ <= bud_tot, 'budgets'
    K = 1 + 32 * alpha
    phieps = eps / 8 if mode == 'refined' else r / 8
    Phi = sum(w * ((F(1, 4) - y * y) ** 2 + phieps + 2 * m) for w, y, m in MJ)
    Ed = sum(w * (F(1, 4) - y * y) for w, y, m in MJ)
    if mode == 'refined':
        cnt_ok = alpha * alpha / 16 <= K * Phi + alpha * Ed / 4
    else:
        cnt_ok = alpha * alpha / 32 <= K * Phi
    assert cnt_ok, 'two-label count'
    mu = sum(w * y * y for w, y, m in Mn)
    t = (1 - alpha) / 2
    sq = 2 * t * t * Delta(t) / F(16, 10)           # b0 = 0: the most favourable gamma
    excess_bound = sq - 2 * mu - r2
    return alpha, mu, excess_bound


def build(mode, r2):
    r2 = F(r2)
    r = sqrt_up(r2)
    assert r * r == r2
    rf = float(r)
    xth = F(3535, 10000)
    th = float(xth) ** 2
    # float search for the worst (eps,rho,alpha)
    best = None
    if mode == 'refined':
        cands = []
        for k in range(61):
            a = -math.pi / 2 + math.pi * k / 60
            for sc in (1.0, 0.97, 0.94, 0.9, 0.85, 0.8):
                cands.append((rf * sc * math.sin(a), rf * sc * math.cos(a)))
        for e, p in cands:
            w = explore.worst_for(rf, 0.0, e, p, e / 8, rf * rf / 2 - (e * e + p * p) / 4, th,
                                  True, True, NU=300, ND=200, nalpha=400, amax=0.999)
            if best is None or w[0] < best[0]:
                best = (w[0], e, p, w[1][0])
    else:
        w = explore.worst_for(rf, 0.0, 0.0, rf, rf / 8, rf * rf / 2, th, False, False,
                              NU=300, ND=200, nalpha=600, amax=0.999)
        best = (w[0], 0.0, rf, w[1][0])
    print('  float worst: excess %.3e eps=%.5f rho=%.5f alpha=%.4f' % best)
    ex, e, p, al = best
    # exact eps,rho inside the disk
    eps = F(round(e * 10 ** 7), 10 ** 7)
    rho = F(round(p * 10 ** 7), 10 ** 7)
    while eps * eps + rho * rho > r2:
        rho -= F(1, 10 ** 7)
    if mode == 'codex':
        eps, rho = F(0), r
    ef, pf = float(eps), float(rho)
    # adversary atoms from the hulls, then try a small grid of alpha around the float value
    for da in [0.0] + [s * 0.0005 * k for k in range(1, 40) for s in (-1, 1)]:
        a = al + da
        if not 0 < a < 1:
            continue
        P = primal_mode(rf, ef, pf, th, a, mode)
        if P is None:
            continue
        try:
            res = exact_from_primal(r, eps, rho, xth, a, P, mode)
        except AssertionError:
            continue
        if res is not None and res[2] < 0:
            return res, (eps, rho)
    return None, (eps, rho)


def primal_mode(r, eps, rho, th, alpha, mode, NU=3000, ND=3000):
    g5 = explore.g5
    if mode == 'refined':
        bud = r * r / 2 - (eps * eps + rho * rho) / 4
        pe, lin, need = eps / 8, True, alpha / 16
    else:
        bud = r * r / 2
        pe, lin, need = r / 8, False, alpha / 32
    ug = [th * (k / NU) ** 2 for k in range(NU)]
    pts = {(max(0.0, g5(u, eps, rho)), u): u for u in ug}
    U = explore.upper_hull(list(pts))
    dg = [(0.25 - th) * k / ND for k in range(ND + 1)]
    K = 1 + 32 * alpha
    pd = {}
    for d in dg:
        m = max(0.0, g5(0.25 - d, eps, rho))
        pd[(m, K * (d * d + pe + 2 * m) + (alpha * d / 4 if lin else 0.0))] = d
    W = explore.upper_hull(list(pd))
    m2 = explore.hull_inverse(W, need, 2 * K)
    if mode == 'refined':
        m1 = (bud - alpha * m2) / (1 - alpha)
    else:
        if alpha * m2 > bud:
            return None
        m1 = bud / (1 - alpha)
    if m1 < 0:
        return None

    def bracket(h, x):
        for p, q in zip(h, h[1:]):
            if p[0] <= x <= q[0]:
                return p, q
        return None
    bu, bw = bracket(U, m1), bracket(W, m2)
    if bu is None or bw is None:
        return None
    return dict(m1=m1, m2=m2, U=bu, W=bw, Wd=[pd[q] for q in bw])


def exact_from_primal(r, eps, rho, xth, alpha_f, P, mode):
    """rationalise: nonJ atoms at u=U-hull bracket points, J atoms at d=W bracket points."""
    alpha = F(round(alpha_f * 10 ** 6), 10 ** 6)
    (m_a, u_a), (m_b, u_b) = P['U']
    (n_c, _), (n_d, _) = P['W']
    d_c, d_d = P['Wd']
    # nonJ weights (conditional): split so that E M = m1 ; J weights so that E M = m2 (shrunk)
    ya, yb = ratsq(u_a), ratsq(u_b)
    if yb * yb >= xth * xth:
        yb = xth - F(1, 10 ** 6)
    yc = ratsq(0.25 - d_c)
    yd = ratsq(0.25 - d_d)
    if yd < xth:
        yd = xth
    if yc * yc > F(1, 4):
        yc = F(1, 2)
    m1, m2 = P['m1'], P['m2']
    lam1 = 0.0 if m_b == m_a else min(1.0, max(0.0, (m1 - m_a) / (m_b - m_a)))
    lam2 = 0.0 if n_d == n_c else min(1.0, max(0.0, (m2 - n_c) / (n_d - n_c)))
    # small safety factors on the M-consuming atoms to keep the budget exact
    for shrink in (F(1), F(999, 1000), F(995, 1000), F(99, 100)):
        l1 = F(round(lam1 * 10 ** 6), 10 ** 6) * shrink
        l2 = F(round(lam2 * 10 ** 6), 10 ** 6)
        for bump in (F(1), F(1001, 1000), F(1005, 1000), F(101, 100)):
            l2b = min(F(1), l2 * bump)
            nonJ = [((1 - alpha) * (1 - l1), ya), ((1 - alpha) * l1, yb)]
            J = [(alpha * (1 - l2b), yc), (alpha * l2b, yd)]
            try:
                return verify(r, eps, rho, xth, nonJ, J, mode) + (nonJ, J)
            except AssertionError:
                continue
    return None


if __name__ == '__main__':
    mode, r2 = sys.argv[1], F(sys.argv[2])
    res, (eps, rho) = build(mode, r2)
    if res is None:
        print('no exact obstruction found at r^2=%s (%s)' % (r2, mode))
    else:
        alpha, mu, exb, nonJ, J = res
        print('[RELAXATION OBSTRUCTION] %s relaxation, theta=.3535^2, r^2=%s (h=%s), gamma->0:'
              % (mode, r2, r2 / 4))
        print('  eps=%s rho=%s alpha=%s mu=%.4e (=%.3f r^2) excess bound=%.4e < 0'
              % (eps, rho, alpha, float(mu), float(mu / r2), float(exb)))
        print('  nonJ atoms (weight, sqrt u):', [(str(w), str(y)) for w, y in nonJ])
        print('  J atoms    (weight, sqrt u):', [(str(w), str(y)) for w, y in J])
