"""Finite checks for H, D2, T, LPA and signed erasure compensation."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product, permutations, combinations
from math import factorial, prod, isqrt
from random import Random


def relation(a, b, p):
    for sign in (1, -1):
        if (a-sign*b) % p**2 == 0:
            return 2*sign
        if (a-sign*b) % p == 0:
            return sign
    return 0


def pattern(v, p):
    return tuple(relation(a, b, p) for a, b in combinations(v, 2))


def rank_mod(rows, modulus=1000003):
    pivots = {}
    for row in rows:
        row = dict(row)
        while row:
            i = min(row)
            if i not in pivots:
                inverse = pow(row[i], -1, modulus)
                pivots[i] = {k: (v*inverse) % modulus for k, v in row.items()}
                break
            factor = row[i]
            for k, v in pivots[i].items():
                row[k] = (row.get(k, 0) - factor*v) % modulus
                if not row[k]:
                    del row[k]
    return len(pivots)


def orbit_ranks(b, p, j, fine):
    units = [i for i in range(1, p*p) if i % p]
    alphabet = {pattern((1,) + v, p) for v in product(units, repeat=b-1)}
    if fine:
        alphabet = {tuple(x if abs(x) == 2 else 0 for x in t) for t in alphabet}
    edges = list(combinations(range(b), 2))
    generic = (0,)*len(edges)
    maps = list(product(range(b), repeat=b))
    perms = list(permutations(range(b)))

    @lru_cache(None)
    def pull(t, phi):
        return tuple(2 if phi[u] == phi[v] else
                     t[edges.index(tuple(sorted((phi[u], phi[v]))))] for u, v in edges)

    def act(w, phi):
        return tuple(pull(t, phi) for t in w)

    @lru_cache(None)
    def canon(w):
        return min(act(w, phi) for phi in perms)

    orbits = sorted({canon(w) for w in product(alphabet, repeat=j)})
    ids = {w: i for i, w in enumerate(orbits)}
    matrix = [Counter(ids[canon(act(w, phi))] for phi in maps) for w in orbits]
    closed = {i for w, i in ids.items() if generic not in w}
    assert all(matrix[i].keys() <= closed for i in closed)
    assert rank_mod(matrix) == len(orbits)
    assert rank_mod(matrix[i] for i in closed) == len(closed)
    print("orbit ranks", b, j, "fine" if fine else "both", len(orbits), len(closed))


def cells():
    labels = {7: (1, 1, 6), 11: (1, 10, 1)}
    b = 3
    cells = []
    for r in range(b):
        sides = []
        for p, vs in labels.items():
            n = p//b
            sides.append([((vs[r]+p*p*j)*3) % p**3 for j in range(r*n, (r+1)*n)])
        cells.extend(product(*sides))
    assert len(set(cells)) == len(cells)
    actual = Counter(tuple(pattern(v, p) for p, v in zip(labels, zip(*rows)))
                     for rows in product(cells, repeat=b))
    expected = Counter(tuple(pattern([vs[i] for i in phi], p) for p, vs in labels.items())
                       for phi in product(range(b), repeat=b))
    assert actual == Counter({k: v*(len(cells)//b)**b for k, v in expected.items()})
    left, right = Counter(), Counter()
    for (x, y), v in actual.items():
        left[x] += v
        right[y] += v
    assert any(actual[x, y]*sum(actual.values()) != left[x]*right[y]
               for x, y in product(left, right))
    print("lifted rows, triples, joint outcomes", len(cells), sum(actual.values()), len(actual))


def both_digits():
    checked = 0
    for p in (5, 7, 11, 13):
        units = [x for x in range(p**2) if x % p]
        listed = []
        for a in range(1, (p+1)//2):
            for i in range(p):
                x = a+i*p
                listed.append(x if i < (p + (-1)**a)//2 else p*p-x)
        c = F(1, p-1)
        for k, labels in enumerate([units, [x for x in units if x % p in (1, p-1)],
                                    [x for x in units if x % p == 1], [1, p*p-1], [1], listed]):
            counts = Counter(relation(a, b, p) for a, b in product(labels, repeat=2))
            oc, ec, of, ef = [F(n, len(labels)**2) for n in
                              (counts[-1]+counts[-2], counts[1]+counts[2], counts[-2], counts[2])]
            z = (2*(oc-of-c), ec-oc-ef+of, 2*of, ef-of)
            if k in (0, 5):
                assert (oc, ec, of, ef) == ((c, c, c/p, c/p) if k == 0 else
                                            (c-c/p**2, c+c/p**2, 0, 2*c/p))
            else:
                u = F(1, p)
                assert z == [(1-u-2*c, 0, u, 0), (-2*c, 1-u, 0, u),
                             (-2*c, 0, 1, 0), (-2*c, 0, 0, 1)][k-1]
            checked += 1
    print("D2 mean rows", checked)


def reference():
    h = 3
    def mass(w):
        ns = Counter(w)
        return sum(F(factorial(len(a)-1)*prod(factorial(ns[i]) for i in a),
                     factorial(len(w)+len(a)-1))
                   for size in range(1, h+1) for a in combinations(range(h), size)
                   if set(w) <= set(a))/(2**h-1)
    old = {(): F(1)}
    max_cost = max_push = 0
    for j in range(1, 6):
        nu = {w: mass(w) for w in product(range(h), repeat=j)}
        assert sum(nu.values()) == 1
        for w in old:
            assert sum(nu[w+(i,)] for i in range(h)) == old[w]
        max_cost = max(max_cost, max(old[w[:-1]]/nu[w]/(j+1)**2 for w in nu))
        for phi in product(range(h), repeat=h):
            pushed = Counter()
            for w in nu:
                pushed[tuple(phi[i] for i in w)] += nu[w]
            max_push = max(max_push, max(pushed[w]/nu[w] for w in pushed))
        old = nu
    print("reference max deletion / (j+1)^2, push ratio", max_cost, max_push)


def compensation():
    # Use x = omega*v. A small nonconstant column scaling keeps the common
    # sum nonzero on each basis vector. Quadratics give strict witnesses.
    m = 9
    scale = [1+F(t, 2*m**3) for t in range(m)]
    for i in range(m):
        q = [(1-F((t-i)**2, m*m))*scale[t]/scale[i] for t in range(m)]
        assert q[i] == 1 and max(q[:i]+q[i+1:]) < 1
        for j in range(m-3):
            # Third differences annihilate 1,t,t^2, so the lost coordinate
            # is recovered by adding -q to the survivor multipliers.
            x = [0]*m
            x[j:j+4] = [c/scale[j+t] for t, c in enumerate([1, -3, 3, -1])]
            assert sum(x[t]*(1-q[t]) for t in range(m) if t != i) == sum(x) != 0
    print("signed single-erasure basis identities", m*(m-3))


def walsh():
    seed = Random(1109)
    ps = [3, 5, 7, 11, 13, 17, 19, 23]
    n = 30000
    vertices = [i for i in range(1, n+1, 4)
                if all(i % (j*j) for j in range(2, isqrt(i)+1))]
    bits = {}
    for p in ps:
        t = [0]+[seed.choice([-1, 1]) for _ in range((p*p-1)//2)]
        t += [-x for x in t[:0:-1]]
        bits[p] = {i: t[i % (p*p)] for i in vertices}
    counts = {}
    worst = F(0)
    for k in range(4):
        for s in combinations(ps, k):
            cells = Counter(tuple(bits[p][i] for p in s) for i in vertices)
            assert len(cells) == 2**k
            counts[s] = sum(prod(w)*v for w, v in cells.items())
            for w, v in cells.items():
                rhs = sum(prod(w[i] for i in a)*counts[tuple(s[i] for i in a)]
                          for j in range(k+1) for a in combinations(range(k), j))
                assert rhs == 2**k*v
                worst = max(worst, abs(F(rhs, len(vertices))-1))
    print("Walsh cells: lists, worst relative error", len(counts), worst)


if __name__ == "__main__":
    both_digits()
    cells()
    walsh()
    reference()
    compensation()
    for b in (2, 3):
        for j in (1, 2):
            for fine in (False, True):
                orbit_ranks(b, 7, j, fine)

