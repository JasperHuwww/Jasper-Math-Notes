"""Cell-merge analysis for the level-1 (13,9) [4 generators, Omega(n^4)] and level-2 (30,25)
[5 generators, Omega(n^5)] sub-diagrams (Agent B).  Certificate: closure rank <= k-1 after
identifying all coordinates of the two cells (Latin quotient)."""
import itertools, random
from diagram import build, as_cells
import verify_collisions as V
import group_collisions as G

F, S, L, LV = build("dfs")
rng = random.Random(13)
vals = {nm: G.solve_cells(op) for nm, op in (("F2", G.f2()), ("FG", G.fg()), ("FA", G.fa()))}

def quotient_cells(cells, ids):
    par = {}
    def f(a):
        while par.get(a, a) != a:
            a = par[a]
        return a
    def union(a, b):
        a, b = f(a), f(b)
        if a != b:
            assert F.part[a] == F.part[b]
            par[max(a, b)] = min(a, b); return True
        return False
    for a, b in ids: union(a, b)
    while True:
        ch = False; seen = {}
        for c in cells:
            cc = tuple(f(v) for v in c)
            for i in range(3):
                key = (i, tuple(cc[j] for j in range(3) if j != i))
                if key in seen and seen[key] != cc[i]:
                    ch |= union(seen[key], cc[i])
                seen.setdefault(key, cc[i])
        if not ch: break
    return sorted(set(tuple(f(v) for v in c) for c in cells))

def rank_le(cells, k, tries=4000):
    verts = sorted(set(v for c in cells for v in c)); adj = V.make_adj(cells, verts); allv = set(verts)
    for _ in range(tries):
        vl = verts[:]; rng.shuffle(vl); Sx = []; known = set()
        for v in vl:
            if v not in known:
                Sx.append(v)
                if len(Sx) > k: break
                known = V.closure_fast(adj, Sx, 0)
                if known >= allv: break
        if len(Sx) <= k and known >= allv: return Sx
    return None

for name, leaves, k in (("level1", L[0:4], 4), ("level2", L[0:16], 5), ("whole", L, 6)):
    cs = sorted(set(c for t in leaves for c in as_cells(F, t)))
    # creation order inside the sub-diagram: verify each cell has a vertex not in earlier cells+generators
    bad = []
    for c, d in itertools.combinations(cs, 2):
        ids = [(a, b) for a, b in zip(c, d) if a != b]
        q = quotient_cells(cs, ids)
        if rank_le(q, k - 1) is None:
            bad.append((c, d, [nm for nm in vals if all(vals[nm][a] == vals[nm][b] for a, b in ids)]))
    print(name, "cells", len(cs), "cell pairs", len(cs) * (len(cs) - 1) // 2, "uncertified merges:", bad)
