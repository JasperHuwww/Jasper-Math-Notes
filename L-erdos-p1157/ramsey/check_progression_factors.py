"""Exact checks for the endomorphism comparison of doubled-rows §6."""
from collections import Counter
from itertools import product


stats = Counter()


def test(q, central):
    def add(u, v):
        return tuple((x+y) % q for x, y in zip(u, v))

    def neg(u):
        return tuple(-x % q for x in u)

    def J(u, v):
        if not central:
            return v
        x, y, z = u
        a, b, c = v
        return (a, b, (c + pow(2, -1, q)*(x*b-y*a)) % q)

    def mul(u, v):
        return add(u, J(u, v))

    def phi(v):
        x, y, z = v
        if central:
            return (x, y, (z+x+2*y) % q)
        return (y, z, x)

    V = list(product(range(q), repeat=3))
    zero = V[0]
    for u in V:
        assert set(J(u, h) for h in V) == set(V)
        for h in V:
            assert phi(mul(u, h)) == mul(phi(u), phi(h))
            assert phi(J(u, h)) == J(u, phi(h))
            p, v, v0 = u, u, u
            h1, h2 = h, J(u, h)
            for i in range(7):
                assert p == v
                stats['positions'] += 1
                stats['wrong_no_J'] += int(p != v0)
                p = mul(p, h1)
                v = add(v, h2)
                v0 = add(v0, h1)
                h1, h2 = phi(h1), phi(h2)
    if q > 3:
        return

    L = {}
    for h in V:
        p = zero
        v = h
        for i in range(4):
            L[i, h] = p
            p = add(p, v)
            v = phi(v)
    # Exhaust length three at p=3 and length four at p=2.
    length = 3 if central else 4
    axes = range(length)
    counts, faces = Counter(), {}
    for s in product(V, repeat=length):
        u, h = zero, zero
        for j in axes:
            u = add(u, neg(L[j, s[j]]))
            h = add(h, s[j])
        counts[u, h] += 1
        for j in axes:
            arg = add(u, L[j, h])
            key = (j, s[:j]+s[j+1:])
            assert faces.setdefault(key, arg) == arg
            stats['faces'] += 1
            if h == zero:
                assert arg == u
    assert len(counts) == len(V)**2
    assert set(counts.values()) == {len(V)**(length-2)}
    stats['fibres'] += len(counts)


if __name__ == "__main__":
    test(2, False)
    test(3, True)
    test(5, True)
    assert stats['wrong_no_J'] > 0
    print(dict(stats))
