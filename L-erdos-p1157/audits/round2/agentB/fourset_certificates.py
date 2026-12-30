"""Can the nu-dependent collision pairs be certified by the (7,4)-count N instead of nu?  (Agent B)

For a nu-pair (x,y): form the Latin quotient Q of the diagram with x=y (merge until linear: two
cells sharing two vertices force their third vertices equal).  Look for 4 distinct cells W of Q on
<=7 vertices and a set J with cl(V(W) u J) = V(Q).  Every homomorphism with x=y either maps W onto
4 distinct host cells on <=7 vertices (at most O(N) choices, N = number of 4-sets of cells on <=7
vertices, each with O(1) labellings) times n^|J| for J, or it identifies two cells of W; the latter
forces an extra same-part identification x'=y' (two distinct cells of a linear configuration differ
in >=2 coordinates), and we certify the double identification by a <=5 closure (count <= n^5).
Result per pair: certificate exponent |J| (count <= O(N n^|J|) + O(n^5)).
"""
import random, itertools
from diagram import build
import verify_collisions as V

F, SEEDS, LEAVES, LEVELS = build("dfs")
NV = len(F.part); PART = F.part


def quotient(ident_pairs):
    par = list(range(NV))
    def f(a):
        while par[a] != a:
            par[a] = par[par[a]]; a = par[a]
        return a
    def union(a, b):
        a, b = f(a), f(b)
        if a != b:
            assert PART[a] == PART[b]
            par[max(a, b)] = min(a, b)
            return True
        return False
    for (a, b) in ident_pairs:
        union(a, b)
    while True:
        ch = False
        seen = {}
        for c in F.cells:
            cc = tuple(f(v) for v in c)
            for i in range(3):
                key = (i, tuple(cc[j] for j in range(3) if j != i))
                if key in seen and seen[key] != cc[i]:
                    ch |= union(seen[key], cc[i])
                seen.setdefault(key, cc[i])
        if not ch:
            break
    cells = sorted(set(tuple(f(v) for v in c) for c in F.cells))
    return cells, f


def closure_rank_le5(cells, rng, tries=600):
    verts = sorted(set(v for c in cells for v in c))
    adj = V.make_adj(cells, verts)
    allv = set(verts)
    for _ in range(tries):
        vl = verts[:]; rng.shuffle(vl)
        S = []; known = set()
        for v in vl:
            if v not in known:
                S.append(v)
                if len(S) > 5: break
                known = V.closure_fast(adj, S, 0)
                if known >= allv: break
        if len(S) <= 5 and known >= allv:
            return S
    return None


def best_W(cells, rng):
    verts = sorted(set(v for c in cells for v in c))
    adj = V.make_adj(cells, verts); allv = set(verts)
    best = None
    for W in itertools.combinations(cells, 4):
        vs = set(v for c in W for v in c)
        if len(vs) > 7:
            continue
        # minimal J by increasing size
        rest = [v for v in verts if v not in vs]
        for j in range(0, 5):
            found = None
            for J in itertools.combinations(rest, j):
                if V.closure_fast(adj, list(vs) + list(J), 0) >= allv:
                    found = J; break
            if found is not None:
                if best is None or j < best[0]:
                    best = (j, W, found)
                break
        if best is not None and best[0] <= 3:
            return best
    return best


if __name__ == "__main__":
    import ast
    rng = random.Random(7)
    lines = open("out_verify.txt").read().splitlines()
    recs = [ast.literal_eval(l) for l in lines if l.startswith("(")]
    nu_pairs = [(r[0], r[1]) for r in recs if r[2] in ("TRI", "RECT")]
    from collections import Counter
    summary = Counter()
    for (x, y) in nu_pairs:
        cells, f = quotient([(x, y)])
        nv = len(set(v for c in cells for v in c))
        b = best_W(cells, rng)
        if b is None:
            summary["no (7,4) in quotient"] += 1
            print((x, y), "quotient", (nv, len(cells)), "NO four cells on <=7 vertices")
            continue
        j, W, J = b
        # double identifications needed if two cells of W merge in the host
        Wv = [[v for v in c] for c in W]
        ok = True
        for c1, c2 in itertools.combinations(W, 2):
            # merging c1,c2 identifies each coordinate; pick original representatives
            extra = [(a, b2) for a, b2 in zip(c1, c2) if a != b2]
            cells2, f2 = quotient([(x, y)] + extra)
            if closure_rank_le5(cells2, rng) is None:
                ok = False
        summary[("J=%d" % j, "double-ids certified" if ok else "double-id NOT certified")] += 1
        print((x, y), "quotient", (nv, len(cells)), "W", W, "J", J, "double ok" if ok else "DOUBLE FAIL")
    print(dict(summary))
