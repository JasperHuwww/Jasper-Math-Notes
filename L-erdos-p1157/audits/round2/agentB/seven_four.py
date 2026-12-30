"""Detect (7,4)-configurations (4 distinct cells on <=7 vertices) in Latin quotients of the diagram
after identifying same-part vertex pairs (Agent B).  Uses: in a linear 3-graph every (7,4) contains a
(6,3) triangle (3 pairwise-intersecting cells without a common vertex) plus a cell meeting its 6
vertices twice; also checks degenerate 4-sets via brute force on small spans when needed."""
import itertools, ast
from collections import Counter
from fourset_certificates import quotient
from diagram import build
F, SEEDS, LEAVES, LEVELS = build("dfs")
NV = len(F.part); PART = F.part


def has74(cells):
    cells = list(cells)
    by_v = {}
    for i, c in enumerate(cells):
        for v in c:
            by_v.setdefault(v, []).append(i)
    vs = [set(c) for c in cells]
    found = 0
    for i, j, k in itertools.combinations(range(len(cells)), 3):
        a, b, c = vs[i], vs[j], vs[k]
        if len(a & b) == 1 and len(b & c) == 1 and len(a & c) == 1 and not (a & b & c):
            U = a | b | c
            for m in range(len(cells)):
                if m in (i, j, k): continue
                if len(vs[m] & U) >= 2:
                    return (cells[i], cells[j], cells[k], cells[m])
    return None


def brute_min_span4(cells):
    best = 99
    for W in itertools.combinations(cells, 4):
        s = len(set(v for c in W for v in c))
        best = min(best, s)
    return best


if __name__ == "__main__":
    lines = open("out_verify.txt").read().splitlines()
    recs = [ast.literal_eval(l) for l in lines if l.startswith("(")]
    nu_pairs = [(r[0], r[1]) for r in recs if r[2] in ("TRI", "RECT")]
    allpairs = [(x, y) for x in range(NV) for y in range(x + 1, NV) if PART[x] == PART[y]]
    single = Counter(); span = Counter()
    for p in allpairs:
        cells, f = quotient([p])
        nv = len(set(v for c in cells for v in c))
        single[(nv, len(cells), has74(cells) is not None)] += 1
    print("single identifications (v,e,has(7,4)) :", dict(single))
    # min span of 4 cells in a few nu-quotients (brute force)
    for p in nu_pairs[:3]:
        cells, f = quotient([p]); print("nu pair", p, "min span of 4 cells", brute_min_span4(cells))
    dbl = Counter(); ex = []
    for p, q in itertools.combinations(nu_pairs, 2):
        cells, f = quotient([p, q])
        nv = len(set(v for c in cells for v in c))
        h = has74(cells)
        dbl[(nv, len(cells), h is not None)] += 1
        if h and len(ex) < 5: ex.append((p, q, nv, len(cells), h))
    print("double identifications of nu-pairs (v,e,has(7,4)):", sorted(dbl.items()))
    print("examples:", ex)
