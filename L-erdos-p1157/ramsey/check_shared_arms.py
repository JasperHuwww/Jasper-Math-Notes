"""Exact enumeration for shared-pin §6, including a nonempty simple diagram."""
from collections import Counter, defaultdict
from itertools import permutations
from random import Random

rng = Random(13810101)


def sample_latin(n):
    rows = []
    remaining = [set(range(n)) for y in range(n)]
    for _ in range(n):
        pos = {}

        def insert(y, seen):
            candidates = sorted(remaining[y])
            rng.shuffle(candidates)
            for z in candidates:
                if z in seen:
                    continue
                seen.add(z)
                if z not in pos or insert(pos[z], seen):
                    pos[z] = y
                    return True
            return False

        assert all(insert(y, set()) for y in range(n))
        row = [0]*n
        for z, y in pos.items():
            row[y] = z
            remaining[y].remove(z)
        rows.append(row)
    return rows


def check(n, J, retention):
    rows = sample_latin(n)
    R = range(n)
    xy = {(x, y): rows[x][y] for x in R for y in R if rng.randrange(100) < retention}
    yz = {(y, z): x for (x, y), z in xy.items()}
    xz = {(x, z): y for (x, y), z in xy.items()}
    assert len(xy) == len(yz) == len(xz)
    loads = defaultdict(Counter)
    count = Counter()
    for a, b, c in permutations(R, 3):
        paths, closed = [], []
        for i in R:
            u = xy.get((i, a))
            j = yz.get((b, u))
            w = xy.get((j, c))
            if w is None:
                continue
            assert i != j and u != w
            paths.append((i, j, u, w))
            y = xz.get((i, w))
            if y is not None:
                assert y != a and y != c
                if y != b:
                    closed.append((i, j, u, w, y))
        H = Counter(t[-1] for t in closed)
        for p, l, v, w, y in closed:
            if H[y] > J:
                continue
            for pp, ll, vv, ww, t in closed:
                if t == y or H[t] > J:
                    continue
                cross_u = Counter()
                for s, j, u, z in paths:
                    x, xp = yz.get((y, z)), yz.get((t, z))
                    if x is None or xp is None:
                        continue
                    assert x != xp and x != j and xp != j
                    r, rp = xy.get((x, t)), xy.get((xp, y))
                    if r is None or rp is None:
                        continue
                    count["ordered assignments"] += 1
                    assert z != r and z != rp
                    cross_u[r] += 1
                    if len({s, j, p, l, pp, ll, x, xp}) != 8:
                        continue
                    if len({u, z, v, w, vv, ww, r, rp}) != 8-(r == rp):
                        continue
                    count["simple assignments"] += 1
                    count["seven-vertex core"] += int(r != rp)
                    levels = (a, b, c, s, j, u, p, l, v, w, pp, ll, vv, ww)
                    for i, val in enumerate(levels):
                        loads[y, t, z][i, val] += 1
                assert max(cross_u.values(), default=0) <= 1
    for f in loads.values():
        for (i, val), c in f.items():
            assert c <= n*n*(J**2 if i < 6 else J)
    assert count["simple assignments"] > 0
    return n, J, len(loads), sorted(count.items())


if __name__ == "__main__":
    print(check(10, 3, 100))
    print(check(11, 2, 91))
