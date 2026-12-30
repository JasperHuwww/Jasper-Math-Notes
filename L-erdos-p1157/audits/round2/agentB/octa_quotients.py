"""Max deficiency v-e over all Latin quotients (homomorphic images in linear hosts) of the ordinary
Latin octahedron (Agent B).  Used for E[N_E] = O(n^4) in the random host of the obstruction."""
import itertools
# parts: X = u,x,u2,x2 (0..3); Y = v,y,v2,y2 (4..7); Z = l1..l4 (8..11)
u, x, u2, x2, v, y, v2, y2, l1, l2, l3, l4 = range(12)
CELLS = [(u, v, l1), (u, y, l2), (x, v, l3), (x, y, l4), (u2, v2, l1), (u2, y2, l2), (x2, v2, l3), (x2, y2, l4)]
def partitions(s):
    if not s: yield []; return
    f, rest = s[0], s[1:]
    for p in partitions(rest):
        for i in range(len(p)):
            yield p[:i] + [[f] + p[i]] + p[i + 1:]
        yield [[f]] + p
best = None; seen = 0
for PX in partitions([0, 1, 2, 3]):
    for PY in partitions([4, 5, 6, 7]):
        for PZ in partitions([8, 9, 10, 11]):
            rep = {}
            for P in (PX, PY, PZ):
                for blk in P:
                    for a in blk: rep[a] = min(blk)
            # Latin closure
            def f(a):
                while rep[a] != a: a = rep[a]
                return a
            ch = True
            while ch:
                ch = False; s = {}
                for c in CELLS:
                    cc = tuple(f(t) for t in c)
                    for i in range(3):
                        key = (i, tuple(cc[j] for j in range(3) if j != i))
                        if key in s and f(s[key]) != f(cc[i]):
                            a, b = f(s[key]), f(cc[i]); rep[max(a, b)] = min(a, b); ch = True
                        s.setdefault(key, cc[i])
            cells = set(tuple(f(t) for t in c) for c in CELLS)
            vs = set(t for c in cells for t in c)
            d = len(vs) - len(cells); seen += 1
            if best is None or d > best[0]: best = (d, len(vs), len(cells))
print("quotients examined", seen, "max (v-e, v, e) =", best)
