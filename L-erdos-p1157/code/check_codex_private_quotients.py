"""Exact finite tests for private-quotients and matching-parallelograms."""
from collections import Counter
from itertools import product, permutations
from random import Random

stats = Counter()
rng = Random(20270101)


def uniform_parts(n):
    def generate(out, remain, size):
        if not remain:
            yield tuple(out)
            return
        from itertools import combinations
        first = min(remain)
        for t in combinations(sorted(remain-{first}), size-1):
            block = {first, *t}
            nxt = list(out)
            for x in block:
                nxt[x] = first
            yield from generate(nxt, remain-block, size)
    for k in range(1, n+1):
        if n % k == 0:
            yield from generate([-1]*n, set(range(n)), k)


def canonical(values):
    names = {}
    return tuple(names.setdefault(v, i) for i, v in enumerate(values))


def congruences(table):
    n = len(table)
    ids = set(range(n))
    assert all(set(row) == ids for row in table)
    assert all(set(col) == ids for col in zip(*table))
    maps = []
    for y in uniform_parts(n):
        tmp = [None]*n
        for j in range(n):
            tmp[table[0][j]] = y[j]
        z = canonical(tmp)
        x = canonical(z[row[0]] for row in table)
        edges = {(x[i], y[j], z[table[i][j]]) for i, j in product(range(n), repeat=2)}
        if len(edges) == len(set(y))**2:
            for a, b in ((0, 1), (0, 2), (1, 2)):
                assert len({(e[a], e[b]) for e in edges}) == len(edges)
            maps.append((x, y, z))
    return maps


def compose(r, s):
    link = {(a, b) for a, b in zip(r, s)}
    return [[(a, b) in link for b in s] for a in r]


def check_lattice(table):
    n = len(table)
    charts = congruences(table)
    stats["congruences"] += len(charts)
    for r, s in product(charts, repeat=2):
        joins, meets = [], []
        for a, b in zip(r, s):
            paths = compose(a, b)
            assert paths == compose(b, a)
            joins.append(canonical(tuple(row) for row in paths))
            meets.append(canonical(zip(a, b)))
            assert len(set(Counter(zip(a, b)).values())) == 1
            stats["commuting pairs by part"] += 1
        assert tuple(joins) in charts and tuple(meets) in charts
    for ci, cj, theta in product(charts, repeat=3):
        data = []
        for a, b, t in zip(ci, cj, theta):
            blocks = [{(a[i], b[i]) for i in range(n) if t[i] == h} for h in set(t)]
            sizes = {(len(B), len({u for u, _ in B}), len({v for _, v in B}))
                     for B in blocks}
            assert len(sizes) == 1
            joint, mi, mj = next(iter(sizes))
            data.append((joint, mi, mj))
            if mi == mj and joint > mi:
                pieces = [{u for u, w in B if w == v} for B in blocks
                          for v in set(w for _, w in B)]
                assert all(len(piece)*mi == joint for piece in pieces)
                assert all(not (A & B) or A == B for A in pieces for B in pieces)
                kernel = canonical([(x, y) for x, y in zip(t, b)])
                code = canonical(tuple(row) for row in compose(a, kernel))
                assert len(set(a))*mi == len(set(code))*joint
                stats["proper block quotient"] += 1
                stats["intermediate block quotient"] += (joint < mi*mj)
            elif mi == mj and joint == mi and mi > 1:
                assert all(len(dict(B)) == len(B) for B in blocks)
                stats["nontrivial bijections"] += 1
        assert len(set(data)) == 1
        stats["joint order triples"] += 1


def check_tables():
    for k in (4, 8, 16):
        # At 16 test the own-error control only.
        if k <= 8:
            check_lattice([[i ^ j for j in range(k)] for i in range(k)])
        for owner in range(k):
            bad = {(x, y) for x, y in product(range(k), repeat=2)
                   if ((x & 1) ^ (x == owner) ^ (y & 1)) != ((x ^ y) & 1)}
            assert bad == {(owner, y) for y in range(k)}
            stats["own failures"] += len(bad)
    s = list(permutations(range(3)))
    check_lattice([[s.index(tuple(a[b[i]] for i in range(3))) for b in s] for a in s])
    # A nonassociative order-nine loop, testing both divisions.
    def op(x, y):
        a, b = divmod(x, 3)
        c, d = divmod(y, 3)
        return 3*((a+c)%3)+(b+d+a*c*c)%3
    assert any(op(op(x, y), z) != op(x, op(y, z))
               for x, y, z in product(range(9), repeat=3))
    check_lattice([[op(x, y) for y in range(9)] for x in range(9)])
    assert stats["intermediate block quotient"] > 0


def dot(x, y):
    return (-1)**bin(x & y).count("1")


def check_energy(n, repeat):
    # All reductions in sections 1-2 use integers with common denominators.
    for run in range(repeat):
        R = range(n)
        pp = list(R)
        rng.shuffle(pp)
        table = [[pp[i ^ j] for j in R] for i in R]
        cols = list(R)
        rng.shuffle(cols)
        f = [[rng.choice([-1, 1]) for y in R] for x in R]
        v = [rng.choice([-1, 1]) for y in R]
        p = [{x: cols[table[z][x]] for x in R if f[x][cols[table[z][x]]] > 0}
             for z in R]
        freq, sign, c = [], [], []
        for x in R:
            ft = [sum(v[y]*f[x][y]*dot(q, y) for y in R) for q in R]
            a = max(R, key=lambda q: abs(ft[q]))
            freq.append(a)
            sign.append(1 if ft[a] >= 0 else -1)
            c.append(abs(ft[a]))
        J = {(z, x) for z in R for x in p[z] if rng.randrange(4)}
        sel = [{p[z][x]: x for x in p[z] if (z, x) in J} for z in R]
        mass = sum(c[x] for z, x in J)
        H = [set(row.values()) for row in p]
        active = {x for _, x in J}
        mu = max(Counter(freq[x] for x in active).values(), default=0)

        def D(x, y):
            return sign[x]*v[y]*dot(freq[x], y)

        lhs = 0
        err = 0
        at_cut = 0
        for x in R:
            subtotal = 0
            for z in R:
                if (z, x) not in J:
                    continue
                y = p[z][x]
                subtotal += sum((2*(w in H[z])-1)*f[x][w]*D(x, w) for w in R)
                for u, w in p[z].items():
                    lhs += f[u][y]*D(x, w)
                    err += abs(f[x][w]+f[u][y])
            at_cut += abs(subtotal)
        assert abs(2*lhs+mass) <= 2*err+at_cut
        stats["thinned comparisons"] += 1
        gram, majorant = 0, 0
        for z, o in product(R, repeat=2):
            graph = [(p[z][u], p[o][u]) for u in set(p[z]) & set(p[o])]
            energy = sum(x*x for x in Counter((a ^ c1, b ^ d)
                         for (a, b), (c1, d) in product(graph, repeat=2)).values())
            B = [[sum(v[a]*v[b]*dot(a, q)*dot(b, t) for a, b in graph)
                  for t in R] for q in R]
            assert sum(b**4 for row in B for b in row) <= energy*n*n
            assert all(sum(b*b for b in row) <= n*n for row in B)
            assert all(sum(b*b for b in col) <= n*n for col in zip(*B))
            total = 0
            for y in set(sel[z]) & set(sel[o]):
                x, xx = sel[z][y], sel[o][y]
                val = B[freq[x]][freq[xx]]
                gram += val*sign[x]*sign[xx]
                total += abs(val)
            assert total**4 <= n**3 * mu * energy*n*n
            majorant += total
            stats["energy pairs"] += 1
        assert lhs**2 <= n*n*gram <= n*n*majorant


if __name__ == "__main__":
    check_tables()
    for order, repeat in ((4, 25), (8, 15), (16, 5)):
        check_energy(order, repeat)
    for key in sorted(stats):
        print(key, stats[key])
