"""Exact local checks of orbit-cap and central-words section 7."""

from collections import Counter
from itertools import product
from random import Random

rng = Random(11571021)
stats = Counter()


def polynomial(q, l, reps):
    # A finite difference on a (possibly small-characteristic) product.
    m = 2*l
    vec = lambda: tuple(rng.randrange(q) for _ in range(4))
    def add(x, y):
        return tuple((a+b) % q for a, b in zip(x, y))

    for _ in range(reps):
        h, y = vec(), vec()
        rc = [vec() for i in range(m)]
        def Q(a):
            k = a[0]*(y[1]-a[3])-a[1]*(y[0]-a[2])
            return (k**l+k) % q

        zero = (0,)*4
        recovered = 0
        for mask in range(1, 2**m):
            r = zero
            for i, v in enumerate(rc):
                if mask >> i & 1:
                    r = add(r, v)
            d = Q(add(r, h))-Q(r)
            recovered += (1 if bin(mask).count("1") % 2 else -1)*d
            stats["mixed terms"] += 1
        assert (recovered-Q(h)+Q(zero)) % q == 0
        stats["mixed differences"] += 1


def box():
    # Normal form ab[a_2,a_1]^c, integer coordinates before evaluation.
    mul = lambda x, y: (x[0]+y[0], x[1]+y[1], x[2]+y[2]+x[1]*y[0])
    for m in (1, 3, 5, 9):
        I = range(-m, m+1)
        J = range(-m*m, m*m+1)
        s = set(product(I, I, J))
        for h in [(1, 0, 0), (0, -1, 0), (-1, 1, 1), (2, 1, -2)]:
            for a, b in ([(h, (0, 0, 0)), ((0, 0, 0), h)]):
                moved = {mul(mul(a, x), b) for x in s}
                assert len(moved) == len(s)
                n = len(s-moved)
                assert n*(2*m+1)*(2*m*m+1) <= len(s)*(
                    (abs(h[0])+abs(h[1]))*(2*m*m+1) +
                    (abs(h[2])+m*max(abs(h[0]), abs(h[1])))*(2*m+1))
                stats["box points"] += len(s)


def matching(q, b):
    # Use the Heisenberg quotient and independent partial Latin tables above it.
    G = list(product(range(q), repeat=3))
    def mul(x, y):
        return ((x[0]+y[0]) % q, (x[1]+y[1]) % q, (x[2]+y[2]+x[0]*y[1]) % q)

    def inv(x):
        return (-x[0] % q, -x[1] % q, (-x[2]+x[0]*x[1]) % q)

    c = b+1
    I = range(b)
    rows, cols, board, by_label = {}, {}, set(), {}
    for x, y in product(G, repeat=2):
        u, v, w = [rng.sample(range(c), c) for _ in range(3)]
        label = mul(x, inv(y))
        orbit = {(mul(x, (0, 0, k)), mul(y, (0, 0, k))) for k in range(q)}
        assert orbit == {(r, mul(inv(label), r)) for r in G if r[:2] == x[:2]}
        stats["orbits with multiplicity"] += 1
        for i, j in product(I, repeat=2):
            if rng.randrange(3):
                l = w[(u[i]+v[j]) % c]
                rows[x, y, j, l] = i
                cols[x, y, i, l] = j
                by_label.setdefault((label, l), []).append((x, y, i, j))
                board.add((x, y, i, j))

    actual = sum((x, y, i, j) in board and (X, Y, a, d) in board
                 for edges in by_label.values() for X, y, a, j in edges
                 for x, Y, i, d in edges)
    score = 0
    for x, y, t in product(G, repeat=3):
        X, Y = mul(x, inv(t)), mul(y, t)
        assert mul(X, inv(y)) == mul(x, inv(Y))
        for i, j, l in product(I, I, range(c)):
            a = rows.get((X, y, j, l))
            d = cols.get((x, Y, i, l))
            score += (x, y, i, j) in board and (X, Y, a, d) in board
    assert actual == score
    stats["matching draws"] += len(G)**3*b*b*c
    stats["ordered hits"] += actual


if __name__ == "__main__":
    for q in (2, 3, 4, 5, 9):
        for l in (1, 2, 3, 4):
            polynomial(q, l, 50)
    box()
    for q in (2, 3):
        for b in (1, 2, 3):
            matching(q, b)
    print(dict(stats))
