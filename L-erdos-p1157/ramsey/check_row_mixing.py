"""Exact conditional subset counts for small finite section systems."""
from collections import Counter
from itertools import product
from math import log, gcd
from cmath import exp, pi
from random import Random

rng = Random(11571070)


def distribution(shifts, q):
    out = Counter({0: 1})
    for z in shifts:
        out += Counter({(a+z) % q: k for a, k in out.items()})
    return out


def dist(law, z, q):
    return sum(max(0, k-law[(a-z) % q]) for a, k in law.items())/sum(law.values())


def one(q, dim, n, I):
    size = q**dim
    weights = []
    sections = []
    for _ in range(n):
        while True:
            w = tuple(rng.randrange(q) for _ in range(dim))
            if gcd(q, *w) == 1:
                break
        weights.append(w)
        fibers = [[] for _ in range(q)]
        for x in product(range(q), repeat=dim):
            fibers[sum(a*b for a, b in zip(w, x)) % q].append(x)
        sections.append([rng.choice(row) for row in fibers])
    pair = [(rng.choice(I), rng.choice(I)) for _ in range(n)]
    directions = [tuple((a-b) % q for a, b in zip(section[u], section[v]))
                  for section, (u, v) in zip(sections, pair)]
    sum_sq, projected_sq = 0., 0.
    zeta = exp(2j*pi/q)
    for h in range(n):
        T = Counter({(0,)*dim: 1})
        rest = directions[:h]+directions[h+1:]
        for d in rest:
            T += Counter({tuple((x+y) % q for x, y in zip(v, d)): k for v, k in T.items()})
        cost = sum(max(0, k-T[tuple((x-y) % q for x, y in zip(v, directions[h]))])
                   for v, k in T.items())/(2**(n-1))
        sum_sq += cost**2
        shifts = [sum(a*b for a, b in zip(weights[h], d)) % q for d in rest]
        law = distribution(shifts, q)
        assert dist(law, pair[h][0]-pair[h][1], q) <= cost+1e-12
        vals = [dist(law, u-v, q) for u, v in product(I, repeat=2)]
        projected_sq += sum(x*x for x in vals)/len(vals)
        total = sum(law.values())
        flat = sum(abs(law[x]/total-1/q) for x in range(q))/2
        assert flat <= (48/13)*sum(vals)/len(vals)+1e-12
        for a in range(1, q):
            phi = sum((zeta**((a*x) % q))*k for x, k in law.items())/total
            entries = [abs(1-zeta**((a*x) % q))**2/4 for x in shifts]
            val = 1.
            for x in entries:
                val *= 1-x
            assert abs(val-abs(phi)**2) < 1e-10
            if flat <= .25:
                assert sum(entries) >= .75-1e-12
    assert sum_sq <= 2*log(size)+1e-10
    return projected_sq/(2*log(size))


def main():
    laws, rows = 0, 0
    peak = 0
    for q in range(2, 10):
        z = exp(2j*pi/q)
        for mask in range(1, 2**q):
            I = [i for i in range(q) if mask >> i & 1]
            if 4*len(I) < q:
                continue
            if max(abs(sum(z**(a*i) for i in I))/len(I) for a in range(1, q)) > .5+1e-10:
                continue
            n = rng.randrange(3, 14)
            ratio = one(q, 2, n, I)
            peak = max(peak, ratio)
            laws += 1
            rows += n
    print('Section systems, tested conditional laws, peak diagnostic', laws, rows, peak)


if __name__ == '__main__':
    main()

