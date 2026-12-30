"""Repeatedly undo prolongations: find a triple (row r0, col c0, symbol s0) with (r0,c0) empty, s0 not in row r0 / col c0,
such that for every cell (x,y) holding s0, L[x,c0] == L[r0,y] >= 0 (consistent spokes). Remove it (restore the
transversal cells), keep the best such triple (most spoke cells), and repeat. Then test the core for group embedding."""
import sys
import numpy as np
from analyze import load, edges, triangles, closed_by_triangles
from nogroup import certificate
from embed import abelian_test

def step(L):
    n = L.shape[0]; best = None
    for r0 in range(n):
        for c0 in range(n):
            if L[r0, c0] >= 0: continue
            for s0 in range(n):
                if s0 in L[r0] or s0 in L[:, c0]: continue
                cells = [(x, y) for x in range(n) for y in range(n) if L[x, y] == s0]
                if not cells or any(L[x, c0] < 0 or L[x, c0] != L[r0, y] for x, y in cells): continue
                score = len(cells) + int((L[r0] >= 0).sum()) + int((L[:, c0] >= 0).sum())
                if best is None or score > best[0]: best = (score, r0, c0, s0, cells)
    if best is None: return None
    _, r0, c0, s0, cells = best; M = L.copy()
    for x, y in cells: M[x, y] = L[x, c0]
    keep_r = [i for i in range(n) if i != r0]; keep_c = [j for j in range(n) if j != c0]
    M = M[np.ix_(keep_r, keep_c)]
    sym_map = {s: (s if s < s0 else s - 1) for s in range(n) if s != s0}
    M = np.vectorize(lambda v: sym_map[v] if v >= 0 else -1)(M)
    return M, (r0, c0, s0, len(cells))

for p in sys.argv[1:]:
    L = load(p); hist = []
    while True:
        lat_ok = all(len([v for v in r if v >= 0]) == len(set(v for v in r if v >= 0)) for r in list(L) + list(L.T))
        w, _, _ = certificate(L)
        if w is None: break
        s = step(L)
        if s is None: break
        L, info = s; hist.append(info)
    cl, fr, tor = abelian_test(L); w, _, _ = certificate(L)
    print(f"{p}: undid {len(hist)} prolongation(s) {hist}; core {L.shape[0]}x{L.shape[0]} |core|={int((L>=0).sum())} "
          f"tri={len(triangles(L))}; group certificate against core: {w is not None}; abelian torsion {tor}, coincidences {len(cl)}")
