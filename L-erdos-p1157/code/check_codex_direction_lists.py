"""Audit of list keys and path extensions in paired-directions sections 9-10."""
from collections import Counter, defaultdict
from itertools import product, permutations
from random import Random

from check_codex_paired_directions import latin


def step(paths, outgoing):
    result = Counter()
    for (a, u), w in paths.items():
        for v in outgoing[u]:
            result[a, v] += w
    return result


def error(paths, K):
    bins = defaultdict(Counter)
    for (a, (s, y)), w in paths.items():
        bins[a, s][y] += w
    missed = sum(sum(v.values()) - sum(sorted(v.values(), reverse=True)[:K])
                 for v in bins.values())
    diff = sum(sum(v.values())**2 - sum(i*i for i in v.values()) for v in bins.values())
    return missed, diff


def check(n, E, stats):
    P, T, A = latin(E), latin((x, z, y) for x, y, z in E), latin((y, z, x) for x, y, z in E)
    outgoing = defaultdict(list)
    M, L = {}, {}
    pool = defaultdict(Counter)
    for x in range(n):
        for r, c in product(range(n), repeat=2):
            if (x, c) in P and (x, r) in T:
                outgoing[r, c].append((P[x, c], T[x, r]))
    states = set(product(range(n), repeat=2))
    seq = [Counter((u, u) for u in states)]
    for _ in range(5):
        seq.append(step(seq[-1], outgoing))
    for x, b in states:
        i = x, b
        M[i] = {P[x, t]: P[b, t] for t in range(n) if (x, t) in P and (b, t) in P}
        L[i] = {T[x, d]: T[b, d] for d in range(n) if (x, d) in T and (b, d) in T}
        for (r, s), (c, y) in product(M[i].items(), L[i].items()):
            pool[r, s, c][y] += 1
    assert sum(sum(q.values()) for q in pool.values()) == sum(seq[2].values())
    cutoff = max(1, n//3)
    for K in (1, 2, 3):
        H = {k: [y for y, _ in v.most_common(K)] for k, v in pool.items()}
        miss, _ = error(seq[2], K)
        assert miss == sum(w for k, v in pool.items() for y, w in v.items() if y not in H[k])
        bins = defaultdict(list)
        losses = Counter()
        for (x, b), m in M.items():
            i = x, b
            if min(len(m), len(L[i])) < cutoff:
                continue
            for (r, s), (c, y) in product(m.items(), L[i].items()):
                if (x, y) not in P:
                    continue
                z, d = P[x, y], P[x, c]
                assert m[z] == d
                for c0, y0 in L[i].items():
                    if y not in H[r, s, c]:
                        losses[0] += 1
                    elif y0 not in H[z, d, c0]:
                        losses[1] += 1
                    elif c0 not in H[s, r, y0]:
                        losses[2] += 1
                    else:
                        bins[z, d, c0, y0].append((x, b, r, s, c, y))
        assert all(w <= n*miss for w in losses.values())
        assert len(bins) <= K*n**3
        assert sum(len(v)**2 for v in bins.values())*K*n**3 >= sum(map(len, bins.values()))**2
        fixed = set()
        for (z, d, c0, y0), group in bins.items():
            second = Counter(t[:2] for t in group)
            assert max(second.values()) <= n
            for x, b, r, s, c, y in group:
                ix, jy = H[r, s, c].index(y), H[s, r, y0].index(c0)
                for xp, bp in second:
                    v = P[bp, y0]
                    Y = T[bp, v]
                    C = H[s, r, Y][jy]
                    X = A[C, v]
                    assert H[r, s, c][ix] == y and P[X, T[bp, d]] == z
                    key = (bp, v, ix, jy, x, b, r, c)
                    assert key not in fixed
                    fixed.add(key)
        stats["reconstructions"] += len(fixed)
        stats["list misses"] += miss
        stats["charges"] += sum(losses.values())
        for degree in (1, max(2, n//2)):
            core = set(states)
            while True:
                bad = {u for u in core if sum(v in core for v in outgoing[u]) < degree}
                if not bad:
                    break
                core.difference_update(bad)
            lost = sum(w for (u, v), w in seq[2].items() if u not in core)
            assert lost <= 2*degree*n**3
            for l in range(2, 6):
                end = Counter()
                for (u, v), w in seq[l-2].items():
                    end[v] += w
                assert all(end[v] >= degree**(l-2) for v in core)
                err, diff = error(seq[l], K)
                assert (miss-lost)*degree**(l-2) <= err
                assert err*err <= n**3*diff
                stats["prefix inequalities"] += 1
    stats["boards"] += 1


def main():
    stats = Counter()
    rng = Random(523739)
    for n in range(2, 7):
        group = [(x, y, (x+y) % n) for x, y in product(range(n), repeat=2)]
        if n == 6:
            pi = list(permutations(range(3)))
            group = [(i, j, pi.index(tuple(p[k] for k in q))) for i, p in enumerate(pi)
                     for j, q in enumerate(pi)]
        check(n, group, stats)
        for _ in range(3):
            check(n, [e for e in group if rng.randrange(3)], stats)
        for _ in range(5):
            grid = list(product(range(n), repeat=3))
            rng.shuffle(grid)
            used, cells = set(), []
            for t in grid:
                pairs = {(j, t[:j]+t[j+1:]) for j in range(3)}
                if used.isdisjoint(pairs):
                    cells.append(t)
                    used.update(pairs)
            check(n, cells, stats)
    print(dict(stats))
    assert min(stats.values()) > 0


if __name__ == "__main__":
    main()
