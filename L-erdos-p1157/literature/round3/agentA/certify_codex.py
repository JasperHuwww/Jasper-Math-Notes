"""Agent A (round 3) -- exact certificate for the *scalar-optimal* version of the Codex
framework (minority-refinement.md sections 2-5 with NO structural change), i.e. the same
inequalities as the source, but solved optimally instead of through the split .01/.04,
the multiplier 18, the linearisation d<=16M+2r and the bound alpha<=18r:

  (5)   u(1/4-u)/2 <= M + r sqrt(u)/4                  every label
  phi_s <= (1/4-u)^2 + 2M + r/8                          J labels  (J = {u >= theta})
  E_{s notin J} M <= r^2/2  and  E_{s in J} M <= r^2/2   (separately, as in the source)
  alpha^2/32 <= (1+32 alpha) E_J phi                      (common-cut-rates (6))
  excess >= 2 phi_b0((1-alpha)/2)/(1.6-b0) - 2 mu - r^2

Usage: python3 certify_codex.py R2 GAMDEN TARGET     (r^2=4h, gamma=1/GAMDEN)
       python3 certify_codex.py frontier
Floating point only chooses multipliers; all checks are exact (fractions.Fraction).
"""
import math
import sys
from fractions import Fraction as F
from certify import sqrt_up, frac, phi_lo, A1_rig, A2_rig, g5f


def float_alpha_infeasible(r, alpha, theta, NDg=300):
    """float search for (c2,kappa) with c2*Bud - kappa a^2/32 + a*A2' < 0."""
    bud = r * r / 2
    K = 1 + 32 * alpha
    dg = [(0.25 - theta) * k / NDg for k in range(NDg + 1)]
    gd = [max(0.0, g5f(0.25 - d, 0.0, r)) for d in dg]
    best = (float('inf'), None)
    for kap in [1.0]:
        for f in [1.0005 * 1.03 ** k for k in range(160)]:
            c2 = f * 2 * kap * K
            A2 = max(kap * K * (d * d + r / 8) - (c2 - 2 * kap * K) * g for d, g in zip(dg, gd))
            v = c2 * bud - kap * alpha * alpha / 32 + alpha * A2
            if v < best[0]:
                best = (v, (c2, kap))
    return best


def float_c1(r, theta, NU=600):
    bud = r * r / 2
    ug = [theta * (k / NU) ** 2 for k in range(NU + 1)]
    gu = [max(0.0, g5f(u, 0.0, r)) for u in ug]
    best = (float('inf'), None)
    for k in range(400):
        c = 8.2 * 1.01 ** k
        v = c * bud + max(u - c * g for u, g in zip(ug, gu))
        if v < best[0]:
            best = (v, c)
    return best[1]


def certify(r2, gden, target, xth=F(3535, 10000), verbose=True):
    r2, target = F(r2), F(target)
    r = sqrt_up(r2)
    assert r * r == r2
    rf = float(r)
    theta = float(xth) ** 2
    b0u = F(2867, 1000) * sqrt_up(F(1, gden)) if gden else F(0)
    bud = r2 / 2
    c1 = frac(float_c1(rf, theta), 10 ** 6)
    A1 = A1_rig(c1, F(0), r, xth)
    mu_ub_base = c1 * bud + A1           # mu <= c1 Bud + (1-alpha) A1, A1>=0
    # alpha intervals: find alpha* above which infeasible (certified), below use excess
    stats = {'infeasible_from': None, 'pieces': 0}

    def piece(a1, a2, depth):
        t = (1 - a2) / 2
        mu_ub = c1 * bud + (1 - a1) * A1
        ex = 2 * phi_lo(t, b0u) / (F(16, 10) - b0u) - 2 * mu_ub - r2
        if ex > target:
            stats['pieces'] += 1
            return True
        v, ch = float_alpha_infeasible(rf, float(a2), theta)
        c2, kap = frac(ch[0] * 1.0001, 10 ** 6), F(1)
        K1, K2 = 1 + 32 * a1, 1 + 32 * a2
        if c2 < 2 * kap * K2:
            c2 = 2 * kap * K2
        A2 = A2_rig(c2, kap, K1, K2, a1, a2, F(0), r, xth, phieps=r, lin=False)
        val = c2 * bud - kap * a1 * a1 / 32 + (a2 * A2 if A2 >= 0 else a1 * A2)
        if val < 0:
            stats['pieces'] += 1
            if stats['infeasible_from'] is None or a1 < stats['infeasible_from']:
                stats['infeasible_from'] = a1
            return True
        if depth >= 12:
            if verbose:
                print('    fail at alpha in [%.6f,%.6f]: excess bound %.4e, dual %.3e'
                      % (a1, a2, float(ex), float(val)))
            return False
        am = (a1 + a2) / 2
        return piece(a1, am, depth + 1) and piece(am, a2, depth + 1)

    cuts = [F(k, 200) for k in range(201)]
    ok = all(piece(a1, a2, 0) for a1, a2 in zip(cuts, cuts[1:]))
    infeasible_from = stats['infeasible_from']
    if verbose:
        print('  Codex-framework scalar optimum: r^2=%s (h=%s) gamma=1/%s target>%s : %s'
              '  (c1=%.4f, A1/r^2=%.4f, mu<=%.4f r^2, alpha infeasible from %s)'
              % (r2, r2 / 4, gden, target, 'CERTIFIED' if ok else 'NOT certified',
                 float(c1), float(A1 / r2), float(mu_ub_base / r2),
                 float(infeasible_from) if infeasible_from is not None else None))
    return ok


FRONTIER_CODEX = [   # (r^2 = 4h, gamma denominator, certified excess)
    ('121/25000000', 120000, '0.00105'),      # h=1.21e-6 (item 637 hypothesis)
    ('49/4000000', 120000, '0.000405'),       # h=3.0625e-6 (candidate A point)
    ('49/4000000', 1000000000, '0.0018'),
    ('1/62500', 1000000, '0.0013'),           # h=4e-6 (candidate B point)
    ('1/40000', 40000000, '0.0006'),          # h=6.25e-6 (candidate C point)
    ('1/40000', 1000000000, '0.0007'),
    ('729/25000000', 1000000000000, '0.00005'),   # h=7.29e-6
    ('121/4000000', 1000000000000, '0.00002'),    # h=7.5625e-6
]

if __name__ == '__main__':
    if sys.argv[1] == 'frontier':
        res = [certify(F(a), g, F(t)) for a, g, t in FRONTIER_CODEX]
        print('ALL CERTIFIED' if all(res) else 'SOME NOT CERTIFIED')
    else:
        certify(F(sys.argv[1]), int(sys.argv[2]), F(sys.argv[3]))
