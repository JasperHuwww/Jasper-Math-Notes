"""Independent relative-cycle solution and exact-cover count for odd triples."""
from collections import Counter
from itertools import combinations
from check_odd_full import representatives, incidence, second_half, convert
from check_odd_rows import decompose


def alternatives(f):
    n = len(f)
    # Choose the next row by remaining domain size, not label order.
    def go(rows, seq):
        if not rows:
            yield tuple(seq[i] for i in range(n))
            return
        i = min(rows, key=lambda x: len(rows[x]))
        for y in rows[i]:
            rest = {j: [z for z in rows[j] if z != y and
                        f[i][y]*f[i][z] != f[j][y]*f[j][z]]
                    for j in rows if j != i}
            if all(rest.values()):
                yield from go(rest, dict(list(seq.items())+[(i, y)]))
    yield from go({i: [y for y in range(n) if y != i] for i in range(n)}, {})


def inverse(p):
    q = [0]*len(p)
    for x, y in enumerate(p):
        q[y] = x
    return tuple(q)


def test_partial(p, q):
    # q[i] is the inverse of p[i]. Gauge the identity-letter signs to zero.
    # Return 0 for consistent, or the number of labels at first contradiction.
    n = len(p[0])
    rows = [[0]*n]
    free = 1
    pivots = {}
    for i in range(1, len(p)):
        row = [0]*n
        for c in decompose(p[i]):
            if len(c) % 2:
                return i+1
            for r, x in enumerate(c):
                row[x] = (1 << free) ^ (r % 2)
            free += 1
        for j in range(1, i):
            for x in range(n):
                y = q[j][p[i][x]]
                assert x != y
                expr = row[x] ^ row[y] ^ rows[j][x] ^ rows[j][y] ^ 1
                while expr > 1:
                    mask = expr & ~1
                    bit = mask & -mask
                    if bit not in pivots:
                        pivots[bit] = expr
                        break
                    expr ^= pivots[bit]
                if expr == 1:
                    return i+1
        rows.append(row)
    return 0


def classify(f):
    n = len(f)
    pool = sorted(alternatives(f))
    full = (1 << (n*n))-1
    masks = [sum(1 << (i*n+y) for i, y in enumerate(p)) for p in pool]
    choices = [[] for _ in range(n*n)]
    for i, p in enumerate(pool):
        for x, y in enumerate(p):
            choices[n*x+y].append(i)
    p = [tuple(range(n))]
    q = p[:]
    inv = list(map(inverse, pool))
    stats = Counter()
    sharp = 0

    def go(uncovered, a, b):
        nonlocal sharp
        if not uncovered:
            stats[a, b] += 1
            if not a or not b:
                from check_odd_full import odd_possible, cycle_type
                for z, flag in ((p, b), (q, a)):
                    projected = tuple(tuple(t[j] for t in z) for j in range(n))
                    assert odd_possible(projected) == (not flag)
                profile = Counter(cycle_type(s, t) for s, t in combinations(p, 2))
                two_profiles[tuple(sorted(profile.items()))] += 1
                if n == 8:
                    assert (profile[(2,)*4] == 28) == (not a and not b)
                if n == 16:
                    assert profile == Counter({(2,)*8: 64, (2, 2, 6, 6): 56})
                for t in (p, tuple(tuple(r[j] for r in q) for j in range(n)),
                          tuple(tuple(r[j] for r in p) for j in range(n))):
                    profiles = [cycle_type(s, u) for s, u in combinations(t, 2)]
                    hot = {pair for pair, tag in zip(combinations(range(n), 2), profiles)
                           if max(tag) == 2}
                    if n == 16:
                        adj = [{j for j in range(n) if tuple(sorted((i, j))) in hot}
                               for i in range(n)]
                        shape = (tuple(sorted(Counter(profiles).items())),
                                 tuple(sorted(Counter(map(len, adj)).items())),
                                 len(set(map(frozenset, adj))))
                        graphs[shape] += 1
            if len(p) == 16 and any(sorted(map(len, decompose(t))) == [2, 2, 6, 6]
                                     for t in p):
                sharp += 1
            return
        j = (uncovered & -uncovered).bit_length()-1
        for i in choices[j]:
            if masks[i] & uncovered == masks[i]:
                p.append(pool[i])
                q.append(inv[i])
                go(uncovered ^ masks[i], a or test_partial(p, q), b or test_partial(q, p))
                p.pop()
                q.pop()
    go(full ^ sum(1 << (i*n+i) for i in range(n)), 0, 0)
    return stats, sharp


two_profiles = Counter()
graphs = Counter()


def run(size):
    two_profiles.clear()
    stats = Counter()
    boundary = 0
    count = 0
    for a in representatives(size//2-1):
        for m in incidence(a):
            for b in second_half(a, m):
                f = convert(a, b, m)
                if f is None:
                    continue
                count += 1
                data, sharp = classify(f)
                stats.update(data)
                boundary += sharp
    print(size, count, sum(stats.values()), "extra XZ, YZ, both", 
          sum(x for (a, b), x in stats.items() if not a),
          sum(x for (a, b), x in stats.items() if not b),
          stats[0, 0], "sharp", boundary, "profiles", two_profiles, flush=True)


if __name__ == "__main__":
    for size in (4, 8, 12, 16):
        run(size)
    print("sampled projections", graphs)
