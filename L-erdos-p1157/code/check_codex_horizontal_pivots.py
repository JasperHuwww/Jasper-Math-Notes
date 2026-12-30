"""Exact local checks of the crossed-pair and three-pivot formulas."""
from collections import Counter
from itertools import product, permutations, combinations
from random import Random

rng = Random(763765)


def check_table(T, n):
    def records(slot):
        i, j = (slot+1) % 3, (slot+2) % 3
        table = {(e[i], e[j]): e[slot] for e in T}
        return {(u, v) for u, v in product(T, repeat=2)
                if u[i] != v[i] and u[j] != v[j]
                and table.get((u[i], v[j]), -1) == table.get((v[i], u[j]), -2)}
    s1, s2, s3 = (records(t) for t in range(3))
    full = s1 & s2 & s3
    table = {(x, y): z for x, y, z in T}
    count = 0
    for X, Y in product(combinations(range(n), 3), repeat=2):
        Z = {table.get(edge) for edge in product(X, Y)}
        if None not in Z and len(Z) == 3:
            count += 1
    for s in (s1, s2, s3):
        assert len(s)-len(full) <= len(s)-18*count <= 2*(len(s)-len(full))
    return len(full)-18*count, count


def test_partial():
    total = Counter()
    board = [(x, y, (x+y) % 3) for x, y in product(range(3), repeat=2)]
    for b in range(512):
        remaining = [row for i, row in enumerate(board) if b >> i & 1]
        bad, _ = check_table(remaining, 3)
        total["partial3"] += 1
        total["open"] += bad
    assert total["open"] > 0
    for n in (4, 5, 6, 9):
        for i in range(40):
            T = [(x, y, (x+y) % n) for x, y in product(range(n), repeat=2)
                 if rng.randrange(8) != 0]
            check_table(T, n)
            total["larger"] += 1
    # S_3 with table x*y^{-1}.
    group = list(permutations(range(3)))
    T = [(i, j, group.index(tuple(x[y.index(k)] for k in range(3))))
         for i, x in enumerate(group) for j, y in enumerate(group)]
    assert check_table(T, 6) == (0, 4)
    return total


def grp(p):
    def mul(x, y):
        return ((x[0]+y[0]) % p, (x[1]+y[1]) % p,
                (x[2]+y[2]+x[0]*y[1]-x[1]*y[0]) % p)

    def inv(x):
        return tuple(-i % p for i in x)

    def sums(cell):
        a, b, c = cell
        x, y = a, inv(b)
        s = x[0]*y[1]-x[1]*y[0]
        u, v = x[2], y[2]
        computed = tuple(t % p for t in (u+v, u-2*v-s, v-2*u+s))
        assert computed == ((a[2]-b[2]) % p, (b[2]-c[2]) % p, (c[2]-a[2]) % p)
        return computed

    G = list(product(range(p), repeat=3))
    tally = Counter()
    trials = product(G, repeat=3) if p == 3 else (
        (rng.choice(G), rng.choice(G), rng.choice(G)) for _ in range(20000))
    for a, b, g in trials:
        c = inv(mul(a, b))
        a1, b1 = mul(a, g), mul(g, b)
        c1 = inv(mul(a1, b1))
        assert mul(a1, b) == mul(a, b1)
        assert (mul(b1, c) == mul(b, c1)) == (mul(c1, a) == mul(c, a1)) == (
            mul(mul(g, g), g) == (0, 0, 0))
        w, w1 = sums((a, b, c))[0], sums((a1, b1, c1))[0]
        assert (w1-w-(a[0]+b[0])*g[1]+(a[1]+b[1])*g[0]) % p == 0
        tally["moves"] += 1
    for i, j in combinations(range(3), 2):
        counter = Counter()
        for u, v in product(range(p), repeat=2):
            a, b = (1, 0, u), (0, 1, v)
            w = sums((a, b, inv(mul(a, b))))
            counter[w[i], w[j]] += 1
        assert len(counter) == (p if p == 3 else p*p)
        tally["pairs"] += sum(counter.values())
    return tally


if __name__ == '__main__':
    print(test_partial())
    for prime in (3, 5, 7, 11):
        print(prime, grp(prime))
