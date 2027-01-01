"""Checks for hole-arithmetic and irregular-half-signs, independent of any solver."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import sqrt
from random import Random

rng = Random(1098)
counts = Counter()
V = range(4)


def baseline(v):
    return (1-3*v+2*v**2)/(4-12*v+11*v**2)


def grid_test():
    for p in (13, 14, 21, 33, 99, 123, 194, 793, 2317, 19999):
        for r in range(4):
            t = F(r, 4)
            inv = [[F(1, p+int((j ^ (0, 2, 3, 1)[i]) < r)) for j in V] for i in V]
            v = (1-t)/p+t/(p+1)
            for i in V:
                assert sum(inv[i]) == 4*v
                assert sum(inv[j][i] for j in V) == 4*v
                assert sum(inv[j][i^j] for j in V) == 4*v
                data = [2/v-w/v**2 for w in inv[i]]
                assert sum(data) == 4/v
                for w, x in zip(inv[i], data):
                    assert 1/w-x == (w-v)**2/(w*v*v)
            sq = (1-t)/p**2+t/(p+1)**2
            val = (1-3*v+2*sq)/(4-12*v+12*v*v-sq)
            gap = val-baseline(v)
            assert gap == (sq-v*v)*(2+baseline(v))/(4-12*v+12*v*v-sq)
            if r:
                assert abs(gap/v**4-F(9, 16)*t*(1-t)) < 3*v
            else:
                assert gap == 0
            counts["mixed orders"] += 1
        for num in range(160):
            L = p+F(num, 160)
            r = round(4*L)-4*p
            b = F(4-r, 4*p)+F(r, 4*(p+1))
            v = 1/L
            a = abs(4*L-round(4*L))
            c = abs(L-round(L))
            upper = v**3*a+v**4*c*c
            assert v*abs(v-b) <= 64*upper
            assert abs(baseline(v)-baseline(b)) <= 128*upper
            counts["grid roundings"] += 1


def local_estimate():
    """Nonuniform masses, supported degrees, asymmetric restrictions."""
    for reps in range(100):
        size = rng.randint(2, 8)
        mu = [[rng.uniform(.8, 1.2)/size for i in range(size)] for _ in range(3)]
        f = [[[rng.uniform(.97, 1) if i == j else rng.uniform(0, .003)
               for j in range(size)] for i in range(size)] for _ in range(3)]
        if reps % 3 == 0:
            f[0][0] = [0]*size
        n = range(size)
        m = list(map(sum, mu))
        v = 1/size
        r = [[sum(mu[(a+1) % 3][j]*f[a][i][j] for j in n) for i in n] for a in range(3)]
        s = [[sum(mu[a-1][j]*f[a-1][j][i] for j in n) for i in n] for a in range(3)]
        err = sum(mu[a][i]*((r[a][i]-v)**2+(s[a][i]-v)**2)
                  for a in range(3) for i in n)
        good = [[v/2 <= min(b, c) and max(b, c) <= 1.5*v
                 for b, c in zip(r[a], s[a])] for a in range(3)]
        length, mat, frob = [], [], []
        for a in range(3):
            b = (a+1) % 3
            length.append((m[a]+m[b])/v-sum(mu[a][i]*r[a][i] for i in n)/v**2)
            mat.append([[f[a][i][j]*sqrt(mu[a][i]*mu[b][j]/(r[a][i]*s[b][j]))
                         if good[a][i] and good[b][j] else 0 for j in n] for i in n])
            frob.append(sum(x*x for row in mat[-1] for x in row))
        trace = 0
        for i, j, k in product(n, repeat=3):
            trace += mat[0][i][j]*mat[1][j][k]*mat[2][k][i]
            a, b, c = f[0][i][j], f[1][j][k], f[2][k][i]
            err += mu[0][i]*mu[1][j]*mu[2][k]*(a*b+b*c+c*a-3*a*b*c)
        assert 3*trace <= sum(frob)+1e-8
        assert abs(3*trace-sum(length)) <= 100*err/v**3
        assert max(abs(u-w) for u, w in zip(frob, length)) <= 100*err/v**3
        counts["two-degree normalizations"] += 1


def fill(graph):
    """Decompose a square regular bipartite multigraph by augmenting paths."""
    n = len(graph)
    degrees = list(map(sum, graph))
    assert min(degrees) == max(degrees)
    assert degrees == list(map(sum, zip(*graph)))
    for _ in range(degrees[0]):
        owners = [-1]*n
        def extend(i, seen):
            for j in range(n):
                if graph[i][j] and j not in seen:
                    seen.add(j)
                    if owners[j] == -1 or extend(owners[j], seen):
                        owners[j] = i
                        return True
            return False
        for i in range(n):
            assert extend(i, set())
        perm = [-1]*n
        for j, i in enumerate(owners):
            graph[i][j] -= 1
            perm[i] = j
        yield perm


def auxiliary(N, b):
    a = [[(i+j) % b+(i//b if i//b == j//b else 2)*b
          for j in range(2*b)] for i in range(2*b)]
    graph = [[int(j not in row) for j in range(N)] for row in a]
    left = [N-2*b-c for c in map(sum, zip(*graph))]
    for i in range(N-2*b):
        h = [0]*N
        for j in range(N-2*b):
            k = next(x for x in range(N) if left[x])
            left[k] -= 1
            h[k] += 1
        graph.append(h)
    for col in fill(graph):
        for row, t in zip(a, col):
            row.append(t)
    graph = [[int(j not in col) for j in range(N)] for col in zip(*a)]
    a.extend(fill(graph))
    for rows in (a, zip(*a)):
        assert all(set(row) == set(range(N)) for row in rows)
    return a


def phase(i, j):
    return ((i >> 1)*(j & 1)) ^ ((i & 1)*(j >> 1)) ^ (j != 0)


def irregular(N, b):
    square = auxiliary(N, b)
    def flip(a, r):
        return (a+b*r) % (2*b) if a < 2*b else a
    links = [dict() for _ in range(3)]
    for i, j in product(V, repeat=2):
        k = i^j
        for a, row in enumerate(square):
            for t, c in enumerate(row):
                if a//b == t//b and a < 2*b:
                    continue
                e = (4*a+i, 4*flip(t, phase(i, j))+j, 4*flip(c, phase(k, i))+k)
                for r in range(3):
                    pair = (e[r], e[(r+1) % 3])
                    assert pair not in links[r]
                    links[r][pair] = e[r-1]
    n = 4*N
    alpha = F(2*b, N)
    v = alpha**2/2
    for link in links:
        assert len(link) == n*n*(1-v)
        for x, y in product(range(n), repeat=2):
            missing = (x < 8*b and y < 8*b and ((x//(4*b))^(y//(4*b))) == phase(x % 4, y % 4))
            assert ((x, y) not in link) == missing
    good = total = 0
    for x, y in links[0]:
        for z in range(n):
            if (y, z) in links[1] and (z, x) in links[2]:
                total += 1
                good += ((x^y^z) % 4 == 0)
    assert F(total, n**3) == 1-3*v+11*alpha**3/16
    assert F(4*good, n**3) == 1-3*v+alpha**3/2
    counts["irregular vertex triples"] += n**3


def low_vertex():
    for _ in range(1200):
        graph = [[rng.randrange(2) for _ in range(6)] for _ in V]
        types = [(rng.randrange(4), rng.randrange(6), rng.randrange(2), rng.randrange(2))
                 for _ in range(24)]
        wrong = sum(a^graph[j][k]^c for j, k, a, c in types)
        d = len(types)
        score = sum(1-(a^graph[j][l]^c) for j, _, a, _ in types for _, l, _, c in types)
        assert 4*score >= (d-wrong)**2
        # Gain from the opposite pairs, in the same normalization.
        assert 4*score+2*d*wrong >= d*d
        counts["conditional mask laws"] += 1


if __name__ == "__main__":
    grid_test()
    local_estimate()
    for N, b in ((4, 1), (7, 1), (8, 2), (9, 2), (13, 3), (16, 2), (19, 4)):
        irregular(N, b)
    low_vertex()
    print(dict(counts))
