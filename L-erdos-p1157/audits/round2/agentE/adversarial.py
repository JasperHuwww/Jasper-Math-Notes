# Greedy/random adversarial search for sparse (two-point growth) triple families
# maximizing total excess 3L-2A, and maximizing a single component's E.
# Also checks forest property of arrows (Lemma forest) and Lemma cover for E>=-1 components.
import sys, random, itertools
from collections import defaultdict
sys.path.insert(0, '.')
from check_components import analyse, comp_stats, cover_map, leaf_g, check_system

def total_E(blocks):
    ang, joins, tri, comps, cov = analyse(blocks)
    return 3*len(tri) - 2*len(ang)

def arrows(blocks):
    ang, joins, tri, comps, cov = analyse(blocks)
    cid = {}
    for k, c in enumerate(comps):
        for a in c: cid[a] = k
    arr = []
    for k, comp in enumerate(comps):
        HK, pts, m, A, T, L, E = comp_stats(blocks, ang, joins, tri, comp)
        if m < 3: continue
        covK = cover_map([blocks[i] for i in HK])
        # map local indices back
        loc = {i: HK[i] for i in range(len(HK))}
        for t in T:
            g, arms = leaf_g(blocks, t, covK)
            if g >= 2:
                a = frozenset((loc[arms[0]], loc[arms[1]]))
                if a in set(comp): return None, "arm angle in source!"
                arr.append((k, cid[a]))
    return arr, comps

def is_forest(nv, edges):
    par = list(range(nv))
    def f(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    for u, v in edges:
        a, b = f(u), f(v)
        if a == b: return False
        par[a] = b
    return True

def min_cover_ge5(blocks, comp, HK):
    for r in range(1, 5):
        for C in itertools.combinations(HK, r):
            Cs = set(C)
            if all(any(i in Cs for i in a) for a in comp): return False, C
    return True, None

def greedy(m, rng, eps):
    blocks = [frozenset((0, 1, 2)), frozenset((0, 3, 4))]
    nxt = 5
    while len(blocks) < m:
        cov = cover_map(blocks)
        pts = sorted(set().union(*blocks))
        cand = [(x, y) for x, y in itertools.combinations(pts, 2) if (x, y) not in cov]
        if not cand: break
        if rng.random() < eps:
            x, y = rng.choice(cand)
        else:
            rng.shuffle(cand)
            best = None; bv = -10**9
            for (x, y) in cand[:60]:
                v = total_E(blocks + [frozenset((x, y, nxt))])
                if v > bv: bv = v; best = (x, y)
            x, y = best
        blocks.append(frozenset((x, y, nxt))); nxt += 1
    return blocks

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 7
trials = int(sys.argv[2]) if len(sys.argv) > 2 else 200
rng = random.Random(seed)
bad = []; maxT = -99; maxC = -99; nE1 = 0
for tr in range(trials):
    m = rng.randint(6, 18)
    blocks = greedy(m, rng, eps=rng.choice([0.0, 0.2, 0.5]))
    report = []
    totE, info, comps, ang, joins, tri, cov, cid = check_system(blocks, True, report)
    bad += report
    maxT = max(maxT, totE)
    if totE > -2: bad.append(("TOTAL", totE, blocks))
    arr, comps2 = arrows(blocks)
    if arr is None: bad.append(("ARM", comps2, blocks))
    else:
        if not is_forest(len(comps2), arr): bad.append(("NOT FOREST", arr, blocks))
    for k, comp in enumerate(comps):
        HK, pts, mm, A, T, L, E = comp_stats(blocks, ang, joins, tri, comp)
        maxC = max(maxC, E)
        if E >= -1 and mm >= 3:
            nE1 += 1
            ok, C = min_cover_ge5(blocks, comp, HK)
            if not ok: bad.append(("COVER<5", E, C, blocks))
print("trials", trials, "max total E", maxT, "max comp E", maxC, "#comps E>=-1 tested for cover", nE1)
print("violations", len(bad), bad[:3])
