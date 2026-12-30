"""Finite moment checks for profile-moments.md. No asymptotic host assumed."""
from fractions import Fraction as Q
from random import Random


def avg(xs):
    xs = list(xs)
    return sum(xs, Q()) / len(xs)


def inner(x, y):
    return avg(a*b for a, b in zip(x, y))


def mean_vector(rows):
    return tuple(map(avg, zip(*rows)))


def centered(rows, mean):
    return [tuple(x-y for x, y in zip(row, mean)) for row in rows]


def cov(rows):
    cols = list(zip(*rows))
    return [[inner(x, y) for y in cols] for x in cols]


def trprod(A, B):
    return avg(inner(x, y) for x, y in zip(A, B))


def check_vectors(rng):
    # Shared empirical mean, not necessarily shared support or row count.
    k = rng.randint(2, 8)
    m = [Q(rng.randint(-6, 6), 10) for _ in range(k)]
    arrays = []
    for _ in range(2):
        rows = [[rng.randint(-5, 5) for _ in range(k)] for _ in range(rng.randint(2, 9))]
        x = centered(rows, mean_vector(rows))
        arrays.append([tuple(b+v/10 for b, v in zip(m, row)) for row in x])
    J, R = arrays
    assert list(mean_vector(J)) == list(mean_vector(R)) == m
    X, Y = centered(J, m), centered(R, m)
    A, L = cov(X), cov(Y)
    t, w = trprod(A, A), trprod(A, L)
    assert w*w <= t*trprod(L, L)
    assert avg(inner(x, y)**2 for x in X for y in Y) == w
    e = inner(m, m)
    v = avg((inner(j, m)-e)**2 for j in J)
    q = avg((inner(r, m)-e)**2 for r in R)
    assert avg((inner(j, r)-e)**2 for j in J for r in R) == v+q+w
    assert avg((inner(j, r)-e)**2 for j in J for r in J) == 2*v+t
    # Conditional projection on an actual finite product with interaction.
    for j in J:
        assert avg(inner(j, r) for r in R) == inner(j, m)
    for r in R:
        assert avg(inner(j, r) for j in J) == inner(r, m)


def check_projection(rng):
    # Projection onto a subset of coordinate axes, in uniform inner product.
    k, m = rng.randint(2, 10), rng.randint(2, 10)
    r = [[rng.choice([-2, 0, 0, 2]) for _ in range(k)] for _ in range(m)]
    means = mean_vector(r)
    mask = [rng.randrange(2) for _ in range(k)]
    l = [tuple(x if bit else a for x, bit, a in zip(row, mask, means)) for row in r]
    p = avg(inner(x, x) for x in l)
    assert p == avg(inner(x, y) for x, y in zip(r, l))
    h_mass = avg(2*int(x != 0) for row in r for x in row)
    weighted = avg(2*int(x != 0)*y*y for row, proj in zip(r, l) for x, y in zip(row, proj))
    assert p*p <= h_mass*weighted


def check_constants():
    # Bound x=sqrt(t) at the decimal test and use an upper bound on sqrt(2).
    x = Q(1525255, 10**7)
    s = Q(141421357, 10**8)
    assert x*x > Q(23264, 10**6) and s*s > 2
    assert 3*x < 1 and x*x-2*(s+1)*x/3+Q(2, 9) > 0
    count = 0
    for i in range(1, 61):
        t = Q(i, 90)
        for j in range(min(i, 20)+1):
            a = Q(j, 90)
            assert t <= 4*(Q(4, 9)+a)
            assert (t-a)**2*(Q(4, 9)+a) <= t*t*Q(4, 9)
            count += 1
    return count


if __name__ == "__main__":
    rng = Random(535)
    for _ in range(160):
        check_vectors(rng)
    for _ in range(800):
        check_projection(rng)
    print("160 covariance products, 800 projections,", check_constants(), "scalar checks")

