"""Enumeration of projected pencils, group blocks and diagonal collisions."""

from collections import Counter
from itertools import product


def verify(p, counts):
    F, U = range(p), range(1, p)
    V = list(product(F, repeat=2))
    directions = [v for v in V if v != (0, 0)]

    def dot(v, x):
        return (v[0]*x[0]+v[1]*x[1]) % p

    def pos(L, x):
        a, b = L
        return tuple((a*t+y) % p for t, y in zip(x, b))

    def comp(L, M):
        return L[0]*M[0] % p, pos(L, M[1])

    def inv(L):
        a, b = L
        v = pow(a, -1, p)
        return v, tuple(-v*t % p for t in b)

    def gprod(a, b):
        return a[0]*b[0] % p, (a[1]+a[0]*b[1]) % p

    def proj(l, L):
        return L[0], dot(l, L[1])

    maps = [(a, (0, b)) for a in U for b in F]
    maps += [(a, (a, a*b % p)) for a in U for b in F]
    for l in directions:
        for i, j in product(maps, repeat=2):
            c = comp(inv(i), j)
            assert proj(l, c) == gprod(proj(l, inv(i)), proj(l, j))
            assert gprod(proj(l, i), proj(l, c)) == proj(l, j)
            counts["projected compositions"] += 1
        for a, b in product(U, repeat=2):
            for h in U:
                for x in V:
                    # At frequency z, pullback carries (zu,v/z) to (hzu,v/(hz)).
                    t = a*b % p
                    assert (t*(h*dot(l, x) % p)) % p == (t*h % p)*dot(l, x) % p
                    assert pow(t, -1, p)*pow(h, -1, p)*dot(l, x) % p == pow(t*h % p, -1, p)*dot(l, x) % p
                    counts["dual rescalings"] += 1

    # Translated projected pencil, including every projected direction.
    for l in directions:
        j = next(z for z in directions if (l[0]*z[1]-l[1]*z[0]) % p)
        u, v = 1, (p-1)
        lines = [(a, b) for a in U for b in V if (a*u+dot(l, b)) % p == v]
        assert len(lines) == p*(p-1)
        edges = {}
        for L in lines:
            s = (L[0], dot(j, L[1]))
            for x in V:
                y = pos(L, x)
                r = ((dot(l, x)-u) % p, dot(j, x))
                z = ((dot(l, y)-v) % p, dot(j, y))
                if not r[0]:
                    assert not z[0]
                    continue
                assert z == gprod(s, r)
                assert (r, z) not in edges
                edges[r, z] = s
                counts["pencil cells"] += 1
        assert len(edges) == len(lines)**2
        for r, z in edges:
            for t in F:
                R = (r[0], (r[1]+t) % p)
                Z = (z[0], (z[1]+edges[r, z][0]*t) % p)
                assert edges[R, Z] == edges[r, z]
                assert (edges[R, z] == edges[r, Z]) == (2*t % p == 0)
                counts["additive block boxes"] += 1
    # Inner collisions for any fixed outer base intercalate.
    for a, b in product(U, repeat=2):
        for x, X in product(V, repeat=2):
            u = tuple((a*t-b*T) % p for t, T in zip(x, X))
            v = tuple((a*T-b*t) % p for t, T in zip(x, X))
            assert (u == v) == (x == X or (a+b) % p == 0)
            counts["diagonal collision tests"] += 1


if __name__ == "__main__":
    result = Counter()
    for q in (2, 3, 5, 7):
        verify(q, result)
    for k, v in sorted(result.items()):
        print(f"{k}: {v}")
