"""Small dense two-phase tableau simplex (floats), stdlib only.  Agent D.
maximize c.x  s.t.  rows (a, sense, b) with sense in {'<=','='}, b>=0, x>=0.
Returns (status, value, x, duals) where duals[i] is the multiplier of row i
(>=0 for '<=' rows; free for '=' rows) so that c <= sum_i duals[i]*a_i
componentwise (dual feasibility) and value = sum_i duals[i]*b_i."""

def simplex(c, rows, eps=1e-10, maxit=200000):
    n = len(c); m = len(rows)
    # columns: x (n), slacks for <= rows, artificials for = rows
    slack_idx, art_idx = {}, {}
    ncol = n
    for i, (a, s, b) in enumerate(rows):
        assert b >= -1e-15
        if s == '<=':
            slack_idx[i] = ncol; ncol += 1
    for i, (a, s, b) in enumerate(rows):
        if s == '=':
            art_idx[i] = ncol; ncol += 1
    T = []
    basis = []
    for i, (a, s, b) in enumerate(rows):
        row = [0.0]*(ncol+1)
        for j, v in enumerate(a):
            row[j] = float(v)
        if s == '<=':
            row[slack_idx[i]] = 1.0; basis.append(slack_idx[i])
        else:
            row[art_idx[i]] = 1.0; basis.append(art_idx[i])
        row[-1] = float(b)
        T.append(row)
    arts = set(art_idx.values())

    def run(cost, allowed):
        # cost: list length ncol (maximize). reduced costs z_j - c_j maintained by recomputation
        it = 0; degen = 0
        while True:
            it += 1
            if it > maxit:
                return 'maxit'
            # compute reduced costs r_j = c_j - c_B B^-1 A_j
            cb = [cost[bj] for bj in basis]
            best = None; bestv = eps
            bland = degen > 50
            for j in range(ncol):
                if not allowed[j] or j in basis_set:
                    continue
                r = cost[j] - sum(cb[i]*T[i][j] for i in range(m) if T[i][j] != 0.0)
                if r > eps:
                    if bland:
                        best = j; break
                    if r > bestv:
                        bestv = r; best = j
            if best is None:
                return 'optimal'
            j = best
            # ratio test
            piv = None; pr = None
            for i in range(m):
                if T[i][j] > eps:
                    ratio = T[i][-1]/T[i][j]
                    if pr is None or ratio < pr - 1e-13 or (abs(ratio-pr) <= 1e-13 and basis[i] < basis[piv]):
                        pr = ratio; piv = i
            if piv is None:
                return 'unbounded'
            degen = degen+1 if pr < 1e-13 else 0
            pv = T[piv][j]
            prow = [v/pv for v in T[piv]]
            T[piv] = prow
            nz = [k for k, v in enumerate(prow) if v != 0.0]
            for i in range(m):
                if i != piv and T[i][j] != 0.0:
                    f = T[i][j]; ri = T[i]
                    for k in nz:
                        ri[k] -= f*prow[k]
            basis_set.discard(basis[piv]); basis[piv] = j; basis_set.add(j)

    basis_set = set(basis)
    if arts:
        cost1 = [0.0]*ncol
        for a in arts:
            cost1[a] = -1.0
        st = run(cost1, [True]*ncol)
        infeas = sum(T[i][-1] for i in range(m) if basis[i] in arts)
        if infeas > 1e-8:
            return ('infeasible', None, None, None)
    cost2 = [0.0]*ncol
    for j in range(n):
        cost2[j] = float(c[j])
    allowed = [j not in arts for j in range(ncol)]
    st = run(cost2, allowed)
    if st != 'optimal':
        return (st, None, None, None)
    x = [0.0]*n
    for i, bj in enumerate(basis):
        if bj < n:
            x[bj] = T[i][-1]
    val = sum(c[j]*x[j] for j in range(n))
    # duals y = c_B B^-1 ; B^-1 columns sit at slack/artificial columns
    cb = [cost2[bj] for bj in basis]
    duals = []
    for i, (a, s, b) in enumerate(rows):
        col = slack_idx[i] if s == '<=' else art_idx[i]
        duals.append(sum(cb[k]*T[k][col] for k in range(m)))
    return ('optimal', val, x, duals)

if __name__ == "__main__":
    # tiny test: max x+y s.t. x+2y<=4, 3x+y<=6, x-y=0
    print(simplex([1, 1], [([1, 2], '<=', 4), ([3, 1], '<=', 6), ([1, -1], '=', 0)]))
