"""Agent A (round 3) -- exact rational certificates for the conditional quarter-deletion
theorem (minority-refinement.md sections 2-5).  Python 3.9 stdlib only.

  python3 certify.py candidates      # Part 1: Codex candidates A, B, C (Codex framework)
  python3 certify.py point R2 GAMDEN TARGET [THETA]
                                      # Part 2: one point of the refined relaxation:
                                      #   r^2 = 4h = R2 (Fraction string), gamma = 1/GAMDEN,
                                      #   claimed normalized excess > TARGET
  python3 certify.py frontier        # Part 2 for every point in FRONTIER

Every inequality that enters a theorem parameter is checked in fractions.Fraction.
Square roots enter only through rational upper/lower bounds (math.isqrt).
Floating point is used ONLY to *choose* multipliers / split points; each choice is
then verified exactly, so a bad float choice can only make a check fail, never pass.

Part 2 relaxation (see optimization-frontier.md, section 4), at exact quarter
deletion, r^2 = 4h.  Unknowns: eps (= 1/2 - source density), rho (row-degree sd*2),
nu = eps^2 + rho^2 <= r^2, alpha = |J|/n, per-label (u_s, M_s).
  (5c)  u(1/4-u)/2 <= M + (u*eps + sqrt(u)*rho)/4           every label
  (phi) phi_s = (1/4-u)^2 + eps/8 + 2 M                       J labels
  (bud) E_s M_s <= r^2/2 - nu/4
  (cnt) alpha^2/16 <= (1+32 alpha) E_J phi + (alpha/4) E_J d   (d = 1/4-u)
  (exc) excess >= 2 phi_b0((1-alpha)/2)/(1.6-b0) - 2 mu - r^2,  mu = E_s 1[u<theta] u
Weak duality with multipliers c (bud) and kappa (cnt):
  mu <= c*Bud - kappa*alpha^2/16 + (1-alpha) A1 + alpha A2,
  A1 = sup_{u<theta} u - c (g(u))_+ ,
  A2 = sup_{u>=theta} kappa K (d^2+eps/8) + kappa alpha d/4 - (c-2 kappa K)(g(u))_+ ,
  g(u) = u(1/4-u)/2 - (u eps + sqrt(u) rho)/4,  K = 1+32 alpha,  c >= 2 kappa K.
"""
import math
import sys
from fractions import Fraction as F


# ----------------------------------------------------------------- rational helpers
def sqrt_up(x, den=10 ** 12):
    x = F(x)
    k = math.isqrt(x.numerator * den * den // x.denominator)
    v = F(k, den)
    if v * v < x:
        v = F(k + 1, den)
    assert v >= 0 and v * v >= x
    return v


def sqrt_lo(x, den=10 ** 12):
    x = F(x)
    k = math.isqrt(x.numerator * den * den // x.denominator)
    v = F(k, den)
    assert v * v <= x
    return v


def frac(x, den=10 ** 9):
    """rational approximation of a float (no rigour needed: used for choices only)."""
    return F(round(x * den), den)


def Delta(t):
    return 2 * t * t / (36 + 3 * t)


def phi_lo(t, b0u):
    v = t * t * (Delta(t) - b0u)
    return v if v > 0 else F(0)


# ============================================================ Part 1: candidates
def part1():
    """Codex candidates: r^2=4h, split .04, mu<=15 r^2, alpha bound from (7),
    excess >= 2t^2[2t^2/(36+3t)-b]/(1.6-b) - 31 r^2 with t=(1-alpha)/2."""
    ok_all = True
    print('Part 1: candidates in the Codex framework (minority-refinement (5)-(7), section 5)')
    for name, h, gden, ab, claim in (('A', F('3.0625e-6'), 120000, F('0.10'), F('0.00027')),
                                     ('B', F('4e-6'), 1000000, F('0.15'), F('0.001')),
                                     ('C', F('6.25e-6'), 40000000, F('0.32'), F('0.00006'))):
        r2 = 4 * h
        r = sqrt_up(r2)
        assert r * r == r2, 'r is exact here'
        # (6) at split .04: excess function (-1.25+9u)u + 4.5 r sqrt(u) <= 0 on [.04,1/8]
        # (concave in u after dividing by u: 1.25-9u-4.5r/sqrt(u)); endpoints:
        e1 = F(125, 100) - 9 * F(4, 100) - F(9, 2) * r / F(2, 10)          # u=.04, sqrt=.2
        e2 = F(125, 100) - F(9, 8) - F(9, 2) * r * sqrt_up(8)              # u=1/8
        small = F(81, 4) / (4 * F(89, 100))                                 # (4.5)^2/(4*.89)
        mu_coef = 9 + small
        c1 = e1 >= 0 and e2 >= 0 and mu_coef <= 15
        # (7): G(a) = a^2/32 - (1+32a)(P+aQ) > 0 for all a >= alpha_b
        P = (2 + 16 * r) * r2
        Q = r / 8 + 4 * r2
        lead = F(1, 32) - 32 * Q
        vertex = (32 * P + Q) / (2 * lead)
        G = ab * ab / 32 - (1 + 32 * ab) * (P + ab * Q)
        c2 = lead > 0 and ab >= vertex and G > 0
        # largest root (for the report only)
        disc = (32 * P + Q) ** 2 + 4 * lead * P
        root = float(((32 * P + Q) + sqrt_up(disc)) / (2 * lead))
        # excess at t=(1-alpha_b)/2, b upper bound
        b = F(2867, 1000) * sqrt_up(F(1, gden))
        t = (1 - ab) / 2
        ex = 2 * t * t * (Delta(t) - b) / (F(16, 10) - b) - 31 * r2
        ex_exact_mu = 2 * t * t * (Delta(t) - b) / (F(16, 10) - b) - (2 * mu_coef + 1) * r2
        c3 = ex > claim and Delta(t) > b
        ok = c1 and c2 and c3
        ok_all &= ok
        print('  %s: h=%s r=%s mu_coef=%.5f (<=15:%s) | alpha-root=%.5f <= alpha_b=%s, G(alpha_b)=%.3e'
              ' | excess>=%.7f (claim %s, margin %.2e) [with mu<=%.4f r^2: %.7f] -> %s'
              % (name, h, r, float(mu_coef), c1, root, ab, float(G), float(ex), claim,
                 float(ex - claim), float(mu_coef), float(ex_exact_mu), 'PASS' if ok else 'FAIL'))
    return ok_all


# ============================================================ Part 2: refined relaxation
def gfun_lo(xa, xb, eps, rho):
    """rigorous lower bound of g(x^2) = x^2(1/4-x^2)/2 - (x^2 eps + x rho)/4 on [xa,xb],
    0<=xa<=xb, xb^2<=1/4, rho>=0."""
    ua, ub = xa * xa, xb * xb
    t1 = ua * (F(1, 4) - ub) / 2
    t2 = (ub * eps if eps >= 0 else ua * eps) / 4
    return t1 - t2 - xb * rho / 4


def g_point(x, eps, rho):
    u = x * x
    return u * (F(1, 4) - u) / 2 - (u * eps + x * rho) / 4


def rig_sup(ub_fun, pt_fun, lo, hi, n0=64, tol=F(1, 10 ** 7), maxit=4000):
    """branch and bound: rigorous upper bound of sup over [lo,hi] of a function, given an
    interval upper bound ub_fun(a,b) and an exact point value pt_fun(x)."""
    step = (hi - lo) / n0
    ints = [(lo + k * step, lo + (k + 1) * step) for k in range(n0)]
    best_lo = max(pt_fun(lo), pt_fun(hi))
    work = [(ub_fun(a, b), a, b) for a, b in ints]
    final_ub = None
    it = 0
    while True:
        it += 1
        work.sort(key=lambda z: z[0], reverse=True)
        top = work[0][0]
        if top - best_lo <= tol or it > maxit:
            final_ub = top
            break
        u, a, b = work.pop(0)
        m = (a + b) / 2
        best_lo = max(best_lo, pt_fun(m))
        work.append((ub_fun(a, m), a, m))
        work.append((ub_fun(m, b), m, b))
        # drop pieces that cannot matter
        work = [w for w in work if w[0] > best_lo - tol] or [(best_lo, a, b)]
    return max(final_ub, best_lo)


def A1_rig(c, eps, rho, xth):
    def ub(a, b):
        gl = gfun_lo(a, b, eps, rho)
        return b * b - c * (gl if gl > 0 else 0)

    def pt(x):
        g = g_point(x, eps, rho)
        return x * x - c * (g if g > 0 else 0)
    return rig_sup(ub, pt, F(0), xth)


def A2_rig(c, kap, K1, K2, a1, a2, eps, rho, xth, phieps=None, lin=True):
    """sup over y in [xth,1/2] (u=y^2>=theta) of
       kap K (d^2+eps/8) + kap alpha d/4 - (c-2 kap K)(g)_+   for K in [K1,K2], alpha in [a1,a2]."""
    cc = c - 2 * kap * K2
    assert cc >= 0
    pe = eps if phieps is None else phieps
    lf = 1 if lin else 0

    def ub(a, b):
        dmax = F(1, 4) - a * a
        dmin = F(1, 4) - b * b
        X = dmax * dmax + pe / 8
        t1 = kap * max(K1 * X, K2 * X)
        t2 = lf * kap * a2 * dmax / 4
        gl = gfun_lo(a, b, eps, rho)
        return t1 + t2 - cc * (gl if gl > 0 else 0)

    def pt(y):   # a valid value at the point (lower estimate of the sup over parameters)
        d = F(1, 4) - y * y
        X = d * d + pe / 8
        g = g_point(y, eps, rho)
        return kap * max(K1 * X, K2 * X) + lf * kap * a2 * d / 4 - cc * (g if g > 0 else 0)
    return rig_sup(ub, pt, xth, F(1, 2))


# ---------------------------------------------------------- float helpers (choices only)
def g5f(u, eps, rho):
    return u * (0.25 - u) / 2 - (u * eps + math.sqrt(u) * rho) / 4


class FloatDual:
    def __init__(self, eps, rho, theta, NU=500, ND=300):
        self.eps, self.rho = eps, rho
        self.ug = [theta * (k / NU) ** 2 for k in range(NU + 1)]
        self.gu = [max(0.0, g5f(u, eps, rho)) for u in self.ug]
        self.dg = [(0.25 - theta) * k / ND for k in range(ND + 1)]
        self.gd = [max(0.0, g5f(0.25 - d, eps, rho)) for d in self.dg]

    def A1(self, c):
        return max(u - c * g for u, g in zip(self.ug, self.gu))

    def A2(self, c, kap, alpha):
        K = 1 + 32 * alpha
        cc = c - 2 * kap * K
        if cc < 0:
            return float('inf')
        e8 = self.eps / 8
        return max(kap * K * (d * d + e8) + kap * alpha * d / 4 - cc * g
                   for d, g in zip(self.dg, self.gd))

    def dual(self, c, kap, alpha, bud):
        # conservative over the alpha-interval [self.a1, alpha] as in check_box
        a1 = self.a1
        A2 = self.A2(c, kap, alpha)
        return c * bud - kap * a1 * a1 / 16 + (1 - a1) * self.A1(c) + \
            (alpha * A2 if A2 >= 0 else a1 * A2)

    def best(self, alpha, bud, start=(12.0, 0.3), a1=None):
        self.a1 = alpha if a1 is None else a1
        K = 1 + 32 * alpha
        lc, lk = math.log(start[0]), math.log(max(start[1], 1e-6))
        def f(lc, lk):
            if lc > 14 or lk > 12 or lc < -5:
                return float('inf')
            if math.exp(lc) < 2 * math.exp(lk) * K:
                return float('inf')
            return self.dual(math.exp(lc), math.exp(lk), alpha, bud)
        # coarse grid first
        bestv = (float('inf'), lc, lk)
        for c in [9, 10, 11, 12, 14, 16, 18, 20, 24, 28, 32, 40, 50, 64, 80, 100, 130, 170, 220, 300, 400, 600]:
            for kf in [0.02, 0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95, 1.0]:
                kap = kf * c / (2 * K)
                v = self.dual(c, kap, alpha, bud)
                if v < bestv[0]:
                    bestv = (v, math.log(c), math.log(kap))
            v = self.dual(c, 0.0, alpha, bud)
            if v < bestv[0]:
                bestv = (v, math.log(c), -50.0)
        v, lc, lk = bestv
        st = 0.3
        while st > 1e-3 and v > -1e-3:
            improved = False
            for dc, dk in ((st, 0), (-st, 0), (0, st), (0, -st), (st, st), (-st, -st), (st, -st), (-st, st)):
                w = f(lc + dc, lk + dk)
                if w < v:
                    v, lc, lk, improved = w, lc + dc, lk + dk, True
            if not improved:
                st /= 2
        kap = math.exp(lk) if lk > -40 else 0.0
        return v, math.exp(lc), kap


# ---------------------------------------------------------- one rigorous box check
def check_box(r, r2, b0u, target, e1, e2, p1, p2, a1, a2, xth, c, kap):
    """returns (ok, info).  Box: eps in [e1,e2], rho in [p1,p2], alpha in [a1,a2]."""
    # nu_min over box (closest point to origin)
    em = F(0) if e1 <= 0 <= e2 else min(abs(e1), abs(e2))
    pm = p1 if p1 > 0 else F(0)
    num = em * em + pm * pm
    if num > r2:
        return True, 'outside disk'
    bud = r2 / 2 - num / 4
    eps_w, rho_w = min(e2, r), min(p2, r)          # worst for g (smallest) and for eps/8
    K1, K2 = 1 + 32 * a1, 1 + 32 * a2
    if c < 2 * kap * K2:
        return False, 'multiplier constraint'
    A1 = A1_rig(c, eps_w, rho_w, xth)
    A2 = A2_rig(c, kap, K1, K2, a1, a2, eps_w, rho_w, xth) if kap > 0 else \
        A2_rig(c, F(0), K1, K2, a1, a2, eps_w, rho_w, xth)
    mu_ub = c * bud - kap * a1 * a1 / 16 + (1 - a1) * max(A1, F(0)) + (a2 * A2 if A2 >= 0 else a1 * A2)
    if mu_ub < 0:
        return True, 'infeasible'
    t = (1 - a2) / 2
    ex = 2 * phi_lo(t, b0u) / (F(16, 10) - b0u) - 2 * mu_ub - r2
    return ex > target, ex


def certify_point(r2, gden, target, xth=F(3535, 10000), NE=8, verbose=True,
                  amax_float=0.999, maxdepth=16):
    r2 = F(r2)
    r = sqrt_up(r2)
    assert r * r == r2, 'choose r^2 a perfect rational square'
    b0u = F(2867, 1000) * sqrt_up(F(1, gden)) if gden else F(0)
    target = F(target)
    stats = dict(boxes=0, infeasible=0, outside=0, maxdepth=0)
    rf = float(r)

    def float_choice(e1, e2, p1, p2, a1, a2):
        eps_w, rho_w = float(min(e2, r)), float(min(p2, r))
        em = 0.0 if e1 <= 0 <= e2 else min(abs(float(e1)), abs(float(e2)))
        num = em * em + float(p1) ** 2
        bud = rf * rf / 2 - num / 4
        FD = FloatDual(eps_w, rho_w, float(xth) ** 2)
        # optimise at alpha=a2 for the kappa-term (conservative side) and a1 elsewhere: use mid
        v, c, kap = FD.best(float(a2), bud, a1=float(a1))
        # rationalise; enforce c >= 2 kap K2 exactly
        cq = frac(c * 1.0005 + 1e-9, 10 ** 6)
        kq = frac(kap, 10 ** 6)
        K2 = 1 + 32 * a2
        if cq < 2 * kq * K2:
            cq = 2 * kq * K2
        return cq, kq

    def rec(e1, e2, p1, p2, a1, a2, depth):
        stats['maxdepth'] = max(stats['maxdepth'], depth)
        cq, kq = float_choice(e1, e2, p1, p2, a1, a2)
        ok, info = check_box(r, r2, b0u, target, e1, e2, p1, p2, a1, a2, xth, cq, kq)
        if ok:
            stats['boxes'] += 1
            if info == 'infeasible':
                stats['infeasible'] += 1
            if info == 'outside disk':
                stats['outside'] += 1
            return True
        if depth >= maxdepth:
            if verbose:
                print('    FAIL box eps[%.5f,%.5f] rho[%.5f,%.5f] alpha[%.4f,%.4f] info=%s'
                      % (e1, e2, p1, p2, a1, a2, info if isinstance(info, str) else float(info)))
            return False
        # split alpha first if alpha-interval is long, else alternate with the eps/rho box
        aw, ew = a2 - a1, e2 - e1
        split_alpha = aw > F(1, 64) or ew <= r / 128 or (aw > F(1, 2048) and depth % 2 == 0)
        if split_alpha:
            am = (a1 + a2) / 2
            return rec(e1, e2, p1, p2, a1, am, depth + 1) and rec(e1, e2, p1, p2, am, a2, depth + 1)
        em, pm = (e1 + e2) / 2, (p1 + p2) / 2
        return all(rec(x1, x2, y1, y2, a1, a2, depth + 1)
                   for x1, x2 in ((e1, em), (em, e2)) for y1, y2 in ((p1, pm), (pm, p2)))

    # initial cover: eps in [-r,r], rho in [0,r], NE x NE/2 boxes; alpha in [0,1] in 16 pieces
    ok_all = True
    step = r / (NE // 2)
    alpha_cuts = [F(k, 16) for k in range(17)]
    for i in range(NE):
        for j in range(NE // 2):
            e1, e2 = -r + i * step, -r + (i + 1) * step
            p1, p2 = j * step, (j + 1) * step
            for a1, a2 in zip(alpha_cuts, alpha_cuts[1:]):
                if not rec(e1, e2, p1, p2, a1, a2, 0):
                    ok_all = False
    if verbose:
        print('  point r^2=%s (h=%s) gamma=1/%s target>%s : %s   stats %s'
              % (r2, r2 / 4, gden, target, 'CERTIFIED' if ok_all else 'NOT certified', stats))
    return ok_all


# Frontier points: (r^2 = 4h, gamma denominator, certified excess target)
FRONTIER = [
]


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'candidates'
    if cmd == 'candidates':
        print('ALL PASS' if part1() else 'SOME FAIL')
    elif cmd == 'point':
        r2, gden, target = F(sys.argv[2]), int(sys.argv[3]), F(sys.argv[4])
        xth = F(sys.argv[5]) if len(sys.argv) > 5 else F(3535, 10000)
        certify_point(r2, gden, target, xth=xth)
    elif cmd == 'frontier':
        res = [certify_point(F(a), g, F(t)) for a, g, t in FRONTIER]
        print('ALL CERTIFIED' if all(res) else 'SOME NOT CERTIFIED')
