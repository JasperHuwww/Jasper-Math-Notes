#!/usr/bin/env python3
"""D59(hh): E_2 cap LP with ALL FIVE slices coupled (pure Python, no numpy/scipy).

Model (balanced-k22-node.md D59(ff)/(gg)). Centred family, supports T = subsets of P = {2,3,5,7,11}, |T| >= 3.
x_T := |G_T| / (K A^alpha).  For each p in T:  x_T = gamma_p * E_lambda g^{p,lambda}_T, where g^{p,lambda} is the
slice at p with p-label lambda (slice units).  Every slice vector lies in conv( union over 27 STATES of P_s ):
  state = for each of the 3 perfect matchings {e | ebar} of Q_p = P \ {p}: BLOCK (both present -> one depth-2 p-class),
          or e absent, or ebar absent.
  P_s caps (all [PROOF] in (gg)):
    total <= 1;  star_q <= gamma_q (q in Q_p);  joint: sum_{S >= R} g_S <= gamma(R) (R subset Q_p, |R| >= 2);
    BLOCK: g_e + g_ebar <= gamma_p * max(gamma(e), gamma(ebar)),  g_e <= gamma_p gamma(e), g_ebar <= gamma_p gamma(ebar).
Global LP:  max sum_T x_T  s.t. x|_{T ni p} / gamma_p in C_p for all p.
Dual (strong duality):  = min over weightings w_{p,T} >= 0, sum_{p in T} w_{p,T} = 1, of
                          f(w) := sum_p gamma_p * max_s max_{g in P_s} <w_p, g>.
Any w gives a RIGOROUS upper bound f(w) (weighted double count + slice LPs).  Kelley cutting planes find the min.
"""
import itertools
import sys
from fractions import Fraction as Fr

P = [2, 3, 5, 7, 11]
SUPPORTS = [frozenset(c) for k in (3, 4, 5) for c in itertools.combinations(P, k)]


# ---------------------------------------------------------------- generic dense two-phase simplex (Bland's rule)
def simplex(c, A_ub=(), b_ub=(), A_eq=(), b_eq=(), exact=False, tol=1e-11):
    """maximize c.x s.t. A_ub x <= b_ub, A_eq x = b_eq, x >= 0.  Returns (status, value, x)."""
    zero = Fr(0) if exact else 0.0
    one = Fr(1) if exact else 1.0
    eps = 0 if exact else tol
    n = len(c)
    rows, rhs, kinds = [], [], []
    for a, b in zip(A_ub, b_ub):
        rows.append(list(a)); rhs.append(b); kinds.append('ub')
    for a, b in zip(A_eq, b_eq):
        rows.append(list(a)); rhs.append(b); kinds.append('eq')
    m = len(rows)
    n_slack = sum(1 for k in kinds if k == 'ub')
    # columns: x (n) | slack (n_slack) | artificial (m_art)
    T, basis, art_cols = [], [], []
    si = 0
    need_art = []
    for i in range(m):
        row = [zero] * (n + n_slack)
        for j in range(n):
            row[j] = rows[i][j] if exact is False else Fr(rows[i][j])
        b = rhs[i] if exact is False else Fr(rhs[i])
        sl = None
        if kinds[i] == 'ub':
            sl = n + si; si += 1
            row[sl] = one
        if b < 0:
            row = [-v for v in row]; b = -b
            if sl is not None:
                sl = None  # slack now has coefficient -1
        T.append(row + [b])
        if sl is not None:
            basis.append(sl); need_art.append(False)
        else:
            basis.append(None); need_art.append(True)
    m_art = sum(need_art)
    ncol = n + n_slack + m_art
    k = 0
    for i in range(m):
        b = T[i].pop()
        T[i].extend([zero] * m_art)
        if need_art[i]:
            T[i][n + n_slack + k] = one
            basis[i] = n + n_slack + k
            art_cols.append(n + n_slack + k)
            k += 1
        T[i].append(b)

    objrow = [None]  # maintained reduced-cost row (length ncol+1)

    def pivot(r, col):
        pv = T[r][col]
        Tr = [v / pv for v in T[r]]
        T[r] = Tr
        nzc = [j for j, v in enumerate(Tr) if v != 0]
        for i in range(m):
            if i != r:
                f = T[i][col]
                if f != 0:
                    Ti = T[i]
                    for j in nzc:
                        Ti[j] -= f * Tr[j]
        R = objrow[0]
        if R is not None and R[col] != 0:
            f = R[col]
            for j in nzc:
                R[j] -= f * Tr[j]
        basis[r] = col

    def run(obj, allowed):
        # reduced costs d_j = obj_j - sum_i obj_{basis_i} T[i][j], maintained through pivots
        R = list(obj) + [zero]
        for i in range(m):
            cbi = obj[basis[i]]
            if cbi != 0:
                Ti = T[i]
                for j in range(ncol + 1):
                    if Ti[j] != 0:
                        R[j] -= cbi * Ti[j]
        objrow[0] = R
        degen = 0
        while True:
            enter = None
            if degen < 50:  # Dantzig
                bestd = eps
                for j in range(ncol):
                    if allowed[j] and R[j] > bestd:
                        bestd, enter = R[j], j
            else:  # Bland, anti-cycling
                for j in range(ncol):
                    if allowed[j] and R[j] > eps:
                        enter = j
                        break
            if enter is None:
                objrow[0] = None
                return 'optimal'
            best, r = None, None
            for i in range(m):
                a = T[i][enter]
                if a > eps:
                    ratio = T[i][-1] / a
                    if best is None or ratio < best - eps or (abs(ratio - best) <= eps and basis[i] < basis[r]):
                        best, r = ratio, i
            if r is None:
                objrow[0] = None
                return 'unbounded'
            degen = degen + 1 if best <= max(eps, 1e-9) else 0
            pivot(r, enter)

    allowed = [True] * ncol
    if m_art:
        obj1 = [zero] * ncol
        for a in art_cols:
            obj1[a] = -one
        run(obj1, allowed)
        if sum(T[i][-1] for i in range(m) if basis[i] in art_cols) > (1e-9 if not exact else 0):
            return 'infeasible', None, None
        # drive artificials out of basis where possible
        for i in range(m):
            if basis[i] in art_cols:
                for j in range(n + n_slack):
                    if abs(T[i][j]) > eps:
                        pivot(i, j); break
        for a in art_cols:
            allowed[a] = False
    obj2 = [zero] * ncol
    for j in range(n):
        obj2[j] = c[j] if not exact else Fr(c[j])
    st = run(obj2, allowed)
    if st != 'optimal':
        return st, None, None
    x = [zero] * n
    for i in range(m):
        if basis[i] < n:
            x[basis[i]] = T[i][-1]
    return 'optimal', sum(cj * xj for cj, xj in zip(obj2[:n], x)), x


# ---------------------------------------------------------------- the model
def gam(q, alpha):
    return q ** (1 - 2 * alpha)


def gset(R, g):
    v = 1.0
    for q in R:
        v *= g[q]
    return v


def slice_data(p):
    Q = [q for q in P if q != p]
    Ts = [T for T in SUPPORTS if p in T]  # 11 supports
    a, b, c, d = Q
    matchings = [((a, b), (c, d)), ((a, c), (b, d)), ((a, d), (b, c))]
    return Q, Ts, matchings


def build_state(p, state, g):
    """Returns (var, A, b, labels) of P_state in slice p (float caps)."""
    Q, Ts, matchings = slice_data(p)
    removed = set()
    blocks = []
    for (e, eb), s in zip(matchings, state):
        Te, Teb = frozenset(e) | {p}, frozenset(eb) | {p}
        if s == 0:
            blocks.append((Te, Teb, e, eb))
        elif s == 1:
            removed.add(Te)
        else:
            removed.add(Teb)
    var = [T for T in Ts if T not in removed]
    idx = {T: i for i, T in enumerate(var)}
    A, bvec, labels = [], [], []

    def add(Tset, cap, lab):
        row = [0] * len(var)
        nz = False
        for T in Tset:
            if T in idx:
                row[idx[T]] = 1; nz = True
        if nz:
            A.append(row); bvec.append(cap); labels.append(lab)

    add(var, 1.0, 'total')
    for q in Q:
        add([T for T in var if q in T], g[q], f'star{q}')
    for k in (2, 3, 4):
        for R in itertools.combinations(Q, k):
            add([T for T in var if set(R) <= T], gset(R, g), 'joint' + fmt(R))
    for Te, Teb, e, eb in blocks:
        add([Te, Teb], g[p] * max(gset(e, g), gset(eb, g)), f'block{fmt(e)}|{fmt(eb)}')
        add([Te], g[p] * gset(e, g), f'side{fmt(e)}')
        add([Teb], g[p] * gset(eb, g), f'side{fmt(eb)}')
    return var, A, bvec, labels


def certify_state(p, state, w, g, up):
    """Independent check: solve the DUAL min b.y, A^T y >= w, y >= 0 (floats), rationalize y upward, verify
    A^T y >= w EXACTLY, return the exact bound b_up . y (an upper bound on max <w,z> over P_state)."""
    var, A, b, labels = build_state(p, state, g)
    m, n = len(A), len(var)
    wv = [w[T] for T in var]
    c = [-bi for bi in b]
    A_ub = [[-A[i][j] for i in range(m)] for j in range(n)]
    b_ub = [-float(wj) for wj in wv]
    st, val, y = simplex(c, A_ub, b_ub)
    assert st == 'optimal', st
    D = 10 ** 9
    yq = [Fr(int(max(0.0, yi) * D) + 1, D) for yi in y]
    assert labels[0] == 'total'
    yq[0] += Fr(1, 10 ** 7)  # total row has all ones: uniform slack for float error
    for j in range(n):
        lhs = sum(A[i][j] * yq[i] for i in range(m))
        assert lhs >= Fr(wv[j]), (p, state, j)
    return sum(up(b[i]) * yq[i] for i in range(m)), {labels[i]: float(yq[i]) for i in range(m) if yq[i] > Fr(1, 10**6)}


def certify(wq, g, up):
    total = Fr(0)
    rep = {}
    for p in P:
        _, Ts, _ = slice_data(p)
        wp = {T: wq[(p, T)] for T in Ts}
        best = None
        for s in STATES:
            v, y = certify_state(p, s, wp, g, up)
            if best is None or v > best[0]:
                best = (v, s, y)
        total += up(g[p]) * best[0]
        rep[p] = best
    return total, rep


def state_lp(p, state, w, g, caps_round=None):
    """Max <w, z> over P_state in slice p.  w: dict T->weight.  Returns (value, z dict).
    caps_round: function mapping a float cap to an exact Fraction UPPER bound (for rigorous mode)."""
    Q, Ts, matchings = slice_data(p)
    removed = set()
    blocks = []
    for (e, eb), s in zip(matchings, state):
        Te, Teb = frozenset(e) | {p}, frozenset(eb) | {p}
        if s == 0:
            blocks.append((Te, Teb, e, eb))
        elif s == 1:
            removed.add(Te)
        else:
            removed.add(Teb)
    var = [T for T in Ts if T not in removed]
    idx = {T: i for i, T in enumerate(var)}
    A, bvec = [], []

    def add(Tset, cap):
        row = [0] * len(var)
        nz = False
        for T in Tset:
            if T in idx:
                row[idx[T]] = 1; nz = True
        if nz:
            A.append(row); bvec.append(cap)

    add(var, 1.0)
    for q in Q:
        add([T for T in var if q in T], g[q])
    for k in (2, 3, 4):
        for R in itertools.combinations(Q, k):
            add([T for T in var if set(R) <= T], gset(R, g))
    for Te, Teb, e, eb in blocks:
        add([Te, Teb], g[p] * max(gset(e, g), gset(eb, g)))
        add([Te], g[p] * gset(e, g))
        add([Teb], g[p] * gset(eb, g))
    exact = caps_round is not None
    if exact:
        bvec = [caps_round(v) for v in bvec]
        cvec = [Fr(w[T]) for T in var]
    else:
        cvec = [w[T] for T in var]
    st, val, z = simplex(cvec, A, bvec, exact=exact)
    assert st == 'optimal', st
    return val, {T: z[idx[T]] for T in var}


STATES = list(itertools.product((0, 1, 2), repeat=3))


def evaluate(wfull, g, caps_round=None):
    """f(w) and argmax slice vectors.  wfull: dict (p,T)->weight."""
    total = 0
    per = {}
    for p in P:
        _, Ts, _ = slice_data(p)
        wp = {T: wfull[(p, T)] for T in Ts}
        best = None
        for s in STATES:
            v, z = state_lp(p, s, wp, g, caps_round)
            if best is None or v > best[0]:
                best = (v, z, s)
        gp = caps_round(g[p]) if caps_round else g[p]
        total += gp * best[0]
        per[p] = best
    return total, per


def kelley(g, iters=400, verbose=True):
    keys = [(p, T) for T in SUPPORTS for p in sorted(T)]
    kidx = {k: i for i, k in enumerate(keys)}
    nw = len(keys)
    # variables: w (nw) | theta_p (5)
    nv = nw + len(P)
    cuts = []  # (p, zdict)
    w = {(p, T): 1.0 / len(T) for T in SUPPORTS for p in T}
    best_ub, best_w = None, None
    for it in range(iters):
        ub, per = evaluate(w, g)
        if best_ub is None or ub < best_ub:
            best_ub, best_w = ub, dict(w)
        # add cuts from every state's optimum for each p? only the argmax (cheap); plus all states at it 0
        for p in P:
            cuts.append((p, per[p][1]))
        if it == 0:
            for p in P:
                _, Ts, _ = slice_data(p)
                wp = {T: w[(p, T)] for T in Ts}
                for s in STATES:
                    cuts.append((p, state_lp(p, s, wp, g)[1]))
        # master: min sum theta  <=>  max -sum theta
        c = [0.0] * nw + [-1.0] * len(P)
        A_ub, b_ub = [], []
        for p, z in cuts:
            row = [0.0] * nv
            for T, val in z.items():
                row[kidx[(p, T)]] = g[p] * val
            row[nw + P.index(p)] = -1.0
            A_ub.append(row); b_ub.append(0.0)
        A_eq, b_eq = [], []
        for T in SUPPORTS:
            row = [0.0] * nv
            for p in T:
                row[kidx[(p, T)]] = 1.0
            A_eq.append(row); b_eq.append(1.0)
        st, val, sol = simplex(c, A_ub, b_ub, A_eq, b_eq)
        assert st == 'optimal', st
        lb = -val
        w = {k: max(0.0, sol[kidx[k]]) for k in keys}
        if verbose:
            print(f"it {it:3d}  LB {lb:.6f}  UB {best_ub:.6f}  cuts {len(cuts)}", flush=True)
        if best_ub - lb < 1e-7:
            break
    return best_ub, best_w, lb


def fmt(T):
    return ''.join('B' if q == 11 else str(q) for q in sorted(T))


def main():
    alpha = float(sys.argv[1]) if len(sys.argv) > 1 else 2 / 3
    g = {q: gam(q, alpha) for q in P}
    print("alpha", alpha, "gammas", {q: round(g[q], 4) for q in P})
    # sanity: single-slice maxima (w = 1)
    for p in P:
        _, Ts, _ = slice_data(p)
        best = max((state_lp(p, s, {T: 1.0 for T in Ts}, g)[0], s) for s in STATES)
        print(f"slice {p}: max total {best[0]:.4f} at state {best[1]}")
    # uniform weights (the (ff)-style double count)
    wu = {(p, T): 1.0 / len(T) for T in SUPPORTS for p in T}
    print("uniform-weight bound f(w_unif) =", round(evaluate(wu, g)[0], 6))
    iters = int(sys.argv[2]) if len(sys.argv) > 2 else 400
    ub, w, lb = kelley(g, iters=iters)
    print(f"\nGLOBAL coupled cap LP value in [{lb:.6f}, {ub:.6f}]")
    print("optimal weights w_{p,T} (nonuniform ones):")
    for T in SUPPORTS:
        ws = {p: round(w[(p, T)], 4) for p in sorted(T)}
        print("  ", fmt(T), ws)
    # rigorous check: round caps UP to rationals with denominator 10^9, weights rationalized and renormalized
    D = 10 ** 9

    def up(v):
        return Fr(int(v * D) + 1, D)

    wq = {}
    for T in SUPPORTS:
        ps = sorted(T)
        vals = [Fr(round(w[(p, T)] * D), D) for p in ps]
        s = sum(vals)
        vals = [v / s for v in vals]
        for p, v in zip(ps, vals):
            wq[(p, T)] = v
    f_exact, per = evaluate(wq, g, caps_round=up)
    print(f"RIGOROUS (exact rational, caps rounded up) upper bound: {float(f_exact):.6f}")
    for p in P:
        v, z, s = per[p]
        print(f"  slice {p}: weighted max {float(v):.4f} at state {s}; z =",
              {fmt(T): round(float(val), 4) for T, val in z.items() if val})
    cert, rep = certify(wq, g, up)
    print(f"DUAL-CERTIFIED upper bound (exact check of A^T y >= w): {float(cert):.6f}")
    for p in P:
        v, s, y = rep[p]
        print(f"  slice {p}: worst state {s}, bound {float(v):.5f}, multipliers", {k: round(x, 4) for k, x in y.items()})
    # dump the rational weights for the record
    with open(f"e2_weights_alpha{alpha:.4f}.txt", "w") as fh:
        fh.write(f"# D59(hh) weights w_(p,T), alpha={alpha}; certified f(w) <= {float(cert):.6f}\n")
        for T in SUPPORTS:
            fh.write(fmt(T) + "  " + "  ".join(f"{p}:{wq[(p, T)]}" for p in sorted(T)) + "\n")


if __name__ == '__main__':
    main()
