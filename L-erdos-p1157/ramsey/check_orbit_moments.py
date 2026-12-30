"""Exact finite sampling and level-set checks for orbit-moments.md."""

from collections import Counter
from itertools import product
from random import Random

rng = Random(11571025)
stats = Counter()


def nullspace(rows, n, p):
    a = [list(row) for row in rows]
    pivots = []
    for i in range(n):
        k = len(pivots)
        lead = next((j for j in range(k, len(a)) if a[j][i] % p), None)
        if lead is None:
            continue
        a[k], a[lead] = a[lead], a[k]
        factor = pow(a[k][i], -1, p)
        a[k] = [v*factor % p for v in a[k]]
        for j in range(len(a)):
            if j != k:
                a[j] = [(v-a[j][i]*u) % p for v, u in zip(a[j], a[k])]
        pivots.append(i)
    return [[(-a[pivots.index(i)][h] if i in pivots else int(h == i)) % p
             for i in range(n)] for h in range(n) if h not in pivots]


def dot(x, y, p):
    return sum(a*b for a, b in zip(x, y)) % p


def check_moment(p, r, b):
    # The even integer-valued h makes every unnormalized transform real integral.
    if p == 3:
        h = [2, -1, -1]
        H = [0, 3, 3]
    else:
        h = [1, -1]
        H = [0, 2]
    A = list(product(range(p), repeat=r))
    maps = list(product(range(p), repeat=r+1))
    vals = [tuple(h[dot((1,)+a, t, p)] for t in maps) for a in A]
    raw = sum(sum(v)**(2*b) for v in zip(*vals))
    by_tuples = 0
    count = Counter()
    # With replacement, repetitions included. Compare signed average per tuple.
    for ix in product(range(len(A)), repeat=2*b):
        rows = list(zip(*[(1,)+A[i] for i in ix]))
        ker = nullspace(rows, len(ix), p)
        j = len(ker)
        count[j] += 1
        lhs = sum(prod_int(v) for v in zip(*(vals[i] for i in ix)))
        rhs = 0
        if j:
            forms = list(zip(*ker))
            if all(any(v) for v in forms):
                rhs = sum(prod_int(H[dot(v, z, p)] for v in forms)
                          for z in product(range(p), repeat=j))
        assert lhs*p**(2*b) == rhs*len(maps)
        by_tuples += lhs
    assert raw == by_tuples
    stats["affine tuple identities"] += sum(count.values())
    print("p,r,b,defects", p, r, b, dict(count))


def prod_int(li):
    v = 1
    for a in li:
        v *= a
    return v


def fibre_pushforward():
    # Use the binary transform to test exact signed cancellation, including k=0.
    h = [rng.randrange(-5, 6) for i in range(4)]
    H = [sum(v*(-1)**(bin(i & a).count("1") % 2) for i, v in enumerate(h))
         for a in range(4)]
    assert min(H) < 0 < max(H)
    def mix(row, v):
        a = 0
        for c, x in zip(row, v):
            if c:
                a ^= x
        return a

    for j in range(1, 5):
        for k in range(j+1):
            for _ in range(8):
                mat = [rng.choices([0, 1], k=j) for i in range(k)]
                trans = [tuple(row[i] for row in mat) for i in range(j)]
                coeff = Counter()
                for z in product(range(4), repeat=j):
                    coeff[tuple(mix(row, z) for row in mat)] += prod_int(H[t] for t in z)
                for x in product(range(4), repeat=k):
                    lhs = sum(a*(-1)**sum(bin(t & y).count("1") for t, y in zip(v, x))
                              for v, a in coeff.items())
                    rhs = 4**j*prod_int(h[mix(col, x)] for col in trans)
                    assert lhs == rhs
                    stats["pushforward identities"] += 1


def constraints():
    p, n, r = 3, 4, 2
    V = list(product(range(p), repeat=n))
    zero = V[0]
    def add(x, y):
        return tuple((a+b) % p for a, b in zip(x, y))
    for _ in range(100):
        v, w = rng.choices(V, k=r)
        U = [tuple((a*x+b*y) % p for x, y in zip(v, w))
             for a, b in product(range(p), repeat=r)]
        c = rng.choices(range(p), k=n*(n+1)//2)
        d = rng.choice(V)
        def Q(x):
            return (dot(x, d, p)+sum(a*t for a, t in zip(c,
                    (x[i]*x[j] for i in range(n) for j in range(i+1))))) % p

        values = {x: Q(x) for x in V}
        good = [x for x in V if all(values[add(x, a)] == values[a] for a in U)]
        assert zero in good
        b = rng.choice(good)
        for t in V:
            u = add(b, t)
            short = values[u] == 0 and all(values[add(u, y)] == values[y] for y in (v, w))
            assert short == (u in good)
            stats["shifted systems"] += 1
            if short:
                stats["surviving shifts"] += 1
                assert all(values[add(t, add(b, a))] == values[a] for a in U)


if __name__ == "__main__":
    fibre_pushforward()
    check_moment(2, 2, 3)
    check_moment(3, 2, 2)
    check_moment(3, 1, 3)
    constraints()
    print(dict(stats))
