"""Finite accounting checks for sparse-columns.md. No third-party libraries."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from random import Random
from math import sqrt, log

rng = Random(1157248)
counts = Counter()


def sign():
    return rng.choice((-1, 1))


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def minus(x, y, t):
    return [a-t*b for a, b in zip(x, y)]


def subtract(x, ys):
    for y in ys:
        x = minus(x, y, Q(dot(x, y), dot(y, y)))
    return x


def lift(v, coeff):
    return [sum(c*x for c, x in zip(coeff, xs)) for xs in zip(*v)]


def dictionaries(n):
    v = [[sign() for _ in range(n)] for _ in range(n)]
    units = [[int(j == i) for j in range(n)] for i in range(n)]
    space = [[] for _ in range(n)]
    dictionary = set()
    for _ in range(4):
        residuals = []
        for i in range(n):
            x, c = v[i], units[i]
            for y, a in space[i]:
                t = Q(dot(x, y), dot(y, y))
                x, c = minus(x, y, t), minus(c, a, t)
            assert x == lift(v, c)
            assert dot(x, x) == dot(x, v[i])
            residuals.append((x, c))
        remaining = {i for i, (x, _) in enumerate(residuals) if dot(x, x)*8 >= n}
        while remaining:
            root = rng.choice(sorted(remaining))
            r, coef = residuals[root]
            dictionary.add(root)
            keep = [k for k in remaining if abs(dot(residuals[k][0], r))*8 >= n]
            keep = [root]+[k for k in keep if k != root][:2]
            for k in keep:
                remaining.remove(k)
                y, a = r, coef
                for z, b in space[k]:
                    t = Q(dot(y, z), dot(z, z))
                    y, a = minus(y, z, t), minus(a, b, t)
                assert lift(v, a) == y
                assert {j for j, t in enumerate(a) if t} <= dictionary
                assert all(dot(y, z) == 0 for z, _ in space[k])
                residual = residuals[k][0]
                assert dot(y, residual) == dot(r, residual)
                assert 64*dot(y, y) >= n
                space[k].append((y, a))
                fresh = subtract(v[k], [z for z, _ in space[k]])
                assert 64*(dot(residual, residual)-dot(fresh, fresh)) >= n
                counts["updates"] += 1
                counts["other_centres"] += int(k != root)

        # Compress an output coordinate projection. No asymptotic error used.
        d = rng.randrange(1, n+1)
        u = [[sign() if x < d else 0 for x in range(n)] for _ in range(n)]
        ops = [[((x+i)%n, rng.choice((-1, 0, 1))) for x in range(n)]
               for i, j in product(range(n), repeat=2)]
        rs = [p for p, _ in residuals]
        P = sum(sum(a[x]*c*r[t] for x, (t, c) in enumerate(op))**2
                for a, r in zip(u, rs) for op in ops) / Q(n**5)
        test = sum(dot(a, b)**2*dot(r, s)**2 for a, r in zip(u, rs)
                   for b, s in zip(u, rs)) / Q(n**6)
        assert P*P <= d*test
        counts["compression"] += 1


def angles(n):
    ids = list(range(n))
    F = [[int(rng.random() < 0.6) for i in ids] for x in ids]
    A = [[2*b-1 for b in row] for row in F]
    K = set(rng.sample(ids, (n+1)//2))
    ts = [rng.choice(ids) for _ in range(4)]
    D = [[a if rng.random() < 0.8 else 0 for a in row] for row in A]
    cost = sum((A[x][k]-D[x][k])**2 for x in ids for k in K)
    choices = 0
    for y in ids:
        usable = [j for j, t in enumerate(ts) if (t-y)%n in K and F[y][(t-y)%n]]
        for l in ids:
            candidates = [j for j in usable if F[(ts[j]-l)%n][l]]
            if candidates:
                t = ts[min(candidates)]
                val = -D[(t-l)%n][(t-y)%n]
                choices += (val-A[y][l])**2
                counts["covered"] += 1
            else:
                counts["uncovered"] += 1
    errors = 0
    for t in ts:
        image = set()
        for y, l in product(ids, repeat=2):
            k, x = (t-y)%n, (t-l)%n
            if k in K and F[y][k] and F[x][l]:
                assert (x, k) not in image
                image.add((x, k))
                errors += (A[y][l]+A[x][k])**2
    assert choices <= 2*(len(ts)*cost+errors)


def project(x, basis):
    for _ in range(2):
        for v in basis:
            x = minus(x, v, dot(x, v))
    return x


def add(x, basis):
    v = project(x, basis)
    size = sqrt(dot(v, v))
    if size > 1e-8:
        basis.append([a/size for a in v])


def split(n):
    # Floating diagnostic for the walk. Single list active at early times.
    rows = [[1]*n, [int(j%2 == 0) for j in range(n)]]
    masks = [[sign() for j in range(n)] for _ in range(n*n)]
    x = [0.]*n
    steps = 0
    while True:
        alive = [j for j in range(n) if abs(x[j]) < 1-1/n]
        m = len(alive)
        if m < 4:
            break
        constraints = [[a[j] for j in alive] for a in rows if sum(a[j] for j in alive) > 8]
        basis = []
        for row in constraints+[[x[j] for j in alive]]:
            add(row, basis)
        start = len(basis)
        for i in range(m):
            add([int(i == j) for j in range(m)], basis)
        U = basis[start:]
        assert len(basis) == m and len(U)*2 >= m
        signs = [sign() for _ in U]
        direction = [dot(signs, col)/sqrt(len(U)) for col in zip(*U)]
        assert all(abs(dot(direction, a)) < 1e-7 for a in constraints)
        for j, d in zip(alive, direction):
            x[j] += d/n
        steps += 1
        assert steps <= n**3
        assert abs(dot(x, x)-steps/n**2) < 1e-7
        assert max(map(abs, x)) <= 1+1e-8
        counts["constrained_steps"] += bool(constraints)
    chi = [1 if a >= 0 else -1 for a in x]
    assert all(abs(dot(row, chi)) <= 18 for row in rows)
    # This assertion is only a check on sampled trajectories.
    assert max(abs(dot(row, chi)) for row in masks) <= 2*sqrt(n*log(4*n*n))+7
    counts["walk_steps"] += steps


if __name__ == "__main__":
    for n in range(3, 10):
        for _ in range(4):
            dictionaries(n)
        for _ in range(32):
            angles(n)
    for n in (9, 12, 16):
        split(n)
    print(dict(counts))
