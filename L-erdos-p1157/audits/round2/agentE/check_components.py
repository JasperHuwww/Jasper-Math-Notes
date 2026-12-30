# Independent finite sanity checks (DATA, not proof) for the triple-system
# lemmas of ramsey/two.tex, flags.tex, forest.tex, clusters.tex.
# stdlib only.  Run: python3 -I check_components.py [seed] [trials]
import sys, random, itertools
from collections import defaultdict

def angles_of(blocks):
    # blocks: list of frozensets of size 3 (linear). angle = frozenset{i,j}, meeting point
    by_pt = defaultdict(list)
    for i, b in enumerate(blocks):
        for x in b: by_pt[x].append(i)
    ang = {}
    for x, L in by_pt.items():
        for i, j in itertools.combinations(L, 2):
            ang[frozenset((i, j))] = x
    return ang, by_pt

def cover_map(blocks):
    cov = {}
    for i, b in enumerate(blocks):
        for x, y in itertools.combinations(sorted(b), 2):
            cov[(x, y)] = i; cov[(y, x)] = i
    return cov

def analyse(blocks):
    ang, by_pt = angles_of(blocks)
    cov = cover_map(blocks)
    # loose triangles: angle {i,j} at s, joining block c covers pair (u,v), u in bi\s, v in bj\s
    joins = {}
    tri = set()
    for a, s in ang.items():
        i, j = tuple(a)
        ui = [u for u in blocks[i] if u != s]; vj = [v for v in blocks[j] if v != s]
        J = []
        for u in ui:
            for v in vj:
                c = cov.get((u, v))
                if c is not None:
                    J.append(((u, v), c)); tri.add(frozenset((i, j, c)))
        joins[a] = J
    # bow-tie components (union-find on angles)
    par = {a: a for a in ang}
    def f(a):
        while par[a] != a:
            par[a] = par[par[a]]; a = par[a]
        return a
    for t in tri:
        i, j, c = tuple(t)
        A = [frozenset((i, j)), frozenset((i, c)), frozenset((j, c))]
        for x in A[1:]:
            ra, rb = f(A[0]), f(x)
            if ra != rb: par[ra] = rb
    comps = defaultdict(list)
    for a in ang: comps[f(a)].append(a)
    return ang, joins, tri, list(comps.values()), cov

def comp_stats(blocks, ang, joins, tri, comp):
    HK = sorted(set(i for a in comp for i in a))
    pts = set(x for i in HK for x in blocks[i])
    m = len(HK); A = len(comp)
    T = [t for t in tri if frozenset(tuple(t)[:2]) in set(comp) or any(frozenset(p) in set(comp) for p in itertools.combinations(t, 2))]
    T = list(set(T)); L = len(T)
    E = 3 * L - 2 * A
    return HK, pts, m, A, T, L, E

def exploration_order(blocks, comp, joins):
    compset = set(comp)
    start = comp[0]
    order = list(start); seen = set(order)
    queue = [start]; done = {start}
    while queue:
        a = queue.pop(0)
        i, j = tuple(a)
        for (_, c) in joins[a]:
            if c not in seen: seen.add(c); order.append(c)
            for b in (frozenset((i, c)), frozenset((j, c))):
                if b in compset and b not in done:
                    done.add(b); queue.append(b)
    return order

def birth_check(blocks, comp, joins, ang, HK, m, A, T, L, E):
    order = exploration_order(blocks, comp, joins)
    pos = {b: k for k, b in enumerate(order)}
    # tightness check of exploration: every insertion after 2 meets exactly 2 old points
    old = set(blocks[order[0]]) | set(blocks[order[1]])
    tight = True
    for b in order[2:]:
        c = len(set(blocks[b]) & old)
        if c != 2: tight = False
        old |= set(blocks[b])
    Z = 0; Q = 0; D = 0; F2 = 0
    for a in comp:
        i, j = tuple(a); later = max(pos[i], pos[j])
        cnt = sum(1 for (_, c) in joins[a] if pos[c] < later)
        if cnt == 0: Z += 1
        if cnt == 2: F2 += 1
        jj = len(joins[a])
        if jj == 4: Q += 1
        if jj == 2:
            (p1, _), (p2, _) = joins[a]
            if p1[0] != p2[0] and p1[1] != p2[1]: D += 1
    return tight, Z, Q, D

def leaf_g(blocks, t, cov):
    i, j, c = tuple(t)
    B = [blocks[i], blocks[j], blocks[c]]
    # intersection points x and leaves
    leaves = []
    for k in range(3):
        others = [B[l] for l in range(3) if l != k]
        a = list(B[k] - others[0] - others[1])
        leaves.append(a[0])
    g = sum(1 for x, y in itertools.combinations(leaves, 2) if (x, y) in cov)
    arms = [cov[(x, y)] for x, y in itertools.combinations(leaves, 2) if (x, y) in cov]
    return g, arms

def check_system(blocks, sparse, report):
    ang, joins, tri, comps, cov = analyse(blocks)
    totE = 0
    compid = {}
    for idx, comp in enumerate(comps):
        for a in comp: compid[a] = idx
    info = []
    for comp in comps:
        HK, pts, m, A, T, L, E = comp_stats(blocks, ang, joins, tri, comp)
        totE += E
        tightK = (len(pts) == m + 3)
        rec = dict(m=m, A=A, L=L, E=E, tight=tightK)
        if tightK and m >= 3:
            tight, Z, Q, D = birth_check(blocks, comp, joins, ang, HK, m, A, T, L, E)
            if not tight: report.append(("exploration-not-tight", m))
            if E != Q - D - 3 * Z: report.append(("birth-identity-fail", m, E, Q, D, Z))
            gs = 0
            sub = [blocks[i] for i in HK]
            covK = cover_map(sub)
            for t in T:
                g, _ = leaf_g(blocks, t, covK)
                gs += max(g - 1, 0)
            if E > -2 * Z + gs: report.append(("leafcost-fail", m, E, Z, gs))
            # lem:fan
            deg = defaultdict(int)
            for i in HK:
                for x in blocks[i]: deg[x] += 1
            i_int = sum(1 for x in deg if deg[x] >= 2)
            p = sum(1 for i in HK if all(deg[x] >= 2 for x in blocks[i]))
            if E > m - p - 6: report.append(("fan-ineq-fail", m, E, p))
            if L > A - m + 1: report.append(("triangles-fail", m, L, A))
            rec.update(Z=Z, Q=Q, D=D, p=p, HK=HK)
        info.append(rec)
    return totE, info, comps, ang, joins, tri, cov, compid

def is_sparse(blocks):
    n = len(blocks)
    for r in range(2, n + 1):
        for S in itertools.combinations(range(n), r):
            if len(set().union(*[blocks[i] for i in S])) < r + 3: return False
    return True

def grow(m, rng, bias):
    # two-point growth from an angle: yields a tight (hence sparse) family
    blocks = [frozenset((0, 1, 2)), frozenset((0, 3, 4))]
    nxt = 5
    cov = cover_map(blocks)
    while len(blocks) < m:
        pts = sorted(set().union(*blocks))
        cand = [(x, y) for x, y in itertools.combinations(pts, 2) if (x, y) not in cov]
        if not cand: break
        if bias:
            # prefer pairs whose endpoints have high degree (creates triangles)
            deg = defaultdict(int)
            for b in blocks:
                for x in b: deg[x] += 1
            w = [(deg[x] * deg[y]) ** 2 for x, y in cand]
            x, y = rng.choices(cand, weights=w)[0]
        else:
            x, y = rng.choice(cand)
        b = frozenset((x, y, nxt)); nxt += 1
        blocks.append(b)
        for u, v in itertools.combinations(sorted(b), 2): cov[(u, v)] = cov[(v, u)] = len(blocks) - 1
    return blocks

if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    trials = int(sys.argv[2]) if len(sys.argv) > 2 else 2000
    rng = random.Random(seed)
    report = []
    maxE = -99; worst = None; maxcomp = -99
    for tr in range(trials):
        m = rng.randint(3, 16)
        blocks = grow(m, rng, bias=(tr % 2 == 0))
        totE, info, *_ = check_system(blocks, True, report)
        if totE > -2: report.append(("TOTAL-E>-2 in sparse system", totE, blocks))
        if totE > maxE: maxE = totE; worst = blocks
        for r in info:
            maxcomp = max(maxcomp, r["E"])
    print("growth trials", trials, "max total E", maxE, "max component E", maxcomp)
    print("violations", report[:5], len(report))
