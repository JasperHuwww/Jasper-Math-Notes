"""Finite suffix, quotient, anchor and three-role load checks."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import permutations, product, combinations
from random import Random

rand = Random(1157322)
tot = Counter()
eta = Fraction(1, 256)
assert 4 * eta + Fraction(1, 16) < Fraction(1, 12)
assert 2 * 5 * eta + 4 * eta == 14 * eta


def trial(r, density):
    G = list(permutations(range(r)))
    n = len(G)
    # Symmetric group times the reals, scale one unit = eta/4.
    def mul(g, h):
        return tuple(g[k] for k in h)

    def inv(g):
        return tuple(g.index(i) for i in range(r))

    def out(a, b):
        return mul(a, inv(b))

    def comm(a, b):
        return out(mul(a, b), mul(b, a))

    one = G[0]
    X, Y, Z = [{x: rand.randint(-1, 1) for x in G} for _ in range(3)]
    L = {(a, z): mul(a, z) for a, z in product(G, repeat=2)
         if rand.random() < density}
    row = defaultdict(dict)
    col = defaultdict(dict)
    for (a, z), i in L.items():
        row[a][i], col[z][i] = z, a
        assert abs(X[a]+Z[z]-Y[i]) <= 4

    for l, h in [rand.choices(G, k=2) for _ in range(4)]:
        for j, k in product(G, repeat=2):
            t = mul(inv(k), h)
            pred = mul(mul(mul(l, t), inv(l)), out(j, h))
            assert (pred == out(j, k)) == (comm(mul(inv(l), j), t) == one)
            tot['conjugation tests'] += 1
            tot['noncommuting'] += pred != out(j, k)
    U = {k: inv(k) for k in G}
    V = {j: j for j in G}
    suff = defaultdict(dict)
    cells = set()
    # Stream by first cell. One row per symbol suffices to check each suffix
    # injection, and the full board of order six also checks every first cell.
    for (j, z), i1 in L.items():
        if n > 6 and j != min(col[z].values()):
            continue
        cells.clear()
        for i2, q in col[z].items():
            for i3, w in row[q].items():
                for i4, k in col[w].items():
                    f = (i2, i3, i4)
                    assert suff[f].setdefault(z, k) == k
                    assert mul(k, z) == mul(out(i4, i3), i2)
                    assert abs(X[k]+Z[z]-Y[i4]+Y[i3]-Y[i2]) <= 12
                    tot['walks'] += 1
                    if out(j, k) != mul(U[k], V[j]):
                        continue
                    assert mul(mul(U[k], V[j]), mul(out(i4, i3), i2)) == i1
                    assert abs(Y[i1]-X[j]+X[k]-Y[i4]+Y[i3]-Y[i2]) <= 16
                    key = f, j, z
                    assert key not in cells
                    cells.add(key)
                    tot['hits'] += 1
    assert all(len(set(M.values())) == len(M) for M in suff.values())

    # A shift class d has row pair j,p and label pair i,l.
    # Grouping by actual E,D refines the bins of any reference experiment.
    used = defaultdict(set)
    blocks = defaultdict(list)
    for (j, v), i in L.items():
        for p, w in ((p, row[p][i]) for p in G if i in row[p]):
            if (p, v) not in L:
                continue
            d = out(p, j)
            l = L[p, v]
            assert mul(d, i) == l
            E = mul(inv(p), j)
            D = mul(inv(l), i)
            b = (d, E, D)
            blocks[b].append((j, i, v))
            for cell in ((j, i, v), (p, l, v), (p, i, w)):
                used[d, cell].add(b)
    assert max(map(len, used.values()), default=0) <= 3
    for (d, E, D), B in blocks.items():
        J = {j for j, _, _ in B}
        for j, a in product(J, repeat=2):
            assert comm(out(j, a), d) == one
            tot['anchor tests'] += 1
        if d != one and len(J) >= 3:
            tot['proper blocks'] += 1
            a = min(J)
            R = {out(j, a) for j in J}
            tot['internal failures'] += sum(comm(x, y) != one
                                             for x, y in product(R, repeat=2))
    # Count overlapping block descriptions of entire actual four-sets.
    for i in G:
        pairs = [(j, row[j][i]) for j in G if i in row[j]]
        for (j, v), (p, w) in combinations(pairs, 2):
            if (j, w) not in L or (p, v) not in L:
                continue
            A = [(j, i, v), (p, i, w), (j, L[j,w], w), (p, L[p,v], v)]
            hits = sum(len(set.intersection(*(used[d, c] for c in A))) for d in G)
            assert hits <= 3*n
            tot['sets tested'] += 1
            tot['joint lifts'] += hits
    tot['boards'] += 1


if __name__ == '__main__':
    for r in (3, 4):
        for density in (.51, .76, 1.):
            trial(r, density)
    assert min(tot.values()) > 0
    print(dict(tot))
