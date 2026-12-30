"""Exhaustive small cyclic tests and a finite random subset decoding test."""
from itertools import product, combinations_with_replacement
from math import sqrt, gcd, log, pi
from random import Random
from collections import Counter

rng = Random(11571065)


def convolve(n, shifts):
    mu = [1]+[0]*(n-1)
    for z in shifts:
        mu = [m+mu[(i-z) % n] for i, m in enumerate(mu)]
    return mu


def powerset_variance(n, mu, f):
    total = sum(mu)
    moments = [sum(mu[z]*f[(v+z) % n] for z in range(n)) for v in range(n)]
    return sum(k*(total-k) for k in moments)/(n*total*total)


def test_cycles():
    mx, count, hits = (0, None), 0, 0
    for n in range(2, 10):
        for d in range(1, 4):
            for shifts in combinations_with_replacement(range(1, n), d):
                orders = [n//gcd(z, n) for z in shifts]
                g = gcd(n, *shifts)
                mu = convolve(n, shifts)
                for f in product(range(2), repeat=n):
                    if f[0] or not any(f):
                        continue
                    density = sum(f)/n
                    var = density-sum((sum(f[j::g])*g/n)**2 for j in range(g))/g
                    rises = [[r for r, z in zip(orders, shifts) if not f[i] and f[(i+z) % n]]
                             for i in range(n)]
                    rhs = sum(sqrt(sum(r*r for r in row)) for row in rises)/n
                    assert var <= rhs+1e-12
                    V = powerset_variance(n, mu, f)
                    directed = sum(sqrt(len(row)) for row in rises)/n
                    if directed and V > mx[0]*directed:
                        mx = V/directed, (n, f, shifts)
                    count += 1
                    if density > .5 or rng.random() > .1:
                        continue
                    a = rng.randrange(n)
                    def L(t):
                        return sum(f[i]*f[(t-i) % n] for i in range(n))/n
                    hole = 1-2*density+L(a)
                    assert var <= hole*sqrt(sum(r*r for r in orders))+sum(
                        r*L(a+z) for r, z in zip(orders, shifts))+1e-12
                    assert V <= pi/2*(sqrt(2*d)*hole+sum(
                        L(a+z)+L(a-z) for z in shifts))+1e-12
                    hits += 1
    print('Coset bounds and reflection charges', count, hits)
    print('Maximum sampled ratio for the open subset inequality', mx)


def test_decoding():
    count = 0
    for _ in range(300):
        n = rng.randrange(2, 24)
        l = rng.randrange(3, 21)
        w = [rng.randrange(n) for _ in range(l)]
        f = [rng.randrange(2) for _ in range(n)]
        delta = 0
        for h in range(l):
            others = w[:h]+w[h+1:]
            T = Counter({(0, 0): 1})
            for y in others:
                T += Counter({((a+y) % n, k+1): c for (a, k), c in T.items()})
            dist = sum(max(0, c-T[(a-w[h]) % n, k-1]) for (a, k), c in T.items())/2**(l-1)
            delta += dist
            m = rng.randrange(n)
            a0 = rng.randrange(n)
            def agreement(a):
                return sum(f[i] == f[(a-i) % n] for i in range(n))/n
            mu = convolve(n, [(m*y-a0) % n for y in others])
            V = powerset_variance(n, mu, f)
            assert agreement(m*w[h]) <= agreement(a0)+4*V+dist+1e-12
            count += 1
        assert delta/l <= sqrt(2*log(n*(l+1))/l)+1e-12
    print('Individual receivers', count)


if __name__ == '__main__':
    test_cycles()
    test_decoding()

