""" finite signed quotient and row-pair checks for mixed-latin.md """
from collections import Counter
from itertools import product, islice, permutations
from check_transport_characters import reduced, compose
from check_cyclic_subsquares import chein


def quotient(t):
    # Generate the least loop congruence forcing commutation and association.
    I = range(len(t))
    q = list(I)

    def equate(x, y):
        a, b = q[x], q[y]
        if a != b:
            for k in I:
                if q[k] == b:
                    q[k] = a

    for a, b in product(I, repeat=2):
        equate(t[a][b], t[b][a])
        for c in I:
            equate(t[t[a][b]][c], t[a][t[b][c]])
    while True:
        old = q[:]
        for x, y in product(I, repeat=2):
            if q[x] == q[y]:
                for z in I:
                    equate(t[x][z], t[y][z])
                    equate(t[z][x], t[z][y])
        if q == old:
            break
    D = sorted(set(q))
    assert len(set(Counter(q).values())) == 1
    assert all(q[t[x][y]] == q[t[q[x]][q[y]]] for x, y in product(I, repeat=2))
    inv = {x: next(y for y in D if q[t[x][y]] == q[0]) for x in D}
    return q, inv


def trials(t):
    n = len(t)
    I = range(n)
    q, inv = quotient(t)
    total = aligned = 0

    def add(a, b):
        return q[t[a][b]]

    def signed(i, a):
        return inv[q[a]] if i == 2 else q[a]

    for ix, iy, iz in permutations(range(3)):
        l = [[None]*n for _ in I]
        P, J = [[None]*n for _ in I], [[None]*n for _ in I]
        for x, y in product(I, repeat=2):
            a = (x, y, t[x][y])
            X, Y, Z = a[ix], a[iy], a[iz]
            l[X][Y] = Z
            P[Z][X], J[Z][Y] = Y, X
            assert add(signed(ix, X), signed(iy, Y)) == inv[signed(iz, Z)]
        c = [Counter() for _ in range(4)]
        missing = set(product(I, repeat=2))
        while missing:
            start = missing.pop()
            orbit = [start]
            rows = Counter()
            for x, y in orbit:
                for s in I:
                    u, v = J[s][y], P[s][x]
                    assert l[u][y] == l[x][v] == s
                    assert add(signed(ix, x), inv[signed(iy, y)]) == add(
                        signed(ix, u), inv[signed(iy, v)])
                    rows[x, u] += 1
                    if (u, v) in missing:
                        missing.remove((u, v))
                        orbit.append((u, v))
                    assert (q[x] == q[u]) == (q[y] == q[v])
                    if q[x] == q[u]:
                        for z, cell in zip(c, ((x, y), (u, y), (x, v), (u, v))):
                            z[cell] += 1
                        aligned += 1
                    total += 1
            assert len(rows) == n*n and set(rows.values()) == {len(orbit)//n}
        assert all(len(z) == n*n and set(z.values()) == {n//len(inv)} for z in c)
    return total, aligned, len(inv)


def dependent_digits(m):
    # On a product of C4 factors, long row labels r=sum x_i,
    # t=2r + x_0 and h=2r+2x_0 mod 4 have short relations.
    # Given the two raw letters, their cosets have cardinality four.
    n = 0
    for a, b in product(range(4), repeat=2):
        def counts(x):
            return Counter(((x+sum(u)) % 4, (3*x+2*sum(u)) % 4,
                            (2*sum(u)) % 4) for u in product(range(4), repeat=m-1))
        c, d = counts(a), counts(b)
        assert len(c) == len(d) == 4
        assert set(c.values()) == set(d.values()) == {4**(m-2)}
        assert sum(c[t]*d[t] for t in c) == int(a == b)*4**(2*m-3)
        n += 4**(m-1)
    return n


if __name__ == "__main__":
    def cyclic(n):
        return [[(x+y) % n for y in range(n)] for x in range(n)]
    S = list(permutations(range(3)))
    samples = [cyclic(4), cyclic(6), cyclic(8), chein(),
               [[S.index(compose(x, y)) for y in S] for x in S]]
    samples += list(reduced(5))+list(islice(reduced(6), 0, 9408, 77))
    out = [trials(t) for t in samples]
    print("counts", len(out), sum(z[0] for z in out), sum(z[1] for z in out))
    print("quotient sizes", sorted(Counter(z[2] for z in out).items()))
    print("C4 conditional tests", sum(dependent_digits(m) for m in range(2, 8)))

