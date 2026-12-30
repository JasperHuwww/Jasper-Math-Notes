"""Finite accounting for mixed-returns.md. No asymptotic inference."""
from collections import Counter
from itertools import product, permutations, combinations
from random import Random

rng = Random(16331)


def plane():
    pts = [(a, b, (-a-b) % 3) for a, b in product(range(3), repeat=2)]
    pairs = []
    for i, j in combinations(range(9), 2):
        p, q = pts[i], pts[j]
        if all(a != b for a, b in zip(p, q)):
            continue
        r = [a for a in range(3) if p[a] != q[a]]
        k, = [k for k, u in enumerate(pts) if u[r[0]] == p[r[0]] and u[r[1]] == q[r[1]]]
        l, = [k for k, u in enumerate(pts) if u[r[0]] == q[r[0]] and u[r[1]] == p[r[1]]]
        pairs.append((i, j, k, l))
    assert len(pairs) == 27
    sizes = Counter()
    # Enumerate feasible edge masks of graph cuts first, independently
    # of the three-valued sign lists.
    diffs = []
    for bits in product(range(2), repeat=9):
        diffs.append(sum((bits[k] ^ bits[l]) << t for t, (i, j, k, l) in enumerate(pairs)))
        if all(not (bits[i] and bits[j]) or bits[k] != bits[l] for i, j, k, l in pairs):
            sizes[sum(bits)] += 1
    assert max(sizes) == 3
    feasible = 0
    for v in product((-1, 0, 1), repeat=9):
        positive = [(t, k, l) for t, (i, j, k, l) in enumerate(pairs) if v[i]+v[j] > 0]
        if any(v[k]+v[l] for t, k, l in positive):
            continue
        required = sum(1 << t for t, _, _ in positive)
        if any(required & m == required for m in diffs):
            assert sum(v) <= -max(map(abs, v))
            feasible += 1
    print("Plane", 3**9, "feasible", feasible, "bits", sorted(sizes.items()))


def mixed(q, raw, fun, runs):
    # A small arbitrary table, then cyclic factors with quotient sum.
    data = list(product(range(raw), range(q), range(q), range(q)))
    n = len(data)
    for order in permutations(range(3)):
        triples = []
        for x, y in product(data, repeat=2):
            z = (fun(x[0], y[0]),) + tuple((a+b) % q for a, b in zip(x[1:], y[1:]))
            triples.append(tuple((x, y, z)[k] for k in order))
        row = {(y, z): x for x, y, z in triples}
        col = {(x, z): y for x, y, z in triples}
        sym = {(x, y): z for x, y, z in triples}
        assert len(row) == len(col) == len(sym) == n*n
        tag = {x: (x[0], sum(x[1:]) % q) for x in data}
        size = n // (raw*q)
        fibres = {t: [x for x in data if tag[x] == t] for t in set(tag.values())}
        ret = []
        counts = [Counter() for _ in range(4)]
        for x, y, z in triples:
            for u in fibres[tag[x]]:
                s = sym[u, y]
                v = col[x, s]
                assert tag[s] == tag[z] and tag[v] == tag[y]
                quad = ((x, y), (u, v), (u, y), (x, v))
                for cnt, p in zip(counts, quad):
                    cnt[p] += 1
                ret.append(quad)
        assert all(len(cnt) == n*n and set(cnt.values()) == {size} for cnt in counts)
        runs["ordered returns"] += len(ret)
        for _ in range(4):
            U, V, H = [{x: rng.randrange(3) for x in data} for _ in range(3)]
            f = {cell: rng.randrange(5) for cell in sym}
            d = {cell: rng.randint(-1, 1) for cell in sym}
            CU, CV = Counter((tag[x], U[x]) for x in data), Counter((tag[y], V[y]) for y in data)
            denom = {p: CU[tag[p[0]], U[p[0]]]*CV[tag[p[1]], V[p[1]]] for p in sym}
            good = {(i, j, k): rng.randrange(2) for i, j, k in product(range(3), repeat=3)}
            same = lambda p, t: U[p[0]] == U[t[0]] and V[p[1]] == V[t[1]]
            left, right, surplus = 0., 0., 0.
            deg = Counter()
            for A, D, B, C in ret:
                assert same(A, D) == same(B, C)
                if same(A, D):
                    assert denom[B] == denom[A] == denom[C] == denom[D]
                    deg[B] += 1
                    left += good[U[B[0]], V[B[1]], H[sym[B]]]*f[B]*size**2/denom[B]
                right += f[B]
            for p in sym:
                surplus += f[p]*abs(deg[p]*size**2/denom[p]-size)
            # Finite matched-marginal estimate in §7 including the error.
            assert left <= right + surplus + 1e-6
            # At fixed raw section test q^3 normalization in §6.
            a, b = rng.choice(data), rng.choice(data)
            I = {p for p in sym if (tag[p[0]], tag[p[1]]) == (tag[a], tag[b])}
            S = {p for p in I if same(p, (a, b))}
            val = sum(d[A]*d[D] for A, D, _, _ in ret if A in S and D in S)
            uncond = 0
            for x, y in S:
                for u in data:
                    if u[0] != x[0]:
                        continue
                    v = col[x, sym[u, y]]
                    if (u, v) in S:
                        uncond += d[x, y]*d[u, v]
            assert val*(n//raw)**3 == q**3 * uncond*size**3
            runs["rectangle weights"] += len(ret)
    # Test (9) exactly on arbitrary component-degree-one cylinder sums
    # for the three cyclic factors. Components are the differences.
    group = list(product(range(q), repeat=3))
    for delta in group:
        for index in range(4):
            vals = [[rng.randrange(-9, 10) for _ in range(q)] for _ in range(3)]
            by_sum = Counter()
            for x in group:
                y = tuple((u-v) % q for u, v in zip(x, delta))
                g = sum(vals[i][x[i]] for i in range(3))
                by_sum[sum(x) % q, sum(y) % q] += g*g
            for key, v in by_sum.items():
                assert q*v == sum(by_sum.values())
                runs["coset sections"] += 1


def local():
    # Exactly check the action on the unmatched character and complement
    # spaces using the integral projection onto uniform quotient fibres.
    ans = Counter()
    for b in (2, 3, 4):
        for l in (2, 3):
            pts = list(product(range(b), range(l)))
            for _ in range(6):
                sh = [[rng.randrange(l) for _ in range(b)] for _ in range(b)]
                cells = [(x, y, ((x[0]+y[0]) % b, (x[1]+y[1]+sh[x[0]][y[0]]) % l))
                         for x, y in product(pts, repeat=2)]
                for order in permutations(range(3)):
                    xs = {(c[order[1]], c[order[2]]): c[order[0]] for c in cells}
                    ys = {(c[order[0]], c[order[2]]): c[order[1]] for c in cells}
                    for x, y in product(pts, repeat=2):
                        moves = [(xs[y, s], ys[x, s]) for s in pts]
                        assert len({u for u, v in moves}) == len(pts)
                        assert len({v for u, v in moves}) == len(pts)
                        for i in range(b):
                            hit = [v for u, v in moves if u[0] == i]
                            assert len({v[0] for v in hit}) == 1
                            assert len(set(hit)) == l
                            ans["mixed annihilations"] += 1
                        assert (x, y) in moves
    return ans


if __name__ == "__main__":
    plane()
    checks = local()
    mixed(2, 5, lambda x, y: (x+y if x == 0 or y == 0 else
        ((0, 3, 4, 2), (4, 0, 1, 3), (2, 4, 0, 1), (3, 1, 2, 0))[x-1][y-1]), checks)
    mixed(3, 2, lambda x, y: x ^ y, checks)
    print(dict(checks))
