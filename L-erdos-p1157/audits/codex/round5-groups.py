"""Exact integer checks of the three spectral inequalities, no imports from the project."""
from itertools import product, permutations
from math import gcd
from functools import reduce


def nullity_positive(matrix):
    """Positive pivots and positive row scalings give a rational Schur complement."""
    m = [row[:] for row in matrix]
    n = len(m)
    zeros = 0
    for i, row in enumerate(m):
        diag = row[i]
        assert diag >= 0
        if not diag:
            assert not any(row[i:])
            zeros += 1
            continue
        for j in range(i+1, n):
            c = m[j][i]
            if not c:
                continue
            # The active matrix can have a different positive scale per row.
            a = [diag*x-c*y for x, y in zip(m[j][i+1:], row[i+1:])]
            d = reduce(gcd, a, 0) or 1
            m[j][i:] = [0]+[v//d for v in a]
    return zeros


def verify(name, elements, mul, identity, predicted):
    n = len(elements)
    inv = {x: next(y for y in elements if mul(x, y) == identity) for x in elements}
    assert all(mul(mul(x, y), z) == mul(x, mul(y, z))
               for x, y, z in product(elements, repeat=3))
    pairs = list(product(elements, repeat=2))
    ind = {p: i for i, p in enumerate(pairs)}
    rot = [ind[y, inv[mul(x, y)]] for x, y in pairs]
    m = [[0]*len(pairs) for _ in pairs]
    for i, (x, y) in enumerate(pairs):
        m[i][i] = n
        for h in elements:
            h2 = mul(h, h)
            a, b = mul(x, h2), mul(inv[h2], y)
            m[i][ind[a, b]] -= 1
            m[i][ind[a, mul(inv[h], y)]] += 1
            m[i][ind[mul(x, h), b]] += 1
    assert all(m[i][j] == m[j][i] for i in range(n*n) for j in range(n*n))
    single = nullity_positive(m)
    simultaneous = [[m[i][j]+m[rot[i]][rot[j]]+m[rot[rot[i]]][rot[rot[j]]]
                     for j in range(n*n)] for i in range(n*n)]
    joint = nullity_positive(simultaneous)
    assert joint == predicted, (name, joint, predicted)
    print(name, "single", single, "joint", joint)


def extension(m, offset):
    # Presentation r^m=1, s r s^{-1}=r^{-1}, s^2=r^offset.
    def mul(x, y):
        return (x[0]+(-1)**x[1]*y[0]+offset*x[1]*y[1]) % m, x[1]^y[1]
    return list(product(range(m), range(2))), mul, (0, 0)


def even_permutations():
    def even(p):
        return sum(x > y for i, x in enumerate(p) for y in p[i+1:]) % 2 == 0
    return [p for p in permutations(range(4)) if even(p)], lambda p, q: tuple(p[i] for i in q), tuple(range(4))


def rotation_test():
    # Real irreducible model for A4. All matrix sums below omit denominators.
    idx = range(3)
    def tr(a):
        return tuple(zip(*a))
    def act(a, v):
        return tuple(sum(i*j for i, j in zip(row, v)) for row in a)
    def mul(a, b):
        return tr(tuple(act(a, v) for v in tr(b)))
    def total(vectors):
        return tuple(map(sum, zip(*vectors)))
    def dot(v, w):
        return sum(i*j for i, j in zip(v, w))
    rotations = [tuple(tuple(t[i]*int((i+k) % 3 == j) for j in idx) for i in idx)
                 for k in idx for t in product((-1, 1), repeat=3) if t[0]*t[1]*t[2] == 1]
    n = len(rotations)
    number = {g: j for j, g in enumerate(rotations)}
    for i, j, k, l in product(idx, repeat=4):
        assert 3*sum(g[i][j]*g[k][l] for g in rotations) == n*int((i, j) == (k, l))
    a = {g: tuple((7*number[g]+i*number[g]**2+3*i) % 11-5 for i in idx) for g in rotations}
    def w(mat):
        return total(act(tr(z), act(mat, a[z])) for z in rotations)
    units = [tuple(tuple(int((i, j) == (s, t)) for j in idx) for i in idx)
             for s, t in product(idx, repeat=2)]
    sq = sum(dot(w(mat), w(mat)) for mat in units)
    assert 3*sq <= n*sum(dot(v, v) for v in a.values())
    def b(s, mat):
        return act(s, w(mul(mat, tr(s))))
    for s in rotations:
        assert sum(dot(b(s, mat), b(s, mat)) for mat in units) == sq
    for u, y, z in product(rotations, repeat=3):
        s = mul(u, y)
        assert mul(s, tr(mul(u, z))) == mul(mul(mul(s, tr(z)), y), tr(s))
    for seed, y in product(range(13), rotations):
        def sign(u):
            return 1 if (seed + 3*number[u] + number[y]*number[u]**2) % 13 < 7 else -1
        left = total(tuple(sign(u)*v for v in act(mul(u, y), act(tr(mul(u, z)), a[z])))
                     for u, z in product(rotations, repeat=2))
        right = total(tuple(sign(mul(s, tr(y)))*v for v in b(s, y)) for s in rotations)
        assert left == right
    print("A4 rotation identities", n**3, "signed output comparisons", 13*n)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    for m in [3, 4, 5, 6, 7, 8]:
        chars = 4 if m % 2 == 0 else 2
        verify("D"+str(2*m), *extension(m, 0),
               (chars-1)*(chars-2)+12*((m-1)//2))
    verify("Q8", *extension(4, 2), 6)
    verify("A4", *even_permutations(), 27)
    rotation_test()
