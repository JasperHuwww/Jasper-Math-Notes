"""Exact verification of adversarial label distributions ("obstructions") for the label-level
relaxations of minority-refinement.md Sections 2-5 at exact quarter deletion.

A distribution is a finite list of parts (u, M, p, side): mass p of labels with minority fraction u
(= min(a_s,b_s)), mismatch mass M, majority side 'B' (source majority, sink count b_s=u) or 'L'
(sink majority, b_s = 1/2-u).  Each label also carries phi_s = (1/4-u)^2 + 2M + rho/8, the largest value
allowed by the phi-bound of minority-refinement Section 3 (the adversary may take phi at its bound).

Checked constraints (all exact):
 (P)  sum p = 1, 0<=u<=1/4.
 (5)  (1/2)u(1/4-u) <= M + rho sqrt(u)/4 for every part.
 (Bud) sum p M <= budget  (note: r^2/2; refined: (2 omega - iota)/4).
 (sig) |sigma| <= rho, sigma = sum p (a_s-b_s) (source-density offset |S|/|E|-1/2, cf. minority-cuts Section 2).
 (7J) for EVERY fractional label set J (0<=x_k<=p_k):
        (1/4) (sum x) (sum x b) <= (1 + kappa sum x) (sum x phi)
      i.e. the two-label count of common-cut-rates Section 4 with the strongest available left side
      (sink count b_s itself, not the lower bound 1/8) and pair coefficient kappa (32 in the notes;
      8 for the localized count of framework-limitations.md Section 6).  Verified by exact maximisation of
      the quadratic over all faces of the box.
 (Exc) for EVERY choice of excluded labels (the prover's unused 'mixed' set, any subset of parts; the
      excess is convex in the excluded masses so vertices suffice):
        f(beta) + f(lambda) - 2 mu - omega <= 0  with b=0 (i.e. for every gamma>0),
      f(x)=x^2 Delta(x)/1.6, beta/lambda the unexcluded B/L masses, mu their minority mass.
      (The notes use the weaker Jensen form 2 f((beta+lambda)/2); f(beta)+f(lambda) is >= it.)
If all hold, no argument that uses only these constraints can prove a positive excess at this h.
"""
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import Fr, cost_ok, f_square

def solve_lin(A, y):
    n = len(A); M = [row[:] + [y[i]] for i, row in enumerate(A)]
    for c in range(n):
        piv = next((i for i in range(c, n) if M[i][c] != 0), None)
        if piv is None: return None
        M[c], M[piv] = M[piv], M[c]
        for i in range(n):
            if i != c and M[i][c] != 0:
                f = M[i][c] / M[c][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[c])]
    return [M[i][n] / M[i][i] for i in range(n)]

def check(parts, r, rho, omega, budget, kappa, verbose=True, name=''):
    parts = [(Fr(u), Fr(M), Fr(p), s) for (u, M, p, s) in parts]
    r, rho, omega, budget, kappa = map(Fr, (r, rho, omega, budget, kappa))
    out = {}
    out['P'] = sum(p for _, _, p, _ in parts) == 1 and all(0 <= u <= Fr(1, 4) and p >= 0 for u, _, p, _ in parts)
    out['5'] = all(cost_ok(u, M, rho) for u, M, _, _ in parts)
    EM = sum(p * M for _, M, p, _ in parts)
    out['Bud'] = EM <= budget
    sigma = sum(p * ((Fr(1, 2) - 2 * u) if s == 'B' else -(Fr(1, 2) - 2 * u)) for u, _, p, s in parts)
    out['sig'] = abs(sigma) <= rho
    b = [u if s == 'B' else Fr(1, 2) - u for u, _, _, s in parts]
    phi = [(Fr(1, 4) - u) ** 2 + 2 * M + rho / 8 for u, M, _, _ in parts]
    cap = [p for _, _, p, _ in parts]
    n = len(parts)
    def Q(x):
        S = sum(x); U = sum(xi * bi for xi, bi in zip(x, b)); P = sum(xi * fi for xi, fi in zip(x, phi))
        return U * S / 4 - (1 + kappa * S) * P
    # Hessian H = (1/4)(1 b^T + b 1^T) - kappa (1 phi^T + phi 1^T); gradient g(x) = H x - phi
    H = [[(b[j] + b[i]) / 4 - kappa * (phi[j] + phi[i]) for j in range(n)] for i in range(n)]
    best = Fr(-1); arg = None
    for assign in itertools.product((0, 1, 2), repeat=n):  # 0: x=0, 1: x=cap, 2: free
        F = [k for k in range(n) if assign[k] == 2]
        x = [Fr(0) if assign[k] == 0 else cap[k] for k in range(n)]
        if F:
            for k in F: x[k] = Fr(0)
            # stationarity on F: sum_j H[k][j] x_j - phi_k = 0 for k in F
            A = [[H[k][j] for j in F] for k in F]
            y = [phi[k] - sum(H[k][j] * x[j] for j in range(n) if j not in F) for k in F]
            sol = solve_lin(A, y)
            if sol is None: continue
            if any(v < 0 or v > cap[k] for v, k in zip(sol, F)): continue
            for v, k in zip(sol, F): x[k] = v
        q = Q(x)
        if q > best: best, arg = q, x
    out['7J'] = best <= 0
    worst = None
    for ex in itertools.product((0, 1), repeat=n):
        beta = sum(p for (u, M, p, s), e in zip(parts, ex) if not e and s == 'B')
        lam = sum(p for (u, M, p, s), e in zip(parts, ex) if not e and s == 'L')
        mu = sum(p * u for (u, M, p, s), e in zip(parts, ex) if not e)
        exc = f_square(beta, 0) + f_square(lam, 0) - 2 * mu - omega
        if worst is None or exc > worst[0]: worst = (exc, ex)
    out['Exc'] = worst[0] <= 0
    ok = all(out.values())
    if verbose:
        print(f"[{name}] r={float(r):.6g} h={float(r*r/4):.6e} rho/r={float(rho/r):.3f} kappa={kappa} "
              f"E M={float(EM/r/r):.4f} r^2 (budget {float(budget/r/r):.4f} r^2) sigma={float(sigma):.2e} "
              f"max_J Q={float(best):.3e} max excess={float(worst[0]):.3e} -> "
              + ' '.join(f"{k}:{'ok' if v else 'FAIL'}" for k, v in out.items()) + (' VALID' if ok else ' INVALID'))
    return ok
