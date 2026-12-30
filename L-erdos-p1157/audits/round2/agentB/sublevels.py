"""Collision analysis for the level-1 (13,9) and level-2 (30,25) sub-diagrams (Agent B).
Level-1 family has Omega(n^4) members (4 free variables), level-2 Omega(n^5).  For each same-part pair
of the sub-diagram: closure rank <= k-1 after identification gives count <= n^(k-1) = o(n^k) with no
nu; otherwise report (and test identical coincidence in F2 / free-group hosts)."""
import itertools, random
from diagram import build, as_cells
import verify_collisions as V
import group_collisions as G

F, S, L, LV = build("dfs")

def sub(leaves):
    cs = sorted(set(c for t in leaves for c in as_cells(F, t)))
    return cs

def rank_le(cells, k, rng, tries=3000):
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

rng = random.Random(3)
vals = {nm: G.solve_cells(op) for nm, op in (("F2", G.f2()), ("FG", G.fg()), ("FA", G.fa()))}
for name, leaves, k in (("level1", L[0:4], 4), ("level2", L[0:16], 5)):
    cs = sub(leaves); verts = sorted(set(v for c in cs for v in c))
    assert rank_le(cs, k, rng) is not None and rank_le(cs, k - 1, rng) is None
    bad = []; npairs = 0
    for x, y in itertools.combinations(verts, 2):
        if F.part[x] != F.part[y]: continue
        npairs += 1
        ci = [tuple(x if v == y else v for v in c) for c in cs]
        if rank_le(ci, k - 1, rng) is None:
            bad.append((x, y, [nm for nm in vals if vals[nm][x] == vals[nm][y]]))
    print(name, (len(verts), len(cs)), "generators", k, "same-part pairs", npairs,
          "pairs WITHOUT a rank-(k-1) certificate:", bad)
