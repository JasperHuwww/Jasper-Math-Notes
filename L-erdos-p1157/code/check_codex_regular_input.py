"""Small exact checks for the splitting and simultaneous rounding lemma."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from random import Random

rng = Random(400874)
tot = Counter()


def dependence(columns):
    pivots = {}
    for q, col in enumerate(columns):
        v = {i: Q(1) for i in col}
        w = {q: Q(1)}
        while v:
            lead = min(v)
            if lead not in pivots:
                pivots[lead] = v, w
                break
            u, a = pivots[lead]
            f = v[lead]/u[lead]
            for dest, old in ((v, u), (w, a)):
                for i, t in old.items():
                    dest[i] = dest.get(i, 0) - f*t
                    if not dest[i]:
                        del dest[i]
        if not v:
            return w
    raise AssertionError("independent columns")


def run(E, n, d):
    orig = set(E)
    while True:
        deg = Counter((i, v) for e in E for i, v in enumerate(e))
        kept = [e for e in E if all(deg[i, v] >= d for i, v in enumerate(e))]
        if len(kept) == len(E):
            break
        E = kept
    assert len(E) >= len(orig)-3*n*d
    A = [[-1]*3 for e in E]
    maps = []
    for axis in range(3):
        parts = {v: [k for k, e in enumerate(E) if e[axis] == v]
                 for v in set(e[axis] for e in E)}
        sizes = {v: 1 for v in parts}
        for _ in range(n-len(sizes)):
            j = rng.choice([v for v in parts if (sizes[v]+1)*d <= len(parts[v])])
            sizes[j] += 1
        maps.append([])
        for v, group in parts.items():
            rng.shuffle(group)
            if sizes[v] > 1:
                tot["vertices split"] += 1
            base = len(maps[-1])
            maps[-1].extend([v]*sizes[v])
            for i, k in enumerate(group):
                A[k][axis] = base+i % sizes[v]
    assert all(tuple(maps[j][x] for j, x in enumerate(e)) == old for e, old in zip(A, E))
    for i, j in combinations(range(3), 2):
        assert len({(e[i], e[j]) for e in A}) == len(A)
    out = Counter(x for x, y, z in A)
    weight = [Q(d, out[e[0]]) for e in A]

    def sums():
        ans = Counter()
        for e, v in zip(A, weight):
            for j, x in enumerate(e):
                ans[j, x] += v
        return ans
    start = sums()
    assert len(start) == 3*n and min(start.values()) >= Q(d*d, n)
    while True:
        fs = [i for i, v in enumerate(weight) if 0 < v < 1]
        if not fs:
            break
        counts = Counter((j, x) for i in fs for j, x in enumerate(A[i]))
        cols = [[(j, x) for j, x in enumerate(A[i]) if j == 0 or counts[j, x] >= 5]
                for i in fs]
        assert len(set(q for col in cols for q in col)) < len(fs)
        move = {fs[i]: v for i, v in dependence(cols).items()}
        step = min(((1-weight[i]) if v > 0 else -weight[i])/v for i, v in move.items())
        for i, v in move.items():
            weight[i] += step*v
            assert 0 <= weight[i] <= 1
        tot["kernel moves"] += 1
    end = sums()
    assert all(v in (0, 1) for v in weight)
    assert all(end[0, x] == d for x in range(n))
    assert all(abs(start[a]-end[a]) < 4 for a in start)
    tot["boards"] += 1


if __name__ == "__main__":
    # Small orders use the finite splitting condition 6nd <= |E|.
    for n in (10, 14, 18, 22):
        for j in range(4):
            keep = n if not j else 5*n//6
            E = [(x, y, (x+y) % n) for x in range(keep) for y in range(n)
                 if (x+y) % n < keep and (j != 3 or rng.randrange(8))]
            rng.shuffle(E)
            d = len(E)//(6*n)
            if d:
                run(E, n, d)
    print(dict(tot))
