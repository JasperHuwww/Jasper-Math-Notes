"""Column-law LP for the asymmetric-shift pipeline (Agent D).

Model (see optimization/lp-model.md).  nu = posterior mean of L=g(a,z) given
(message u, probe z).  Constraints on the joint law of nu over (u,z):
  (MZ) every column has mean zero  [asym-shifts Sec.2: E_u nu = o_{L1(z)}(1)]
  (A+) for all events U: 1/2 (E 1_U(1+nu))^2 + E 1_U nu^2 <= Pr U
  (A-) for all events U: 1/4 (E 1_U(1-nu))^2 + E 1_U nu^2 <= Pr U
       [hidden-centres (6), both inequalities].
LOCAL LEMMA: (A+) <=> for all theta in [-1,1]: E[(1+nu)(nu-theta)_+] <= (1-theta)^2/2,
             (A-) <=> for all phi   in [-1,1]: E[(1-nu)(phi-nu)_+] <= (1+phi)^2,
and both involve only the AGGREGATE law of nu (columns pooled).
Objective: V_T(mu) = min_xi E_mu[(nu-xi)_+ + (xi-nu-T(1+nu))_+]  (asym-shifts (4)).
Single column type: all columns carry the same law mu = aggregate.
Exact rational post-processing: primal law verified exactly (lower bound on
sup V_T), dual multipliers turned into an exact pointwise certificate valid for
ALL laws on [-1,1] (upper bound on sup V_T)."""
from fractions import Fraction as F
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lpsolve import simplex

def pos(x):
    return x if x > 0 else 0*x

def ell(nu, xi, T):
    return pos(nu-xi) + pos(xi-nu-T*(1+nu))

def gplus(nu, th):
    return (1+nu)*pos(nu-th)

def gminus(nu, ph):
    return (1-nu)*pos(ph-nu)

def xi_set(nus, T):
    s = {F(-1), F(1)}
    for v in nus:
        s.add(v)
        w = v + T*(1+v)
        if -1 <= w <= 1:
            s.add(w)
    return sorted(s)

def V_exact(law, T):
    nus = [v for v, _ in law]
    return min(sum(p*ell(v, xi, T) for v, p in law) for xi in xi_set(nus, T))

def mad(law):
    return V_exact(law, F(0))

def check_act(law):
    """Exact min over theta in [-1,1] of (1-th)^2/2 - E g+ and over phi of (1+ph)^2 - E g-."""
    atoms = sorted({F(-1), F(1)} | {v for v, _ in law})
    worst_p = None; worst_m = None
    for lo, hi in zip(atoms[:-1], atoms[1:]):
        # on (lo,hi): E g+(theta) = sum_{nu>=hi} p(1+nu)(nu-theta) = a - b theta
        a = sum(p*(1+v)*v for v, p in law if v >= hi); b = sum(p*(1+v) for v, p in law if v >= hi)
        f = lambda th: (1-th)**2/2 - (a - b*th)
        cands = [lo, hi]; th0 = 1 - b
        if lo < th0 < hi: cands.append(th0)
        w = min(f(t) for t in cands)
        worst_p = w if worst_p is None else min(worst_p, w)
        # E g-(phi) = sum_{nu<=lo} p(1-nu)(phi-nu) = c phi - d
        cc = sum(p*(1-v) for v, p in law if v <= lo); dd = sum(p*(1-v)*v for v, p in law if v <= lo)
        g = lambda ph: (1+ph)**2 - (cc*ph - dd)
        cands = [lo, hi]; ph0 = cc/2 - 1
        if lo < ph0 < hi: cands.append(ph0)
        w = min(g(t) for t in cands)
        worst_m = w if worst_m is None else min(worst_m, w)
    return worst_p, worst_m

def build(D, T, thstep=None, two_sided=True):
    nus = [F(j, D) for j in range(-D, D+1)]
    thstep = thstep or 4*D
    ths = [F(i, thstep) for i in range(-thstep, thstep+1)]
    n = len(nus)
    c = [0]*n + [1]
    rows = []
    rows.append(([1]*n + [0], '=', 1))
    rows.append(([float(v) for v in nus] + [0], '=', 0))
    xis = xi_set(nus, T)
    for xi in xis:
        rows.append(([-float(ell(v, xi, T)) for v in nus] + [1], '<=', 0))
    for th in ths:
        rows.append(([float(gplus(v, th)) for v in nus] + [0], '<=', float((1-th)**2/2)))
    if two_sided:
        for ph in ths:
            rows.append(([float(gminus(v, ph)) for v in nus] + [0], '<=', float((1+ph)**2)))
    return nus, xis, ths, c, rows

def rationalize_law(nus, x, den=10**6):
    law = [(v, F(round(p*den), den)) for v, p in zip(nus, x) if p > 1e-9]
    tot = sum(p for _, p in law)
    law = [(v, p/tot) for v, p in law]
    mean = sum(v*p for v, p in law)
    # fix mean exactly by shifting tiny mass between extreme atoms is messy; instead shift atoms
    law = [(v - mean, p) for v, p in law]
    return law

def repair(law):
    """Contract nu -> s*nu (s rational, decreasing) until exact (A+),(A-) hold."""
    s = F(1)
    for _ in range(400):
        L = [(s*v, p) for v, p in law]
        wp, wm = check_act(L)
        if wp >= 0 and wm >= 0:
            return L, s
        s -= F(1, 20000)
    raise RuntimeError("repair failed")

def upper_certificate(D, T, xis, ths, duals, two_sided=True):
    """Turn LP duals into an exact certificate: for all nu in [-1,1]
       sum_xi w_xi ell_xi(nu) <= alpha + beta nu + sum y g+ + sum y' g-.
    Then sup_mu V_T(mu) <= alpha + sum y (1-th)^2/2 + sum y' (1+ph)^2.
    alpha is raised by the exact maximal pointwise violation."""
    den = 10**9
    r = lambda z: F(round(z*den), den)
    k = 2
    w = [max(F(0), r(-d)) for d in duals[k:k+len(xis)]]  # xi rows: -sum M ell + t <= 0 ; dual >=0
    w = [F(0) if d < 0 else r(d) for d in duals[k:k+len(xis)]]
    sw = sum(w)
    w = [x/sw for x in w]
    k += len(xis)
    y = [max(F(0), r(d)) for d in duals[k:k+len(ths)]]; k += len(ths)
    yp = [max(F(0), r(d)) for d in duals[k:k+len(ths)]] if two_sided else [F(0)]*len(ths)
    alpha0, beta = r(duals[0]), r(duals[1])
    # exact max over nu of LHS - (beta nu + sum y g+ + sum y' g-): piecewise quadratic
    bps = sorted({F(-1), F(1)} | {x for x in xis} | {(x - T)/(1+T) for x in xis} | set(ths))
    bps = [b for b in bps if -1 <= b <= 1]
    def H(nu):
        lhs = sum(wi*ell(nu, xi, T) for wi, xi in zip(w, xis) if wi)
        rhs = beta*nu + sum(yi*gplus(nu, th) for yi, th in zip(y, ths) if yi) \
              + sum(yi*gminus(nu, th) for yi, th in zip(yp, ths) if yi)
        return lhs - rhs
    worst = None
    for lo, hi in zip(bps[:-1], bps[1:]):
        # H is quadratic on [lo,hi]; recover from 3 points, maximise exactly
        mid = (lo+hi)/2
        h0, h1, h2 = H(lo), H(mid), H(hi)
        # H(t)=A t^2+B t+C
        A = (h0 - 2*h1 + h2)*2/((hi-lo)**2)
        cands = [h0, h2]
        if A < 0:
            Bc = (h2 - h0)/(hi - lo) - A*(lo+hi)
            t0 = -Bc/(2*A)
            if lo < t0 < hi:
                cands.append(A*t0*t0 + Bc*t0 + (h0 - A*lo*lo - Bc*lo))
        mx = max(cands)
        worst = mx if worst is None else max(worst, mx)
    alpha = worst
    bound = alpha + sum(yi*(1-th)**2/2 for yi, th in zip(y, ths)) + sum(yi*(1+th)**2 for yi, th in zip(yp, ths))
    return bound

def solve(D, T, two_sided=True, verbose=True):
    T = F(T)
    for thstep in (4*D, 4*D+2, 4*D+6, 6*D, 8*D):
        nus, xis, ths, c, rows = build(D, T, thstep=thstep, two_sided=two_sided)
        st, val, x, duals = simplex(c, rows)
        if st != 'optimal' or abs(sum(x[:-1]) - 1) > 1e-7:
            continue   # float breakdown: re-solve on a different theta grid
        law = rationalize_law(nus, x[:-1])
        try:
            law, s = repair(law)
            break
        except RuntimeError:
            continue
    else:
        raise RuntimeError("all LP attempts failed")
    lb = V_exact(law, T)
    ub = upper_certificate(D, T, xis, ths, duals, two_sided)
    if verbose:
        print(f"T={T} D={D}: LP={val:.6f}  exact lower={float(lb):.6f} (contraction {float(s):.5f})  exact upper={float(ub):.6f}")
        print("   law:", [(str(v), float(p)) for v, p in law if p > 1e-4])
    return lb, ub, law

if __name__ == "__main__":
    D = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    for T in sys.argv[2:] or ['0']:
        solve(D, T)
