"""Cell-merge analysis (Agent B).  A homomorphic image of the diagram is a (e'+6, e')-configuration
whose e' = number of DISTINCT image cells (vertex collisions alone never hurt a (v,e)-configuration).
Two formal cells c != c' have the same image iff all three coordinates are identified.  For each of
the C(64,2) cell pairs, form the Latin quotient with c ~ c' and test closure rank <= 5 (then such
homomorphisms number <= n^5 in ANY host, no nu needed).  Report pairs without such a certificate and
whether they merge identically in group hosts."""
import itertools, random
from diagram import build
from fourset_certificates import quotient
import verify_collisions as V
import group_collisions as G

F, S, L, LV = build("dfs")
rng = random.Random(11)
vals = {nm: G.solve_cells(op) for nm, op in (("F2", G.f2()), ("FG", G.fg()), ("FA", G.fa()))}

def rank5(cells, tries=4000):
    verts = sorted(set(v for c in cells for v in c)); adj = V.make_adj(cells, verts); allv = set(verts)
    # seeds-minus-one first
    for _ in range(tries):
        vl = verts[:]; rng.shuffle(vl); Sx = []; known = set()
        for v in vl:
            if v not in known:
                Sx.append(v)
                if len(Sx) > 5: break
                known = V.closure_fast(adj, Sx, 0)
                if known >= allv: break
        if len(Sx) <= 5 and known >= allv:
            assert V.closure(cells, Sx) >= allv
            return Sx
    return None

bad = []
for i, j in itertools.combinations(range(len(F.cells)), 2):
    c, d = F.cells[i], F.cells[j]
    ids = [(a, b) for a, b in zip(c, d) if a != b]
    cells, f = quotient(ids)
    if rank5(cells) is None:
        grp = [nm for nm in vals if all(vals[nm][a] == vals[nm][b] for a, b in ids)]
        bad.append((i, j, c, d, grp))
print("cell pairs", len(F.cells) * (len(F.cells) - 1) // 2, "without rank<=5 certificate:", len(bad))
for b in bad:
    print(b)
