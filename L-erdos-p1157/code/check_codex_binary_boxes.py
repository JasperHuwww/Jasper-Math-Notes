"""Integer checks for the slice and support estimates in binary-boxes.md."""
from collections import Counter
from itertools import product
from random import Random

rng = Random(48571)
counts = Counter()


def pg(t, u):
    return t ^ u if t != u else t


def dist(a, b):
    return len(a ^ b)


def slices(d, m):
    p = 2**d-1
    pts = range(1, p+1)
    # The outside triple is x+y+z=0. Include deliberately related fibres.
    for run in range(12):
        def choose():
            return {i: {x for x in range(m) if rng.random() < 0.5} for i in pts}
        U, V, W = choose(), choose(), choose()
        if run % 3 == 0:
            U = V = W = {i: {x for x in range(m) if x % 2 == i % 2} for i in pts}
        ev = {}
        ew = {}
        eu = {}
        for i, j in product(pts, repeat=2):
            k = pg(i, j)
            ev[i, j] = sum(dist(U[i], {(-y-z) % m for z in W[k]}) for y in V[j])
            ew[i, j] = sum(dist(U[i], {(-y-z) % m for y in V[j]}) for z in W[k])
            eu[i, j] = sum(dist(V[j], {(-x-z) % m for z in W[k]}) for x in U[i])
            defective = sum((x in U[i])+(y in V[j])+((-x-y) % m in W[k]) == 2
                            for x, y in product(range(m), repeat=2))
            assert ev[i, j]+ew[i, j]+eu[i, j] == 2*defective
        for t, u, j in product(pts, repeat=3):
            i, h = pg(j, t), pg(j, u)
            dx, dz = dist(U[i], U[h]), dist(W[t], W[u])
            assert len(W[t] & W[u])*dx <= ew[i, j]+ew[h, j]
            assert len(V[j])*abs(dx-dz) <= ev[i, j]+ev[h, j]
            # Conditional diagonal and generic row differences.
            dy = dist(V[t], V[u])
            for r in (t, j):
                kd = dist(W[pg(r, t)], W[pg(r, u)])
                assert len(U[r])*abs(dy-kd) <= eu[r, t]+eu[r, u]
            counts["slice triples"] += 1
            if len({t, u, j}) == 3:
                w, a = t ^ u, j ^ t
                assert (pg(t, t), pg(t, u), pg(j, t), pg(j, u)) == (t, w, a, a ^ w)
                counts["generic transformations"] += 1
    for t in pts:
        rows = [u for u in pts if u != t]
        # Multiply the probability transition by p^2.
        assert p*p - 3*(p-1) - 3 == p*(p-3)
        assert p*p - 3*(p-1) + 3*len(rows) == p*p


def supports():
    # Coordinates of sizes 3 and 7, and an arbitrary free C2 factor.
    dims = (3, 7)
    vertices = list(product(range(1, 4), range(1, 8), range(2)))
    m = len(vertices)
    def operation(x, y):
        return pg(x[0], y[0]), pg(x[1], y[1]), x[2] ^ y[2]

    def project(f):
        # Centre or average each of the first two axes. All outputs have
        # denominator 21, including the unrestricted third coordinate.
        pieces = {}
        for mask in range(4):
            h = f.copy()
            for i, p in enumerate(dims):
                total = Counter()
                for x in vertices:
                    total[x[:i]+x[i+1:]] += h[x]
                h = {x: (p*h[x] if (1 << i) & mask else 0)
                     + (-1 if (1 << i) & mask else 1)*total[x[:i]+x[i+1:]]
                     for x in vertices}
            pieces[mask] = h
        assert all(sum(h[x] for h in pieces.values()) == 21*f[x] for x in vertices)
        return pieces

    for _ in range(21):
        F = [{x: rng.randrange(2) for x in vertices} for _ in range(3)]
        U, V, W = map(project, F)
        prod = [(x, y, operation(x, y)) for x, y in product(vertices, repeat=2)]
        for i, j, k in product(range(4), repeat=3):
            triple = sum(U[i][x]*V[j][y]*W[k][z] for x, y, z in prod)
            if i != j or j != k:
                assert triple == 0
            assert triple**2 <= m*sum(t*t for t in U[i].values())*sum(t*t for t in V[j].values())*sum(t*t for t in W[k].values())
            counts["support triples"] += 1
        for i, p in enumerate(dims):
            left = sum((F[0][x]-F[0][y])**2 for x, y in product(vertices, repeat=2)
                       if x[:i]+x[i+1:] == y[:i]+y[i+1:])
            right = sum(v*v for mask, h in U.items() if mask & (1 << i) for v in h.values())
            assert left*21**2 == 2*p*right
            counts["resampling identities"] += 1
        prob = 0
        for x, y in product(vertices, repeat=2):
            if x[2] != y[2]:
                continue
            weight = 1
            for i, p in enumerate(dims):
                weight *= p*p-3*(p-1) if x[i] == y[i] else 3
            prob += weight*(F[0][x]-F[0][y])**2
        expected = 0
        for mask, h in U.items():
            numerator = 1
            for i, p in enumerate(dims):
                numerator *= p-3 if mask & (1 << i) else p
            expected += 2*(21-numerator)*sum(v*v for v in h.values())
        assert prob*21 == expected
        counts["two-coordinate noise identities"] += 1
        for mask in (1, 2, 3):
            w = sum(21//p for i, p in enumerate(dims) if mask & (1 << i))
            all_def = weighted = 0
            for x, y, z in prod:
                error = int(F[0][x]+F[1][y]+F[2][z] == 2)
                all_def += error
                weighted += error*sum(x[i] == y[i] for i in range(2) if mask & (1 << i))
            assert (21*weighted)**2 <= len(prod)*all_def*w*(w+21)
            counts["weighted defects"] += 1


if __name__ == "__main__":
    for d in (2, 3, 4, 5):
        slices(d, 6)
    supports()
    print(dict(counts))
