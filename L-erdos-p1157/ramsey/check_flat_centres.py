"""Finite audit of the projection partition, rank counts and scalar gap.

Uses a Jacobi diagonalization on small real examples. The estimates with
asymptotic errors and the existence of positive mass are separate arguments.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import floor, sqrt
from random import Random

from check_missing_energy import decompose, transpose, dot

rng = Random(1157204)
counts = Counter()
tol = 2.e-7


def audit(n):
    g = [[rng.choice((-1, 1)) for _ in range(n)] for _ in range(n)]
    K, A, B = decompose(g)
    order = sorted(range(n), key=lambda i: -K[i][i])
    k = rng.randrange(1, n)
    r = [[sum(A[i][x]*B[i][y] for i in order[k:])
          for y in range(n)] for x in range(n)]
    for x in range(n):
        length = dot(r[x], r[x])/n
        assert length <= 1+tol
        assert abs(length-dot(r[x], g[x])/n) < tol
        assert sum((dot(r[x], row)/n)**2 for row in r) <= n*length/k+tol
        counts['residual_rows'] += 1
    # A partial matching of size d. The full normalization of r is retained.
    d = n//2
    P = rng.sample(range(n), d)
    U = [[row[p] for p in P] for row in g]
    V = transpose(g[:d])
    weights = [[rng.randrange(5) if dot(U[x], V[y]) >= 0 else 0
                for y in range(n)] for x in range(n)]
    totals = [sum(row) for row in weights]
    ct = [sum(col) for col in transpose(weights)]
    mults = sorted(w for row in weights for w in row for _ in range(w))
    if not mults:
        return
    m = mults[len(mults)//2]
    assert 2*sum(w <= m for w in mults) >= len(mults)
    assert 2*sum(w >= m for w in mults) >= len(mults)
    counts['medians'] += 1
    for a in range(n):
        if not totals[a]:
            continue
        S = [x for x in range(n) if dot(r[a], r[x])/n >= 0.02]
        if not S:
            continue
        prob = [[F(weights[a][y]*weights[x][y], totals[a]*ct[y])
                 if ct[y] else F(0) for y in range(n)] for x in S]
        bound = max(F(weights[x][y], ct[y]) for x in S for y in range(n) if ct[y])
        marg = [sum(col) for col in transpose(prob)]
        vol = sum(marg)
        if not vol:
            continue
        assert all(marg[y] <= F(weights[a][y], totals[a]) for y in range(n))
        # Diagonalize the uncentred moment on A_b in probability norm.
        gram = [[sum(U[x][i]*U[x][j] for x in S)/(len(S)*d)
                 for j in range(d)] for i in range(d)]
        H, vectors, _ = decompose(gram)
        eps = rng.choice((.2, .4, .55, .7))
        high = [vectors[i] for i in range(d) if H[i][i] > eps**4+1.e-10]
        assert len(high)*eps**2 <= 1+tol
        cells = defaultdict(list)
        for y in range(n):
            if marg[y]:
                key = tuple(floor(dot(v, V[y])/sqrt(d)*sqrt(len(high))/eps)
                            for v in high)
                cells[key].append(y)
        raw = sum(float(prob[i][y])*dot(U[x], V[y])/d
                  for i, x in enumerate(S) for y in range(n))
        averaged = err = 0.
        for cell in cells.values():
            mass = sum(marg[y] for y in cell)
            bar_v = [sum(float(marg[y]/mass)*V[y][j] for y in cell) for j in range(d)]
            bar_u = [sum(float(prob[i][y]/mass)*U[x][j]
                         for i, x in enumerate(S) for y in cell) for j in range(d)]
            averaged += float(mass)*dot(bar_u, bar_v)/d
            for y in cell:
                z = [v-w for v, w in zip(V[y], bar_v)]
                assert sum(dot(v, z)**2/d for v in high) <= eps**2+tol
                assert sum((dot(U[x], z)/d)**2 for x in S)/len(S) <= 5*eps**2+tol
                for i, x in enumerate(S):
                    err += float(prob[i][y])*abs(dot(U[x], z)/d)
                    assert prob[i][y] <= bound*F(weights[a][y], totals[a])
            counts['projection_cells'] += 1
            counts['merged'] += len(cell) > 1
        assert abs(raw-averaged) <= err+tol
        assert err <= float(bound)*len(S)*sqrt(5)*eps+tol
        counts['anchors'] += 1
        counts['nonzero_shift'] += abs(raw-averaged) > tol


if __name__ == '__main__':
    L, q, e = F(15, 32), F(1, 2), F(1, 1000)
    assert 2*q**3-L*(3*q-1) == F(1, 64)
    assert 6*q**2-3*L == F(3, 32)
    assert (q-e)**2/L-F(3, 2)+1/(2*(q+e)) == F(1143146, 39140625) > F(1, 40)
    for n in range(4, 13):
        for _ in range(20):
            audit(n)
    assert counts['merged'] and counts['nonzero_shift']
    print(dict(counts))
