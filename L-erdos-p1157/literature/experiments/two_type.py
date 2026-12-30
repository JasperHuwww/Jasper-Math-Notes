"""Two column types (masses pi, 1-pi) sharing the aggregate activation constraints.
For fixed pi and v1 maximise V_T of type 2 subject to V_T(type1) >= v1; report
F_0(m,h) = (m + sqrt((m^2+h)/2))/4 versus the identical-column value V*/2.
Floats only (EXPERIMENT).  Run: python3 -I two_type.py T"""
from fractions import Fraction as F
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lpsolve import simplex
from column_lp import ell, gplus, gminus, xi_set

def run(T, D=16):
    T = F(T)
    nus = [F(j, D) for j in range(-D, D+1)]; n = len(nus)
    ths = [F(i, 4*D) for i in range(-4*D, 4*D+1)]
    xis = xi_set(nus, T)
    best = None
    for pi in [F(i, 20) for i in range(1, 11)]:
        for v1 in [F(i, 100) for i in range(56, 101, 4)]:
            c = [0]*(2*n) + [1]
            rows = [([1]*n + [0]*n + [0], '=', float(pi)), ([0]*n + [1]*n + [0], '=', float(1-pi)),
                    ([float(v) for v in nus] + [0]*n + [0], '=', 0), ([0]*n + [float(v) for v in nus] + [0], '=', 0)]
            for xi in xis:
                # pi*v1 - sum x ell <= 0  -> rewrite with b>=0:  -sum x ell <= -pi v1 not allowed; use  sum x ell - s = pi v1 ... instead
                pass
            # use variable change: enforce sum x ell >= pi v1 via '<=' with b>=0 impossible; add surplus columns
            ncols = 2*n + 1
            extra = []
            for xi in xis:
                extra.append([float(ell(v, xi, T)) for v in nus])
            # build with surplus variables s_xi >= 0: sum x ell - s = pi v1
            S = len(xis)
            c = [0]*(2*n) + [1] + [0]*S
            rows = [(r[0] + [0]*S, r[1], r[2]) for r in rows]
            for k, e in enumerate(extra):
                a = e + [0]*n + [0] + [(-1 if j == k else 0) for j in range(S)]
                rows.append((a, '=', float(pi*v1)))
            for e in extra:
                rows.append(([0]*n + [-x for x in e] + [float(1-pi)] + [0]*S, '<=', 0))
            for th in ths:
                g = [float(gplus(v, th)) for v in nus]
                rows.append((g + g + [0] + [0]*S, '<=', float((1-th)**2/2)))
                g = [float(gminus(v, th)) for v in nus]
                rows.append((g + g + [0] + [0]*S, '<=', float((1+th)**2)))
            st, val, x, du = simplex(c, rows)
            if st != 'optimal':
                continue
            p, a, b = float(pi), float(v1), val
            m = p*a + (1-p)*b; h = p*a*a + (1-p)*b*b
            Fv = (m + math.sqrt((m*m+h)/2))/4
            if best is None or Fv > best[0]:
                best = (Fv, p, a, b)
    return best

if __name__ == "__main__":
    for T in sys.argv[1:]:
        print("T", T, "best two-type (F, pi, v1, v2):", run(T))
