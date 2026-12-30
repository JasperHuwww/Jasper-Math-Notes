"""Local exact tests of the directional norms and cubic transfer."""

from fractions import Fraction
from itertools import product, combinations_with_replacement
from math import comb
from random import Random
from collections import Counter

rng = Random(11571027)
stats = Counter()


def cube(f, adds, blocks):
    if not blocks:
        return sum(f), len(f)
    total = 0
    for b in blocks[0]:
        g = [a*f[x] for a, x in zip(f, adds[b])]
        value, den = cube(g, adds, blocks[1:])
        total += value
    return total, den*len(blocks[0])


def direction(p, n, reps):
    V = list(product(range(p), repeat=n))
    ind = {x:i for i, x in enumerate(V)}
    group = list(range(len(V)))
    adds = [[ind[tuple((a+b) % p for a, b in zip(x, y))] for y in V] for x in V]
    for _ in range(reps):
        f = rng.choices(range(-2, 3), k=len(V))
        blocks = [group]*3
        prev = Fraction(*cube(f, adds, blocks))
        assert prev >= 0
        for i in range(3):
            v = rng.choice(V)
            blocks[i] = [ind[tuple(k*a % p for a in v)] for k in range(p)]
            val = Fraction(*cube(f, adds, blocks))
            assert val >= prev
            stats["strict increases"] += val > prev
            stats["directions"] += 1
            prev = val


def roots():
    # Compute the point isolation bound by row elimination on restricted monomials.
    p, n, D = 3, 4, 2
    V = list(product(range(p), repeat=n))
    mon = [v for i in range(D+1) for v in combinations_with_replacement(range(n), i)]
    assert len(mon) == comb(n+D, D)
    def row(x):
        return [1 if not v else x[v[0]] if len(v) == 1 else x[v[0]]*x[v[1]] % p
                for v in mon]

    def rank(mat):
        piv = {}
        for r in mat:
            for j in range(len(r)):
                if not r[j]:
                    continue
                if j not in piv:
                    piv[j] = [(x*pow(r[j], -1, p)) % p for x in r]
                    break
                r = [(x-r[j]*y) % p for x, y in zip(r, piv[j])]
        return len(piv)

    for _ in range(120):
        chosen = rng.choices(V, k=rng.randrange(1, 45))
        rows = [row(x) for x in chosen]
        k = rank(rows)
        isolated = sum(rank(rows[:i]+rows[i+1:]) < k for i in range(len(rows)))
        assert isolated <= k <= len(mon)
        stats["isolated"] += isolated
        stats["root systems"] += 1


def shifted():
    p, n, r = 3, 4, 2
    V = list(product(range(p), repeat=n))
    A = list(product(range(p), repeat=r))
    add = lambda x, y: tuple((a+b) % p for a, b in zip(x, y))
    for _ in range(300):
        u, v, t0 = rng.choices(V, k=3)
        T = [tuple((a*x+b*y) % p for x, y in zip(u, v)) for a, b in A]
        co = rng.choices(range(p), k=5)
        def poly(x):
            a, b, c, d = x
            return (co[0]*a*b*c+co[1]*b*c*d+co[2]*a*a*d+co[3]*b*b*b+co[4]*d) % p
        H = lambda x: (x[0]*x[3]+x[2]*x[3]) % p
        start = [add(t0, a) for a in T]
        ok = [z for z in V if poly(z) == poly(t0)
              and all(H(add(z, a)) == H(b) for a, b in zip(T, start))]
        assert t0 in ok
        stats["translation systems"] += 1
        for z in ok:
            q = [(poly(add(z, h))-poly(h0)) % p for h, h0 in zip(T, start)]
            # Recover coefficients from six values and check all nine values.
            c0 = q[0]
            ls = [(q[3]-q[6])*2 % p, (q[1]-q[2])*2 % p]
            sq = [(q[3]+q[6]-2*c0)*2 % p, (q[1]+q[2]-2*c0)*2 % p]
            xy = (q[4]-c0-sum(ls)-sum(sq)) % p
            assert c0 == 0
            assert q == [(ls[0]*a+ls[1]*b+sq[0]*a*a+sq[1]*b*b+xy*a*b) % p
                         for a, b in A]
            stats["quadratic differences"] += 1
            stats["nonconstant"] += bool(any(q))


if __name__ == "__main__":
    direction(3, 2, 70)
    direction(2, 3, 30)
    roots()
    shifted()
    print(dict(stats))
