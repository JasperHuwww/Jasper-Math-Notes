"""[RELAXATION OBSTRUCTION] for the CURRENT conditional quarter-deletion inequality set
(ramsey/two-label-budget.md Sections 2-6, items 664-665, with end-rectangles.md gains, item 658-659),
in the theorem's own normalisation r^2 (omega <= r^2, limsup h <= .36 r^2).

Statistic-level system (all inequalities the 665 proof uses, at their sharpest stated form):
 globals: omega=r^2 (omitted mass outside the forward cuts, <= E m), V (mean squared matching imbalance),
          eps = 1/2 - sigma (signed source deficit); constraints eps^2 <= V <= omega.
 per label (u = min(a,b), M = mismatch mass, side B/L):
  (6/R3)  u(1/4-u)/2 <= M + (u eps + sqrt(u) rho')/4,  rho'^2 = V - eps^2      [one-sided, best orientation]
  (5agg)  for every label set I:  E_I u(1/4-u) - (1/2) sqrt(V) sqrt(mu_I/4 + mu_I^2/2) <= M_I
          [two-label-budget (5) before its AM-GM step; (2) gives E m*^2 <= mu/4 + mu^2/2]
  (4)     E M <= r^2/2 - V/4 ;  phi_s = d_s^2 + eps/8 + 2 M_s  (identity)
  (7)     for every label set J: alpha delta_J/4 <= Phi_D + 4 alpha Phi - 16 E e^2 with
          E e^2 >= Phi_D^2/delta_J + (Phi-Phi_D)^2/(1/2-delta_J), 0<=Phi_D<=min(Phi, alpha delta_J/4)
          (sharpest form; implies both displayed forms of two-label-budget (7))
  sigma consistency: 2 E a_s = 1/2 - eps exactly (a_s = 1/2-u on side B, u on side L)
 excess (two-label-budget Section 6, b_0 -> 0, i.e. every gamma>0): the prover protects ANY label set P
   (split by majority into B,L) and gets  max(g(beta)+j(lam), g(lam)+j(beta))/1.6 - 2 mu_P - omega,
   g(x)=min(x^3/6,x^2/15), j(x)=x^4/3 (1/(4+x)+1/(12+x)).
A configuration satisfying everything with excess <= 0 for every P shows that NO choice of constants,
splits or multipliers in this inequality set certifies positive excess at this r (relaxation-level only).
Run: python3 -I -B certify_nsys.py
"""
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import Fr, sqrt_dn, sqrt_up

def g(x): return min(x ** 3 / 6, x * x / 15) if x > 0 else Fr(0)
def j(x): return x ** 4 / 3 * (1 / (4 + x) + 1 / (12 + x)) if x > 0 else Fr(0)
def main(b, l): return max(g(b) + j(l), g(l) + j(b)) / Fr(8, 5)

def c1_ok(u, M, eps, rhop):
    lhs = u * (Fr(1, 4) - u) / 2 - M - u * eps / 4      # need lhs <= sqrt(u) rho'/4
    return lhs <= 0 or (4 * lhs) ** 2 <= u * rhop * rhop

def sharp7_ok(alpha, delta, Phi):
    if alpha == 0: return True
    lhs = alpha * delta / 4
    if delta >= Fr(1, 2): return False
    A = 16 / delta + 16 / (Fr(1, 2) - delta); B = 1 + 32 * Phi / (Fr(1, 2) - delta)
    x = min(max(B / (2 * A), Fr(0)), min(Phi, lhs))
    x = Fr(round(float(x) * 10 ** 12), 10 ** 12) if x > 0 else Fr(0)
    x = min(max(x, Fr(0)), min(Phi, lhs))
    val = x + 4 * alpha * Phi - 16 * x * x / delta - 16 * (Phi - x) ** 2 / (Fr(1, 2) - delta)
    return val >= lhs

def certify(name, r, eps, rhop, uI, MI, alpha, d, MJ, grid=20):
    om = r * r; V = eps * eps + rhop * rhop
    uJ = Fr(1, 4) - d; p = 1 - alpha
    # side split of the low atom from sigma consistency
    sB = ((Fr(1, 2) - eps) / 2 - alpha * (Fr(1, 2) - uJ) - p * uI) / (p * (Fr(1, 2) - 2 * uI))
    parts = [('lowB', uI, MI, p * sB, 'B'), ('lowL', uI, MI, p * (1 - sB), 'L'), ('top', uJ, MJ, alpha, 'B')]
    out = {}
    out['globals'] = 0 <= eps and eps * eps <= V <= om and 0 <= sB <= 1
    out['sigma'] = 2 * sum(m * ((Fr(1, 2) - u) if s == 'B' else u) for _, u, _, m, s in parts) == Fr(1, 2) - eps
    out['(6)'] = all(c1_ok(u, M, eps, rhop) for _, u, M, _, _ in parts)
    EM = sum(m * M for _, _, M, m, _ in parts)
    out['(4) budget'] = EM <= om / 2 - V / 4
    # (5agg): convex in the set weights -> check vertex sets {low}, {top}, {low,top}
    ok5 = True
    for sel in ((1, 1, 0), (0, 0, 1), (1, 1, 1)):
        A = sum(f * m * u * (Fr(1, 4) - u) for f, (_, u, _, m, _) in zip(sel, parts))
        mu = sum(f * m * u for f, (_, u, _, m, _) in zip(sel, parts))
        Ms = sum(f * m * M for f, (_, _, M, m, _) in zip(sel, parts))
        sub = sqrt_dn(V * (mu / 4 + mu * mu / 2)) / 2
        ok5 &= A - sub <= Ms
    out['(5agg)'] = ok5
    # (7) sharp, exact on a rational grid of fractional J (all fractions k/grid of each part)
    ok7 = True; worst7 = None
    for fr in itertools.product(range(grid + 1), repeat=3):
        x = [Fr(k, grid) * m for k, (_, _, _, m, _) in zip(fr, parts)]
        a = sum(x)
        if a == 0: continue
        delta = sum(xi * (u if s == 'B' else Fr(1, 2) - u) for xi, (_, u, _, _, s) in zip(x, parts))
        Phi = sum(xi * ((Fr(1, 4) - u) ** 2 + eps / 8 + 2 * M) for xi, (_, u, M, _, _) in zip(x, parts))
        if not sharp7_ok(a, delta, Phi): ok7 = False; worst7 = fr; break
    out['(7) sharp, J-grid'] = ok7
    # excess for every protected set (vertices suffice: convex in excluded masses)
    wex = None
    for sel in itertools.product((0, 1), repeat=3):
        beta = sum(m for f, (_, _, _, m, s) in zip(sel, parts) if f and s == 'B')
        lam = sum(m for f, (_, _, _, m, s) in zip(sel, parts) if f and s == 'L')
        mu = sum(m * u for f, (_, u, _, m, _) in zip(sel, parts) if f)
        ex = main(beta, lam) - 2 * mu - om
        if wex is None or ex > wex: wex = ex
    out['excess<=0 for all P'] = wex <= 0
    ok = all(out.values())
    print(f"[{name}] r={r} (r^2={float(om):.6e}, h=.36r^2={float(Fr(36,100)*om):.6e}, h=3r^2/8={float(3*om/8):.6e})")
    print(f"   eps={eps} rho'={rhop} V/r^2={float(V/om):.4f}; low u={uI} (u/r^2={float(uI/om):.3f}) mass={float(p):.4f} sB={float(sB):.4f} M={float(MI):.3e};"
          f" top d={d} alpha={alpha} M={MJ}; E M={float(EM):.3e} <= {float(om/2-V/4):.3e}; max excess={float(wex):.3e}")
    print('   ' + ' '.join(f"{k}:{'ok' if v else 'FAIL'}" for k, v in out.items()) + (' => VALID OBSTRUCTION' if ok else ' => INVALID') + ('' if ok7 else f' (7 fails at {worst7})'))
    return ok

def minM(u, eps, rhop, den=10 ** 9):
    """smallest M on the grid 1/den satisfying (6) exactly."""
    lo = u * (Fr(1, 4) - u) / 2 - u * eps / 4 - sqrt_dn(u * rhop * rhop) / 4
    M = max(Fr(0), Fr(int(lo * den) + 1, den)) if lo > 0 else Fr(0)
    while not c1_ok(u, M, eps, rhop): M += Fr(1, den)
    return M

def minMI(uI, p, eps, rhop, V, den=10 ** 9):
    M = minM(uI, eps, rhop, den)
    mu = p * uI
    need = (p * uI * (Fr(1, 4) - uI) - sqrt_dn(V * (mu / 4 + mu * mu / 2)) / 2) / p
    if need > M: M = Fr(int(need * den) + 1, den)
    return M

if __name__ == '__main__':
    res = []
    # (i) balanced J labels + one low class; r = 13/250 (h=.36r^2=9.73e-4). Parameters from the float search
    r, eps, rhop = Fr(13, 250), Fr(478, 10000), Fr(19, 1000)
    V = eps * eps + rhop * rhop
    uI, alpha, d = Fr(9005, 10 ** 6), Fr(189, 1000), Fr(4684, 10 ** 5)
    MJ = minMI(Fr(1, 4) - d, alpha, eps, rhop, V); MI = minMI(uI, 1 - alpha, eps, rhop, V)
    res.append(certify('N-system: balanced + low', r, eps, rhop, uI, MI, alpha, d, MJ))
    # (ii) no balanced labels at all (alpha=0): immune to every two-label / alpha-control inequality
    r, eps, rhop = Fr(11, 200), Fr(0), Fr(419, 10000)
    V = eps * eps + rhop * rhop; uI = Fr(847, 10 ** 5)
    MI = minMI(uI, Fr(1), eps, rhop, V)
    res.append(certify('N-system: alpha=0, uniform low', r, eps, rhop, uI, MI, Fr(0), Fr(1, 20), minM(Fr(1, 5), eps, rhop)))
    print('ALL VALID' if all(res) else 'SOME INVALID')
