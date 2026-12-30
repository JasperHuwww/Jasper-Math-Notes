"""Exact comparisons of walks, evaluation homomorphisms and edge moments."""
from collections import Counter
from itertools import product
from random import Random


rng = Random(260103)
checks = Counter()


def add(x, y, p):
    return tuple((a+b) % p for a, b in zip(x, y))


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def verify_odd(p, m):
    v = list(product(range(p), repeat=m))
    lines = [u for u in v if any(u) and next(t for t in u if t) == 1]
    modulus = p**(m+1)
    f = [rng.randrange(modulus) for _ in v]
    full = sum(f)
    res = [0]*len(v)
    for u in lines:
        classes = [dot(u, x) % p for x in v]
        counts = [0]*p
        for a, b in zip(classes, f):
            counts[a] += b
        for i, a in enumerate(classes):
            res[i] += counts[a]
    for total, value in zip(res, f):
        assert total == p**(m-1)*value + (p**(m-1)-1)//(p-1)*full
        checks["odd_fibre"] += 1


def bits(x, m):
    return tuple(x >> i & 1 for i in range(m))


def binary(m):
    pairs = [(i, j) for i in range(m) for j in range(i+1, m)]
    n = m + len(pairs)
    size = 1 << (m+n)
    vs = [bits(x, m) for x in range(1 << m)]
    zs = [bits(x, n) for x in range(1 << n)]
    identity = tuple(range(4))
    # Reflections in lines meeting at angle pi/4 on the square.
    r = (0, 3, 2, 1)
    t = (1, 0, 3, 2)
    flip = (2, 3, 0, 1)

    def mul(g, h):
        return tuple(g[i] for i in h)

    assert mul(mul(r, t), mul(r, t)) == flip

    def bit(g):
        # The coefficient of e_0 in the image of e_0 - e_2.
        return (g[0] == 0) - (g[2] == 0)

    for a, b in product(vs, repeat=2):
        l = tuple(a[i]*b[i] for i in range(m))
        l += tuple(a[i]*b[j] ^ a[j]*b[i] for i, j in pairs)
        images = [mul(r if a[i] else identity, t if b[i] else identity) for i in range(m)]
        base = []
        for x in vs:
            h = identity
            for i, val in enumerate(x):
                if val:
                    h = mul(h, images[i])
            base.append(h)
        for i, j in product(range(len(vs)), repeat=2):
            x, y = vs[i], vs[j]
            carry = tuple(u*v for u, v in zip(x, y)) + tuple(x[s]*y[q] for q, s in pairs)
            assert mul(base[i], base[j]) == mul(base[i ^ j], flip if dot(carry, l) % 2 else identity)
            checks["binary_products"] += 1
        # The two lattice coordinates are images of the first basis vector.
        signs = [(-1)**dot(l, z) for z in zs]
        flow = [rng.randrange(1 << (m+3)) for _ in range(size)]
        sums = []
        for i, x in enumerate(vs):
            row = flow[i*len(zs):(i+1)*len(zs)]
            sums.append(dot(row, signs))
            for s in [1, -1]:
                fiber = sum(f for f, v in zip(row, signs) if v == s)
                assert ((sum(row)+s*sums[-1]) % 16)//2 == fiber % 8
                checks["binary_half"] += 1
        values = []
        for xi in vs:
            projected = [0]*4
            for i, x in enumerate(vs):
                swap = dot(xi, x) % 2
                for j, sign in enumerate(signs):
                    h = mul(base[i], flip if (sign < 0) ^ swap else identity)
                    weight = flow[i*len(zs)+j]
                    projected[h[0]] += weight
                    projected[h[2]] -= weight
            values.append(projected)
        for x, g, total in zip(vs, base, sums):
            y = sum((-1)**dot(xi, x)*row[g[0]] for xi, row in zip(vs, values))
            assert y == (1 << m)*total
            assert ((y % (1 << (m+3))) >> m) == total % 8
            checks["binary_recovered"] += 1


def direct_walk(p, m, trials):
    # Odd case: cyclic shift. Binary case: square symmetries.
    k = 4 if p == 2 else p
    modulus = p**3
    ident = tuple(range(k))
    unit = (0,)*k
    perms = sorted({tuple((i + a*j) % k for j in range(k))
                    for i in range(k) for a in ([1, -1] if p == 2 else [1])})

    def times(s, t):
        return tuple(s[i] for i in t)

    def move(s, x):
        out = [0]*k
        for i, j in enumerate(s):
            out[j] = x[i]
        return tuple(out)

    def mul(g, h):
        return add(g[0], move(g[1], h[0]), modulus), times(g[1], h[1])

    def inv(g):
        pi = tuple(g[1].index(i) for i in range(k))
        return move(pi, tuple(-x % modulus for x in g[0])), pi

    for _ in range(trials):
        gen = [(tuple(rng.randrange(modulus) for _ in range(k)),
                rng.choice(perms)) for _ in range(m)]
        state = unit, ident
        w = ident
        flow = Counter()
        for _ in range(rng.randrange(4, 28)):
            j = rng.randrange(m)
            g = gen[j]
            if rng.randrange(2):
                state = mul(state, g)
                flow[w, j] += 1
                w = times(w, g[1])
            else:
                h = inv(g)
                state = mul(state, h)
                w = times(w, h[1])
                flow[w, j] -= 1
        value = unit
        boundary = Counter()
        for (u, j), count in flow.items():
            value = add(value, tuple(count*x for x in move(u, gen[j][0])), modulus)
            boundary[u] -= count
            boundary[times(u, gen[j][1])] += count
        assert state == (value, w)
        assert all(boundary[u] == (w == u)-(ident == u) for u in perms)
        checks["walk"] += 1


if __name__ == "__main__":
    for p in (2, 3, 5, 7):
        direct_walk(p, 4, 1200)
        if p > 2:
            for m in (1, 2, 3):
                verify_odd(p, m)
    for m in (1, 2, 3):
        binary(m)
    print(checks)
