"""Finite probability-normalization checks for curve-unions.md."""
from collections import Counter
from itertools import product
from math import sqrt
from random import Random

rng = Random(1157408)
stats = Counter()


def matrix(n, f):
    return [[f(i, j) for j in range(n)] for i in range(n)]


def inner(a, b):
    return sum(x*y for x, y in zip(a, b))/len(a)


def square(a):
    return inner(a, a)


def mean(a):
    return sum(a)/len(a)


def pair(a, b):
    return [x*y for x, y in zip(a, b)]


def centre(a):
    m = mean(a)
    return [x-m for x in a]


def add_basis(basis, x):
    x = x[:]
    for v in basis:
        a = inner(v, x)
        x = [r-a*t for r, t in zip(x, v)]
    s = sqrt(square(x))
    if s > 1e-8:
        basis.append([r/s for r in x])


def singular_data(n):
    left, right = [], []
    while len(left) < n:
        add_basis(left, [rng.randrange(-5, 6) for _ in range(n)])
    while len(right) < n:
        add_basis(right, [rng.randrange(-5, 6) for _ in range(n)])
    vals = sorted([rng.uniform(.01, 1) for _ in range(n)], reverse=True)

    def form(indices):
        return matrix(n, lambda i, j: sum(vals[k]*left[k][i]*right[k][j]
                                          for k in indices))
    scale = max(abs(z) for row in form(range(n)) for z in row)
    vals = [v/scale for v in vals]
    cut = rng.randrange(1, n)
    R = (2/(vals[cut-1]+vals[cut]))**2
    return form(range(n)), form(range(cut)), form(range(cut, n)), R, cut


def box(a):
    return mean([inner(x, y)**2 for x in a for y in a])


def match(n):
    X = range(n)
    r, c, t = (rng.sample(X, n) for _ in range(3))
    return matrix(n, lambda s, i: c[(t[s]-r[i]) % n])


def test(n):
    X = range(n)
    f, D, U, R, d = singular_data(n)
    v, E, V, S, e = singular_data(n)
    H, K = match(n), match(n)
    L = matrix(n, lambda t, j: K[t].index(j))
    chosen = list(zip(rng.sample(X, n), rng.sample(X, n)))[:rng.randint(1, n)]
    u = matrix(n, lambda i, j: rng.choice([-1, 1]))
    g = matrix(n, lambda i, j: rng.choice([-1, 1]))
    tol = 1e-8
    for A in [D, U, E, V]:
        for row in list(A)+list(zip(*A)):
            assert square(row) <= 1+tol
            stats['row and column norms'] += 1
    assert abs(box(f)-box(D)-box(U)) < tol
    assert box(U) <= 1/R+tol
    assert box([pair(x, x) for x in U]) <= 4*R+tol

    def score(F, G, s, t):
        return mean([F[i][j]*G[L[t][j]][H[s][i]]*
                     u[i][H[s][i]]*g[L[t][j]][j]
                     for i, j in product(X, repeat=2)])

    def total(F, G):
        return sum(score(F, G, s, t) for s, t in chosen)/n

    for s, t in chosen:
        assert abs(score(D, V, s, t)) <= sqrt(R/S)+tol
        stats['nuclear bounds'] += 1
    assert abs(total(f, v)-total(U, v)-total(D, V)-total(D, E)) < tol
    pi = []
    for r, w in product(E, repeat=2):
        add_basis(pi, pair(r, w))
    assert len(pi) <= e*(e+1)//2 <= S*S+tol

    columns = list(zip(*D))
    sq_a = cost = total_inner = baseline = projected = sq_b = 0.
    for j, J in product(X, repeat=2):
        A = pair(columns[j], columns[J])
        A0 = centre(A)
        At = [[A[H[s].index(t)] for t in X] for s in X]
        Ac = [centre(z) for z in At]
        Z = matrix(n, lambda i, l: mean([z[i]*z[l] for z in Ac]))
        hs = sqrt(mean([square(row) for row in Z]))
        spend = mean([sum(inner(z, v0)**2 for v0 in pi) for z in Ac])
        assert spend <= sqrt(len(pi))*hs+tol
        assert abs(hs**2-box(Ac)) < tol
        assert hs <= square(A0)+tol
        stats['covariances'] += 1
        sq_a += square(A)/n**2
        cost += sqrt(len(pi))*hs/n**2
        for s, t in chosen:
            B = pair(E[L[t][j]], E[L[t][J]])
            total_inner += abs(inner(At[s], B))/n**3
            baseline += abs(mean(A)*mean(B))/n**3
            projected += sum(inner(Ac[s], v0)**2 for v0 in pi)/n**3
            sq_b += square(B)/n**3
    assert max(sq_a, sq_b) <= 1+tol
    assert projected <= cost+tol
    assert total(D, E)**2 <= total_inner+tol
    assert total_inner <= baseline+sqrt(projected*sq_b)+tol
    assert baseline <= sqrt(box(f)*box(v))+tol
    stats['partial couplings'] += 1


if __name__ == '__main__':
    for n in range(3, 10):
        for _ in range(12):
            test(n)
    print(dict(stats))
