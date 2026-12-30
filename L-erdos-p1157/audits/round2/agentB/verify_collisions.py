"""Independent verifier for the 815 collision pairs of triangle-splitting.md (Agent B, round 2).

Builds the diagram from diagram.py (own construction), then for every pair of distinct vertices in
the same part, identifies them and searches for an UPPER-BOUND certificate on the number of
homomorphisms (assignments of the six seeds whose 64 completions all exist in the host and map the
two vertices to the same host vertex).  Certificates (all logic re-derived here):

 C5  closure certificate:  a set S of <=5 vertices whose Latin closure in the identified diagram is
     everything.  Count <= n^5.  [Latin closure: two known vertices of a cell determine the third.]
 TRI Latin-triangle certificate: a 6-set B whose closure is everything, split into 3 frozen and 3
     active vertices; disjoint-mask propagation yields a cell whose three vertices carry masks
     {1,2},{1,3},{2,3}.  Count <= n^3 * p(E) n^3 <= nu^(1/8) n^6 by face-triangles (1) / standard
     Cauchy-Schwarz (octahedron = K^(3)_{2,2,2} is "Sidorenko" for 3-partite 3-graphs).
 RECT rectangle certificate: 4 cells (u,v,l1),(u,y,l2),(x,v,l3),(x,y,l4) in one orientation and a set
     J (|J|<=2) such that cl({u,x,v,y} u J) = everything and l1..l4, J lie in cl(S) for some |S|<=5.
     Count <= sum_l b(l) m(l) <= sqrt(n^2 * n^5 * N_E) = n^6 sqrt(nu).

Also: the original rule 'one active input' is a special case of C5 (it is a closure argument), and
the original 'one occurrence' rule is also a special case of C5 (proved in the notes).
"""
import sys, random, itertools
from collections import Counter
from diagram import build

F, SEEDS, LEAVES, LEVELS = build("dfs")
NV = len(F.part)
PART = F.part
CELLS = F.cells


CUR = {}


def identified_cells(x, y):
    """Cells after replacing y by x (y > x)."""
    CUR["x"], CUR["y"] = x, y
    return [tuple(x if v == y else v for v in c) for c in CELLS]


def seeds_now():
    return [CUR["x"] if s == CUR["y"] else s for s in SEEDS]


def closure(cells, start):
    known = set(start)
    changed = True
    while changed:
        changed = False
        for c in cells:
            k = sum(1 for v in c if v in known)
            if k == 2:
                for v in c:
                    if v not in known:
                        known.add(v)
                changed = True
    return known


def closure_fast(adj, start, target_size):
    """Queue-based closure; adj[v] = list of (u, w) such that {v,u,w} is a cell."""
    known = set(start)
    stack = list(start)
    while stack:
        v = stack.pop()
        for (u, w) in adj[v]:
            if u in known and w not in known:
                known.add(w); stack.append(w)
            elif w in known and u not in known:
                known.add(u); stack.append(u)
    return known


def make_adj(cells, verts):
    adj = {v: [] for v in verts}
    for (a, b, c) in cells:
        if len({a, b, c}) < 3:
            continue
        adj[a].append((b, c)); adj[b].append((a, c)); adj[c].append((a, b))
    return adj


def find_C5(cells, verts, tries=1500, rng=None):
    """Search for <=5 vertices generating everything (Latin closure)."""
    adj = make_adj(cells, verts)
    allv = set(verts)
    # deterministic candidates: 5-subsets of the six seeds
    for drop in range(6):
        S = sorted(set(s for i, s in enumerate(seeds_now()) if i != drop))
        if closure_fast(adj, S, len(allv)) >= allv:
            return S
    # randomized greedy: random order, add vertex if not yet in closure
    vl = sorted(allv)
    for _ in range(tries):
        rng.shuffle(vl)
        S = []; known = set()
        for v in vl:
            if v not in known:
                S.append(v)
                if len(S) > 5:
                    break
                known = closure_fast(adj, S, len(allv))
                if known >= allv:
                    break
        if len(S) <= 5 and known >= allv:
            return S
    return None


def propagate(cells, active, frozen):
    """Disjoint-mask propagation.  Returns ('TRI', cell) if a cell gets masks {3,5,6},
    ('ONE', cell) if a fully known cell has a bit at exactly one vertex, else None.
    Justification: every value is a partial function of the active inputs, injective in each
    live input separately (induction: v=L(u,w), masks disjoint, Latin injectivity)."""
    val = {v: 0 for v in frozen}
    for i, v in enumerate(active):
        val[v] = 1 << i
    changed = True
    while changed:
        changed = False
        for c in cells:
            if len(set(c)) < 3:
                continue
            ms = [val.get(v) for v in c]
            kn = [m for m in ms if m is not None]
            if len(kn) == 3:
                if sorted(kn) == [3, 5, 6]:
                    return ("TRI", c)
                for i in range(3):
                    if ms[i] & ~(ms[(i + 1) % 3] | ms[(i + 2) % 3]):
                        return ("ONE", c)
            elif len(kn) == 2:
                m1, m2 = kn
                if m1 & m2 == 0:
                    v = [w for w, m in zip(c, ms) if m is None][0]
                    val[v] = m1 | m2
                    changed = True
    return None


def propagate_multi(cells, active, frozen):
    """Like propagate, but every vertex keeps ALL masks obtainable by disjoint-mask derivations.
    Mixing derivations is legitimate: each derivation is a partial function agreeing with the true
    value on every genuine assignment, injective in each of its live inputs."""
    can = {v: {0} for v in frozen}
    for i, v in enumerate(active):
        can[v] = {1 << i}
    cs = [c for c in cells if len(set(c)) == 3]
    while True:
        before = sum(len(m) for m in can.values())
        for c in cs:
            for i in range(3):
                a, b, d = c[i], c[(i + 1) % 3], c[(i + 2) % 3]
                if b in can and d in can:
                    for mb in list(can[b]):
                        for md in list(can[d]):
                            if mb & md == 0:
                                can.setdefault(a, set()).add(mb | md)
            if all(v in can for v in c):
                for ma in can[c[0]]:
                    for mb in can[c[1]]:
                        for mc in can[c[2]]:
                            if sorted((ma, mb, mc)) == [3, 5, 6]:
                                return ("TRI", c, (ma, mb, mc))
        if sum(len(m) for m in can.values()) == before:
            return None


def find_TRI(cells, verts, rng, tries=300):
    adj = make_adj(cells, verts)
    allv = set(verts)
    sn = sorted(set(seeds_now()))
    bases = [sn] if len(sn) == 6 else []
    # one-exchange neighbourhood of the seeds
    for d in sn:
        for w in sorted(allv):
            if w in sn: continue
            B = sorted(set(sn) - {d} | {w})
            if len(B) == 6 and closure_fast(adj, B, 0) >= allv:
                bases.append(B)
    vl = sorted(allv)
    for _ in range(tries):
        rng.shuffle(vl)
        S = []; known = set()
        for v in vl:
            if v not in known:
                S.append(v)
                known = closure_fast(adj, S, len(allv))
                if known >= allv:
                    break
        if len(S) == 6:
            bases.append(list(S))
    for B in bases:
        assert closure_fast(adj, B, len(allv)) >= allv
        for A in itertools.combinations(B, 3):
            fr = [v for v in B if v not in A]
            r = propagate(cells, list(A), fr)
            if r and r[0] == "TRI":
                return (B, A, r[1])
    for B in bases:
        for A in itertools.combinations(B, 3):
            fr = [v for v in B if v not in A]
            r = propagate_multi(cells, list(A), fr)
            if r:
                return (B, A, r[1])
    # two-exchange neighbourhood (only reached if everything above failed)
    seen = set(tuple(b) for b in bases)
    for B1 in list(bases[1:]):
        for d in B1:
            for w in sorted(allv):
                if w in B1: continue
                B = tuple(sorted(set(B1) - {d} | {w}))
                if B in seen or len(B) != 6: continue
                seen.add(B)
                if not closure_fast(adj, B, 0) >= allv: continue
                for A in itertools.combinations(B, 3):
                    fr = [v for v in B if v not in A]
                    r = propagate_multi(cells, list(A), fr)
                    if r:
                        return (list(B), A, r[1])
    return None


def rectangles(cells):
    """All 4-cell rectangles in the identified diagram: orientation i = output part."""
    out = []
    cs = [c for c in cells if len(set(c)) == 3]
    for i in range(3):
        j, k = [q for q in range(3) if q != i]
        by = {}
        for c in cs:
            by[(c[j], c[k])] = c
        rows = {}
        for c in cs:
            rows.setdefault(c[j], []).append(c)
        rl = sorted(rows)
        for u, x in itertools.combinations(rl, 2):
            cols_u = {c[k]: c for c in rows[u]}
            cols_x = {c[k]: c for c in rows[x]}
            common = sorted(set(cols_u) & set(cols_x))
            for v, yy in itertools.combinations(common, 2):
                four = [cols_u[v], cols_u[yy], cols_x[v], cols_x[yy]]
                lam = [c[i] for c in four]
                out.append((i, (u, x, v, yy), lam, four))
    return out


def find_RECT(cells, verts, rng):
    adj = make_adj(cells, verts)
    allv = set(verts)
    vl = sorted(allv)
    for (i, rc, lam, four) in rectangles(cells):
        base = set(rc)
        # J of size 0,1,2
        Js = [()] + [(w,) for w in vl] + list(itertools.combinations(vl, 2))
        for J in Js:
            if closure_fast(adj, list(base) + list(J), len(allv)) >= allv:
                target = set(lam) | set(J)
                S = gen_target(adj, target, allv, rng)
                if S is not None:
                    return (i, rc, lam, J, S)
                break  # minimal J for this rectangle found; try next rectangle
    return None


def gen_target(adj, target, allv, rng, tries=300):
    """Find <=5 vertices whose closure contains target."""
    tl = sorted(target)
    if len(tl) <= 5:
        return tl
    for drop in tl:
        S = [t for t in tl if t != drop]
        if closure_fast(adj, S, 0) >= target:
            return S
    vl = sorted(allv)
    for _ in range(tries):
        rng.shuffle(vl)
        S = []; known = set()
        for v in vl:
            if v not in known:
                S.append(v)
                if len(S) > 5: break
                known = closure_fast(adj, S, 0)
                if known >= target: break
        if len(S) <= 5 and known >= target:
            return S
    return None


def main():
    rng = random.Random(12345)
    stats = Counter()
    records = []
    unresolved = []
    pairs = [(x, y) for x in range(NV) for y in range(x + 1, NV) if PART[x] == PART[y]]
    assert len(pairs) == 815
    for (x, y) in pairs:
        cells = identified_cells(x, y)
        verts = sorted(set(v for c in cells for v in c))
        S = find_C5(cells, verts, rng=rng)
        if S is not None:
            # re-verify from scratch with the naive closure
            assert closure(cells, S) >= set(verts) and len(S) <= 5
            stats["C5"] += 1; records.append((x, y, "C5", S)); continue
        t = find_TRI(cells, verts, rng)
        if t is not None:
            B, A, cell = t
            assert closure(cells, B) >= set(verts)
            fr = [v for v in B if v not in A]
            r2 = propagate(cells, list(A), fr)
            assert (r2 and r2[0] == "TRI") or propagate_multi(cells, list(A), fr)
            stats["TRI"] += 1; records.append((x, y, "TRI", t)); continue
        r = find_RECT(cells, verts, rng)
        if r is not None:
            i, rc, lam, J, S = r
            assert closure(cells, list(rc) + list(J)) >= set(verts)
            assert closure(cells, S) >= set(lam) | set(J) and len(S) <= 5 and len(J) <= 2
            stats["RECT"] += 1; records.append((x, y, "RECT", r)); continue
        stats["NONE"] += 1; unresolved.append((x, y))
    print("pairs", len(pairs), dict(stats))
    print("unresolved", unresolved)
    return records


if __name__ == "__main__":
    recs = main()
    if "--list" in sys.argv:
        for r in recs:
            if r[2] != "C5":
                print(r)
