"""Integer checks for the two-path argument. No asymptotic input is tested."""

from collections import Counter, defaultdict
from itertools import product
from random import Random


def make_maps(n, entries, rng):
    matchings = []
    for b in range(n):
        partial = {x: t for (x, j), t in entries.items() if b == j}
        rest = sorted(set(range(n)) - set(partial.values()))
        rng.shuffle(rest)
        matchings.append(tuple((partial[x], -1) if x in partial
                                else (rest.pop(), 1) for x in range(n)))
    return matchings


def adjoint(p):
    q = [None] * len(p)
    for i, (j, sign) in enumerate(p):
        q[j] = i, sign
    assert None not in q
    return tuple(q)


def compose(p, q):
    return tuple((q[j][0], sign * q[j][1]) for j, sign in p)


def apply(p, v):
    return tuple(s * v[j] for j, s in p)


def add(v, w):
    return tuple(x + y for x, y in zip(v, w))


def dist(v, w):
    return sum(abs(x - y) for x, y in zip(v, w))


def size(v):
    return sum(map(abs, v))


def check_word(a, v, first, second):
    i, j, d = first
    l, k, e = second

    def val(w):
        y = v
        for letter in reversed(w):
            y = apply(a[letter], y)
        return y

    def swap(w, p):
        i0, i1 = w[p:p + 2]
        new = w[:p] + (i1, i0) + w[p + 2:]
        error = size(add(val(w), val(new)))
        assert error == size(add(val(w[p:]), val(new[p:])))
        return new, error

    def expand(w, u, v1, v2):
        one, two = v1, v2
        e0 = dist(val((u,)), val((one, two)))
        assert dist(val(w), val(w[:-1] + (one, two))) == e0
        return w[:-1] + (one, two), e0

    # Start with (d,e), end with the same word in the opposite sign.
    w, budget = swap((d, e), 0)
    w, cost = expand(w, d, i, j)
    budget += cost
    for p in (0, 1):
        w, cost = swap(w, p)
        budget += cost
    assert w == (i, j, e)
    w, cost = expand(w, e, l, k)
    budget += cost
    for p in (1, 0, 2, 1):
        w, cost = swap(w, p)
        budget += cost
    assert w == (l, k, i, j)
    # From the other end use only cross-path swaps.
    u, cost = expand((d, e), e, l, k)
    budget += cost
    for p in (0, 1):
        u, cost = swap(u, p)
        budget += cost
    u, cost = expand(u, d, i, j)
    assert w == u
    budget += cost
    assert 2 * size(v) <= budget


def check_board(n, xy, rng, stats):
    rn = range(n)
    xz = {(x, t): b for (x, b), t in xy.items()}
    yz = {(b, t): x for (x, b), t in xy.items()}
    assert len(xz) == len(yz) == len(xy)
    maps = make_maps(n, xy, rng)
    aa = [[compose(adjoint(q), p) for p in maps] for q in maps]
    g = [tuple(2 * ((x, t) in xz) - 1 for t in rn) for x in rn]
    # D is the projection onto functions constant on consecutive row pairs,
    # scaled by 2. This tests the left-projection identity alone.
    h = [add(g[x], g[x ^ 1] if x ^ 1 < n else g[x]) for x in rn]
    for b, d in product(rn, repeat=2):
        u, v = aa[b][d], aa[d][b]
        assert v == adjoint(u)
        lhs = rhs = 0
        for x in rn:
            mh = add(apply(u, h[x]), apply(v, h[x]))
            mg = add(apply(u, g[x]), apply(v, g[x]))
            lhs += 2 * sum(a * b for a, b in zip(mg, mh))
            rhs += sum(a * a for a in mh)
        assert lhs == rhs
        stats["orthogonality"] += 1

    rows = [{t for x1, t in xz if x1 == x} for x in rn]
    c4 = sum(len(A & B) ** 2 for A in rows for B in rows)
    paths = defaultdict(list)
    loads = [Counter() for _ in range(4)]
    for x, o, j, i in product(rn, repeat=4):
        t = xy.get((x, j))
        y = yz.get((o, t))
        z = xy.get((y, i))
        d = xz.get((x, z))
        if d is None:
            continue
        paths[x, o].append((i, j, d))
        for load, edge in zip(loads, ((x, j), (y, o), (y, i), (x, d))):
            load[edge] += 1
    assert sum(map(len, paths.values())) == c4
    assert all(max(load.values(), default=0) <= n**2 for load in loads)
    pairs = trials = 0
    for (x, o), choices in paths.items():
        assert max(Counter(d for _, _, d in choices).values()) <= n
        laws = [Counter() for _ in range(4)]
        u = tuple(rng.randrange(-4, 5) for _ in rn)
        for t1, t2 in product(choices, repeat=2):
            i, j, d = t1
            l, k, e = t2
            for law, values in zip(laws, ((d, e), (i, j, l, k),
                                          (d, l, k), (e, i, j))):
                law[values] += 1
            pairs += 1
            if trials < 180 or rng.randrange(200) == 0:
                check_word(aa[o], u, t1, t2)
                trials += 1
        for law, bound in zip(laws, (n**2, 1, n, n)):
            assert max(law.values()) <= bound
    assert pairs * n**2 >= c4 * c4
    stats.update(boards=1, paths=c4, pairs=pairs, words=trials)


def main():
    rng = Random(19731024)
    stats = Counter()
    for n in (3, 4, 5, 6, 8):
        for j in range(18):
            r, c, t = [rng.sample(range(n), n) for _ in range(3)]
            entries = {}
            for x, b in product(range(n), repeat=2):
                v = (r[x] + c[b]) % n
                if n in (4, 8) and j % 2:
                    v = r[x] ^ c[b]
                if j == 0 or rng.randrange(10) < j % 10:
                    entries[x, b] = t[v]
            check_board(n, entries, rng, stats)
    print(dict(stats))


if __name__ == "__main__":
    main()
