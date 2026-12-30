"""Agent A (round 3) -- floating-point exploration of the conditional quarter-deletion
relaxation (minority-refinement.md sections 2-5) and of its coupled refinements.
NUMERICAL EVIDENCE ONLY.  Exact certificates are in certify.py.
Python 3.9 stdlib.  Run: python3 explore.py

Relaxation at exact quarter deletion (s0=0, r^2=4h).  Per label s, u=u_s, M=M_s:
  every label:   u(1/4-u)/2 <= M + (u*eps + sqrt(u)*rho)/4            (5c)
  J (u>=theta):  phi_s = (1/4-u)^2 + eps/8 + 2M                        (identity)
  E_s M_s <= Bud
  two-label count: (alpha/4) E_J u <= (1+32 alpha) Phi   [lhs16]
                   alpha^2/32       <= (1+32 alpha) Phi   [original]
  excess >= 2 phi((1-alpha)/2)/(1.6-b0) - 2 mu - r^2
Flags:
  couple : (eps,rho) free with eps^2+rho^2<=r^2.  Off: the worst of both terms
           simultaneously, i.e. rho=r, eps=0 in (5c) and +r/8 in phi (Codex framework).
  budnu  : Bud = r^2/2 - (eps^2+rho^2)/4.  Off: Bud=r^2/2.
  joint  : one budget for J and non-J labels.  Off: each side gets Bud.
  lhs16  : improved left side of the two-label count.
The adversary problem for fixed (eps,rho,alpha) is solved through upper concave
envelopes (exact for the discretised relaxation, up to grid resolution).
"""
import math


def phi(x, b0):
    return x * x * max(0.0, 2 * x * x / (36 + 3 * x) - b0)


def upper_hull(pts):
    """upper concave hull of points (x,y); returns list sorted by x."""
    pts = sorted(set(pts))
    hull = []
    for p in pts:
        while len(hull) >= 2:
            (x1, y1), (x2, y2) = hull[-2], hull[-1]
            if (x2 - x1) * (p[1] - y1) - (y2 - y1) * (p[0] - x1) >= 0:
                hull.pop()
            else:
                break
        hull.append(p)
    # keep only the nondecreasing part (beyond the max, more M is never forced)
    out = []
    for p in hull:
        if out and p[1] <= out[-1][1]:
            break
        out.append(p)
    return out


def hull_eval(h, x):
    if x <= h[0][0]:
        return h[0][1] if x >= h[0][0] - 1e-18 else None
    for (x1, y1), (x2, y2) in zip(h, h[1:]):
        if x <= x2:
            return y1 + (y2 - y1) * (x - x1) / (x2 - x1)
    return h[-1][1]


def hull_inverse(h, y, slope_tail):
    """min x with hull(x)>=y, where beyond the last point the function grows with slope_tail."""
    if y <= h[0][1]:
        return h[0][0]
    for (x1, y1), (x2, y2) in zip(h, h[1:]):
        if y <= y2:
            return x1 + (y - y1) * (x2 - x1) / (y2 - y1)
    return h[-1][0] + (y - h[-1][1]) / slope_tail


def g5(u, eps, rho):
    return u * (0.25 - u) / 2 - (u * eps + math.sqrt(u) * rho) / 4


def worst_for(r, b0, eps, rho, phieps, bud, theta, joint, lhs16, NU=400, ND=300,
              nalpha=300, amax=0.9):
    ug = [theta * (k / NU) ** 2 for k in range(NU)]          # u < theta
    U = upper_hull([(max(0.0, g5(u, eps, rho)), u) for u in ug])
    dg = [(0.25 - theta) * k / ND for k in range(ND + 1)]
    best = (float('inf'), None)
    for k in range(nalpha + 1):
        alpha = amax * k / nalpha
        K = 1 + 32 * alpha
        pts = []
        for d in dg:
            m = max(0.0, g5(0.25 - d, eps, rho))
            w = K * (d * d + phieps + 2 * m) + (alpha * d / 4 if lhs16 else 0.0)
            pts.append((m, w))
        W = upper_hull(pts)
        need = alpha / 16 if lhs16 else alpha / 32
        m2 = hull_inverse(W, need, 2 * K) if alpha > 0 else 0.0
        if joint:
            rem = bud - alpha * m2
            if rem < 0:
                continue                      # alpha infeasible
            m1 = rem / (1 - alpha)
        else:
            if alpha * m2 > bud:
                continue
            m1 = bud / (1 - alpha)
        mu = (1 - alpha) * hull_eval(U, m1)
        ex = 2 * phi((1 - alpha) / 2, b0) / (1.6 - b0) - 2 * mu - r * r
        if ex < best[0]:
            best = (ex, (alpha, mu / (r * r)))
    return best


def worst(r, b0, couple=True, budnu=True, joint=True, lhs16=True, thetas=(0.125,),
          nang=13, scales=(1.0, 0.85, 0.7, 0.5, 0.3, 0.0), **kw):
    if couple:
        pairs = []
        for k in range(nang):
            th = -math.pi / 2 + math.pi * k / (nang - 1)
            for sc in scales:
                pairs.append((r * sc * math.sin(th), r * sc * math.cos(th)))
        pairs = sorted(set(pairs))
    else:
        pairs = [None]
    res = (float('inf'), None)
    for pr in pairs:
        if pr is None:
            eps, rho, phieps, nu = 0.0, r, r / 8, 0.0
        else:
            eps, rho = pr
            phieps, nu = eps / 8, eps * eps + rho * rho
        bud = r * r / 2 - (nu / 4 if budnu else 0.0)
        loc = max((worst_for(r, b0, eps, rho, phieps, bud, th, joint, lhs16, **kw) + (th,)
                   for th in thetas), key=lambda z: z[0])
        if loc[0] < res[0]:
            res = (loc[0], (pr, loc[1], loc[2]))
    return res


FLAGS = {
    'codex':   dict(couple=False, budnu=False, joint=False, lhs16=False),
    '+joint':  dict(couple=False, budnu=False, joint=True, lhs16=False),
    '+lhs16':  dict(couple=False, budnu=False, joint=True, lhs16=True),
    '+couple': dict(couple=True, budnu=False, joint=True, lhs16=True),
    'full':    dict(couple=True, budnu=True, joint=True, lhs16=True),
}

if __name__ == '__main__':
    import sys
    for h, gam in ((3.0625e-6, 1 / 120000), (4e-6, 1e-6), (6.25e-6, 1 / 4e7)):
        r = math.sqrt(4 * h)
        b0 = 2.867 * math.sqrt(gam)
        for name, fl in FLAGS.items():
            w = worst(r, b0, nalpha=120, NU=200, ND=120, nang=7,
                      thetas=(0.125, 0.1, 0.08, 0.06), **fl)
            print('h=%.4g gamma=%.3g %-8s excess>=%.4e  worst %s' % (h, gam, name, w[0], w[1]))
            sys.stdout.flush()


def primal(r, b0, eps, rho, theta, alpha, NU=2000, ND=2000):
    """NUMERICAL: adversary's optimal label configuration at fixed (eps,rho,theta,alpha):
    returns hull atoms used on each side."""
    nu = eps * eps + rho * rho
    bud = r * r / 2 - nu / 4
    ug = [theta * (k / NU) ** 2 for k in range(NU)]
    pu = {}
    for u in ug:
        pu[(max(0.0, g5(u, eps, rho)), u)] = u
    U = upper_hull(list(pu))
    dg = [(0.25 - theta) * k / ND for k in range(ND + 1)]
    K = 1 + 32 * alpha
    pd = {}
    for d in dg:
        m = max(0.0, g5(0.25 - d, eps, rho))
        pd[(m, K * (d * d + eps / 8 + 2 * m) + alpha * d / 4)] = d
    W = upper_hull(list(pd))
    need = alpha / 16
    m2 = hull_inverse(W, need, 2 * K)
    m1 = (bud - alpha * m2) / (1 - alpha)

    def bracket(h, x):
        for p, q in zip(h, h[1:]):
            if p[0] <= x <= q[0]:
                return p, q
        return h[-1], h[-1]
    return dict(bud=bud, m1=m1, m2=m2, U=bracket(U, m1), W=bracket(W, m2),
                Wd=[pd[p] for p in bracket(W, m2)], mu=(1 - alpha) * hull_eval(U, m1))
