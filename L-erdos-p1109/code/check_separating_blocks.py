"""Finite regressions for separating-blocks and sequential-prime-lifts.

No third-party packages. Rational calculations except for the entropy tests.
These checks do not prove asymptotic or analytic inputs.
"""
from fractions import Fraction as Q
from itertools import product
from math import comb, fsum, isclose, log
from random import Random

rng = Random(1109344)


def check_constants():
    c, t, chi = Q(3, 10), Q(202, 100), Q(149, 100)
    x, k, delta, t0 = Q(247, 1000), Q(82, 10), Q(1, 1000), Q(201, 100)
    assert c*c < Q(3, 32)
    assert 1-delta+Q(1, 2) < Q(3, 2)*(1-Q(1, 10000))**2
    assert 2*x < Q(1, 2)-3*delta and k*x > t and chi < Q(3, 2)
    assert t0 < t and t0*k*c*c < chi and t0*(1-2*delta) > 2
    assert 2000*(Q(1, 2)-3*delta-2*x) > 2*t
    assert 1000 > 2*t+2*x*2000
    z = Q(11, 43)
    assert c*(z+z**3/3)/2 > Q(39, 1000)
    assert Q(39, 1000)*8/121 > Q(25, 10000)
    assert 3*Q(99, 100)**2 > Q(5, 2)
    assert 22+2/Q(13, 100) < 55 and 4/Q(13, 100) < 64
    assert 13+2*100+300 < 550 and 299 > 13+2*100
    assert 600 > 513 and 10-5 > 0
    # Positive margins can shrink to zero as gamma approaches 1/4.
    for j in range(250):
        gamma = Q(j, 1000)
        gap = Q(1, 2)-2*gamma
        delta = gap/10
        assert Q(1, 2)+gamma+3*delta < 1-gamma
        assert 1-gamma-delta > Q(1, 2)+gamma+2*delta
        assert 3*gap/16 == 3*(1-4*gamma)/32


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def gram_schmidt(columns):
    directions = []
    volume_squared = Q(1)
    for col in columns:
        v = list(map(Q, col))
        for w in directions:
            a = dot(v, w)/dot(w, w)
            v = [x-a*y for x, y in zip(v, w)]
        length_squared = dot(v, v)
        if length_squared:
            directions.append(v)
            volume_squared *= length_squared
    return directions, volume_squared


def check_volume():
    # Projecting a basis complement, then multiplying the two covolumes.
    # Include the cases with an empty lattice and no complement.
    for _ in range(100):
        d = rng.randrange(2, 8)
        j = rng.randrange(d+1)
        cols = [[rng.randrange(-5, 6) for _ in range(d)] for _ in range(d)]
        cols += [[int(i == t) for i in range(d)] for t in range(d)]
        base, vol = gram_schmidt(cols[:j])
        projected = []
        for v in cols[j:]:
            w = list(map(Q, v))
            for u in base:
                a = dot(w, u)/dot(u, u)
                w = [s-a*t for s, t in zip(w, u)]
            projected.append(w)
        rem, other = gram_schmidt(projected)
        full, target = gram_schmidt(cols)
        assert len(base)+len(rem) == len(full) == d
        assert vol*other == target


def check_tensors():
    # In 2D the k-th powers have rank min(k+1, number of slopes).
    # Contracting the last k-1 slots preserves one scalar weight per column.
    for k in range(2, 9):
        labels = list(range(1, 11))
        cols = [[Q(t)**j for j in range(k+1)] for t in labels]
        assert len(gram_schmidt(cols)[0]) == min(k+1, len(labels))
        for t in labels:
            w = Q(rng.randrange(1, 20), rng.randrange(1, 20))
            x, y = Q(2, 3), Q(-3, 7)
            f = sum(comb(k-1, j)*x**(k-1-j)*(t*y)**j for j in range(k))
            assert w*f == w*(x+t*y)**(k-1)


def normalize(masses):
    z = fsum(masses.values())
    return {i: x/z for i, x in masses.items() if x}


def entropy(p):
    return -fsum(v*log(v) for v in p.values())


def kl(p, q):
    return fsum(v*log(v/q[i]) for i, v in p.items())


def marginal(p, idx):
    return {i: fsum(v for q, v in p.items() if q[idx] == i)
            for i in {q[idx] for q in p}}


def check_penalty():
    # The conditioning identity holds even for nonmaximizing input weights.
    for _ in range(100):
        size = rng.randrange(5, 10)
        prior = normalize({i: rng.randrange(1, 30) for i in range(size+2)})
        mu = normalize({i: rng.randrange(1, 30) for i in range(size)})
        delta = rng.uniform(.002, .02)
        beta = delta+rng.uniform(.01, .08)
        a = (3-beta-delta)/4
        f = {i: mu[i]**a*prior[i]**(delta/4) for i in mu}
        weights = {(i, j, k, i+j-k): f[i]*f[j]*f[k]*f[i+j-k]
                   for i, j, k in product(mu, repeat=3) if i+j-k in mu}
        F = log(fsum(weights.values()))
        pi = normalize(weights)
        lift = {i: (3*i+1) % 5 for i in mu}
        event = {(i, j, k, l): p for (i, j, k, l), p in pi.items()
                 if max(i, j, k, l) < size-1 and lift[i]+lift[j] == lift[k]+lift[l]}
        u = -log(fsum(event.values()))
        law = normalize(event)
        rho = marginal(law, 0)
        for t in [1, 2, 3]:
            assert kl(marginal(law, t), rho) < 1e-12
        J = entropy(law)-(3-beta)*entropy(rho)
        rhs = F-u+4*a*kl(rho, mu)+delta*kl(rho, prior)
        assert isclose(J, rhs, abs_tol=2e-12)
        S = -log(fsum(prior[i] for i in mu))
        assert J-delta*kl(rho, mu) >= F-u+delta*S-1e-12


def check_delayed_charge():
    # All small rank paths, allowing a new lift to become dependent at once.
    def visit(d, steps_left, losses, hard):
        if not steps_left:
            return 1
        total = 0
        for inc in (0, 1):
            assert hard+inc <= d+losses
            for final in range(d+inc+1):
                lost = d+inc-final
                assert hard+inc == final-1+losses+lost
                total += visit(final, steps_left-1, losses+lost, hard+inc)
        return total
    return visit(1, 6, 0, 0)


if __name__ == "__main__":
    check_constants()
    check_volume()
    check_tensors()
    check_penalty()
    paths = check_delayed_charge()
    print("Rational constants, 100 lattice volumes, 7 tensor degrees, "
          f"100 conditioned laws and {paths} rank paths passed.")
