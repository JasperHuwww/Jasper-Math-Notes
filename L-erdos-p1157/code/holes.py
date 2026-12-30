"""Diagnostic: for a closed P, collect the free triples H of all triangles.
If P u H is a partial Latin square, every triangle completes to an intercalate of P u H
(the 'cheap' Z2^k-like situation: each triangle forbids one cell instead of three)."""
import sys, itertools
import numpy as np
from analyze import load, triangles, edges
for p in sys.argv[1:]:
    L = load(p); n = L.shape[0]; T = triangles(L); H = {}
    for cell, z, ft in T: H[ft] = H.get(ft, 0) + 1
    # conflicts among free triples: same cell different symbol, same row+symbol diff col, same col+symbol diff row
    cells = {}; rs = {}; cs = {}; bad = 0
    for (x, y, a) in H:
        for D, key, val in ((cells, (x, y), a), (rs, (x, a), y), (cs, (y, a), x)):
            if key in D and D[key] != val: bad += 1
            D.setdefault(key, val)
    full = len(edges(L)) + len(cells)
    print(f"{p}: n={n} |P|={len(edges(L))} tri={len(T)} distinct free triples={len(H)} "
          f"(tri per free triple {len(T)/max(1,len(H)):.2f}); conflicts in H={bad}; |P|+|holes|={full} of n^2={n*n}")
