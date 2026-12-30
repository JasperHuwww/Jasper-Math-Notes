"""Mixed-exponent checks, uniform steps, and the two matched hole tests."""
from collections import Counter
from itertools import product
from random import Random

rng = Random(770)


def scalar(p, q):
    # Both generators have higher p-order. Non-p displacements are private.
    n = p**2
    for delta in range(1, p):
        hist = Counter(((i*delta) % n, (j-k) % q)
                       for i, j, k in product(range(n), range(q), range(q)))
        assert len(hist) == n*q and set(hist.values()) == {q}
    return p-1


def wedge(a, b, p):
    return (a[0]*b[1]-a[1]*b[0]) % p


def check(p, q):
    mod = (p**2, p**3, q)

    def combine(a, b, h=1):
        return tuple((x+h*y) % m for x, y, m in zip(a, b, mod))

    def vec():
        return tuple(rng.randrange(m) for m in mod)

    wrong = 0
    for _ in range(15000):
        a, b = vec(), vec()
        h, k = vec(), vec()
        u, v = [tuple(rng.randrange(p) for _ in range(2)) for _ in range(2)]

        def move(s):
            return ((s[0]*h[0]+s[1]*k[0]) % mod[0],
                    (s[0]*h[1]+s[1]*k[1]) % mod[1], rng.randrange(q))

        d, e = move(u), move(v)
        cell = combine(a, b, -1)
        origin = combine(cell, d, 2)
        shift = combine(e, d, -1)
        cross = wedge(u, v, p)*wedge(h, k, p)
        assert (wedge(cell, shift, p)+2*cross-wedge(origin, shift, p)) % p == 0
        wrong += (wedge(cell, shift, p)+cross-wedge(origin, shift, p)) % p != 0
        assert combine(combine(a, d), shift) == combine(a, e)
        assert combine(combine(b, d, -1), shift, -1) == combine(b, e, -1)
    assert wrong > 0
    return wrong


def holes():
    hits = Counter()
    # Row and column costs for an arbitrary unweighted relation on 3+3 points.
    for rel in product(range(2), repeat=9):
        total = sum(rel)
        if not total:
            continue
        for bits in product(range(2), repeat=6):
            if any(rel[3*i+j]*bits[i]*bits[j+3] for i,j in product(range(3), repeat=2)):
                continue
            U = {i for i in range(3) if any(bits[j+3]*rel[3*i+j] for j in range(3))}
            if 12*len(U) >= total:
                assert not any(bits[i] for i in U)
                hits["first"] += 1
            else:
                V = {j for j in range(3) if any(rel[3*i+j] for i in range(3) if i not in U)}
                assert 12*len(V) >= total and not any(bits[j+3] for j in V)
                hits["second"] += 1
    return hits


if __name__ == '__main__':
    for p, q in ((3,2), (5,6), (7,10)):
        print(p, q, scalar(p, q), check(p, q))
    print(holes())
