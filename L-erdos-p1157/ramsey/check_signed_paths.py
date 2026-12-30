"""Independent finite tests for signed paths, rigid pairs and the Latin direction count."""
from collections import Counter, defaultdict
from itertools import product, permutations
from random import Random

rng = Random(1157122)
totals = Counter()


def signs():
    # The sign relations at an actual angle in (6) and (7).
    for a, b, c, d, e in product((-1, 1), repeat=5):
        # a=s_i(t), b=s_j(t), c=s_i(u), d=s_j(u), e=s_j(v).
        if a*e == -b*c and b*d == -c*a:
            assert d == e and c*a == -b*d
            totals["reverse_angle"] += 1
        # Branch in (5), using z' ~ h(d,t') p and h(b',u) = -h(d,t').
        # a=h(d,t'), b=h(b',u), c=g_u, d=D_b'(p), e=D_b'(z').
        if e == b*c and e == a*d and b == -a:
            assert d == -c
            totals["mediator"] += 1
    # Compare ratios of signed words by all applicable swaps.
    for repeated in (False, True):
        for pref, suff, base, left, right in product((-1, 1), repeat=5):
            if pref * left != base * suff:
                continue
            assert ((-1 if repeated else 1)*pref*left*base*suff ==
                    (-1 if repeated else 1))
            totals["ratio"] += 1


def paths(p):
    # Check the directed graph estimates on possibly nonbijective maps.
    n, r = len(p[0]), len(p)
    c = max(max(Counter(x).values()) for x in list(p)+list(zip(*p)))
    arcs = [set(row) for row in zip(*p)]
    counts = Counter()
    for t, a, b in product(range(n), range(r), range(r)):
        counts[t, p[b][p[a][t]]] += 1
    w = sum(v*v for v in counts.values())
    assert r**4 <= w <= n*c*r**3
    for t, y in enumerate(arcs):
        for u in y:
            q = sum(len(arcs[v] & arcs[u]) for v in y)
            z = Counter((i, j, k) for i, j, k in product(range(r), repeat=3)
                        if p[j][p[i][t]] == p[k][u])
            assert q <= len(z) <= c*r*r
            assert max(Counter((i, j) for i, j, k in z).values()) <= c
            assert max(Counter(k for i, j, k in z).values()) <= r*c
            totals["directed_arc"] += 1
    level = {(t, u): sum(len(arcs[v] & arcs[u]) for v in y)
             for t, y in enumerate(arcs) for u in y}
    for cutoff in set(level.values()):
        m = sum(q <= cutoff for q in level.values())
        assert m*r*r <= cutoff*c*c*n*n
        totals["directed_cut"] += 1


def test(rows, coloring):
    n, r = len(rows[0]), len(rows)
    inv = [tuple(row.index(y) for y in range(n)) for row in rows]
    move = {}
    label = {}
    for t, a in product(range(n), range(r)):
        y = n+rows[a][t]
        move[t, a], move[y, a] = y, t
        label[t, a] = label[y, a] = coloring[a][t]
        assert inv[a][y-n] == t

    def trace(v, w):
        s = 1
        for a in w:
            s *= label[v, a]
            v = move[v, a]
        return v, s

    matches = defaultdict(list)
    bad = set()
    for v, a, b in product(range(2*n), range(r), range(r)):
        z, e = trace(v, (a, b))
        if v < n:
            matches[v, z].append((a, b))
        if trace(v, (b, a)) != (z, -e):
            bad.add((v, a, b))
    E = sum(v < n for v, a, b in bad)
    assert len(bad) == 2*E
    rooted = defaultdict(list)
    for (t, z), words in matches.items():
        for (a, b), (c, d) in product(words, repeat=2):
            rooted[t, a].append((b, c, d))
    assert sum(map(len, rooted.values())) >= r**4
    projections = [Counter() for _ in range(15)]
    W = 0
    for (t, a), triples in rooted.items():
        for (b, c, d), (k, i, j) in product(triples, repeat=2):
            W += 1
            words = [(a, b, i, j), (c, d, i, j), (a, b, a, k), (c, d, a, k)]
            # Verify the sign cancellation directly for arbitrary signs.
            before = after = 1
            mask = 0
            idx = 0
            for pos, original in enumerate(words):
                w = list(original)
                before *= trace(t, w)[1]
                for h in (1, 0, 2, 1):
                    if h == 0 and pos == 2:
                        assert w[h] == w[h+1]
                        continue
                    v, _ = trace(t, w[:h])
                    key = (v, w[h], w[h+1])
                    projections[idx][key] += 1
                    mask |= int(key in bad) << idx
                    idx += 1
                    w[h], w[h+1] = w[h+1], w[h]
                assert w == list(original[2:]+original[:2])
                after *= trace(t, w)[1]
            assert idx == 15 and before == after == 1 and mask
    assert W*n >= r**7 and W <= 15*E*r**3
    for hist in projections:
        assert max(hist.values()) <= r**3
        if n == r:
            assert min(hist.values()) == r**3 and len(hist) == n*r*r
    totals["double_collision"] += W
    totals["arrays"] += 1


def main():
    signs()
    for n in range(1, 8):
        for r in range(1, n+1):
            for _ in range(4):
                paths([[rng.randrange(n) for _ in range(n)] for _ in range(r)])
    for n in range(1, 5):
        for r in range(1, n+1):
            offsets = rng.sample(range(n), r)
            rows = [tuple((a+t) % n for t in range(n)) for a in offsets]
            if n*r <= 6:
                for v in product((-1, 1), repeat=n*r):
                    test(rows, [v[a*n:(a+1)*n] for a in range(r)])
            else:
                for _ in range(3):
                    test(rows, [rng.choices((-1, 1), k=n) for _ in rows])
    # A non-group Latin square and binary translations.
    for table in (["01234", "10342", "23401", "34120", "42013"],
                  ["0123", "1032", "2301", "3210"]):
        rows = [tuple(map(int, row)) for row in table]
        n = len(rows)
        assert all(len(set(col)) == n for col in zip(*rows))
        test(rows, [rng.choices((-1, 1), k=n) for _ in rows])
    print(dict(totals))


if __name__ == "__main__":
    main()
