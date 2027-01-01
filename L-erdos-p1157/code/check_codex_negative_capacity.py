"""Exact finite checks for negative-capacity and negative-returns.

Raw page multiplicities are rebuilt from rectangles. No numerical
linear algebra, inference of asymptotic rates or large search.
"""
from collections import Counter, defaultdict
from itertools import product
from random import Random

from check_codex_word_mass import varied_table

stats = Counter()


def gram(n, tab):
    by_key = defaultdict(Counter)
    owner = {(y, z): x for x, y, z in tab}
    for x, y, z in tab:
        for b, t, u in tab:
            a = owner.get((y, u))
            c = owner.get((t, z))
            if a is not None and c is not None:
                by_key[a, b, c][x] += 1
    g = Counter()
    for vec in by_key.values():
        for i, j in product(vec, repeat=2):
            g[i, j] += vec[i]*vec[j]
    return g


def matrix_check(n, tab, rng):
    m = len(tab)
    groups = defaultdict(list)
    for i, (_, _, z) in enumerate(tab):
        groups[z].append(i)
    p0 = gram(n, tab)
    q0 = gram(n, [(y, x, z) for x, y, z in tab])
    assert sum(p0[x, x] for x in range(n)) == sum(q0[y, y] for y in range(n))
    F = {(x, y) for x, y, z in tab}
    G = {(x, z) for x, y, z in tab}
    H = {(y, z) for x, y, z in tab}
    T = Counter()
    for x, y, z in tab:
        for s in range(n):
            T[x, s] += int((s, y) in F and (s, z) in G)
    minus, plus = Counter(), Counter()
    pairs = [(i, j) for l in groups.values() for i, j in product(l, repeat=2)]
    U = {}
    keep = [rng.randrange(6) > 0 for _ in tab]
    P, Q, J, good, other = {}, {}, {}, {}, {}
    for i, j in pairs:
        x, y, z = tab[i]
        s, t, _ = tab[j]
        U[i, j] = int((x, t) in F)
        J[i, j] = int((x, t) not in F and (s, y) not in F)
        minus[x, s] += J[i, j]
        plus[x, s] += int((x, t) in F and (s, y) in F)
        P[i, j] = p0[x, s]*keep[i]*keep[j]
        Q[i, j] = q0[y, t]*keep[i]*keep[j]
        good[i, j] = P[i, j]*J[i, j]*((x+s) % 4 != 1)
        other[i, j] = Q[i, j]*J[i, j]*((y+t) % 5 != 3)
    h = sum(J.values())
    tri = sum((x, y) in F and (x, z) in G and (y, z) in H
              for x, y, z in product(range(n), repeat=3))
    assert h == len(pairs)-2*tri+sum(plus.values())
    for x, s in product(range(n), repeat=2):
        c = sum((x, z) in G and (s, z) in G for z in range(n))
        assert minus[x, s] == c-T[x, s]-T[s, x]+plus[x, s]
    gsum = sum(p0.values())
    v = sum(p0[x, s]*minus[x, s] for x, s in p0)
    d = Counter(x for x, y, z in tab)
    assert v*v <= n*h*sum(w*w for w in p0.values())
    assert n*gsum*(v+2*sum(p0[e]*T[e] for e in p0)) >= (
        sum(p0[x, s]*d[x] for x, s in p0))**2
    stats["boards"] += 1
    stats["ordered records"] += len(pairs)
    stats["minus"] += h
    if not h:
        return

    def mul(A, B):
        return {(i, j): sum(A[i, k]*B[k, j] for k in groups[tab[i][2]])
                for i, j in pairs}

    def dot(A, B):
        return sum(A[e]*B[e] for e in pairs)

    for A, B, C, R in ((P, Q, good, other), (Q, P, other, good)):
        D = mul(A, B)
        CQ = mul(C, B)
        v = dot(J, D)
        tr = dot(C, CQ)
        dim = sum(B[i, i] for i in range(m))
        rho = max(sum(B[i, j] for j in groups[tab[i][2]]) for i in range(m))
        assert dot(C, R)**2 <= dot(C, B)**2 <= tr*dim
        assert dot(CQ, CQ) <= rho*tr
        dc = sum((h*C[e]-m*J[e])**2 for e in pairs)
        dr = sum((h*R[e]-m*J[e])**2 for e in pairs)
        assert max(0, h*tr-m*v)**2 <= dc*rho*tr
        assert max(0, h*m*(dot(C, J)+dot(R, J))-h*m*m-h*h*dot(C, R))**2 <= dc*dr
        skew = sum((D[i, j]-D[j, i])*U[i, j] for i, j in pairs)
        assert abs(skew) <= rho*sum(abs(A[e]-B[e]) for e in pairs)
        hit = sum(D[i, j]*U[i, j]*U[j, i] for i, j in pairs)
        assert v == sum(D.values())-2*dot(D, U)+skew+hit
        stats["trace and reversal"] += 1
        stats["positive return"] += int(tr > 0)
        stats["nonzero skew"] += int(skew != 0)


def main():
    rng = Random(1151)
    for n in range(2, 9):
        for k in range(2**(n*n) if n <= 3 else 40):
            if n <= 3:
                cells = [(x, y, (x+y) % n) for x, y in product(range(n), repeat=2)
                         if k >> (n*x+y) & 1]
            else:
                d = rng.uniform(.25, .92)
                cells = [e for e in varied_table(n, rng) if rng.random() < d]
            for _ in range(3):
                matrix_check(n, cells, rng)
                cells = [(y, z, x) for x, y, z in cells]
    assert stats["positive return"] and stats["nonzero skew"]
    print(dict(stats))


if __name__ == "__main__":
    main()
