"""Finite accounting for separated weights and letter profiles, exact integers."""
from collections import Counter
from itertools import product
from random import Random

rng = Random(934015)
stats = Counter()


def sign():
    return rng.choice((-1, 1))


def prod(values):
    out = 1
    for v in values:
        out *= v
    return out


def matching(m):
    # Independent row, column and letter relabellings of a cyclic base.
    perm = [rng.sample(range(m), m) for _ in range(3)]
    H = [[perm[1][(perm[2][s]-perm[0][i]) % m] for i in range(m)] for s in range(m)]
    J = [[row.index(j) for j in range(m)] for row in H]
    return H, J


def crossed():
    m = 3
    I = range(m)
    vertices = list(product(I, repeat=4))
    for j in range(20):
        H, J = matching(m)
        a = [[[sign() for _ in I] for _ in I] for _ in range(4)]
        f = {z: sign() for z in vertices}
        g = {z: sign() for z in vertices}
        for s in I:
            def move(z):
                return H[s][z[0]], H[s][z[1]], J[s][z[2]], J[s][z[3]]

            def w(z):
                return prod(a[k][z[k]][H[s][z[k]]] if k < 2 else
                            a[k][J[s][z[k]]][z[k]] for k in range(4))

            val = {z: f[z]*g[move(z)] for z in vertices}
            correlation = sum(val[z]*w(z) for z in vertices)
            for k in range(4):
                def join(x, Z):
                    return Z[:k]+(x,)+Z[k:]
                # At fixed s the weights are separated on this split.
                rest = list(product(I, repeat=3))
                box = sum(sum(val[join(x, Z)]*val[join(y, Z)] for Z in rest)**2
                          for x in I for y in I)
                assert correlation**4 <= box*m**8
                stats["slot box bounds"] += 1
                direct = 0
                for z, t in product(vertices, repeat=2):
                    u = z[:k]+(t[k],)+z[k+1:]
                    v = t[:k]+(z[k],)+t[k+1:]
                    assert w(z)*w(t) == w(u)*w(v)
                    direct += f[z]*f[t]*f[u]*f[v]*g[move(z)]*g[move(t)]*g[move(u)]*g[move(v)]
                    stats["doubled terms"] += 1
                assert direct == box


def char(a, b):
    return (-1)**bin(a & b).count("1")


def row_tests():
    for m in (3, 5, 8):
        I = range(m)
        H, _ = matching(m)
        for h in (2, 4, 8):
            A = range(h)
            for _ in range(30):
                u = [sign() for i in I]
                order = [rng.sample(range(h), h) for s in I]
                a = [[rng.randrange(h) for i in I] for s in I]
                v = [[sign() for t in A] for j in I]
                hats = [[sum(char(l, z)*v[j][z] for z in A) for l in A] for j in I]
                assert sum(hv**2 for row in hats for hv in row) == m*h*h
                for s in I:
                    j = H[s]
                    b = [order[s][a[s][i]] for i in I]
                    lhs = sum(sum(u[i]*v[j[i]][t ^ b[i]] for i in I)**2 for t in A)
                    rhs = sum(sum(u[i]*hats[j[i]][l]*char(l, b[i]) for i in I)**2 for l in A)
                    assert lhs*h == rhs
                    stats["row Parseval"] += 1
                    for l in A:
                        z = [sign() for i in I]
                        coeffs = [sum(char(l, order[s][w])*char(k, w) for w in A) for k in A]
                        actual = sum(u[i]*z[j[i]]*(h*char(l, b[i])-coeffs[0]) for i in I)
                        energy = sum(sum(u[i]*z[j[i]]*char(k, a[s][i]) for i in I)**2
                                     for k in A if k)
                        assert actual**2 <= h*h*energy
                        stats["seed bounds"] += 1


def sectors():
    # A cyclic group of order four distinguishes the two signs.
    A = range(4)
    for _ in range(30):
        b = [rng.randrange(4) for _ in range(4)]
        x = [rng.randrange(4) for _ in range(4)]
        for chi in product(A, repeat=4):
            signed = [chi[k] if k < 2 else -chi[k] for k in A]
            true = Counter()
            for t in A:
                y = [x[k]+(1 if k < 2 else -1)*(t+b[k]) for k in A]
                true[sum(chi[k]*(y[k]-x[k]) for k in A) % 4] += 1
            if sum(signed) % 4:
                assert all(true[k] == true[(k+2) % 4] for k in A)
                stats["killed sectors"] += 1
            else:
                assert true == Counter({sum(signed[k]*b[k] for k in A) % 4: 4})
                stats["balanced sectors"] += 1


if __name__ == "__main__":
    crossed()
    row_tests()
    sectors()
    print(dict(stats))
