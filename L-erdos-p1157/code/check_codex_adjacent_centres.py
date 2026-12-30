"""Finite checks for the residual experiment in adjacent-centres.md."""
from fractions import Fraction as Q
from random import Random
from itertools import product
from math import sqrt


def sampler(matrix, signs, norm):
    # Rows are vectors on a common test set. At every column its
    # incident row vectors have positive correlation with a common test.
    degrees = [sum(row) for row in matrix]
    cols = [sum(col) for col in zip(*matrix)]
    size = sum(cols)
    if not size:
        return (0, 0)
    alpha = min(d for d in degrees+cols if d)
    maxcell = max(map(max, matrix))
    ratio = Q(maxcell, alpha)
    dim = len(signs[0])
    inner = [[Q(sum(x*y for x, y in zip(v, w)), dim) for v in signs]
             for w in signs]
    power = norm**2
    for j in range(len(cols)):
        if not cols[j]:
            continue
        joint = sum(matrix[r][j]*matrix[s][j]*inner[r][s]
                    for r, s in product(range(len(matrix)), repeat=2))
        assert joint >= cols[j]**2 * power
    c0 = power/4
    kept = pairs = 0
    mass = 0
    for a, row in enumerate(matrix):
        if not degrees[a]:
            continue
        eta = [Q(w, degrees[a]) for w in row]
        joint = [[(eta[j]*Q(matrix[i][j], cols[j])
                   if cols[j] and inner[a][i] >= power/2 else Q(0))
                  for j in range(len(cols))] for i in range(len(matrix))]
        p = sum(map(sum, joint))
        if p < c0:
            continue
        mass += degrees[a]*p
        kept += 1
        pi = [sum(c)/p for c in joint]
        support = sum(bool(t) for t in pi)
        half = Q(1, 2*support)
        assert sum(pi) == 1
        assert sum(t for t in pi if t >= half) >= Q(1, 2)
        assert max(pi) <= ratio/c0 and max(eta) <= ratio
        coeff = ratio/(half*c0)
        edges = 0
        for i, j in product(range(len(matrix)), range(len(cols))):
            assert joint[i][j]/p <= (ratio/c0)*eta[j]
            if pi[i] >= half:
                assert joint[i][j]/p <= coeff*pi[i]*eta[j]
            if matrix[i][j]:
                edges += pi[i]*eta[j]
            pairs += 1
        assert edges*coeff >= Q(1, 2)
    assert mass >= c0*size
    return kept, pairs


rng = Random(501209)
num = nc = np = 0
for dim in range(2, 8):
    pool = list(product((-1, 1), repeat=dim))
    for _ in range(45):
        rows = [rng.choice(pool) for _ in range(rng.randint(3, 10))]
        cols = [rng.choice(pool) for _ in range(rng.randint(3, 10))]
        bound = rng.choice([Q(1, 5), Q(1, 2), Q(2, 3)])
        m = [[rng.randrange(8) if sum(x*y for x, y in zip(r, c)) >= dim*bound
              else 0 for c in cols] for r in rows]
        c, p = sampler(m, rows, bound)
        nc += c
        np += p
        num += bool(c)
print("Weighted systems, anchor laws, posterior pairs", num, nc, np)

q = Q(1, 2)
eps = Q(1, 1000)
L = Q(15, 32)
gap = (q-eps)**2/L-Q(3, 2)+1/(2*(q+eps))
assert gap > Q(1, 40)
assert 2*(q-eps)/L > 2
print("Rational gap", gap, float(gap))

# Numeric operator and residual partner checks using systems with known SVD.
checks = 0
for exp in range(2, 7):
    n = 2**exp
    vectors = [[(-1)**(bin(i & j).count("1") % 2)
                for i in range(n)] for j in range(n)]
    for _ in range(30):
        singular = sorted([rng.random() for j in range(n)], reverse=True)
        l = rng.randint(1, n-1)
        v = [rng.uniform(-1, 1) for i in range(n)]
        scale = sqrt(sum(s*s for s in singular))
        coefs = [s/scale*sum(x*y for x, y in zip(row, v))/n
                 for row, s in zip(vectors, singular)]
        resid = [sum(coefs[j]*row[j] for j in range(l, n)) for row in vectors]
        assert sum(t*t for t in resid) <= n/(l+1)+1e-10
        for a in range(1, 11):
            assert sum(abs(t) >= a/10 for t in resid) <= n/(l+1)/(a/10)**2+1e-10
            checks += 1
print("Residual partner comparisons", checks)

