# Ambient (non-sparse) checks: random STS(n) by Stinson hill-climbing, random 2-colourings
# (uniform and biased), check per-tight-component lemmas (birth identity, leafcost,
# lem:fan, L<=A-m+1) and Goodman/angle bookkeeping identities used in Thm 7.1 proof.
import sys, random, itertools
from collections import defaultdict
sys.path.insert(0, '.')
from check_components import check_system, analyse

def stinson(n, rng):
    live = {x: set(range(n)) - {x} for x in range(n)}
    other = {}
    blocks = set()
    need = n*(n-1)//6
    while len(blocks) < need:
        x = rng.choice([v for v in range(n) if live[v]])
        y, z = rng.sample(sorted(live[x]), 2)
        if z in live[y]:
            pass
        else:
            w = other[(y, z)]
            blocks.discard(frozenset((y, z, w)))
            for a, b in ((y, z), (y, w), (z, w)):
                del other[(a, b)]; del other[(b, a)]
                live[a].add(b); live[b].add(a)
        B = frozenset((x, y, z)); blocks.add(B)
        for a, b in ((x, y), (x, z), (y, z)):
            c = next(iter(B - {a, b}))
            other[(a, b)] = c; other[(b, a)] = c
            live[a].discard(b); live[b].discard(a)
    return [frozenset(b) for b in blocks]

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 5
rng = random.Random(seed)
bad = []; ntight = 0; goodman_bad = 0
for n in [7, 9, 13, 15, 19, 21, 25, 27, 31]:
    for rep in range(6 if n < 25 else 3):
        S = stinson(n, rng)
        assert len(S) == n*(n-1)//6
        for col in range(4):
            p = [0.5, 0.5, 0.3, 0.1][col]
            c = [1 if rng.random() < p else 0 for _ in S]
            tot_j2 = 0; monoT = 0; A_all = 0
            for colour in (0, 1):
                H = [S[i] for i in range(len(S)) if c[i] == colour]
                if len(H) < 2: continue
                report = []
                totE, info, comps, ang, joins, tri, cov, cid = check_system(H, False, report)
                bad += report
                ntight += sum(1 for r in info if r['tight'] and r['m'] >= 3)
                A_all += len(ang); monoT += len(tri)
            # Goodman check: mono loose triangles = 6A? identity 3L = 6A - n^3/4 type:
            # exact: #mono triangles in coloured K_n = C(n,3) - 1/2 sum_v r'_v b'_v
            deg = defaultdict(lambda: [0, 0])
            for i, B in enumerate(S):
                for x in B: deg[x][c[i]] += 1
            mono_shadow = n*(n-1)*(n-2)//6 - sum(2*deg[v][0]*2*deg[v][1] for v in range(n))//2
            if mono_shadow != monoT + len(S): goodman_bad += 1
print("tight components checked", ntight, "lemma violations", len(bad), bad[:3], "goodman mismatches", goodman_bad)
