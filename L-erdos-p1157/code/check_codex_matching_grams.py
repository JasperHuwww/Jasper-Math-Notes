"""Integer expansions for averaged matching Grams and diffuse blocks.

Test projections are Walsh subspaces, not claimed to be leading subspaces.
"""
from collections import Counter
from itertools import product
from random import Random

rng = Random(541232)
count = Counter()


def rnd():
    return rng.choice((-1, 1))


def random_array(m, r):
    return [[[[rnd() for y in range(r)] for j in range(m)] for x in range(r)]
            for i in range(m)]


def box(f, i, x, j, y, I, X, J, Y):
    return f[i][x][j][y]*f[i][x][J][Y]*f[I][X][j][y]*f[I][X][J][Y]


def partial(m, r):
    I = range(m)
    A = range(r)
    H = []
    for s in I:
        H.append({i: (s+i) % m for i in I if rng.randrange(5)})
    M = {}
    for h in H:
        for i, j in h.items():
            n = [[[0 for y in A] for x in A] for t in A]
            for _ in A:
                p, q, d = (rng.sample(A, r) for _ in range(3))
                for x, y in product(A, repeat=2):
                    if rng.randrange(4):
                        n[d[(p[x]+q[y]) % r]][x][y] += 1
            M[i, j] = n
    return H, M


def walsh(i, x):
    return (-1)**bin(i & x).count("1")


def projected():
    m, r = 3, 4
    I, A = range(m), range(r)
    for rep in range(24):
        H, M = partial(m, r)
        for t in A:
            f, g = random_array(m, r), random_array(m, r)
            P, Q = ({i: rng.sample(A, 2) for i in I} for _ in range(2))
            coeff, mat = {}, {}
            for (i, j), mu in M.items():
                C = {(p, q): sum(walsh(p, x)*walsh(q, y)*mu[t][x][y]
                                 for x, y in product(A, repeat=2))
                     for p in P[i] for q in Q[j]}
                coeff[i, j] = C
                mat[i, j] = [[sum(walsh(p, x)*walsh(q, y)*v for (p, q), v in C.items())
                              for y in A] for x in A]
                assert sum(a*a for row in mat[i, j] for a in row) <= (
                    r**4 * sum(a*a for row in mu[t] for a in row))
            ii, jj = rng.choice(I), rng.choice(I)
            xx, yy = rng.choice(A), rng.choice(A)
            for s, h in enumerate(H):
                inv = {j: i for i, j in h.items()}
                if ii not in h or jj not in inv:
                    continue
                # Condition on this one list of target coordinates of the second pair.
                II, JJ = inv[jj], h[ii]
                XX, YY = rng.choice(A), rng.choice(A)
                for i, j in product(h, inv):
                    u, v = inv[j], h[i]
                    L, R = (i, v), (u, j)
                    direct = sum(box(f, i, x, j, y, ii, xx, jj, yy)
                                 * box(g, u, X, v, Y, II, XX, JJ, YY)
                                 * mat[L][x][Y]*mat[R][X][y]
                                 for x, y, X, Y in product(A, repeat=4))
                    expanded = 0
                    for (p, q), c in coeff[L].items():
                        for (a, b), d in coeff[R].items():
                            src = sum(box(f, i, x, j, y, ii, xx, jj, yy)
                                      * walsh(p, x)*walsh(b, y) for x, y in product(A, repeat=2))
                            dst = sum(g[u][X][v][Y] * g[u][X][JJ][YY] * walsh(a, X)
                                      * g[II][XX][v][Y] * walsh(q, Y) * g[II][XX][JJ][YY]
                                      for X, Y in product(A, repeat=2))
                            expanded += c*d*src*dst
                            count["separated diagonal terms"] += 1
                    assert direct == expanded
                    count["compressed moves"] += 1


def residual_test():
    m, r = 4, 3
    I, A = range(m), range(r)
    for _ in range(35):
        H, M = partial(m, r)
        B = {(i, j): rng.randrange(r) for i, j in M}
        psi = {(i, j): rnd() for i, j in M}
        U, V, W = ([[rnd() for x in A] for i in I] for _ in range(3))
        for s, h in enumerate(H):
            for t in A:
                def res(i, x, y):
                    j = h[i]
                    return psi[i, j]*(r*((x+y+B[i, j]) % r == t) - M[i, j][t][x][y])

                total = sum(res(i, x, y)*U[i][x]*V[h[i]][y]
                            for i in h for x, y in product(A, repeat=2))
                square = 0
                for i, k in product(h, repeat=2):
                    j, l = h[i], h[k]
                    for x, y, a, b in product(A, repeat=4):
                        square += (U[i][x]*V[l][b]*U[k][a]*V[j][y]
                                   * res(i, x, y)*res(k, a, b))
                        count["residual repeats" if i == k else "residual mixed"] += 1
                assert square == total**2
                count["centred pair"] += 1


def grams():
    for r in range(2, 8):
        A = range(r)
        for _ in range(20):
            f = [[rng.randrange(-2, 3) for y in A] for x in A]
            b = sum(sum(f[i][j]*f[k][j] for j in A)**2 for i, k in product(A, repeat=2))
            hs = 0
            for i, k in product(A, repeat=2):
                v = sum(sum(f[i][j]*f[k][j]*f[x][j]**2 for j in A)**2 for x in A)
                assert v == sum(f[i][j]*f[i][l]*f[k][j]*f[k][l]*f[x][j]**2*f[x][l]**2
                                for j, x, l in product(A, repeat=3))
                hs += v*v
                count["Gram entries"] += 1
            # f is evaluated at half scale.
            assert hs <= b*2**12*r**4
            count["Gram budgets"] += 1


def classes():
    # Compare class mass under independent sampling of all five vertices
    # to the inner product of two matched coefficients at a common pivot.
    for r in (2, 3, 4, 5):
        A = range(r)
        for _ in range(15):
            cls = [rng.randrange(2) for i in A]
            G, H = ({idx: rng.randrange(3) for idx in product(A, A, range(2))}
                    for _ in range(2))
            D, E = ([[rng.randrange(2) for y in A] for x in A] for _ in range(2))
            joint = sum(G[x,y,cls[t]]*H[X,Y,cls[t]]*D[x][Y]*E[X][y]
                        for t, x, y, X, Y in product(A, repeat=5))
            grouped = sum(cls.count(c)*sum(G[x,y,c]*H[X,Y,c]*D[x][Y]*E[X][y]
                                             for x, y, X, Y in product(A, repeat=4))
                          for c in set(cls))
            assert joint == grouped
            count["five vertex samples"] += r**5
            for j in range(100):
                p0 = rng.randrange(101)
                q = rng.randrange(p0, 101)
                p = rng.randrange(101)
                h = rng.randrange(p+1)
                z = rng.randrange(-100, 101)
                assert h*z-q*max(z, 0) <= (p-p0)*max(z, 0)
                count["one-sided supports"] += 1


if __name__ == "__main__":
    projected()
    residual_test()
    grams()
    classes()
    print(dict(count))
