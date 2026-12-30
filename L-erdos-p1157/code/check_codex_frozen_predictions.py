"""Exact point-mass tails, hidden keys and the dummy-fibre example."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product, permutations
from random import Random

from check_codex_local_diagonals import profiles
from check_codex_matched_paths import grid


def tails(n, S, stats):
    if not S:
        return
    profiles(S)
    for k in range(4):
        assert len({q[:k]+q[k+1:] for q in S}) == len(S)
    f = Counter(S.values())
    N = n**3
    for j in range(3):
        g = Counter(e[j] for e in S.values())
        for exponent, reverse in ((5, False), (3, True)):
            ratios = Counter()
            for e, v in f.items():
                m = Q(N*v, g[e[j]]**2)
                if reverse:
                    m = 1/m
                ratios[m] += v
            total = 0
            for m, k in sorted(ratios.items(), reverse=True):
                if m <= 1:
                    break
                total += k
                assert total**exponent*m <= N**exponent
                stats["breakpoints"] += 1
        stats["coordinate tests"] += 1
    stats["diagonal lists"] += 1


def predict(n, E, stats):
    P, T, H, adj = grid(n, E)
    paths = defaultdict(list)
    m = Counter()
    recovery = {}
    for (t, d), edges in adj.items():
        for ((c, r), x), ((y, s), b) in product(edges.items(), repeat=2):
            key = r, s, c
            data = x, b, t, d
            cells = (x, t, r), (x, c, d), (b, t, s), (b, y, d)
            for j, v in enumerate(data+cells):
                assert recovery.setdefault((key, j, v), data) == data
            paths[x, t].append((key, y))
            m[key, y] += 1
            stats["path recoveries"] += 1
    kept = {f: v for f, v in paths.items() if 32*len(v) >= n*n}
    a, b, c, ck = Counter(), Counter(), Counter(), Counter()
    bound, mass = 0, 0
    for f, vals in kept.items():
        assert len(vals) <= n*n
        count, rem = divmod(n**3, len(vals))
        for j, (key, y) in enumerate(vals):
            w = count + int(j < rem)
            a[key, f, y] += w
            b[key, f] += w
            c[key, y] += w
            ck[key] += w
            mass += w
            bound = max(bound, w)
    assert mass == len(kept)*n**3
    assert sum(k*k for k in c.values()) <= bound**2*sum(k*k for k in m.values())
    for key, f, y in a:
        assert a[key, f, y] == b[key, f]
        ratio = Q(a[key, f, y]*ck[key], b[key, f]*c[key, y])
        assert ratio <= Q(ck[key], b[key, f])
        if ratio > 1:
            stats["informative freezes"] += 1
    for eps in (Q(1, 5), Q(1, 10), Q(1, 50)):
        if not mass:
            continue
        joint = sum(k*k for k in c.values())
        bad = sum(v for (key, y), v in c.items() if eps**2*v*mass**2 > n**3*joint*ck[key])
        assert bad <= 2*eps*mass
        stats["joint tails"] += 1


def main():
    stats, rng = Counter(), Random(1200378)
    for n in (1, 2, 4, 8, 16):
        for r in (1, 2, 4, 8, 16):
            if r > n:
                continue
            S = {(a, b, c, a ^ b ^ c): ((a ^ b) % r, (a ^ c) % r, (b ^ c) % r)
                 for a, b, c in product(range(n), repeat=3)}
            tails(n, S, stats)
            for _ in range(3):
                tails(n, {k: v for k, v in S.items() if rng.randrange(3)}, stats)
    for n in range(2, 10):
        for _ in range(8):
            S = {}
            for a, b, c in product(range(n), repeat=3):
                d = (a+b-c) % n
                if rng.randrange(3):
                    S[a, b, c, d] = ((a+b) % n, (a-c) % n, (a+d) % n)
            tails(n, S, stats)
        group = [(x, y, (x+y) % n) for x, y in product(range(n), repeat=2)]
        if n == 6:
            pi = list(permutations(range(3)))
            group = [(i, j, pi.index(tuple(p[k] for k in q))) for i, p in enumerate(pi)
                     for j, q in enumerate(pi)]
        predict(n, group, stats)
        for _ in range(4):
            cells, seen = [], set()
            triples = list(product(range(n), repeat=3))
            rng.shuffle(triples)
            for t in triples:
                pairs = {(j, t[:j]+t[j+1:]) for j in range(3)}
                if seen.isdisjoint(pairs):
                    seen.update(pairs)
                    cells.append(t)
            predict(n, cells, stats)
    assert min(stats.values()) > 0
    print(dict(stats))


if __name__ == "__main__":
    main()
