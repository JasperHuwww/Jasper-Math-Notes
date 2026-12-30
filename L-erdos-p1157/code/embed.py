"""Does a partial Latin square P embed in a group (rows->g, cols->h, symbols->gh, all injective)?
(1) abelian: exact test via the universal abelian group Z^V / <r + c - s>  (Smith normal form)
(2) non-abelian: backtracking search into given permutation groups."""
import sys, itertools
import numpy as np
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form
from analyze import load, edges

def abelian_test(L):
    n = L.shape[0]; E = edges(L)
    V = [('r', i) for i in range(n)] + [('c', i) for i in range(n)] + [('s', i) for i in range(n)]
    used = {('r', x) for x, _, _ in E} | {('c', y) for _, y, _ in E} | {('s', s) for _, _, s in E}
    V = [v for v in V if v in used]; idx = {v: i for i, v in enumerate(V)}
    R = []
    for x, y, s in E:
        row = [0] * len(V); row[idx[('r', x)]] += 1; row[idx[('c', y)]] += 1; row[idx[('s', s)]] -= 1; R.append(row)
    # gauge: also allow translation freedom (doesn't matter for distinctness). Decide if v-w in lattice span(R).
    Rm = Matrix(R)
    # Use Hermite-style: v-w in lattice iff rank conditions + divisibility: solve via SNF  R = U D W
    # Simpler exact approach: compute lattice basis via sympy's hermite normal form of R^T columns
    from sympy.matrices.normalforms import hermite_normal_form
    H = hermite_normal_form(Rm.T)  # columns span the same lattice as rows of R
    def in_lattice(vec):
        # solve H a = vec over Q; check integrality and exactness
        A = H
        sol, params = A.gauss_jordan_solve(Matrix(vec))
        sol = sol.subs({p: 0 for p in params})
        return all(v.is_integer for v in sol) and A * sol == Matrix(vec)
    clashes = []
    for kind in 'rcs':
        vs = [v for v in V if v[0] == kind]
        for a, b in itertools.combinations(vs, 2):
            vec = [0] * len(V); vec[idx[a]] = 1; vec[idx[b]] = -1
            if in_lattice(vec): clashes.append((a, b))
    torsion = [d for d in smith_normal_form(Rm, domain=ZZ).diagonal() if d not in (0, 1)]
    free_rank = len(V) - Rm.rank()
    return clashes, free_rank, torsion

def group_embed(L, G):
    """G: list of sympy Permutations (a group). backtracking with propagation."""
    n = L.shape[0]; E = edges(L)
    els = list(G); inv = {g: g ** -1 for g in els}
    cell = {(x, y): s for x, y, s in E}
    rows = sorted({x for x, _, _ in E}); cols = sorted({y for _, y, _ in E})
    x0, y0, s0 = E[0]
    # normalize phi(x0)=e, psi(y0)=e
    e = els[0] * inv[els[0]]
    def propagate(phi, psi, chi):
        changed = True
        while changed:
            changed = False
            for (x, y), s in cell.items():
                a, b, c = phi.get(x), psi.get(y), chi.get(s)
                known = (a is not None) + (b is not None) + (c is not None)
                if known == 3:
                    if a * b != c: return False
                elif known == 2:
                    changed = True
                    if c is None: chi[s] = a * b
                    elif b is None: psi[y] = inv[a] * c
                    else: phi[x] = c * inv[b]
            for m in (phi, psi, chi):
                if len(set(m.values())) != len(m): return False
        return True
    best = [None]
    def rec(phi, psi, chi):
        if not propagate(phi, psi, chi): return False
        free = [('r', x) for x in rows if x not in phi] + [('c', y) for y in cols if y not in psi]
        if not free: best[0] = (phi, psi, chi); return True
        kind, v = free[0]
        for g in els:
            p2, q2, c2 = dict(phi), dict(psi), dict(chi)
            (p2 if kind == 'r' else q2)[v] = g
            if rec(p2, q2, c2): return True
        return False
    return rec({x0: e}, {y0: e}, {})

if __name__ == '__main__':
    from sympy.combinatorics.named_groups import (SymmetricGroup, AlternatingGroup, DihedralGroup, CyclicGroup)
    from sympy.combinatorics.group_constructs import DirectProduct
    L = load(sys.argv[1])
    clashes, fr, tor = abelian_test(L)
    print(f"abelian universal group: free rank {fr}, torsion {tor}; forced coincidences: {len(clashes)} {clashes[:6]}")
    print("embeds in an abelian group:", not clashes)
    cands = {'S3xS3': DirectProduct(SymmetricGroup(3), SymmetricGroup(3)), 'A4': AlternatingGroup(4), 'D6': DihedralGroup(6),
             'D8': DihedralGroup(8), 'S4': SymmetricGroup(4), 'D9': DihedralGroup(9), 'D10': DihedralGroup(10),
             'D4xZ2': DirectProduct(DihedralGroup(4), CyclicGroup(2)), 'A5': AlternatingGroup(5)}
    for name in sys.argv[2:]:
        G = cands[name]; print(name, G.order(), "embeds:", group_embed(L, list(G.generate())))
