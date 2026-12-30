"""Integer proof of the finite sign implication in plane-profiles.md §3."""
from collections import Counter
from itertools import product, combinations


def plane():
    T = [p for p in product(range(3), repeat=3) if sum(p) % 3 == 0]
    assert len(T) == 9
    pairs = []
    for z in range(3):
        x, y = sorted({0, 1, 2}-{z})
        xy = {(t[x], t[y]): i for i, t in enumerate(T)}
        for w in range(3):
            for i, j in combinations([i for i, t in enumerate(T) if t[z] == w], 2):
                k, l = xy[T[i][x], T[j][y]], xy[T[j][x], T[i][y]]
                assert len({i, j, k, l}) == 4
                pairs.append((i, j, k, l))
    assert len(set((a, b) for a, b, _, _ in pairs)) == len(pairs) == 27
    return pairs


def bipartite(edges):
    remaining = set(range(9))
    while remaining:
        start = remaining.pop()
        seen = [start]
        colour = {start: 0}
        for v in seen:
            for a, b in edges:
                if v not in (a, b):
                    continue
                u = a+b-v
                if u in remaining:
                    seen.append(u)
                    remaining.remove(u)
                    colour[u] = 1-colour[v]
                elif colour[u] == colour[v]:
                    return False
    return True


def exhaustive():
    pairs = plane()
    counts = Counter()
    for q in product((-1, 0, 1), repeat=9):
        counts["all"] += 1
        if sum(q) < 0 or not any(q):
            continue
        counts["nonzero nonnegative sum"] += 1
        edges = [(k, l) for i, j, k, l in pairs if q[i]+q[j] > 0]
        if any(q[k]+q[l] != 0 for k, l in edges):
            continue
        counts["real sum obstruction absent"] += 1
        assert not bipartite(edges)
        assert not any(all(m[k] != m[l] for k, l in edges)
                       for m in product((0, 1), repeat=9))
    print(dict(counts))


if __name__ == "__main__":
    exhaustive()
