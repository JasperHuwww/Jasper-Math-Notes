"""Finite pattern, collision and packing checks for tip-patterns.md."""
from collections import Counter, defaultdict
from itertools import product
from math import comb
from random import Random

rng = Random(1157358)
stats = Counter()


def distance(u, v):
    return sum(x != y for x, y in zip(u, v))


def check_binary(rows):
    n, m = len(rows[0]), len(rows)
    dist = [[distance(u, v) for u in rows] for v in rows]
    for r in range(1, n//3+1):
        balls = [{i for i in range(m) if d[i] <= r} for d in dist]
        for L in {1, 2, max(1, m//4)}:
            chosen, covered = [], set()
            for a, ball in enumerate(balls):
                if len(ball) >= L and not ball & covered:
                    chosen.append(a)
                    covered |= ball
            classes = {a: set(balls[a]) for a in chosen}
            for a in chosen:
                more = {i for i in range(m) if dist[a][i] <= 2*r}-covered
                classes[a] |= more
                covered |= more
            assert all(i in covered or len(b) < L for i, b in enumerate(balls))
            assert all(len(c) >= L and all(dist[i][j] <= 4*r for i, j in product(c, repeat=2))
                       for c in classes.values())
            assert sum(map(len, classes.values())) == len(covered)
            stats["ball partitions"] += 1
        for k in (1, 2, 4):
            keep = [i for i in range(m) if len(balls[i]) <= max(2, m//4)]
            for i in keep:
                near = [j for j in keep if 2*dist[i][j] <= r]
                opposite = [j for j in keep if 2*(n-dist[i][j]) <= r]
                assert max(len(near), len(opposite)) <= max(2, m//4)
                row_moment = sum((n-2*dist[i][j])**(2*k) for j in keep)
                assert row_moment <= ((len(near)+len(opposite))*n**(2*k)
                                      + len(keep)*(n-r)**(2*k))
                stats["tensor rows"] += 1
        for k in (0, 1, 3):
            for d, ball in zip(dist, balls):
                # Ordered probes with replacement, including the empty word.
                assert sum((n-x)**k for x in d) <= len(ball)*n**k+(m-len(ball))*(n-r)**k
                stats["collision bounds"] += 1
    for _ in range(10):
        prefix = rng.sample(range(n), rng.randrange(n+1))
        classes = defaultdict(list)
        for i, row in enumerate(rows):
            classes[tuple(row[j] for j in prefix)].append(i)
        square = sum(len(c)**2 for c in classes.values())
        after = sum(sum(v*v for v in Counter(tuple(row[j] for j in prefix+[p])
                                             for row in rows).values()) for p in range(n))
        diff = sum(dist[i][j] for c in classes.values() for i, j in product(c, repeat=2))
        assert after == n*square-diff
        stats["conditional collisions"] += 1


def check_sauer():
    for r in (1, 2, 3, 4):
        # For each family, ask which coordinate sets are shattered.
        for family in range(1 << (1 << r)):
            words = [x for x in range(1 << r) if (family >> x) & 1]
            shat = [m for m in range(1 << r)
                    if len({x & m for x in words}) == 1 << bin(m).count("1")]
            assert len(shat) >= len(words)
            for h in range(1, r+1):
                if len(words) > sum(comb(r, i) for i in range(h)):
                    assert any(bin(m).count("1") == h for m in shat)
                stats["shattering bounds"] += 1


def check_patterns(n, E):
    P = {(x, b): z for x, b, z in E}
    T = {(b, z): x for x, b, z in E}
    G = {(x, z) for x, b, z in E}
    tips = defaultdict(dict)
    for r, b, t in E:
        for s in range(n):
            if (r, s) not in P or (s, t) not in T:
                continue
            a, c = T[s, t], P[r, s]
            if (a, b) not in P and (b, c) not in T and (a, c) not in G:
                tips[a, b, c][s] = t
    def sign(p, t):
        return 2*int((p, t) in G)-1
    for (a, b, c), row in tips.items():
        if len(row) < 2:
            continue
        stats["multirow fibres"] += 1
        for sigma in (-1, 1):
            bits = {}
            rows = []
            for s, t in row.items():
                assert (a, s) in P and T[s, t] == a and P[T[b, t], s] == c
                values = []
                for p in range(n):
                    if (p, b) not in P:
                        bits[s, p] = (False, False, False)
                        values.append(1)
                        continue
                    z = P[p, b]
                    u = sign(p, t)
                    i, j = int((p, s) in P), int((s, z) in T)
                    bits[s, p] = (bool(i and j), i == 0 and u == sigma, j == 0 and u == -sigma)
                    x = i if u == sigma else j
                    assert not bits[s, p][0] or x
                    assert (not x) == (bits[s, p][1] or bits[s, p][2])
                    values.append(x)
                rows.append(values)
            for idx in (1, 2):
                for R, S in ((list(row), list(row)), (list(row)[::2], list(row)[1::2])):
                    for p in range(n):
                        A = sum(bits[s, p][0] for s in R)
                        B = sum(bits[s, p][idx] for s in S)
                        pairs = [(s, j) for s in R for j in S if bits[s, p][0] and bits[j, p][idx]]
                        assert len(pairs) == A*B
                        assert all(s != j for s, j in pairs)
                        stats["ordered successes"] += len(pairs)
                        stats["two-set products"] += 1
            if stats["multirow fibres"] <= 120:
                check_binary(rows)


check_sauer()
for n in range(5, 14):
    for _ in range(6):
        rows = [tuple(rng.randrange(2) for _ in range(n)) for i in range(32)]
        check_binary(rows)
        E = [(a, b, (a+b) % n) for a, b in product(range(n), repeat=2)
             if rng.random() < .61]
        check_patterns(n, E)
assert stats["ordered successes"]
print(dict(stats))
