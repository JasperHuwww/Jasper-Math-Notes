"""Finite checks for the two angular identities and the reflection estimate."""
from itertools import product, permutations
from random import Random

rng = Random(1157652)


def table(elts, mul):
    index = {x: i for i, x in enumerate(elts)}
    return [[index[mul(x, y)] for y in elts] for x in elts]


def cyclic(m):
    return table(list(range(m)), lambda x, y: (x+y) % m)


def nonabelian():
    # Order 21 with the first factor normal.
    def prod(x, y):
        return ((x[0]+pow(2, x[1], 7)*y[0]) % 7, (x[1]+y[1]) % 3)
    return table(list(product(range(7), range(3))), prod)


def perm(m):
    a = list(range(m))
    rng.shuffle(a)
    return a


def isotopy(B):
    m = len(B)
    a, d, p = [perm(m) for _ in range(3)]
    return [[p[B[i][j]] for j in d] for i in a]


def rotate(B, axes):
    m = len(B)
    C = [[-1]*m for _ in range(m)]
    for i, j in product(range(m), repeat=2):
        t = i, j, B[i][j]
        x, y, z = [t[k] for k in axes]
        assert C[x][y] < 0
        C[x][y] = z
    return C


def reflect(B, j):
    M = range(len(B))
    inv = {B[i][j]: i for i in M}
    R = [[inv[B[i][B[k].index(B[i][j])]] for k in M] for i in M]
    assert all(sorted(row) == list(M) for row in R)
    return R


def word(B):
    M = range(len(B))
    tests = 0
    for j in M:
        R = reflect(B, j)
        for k in M:
            assert sorted(R[i][k] for i in M) == list(M)
        for i, k, a in product(M, repeat=3):
            assert R[i][R[k][a]] == R[R[i][k]][R[i][a]]
            tests += 1
    return tests


def numeric(R):
    m = len(R)
    M = range(m)
    tests = 0
    for r in product((-1, 0, 1), repeat=m):
        mu, t = sum(r), sum(x*x for x in r)
        lhs = corr = err = eta2 = 0
        for i, k in product(M, repeat=2):
            z = r[R[i][k]]
            lhs += (z-r[i]*r[k])**2
            corr += z*r[k]
            err += (1+r[i])*(z-r[k])**2
            eta2 += (1+r[i])*abs(z-r[k])
        assert corr == mu**2
        assert lhs == (t-m-2*mu)*t+2*mu**2+err
        assert lhs <= 4*m*abs(mu)+2*eta2
        assert t*t*(t-mu)**2 <= 25*lhs*m*m
        tests += 1
    return tests


def angles(B, b):
    m = len(B)
    M, U = range(m), range(b)
    F, G, H = {}, {}, {}
    samples = {}
    for i, j in product(M, repeat=2):
        a, d, p = [perm(b) for _ in range(3)]
        for y in U:
            samples[i, (j, y)] = []
            for x in U:
                if rng.randrange(5) < 2:
                    continue
                X, Y, Z = (i, x), (j, y), (B[i][j], p[(a[x]+d[y]) % b])
                assert (X, Y) not in F and (Y, Z) not in G and (X, Z) not in H
                F[X, Y], G[Y, Z], H[X, Z] = Z, X, Y
                if rng.randrange(4):
                    samples[i, Y].append((X, Z))
    f = lambda x, y: 2*((x, y) in F)-1
    g = lambda y, z: 2*((y, z) in G)-1
    h = lambda x, z: 2*((x, z) in H)-1
    cells = angles_z = angles_x = aggregate = wrong = 0
    for j in M:
        R = reflect(B, j)
        for i, l, y in product(M, M, U):
            Y = j, y
            s, t = B[i][j], B[i][l]
            k = next(k for k in M if B[k][l] == s)
            ip = R[i][k]
            assert B[ip][j] == t
            K = az = ax = uz = ux = mz = mx = dz = dx = 0
            c = len(samples[i, Y])
            for X, Z in samples[i, Y]:
                for v in U:
                    V = l, v
                    if (V, Z) in G:
                        az += f(X, V)+f(G[V, Z], Y)
                        angles_z += 1
                    if (X, V) in F:
                        ax += g(V, Z)+g(Y, F[X, V])
                        angles_x += 1
                    K += f(X, V)*g(V, Z)
                    mz += f(X, V)
                    mx += g(V, Z)
                    ux += h(X, (t, v))*g(Y, (t, v))
                    uz += h((k, v), Z)*f((k, v), Y)
                    dx += h((k, v), Z)
                    dz += h(X, (t, v))
                cells += 1
            r = sum(f((k, u), Y) for u in U)
            rp = sum(f((ip, u), Y) for u in U)
            assert mz == dz and mx == dx
            assert 2*az == K+dz+c*r+uz
            assert 2*ax == K+dx+c*rp+ux
            wrong += c*(r-rp) != 0
            aggregate += 1
    return cells, angles_z, angles_x, aggregate, wrong


def squares(B):
    M = range(len(B))
    count = 0
    non_symmetric = 0
    for j in M:
        R = reflect(B, j)
        lookup = {B[i][j]: i for i in M}
        P = [[lookup[B[i][l]] for i in M] for l in M]
        cols = [[row[row[i]] for row in P] for i in M]
        for k in M:
            assert sorted(cols[k]) == sorted(row[k] for row in R)
            for p in M:
                non_symmetric += cols[k].count(p) != cols[p].count(k)
            count += len(M)
    return count, non_symmetric


def scalar_loss():
    # r=(a^2-b^2)/(a^2+b^2), q=2ab/(a^2+b^2). Integer denominators.
    count = 0
    for a in range(1, 44):
        for b in range(a+1):
            D, r, q = a*a+b*b, a*a-b*b, 2*a*b
            assert q*q+r*r == D*D
            assert 2*D*(D-q) >= r*r
            # Multiply L by D^2*(D+r).
            minus = (r*r-D*(D-q))*(D+r)
            plus = -(D-q)*(D-r)*q
            assert (D+r)*plus+(D-r)*minus == 0
            for sign, lower in ((1, plus), (-1, minus)):
                for t in range(51):
                    lhs = (50*(D-sign*r)-t*D)**2
                    assert (lhs-D*(D-q)*t*t)*(D+r) >= 2500*lower
                    count += 1
    return count


if __name__ == "__main__":
    tests = boards = 0
    totals = [0]*5
    for group in (cyclic(3), cyclic(5), nonabelian()):
        for axes in permutations(range(3)):
            B = rotate(isotopy(group), axes)
            tests += word(B)
            for b in (2, 4):
                totals = [a+x for a, x in zip(totals, angles(B, b))]
                boards += 1
    print("reflection identities", tests)
    C = cyclic(8)
    for i in (0, 4):
        for j in (0, 4):
            C[i][j] ^= 4
    collision = [squares(isotopy(B)) for B in (cyclic(5), C, nonabelian())]
    print("squared permutation checks and asymmetric incidences", collision)
    print("scalar loss tests", scalar_loss())
    print("scalar profiles", sum(numeric(reflect(cyclic(m), 0)) for m in (3, 5, 7, 9)))
    print("boards, first edges with l, Z angles, X angles, blocks, unequal terms", boards, *totals)
    binary = table(list(range(8)), lambda x, y: x ^ y)
    assert all(row == list(range(8)) for j in range(8) for row in reflect(binary, j))
    assert totals[-1] > 0
