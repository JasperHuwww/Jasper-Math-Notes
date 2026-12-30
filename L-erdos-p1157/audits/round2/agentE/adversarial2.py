# Variant: greedy maximizing the maximum component excess (forces many arrows),
# plus explicit paper examples. Checks: total E<=-2, forest, cover>=5, leafcost, birth identity.
import sys, random, itertools
sys.path.insert(0, '.')
from check_components import analyse, comp_stats, cover_map, check_system, grow
from adversarial import arrows, is_forest, min_cover_ge5

def maxcompE(blocks):
    ang, joins, tri, comps, cov = analyse(blocks)
    best = -99
    for c in comps:
        HK, pts, m, A, T, L, E = comp_stats(blocks, ang, joins, tri, c)
        best = max(best, E + 0.01*m)
    return best

def greedy2(m, rng, eps):
    blocks = [frozenset((0, 1, 2)), frozenset((0, 3, 4))]; nxt = 5
    while len(blocks) < m:
        cov = cover_map(blocks)
        pts = sorted(set().union(*blocks))
        cand = [(x, y) for x, y in itertools.combinations(pts, 2) if (x, y) not in cov]
        if not cand: break
        if rng.random() < eps: x, y = rng.choice(cand)
        else:
            rng.shuffle(cand); bv = -1e9
            for (u, v) in cand[:50]:
                val = maxcompE(blocks + [frozenset((u, v, nxt))])
                if val > bv: bv = val; x, y = u, v
        blocks.append(frozenset((x, y, nxt))); nxt += 1
    return blocks

def full(blocks, tag, bad, stats):
    report = []
    totE, info, comps, ang, joins, tri, cov, cid = check_system(blocks, True, report)
    bad += [(tag,)+tuple(r[:5]) for r in report]
    if totE > -2: bad.append((tag, "TOTAL", totE))
    arr, comps2 = arrows(blocks)
    if arr is None: bad.append((tag, "ARM"))
    elif not is_forest(len(comps2), arr): bad.append((tag, "NOT FOREST", arr))
    else: stats['arrows'] = max(stats.get('arrows', 0), len(arr))
    for comp in comps:
        HK, pts, mm, A, T, L, E = comp_stats(blocks, ang, joins, tri, comp)
        stats['maxC'] = max(stats.get('maxC', -99), E)
        if E >= -1 and mm >= 3:
            stats['ncov'] = stats.get('ncov', 0) + 1
            ok, C = min_cover_ge5(blocks, comp, HK)
            if not ok: bad.append((tag, "COVER<5", E, C))
    stats['maxT'] = max(stats.get('maxT', -99), totE)
    return totE, info

bad = []; stats = {}
# paper example 1: loose triangle + six private completions
x1,x2,x3,a1,a2,a3 = range(6)
ex1 = [frozenset(s) for s in [(x2,x3,a1),(x1,x3,a2),(x1,x2,a3),(a1,x1,6),(a2,x2,7),(a3,x3,8),(a1,a2,9),(a1,a3,10),(a2,a3,11)]]
t, info = full(ex1, "ex1", bad, stats); print("ex1 total E", t, [(r['A'], r['L'], r['E']) for r in info])
# paper example 2: eleven triples
names = "abc ade bdf afg beh ahi bgj dgk dhl efm egn".split()
ex2 = [frozenset(s) for s in names]
t, info = full(ex2, "ex2", bad, stats); print("ex2 total E", t, [(r['A'], r['L'], r['E']) for r in info])
# chain {i,i+2,i+3}
for m in range(3, 12):
    ch = [frozenset((i, i+2, i+3)) for i in range(1, m+1)]
    t, info = full(ch, "chain%d" % m, bad, stats)
    assert any(r['E'] == -3 and r['A'] == 3*m-6 for r in info), (m, info)
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 3
trials = int(sys.argv[2]) if len(sys.argv) > 2 else 200
rng = random.Random(seed)
for tr in range(trials):
    m = rng.randint(8, 20)
    full(greedy2(m, rng, rng.choice([0.0, 0.1, 0.3])), "g2", bad, stats)
for tr in range(4*trials):
    full(grow(rng.randint(5, 22), rng, bias=True), "rg", bad, stats)
print(stats)
print("violations", len(bad), bad[:5])
