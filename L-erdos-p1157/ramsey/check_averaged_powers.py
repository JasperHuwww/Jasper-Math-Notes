"""Integer comparisons for averaged-powers.md. No eigenvalue computation required."""
from collections import Counter
from itertools import product
from random import Random

rng = Random(1157384)
checks = Counter()


def transpose(A):
    return [list(row) for row in zip(*A)]


def mm(A, B):
    Bt = transpose(B)
    return [[sum(x*y for x, y in zip(row, col)) for col in Bt] for row in A]


def identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def add_all(terms):
    it = iter(terms)
    A = [r[:] for r in next(it)]
    for B in it:
        for i, row in enumerate(B):
            for j, x in enumerate(row):
                A[i][j] += x
    return A


def trace(A):
    return sum(row[i] for i, row in enumerate(A))


def hs(A):
    return sum(x*x for row in A for x in row)


def check(A, scale, hmax, brute):
    """Samples are A_i/scale, uniformly with repetitions."""
    n = len(A[0])
    P = add_all(A)
    S = add_all(mm(B, B) for B in A)
    if any(mm(B, A[0]) != mm(A[0], B) for B in A):
        checks["noncommuting families"] += 1
    C = Sp = Pp = identity(n)
    for h in range(1, hmax+1):
        C = add_all(mm(mm(B, C), B) for B in A)
        Sp = mm(Sp, S)
        Pp = mm(Pp, P)
        assert trace(C) <= trace(Sp) <= trace(Pp)*scale**h
        if h <= 2:
            assert trace(C) == trace(Sp)
        checks["trace comparisons"] += 1
        checks["strict first inequality"] += trace(C) < trace(Sp)
        if brute and h <= 4:
            total = 0
            for word in product(A, repeat=h):
                V = identity(n)
                for B in word:
                    V = mm(B, V)
                total += hs(V)
                checks["direct products"] += 1
            assert total == trace(C)
            checks["recurrence identities"] += 1


def arbitrary(n, trial):
    # Gram samples, with signed entries and operator norm bounded by trace.
    polys = []
    for _ in range(2+trial % 2):
        r = 1+rng.randrange(n)
        U = [[rng.randrange(-3, 4) for _ in range(r)] for i in range(n)]
        polys.append(mm(U, transpose(U)))
    if trial % 6 == 0:
        polys.append(polys[0])
    check(polys, max(1, max(map(trace, polys))), 7, trial < 5)


def sync(n, k, trial):
    S = range(n)
    V = list(product(S, repeat=k))
    U = []
    for b in S:
        L = {}
        for s in S:
            pi = rng.sample(list(S), n)
            for x in S:
                if rng.randrange(4) or trial == 0:
                    L[x, s] = pi[x]
        B = Counter()
        for a in V:
            for s in S:
                c = tuple(L.get((x, s)) for x in a)
                if None not in c:
                    B[a, c] += 1
        U.append([[B[a, c] for c in V] for a in V])
    for M in U:
        assert max(map(sum, M)) <= n and max(map(sum, transpose(M))) <= n
    A = [mm(M, transpose(M)) for M in U]
    check(A, n*n, 4, False)
    P = add_all(A)
    assert hs(P) == sum(hs(mm(transpose(M), N)) for M in U for N in U)
    checks["fourth moments"] += 1
    for m in (1, 2):
        J = identity(len(V))
        for _ in range(m):
            J = mm(P, J)
        paths = [[0]*len(V) for _ in V]
        for word in product(A, repeat=m):
            M = identity(len(V))
            for A0 in word:
                M = mm(M, A0)
            paths = add_all((paths, M))
        assert paths == J
        checks["averaged endpoint identities"] += 1


def cut(n):
    A = [[rng.randrange(10) for _ in range(n)] for _ in range(n)]
    B = [[(rng.randrange(x+1) if rng.randrange(3) == 0 else 0) for x in row]
         for row in A]
    cap = rng.randrange(1, n+1)
    I = [i for i in range(n) if sum(B[i]) <= cap]
    J = [j for j in range(n) if sum(r[j] for r in B) <= cap]
    assert (2*n-len(I)-len(J))*cap <= 2*sum(map(sum, B))
    for _ in range(7):
        x = [rng.randrange(-4, 5) for j in J]
        assert sum(sum(B[i][j]*z for j, z in zip(J, x))**2 for i in I) \
               <= cap**2*sum(z*z for z in x)
        checks["compressed action bounds"] += 1


for n in (2, 3, 4, 5):
    for trial in range(36):
        arbitrary(n, trial)
        cut(n)
for n, k in ((2, 1), (2, 2), (2, 3), (3, 1), (3, 2), (4, 1)):
    for trial in range(6):
        sync(n, k, trial)
# Entrywise decrease need not decrease lower singular values.
assert hs([[1, 1], [1, 1]]) == 4
assert mm([[1, 1], [1, 1]], [[1], [-1]]) == [[0], [0]]
assert mm(identity(2), [[1], [-1]]) != [[0], [0]]
for key, value in sorted(checks.items()):
    print(key, value)

