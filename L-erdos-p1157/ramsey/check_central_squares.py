"""Integer checks for quadratic differences and the actual central label law."""

from fractions import Fraction as F
from itertools import product
from random import Random

rng = Random(11571015)


def constants():
    e = F(1, 10**11)
    assert 4*(e+e/2) < F(1, 10**10)
    assert F(1, 2**38) < e/2
    assert F(23, 10)**3 > 12 and F(38, 10)**3 > 54
    assert F(4, 5)**3 > F(1, 2)
    assert F(23, 10)+5*F(38, 10) < 22
    assert 22**3 * F(1, 10**10) < F(11, 1000)**3
    assert F(11, 1000)*sum(F(1011, 1000)**i for i in range(3)) < F(34, 1000)
    assert (F(1, 3)-e)*F(66, 100)*F(32, 100) > F(6, 100)
    assert F(34, 100)*(3*F(34, 100)-1)/2 > e


def transform(dim):
    terms = [2**i | 2**j for i in range(dim) for j in range(i, dim)]
    values = []
    neg = []
    n = 2**dim
    base = [sum(2**i for i, t in enumerate(terms) if x & t == t) for x in range(n)]
    for mask in range(2**len(terms)):
        total = sum((-1)**bin(mask & x).count("1") for x in base)
        assert not total or abs(total) & (abs(total)-1) == 0
        assert total != -n
        if total == -n//2:
            neg.append(mask)
        values.append(total)
    assert all(values[a ^ b] >= 0 for a in neg for b in neg)
    return len(values), len(neg)**2


def board(m, l):
    a0, z0 = 2**m, 2**l
    V, Z = range(a0), range(z0)
    # The low bits are the projection. Central coordinates are higher.
    matrix = [[rng.randrange(z0) for _ in range(m)] for _ in range(m)]
    B = {}
    for a, b in product(V, repeat=2):
        v = 0
        for i, j in product(range(m), repeat=2):
            if a >> i & b >> j & 1:
                v ^= matrix[i][j]
        B[a, b] = v
    G = range(a0*z0)
    mask = a0-1
    mul = [[x ^ y ^ (B[x & mask, y & mask] << m) for y in G] for x in G]
    inv = [r.index(0) for r in mul]
    F0 = [[[rng.randrange(2) for _ in Z] for _ in V] for _ in V]
    def pick(x, y):
        yz = mul[x][inv[y]]
        return F0[x & mask][yz & mask][yz >> m]
    f = [[pick(x, y) for y in G] for x in G]
    real = sum(f[x][y]*f[mul[x][g]][y]*f[x][mul[y][g]]*f[mul[x][g]][mul[y][g]]
               for x, y, g in product(G, repeat=3))
    right = wrong = 0
    for a, d, h in product(V, repeat=3):
        matched = sum(F0[a][d][z]*F0[a ^ h][d][z] for z in Z)
        def crossed(b):
            return sum(F0[a][b][w]*F0[a ^ h][b][w ^ B[h, h]] for w in Z)
        right += matched * crossed(d ^ h)
        wrong += matched * crossed(d)
    assert real == right*z0
    return len(G)**3, right != wrong


if __name__ == "__main__":
    constants()
    print("spectra and negative pairs", [transform(m) for m in range(1, 6)])
    tests = [board(m, l) for m, l in ((1, 2), (2, 1), (2, 2), (3, 2), (2, 3))
             for _ in range(32)]
    print("boards", len(tests), "ordered samples", sum(x for x, _ in tests),
          "incorrect label counts", sum(y for _, y in tests))
