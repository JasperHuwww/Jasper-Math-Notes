"""Exact per-slot bounds, with repeats, for shared-pin §8."""
from collections import Counter, defaultdict
from itertools import product
from check_shared_arms import sample_latin

stats = Counter()


def test(rows, J):
    n = len(rows)
    R = range(n)
    pairs = {(x, y): rows[x][y] for x, y in product(R, repeat=2)}
    YZ = {(y, z): x for (x, y), z in pairs.items()}
    XZ = {(x, z): y for (x, y), z in pairs.items()}
    assert len(YZ) == len(XZ) == n*n
    loads = defaultdict(Counter)
    punctures = Counter()
    edge_load = Counter()
    for a, b, c in product(R, repeat=3):
        paths = []
        for p in R:
            u = pairs[p, a]
            j = YZ[b, u]
            z = pairs[j, c]
            paths.append((p, u, j, z, XZ[p, z]))
        H = Counter(t[-1] for t in paths)
        for s, u, j, z, _ in paths:
            for y, t in H.items():
                punctures[s, y, z] += t
            for p, v, l, w, y in paths:
                if H[y] > J:
                    continue
                x = YZ[y, z]
                for pp, vv, ll, ww, t in paths:
                    if H[t] > J:
                        continue
                    xp = YZ[t, z]
                    q = loads[y, t, z]
                    for slot, val in enumerate((a, b, c, s, j, u, p, l, v, w, pp, ll, vv, ww)):
                        q[slot, val] += 1
                    edges = ((s, a), (j, b), (j, c), (p, a), (l, b), (l, c), (p, y),
                             (pp, a), (ll, b), (ll, c), (pp, t), (x, y), (x, t), (xp, y), (xp, t))
                    for i, e in enumerate(edges):
                        edge_load[i, e] += 1
                    stats["full assignments"] += 1
    assert max(edge_load.values()) <= n**4
    stats["edge bounds"] += len(edge_load)
    for (y, t, z), current in loads.items():
        for (i, val), c in current.items():
            if i == 3:
                assert c <= J*punctures[val, y, z]
                stats["puncture bounds"] += 1
            else:
                assert c <= J*n*n
                stats["other position bounds"] += 1


if __name__ == "__main__":
    for n in (3, 5, 6, 8):
        test(sample_latin(n), 3)
    for n in (3, 5):
        test([[(x+y) % n for y in range(n)] for x in range(n)], n)
    print(sorted(stats.items()))
